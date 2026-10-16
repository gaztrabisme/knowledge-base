"""Offline profile pinning; rerunning invalidates every old scope approval."""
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
    args = parser.parse_args()
    files = [p for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')]
    profile = dict(schema_version='fp-graph-profile/v1', model_id='claude-haiku-5-5',
                   lane='haiku', adapter_version='M6C-cli_adapters.py@1343025ec6caaa3833cd1c573bbb2714df7a4dea667a1a9594bc72713c1f4b24',
                   prompt_version='m3_mixed_v1', cli_sha256=sha(args.cli.resolve()),
                   source_tokenizer_sha256=sha(args.tokenizer), source_token_basis='M3 frozen Qwen tokenizer, add_special_tokens=False',
                   timeout_seconds=300, per_request_reserve=1064000,
                   transport_environment={'CLAUDE_CODE_MAX_CONTEXT_TOKENS':'1000000',
                                          'CLAUDE_CODE_MAX_OUTPUT_TOKENS':'64000',
                                          'CLAUDE_CODE_MAX_TURNS':'1', 'CLAUDE_CODE_MAX_RETRIES':'0',
                                          'CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES':'0',
                                          'DISABLE_AUTO_COMPACT':'1', 'DISABLE_COMPACT':'1'},
                   budget_caveat='Admission reserves a 1M input + 64k output single-turn envelope. CLI controls were inspected offline, not measured in this unit. Unknown or over-envelope usage stops and fails acceptance. The coordinator must verify the CLI/provider honors this bound before extraction.',
                   calibration_sha256=sha(ROOT / 'research/FP/units/P6g-calibration.json'),
                   files_sha256={str(p.relative_to(PACKAGE)):sha(p) for p in sorted(files)})
    path = PACKAGE / 'profile.json'
    path.write_text(json.dumps(profile, indent=2, sort_keys=True) + '\n')
    print('Profile SHA-256: ' + sha(path))


if __name__ == '__main__':
    main()
