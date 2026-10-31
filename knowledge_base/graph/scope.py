"""Offline scope freezer and approval verifier. No model imports or requests."""
import argparse
import hashlib
import json
import math
import zipfile
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
REPO = PACKAGE.parents[1]
DEFAULT_SCOPE = REPO / 'research/FP/units/P6y-scope.md'
APPROVED_TOKEN_CAP = 6_141_862
# These two offline utilities evolved after the v5 run. Preserve their approved
# bytes without changing the approved profile/scope or unpinning extraction code.
V5_AUDIT_ARCHIVE_SHA256 = 'd5b1ddcb5d82d628a52866c2a74b46595929c457c05f8b10c4448748551aeb5e'
V5_AUDIT_ASSETS = frozenset({'accept.py', 'scope.py'})
# Safety-only output/default changes preserve original v5 bytes AND pin every
# current replacement. Prompt, transport, model and accounting are unchanged.
V5_OUTPUT_ARCHIVE_SHA256 = 'd08cb11e53a8a070a577fb798a88c4fd1c8289bcc6e97c961ad308cb75f13fef'
V5_OUTPUT_PINS = {'build.py': '54c25ff12c60fc9e7592737eceb75c1b337233e25e23bd12b20f404c554eb236', 'cli.py': 'ec8b7da46dbdc977352148fc3f1d19750d48cbb14d8608ff57c72200713a4d3a', 'extract.py': '080af6d6670ca91638528c57a82db4c04ddbb18388747e47582204dd646f4efe', 'outputs.py': 'a9786d7a5b7d4823959351c952d40cda97de4e69737c1d7aeecbe7b62c1b7746'}


def profile_path(scope):
    name = scope.get('profile_file', 'profile.json')
    if name not in ('profile.json', 'profile-v2.json', 'profile-v3.json', 'profile-v4.json', 'profile-v5.json'):
        raise ValueError('unsupported versioned profile path')
    return PACKAGE / name


def review_verified(review, scope):
    v2 = scope.get('profile_file') in ('profile-v2.json', 'profile-v3.json', 'profile-v4.json', 'profile-v5.json')
    flag = 'invocation_bound_verified' if v2 else 'single_request_bound_verified'
    return bool(review.get('reviewer') and review.get('evidence_record')
                and review.get('profile_sha256') == scope['profile_sha256']
                and review.get(flag) is True
                and (not v2 or review.get('max_dispatches_per_invocation') == 2)
                and (scope.get('profile_file') != 'profile-v5.json'
                     or review.get('per_unit_input_bound_verified') is True))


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
            if (scope.get('profile_file') not in ('profile-v4.json', 'profile-v5.json') or len(units) != 188
                    or scope['token_cap'] != 2_155_532
                    or retry.get('reason') != ['non-exact quotation']):
                raise ValueError('quote retry requires v4/v5, exactly 188 units and 2,155,532 cap')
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
        if scope.get('profile_file') == 'profile-v5.json':
            from .transport import invocation_reserve
            admissions = scope.get('input_admissions', {})
            if set(admissions) != {u['unit_id'] for u in units}:
                raise ValueError('v5 requires an input admission for every frozen unit')
            for admission in admissions.values():
                invocation_reserve({'schema_version': 'fp-graph-profile/v5'}, admission)
    return scope


