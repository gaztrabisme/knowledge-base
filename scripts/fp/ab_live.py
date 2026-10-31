"""AB9 operator adapters. No service, tokenizer, subprocess or network work on import."""

import contextlib
from pathlib import Path
import socket
import sqlite3
import subprocess
import sys
import threading
import time
from urllib.parse import urlsplit
import urllib.request

from scripts.fp import ab_study as S
from scripts.fp.ab_study import C, V

REVISION = "engine-sampling+visible-stream-cap/ab9-v1"


def enabled(config):
    return config.get("generation_policy", {}).get("revision") == REVISION


def function_tools(tools):
    return [
        dict(
            type="function",
            function=dict(
                name=t["name"],
                description=t.get("description", ""),
                parameters=t["inputSchema"],
            ),
        )
        for t in tools
    ]


class NativeTokenizer:
    """Use the engine's own Python tokenizer and exact OpenAI prompt encoder, without an engine.

    `root` is the frozen Strata source tree, including serve/ and tools/.
    No Engine/Service constructor, GPU load or model call is performed.
    """

    def __init__(self, root, tokenizer_dir, config):
        root, tokenizer_dir = Path(root), Path(tokenizer_dir)
        sys.dont_write_bytecode = True
        sys.path[:0] = [str(root / "tools"), str(root)]
        from serve import server
        import strata_tokenizer as ST

        C.require(
            Path(server.__file__).resolve() == (root / "serve/server.py").resolve()
            and Path(ST.__file__).resolve()
            == (root / "tools/strata_tokenizer.py").resolve(),
            "native encoder import escaped frozen source tree",
        )

        vocab = C.load(tokenizer_dir / "vocab.json")
        tokens = [None] * len(vocab)
        for token, index in vocab.items():
            tokens[index] = token
        self.tok = ST.Tokenizer(
            tokens,
            (tokenizer_dir / "merges.txt").read_text().split("\n"),
            C.load(tokenizer_dir / "token_type.json"),
        )
        self.server = server
        svc = server.Service.__new__(server.Service)
        svc.tok = self.tok
        svc.template = server.ChatTemplate(tokenizer_dir / "chat_template.jinja")
        svc.literals = server.literal_tags(getattr(self.tok, "control_tokens", ()))
        svc.effort_end = config.get("effort_position") == "end"
        C.require(
            not config.get("mcp") and not config.get("before_load"),
            "engine adds unpinned input/effects",
        )
        self.svc = svc

    def __call__(self, text):
        return len(self.tok.encode(text, parse_special=False))

    def context(self, request, context_limit):
        messages, tools, kwargs = self.server.openai_to_messages(request)
        ids = self.svc.encode_prompt(messages, tools, kwargs)
        return dict(
            input_sha256=C.sha(C.encoded(request)),
            input_tokens=len(ids),
            clipped=False,
            context_limit=context_limit,
            encoder="strata.Service.encode_prompt",
        )


def freeze_native(freeze, config):
    paths = config["generation_policy"]["native"]
    engine_path = V.local_file(freeze, paths["engine_config"])
    engine_config = C.load(engine_path)
    C.require(
        V.digest(engine_path) == config["generation_policy"]["engine_config_sha256"]
        and engine_config["sampling"] == config["generation_policy"]["sampling"],
        "native engine config pin differs",
    )
    return NativeTokenizer(
        V.local_file(freeze, paths["server"]).parents[1],
        V.local_file(freeze, paths["vocab"]).parent,
        engine_config,
    )


def engine_status(argv, runner=None):
    C.require(
        isinstance(argv, list) and argv and all(isinstance(s, str) for s in argv),
        "status argv required",
    )
    result = (runner or subprocess.run)(
        argv,
        input="",
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=True,
        timeout=45,
    )
    return V.decode(result.stdout)


def validate_status(report, config):
    policy = config["generation_policy"]
    C.require(
        report["engine_config_sha256"] == policy["engine_config_sha256"],
        "running engine config differs",
    )
    props = report["props"]
    settings = props["default_generation_settings"]
    params = settings["params"]
    C.require(
        props["model_alias"] == config["protocol"]["answer_model"]["id"]
        and props.get("is_sleeping") is False
        and settings["n_ctx"] >= 32768,
        "engine/model/native context unavailable",
    )
    C.require(
        params == dict(policy["sampling"], n_predict=-1),
        "effective sampling/output defaults differ",
    )
    C.require(not report.get("shared_settings"), "shared Chat settings must be empty")
    C.require(
        C.sha(props["chat_template"])
        == config["protocol"]["answer_model"]["chat_template_sha256"],
        "running chat template differs",
    )
    return settings["n_ctx"]


