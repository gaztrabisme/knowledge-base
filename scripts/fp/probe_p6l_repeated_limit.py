"""Disconfirm a universal two-request claim with repeated max_tokens replies.

P6j's fault handler and dispatch counter remain unchanged. Every normal SSE
stop_reason is also replaced with max_tokens; later requests are never blocked.
This is an additional adversarial case, not one of the ten prescribed scenarios.
"""
import argparse
import json
import os
from pathlib import Path
from unittest.mock import patch

import probe_p6j_dispatch as p6j


class RepeatedLimit(p6j.Handler):
    def reply(self, code, body, content_type='application/json', **headers):
        if code == 200:
            before = body
            body = body.replace(b'"stop_reason":"end_turn"', b'"stop_reason":"max_tokens"')
            self.server.record(kind='repeated_limit_reply',
                               replaced_normal_stop=before != body,
                               response_sha256=p6j.digest(body))
        return super().reply(code, body, content_type, **headers)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--explicit-max-turns', action='store_true')
    args = parser.parse_args()
    suffix = '-explicit-turns' if args.explicit_max_turns else ''
    directory = p6j.ROOT / 'research/FP/units'
    evidence_path = directory / ('P6l-repeated-limit' + suffix + '-evidence.json')
    log = directory / ('P6l-repeated-limit' + suffix + '-provider.jsonl')
    if evidence_path.exists() or log.exists():
        raise SystemExit('Refusing to overwrite repeated-limit evidence')
    assert not [k for k, v in os.environ.items() if k.startswith('CLAUDE_CODE_USE_') and v not in ('', '0', 'false')]
    profile = p6j.verify_profile(p6j.load_scope(p6j.DEFAULT_SCOPE, ready=False))
    original_command = p6j.extract.m6c_adapter.command

    def command(*a, **k):
        argv, source = original_command(*a, **k)
        return argv + (['--max-turns', '1'] if args.explicit_max_turns else []), source

    evidence = dict(schema_version='fp-P6l-repeated-limit/v2', invocations=[],
                    profile_sha256=p6j.digest((p6j.PACKAGE / 'profile-v2.json').read_bytes()),
                    scenario='max_tokens on every response',
                    explicit_max_turns=args.explicit_max_turns,
                    harness_sha256=p6j.digest(Path(__file__).read_bytes()))
    with patch.object(p6j, 'Handler', RepeatedLimit), patch.object(p6j.extract.m6c_adapter, 'command', command):
        p6j.run_case('max_tokens', profile, evidence, evidence_path, log)
    posts = [json.loads(l) for l in log.read_text().splitlines() if json.loads(l)['kind'] == 'inference']
    assert len(posts) == evidence['invocations'][0]['dispatches']
    evidence.update(provider_dispatches=len(posts), target_met=len(posts) <= 2)
    p6j.save(evidence_path, evidence)
    print(json.dumps(dict(dispatches=len(posts), target_met=evidence['target_met'])), flush=True)


if __name__ == '__main__':
    main()
