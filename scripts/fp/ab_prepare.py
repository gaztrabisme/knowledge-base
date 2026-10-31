#!/usr/bin/env python3
"""Prepare public freeze inputs and separate private authority bindings; no model calls.

The input JSON supplies protocol/asset metadata, exact MCP tool schemas, source
and v10 dependencies, private KB launch, and independently accepted isolation.
No environment credential, user config or default model endpoint is consulted.
"""

import argparse
import copy
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_freeze as F
from scripts.fp import ab_live as L
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C, V

ROLES = ("source_snapshot", "baseline", "graph_snapshot", "gateway_contract")
ACCEPTANCE = dict(
    known_present_cases=12,
    false_absences=0,
    incomplete_cases=12,
    correct_unknowns=12,
    invalid_locators=0,
    silent_truncation=False,
)


def cli_versions(runner=None):
    return {
        name: (runner or subprocess.run)(
            [name, "--version"],
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=30,
        ).stdout.strip()
        for name in ("claude", "codex")
    }


def commit_files(root, commit, prefix):
    C.require(re.fullmatch("[a-f0-9]{40}", commit), "full commit required")
    actual = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
    ).strip()
    C.require(actual == commit, "named checkout differs from supplied commit")
    names = subprocess.check_output(
        ["git", "-C", str(root), "ls-tree", "-r", "--name-only", commit, "--", prefix],
        text=True,
    ).splitlines()
    C.require(names, "no commit dependencies")
    result = []
    for name in names:
        path = root / name
        expected = subprocess.check_output(
            ["git", "-C", str(root), "show", commit + ":" + name]
        )
        C.require(
            path.is_file() and path.read_bytes() == expected,
            "live committed dependency dirty or missing",
        )
        result.append((path, name))
    return result


