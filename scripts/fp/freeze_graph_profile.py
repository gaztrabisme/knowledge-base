"""Freeze v5 per-unit reservations, retaining the v4 prompt/CLI/tokenizer pins."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / 'knowledge_base/graph'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cli', type=Path, required=True)
    parser.add_argument('--tokenizer', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=PACKAGE / 'profile-v5.json')
    args = parser.parse_args()
    files = [p for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')]
    if args.output.exists() or args.output.name != 'profile-v5.json':
        raise ValueError('new profile-v5.json output required; refusing overwrite')
    parent_path = PACKAGE / 'profile-v4.json'
    profile = json.loads(parent_path.read_text())
    if (sha(args.cli.resolve()) != profile['cli_sha256']
            or sha(args.tokenizer) != profile['source_tokenizer_sha256']):
        raise ValueError('v5 must retain the v4 CLI and tokenizer pins')
    prompt = PACKAGE / 'vendor/prompt-quote-strict.txt'
    profile.pop('per_invocation_reserve')
    profile.update(schema_version='fp-graph-profile/v5', prompt_version='m3_mixed_v1_quote_strict',
                   prompt_file='vendor/prompt-quote-strict.txt', prompt_sha256=sha(prompt),
                   prompt_bytes=len(prompt.read_bytes()), parent_profile_sha256=sha(parent_path),
                   historical_v3_assets_sha256=sha(PACKAGE / 'profile-v3-assets.zip'),
                   historical_v4_assets_sha256=sha(PACKAGE / 'profile-v4-assets.zip'),
                   adapter_version='graph-transport/v5@' + sha(PACKAGE / 'transport.py'),
                   reservation_policy='per-unit-admitted-input/v1',
                   budget_caveat='Reserve 2 x (this unit admitted input byte-token upper bound including measured CLI overhead and margin + 64,000 output) within the approved total. Release only after recorded known usage; unknown usage retains the whole reservation and stops. One token per byte is the conservative policy, not an Anthropic tokenizer measurement.',
                   input_admission='canonical UTF-8 system/messages bytes + 50,000 CLI overhead bytes (3,210 measured plus 46,790 margin); reject above 1,000,000 before CLI launch; every wire body including continuations must fit this unit bound',
                   dispatch_bound_caveat='Per-invocation relay reserves at most two upstream POST /v1/messages slots before forwarding; every full wire body must fit the unit admitted input bound, max_tokens <= 64,000; HTTP 400 refusal latches closed.',
                   files_sha256={str(p.relative_to(PACKAGE)):sha(p) for p in sorted(files)})
    path = args.output
    path.write_text(json.dumps(profile, indent=2, sort_keys=True) + '\n')
    print('Profile SHA-256: ' + sha(path))


if __name__ == '__main__':
    main()
