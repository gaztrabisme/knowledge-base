"""Read byte-pinned CLI excerpts for the P6j dispatch verdict; never run it."""
import hashlib
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
MARKERS = [
    ('provider_route', b'function Nw(e,r,n){switch(e){case"bedrock"', 850),
    ('client_sdk_options', b'async function JU({apiKey:e,maxRetries:r', 2300),
    ('context_override', b'function Iv(){', 175),
    ('output_control', b'function pht(e){', 220),
    ('turn_control', b'function X5s(e){', 330),
    ('retry_default_override', b'function Btt(){let e=T4()', 400),
    ('http_and_stream_decisions', b'function DVr({status:e,fallbackModelCouldHelp:n}', 2000),
    ('retry_without_streaming', b'function FCe(e,n,r){', 315),
    ('nonstreaming_dispatch', b'let tt=await Q.beta.messages.create({...Ce,stream:!1}', 1100),
    ('streaming_dispatch', b'let fp=await $l.beta.messages.create({...bg', 650),
    ('side_query_dispatch', b'return Lo.beta.messages.create(ko,', 1600),
    ('provider_counter', b'let K=await JU({maxRetries:1,model:y,source:"count_tokens"', 800),
    ('counter_inference_fallback', b'async function dbo(e,n,r){', 1000),
    ('local_token_estimate', b'function Kc(e,n=4){', 1300),
    ('conversation_token_estimate', b'function Lg(e,n){let r=0;', 500),
    ('auto_compact_guard', b'function uh(){return Boolean(Ne(process.env.DISABLE_COMPACT)', 200),
    ('nonstreaming_timeout_retries', b'let qn,un=a.CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES', 700),
]


def main():
    binary = Path(shutil.which('claude')).resolve()
    data = binary.read_bytes()
    profile = json.loads((ROOT / 'knowledge_base/graph/profile.json').read_text())
    assert hashlib.sha256(data).hexdigest() == profile['cli_sha256']
    excerpts = []
    for label, marker, length in MARKERS:
        offset = data.find(marker, 210_000_000)
        assert offset >= 0, label
        excerpts.append(dict(label=label, byte_offset=offset,
                             excerpt=data[offset:offset + length].decode()))
    inventory = []
    for marker in [b'.messages.create(', b'.messages.stream(', b'.messages.countTokens(']:
        for match in re.finditer(re.escape(marker), data):
            offset = match.start()
            if offset < 210_000_000:
                continue
            inventory.append(dict(marker=marker.decode(), byte_offset=offset,
                                  excerpt=data[offset - 220:offset + 480].decode(errors='replace')))
    path = ROOT / 'research/FP/units/P6j-static.json'
    path.write_text(json.dumps(dict(
        schema_version='fp-P6j-static/v1', cli_sha256=profile['cli_sha256'],
        method='Read the pinned Mach-O bytes; byte offsets refer to that complete file.',
        limitations='Call-site inventory includes bundled SDKs and other providers; it is not an exhaustive reachability proof. Runtime counterexamples already disprove the bound.',
        excerpts=excerpts, call_site_inventory=inventory), indent=2) + '\n')
    print(f'{path.relative_to(ROOT)}: {len(excerpts)} excerpts, {len(inventory)} call-site matches')


if __name__ == '__main__':
    main()
