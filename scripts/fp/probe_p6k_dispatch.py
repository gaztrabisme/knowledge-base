"""P6k environment-only passes over the unchanged P6j fixture and execute call.

Only the subprocess environment and passive request-body logging are extended.
No adapter, prompt, executable, scenario, response or production timeout changes.
"""
import argparse
from datetime import datetime, timezone
import io
import json
import os
from pathlib import Path
import subprocess
from unittest.mock import patch

import probe_p6j_dispatch as p6j

ROOT = p6j.ROOT
UNITS = ROOT / 'research/FP/units'
PASSES = {
    'baseline': {},
    'essential': {'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC': '1'},
    'telemetry': {'DISABLE_TELEMETRY': '1'},
    'fallback': {'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK': '1'},
    'essential-fallback': {
        'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC': '1',
        'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK': '1'},
    'essential-fallback-thinking': {
        'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC': '1',
        'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK': '1',
        'CLAUDE_CODE_DISABLE_THINKING': '1'},
}
CANDIDATES = set().union(*(set(v) for v in PASSES.values())) | {
    'DISABLE_NON_ESSENTIAL_MODEL_CALLS'}


class CapturingHandler(p6j.Handler):
    def do_POST(self):
        # Give the original handler the identical bytes and let it choose every
        # response. No request is denied or rewritten by this observer.
        raw = self.rfile.read(int(self.headers.get('Content-Length', '0')))
        try:
            body = json.loads(raw)
        except ValueError:
            body = {}
        if 'metadata' in body:
            body['metadata'] = {key: {'redacted_sha256': p6j.digest(p6j.encoded(value))}
                                for key, value in body['metadata'].items()}
        self.server.record(kind='request_body', body_sha256=p6j.digest(raw),
                           body=body, redactions='metadata values only; headers never read/logged')
        original = self.rfile
        try:
            self.rfile = io.BytesIO(raw)
            super().do_POST()
        finally:
            self.rfile = original


def run_pass(name, tokenizer):
    extra = PASSES[name]
    evidence_path = UNITS / f'P6k-{name}-evidence.json'
    log = UNITS / f'P6k-{name}-provider.jsonl'
    if evidence_path.exists() or log.exists():
        raise SystemExit(f'Refusing to overwrite evidence for {name}')
    assert not (CANDIDATES & os.environ.keys()), 'Candidate variable inherited; start with a clean candidate environment'
    profile, evidence = p6j.pin(tokenizer, evidence_path)
    evidence.update(schema_version='fp-P6k-evidence/v1',
                    reviewer='Codex, P6k offline environment probe',
                    scope='P6j scenarios unchanged; environment switches only',
                    pass_name=name, extra_environment=extra,
                    inherited_candidate_variables_present=False,
                    body_observer='Original raw bytes replayed to unchanged P6j handler; metadata values redacted in body log',
                    p6k_harness=dict(path=str(Path(__file__).resolve()),
                                    sha256=p6j.digest(Path(__file__).read_bytes())))
    p6j.save(evidence_path, evidence)
    original_run = subprocess.run
    seen = []

    def observe_environment(argv, **kwargs):
        assert all(kwargs['env'].get(k) == v for k, v in extra.items())
        assert not ((CANDIDATES - extra.keys()) & kwargs['env'].keys())
        seen.append({k: kwargs['env'][k] for k in extra})
        return original_run(argv, **kwargs)

    for scenario in p6j.SCENARIOS:
        print(json.dumps(dict(pass_name=name, starting=scenario,
                              at=datetime.now(timezone.utc).isoformat())), flush=True)
        with patch.dict(os.environ, extra), patch.object(p6j, 'Handler', CapturingHandler), \
                patch.object(subprocess, 'run', observe_environment):
            p6j.run_case(scenario, profile, evidence, evidence_path, log)
        evidence['invocations'][-1]['effective_extra_environment'] = seen[-1]
        p6j.save(evidence_path, evidence)
    p6j.verify_profile(p6j.load_scope(p6j.DEFAULT_SCOPE, ready=False))
    assert len(seen) == len(p6j.SCENARIOS)
    print(json.dumps(dict(pass_name=name, complete=True)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tokenizer', type=Path, required=True)
    parser.add_argument('--pass', dest='passes', choices=PASSES, action='append', required=True)
    args = parser.parse_args()
    for name in args.passes:
        run_pass(name, args.tokenizer)


if __name__ == '__main__':
    main()
