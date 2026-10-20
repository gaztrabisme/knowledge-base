"""Freeze v2 to a new file; the original v1 profile is never overwritten."""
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
    parser.add_argument('--output', type=Path, default=PACKAGE / 'profile-v2.json')
    args = parser.parse_args()
    files = [p for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')]
    if args.output.exists() or args.output.name != 'profile-v2.json':
        raise ValueError('new profile-v2.json output required; refusing overwrite')
    profile = dict(schema_version='fp-graph-profile/v2', model_id='claude-haiku-5-5',
                   lane='haiku', adapter_version='graph-transport/v2@' + sha(PACKAGE / 'transport.py'),
                   upstream_adapter_version='M6C-cli_adapters.py@1343025ec6caaa3833cd1c573bbb2714df7a4dea667a1a9594bc72713c1f4b24',
                   prompt_version='m3_mixed_v1', cli_sha256=sha(args.cli.resolve()),
                   source_tokenizer_sha256=sha(args.tokenizer), source_token_basis='M3 frozen Qwen tokenizer, add_special_tokens=False',
                   timeout_seconds=300, per_request_input_limit=1000000, per_request_output_limit=64000,
                   max_dispatches_per_invocation=2, per_invocation_reserve=2128000,
                   cli_overhead_allowance_bytes=50000,
                   dispatch_bound_caveat='Allowance is checked after CLI completion. Repeated max_tokens responses can dispatch four times despite the two switches and MAX_TURNS=1; a hard shared dispatch guard remains required before extraction.',
                   input_admission='canonical UTF-8 system/messages bytes + 50,000 CLI overhead bytes; reject above 1,000,000 before CLI launch',
                   transport_environment={'CLAUDE_CODE_MAX_CONTEXT_TOKENS':'1000000',
                                          'CLAUDE_CODE_MAX_OUTPUT_TOKENS':'64000',
                                          'CLAUDE_CODE_MAX_TURNS':'1', 'CLAUDE_CODE_MAX_RETRIES':'0',
                                          'CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES':'0',
                                          'DISABLE_AUTO_COMPACT':'1', 'DISABLE_COMPACT':'1',
                                          'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC':'1',
                                          'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK':'1'},
                   budget_caveat='Reserve 2 x (1M input + 64k output) per invocation. Known recorded usage releases the unused reserve; unknown usage retains it and stops. CLI num_turns is retained as turn accounting; local provider logs independently count HTTP dispatches. Byte admission depends on the pinned CLI overhead margin and is not a measurement of Anthropic tokens.',
                   calibration_sha256=sha(ROOT / 'research/FP/units/P6g-calibration.json'),
                   files_sha256={str(p.relative_to(PACKAGE)):sha(p) for p in sorted(files)})
    path = args.output
    path.write_text(json.dumps(profile, indent=2, sort_keys=True) + '\n')
    print('Profile SHA-256: ' + sha(path))


if __name__ == '__main__':
    main()
