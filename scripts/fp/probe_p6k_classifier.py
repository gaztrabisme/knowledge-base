"""Additional P6k candidates discovered by tracing the received classifier body."""
import argparse
from pathlib import Path
from unittest.mock import patch

import probe_p6k_dispatch as p6k

EXTRA_PASSES = {
    'classifier': {'CLAUDE_CODE_CLASSIFIER_SUMMARY': '0'},
    'classifier-fallback': {
        'CLAUDE_CODE_CLASSIFIER_SUMMARY': '0',
        'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK': '1'},
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tokenizer', type=Path, required=True)
    parser.add_argument('--pass', dest='passes', choices=EXTRA_PASSES, action='append', required=True)
    args = parser.parse_args()
    p6k.PASSES.update(EXTRA_PASSES)
    p6k.CANDIDATES.add('CLAUDE_CODE_CLASSIFIER_SUMMARY')
    original_pin = p6k.p6j.pin

    def pin(*a, **kw):
        profile, evidence = original_pin(*a, **kw)
        evidence['classifier_extension'] = dict(
            path=str(Path(__file__).resolve()),
            sha256=p6k.p6j.digest(Path(__file__).read_bytes()))
        return profile, evidence

    with patch.object(p6k.p6j, 'pin', pin):
        for name in args.passes:
            p6k.run_pass(name, args.tokenizer)


if __name__ == '__main__':
    main()