def verify_profile(scope, *, historical=False):
    from .transport import CLI_OVERHEAD_ALLOWANCE, DISPATCH_LIMIT, INPUT_LIMIT, INVOCATION_RESERVE, OUTPUT_LIMIT, RESERVATION_POLICY
    path = profile_path(scope)
    profile = json.loads(path.read_text())
    if sha(path) != scope['profile_sha256']:
        raise ValueError('extraction profile hash differs')
    v3 = path.name == 'profile-v3.json'
    v4 = path.name == 'profile-v4.json'
    if v3 or v4:
        if not historical:
            raise ValueError('v3/v4 are historical audit only; freeze v5 before new extraction')
        # Audit old receipts against their exact archived code, never relabel them.
        current = json.loads((PACKAGE / ('profile-v4.json' if v3 else 'profile-v5.json')).read_text())
        archive = PACKAGE / ('profile-v3-assets.zip' if v3 else 'profile-v4-assets.zip')
        archive_key = 'historical_v3_assets_sha256' if v3 else 'historical_v4_assets_sha256'
        if (sha(path) != current['parent_profile_sha256']
                or sha(archive) != current[archive_key]):
            raise ValueError('historical profile/archive differs')
        with zipfile.ZipFile(archive) as assets:
            if sorted(assets.namelist()) != sorted(profile['files_sha256']):
                raise ValueError('historical profile package membership differs')
            for name, expected in profile['files_sha256'].items():
                if hashlib.sha256(assets.read(name)).hexdigest() != expected:
                    raise ValueError('historical profile asset changed: ' + name)
    else:
        actual_files = {str(p.relative_to(PACKAGE)) for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')}
        additions = {'outputs.py'} if path.name == 'profile-v5.json' else set()
        if actual_files != set(profile['files_sha256']) | additions:
            raise ValueError('profile package membership differs')
        archived = {}
        if path.name == 'profile-v5.json':
            archive = PACKAGE / 'profile-v5-audit-assets.zip'
            if sha(archive) != V5_AUDIT_ARCHIVE_SHA256:
                raise ValueError('v5 audit utility archive differs')
            with zipfile.ZipFile(archive) as assets:
                if sorted(assets.namelist()) != sorted(V5_AUDIT_ASSETS):
                    raise ValueError('v5 audit utility archive membership differs')
                archived = {name: hashlib.sha256(assets.read(name)).hexdigest() for name in V5_AUDIT_ASSETS}
            archive = PACKAGE / 'profile-v5-output-assets.zip'
            if sha(archive) != V5_OUTPUT_ARCHIVE_SHA256:
                raise ValueError('v5 output safety archive differs')
            with zipfile.ZipFile(archive) as assets:
                if set(assets.namelist()) != set(V5_OUTPUT_PINS) - additions:
                    raise ValueError('v5 output safety archive membership differs')
                archived.update({name: hashlib.sha256(assets.read(name)).hexdigest() for name in assets.namelist()})
            for name, expected in V5_OUTPUT_PINS.items():
                if sha(PACKAGE / name) != expected:
                    raise ValueError('v5 output safety asset changed: ' + name)
        for name, expected in profile['files_sha256'].items():
            target = (PACKAGE / name).resolve()
            if not target.is_relative_to(PACKAGE) or (archived[name] if name in archived else sha(target)) != expected:
                raise ValueError('profile asset changed: ' + name)
    version = 'v3' if v3 else 'v4' if v4 else 'v5'
    if profile['schema_version'] != 'fp-graph-profile/' + version or path.name not in ('profile-v3.json','profile-v4.json','profile-v5.json') or profile['model_id'] != 'claude-haiku-5-5':
        raise ValueError('unmeasured lane/envelope profile')
    expected = dict(per_request_input_limit=INPUT_LIMIT, per_request_output_limit=OUTPUT_LIMIT,
                    max_dispatches_per_invocation=DISPATCH_LIMIT,
                    cli_overhead_allowance_bytes=CLI_OVERHEAD_ALLOWANCE)
    if v3 or v4:
        expected['per_invocation_reserve'] = INVOCATION_RESERVE
    elif profile.get('reservation_policy') != RESERVATION_POLICY or 'per_invocation_reserve' in profile:
        raise ValueError('v5 per-unit reservation policy differs')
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
        parent = 'profile-v3.json' if v4 else 'profile-v4.json'
        verify_profile(dict(profile_file=parent, profile_sha256=profile['parent_profile_sha256']), historical=True)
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


def freeze(selection, output, catalog=None, records=None, tokenizer_path=None, *, profile_file='profile-v5.json'):
    from knowledge_base.evidence import EvidenceReader
    from tokenizers import Tokenizer
    from .transport import input_admission, invocation_reserve
    if profile_file != 'profile-v5.json':
        raise ValueError('new freezes require v5; earlier profiles are historical audit only')
    selected_profile = profile_path({'profile_file': profile_file})
    profile = json.loads(selected_profile.read_text())
    if sha(tokenizer_path) != profile['source_tokenizer_sha256']:
        raise ValueError('source tokenizer differs from frozen M3 tokenizer')
    tokenizer = Tokenizer.from_file(str(tokenizer_path))
    prompt = (PACKAGE / profile['prompt_file']).read_text()
    result = json.loads(json.dumps(selection))
    result.update(schema_version='fp-graph-scope/v1', status='frozen-for-approval', pending=[],
                  profile_file=profile_file, profile_sha256=sha(selected_profile), calibration_sha256=sha(REPO / 'research/FP/units/P6g-calibration.json'))
    review = result.get('transport_bound_review') or {}
    if not review_verified(review, result):
        result['pending'].append('Coordinator transport-bound verification for the exact frozen profile; extraction is blocked.')
    # Selection must name each original, revision and unit. No inferred curator choices.
    result['input_admissions'] = {}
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
            result['input_admissions'][u['unit_id']] = input_admission(prompt, ev['content'])
    reserves = [invocation_reserve(profile, a) for a in result['input_admissions'].values()]
    calibration = json.loads((REPO / 'research/FP/units/P6g-calibration.json').read_text())
    result['budget'] = recommend_cap(result['units'], calibration, max(reserves))
    result['budget'].update(per_unit_reservation_min=min(reserves), per_unit_reservation_max=max(reserves))
    approved_cap = selection.get('approved_token_cap', APPROVED_TOKEN_CAP)
    if type(approved_cap) is not int or not 0 < approved_cap <= APPROVED_TOKEN_CAP:
        raise ValueError('approved total cap must not exceed 6,141,862 tokens')
    result['token_cap'] = approved_cap
    result['budget']['approved_total_cap'] = approved_cap
    result['budget']['reservation_policy'] = '2 x (unit admitted input byte-token upper bound + 64,000); drawn from the approved total, never added to it'
    text = '# P6 — frozen bounded cloud extraction scope\n\n'
    if result['pending']:
        text += '**Status: frozen, extraction pending the transport-bound record.**\n\n'
    text += f"Frozen M3 source tokens: {sum(u['source_tokens'] for u in result['units']):,}; total provider-token cap: {result['token_cap']:,}.\n\n"
    text += 'Coordinator: put this exact file before Gary before extraction. Approval is its SHA-256. Any edit invalidates approval.\n\n'
    text += 'Token cap counts all provider input (including cache reads/writes) and output. Each invocation reserves 2 x (this unit\'s admitted input byte-token upper bound including CLI overhead/margin + 64,000). Every wire body, including continuations, is bounded by that same unit admission. Stop when the remainder cannot cover the next unit reservation; unknown usage retains the whole reservation and stops the job.\n\n'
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
    parser.add_argument('--profile', choices=['profile-v5.json'], default='profile-v5.json')
    args = parser.parse_args()
    print(freeze(json.loads(args.selection.read_text()), args.output, args.catalog, args.records, args.tokenizer, profile_file=args.profile))


if __name__ == '__main__':
    main()
