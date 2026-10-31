"""AB9 synthetic contracts. No real labels, graph output, CLI model or bppc calls."""

import copy
import contextlib
import ast
from datetime import datetime, timezone
from io import BytesIO
import json
import os
from pathlib import Path
import select
import sqlite3
import subprocess
import sys
import threading
import time
from types import SimpleNamespace
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from scripts.fp import ab_live as L
from scripts.fp import ab_prepare as P
from scripts.fp import ab_answers as R
from scripts.fp import ab_check as K
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C
import test_fp_ab8 as AB8
from test_fp_ab8 import FakeGateway, FakeModel, count

study = AB8.study


def ab9_config(study):
    config = copy.deepcopy(study["config"])
    config["protocol"]["execution"]["model_seed"] = 42
    config["generation_policy"] = dict(
        revision=L.REVISION,
        sampling=dict(temperature=0, top_p=1.0, top_k=1, seed=42),
        engine_config_sha256="a" * 64,
        reasoning_limit_seconds=600,
        default_output_limit=None,
    )
    return config


class Native:
    def __call__(self, text):
        return len(text)  # Explicit fake native unit.

    def context(self, request, limit):
        return dict(
            input_sha256=C.sha(C.encoded(request)),
            input_tokens=16000,
            context_limit=limit,
            clipped=False,
        )


def report(config):
    config["protocol"]["answer_model"]["chat_template_sha256"] = C.sha(
        "synthetic template"
    )
    return dict(
        engine_config_sha256="a" * 64,
        shared_settings={},
        props=dict(
            model_alias="swift-1.5-iq3_s",
            is_sleeping=False,
            chat_template="synthetic template",
            default_generation_settings=dict(
                n_ctx=262144,
                params=dict(config["generation_policy"]["sampling"], n_predict=-1),
            ),
        ),
    )


def stream(chunks):
    return BytesIO(
        b"".join(b"data: " + json.dumps(c).encode() + b"\n\n" for c in chunks)
        + b"data: [DONE]\n\n"
    )


def chunk(content=None, **delta):
    if content is not None:
        delta["content"] = content
    return dict(choices=[dict(index=0, delta=delta, finish_reason=None)])


def test_stream_cap_closes_at_1024_and_discards_crossing_suffix():
    wire = stream(
        [
            chunk(reasoning_content="thinking " * 3000),
            chunk("a" * 1000),
            chunk("b" * 100),
            chunk("NEVER"),
        ]
    )
    cancelled = []
    result = L.collect_stream(
        wire,
        Native(),
        1024,
        deadline=time.monotonic() + 10,
        cancel=lambda: cancelled.append(True),
    )
    assert result["choices"][0]["message"]["content"] == "a" * 1000 + "b" * 24
    assert (
        result["usage"]["answer_tokens"] == 1024
        and result["output_cap_reached"] is True
    )
    assert result["provider_usage"] == {} and wire.closed and cancelled == [True]
    assert len(result["reasoning_content"]) > 1024


def test_token_counter_uses_whole_prefix_instead_of_fragment_sum():
    # A fake BPE merge: a + b becomes a single token.
    def merged(text):
        return len(text.replace("ab", "X"))

    wire = stream([chunk("a"), chunk("b")])
    result = L.collect_stream(wire, merged, 2, deadline=time.monotonic() + 10)
    assert (
        result["usage"]["answer_tokens"] == 1 and result["output_cap_reached"] is False
    )


def test_stream_assembles_tool_fragments_and_never_counts_reasoning_as_answer():
    wire = stream(
        [
            chunk(reasoning_content="why"),
            chunk(
                tool_calls=[
                    dict(index=0, id="c", function=dict(name="sea", arguments="{"))
                ]
            ),
            chunk(tool_calls=[dict(index=0, function=dict(name="rch", arguments="}"))]),
        ]
    )
    result = L.collect_stream(wire, Native(), 1024, deadline=time.monotonic() + 10)
    assert result["choices"][0]["message"]["tool_calls"] == [
        dict(id="c", type="function", function=dict(name="search", arguments="{}"))
    ]
    assert result["usage"]["answer_tokens"] == 0


@pytest.mark.parametrize(
    "wire", [b'data: {"error":{"message":"failed"}}\n\n', b'data: {"choices":[]}\n\n']
)
def test_stream_error_or_eof_cannot_be_a_complete_answer(wire):
    response = BytesIO(wire)
    with pytest.raises(ValueError):
        L.collect_stream(response, Native(), 1024, deadline=time.monotonic() + 10)
    assert response.closed


