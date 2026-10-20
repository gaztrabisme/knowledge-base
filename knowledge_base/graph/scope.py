"""Offline scope freezer and approval verifier. No model imports or requests."""
import argparse
import hashlib
import json
import math
import zipfile
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
REPO = PACKAGE.parents[1]
DEFAULT_SCOPE = REPO / 'research/FP/units/P6-scope-v3.md'
APPROVED_TOKEN_CAP = 6_141_862


def profile_path(scope):
    name = scope.get('profile_file', 'profile.json')
    if name not in ('profile.json', 'profile-v2.json', 'profile-v3.json', 'profile-v4.json'):
        raise ValueError('unsupported versioned profile path')
    return PACKAGE / name


def review_verified(review, scope):
    v2 = scope.get('profile_file') in ('profile-v2.json', 'profile-v3.json', 'profile-v4.json')
    flag = 'invocation_bound_verified' if v2 else 'single_request_bound_verified'
    return bool(review.get('reviewer') and review.get('evidence_record')
                and review.get('profile_sha256') == scope['profile_sha256']
                and review.get(flag) is True
                and (not v2 or review.get('max_dispatches_per_invocation') == 2))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)


def load_scope(path, approved_scope=None, *, ready=True):
    path = Path(path)
    if approved_scope is not None and (len(approved_scope) != 64 or sha(path) != approved_scope):
        raise ValueError('approved scope SHA-256 differs from frozen scope file')
    text = path.read_text()
    if text.count('```json\n') != 1:
        raise ValueError('scope requires exactly one JSON block')
    scope = json.loads(text.split('```json\n')[1].split('\n```')[0])
    if scope['schema_version'] != 'fp-graph-scope/v1':
        raise ValueError('unsupported scope version')
    if ready and (scope['status'] != 'frozen-for-approval' or scope['pending']):
        raise ValueError('scope is pending: ' + '; '.join(scope['pending']))
    # A frozen membership can await transport review. Validate its structure even
    # offline; only extraction readiness requires the coordinator's attestation.
    if ready or scope['status'] == 'frozen-for-approval':
        context = scope.get('context', {})
        if set(context) != {'owner_scope','project_scope','privacy_scope'} or any(not isinstance(v,str) or not v for v in context.values()) or context['privacy_scope'] not in ('owner-private','project-private'):
            raise ValueError('scope needs exact owner/project/privacy context')
        if not scope.get('scope_id') or not scope.get('snapshot'):
            raise ValueError('named scope and snapshot required')
        review = scope.get('transport_bound_review', {})
        if ready and not review_verified(review, scope):
            raise ValueError('coordinator transport-bound verification required before extraction')
        if type(scope['token_cap']) is not int or scope['token_cap'] <= 0:
            raise ValueError('positive integer token cap required')
        sources, units = scope['sources'], scope['units']
        retry = scope.get('reextraction')
        if retry:
            if (scope.get('profile_file') != 'profile-v4.json' or len(units) != 188
                    or scope['token_cap'] != 2_155_532
                    or retry.get('reason') != ['non-exact quotation']):
                raise ValueError('quote retry requires v4, exactly 188 units and 2,155,532 cap')
            if (not sources or len({s['source_id'] for s in sources}) != len(sources)
                    or any(s['role'] not in ('answer-benefit', 'figure-trial') for s in sources)):
                raise ValueError('retry sources must be distinct original source roles')
        elif len(sources) != 17 or len({s['source_id'] for s in sources}) != 17 or len([s for s in sources if s['role']=='answer-benefit']) != 14 or len([s for s in sources if s['role']=='figure-trial']) != 3:
            raise ValueError('scope needs 14 distinct answer works plus three distinct trial books')
        if not units or len({u['unit_id'] for u in units}) != len(units):
            raise ValueError('nonempty distinct frozen units required')
        members = {s['source_id']: s for s in sources}
        if {u['source_id'] for u in units} != set(members):
            raise ValueError('scope source/unit membership differs')
        for u in units:
            s = members[u['source_id']]
            if u['source_revision'] != s['source_revision'] or not u['source_revision'].startswith('sha256:') or type(u['source_tokens']) is not int or u['source_tokens'] <= 0:
                raise ValueError('unit revision/token basis invalid')
        if any(u.get('medium') not in ('book','course','paper','code') for u in units):
            raise ValueError('unknown source-token calibration medium')
    return scope


