#!/usr/bin/env python3
"""One fresh native cloud reviewer process; JSON stdin/stdout transport for AB8.

No model call at import. The coordinator accepts actual CLI isolation separately;
the unit tests inject subprocess results, never launch either reviewer CLI.
"""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile
import uuid

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C, V


def review(lane, expected_version, request, *, runner=None, timeout=1800):
    runner = runner or subprocess.run
    C.require(lane in S.LANES and isinstance(expected_version, str) and expected_version.strip(), 'unresolved reviewer lane/version')
    prompt, ceiling = request['prompt'], request['max_total_tokens']
    C.require(type(ceiling) is int and ceiling > 0, 'positive total-token ceiling required')
    native = 'claude' if lane == 'fable-5.1' else 'codex'
    base = C.FABLE if native == 'claude' else C.ASTRA
    with tempfile.TemporaryDirectory(prefix='ab8-reviewer-') as temporary:
        directory = Path(temporary)
        version = runner([native, '--version'], text=True, stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, timeout=30, check=True, cwd=directory)
        C.require(version.stdout.strip() == expected_version, 'reviewer CLI version differs from freeze')
        schema = directory / 'output-schema.json'
        C.write(schema, prompt['output_schema'])
        argv = C.argv(base, native, schema)
        try:
            result = runner(argv, input=C.encoded(prompt), text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, timeout=timeout, check=True, cwd=directory)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            raw = exc.stdout or ''
            raw = raw.decode(errors='replace') if isinstance(raw, bytes) else raw
            return dict(review=None, usage={}, raw_cli_stdout=raw, transport_error=type(exc).__name__)
        try:
            value, usage = C.decode_output(result.stdout, native)
            charged = C.token_usage(usage, native)
        except (ValueError, KeyError, TypeError):
            return dict(review=None, usage={}, raw_cli_stdout=result.stdout, transport_error='invalid_json_or_usage')
        # A provider/CLI overrun is retained and invalidates grading; no next call.
        return dict(review=value, usage=dict(total_tokens=charged, provider=usage), raw_cli_stdout=result.stdout,
                    invocation=dict(argv=argv, cli_version=expected_version, protocol=native,
                                    reservation=ceiling, overrun=charged > ceiling),
                    isolation=dict(fresh_session=True, packet_only=True, tools=[],
                                   model_id=V.REVIEWER_MODELS[lane][0], session_id=uuid.uuid4().hex,
                                   mechanism='fresh-temporary-cwd+native-disabled-tools+no-session-persistence/v1',
                                   live_acceptance_required=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lane', choices=S.LANES, required=True)
    parser.add_argument('--cli-version', required=True)
    parser.add_argument('--timeout', type=int, default=1800)
    args = parser.parse_args()
    try:
        request = V.decode(sys.stdin.read())
        response = review(args.lane, args.cli_version, request, timeout=args.timeout)
        print(C.encoded(response), end='')
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError):
        parser.exit(1, 'AB8 native reviewer refused: lane/version, transport or JSON failure.\n')


if __name__ == '__main__':
    main()