def test_reasoning_stream_wall_clock_deadline_closes_stream():
    wire = stream([chunk(reasoning_content="forever")])
    with pytest.raises(TimeoutError):
        L.collect_stream(wire, Native(), 1024, deadline=time.monotonic() - 1)
    assert wire.closed


def test_payload_never_asks_relay_for_sampling_or_output_limit(study):
    req = R.payload(ab9_config(study), study["questions"][0], "control")
    assert req["stream"] is True
    assert (
        not {
            "temperature",
            "seed",
            "max_tokens",
            "max_completion_tokens",
            "top_p",
            "top_k",
        }
        & req.keys()
    )


@pytest.mark.parametrize(
    "defect", ["temperature", "seed", "shared", "config_hash", "template", "limit"]
)
def test_effective_status_drift_refuses_admission(study, defect):
    config = ab9_config(study)
    status = report(config)
    assert L.validate_status(status, config) == 262144
    params = status["props"]["default_generation_settings"]["params"]
    if defect in ("temperature", "seed"):
        params[defect] = 1
    elif defect == "shared":
        status["shared_settings"] = dict(temperature=0)
    elif defect == "config_hash":
        status["engine_config_sha256"] = "b" * 64
    elif defect == "template":
        status["props"]["chat_template"] = "different"
    else:
        params["n_predict"] = 1024
    with pytest.raises(ValueError):
        L.validate_status(status, config)


class PreflightGateway(FakeGateway):
    def __init__(self, config, arm):
        super().__init__(config, "probe-" + arm)
        self.arm = arm

    def tools(self, timeout):
        return [
            dict(
                name=t["function"]["name"],
                description=t["function"]["description"],
                inputSchema=t["function"]["parameters"],
            )
            for t in self.config["tools"][self.arm]
        ]

    def call(self, name, arguments, timeout, selector=True):
        if name in S.ADDED and self.arm == "control":
            return dict(
                content=[], _meta=dict(mind=dict(errors=[dict(code="permission")]))
            )
        if name == "mind_status" and arguments == dict(component="graph"):
            return dict(
                content=[
                    dict(
                        type="text",
                        text=json.dumps(
                            dict(
                                data=dict(
                                    components=[dict(component="graph", state="ready")]
                                )
                            )
                        ),
                    )
                ]
            )
        return super().call(name, arguments, timeout, selector)


@pytest.mark.parametrize("mismatch", [False, True, "reasoning"])
def test_repeat_probe_admits_equal_outputs_and_refuses_mismatch(study, mismatch):
    config = ab9_config(study)
    status = report(config)
    gateways = {a: PreflightGateway(config, a) for a in S.ARMS}
    calls = []

    def model(request, timeout):
        calls.append(request)
        return dict(
            choices=[
                dict(
                    message=dict(
                        role="assistant",
                        content=str(len(calls)) if mismatch is True else "AB9-PROBE",
                    )
                )
            ],
            reasoning_content=str(len(calls))
            if mismatch == "reasoning"
            else "same synthetic reasoning",
        )

    acceptance = dict.fromkeys(
        ("sandbox_isolation", "reviewer_isolation", "no_bypass"), True
    )
    if mismatch:
        with pytest.raises(ValueError, match="mismatch"):
            R.live_preflight(
                config, "digest", gateways, model, count, Native(), status, acceptance
            )
    else:
        result = R.live_preflight(
            config, "digest", gateways, model, count, Native(), status, acceptance
        )
        assert (
            result["repeat_outputs_match"] is True and result["engine_status"] == status
        )
        assert len(result["control_graph_denials"]) == 5
    assert len(calls) == 2 and calls[0] == calls[1]


def test_native_context_failure_stops_before_http(study, tmp_path):
    config = ab9_config(study)

    class Small(Native):
        def context(self, request, limit):
            return dict(clipped=False, input_tokens=limit, context_limit=limit)

    model = L.StreamModel(
        "http://127.0.0.1:1/v1/chat/completions",
        tmp_path / "unread-key",
        Small(),
        32768,
    )
    with pytest.raises(R.ProtocolViolation, match="context"):
        model(R.payload(config, study["questions"][0], "control"), 1)


