"""Record offline CLI control excerpts; never execute the CLI or contact a provider."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXCERPTS = [
    ('context-window', b'function Iv(){', 155),
    ('output-limit', b'function pht(e){', 180),
    ('output-clamp', b'function rWe(e,n,r,s){', 445),
    ('turn-limit', b'function X5s(e){', 330),
    ('retry-default-and-override', b'function Btt(){let e=T4()', 400),
    ('nonstreaming-timeout-retries', b'let qn,un=a.CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES', 700),
    ('auto-compaction', b'function uh(){return Boolean(Ne(process.env.DISABLE_COMPACT)', 200),
]


def inspect(cli, output):
    profile_path = ROOT / 'knowledge_base/graph/profile.json'
    profile_bytes = profile_path.read_bytes()
    profile = json.loads(profile_bytes)
    binary = cli.resolve()
    raw = binary.read_bytes()
    cli_sha256 = hashlib.sha256(raw).hexdigest()
    if cli_sha256 != profile['cli_sha256']:
        raise ValueError('CLI differs from frozen profile')
    excerpts = []
    for label, marker, length in EXCERPTS:
        offset = raw.find(marker)
        if offset < 0:
            raise ValueError('inspected control changed: ' + label)
        excerpts.append(dict(control=label, byte_offset=offset,
                             excerpt=raw[offset:offset+length].decode('utf-8')))
    record = dict(schema_version='fp-graph-transport-inspection/v1',
                  method='Read pinned binary bytes; no CLI execution, no network or model request.',
                  profile_sha256=hashlib.sha256(profile_bytes).hexdigest(),
                  cli_path=str(binary), cli_sha256=cli_sha256,
                  transport_environment=profile['transport_environment'], excerpts=excerpts,
                  single_request_bound_verified=False,
                  unresolved=['Provider-token input count and pre-dispatch rejection are not proved by a context-window setting.',
                              'A turn limit and retry defaults do not prove that every error, fallback, continuation and compaction path sends at most one inference request.',
                              'Provider enforcement of the serialized output max_tokens has not been observed.'])
    output.write_text(json.dumps(record, indent=2) + '\n')
    print('Offline inspection SHA-256: ' + hashlib.sha256(output.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cli', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    inspect(args.cli, args.output)