class StreamModel:
    def __init__(self, url, key_file, native, context_limit, *, opener=None):
        parsed = urlsplit(url)
        C.require(
            parsed.scheme in ("http", "https")
            and parsed.hostname
            and not parsed.username
            and not parsed.query
            and parsed.path == "/v1/chat/completions",
            "invalid fixed model route",
        )
        self.url, self.key_file, self.native, self.context_limit = (
            url,
            Path(key_file),
            native,
            context_limit,
        )
        self.opener = opener

    def __call__(self, request, timeout):
        return self.generate(request, timeout, 1024)

    def generate(self, request, timeout, allowance):
        from scripts.fp.ab_answers import NoRedirect

        began = time.monotonic()
        C.require(0 < allowance <= 1024, "invalid visible allowance")
        native = self.native.context(request, self.context_limit)
        from scripts.fp.ab_answers import ProtocolViolation

        if not (
            native["clipped"] is False
            and native["input_tokens"] + 1024 + 8 <= self.context_limit
        ):
            raise ProtocolViolation("native full context does not fit")
        C.require(
            request.get("stream") is True
            and not any(
                k in request
                for k in (
                    "temperature",
                    "seed",
                    "max_tokens",
                    "max_completion_tokens",
                    "top_p",
                    "top_k",
                )
            ),
            "sampling/limits belong to engine and stream counter",
        )
        key = self.key_file.read_text().strip()
        C.require(key and "\n" not in key, "invalid private model key")
        req = urllib.request.Request(
            self.url,
            C.encoded(request).encode(),
            {
                "Authorization": "Bearer " + key,
                "Content-Type": "application/json",
                "Accept": "text/event-stream",
            },
        )
        opener = self.opener or urllib.request.build_opener(
            urllib.request.ProxyHandler({}), NoRedirect()
        )
        available = timeout - (time.monotonic() - began)
        if available <= 0:
            raise TimeoutError("native encoding consumed attempt deadline")
        with opener.open(req, timeout=available) as response:
            # A wall-clock watchdog also stops a peer that sends endless reasoning/keepalives.
            sock = getattr(
                getattr(getattr(response, "fp", None), "raw", None), "_sock", None
            )

            def interrupt():
                if sock:
                    with contextlib.suppress(OSError):
                        sock.shutdown(socket.SHUT_RDWR)

            timer = threading.Timer(
                max(0.001, timeout - (time.monotonic() - began)), interrupt
            )
            timer.daemon = True
            timer.start()
            try:
                result = collect_stream(
                    response,
                    self.native,
                    allowance,
                    deadline=began + timeout,
                    cancel=interrupt,
                )
            finally:
                timer.cancel()
        result["native_input"] = native
        return result


def collect_stream(response, counter, allowance, *, deadline, cancel=lambda: None):
    """Count the whole visible prefix, not each SSE fragment (BPE can merge fragments).

    Stop reading immediately at the cap, discard any excess fragment suffix and
    close the HTTP stream. Reasoning and tool JSON are retained separately.
    """
    content, reasoning, calls, finish, usage = "", "", {}, None, {}
    total_bytes, capped, done = 0, False, False
    try:
        while True:
            if time.monotonic() >= deadline:
                raise TimeoutError("answer wall-clock deadline")
            line = response.readline(2 * 1024 * 1024 + 1)
            if not line:
                break
            total_bytes += len(line)
            C.require(
                len(line) <= 2 * 1024 * 1024 and total_bytes <= 32 * 1024 * 1024,
                "oversized model stream",
            )
            if not line.startswith(b"data:"):
                continue
            data = line[5:].strip()
            if data == b"[DONE]":
                done = True
                break
            chunk = V.decode(data.decode())
            C.require("error" not in chunk, "engine stream error")
            if chunk.get("usage"):
                usage = chunk["usage"]
            for choice in chunk.get("choices", []):
                C.require(choice.get("index", 0) == 0, "multiple model choices")
                delta = choice.get("delta", {})
                reasoning += (
                    delta.get("reasoning_content") or delta.get("reasoning") or ""
                )
                for call in delta.get("tool_calls", []):
                    index = call["index"]
                    target = calls.setdefault(
                        index,
                        dict(
                            id="", type="function", function=dict(name="", arguments="")
                        ),
                    )
                    if call.get("id"):
                        target["id"] = call["id"]
                    for field in ("name", "arguments"):
                        target["function"][field] += (
                            call.get("function", {}).get(field) or ""
                        )
                content += delta.get("content") or ""
                if counter(content) >= allowance:
                    # Prefix search is conservative; no monotonic BPE-count assumption.
                    if counter(content) > allowance:
                        prefix = ""
                        for character in content:
                            if counter(prefix + character) > allowance:
                                break
                            prefix += character
                        content = prefix
                    capped, finish = True, "length"
                    cancel()
                    break
                finish = choice.get("finish_reason") or finish
            if capped:
                break
        if time.monotonic() >= deadline:
            raise TimeoutError("answer wall-clock deadline")
        C.require(done or capped, "truncated SSE response")
        message = dict(role="assistant", content=content or None)
        if calls and not capped:
            C.require(
                sorted(calls) == list(range(len(calls))), "tool stream indices differ"
            )
            message["tool_calls"] = [calls[k] for k in sorted(calls)]
        return dict(
            choices=[dict(index=0, message=message, finish_reason=finish)],
            usage=dict(
                completion_tokens=usage.get("completion_tokens"),
                answer_tokens=counter(content),
            ),
            provider_usage=usage,
            reasoning_content=reasoning,
            output_cap_reached=capped,
            stream_closed_at_cap=capped,
        )
    finally:
        response.close()