def test_until_split_resume_preserves_exact_schedule_and_never_retries(study):
    config = study["config"]
    questions = study["questions"][:4]
    output = study["root"] / "split"
    model = FakeModel(tools=False)
    ticks = iter(
        [datetime(2026, 10, 31, 12, m, tzinfo=timezone.utc) for m in [0, 1, 2, 3]]
    )
    stop = datetime(2026, 10, 31, 12, 3, tzinfo=timezone.utc)

    def factory(row):
        return FakeGateway(config, row["record_id"])

    assert (
        R.run(
            config,
            questions,
            "d",
            output,
            model,
            factory,
            count,
            until=stop,
            wall_clock=lambda: next(ticks),
        )
        is False
    )
    assert len(model.calls) == 3
    first = {p: p.read_bytes() for p in output.glob("records/*/terminal.json")}
    assert R.run(config, questions, "d", output, model, factory, count) is True
    assert len(model.calls) == 8 and all(
        p.read_bytes() == value for p, value in first.items()
    )
    assert C.load(output / "schedule.json") == S.schedule(questions)
    terminals = sorted(
        (C.load(p) for p in output.glob("records/*/terminal.json")),
        key=lambda t: t["started_at"],
    )
    assert [(r["qid"], r["arm"]) for r in terminals] == [
        (r["qid"], r["arm"]) for r in S.schedule(questions)
    ]


@pytest.mark.parametrize("until", ["21:00", "20:51", "25:00", "bogus"])
def test_until_reserves_ten_minutes_before_quiet_time(until):
    with pytest.raises(ValueError):
        R.cutoff_time(until)


def test_expired_window_does_not_roll_to_tomorrow():
    now = datetime(2026, 10, 31, 21, 0, tzinfo=timezone.utc)
    assert R.cutoff_time("20:50", now) < now


def test_cumulative_visible_cap_across_tool_turns_is_terminal(study):
    config = ab9_config(study)
    seen = []

    class Model:
        def generate(self, request, timeout, allowance):
            seen.append(allowance)
            if len(seen) == 1:
                msg = dict(
                    role="assistant",
                    content="x" * 1000,
                    tool_calls=[
                        dict(
                            id="c",
                            type="function",
                            function=dict(name="search", arguments="{}"),
                        )
                    ],
                )
                return dict(
                    usage=dict(answer_tokens=1000),
                    choices=[dict(message=msg, finish_reason="tool_calls")],
                )
            return dict(
                usage=dict(answer_tokens=24),
                choices=[dict(message=dict(role="assistant", content="y" * 24))],
                output_cap_reached=True,
            )

    result = R.attempt(
        config,
        study["questions"][0],
        "control",
        Model(),
        FakeGateway(config, "one"),
        count,
        study["root"] / "capped",
        "d",
    )
    assert (
        seen == [1024, 24]
        and result["output_tokens"] == 1024
        and result["status"] == "output_cap_reached"
    )
    assert (
        result["reasoning_time_limit_seconds"] == 600
        and result["reasoning_token_limit"] is None
    )