def prepare(args, *, versions=None):
    output, private = args.output.resolve(), args.private.resolve()
    C.require(
        not private.is_relative_to(output) and not output.is_relative_to(private),
        "public and private roots must be disjoint",
    )
    C.require(
        not (output / "prepared.json").exists(),
        "preparation already complete; reuse it unchanged",
    )
    spec = C.load(args.inputs)
    config = copy.deepcopy(spec["configuration"])
    S.clean_secrets(config)
    C.require(
        isinstance(config.get("model_route"), str) and config["model_route"],
        "explicit approved relay model_route required",
    )
    C.require(
        "developer_knowledge_v10" in config["snapshots"]["index_snapshot"]
        and "v11" not in config["snapshots"]["index_snapshot"],
        "study requires v10 index",
    )
    questions = V.rows(args.checked / "questions.jsonl")
    summary = C.load(args.checked / "review-summary.json")
    C.require(
        summary["state"] == "checked-draft"
        and summary["accepted"] == 96
        and summary["unresolved"] == 0
        and not summary["issues"]
        and len(questions) == 96,
        "checked label folder required",
    )
    # Label semantics remain the label checker's responsibility; preparation reads no labels.
    receipt = C.load(args.graph_receipt)
    C.require(
        receipt["acceptance"] == ACCEPTANCE
        and receipt["snapshot"] == config["snapshots"]["graph_snapshot"],
        "graph acceptance differs",
    )
    graph_hash = V.digest(args.graph_database)
    C.require(
        receipt["database_sha256"] == graph_hash,
        "graph receipt does not bind database bytes",
    )
    checkpoints = C.load(args.checkpoint_hashes)
    C.require(
        checkpoints.get("files")
        and all(
            re.fullmatch("[a-f0-9]{64}", f["sha256"])
            and type(f["bytes"]) is int
            and f["bytes"] > 0
            for f in checkpoints["files"]
        ),
        "coordinator checkpoint hash inventory required",
    )
    S.clean_secrets(checkpoints)
    normal = C.load(args.engine_config)
    engine = copy.deepcopy(normal)
    engine["sampling"] = dict(temperature=0, top_p=1.0, top_k=1, seed=42)
    C.require(engine["model_name"] == "swift-1.5-iq3_s", "unexpected engine model")
    S.clean_secrets(engine)
    output.mkdir(parents=True, exist_ok=True)
    dependencies = {role: [] for role in ROLES}
    live_files = []

    def add(role, source, name, *, live=False):
        target = output / role / name
        C.require(
            not target.exists() or target.read_bytes() == Path(source).read_bytes(),
            "inventory path collision",
        )
        F.copy_file(source, target)
        dependencies[role].append(C.artifact(target, output / role))
        if live:
            live_files.append(
                dict(
                    path=str(Path(source).resolve()),
                    sha256=V.digest(source),
                    bytes=Path(source).stat().st_size,
                )
            )
        return target

    for role in ("source_snapshot", "baseline"):
        C.require(
            spec["pin_inputs"].get(role),
            "source and v10 dependencies must be enumerated",
        )
        for item in spec["pin_inputs"][role]:
            C.require(
                not Path(item["name"]).is_absolute()
                and ".." not in Path(item["name"]).parts,
                "inventory path escape",
            )
            add(role, Path(item["path"]), item["name"], live=True)
    for prefix in (
        "packages/gateway/src",
        "packages/gateway/contracts",
        "packages/gateway/bin",
        "packages/gateway/package.json",
    ):
        for source, name in commit_files(args.pi_root, args.pi_mind_commit, prefix):
            add("gateway_contract", source, "pi-mind/" + name, live=True)
    for prefix in ("sandbox/agent", "sandbox/engine"):
        for source, name in commit_files(args.pi_root, args.pi_mind_commit, prefix):
            if source.name.startswith(("test-", "accept-")) or source.suffix == ".md":
                continue
            add("gateway_contract", source, "pi-mind/" + name, live=True)
    # Bind actual graph/search implementation, never query graph rows.
    for prefix in ("knowledge_base/graph", "knowledge_base/evidence.py"):
        for source, name in commit_files(args.kb_root, args.kb_commit, prefix):
            add("graph_snapshot", source, "kb/" + name, live=True)
    for name in ("package.json", "package-lock.json"):
        for source, relative in commit_files(args.pi_root, args.pi_mind_commit, name):
            add("gateway_contract", source, "pi-mind/" + relative, live=True)
    # Entire Python engine frontend/tokenizer source closure; no imports or calls here.
    for prefix in ("serve", "tools"):
        C.require(
            (args.engine_root / prefix).is_dir(),
            "full engine source tree required (scratch excerpt is insufficient)",
        )
        for source in sorted((args.engine_root / prefix).rglob("*")):
            if source.is_file() and source.suffix in (".py", ".jinja"):
                add(
                    "baseline",
                    source,
                    "engine/" + str(source.relative_to(args.engine_root)),
                )
    for name in ("vocab.json", "merges.txt", "token_type.json", "chat_template.jinja"):
        add("baseline", args.tokenizer / name, "tokenizer/" + name)
    C.require(
        (output / "baseline/engine/serve/server.py").is_file()
        and (output / "baseline/engine/tools/strata_tokenizer.py").is_file(),
        "native encoder sources missing",
    )
    config["protocol"]["answer_model"]["chat_template_sha256"] = V.digest(
        args.tokenizer / "chat_template.jinja"
    )
    config["protocol"]["execution"].update(
        model_seed=42, python_version=".".join(map(str, sys.version_info[:3]))
    )
    engine_path = output / "baseline/engine-ab12.json"
    S.write_once(engine_path, engine)
    dependencies["baseline"].append(C.artifact(engine_path, output / "baseline"))
    add("baseline", args.engine_config, "engine-normal.json")
    add("baseline", args.checkpoint_hashes, "checkpoint-hashes.json")
    # This launcher retains the accepted disconnected/paused policy installation.
    # Only an additional read-only config mount is added to the compose command.
    runtime = output / "runtime"
    F.copy_file(engine_path, runtime / "engine-ab12.json")
    F.copy_file(C.ROOT / "scripts/fp/ab_engine_status.py", runtime / "engine-status.py")
    override = (
        'services:\n  engine:\n    command: ["--engine", "strata", "--config", '
        '"/opt/sandbox/engine-ab12.json", "--host", "0.0.0.0", "--port", "8081"]\n'
        "    volumes:\n      - type: bind\n        source: ./engine-ab12.json\n"
        "        target: /opt/sandbox/engine-ab12.json\n        read_only: true\n"
        "        bind: {create_host_path: false}\n"
        "      - type: bind\n        source: ./engine-status.py\n"
        "        target: /opt/ab9/engine-status.py\n        read_only: true\n"
        "        bind: {create_host_path: false}\n"
    )
    (runtime / "compose.ab12.yaml").write_text(override)
    start = (args.pi_root / "sandbox/engine/start.sh").read_text()
    needle = 'source "$(dirname "$0")/common.sh"\n'
    C.require(start.count(needle) == 1, "accepted engine launcher changed")
    (runtime / "start-ab12.sh").write_text(
        start.replace(
            needle,
            needle
            + 'compose() { docker compose -f "$ROOT/compose.yaml" -f "$ROOT/compose.ab12.yaml" "$@"; }\n',
        )
    )
    for source in runtime.iterdir():
        add("baseline", source, "runtime/" + source.name)
    add("graph_snapshot", args.graph_database, "graph.duckdb", live=True)
    add("graph_snapshot", args.graph_receipt, "acceptance-receipt.json")
    acceptance = C.load(spec["isolation_acceptance"])
    S.clean_secrets(acceptance)
    C.require(
        all(
            acceptance.get(k) is True
            for k in ("sandbox_isolation", "reviewer_isolation", "no_bypass")
        ),
        "independent isolation acceptance required",
    )
    accepted = add(
        "gateway_contract",
        Path(spec["isolation_acceptance"]),
        "isolation-acceptance.json",
    )
    C.require(
        acceptance.get("files"), "isolation acceptance must bind tested code/policies"
    )
    S.verify_inventory(Path(spec["isolation_acceptance"]).parent, acceptance)
    for item in acceptance["files"]:
        add(
            "gateway_contract",
            V.local_file(Path(spec["isolation_acceptance"]).parent, item["path"]),
            item["path"],
        )
    config["isolation_acceptance"] = dict(
        C.artifact(accepted, output / "gateway_contract"),
        path="pins/gateway_contract/isolation-acceptance.json",
    )
    # Preserve curator/checker assets and their historical CLI versions.
    for lane in V.reviewer_records(config["protocol"]):
        if lane in config["protocol"]["reviewers"]["answer_reviewers"]:
            continue
        for item in [*lane["prompt_files"], lane["output_schema"]]:
            source = V.local_file(args.inputs.parent.resolve(), item["path"])
            C.require(
                C.artifact(source, args.inputs.parent.resolve()) == item,
                "historical reviewer asset drift",
            )
            F.copy_file(source, output / item["path"])
    versions = versions or cli_versions()
    C.require(
        all(versions.get(n) for n in ("claude", "codex")), "CLI versions required"
    )
    for role in ("source_curator", "source_checker"):
        historical = config["protocol"]["reviewers"][role]
        cli = "claude" if historical["lane"] == S.LANES[0] else "codex"
        C.require(
            historical["cli_version"] == versions[cli],
            "reviewer CLI version drift since checked labels",
        )
    config["reviewer_transports"] = {}
    for lane in config["protocol"]["reviewers"]["answer_reviewers"]:
        name = lane["lane"]
        native = "claude" if name == S.LANES[0] else "codex"
        lane["cli_version"] = versions[native]
        lane["prompt_files"] = []
        for asset in ("score.txt", "reconcile.txt", "grade.schema.json"):
            target = output / "reviewers" / name / asset
            F.copy_file(S.ASSETS / asset, target)
            pin = C.artifact(target, output)
            if asset.endswith(".json"):
                lane["output_schema"] = pin
            else:
                lane["prompt_files"].append(pin)
        config["reviewer_transports"][name] = dict(
            argv=[
                sys.executable,
                str(C.ROOT / "scripts/fp/ab_reviewer.py"),
                "--lane",
                name,
                "--cli-version",
                versions[native],
                "--timeout",
                "1800",
            ],
            cli_version=versions[native],
            model_id=V.REVIEWER_MODELS[name][0],
            isolation_accepted=True,
            timeout_seconds=1845,
        )
    config["generation_policy"] = dict(
        revision=L.REVISION,
        sampling=engine["sampling"],
        engine_config_sha256=V.digest(engine_path),
        status_argv=spec["engine_status_argv"],
        output_limit_method="streamed visible text; engine tokenizer; close at 1024; cumulative across turns",
        reasoning_limit_seconds=600,
        default_output_limit=None,
        native=dict(
            server="pins/baseline/engine/serve/server.py",
            vocab="pins/baseline/tokenizer/vocab.json",
            engine_config="pins/baseline/engine-ab12.json",
        ),
    )
    config.update(
        live_settings_conflict=False,
        memory_writes=False,
        image_reads=0,
        hyde_passage="",
        answer_instructions=(S.ASSETS / "answer.txt").read_text(),
    )
    config["live_pins"] = dict(
        files=live_files,
        graph_database_sha256=graph_hash,
        commits={
            str(args.pi_root.resolve()): args.pi_mind_commit,
            str(args.kb_root.resolve()): args.kb_commit,
        },
    )
    S.runtime_check(config)
    from scripts.fp import ab_answers as R

    engine_args = engine["args"]
    context_limit = int(engine_args[engine_args.index("--max-context") + 1])
    native = L.NativeTokenizer(
        args.engine_root.resolve(), args.tokenizer.resolve(), engine
    )
    config["native_context_preparation"] = []
    for arm in S.ARMS:
        request = R.capacity_request(config, arm)
        proof = native.context(request, context_limit)
        C.require(
            proof["clipped"] is False
            and proof["input_sha256"] == C.sha(C.encoded(request))
            and proof["input_tokens"] + 1032 <= context_limit,
            "pre-freeze native context does not fit",
        )
        config["native_context_preparation"].append(dict(arm=arm, **proof))
    S.clean_secrets(config)
    for role in ROLES:
        inventory = dict(
            files=dependencies[role],
            pi_mind_commit=args.pi_mind_commit,
            kb_commit=args.kb_commit,
        )
        if role == "graph_snapshot":
            inventory["acceptance"] = ACCEPTANCE
        S.write_once(output / role / "inventory.json", inventory)
    # Credentials are generated only after all public inputs have passed.
    private.mkdir(parents=True, exist_ok=True, mode=0o700)
    private.chmod(0o700)
    gateway = copy.deepcopy(spec["gateway"])
    C.require(
        isinstance(gateway.get("kb"), dict)
        and isinstance(gateway["kb"].get("command"), str)
        and isinstance(gateway["kb"].get("args"), list),
        "explicit pinned KB launch required; no user-config fallback",
    )
    C.require(
        gateway.get("port")
        and 0 < gateway["port"] < 65536
        and not gateway.get("clients"),
        "private gateway port/clients invalid",
    )
    gateway.update(
        state_dir=str(private / "authority"),
        index_snapshot=config["snapshots"]["index_snapshot"],
        graph=dict(
            database=str(args.graph_database.resolve()),
            snapshot=config["snapshots"]["graph_snapshot"],
            python=gateway["python"],
        ),
        clients=[],
    )
    bindings = dict(
        records={},
        preflight={},
        state_dir=gateway["state_dir"],
        graph_database=gateway["graph"]["database"],
        authority_config=str(private / "gateway.json"),
        url=f"http://127.0.0.1:{gateway['port']}/mcp",
        start_argv=[
            "node",
            str(C.ROOT / "scripts/fp/ab_gateway_authority.mjs"),
            str(args.pi_root.resolve()),
            str(private / "gateway.json"),
        ],
    )
    for row in [
        *S.schedule(questions),
        *[dict(record_id="preflight-" + a, arm=a) for a in S.ARMS],
    ]:
        rid, arm = row["record_id"], row["arm"]
        identity = "ab9-" + rid
        key_file = private / "keys" / rid
        key_file.parent.mkdir(exist_ok=True, mode=0o700)
        if key_file.exists():
            key = key_file.read_text().strip()
            C.require(
                re.fullmatch("[a-f0-9]{64}", key),
                "interrupted private credential write",
            )
        else:
            key = secrets.token_hex(32)
            with key_file.open("x") as stream:
                os.chmod(key_file, 0o600)
                stream.write(key + "\n")
        binding = dict(client_id=identity, budget_id=identity, key_file=str(key_file))
        gateway["clients"].append(
            dict(
                id=identity,
                token_sha256=C.sha(key),
                owner_scope=gateway["source_owner"],
                project_scope=gateway["source_project"],
                privacy_scope=config["snapshots"]["privacy_scope"],
                active_budget=dict(id=identity, cap=6000),
                allowed_tools=[t["function"]["name"] for t in config["tools"][arm]],
            )
        )
        if rid.startswith("preflight-"):
            bindings["preflight"][arm] = binding
        else:
            bindings["records"][rid] = binding
    for name, value in (("gateway.json", gateway), ("bindings.json", bindings)):
        C.write(private / name, value)
        (private / name).chmod(0o600)
    # Hash the exact private policy/launch/mapping without publishing its contents.
    # The bindings contain credential file paths; the authority contains only key hashes.
    config["authority_config_sha256"] = C.sha(C.encoded(gateway))
    config["bindings_sha256"] = C.sha(C.encoded(bindings))
    S.clean_secrets(config)
    S.write_once(output / "configuration.json", config)
    S.write_once(
        output / "prepared.json",
        dict(
            at=S.now(),
            configuration_sha256=V.digest(output / "configuration.json"),
            cli_versions=versions,
            question_sha256=V.digest(args.checked / "questions.jsonl"),
        ),
    )
    return config, bindings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in (
        "inputs",
        "checked",
        "output",
        "private",
        "pi-root",
        "kb-root",
        "graph-database",
        "graph-receipt",
        "engine-config",
        "engine-root",
        "tokenizer",
        "checkpoint-hashes",
    ):
        parser.add_argument("--" + name, type=Path, required=True)
    for name in ("pi-mind-commit", "kb-commit"):
        parser.add_argument("--" + name, required=True)
    args = parser.parse_args()
    try:
        prepare(args)
        print(
            "Prepared public configuration and four inventories; private bindings stored separately."
        )
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError):
        parser.exit(
            1,
            "AB9 preparation refused: missing, dirty or inconsistent named inputs (no contents echoed).\n",
        )


if __name__ == "__main__":
    main()