def binding_gate(bindings, questions, config, freeze):
    """Private credentials must match every authority client and the frozen public policy."""
    authority = C.load(bindings["authority_config"])
    C.require(
        C.sha(C.encoded(bindings)) == config["bindings_sha256"]
        and C.sha(C.encoded(authority)) == config["authority_config_sha256"],
        "private binding/authority policy differs from freeze",
    )
    C.require(
        authority["index_snapshot"] == config["snapshots"]["index_snapshot"]
        and authority["graph"]["snapshot"] == config["snapshots"]["graph_snapshot"],
        "private snapshots differ",
    )
    C.require(
        authority["state_dir"] == bindings["state_dir"]
        and authority["graph"]["database"] == bindings["graph_database"],
        "private authority paths differ",
    )
    clients = {c["id"]: c for c in authority["clients"]}
    schedule = S.schedule(questions)
    C.require(
        set(bindings["records"]) == {r["record_id"] for r in schedule},
        "private binding set differs",
    )
    budgets, identities, credentials = set(), set(), set()
    for row in [*schedule, *[dict(record_id="preflight-" + a, arm=a) for a in S.ARMS]]:
        binding = (
            bindings["preflight"][row["arm"]]
            if row["record_id"].startswith("preflight-")
            else bindings["records"][row["record_id"]]
        )
        client = clients[binding["client_id"]]
        key = Path(binding["key_file"]).read_text().strip()
        C.require(
            client["token_sha256"] == C.sha(key) and key not in credentials,
            "private credential/identity differs",
        )
        C.require(
            client["id"] not in identities
            and client["active_budget"] == dict(id=binding["budget_id"], cap=6000)
            and binding["budget_id"] not in budgets,
            "budget or client reused",
        )
        C.require(
            client["allowed_tools"]
            == [t["function"]["name"] for t in config["tools"][row["arm"]]]
            and client["privacy_scope"] == config["snapshots"]["privacy_scope"]
            and not client.get("memory"),
            "private permissions differ",
        )
        budgets.add(binding["budget_id"])
        identities.add(client["id"])
        credentials.add(key)
    C.require(set(clients) == identities, "unexpected authority client")
    C.require(
        C.artifact(
            Path(bindings["graph_database"]), Path(bindings["graph_database"]).parent
        )["sha256"]
        == config["live_pins"]["graph_database_sha256"],
        "private graph bytes differ",
    )
    for pin in config["live_pins"]["files"]:
        path = Path(pin["path"])
        C.require(
            path.is_file()
            and V.digest(path) == pin["sha256"]
            and path.stat().st_size == pin["bytes"],
            "live source/index/adapter pin drift",
        )
    for repo, commit in config["live_pins"]["commits"].items():
        actual = subprocess.check_output(
            ["git", "-C", repo, "rev-parse", "HEAD"], text=True
        ).strip()
        C.require(actual == commit, "live checkout commit drift")
    return authority


def budgets_gate(bindings, config, answers):
    """Inspect the authority read-only. No lazy allocation, reset or evidence read."""
    routes = [*bindings["records"].values(), *bindings["preflight"].values()]
    with sqlite3.connect(
        (Path(bindings["state_dir"]) / "reads.sqlite").resolve().as_uri() + "?mode=ro",
        uri=True,
    ) as db:
        db.row_factory = sqlite3.Row
        for route in routes:
            row = db.execute(
                "SELECT * FROM budgets WHERE id=?", (route["budget_id"],)
            ).fetchone()
            C.require(
                row is not None
                and row["client"] == route["client_id"]
                and row["cap"] == 6000
                and row["active"] == 1
                and row["counter"] == config["protocol"]["budget"]["counter"]
                and row["serialization"]
                == config["protocol"]["budget"]["renderer_revision"],
                "authority has missing or incompatible bound budget",
            )
        for record_id, route in bindings["records"].items():
            row = db.execute(
                "SELECT used FROM budgets WHERE id=?", (route["budget_id"],)
            ).fetchone()
            if not (Path(answers) / "records" / record_id / "start.json").exists():
                C.require(row["used"] == 0, "unstarted study budget already consumed")


@contextlib.contextmanager
def authority_session(bindings, start, *, popen=None):
    """Connect to an operator authority, or own one process for this session only."""
    process = None
    if start:
        process = (popen or subprocess.Popen)(
            bindings["start_argv"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
    try:
        yield process
    finally:
        if process:
            process.terminate()
            try:
                process.wait(timeout=30)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