def verify_profile(scope, *, historical=False):
    from .transport import CLI_OVERHEAD_ALLOWANCE, DISPATCH_LIMIT, INPUT_LIMIT, INVOCATION_RESERVE, OUTPUT_LIMIT
    path = profile_path(scope)
    profile = json.loads(path.read_text())
    if sha(path) != scope['profile_sha256']:
        raise ValueError('extraction profile hash differs')
    v3 = path.name == 'profile-v3.json'
    if v3:
        if not historical:
            raise ValueError('v3 is historical audit only; freeze v4 before new extraction')
        # Audit old receipts against the exact old assets, never relabel them v4.
        current = json.loads((PACKAGE / 'profile-v4.json').read_text())
        archive = PACKAGE / 'profile-v3-assets.zip'
        if (sha(path) != current['parent_profile_sha256']
                or sha(archive) != current['historical_v3_assets_sha256']):
            raise ValueError('historical v3 profile/archive differs')
        with zipfile.ZipFile(archive) as assets:
            if sorted(assets.namelist()) != sorted(profile['files_sha256']):
                raise ValueError('historical profile package membership differs')
            for name, expected in profile['files_sha256'].items():
                if hashlib.sha256(assets.read(name)).hexdigest() != expected:
                    raise ValueError('historical profile asset changed: ' + name)
    else:
        actual_files = {str(p.relative_to(PACKAGE)) for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')}
        if actual_files != set(profile['files_sha256']):
            raise ValueError('profile package membership differs')
        for name, expected in profile['files_sha256'].items():
            target = (PACKAGE / name).resolve()
            if not target.is_relative_to(PACKAGE) or sha(target) != expected:
                raise ValueError('profile asset changed: ' + name)
    if profile['schema_version'] != ('fp-graph-profile/v3' if v3 else 'fp-graph-profile/v4') or path.name not in ('profile-v3.json','profile-v4.json') or profile['model_id'] != 'claude-haiku-5-5':
        raise ValueError('unmeasured lane/envelope profile')
    expected = dict(per_request_input_limit=INPUT_LIMIT, per_request_output_limit=OUTPUT_LIMIT,
                    max_dispatches_per_invocation=DISPATCH_LIMIT, per_invocation_reserve=INVOCATION_RESERVE,
                    cli_overhead_allowance_bytes=CLI_OVERHEAD_ALLOWANCE)
    if any(type(profile.get(k)) is not int or profile[k] != v for k, v in expected.items()):
        raise ValueError('v3 invocation/input envelope differs')
    if profile['transport_environment'] != {
            'CLAUDE_CODE_MAX_CONTEXT_TOKENS':'1000000', 'CLAUDE_CODE_MAX_OUTPUT_TOKENS':'64000',
            'CLAUDE_CODE_MAX_TURNS':'1', 'CLAUDE_CODE_MAX_RETRIES':'0',
            'CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES':'0', 'DISABLE_AUTO_COMPACT':'1', 'DISABLE_COMPACT':'1',
            'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC':'1', 'CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK':'1'}:
        raise ValueError('v3 pinned transport controls differ')
    calibration = REPO / 'research/FP/units/P6g-calibration.json'
    if sha(calibration) != profile['calibration_sha256']:
        raise ValueError('M6C calibration bytes changed')
    pins = {'vendor/prompt.txt':'e86dedec04583e9d30540a4e688788619bb5ba7a17f849a89c026c3cc5fc100e',
            'vendor/m6c_adapter.py':'1343025ec6caaa3833cd1c573bbb2714df7a4dea667a1a9594bc72713c1f4b24',
            'vendor/m3_validator.py':'c6d762d46ebf75b2450404307e8b53e72a05d4318984fc877407e75185d87e3e'}
    for name, expected in pins.items():
        if sha(PACKAGE / name) != expected:
            raise ValueError('frozen M3/M6C provenance pin differs: ' + name)
    if not v3:
        prompt = PACKAGE / 'vendor/prompt-quote-strict.txt'
        if (profile['prompt_file'] != 'vendor/prompt-quote-strict.txt'
                or sha(prompt) != profile['prompt_sha256']
                or len(prompt.read_bytes()) != profile['prompt_bytes']
                or not prompt.read_bytes().startswith((PACKAGE / 'vendor/prompt.txt').read_bytes())):
            raise ValueError('quote-strict prompt pin differs')
        verify_profile(dict(profile_file='profile-v3.json', profile_sha256=profile['parent_profile_sha256']), historical=True)
    return profile


def recommend_cap(units, calibration, reserve):
    estimate_in = estimate_out = 0
    for unit in units:
        c = calibration['by_medium'][unit['medium']]
        estimate_in += unit['source_tokens'] * c['tokens_in'] / c['source_tokens']
        estimate_out += unit['source_tokens'] * c['tokens_out'] / c['source_tokens']
    # Reserve headroom for the last indivisible request; estimates are not a hard bound.
    return dict(estimated_tokens_in=math.ceil(estimate_in), estimated_tokens_out=math.ceil(estimate_out),
                recommendation=math.ceil((estimate_in + estimate_out) * 1.25) + reserve,
                formula='ceil(1.25 * sum(unit_source_tokens * medium_provider_tokens / medium_source_tokens)) + per_invocation_reserve')


def freeze(selection, output, catalog=None, records=None, tokenizer_path=None, *, profile_file='profile-v4.json'):
    from knowledge_base.evidence import EvidenceReader
    from tokenizers import Tokenizer
    selected_profile = profile_path({'profile_file': profile_file})
    profile = json.loads(selected_profile.read_text())
    if sha(tokenizer_path) != profile['source_tokenizer_sha256']:
        raise ValueError('source tokenizer differs from frozen M3 tokenizer')
    tokenizer = Tokenizer.from_file(str(tokenizer_path))
    result = json.loads(json.dumps(selection))
    result.update(schema_version='fp-graph-scope/v1', status='frozen-for-approval', pending=[],
                  profile_file=profile_file, profile_sha256=sha(selected_profile), calibration_sha256=sha(REPO / 'research/FP/units/P6g-calibration.json'))
    review = result.get('transport_bound_review') or {}
    if not review_verified(review, result):
        result['pending'].append('Coordinator transport-bound verification for the exact frozen profile; extraction is blocked.')
    # Selection must name each original, revision and unit. No inferred curator choices.
    with EvidenceReader(catalog, records=records) as reader:
        for s in result['sources']:
            if reader.registry[s['source_id']]['source_revision'] != s['source_revision']:
                raise ValueError('source revision differs from catalog')
            if s['role'] == 'figure-trial' and reader.registry[s['source_id']]['kind'] != 'book':
                raise ValueError('trial source must be a book')
        for u in result['units']:
            ev = reader.read(source_id=u['source_id'], locator=u['locator'], revision=u['source_revision'])
            if ev['source_id'] != u['source_id']:
                raise ValueError('use exact catalog source IDs, not aliases')
            u.update(locator=ev['locator'], content_sha256=ev['content_sha256'], source_tokens=len(tokenizer.encode(ev['content'], add_special_tokens=False).ids))
            u.setdefault('omissions', [])
    calibration = json.loads((REPO / 'research/FP/units/P6g-calibration.json').read_text())
    result['budget'] = recommend_cap(result['units'], calibration, profile['per_invocation_reserve'])
    approved_cap = selection.get('approved_token_cap', APPROVED_TOKEN_CAP)
    if type(approved_cap) is not int or not 0 < approved_cap <= APPROVED_TOKEN_CAP:
        raise ValueError('approved total cap must not exceed 6,141,862 tokens')
    result['token_cap'] = approved_cap
    result['budget']['approved_total_cap'] = approved_cap
    result['budget']['reservation_policy'] = '2,128,000 reservation drawn from the approved total; never added to it'
    text = '# P6 — frozen bounded cloud extraction scope\n\n'
    if result['pending']:
        text += '**Status: frozen, extraction pending the transport-bound record.**\n\n'
    text += f"Frozen M3 source tokens: {sum(u['source_tokens'] for u in result['units']):,}; total provider-token cap: {result['token_cap']:,}.\n\n"
    text += 'Coordinator: put this exact file before Gary before extraction. Approval is its SHA-256. Any edit invalidates approval.\n\n'
    text += 'Token cap counts all provider input (including cache reads/writes) and output. Each invocation reserves two requests of 1,000,000 input + 64,000 output tokens (2,128,000 total). Stop before a full invocation cannot be reserved; unknown usage retains the whole reservation and stops the job.\n\n'
    text += '```json\n' + json.dumps(result, indent=2, ensure_ascii=False) + '\n```\n'
    output = Path(output)
    if output.exists():
        raise ValueError('refusing to overwrite scope; write a new file and submit its hash')
    output.write_text(text)
    load_scope(output, ready=False)
    verify_profile(result)
    return sha(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--selection', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--catalog', type=Path)
    parser.add_argument('--records', type=Path)
    parser.add_argument('--tokenizer', type=Path, required=True)
    parser.add_argument('--profile', choices=['profile-v4.json'], default='profile-v4.json')
    args = parser.parse_args()
    print(freeze(json.loads(args.selection.read_text()), args.output, args.catalog, args.records, args.tokenizer, profile_file=args.profile))


if __name__ == '__main__':
    main()
