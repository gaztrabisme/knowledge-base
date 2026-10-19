"""Offline scope freezer and approval verifier. No model imports or requests."""
import argparse
import hashlib
import json
import math
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
REPO = PACKAGE.parents[1]
DEFAULT_SCOPE = REPO / 'research/FP/units/P6-scope.md'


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
        if ready and (not review.get('reviewer') or not review.get('evidence_record') or review.get('profile_sha256') != scope['profile_sha256'] or review.get('single_request_bound_verified') is not True):
            raise ValueError('coordinator transport-bound verification required before extraction')
        if type(scope['token_cap']) is not int or scope['token_cap'] <= 0:
            raise ValueError('positive integer token cap required')
        sources, units = scope['sources'], scope['units']
        if len(sources) != 17 or len({s['source_id'] for s in sources}) != 17 or len([s for s in sources if s['role']=='answer-benefit']) != 14 or len([s for s in sources if s['role']=='figure-trial']) != 3:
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


def verify_profile(scope):
    path = PACKAGE / 'profile.json'
    profile = json.loads(path.read_text())
    if sha(path) != scope['profile_sha256']:
        raise ValueError('extraction profile hash differs')
    actual_files = {str(p.relative_to(PACKAGE)) for p in PACKAGE.rglob('*') if p.suffix in ('.py','.sql','.txt')}
    if actual_files != set(profile['files_sha256']):
        raise ValueError('profile package membership differs')
    for name, expected in profile['files_sha256'].items():
        target = (PACKAGE / name).resolve()
        if not target.is_relative_to(PACKAGE) or sha(target) != expected:
            raise ValueError('profile asset changed: ' + name)
    if profile['model_id'] != 'claude-haiku-5-5' or profile['per_request_reserve'] != 1064000:
        raise ValueError('unmeasured lane/envelope profile')
    calibration = REPO / 'research/FP/units/P6g-calibration.json'
    if sha(calibration) != profile['calibration_sha256']:
        raise ValueError('M6C calibration bytes changed')
    pins = {'vendor/prompt.txt':'e86dedec04583e9d30540a4e688788619bb5ba7a17f849a89c026c3cc5fc100e',
            'vendor/m6c_adapter.py':'1343025ec6caaa3833cd1c573bbb2714df7a4dea667a1a9594bc72713c1f4b24',
            'vendor/m3_validator.py':'c6d762d46ebf75b2450404307e8b53e72a05d4318984fc877407e75185d87e3e'}
    for name, expected in pins.items():
        if sha(PACKAGE / name) != expected:
            raise ValueError('frozen M3/M6C provenance pin differs: ' + name)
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
                formula='ceil(1.25 * sum(unit_source_tokens * medium_provider_tokens / medium_source_tokens)) + per_request_reserve')


def freeze(selection, output, catalog=None, records=None, tokenizer_path=None):
    from knowledge_base.evidence import EvidenceReader
    from tokenizers import Tokenizer
    profile_path = PACKAGE / 'profile.json'
    profile = json.loads(profile_path.read_text())
    if sha(tokenizer_path) != profile['source_tokenizer_sha256']:
        raise ValueError('source tokenizer differs from frozen M3 tokenizer')
    tokenizer = Tokenizer.from_file(str(tokenizer_path))
    result = dict(selection)
    result.update(schema_version='fp-graph-scope/v1', status='frozen-for-approval', pending=[],
                  profile_sha256=sha(profile_path), calibration_sha256=sha(REPO / 'research/FP/units/P6g-calibration.json'))
    review = result.get('transport_bound_review') or {}
    if not review.get('reviewer') or not review.get('evidence_record') or review.get('profile_sha256') != result['profile_sha256'] or review.get('single_request_bound_verified') is not True:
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
    result['budget'] = recommend_cap(result['units'], calibration, profile['per_request_reserve'])
    result['token_cap'] = result['budget']['recommendation']
    text = '# P6 — frozen bounded cloud extraction scope\n\n'
    if result['pending']:
        text += '**Status: frozen, extraction pending the transport-bound record.**\n\n'
    text += f"Frozen M3 source tokens: {sum(u['source_tokens'] for u in result['units']):,}; total provider-token cap: {result['token_cap']:,}.\n\n"
    text += 'Coordinator: put this exact file before Gary before extraction. Approval is its SHA-256. Any edit invalidates approval.\n\n'
    text += 'Token cap counts all provider input (including cache reads/writes) and output. No retries, fallback or second-check requests are included. Stop before an indivisible request cannot be reserved; unknown usage stops the job.\n\n'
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
    args = parser.parse_args()
    print(freeze(json.loads(args.selection.read_text()), args.output, args.catalog, args.records, args.tokenizer))


if __name__ == '__main__':
    main()