def bind_server(handler):
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    except PermissionError:
        pytest.skip(
            "sandbox denies loopback sockets; coordinator: pytest tests/test_fp_ab9.py -k relay"
        )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def test_fake_engine_via_parameter_stripping_relay(study, tmp_path):
    seen = []

    class Engine(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            seen.append(data)
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            self.wfile.write(
                b'data: {"choices":[{"index":0,"delta":{"content":"AB9-PROBE"},"finish_reason":"stop"}]}\n\ndata: [DONE]\n\n'
            )

    engine = bind_server(Engine)

    class Relay(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            import urllib.request

            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            for key in ("temperature", "seed", "max_tokens", "max_completion_tokens"):
                body.pop(key, None)
            request = urllib.request.Request(
                f"http://127.0.0.1:{engine.server_port}/v1/chat/completions",
                json.dumps(body).encode(),
            )
            with urllib.request.urlopen(request) as response:
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                self.wfile.write(response.read())

    relay = None
    try:
        relay = bind_server(Relay)
        key = tmp_path / "key"
        key.write_text("synthetic-private-key")
        model = L.StreamModel(
            f"http://127.0.0.1:{relay.server_port}/v1/chat/completions",
            key,
            Native(),
            262144,
        )
        request = R.payload(
            ab9_config(study), dict(wording="Synthetic only"), "control"
        )
        outputs = [model(request, 5), model(request, 5)]
        assert outputs[0]["choices"] == outputs[1]["choices"]
        assert seen[0] == seen[1] == request
        assert outputs[0]["usage"]["answer_tokens"] == 9
    finally:
        for server in (relay, engine):
            if server:
                server.shutdown()
                server.server_close()


def test_cli_versions_are_read_without_reviewer_calls():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        return SimpleNamespace(stdout=argv[0] + "/synthetic-1\n")

    assert P.cli_versions(runner) == dict(
        claude="claude/synthetic-1", codex="codex/synthetic-1"
    )
    assert calls == [["claude", "--version"], ["codex", "--version"]]


@pytest.fixture
def preparation(study, monkeypatch):
    monkeypatch.setattr(L, "NativeTokenizer", lambda *args: Native())
    root = study["root"]
    seed = study["seed"]
    config = copy.deepcopy(study["config"])
    config["snapshots"]["index_snapshot"] = "fp-P2:developer_knowledge_v10+philosophy"
    config["model_route"] = "http://synthetic.invalid/v1/chat/completions"
    engine_root = root / "engine"
    for name in ("serve/server.py", "tools/strata_tokenizer.py"):
        path = engine_root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# synthetic code\n")
    tok = root / "tokenizer"
    tok.mkdir()
    for name in ("vocab.json", "token_type.json"):
        (tok / name).write_text("{}")
    (tok / "merges.txt").write_text("synthetic\n")
    (tok / "chat_template.jinja").write_text("synthetic template")
    pi = root / "pi"
    kb = root / "kb"
    (pi / "sandbox/engine").mkdir(parents=True)
    (pi / "sandbox/engine/start.sh").write_text(
        '#!/bin/bash\nsource "$(dirname "$0")/common.sh"\n# synthetic accepted launcher\n'
    )
    payload = seed / "payload.txt"
    payload.write_text("Synthetic dependency")

    def committed(root, commit, prefix):
        assert commit == ("1" * 40 if root == pi else "2" * 40)
        return [(payload, prefix + "/synthetic.py")]

    monkeypatch.setattr(P, "commit_files", committed)
    graph = root / "graph"
    graph.write_bytes(b"synthetic opaque database, no graph output")
    graph_receipt = seed / "graph-receipt.json"
    C.write(
        graph_receipt,
        dict(
            acceptance=P.ACCEPTANCE,
            snapshot=config["snapshots"]["graph_snapshot"],
            database_sha256=C.V.digest(graph),
        ),
    )
    hashes = seed / "hashes.json"
    C.write(hashes, dict(files=[dict(path="model.gguf", bytes=999, sha256="c" * 64)]))
    engine_config = seed / "engine.json"
    C.write(
        engine_config,
        dict(
            model_name="swift-1.5-iq3_s",
            args=["--max-context", "262144"],
            sampling=dict(temperature=1, top_p=0.95, top_k=20),
        ),
    )
    isolation = seed / "isolation.json"
    C.write(
        isolation,
        dict(
            files=[C.artifact(payload, seed)],
            sandbox_isolation=True,
            reviewer_isolation=True,
            no_bypass=True,
        ),
    )
    inputs = seed / "inputs.json"
    C.write(
        inputs,
        dict(
            configuration=config,
            pin_inputs={
                role: [dict(path=str(payload), name="payload.txt")]
                for role in ("source_snapshot", "baseline")
            },
            isolation_acceptance=str(isolation),
            engine_status_argv=["synthetic-status"],
            gateway=dict(
                source_owner="gary",
                source_project="pi-mind",
                source_root=str(kb),
                python=sys.executable,
                catalog_db=str(root / "catalog"),
                catalog_records=str(root / "catalog-records"),
                port=43129,
                kb=dict(command="synthetic-kb", args=[]),
            ),
        ),
    )
    return SimpleNamespace(
        output=root / "packet",
        private=root / "private",
        inputs=inputs,
        checked=study["checked"],
        graph_database=graph,
        graph_receipt=graph_receipt,
        checkpoint_hashes=hashes,
        engine_config=engine_config,
        engine_root=engine_root,
        tokenizer=tok,
        pi_root=pi,
        kb_root=kb,
        pi_mind_commit="1" * 40,
        kb_commit="2" * 40,
    )


def test_preparation_builds_four_inventories_and_no_key_enters_freeze(
    study, preparation, monkeypatch
):
    import importlib.metadata

    real_version = importlib.metadata.version
    monkeypatch.setattr(
        importlib.metadata,
        "version",
        lambda name: "0.14.0" if name == "tiktoken" else real_version(name),
    )
    config, bindings = P.prepare(
        preparation,
        versions=dict(claude="synthetic-claude/0.0", codex="synthetic-codex/0.0"),
    )
    keys = [
        p.read_text().strip().encode() for p in (preparation.private / "keys").iterdir()
    ]
    assert len(keys) == 194 and len(set(keys)) == 194
    assert len(bindings["records"]) == 192
    for role in P.ROLES:
        inventory = C.load(preparation.output / role / "inventory.json")
        S.verify_inventory(preparation.output / role, inventory)
    from scripts.fp import ab_freeze as F

    freeze = study["root"] / "prepared-freeze"
    digest = F.build(
        preparation.checked,
        preparation.output / "configuration.json",
        {role: preparation.output / role / "inventory.json" for role in P.ROLES},
        freeze,
    )
    _, _, frozen_config, _ = S.load_freeze(freeze / "manifest.json", digest)
    assert frozen_config["protocol"]["execution"]["model_seed"] == 42
    assert L.enabled(frozen_config)
    K.check_pins(
        freeze / "manifest.json", C.load(freeze / "manifest.json"), frozen_config
    )
    for path in freeze.rglob("*"):
        if path.is_file():
            data = path.read_bytes()
            assert all(key not in data for key in keys)
    for lane in frozen_config["protocol"]["reviewers"]["answer_reviewers"]:
        transport = frozen_config["reviewer_transports"][lane["lane"]]
        assert (
            transport["argv"][1].endswith("/ab_reviewer.py")
            and transport["cli_version"] == lane["cli_version"]
        )
    normal = C.load(preparation.engine_config)
    changed = C.load(preparation.output / "runtime/engine-ab12.json")
    assert changed.pop("sampling") == dict(temperature=0, top_p=1.0, top_k=1, seed=42)
    normal.pop("sampling")
    assert changed == normal


@pytest.mark.parametrize("defect", ["receipt", "v11", "key", "private_inside_public"])
def test_preparation_rejects_invalid_named_inputs(preparation, defect):
    if defect == "receipt":
        receipt = C.load(preparation.graph_receipt)
        receipt["database_sha256"] = "f" * 64
        C.write(preparation.graph_receipt, receipt)
    elif defect == "private_inside_public":
        preparation.private = preparation.output / "private"
    else:
        spec = C.load(preparation.inputs)
        if defect == "v11":
            spec["configuration"]["snapshots"]["index_snapshot"] = (
                "developer_knowledge_v11"
            )
        else:
            spec["configuration"]["api_key"] = "synthetic-secret"
        C.write(preparation.inputs, spec)
    with pytest.raises(ValueError):
        P.prepare(preparation, versions=dict(claude="fake", codex="fake"))
    assert not preparation.private.exists()


def test_real_gateway_loopback_control_cannot_list_or_call_graph(tmp_path):
    pi = Path(
        os.environ.get("AB9_PI_ROOT", "/Users/GaryT/Documents/Work/tools/pi-mind")
    )
    if not (pi / "packages/gateway/src/server.ts").is_file():
        pytest.skip("coordinator: set AB9_PI_ROOT to the pinned pi-mind checkout")
    env = dict(os.environ, AB9_PI_ROOT=str(pi), PYTHONDONTWRITEBYTECODE="1")
    process = subprocess.Popen(
        ["node", str(Path(__file__).parent / "fixtures/ab9_gateway.mjs")],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    try:
        process.stdin.write(
            C.encoded(
                {
                    a: list(S.ORDINARY + (S.ADDED if a == "treatment" else ()))
                    for a in S.ARMS
                }
            )
        )
        process.stdin.close()
        assert select.select([process.stdout], [], [], 45)[0], "gateway startup timeout"
        line = process.stdout.readline()
        if not line:
            process.wait(timeout=5)
            error = process.stderr.read()
            if "EPERM" in error and "listen" in error:
                pytest.skip(
                    "sandbox denies loopback; coordinator: pytest -q tests/test_fp_ab9.py -k real_gateway_loopback"
                )
            pytest.fail("real gateway fixture failed: " + error)
        url = json.loads(line)["url"]
        gateways = {}
        for arm in S.ARMS:
            key = tmp_path / arm
            key.write_text("synthetic-" + arm)
            gateways[arm] = R.Gateway(url, key, "ab9-" + arm)
            names = {t["name"] for t in gateways[arm].tools(5)}
            assert names == set(S.ORDINARY + (S.ADDED if arm == "treatment" else ()))
        for name in S.ADDED:
            response = gateways["control"].call(name, {}, 5)
            assert response["_meta"]["mind"]["errors"][0]["code"] == "permission"
        response = gateways["treatment"].call(
            "mind_status", dict(component="kb"), 5, selector=False
        )
        first = response["_meta"]["mind"]["budget"]["tokens_used"]
        response = gateways["treatment"].call("mind_status", dict(component="kb"), 5)
        assert response["_meta"]["mind"]["budget"]["tokens_used"] > first
        with pytest.raises(ConnectionError):
            gateways["control"].call("mind_status", {}, 5, selector="wrong-budget")
    finally:
        if process.poll() is None:
            process.terminate()
        process.wait(timeout=10)


@pytest.mark.parametrize(
    "defect",
    ["none", "control_tools", "scope", "mapping", "endpoint", "launcher", "graph"],
)
def test_private_bindings_reject_policy_route_and_identity_drift(
    preparation, monkeypatch, defect
):
    config, bindings = P.prepare(
        preparation,
        versions=dict(claude="synthetic-claude/0.0", codex="synthetic-codex/0.0"),
    )
    monkeypatch.setattr(
        L.subprocess,
        "check_output",
        lambda argv, **kwargs: ("1" if argv[2] == str(preparation.pi_root) else "2")
        * 40
        + "\n",
    )
    if defect in ("control_tools", "scope"):
        authority = C.load(bindings["authority_config"])
        control = next(
            c for c in authority["clients"] if c["allowed_tools"] == list(S.ORDINARY)
        )
        if defect == "control_tools":
            control["allowed_tools"].append("coverage")
        else:
            control["owner_scope"] = "other-owner"
        C.write(bindings["authority_config"], authority)
    elif defect == "mapping":
        rows = list(bindings["records"])
        bindings["records"][rows[0]], bindings["records"][rows[1]] = (
            bindings["records"][rows[1]],
            bindings["records"][rows[0]],
        )
    elif defect == "endpoint":
        bindings["url"] = "http://127.0.0.1:1/mcp"
    elif defect == "launcher":
        bindings["start_argv"] = ["untrusted-program"]
    elif defect == "graph":
        preparation.graph_database.write_bytes(b"drifted synthetic file")
    questions = C.V.rows(preparation.checked / "questions.jsonl")
    if defect == "none":
        assert L.binding_gate(bindings, questions, config, preparation.output)[
            "clients"
        ]
    else:
        with pytest.raises(ValueError):
            L.binding_gate(bindings, questions, config, preparation.output)


def test_preparation_cli_drift_is_refused_before_credentials(preparation):
    with pytest.raises(ValueError, match="version drift"):
        P.prepare(preparation, versions=dict(claude="newer-cli/2", codex="newer-cli/2"))
    assert not preparation.private.exists()


@pytest.mark.parametrize("fail_build", [True, False])
def test_driver_set_e_and_pause_never_fall_through_to_scoring(tmp_path, fail_build):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    log = tmp_path / "calls.jsonl"
    fake = bin_dir / "python3"
    fake.write_text(
        "#!"
        + sys.executable
        + "\n"
        + """import json, os, sys
with open(os.environ['AB9_CALL_LOG'], 'a') as out:
    out.write(json.dumps(sys.argv[1:]) + '\\n')
if sys.argv[1:3] == ['scripts/fp/ab_freeze.py', 'build'] and os.environ['AB9_FAIL_BUILD'] == '1':
    sys.exit(23)
if sys.argv[1] == '-':
    print('a' * 64)
"""
    )
    fake.chmod(0o700)
    packet = tmp_path / "packet"
    packet.mkdir()
    (packet / "prepared.json").write_text("{}")
    env = dict(
        os.environ,
        PATH=str(bin_dir) + ":" + os.environ["PATH"],
        AB9_CALL_LOG=str(log),
        AB9_FAIL_BUILD="1" if fail_build else "0",
    )
    command = [
        "bash",
        str(C.ROOT / "scripts/fp/ab_run_study.sh"),
        "--packet",
        str(packet),
        "--private",
        str(tmp_path / "private"),
        "--checked",
        str(tmp_path / "checked"),
        "--freeze",
        str(tmp_path / "freeze"),
        "--run",
        str(tmp_path / "run"),
        "--model-url",
        "http://synthetic.invalid/v1/chat/completions",
        "--model-key-file",
        str(tmp_path / "key"),
        "--until",
        "19:00",
    ]
    result = subprocess.run(command, text=True, capture_output=True, env=env)
    calls = [json.loads(line) for line in log.read_text().splitlines()]
    assert not any(
        "ab_score.py" in call[0] or "ab_audit.py" in call[0] for call in calls
    )
    if fail_build:
        assert result.returncode == 23 and len(calls) == 1
    else:
        assert result.returncode == 0 and "paused" in result.stdout
        answers = next(call for call in calls if call[0].endswith("ab_answers.py"))
        assert answers[answers.index("--until") + 1] == "19:00"


def test_fake_relay_stream_binding_without_socket_permission(study, tmp_path):
    key = tmp_path / "key"
    key.write_text("synthetic-only")
    engine_inputs = []

    class Relay:
        def open(self, request, timeout):
            body = json.loads(request.data)
            for field in ("temperature", "seed", "max_tokens", "max_completion_tokens"):
                body.pop(field, None)
            engine_inputs.append(body)
            return stream([chunk("Synthetic repeat output")])

    model = L.StreamModel(
        "http://127.0.0.1:1/v1/chat/completions", key, Native(), 262144, opener=Relay()
    )
    req = R.payload(ab9_config(study), dict(wording="Synthetic preflight"), "treatment")
    assert model(req, 10)["choices"] == model(req, 10)["choices"]
    assert engine_inputs[0] == engine_inputs[1] == req


@pytest.mark.parametrize(
    "field,value",
    [
        ("sampling", dict(temperature=1, top_p=1.0, top_k=1, seed=42)),
        ("reasoning_limit_seconds", 900),
        ("default_output_limit", 2048),
    ],
)
def test_runtime_refuses_generation_policy_that_contradicts_amendment(
    study, field, value
):
    config = ab9_config(study)
    config["generation_policy"][field] = value
    with pytest.raises(ValueError, match="generation policy"):
        S.runtime_check(config)


def test_full_live_entry_with_fake_adapters_prepares_admission_and_192_bound_attempts(
    preparation, monkeypatch
):
    import importlib.metadata
    from scripts.fp import ab_freeze as F
    from scripts.fp import ab_audit as U

    real_version = importlib.metadata.version
    monkeypatch.setattr(
        importlib.metadata,
        "version",
        lambda name: "0.14.0" if name == "tiktoken" else real_version(name),
    )
    P.prepare(
        preparation,
        versions=dict(claude="synthetic-claude/0.0", codex="synthetic-codex/0.0"),
    )
    freeze = preparation.output.parent / "live-freeze"
    digest = F.build(
        preparation.checked,
        preparation.output / "configuration.json",
        {role: preparation.output / role / "inventory.json" for role in P.ROLES},
        freeze,
    )
    manifest, _, config, questions = S.load_freeze(freeze / "manifest.json", digest)
    receipt = preparation.output.parent / "registration.json"
    F.register(freeze / "manifest.json", receipt, digest)
    output = preparation.output.parent / "live-answers"
    bindings = C.load(preparation.private / "bindings.json")
    authority = C.load(bindings["authority_config"])
    database = Path(bindings["state_dir"]) / "reads.sqlite"
    database.parent.mkdir()
    with sqlite3.connect(database) as db:
        db.execute(
            "CREATE TABLE budgets(id TEXT,client TEXT,owner TEXT,project TEXT,cap INTEGER,used INTEGER,counter TEXT,serialization TEXT,active INTEGER)"
        )
        db.execute(
            "CREATE TABLE deliveries(read_id TEXT,budget_id TEXT,tokens INTEGER,rendered_sha256 TEXT)"
        )
        for client in authority["clients"]:
            db.execute(
                "INSERT INTO budgets VALUES(?,?,?,?,?,0,?,?,1)",
                (
                    client["active_budget"]["id"],
                    client["id"],
                    client["owner_scope"],
                    client["project_scope"],
                    6000,
                    config["protocol"]["budget"]["counter"],
                    config["protocol"]["budget"]["renderer_revision"],
                ),
            )
    real_output = subprocess.check_output

    def check_output(argv, **kwargs):
        if argv[:1] == ["git"]:
            return ("1" if argv[2] == str(preparation.pi_root) else "2") * 40 + "\n"
        return real_output(argv, **kwargs)

    monkeypatch.setattr(L.subprocess, "check_output", check_output)
    monkeypatch.setattr(L, "freeze_native", lambda *args: Native())
    monkeypatch.setattr(K, "tokenizer", lambda config: count)
    monkeypatch.setattr(
        L, "authority_session", lambda *args: contextlib.nullcontext(None)
    )
    status = report(copy.deepcopy(config))
    status["engine_config_sha256"] = config["generation_policy"]["engine_config_sha256"]
    monkeypatch.setattr(L, "engine_status", lambda *args: status)
    clients = {c["active_budget"]["id"]: c for c in authority["clients"]}

    class Gateway(PreflightGateway):
        def __init__(self, url, key_file, budget_id):
            arm = (
                "treatment"
                if "coverage" in clients[budget_id]["allowed_tools"]
                else "control"
            )
            super().__init__(config, arm)
            self.budget_id = budget_id

    monkeypatch.setattr(R, "Gateway", Gateway)
    model_calls = []

    class Model:
        def __init__(self, *args):
            pass

        def __call__(self, request, timeout):
            return self.generate(request, timeout, 1024)

        def generate(self, request, timeout, allowance):
            model_calls.append(request)
            return dict(
                choices=[
                    dict(
                        message=dict(role="assistant", content="Synthetic answer"),
                        finish_reason="stop",
                    )
                ],
                usage=dict(answer_tokens=16, completion_tokens=None),
                provider_usage={},
                native_input=Native().context(request, 262144),
                output_cap_reached=False,
            )

    monkeypatch.setattr(L, "StreamModel", Model)

    class Daytime(datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 10, 31, 10, 0, tzinfo=timezone.utc)

    monkeypatch.setattr(R, "datetime", Daytime)
    args = SimpleNamespace(
        manifest=freeze / "manifest.json",
        expected_sha256=digest,
        receipt=receipt,
        output=output,
        until="20:50",
        gateway_bindings=preparation.private / "bindings.json",
        start_gateway=False,
        model_url="http://synthetic.invalid/v1/chat/completions",
        model_key_file=preparation.private / "unread-model-key",
    )
    assert R.live(args) is True
    assert (
        len(model_calls) == 194
    )  # Two synthetic probes, then exactly 192 fresh attempts.
    assert R.live(args) is True
    assert len(model_calls) == 194
    admission = C.load(output / "admission.json")
    assert (
        admission["repeat_outputs_match"] is True
        and admission["effective_generation"]["model_seed"] == 42
    )
    S.write_once(
        output / "authority-deliveries.json", U.export(database, output, digest, config)
    )
    S.seal(output, digest)
    K.audit_answer_inputs(
        freeze / "manifest.json", digest, receipt, output, counter=count
    )


def test_copied_engine_sampling_config_accepts_and_forwards_seed_without_engine():
    scratch = Path(
        "/private/tmp/claude-501/-Users-GaryT-Documents-Work-tools-pi-mind/52e8483c-14b3-41a5-b3ce-1eaab92a447c/scratchpad/strata-serve"
    )
    if not (scratch / "server.py").exists():
        pytest.skip("coordinator source excerpt unavailable; no engine invoked")
    tree = ast.parse((scratch / "server.py").read_text())
    defaults = next(
        n
        for n in tree.body
        if isinstance(n, ast.FunctionDef) and n.name == "sampling_defaults_from_config"
    )
    keys = next(
        n
        for cls in tree.body
        if isinstance(cls, ast.ClassDef)
        for n in cls.body
        if isinstance(n, ast.FunctionDef) and n.name == "sampling_keys"
    )
    keys = copy.deepcopy(keys)
    keys.decorator_list = []
    namespace = dict(
        StrataEngine=SimpleNamespace(projection_key=lambda sampling: ""),
        bias_api=SimpleNamespace(engine_key=lambda bias: ""),
        SAMPLING_ALIASES={
            "repeat_penalty": "repetition_penalty",
            "repeat_last_n": "penalty_last_n",
        },
    )
    module = ast.fix_missing_locations(
        ast.Module(body=[defaults, keys], type_ignores=[])
    )
    exec(compile(module, "<pinned engine sampling functions only>", "exec"), namespace)
    engine = C.load(C.HOME / "ab9/engine-ab12.json")
    sampling = namespace["sampling_defaults_from_config"](engine)
    assert sampling == dict(temperature=0.0, top_p=1.0, top_k=1, seed=42)
    assert " seed=42" in namespace["sampling_keys"](sampling)
    normal = C.load(scratch / "engine.json")
    normal.pop("sampling")
    engine.pop("sampling")
    assert normal == engine


def test_gateway_handshake_does_not_reset_attempt_wall_clock(monkeypatch):
    elapsed = [0.0]
    gateway = R.Gateway("http://synthetic.invalid/mcp", "/never/read/key", "budget")

    def initialize(timeout):
        elapsed[0] = 601.0

    monkeypatch.setattr(R.time, "monotonic", lambda: elapsed[0])
    monkeypatch.setattr(gateway, "initialize", initialize)
    calls = []
    monkeypatch.setattr(gateway, "rpc", lambda *args: calls.append(args))
    with pytest.raises(TimeoutError):
        gateway.call("search", {}, 600)
    assert calls == []
