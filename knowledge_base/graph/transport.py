"""V2 adapter admission policy for the byte-pinned claude -p transport.

The controlled input is compact, sorted, ensure_ascii=False JSON in UTF-8.
P6j/P6k measured 6,208 full canonical bytes for 2,998 controlled bytes:
3,210 bytes of CLI overhead. Allow 50,000 bytes (46,790 margin, >15x).
One token per byte is a conservative byte-tokenizer policy, conditional on
the pinned CLI overhead premise; it is not an Anthropic token measurement.
"""
from .scope import canonical

INPUT_LIMIT = 1_000_000
OUTPUT_LIMIT = 64_000
DISPATCH_LIMIT = 2
INVOCATION_RESERVE = DISPATCH_LIMIT * (INPUT_LIMIT + OUTPUT_LIMIT)
CLI_OVERHEAD_ALLOWANCE = 50_000
DISPATCH_BASIS = 'CLI result.num_turns; turn accounting, not an HTTP request counter'


def input_admission(prompt, source):
    controlled = len(canonical({'system': prompt, 'messages': [
        {'role': 'user', 'content': source}]}).encode('utf-8'))
    upper = controlled + CLI_OVERHEAD_ALLOWANCE
    return dict(instrument='canonical UTF-8 bytes plus pinned CLI overhead allowance/v2',
                controlled_input_bytes=controlled,
                cli_overhead_allowance_bytes=CLI_OVERHEAD_ALLOWANCE,
                input_upper_bound=upper, input_limit=INPUT_LIMIT, admitted=upper <= INPUT_LIMIT)
