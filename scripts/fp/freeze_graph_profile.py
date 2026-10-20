"""Freeze the quote-strict v4 profile; preserve every v3 transport control."""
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
    parser.add_argument('--output', type=Path, default=PACKAGE / 'profile-v4.json')
    args = parser.parse_args()
    files = [p for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')]
    if args.output.exists() or args.output.name != 'profile-v4.json':
        raise ValueError('new profile-v4.json output required; refusing overwrite')
    parent_path = PACKAGE / 'profile-v3.json'
    profile = json.loads(parent_path.read_text())
    if (sha(args.cli.resolve()) != profile['cli_sha256']
            or sha(args.tokenizer) != profile['source_tokenizer_sha256']
            or 'graph-transport/v3@' + sha(PACKAGE / 'transport.py') != profile['adapter_version']):
        raise ValueError('v4 must retain the v3 CLI, tokenizer and transport pins')
    prompt = PACKAGE / 'vendor/prompt-quote-strict.txt'
    profile.update(schema_version='fp-graph-profile/v4', prompt_version='m3_mixed_v1_quote_strict',
                   prompt_file='vendor/prompt-quote-strict.txt', prompt_sha256=sha(prompt),
                   prompt_bytes=len(prompt.read_bytes()), parent_profile_sha256=sha(parent_path),
                   historical_v3_assets_sha256=sha(PACKAGE / 'profile-v3-assets.zip'),
                   files_sha256={str(p.relative_to(PACKAGE)):sha(p) for p in sorted(files)})
    path = args.output
    path.write_text(json.dumps(profile, indent=2, sort_keys=True) + '\n')
    print('Profile SHA-256: ' + sha(path))


if __name__ == '__main__':
    main()
