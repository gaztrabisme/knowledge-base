"""Inspect the exact pinned Mach-O bytes for P6k; never launch the CLI."""
import hashlib
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
VARIABLES = [
    'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC', 'DISABLE_NON_ESSENTIAL_MODEL_CALLS',
    'DISABLE_TELEMETRY', 'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK',
    'CLAUDE_CODE_CLASSIFIER_SUMMARY', 'CLAUDE_CODE_DISABLE_THINKING',
    'CLAUDE_CODE_DISABLE_TERMINAL_TITLE', 'CLAUDE_CODE_DISABLE_REFUSAL_RETRY',
    'CLAUDE_CODE_NO_MODEL_FALLBACK', 'CLAUDE_CODE_MAX_RETRIES',
    'CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES', 'CLAUDE_CODE_MAX_CONTEXT_TOKENS',
    'CLAUDE_CODE_MAX_TURNS', 'CLAUDE_CODE_SIMPLE',
]
MARKERS = [
    ('traffic_and_telemetry', b'function vjt(){', 900),
    ('classifier_surfaces', b'function $8s(e){', 1500),
    ('classifier_switch', b'function j8s(e){', 650),
    ('classifier_request', b'querySource:"agent_classifier"', 1100),
    ('classifier_prompt', b'A user kicked off a Claude Code agent', 700),
    ('stream_fallback_guard', b'hl=(k("tengu_watchdog_skip_nonstreaming_fallback"', 1500),
    ('fallback_decision', b'function FCe(e,n,r){', 350),
    ('turn_environment', b'function X5s(e){', 350),
    ('output_recovery_limit', b'var xr=3,ym=', 700),
    ('output_recovery', b'if(b!==void 0&&(Bd(b)||Ln)){', 1100),
    ('thinking_only_recovery', b'let ce=b?.message.stop_reason??On;', 1000),
    ('thinking_request_guard', b'Nw=a.CLAUDE_CODE_DISABLE_THINKING', 950),
    ('context_override', b'function Iv(){if(Ne(process.env.DISABLE_COMPACT))', 480),
    ('local_token_estimate', b'function Kc(e,n=4){', 1300),
    ('shared_attempt_budget', b'function rRn(e,n){', 1800),
]


def main():
    binary = Path(shutil.which('claude')).resolve()
    data = binary.read_bytes()
    profile = json.loads((ROOT / 'knowledge_base/graph/profile.json').read_text())
    sha = hashlib.sha256(data).hexdigest()
    assert sha == profile['cli_sha256']
    excerpts = []
    for label, marker, length in MARKERS:
        offset = data.find(marker, 210_000_000)
        assert offset >= 0, label
        excerpts.append(dict(label=label, byte_offset=offset,
                             excerpt=data[offset:offset + length].decode()))
    variables = []
    for name in VARIABLES:
        offsets = [m.start() for m in re.finditer(re.escape(name.encode()), data)]
        variables.append(dict(name=name, matches=len(offsets), byte_offsets=offsets))
    inventory = sorted({m.group().decode() for m in re.finditer(
        rb'\b(?:CLAUDE_CODE_[A-Z0-9_]+|DISABLE_[A-Z0-9_]+)\b', data[210_000_000:])})
    path = ROOT / 'research/FP/units/P6k-static.json'
    assert not path.exists(), 'Refusing to overwrite static evidence'
    path.write_text(json.dumps(dict(
        schema_version='fp-P6k-static/v1', cli_path=str(binary), cli_sha256=sha,
        method='Read exact pinned Mach-O file bytes; offsets refer to the complete file; no binary execution.',
        limitation='Scoped byte inspection is not an exhaustive reachability or universal absence proof.',
        variables=variables, environment_name_inventory=inventory, excerpts=excerpts), indent=2) + '\n')
    print(f'{path.relative_to(ROOT)}: {len(excerpts)} excerpts, {len(inventory)} names')


if __name__ == '__main__':
    main()
