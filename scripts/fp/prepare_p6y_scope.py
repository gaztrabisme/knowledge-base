"""Offline full-v5 rebuild preparation and real-catalog, fake-executor sizing.

Exclusive outputs preserve history. No model CLI is launched by this script.
"""
import argparse
import copy
import json
import math
from pathlib import Path
import sys
import tempfile

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from knowledge_base.evidence import EvidenceReader
from knowledge_base.graph.accept import audit_run
from knowledge_base.graph.extract import preflight, run
from knowledge_base.graph.scope import APPROVED_TOKEN_CAP, PACKAGE, REPO, freeze, load_scope, sha, verify_profile
from knowledge_base.graph.transport import invocation_reserve
from scripts.fp.prepare_p6q_scope import fake_usage

APPROVER = "coordinator on Huy's delegation (2026-10-31)"


def write_new(path, value):
    with path.open('x') as stream:
        stream.write(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def sizing(scope, profile):
    """Sequential admission uses prior charged usage + NEXT reserve, never their sum."""
    reserves = [invocation_reserve(profile, scope['input_admissions'][u['unit_id']]) for u in scope['units']]
    n = len(reserves)
    scenarios = {}
    # Actual individual receipts are lost. Use observed means, explicitly named.
    means = {'v3_mean': 3_986_330 / 631, 'v5_retry_mean': 1_331_093 / 188,
             'v5_retry_mean_plus_25_percent': 1.25 * 1_331_093 / 188,
             'old_two_run_total_spread_over_full_scope': 5_317_423 / 631}
    for name, mean in means.items():
        per_unit = math.ceil(mean)
        prefixes = [i * per_unit + reserve for i, reserve in enumerate(reserves)]
        minimum = max(max(prefixes), n * per_unit)
        scenarios[name] = dict(tokens_per_unit=per_unit, estimated_charged=n * per_unit,
                               smallest_cap_for_scenario=minimum, all_units_fit=minimum <= scope['token_cap'])
    return dict(unit_count=n, token_cap=scope['token_cap'], reservation_min=min(reserves),
                reservation_max=max(reserves), every_reservation_fits=max(reserves) <= scope['token_cap'],
                guarantee_at_full_envelope_cap=sum(reserves),
                method='ceil(recorded run charged tokens / run unit count), assigned to each frozen unit; max(sum prior usage + next reserve, final charged total). Aggregate-derived means, NOT recovered per-unit measurements.',
                recorded_v3=dict(tokens=3_986_330, units=631), recorded_v5_retry=dict(tokens=1_331_093, units=188),
                evidence='research/FP/units/row11-accept-graph-2026-10-21.log and P6q-run.md',
                actual_per_unit_usage='not found in tracked files; raw run/usage records lost',
                v3_start_end_timestamps='not found in tracked files; no measured wall-clock estimate available',
                limitation='Forecasts cannot guarantee completion. Worst-case cumulative envelope is the sum of reserves; no cap expansion is approved. Stop/reconcile if actual next reservation cannot fit.',
                scenarios=scenarios,
                units=[dict(unit_id=u['unit_id'], tokens_reserved=r) for u, r in zip(scope['units'], reserves)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, required=True)
    parser.add_argument('--tokenizer', type=Path, required=True)
    args = parser.parse_args()
    directory = REPO / 'research/FP/units'
    selection_path = directory / 'P6y-selection.json'
    scope_path = directory / 'P6y-scope.md'
    original_path = directory / 'P6-selection-v3.json'
    old_scope_path = directory / 'P6-scope-v3-attested.md'
    old = load_scope(old_scope_path, 'bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf')
    selection = copy.deepcopy(json.loads(original_path.read_text()))
    profile_hash = sha(PACKAGE / 'profile-v5.json')
    selection.update(scope_id='fp-P6y/full-quote-strict-v5', snapshot='fp-P6y/v5',
                     profile_file='profile-v5.json', approved_token_cap=APPROVED_TOKEN_CAP)
    selection['selection_notes'] = ['Full rebuild: original raw extractions and graph were lost after the ignored unit worktree was removed.',
                                    'Exactly the ordered P6-selection-v3 sources, revisions, units, subscopes and requirements; one v5 run, no retry provenance.']
    selection['rebuild'] = dict(original_selection_sha256=sha(original_path), original_scope_sha256=sha(old_scope_path),
                               reason='The original data was lost when the git-ignored unit worktree was removed.')
    checks = directory / 'P6q-dispatch-checks.json'
    selection['transport_bound_review'] = dict(reviewer=APPROVER, profile_sha256=profile_hash,
        evidence_record='research/FP/units/P6q-dispatch-checks.json sha256:' + sha(checks),
        invocation_bound_verified=True, per_unit_input_bound_verified=True,
        max_dispatches_per_invocation=2, single_request_bound_verified=False,
        historical_subscription_attestation=old['transport_bound_review']['evidence_record'],
        basis='Unchanged v5 prompt/transport/accounting; recorded P6q bounds plus recomputed admissions for every full-scope original. Output safety patch pinned separately in scope.py.')
    write_new(selection_path, selection)
    approval_hash = freeze(selection, scope_path, catalog=args.catalog, tokenizer_path=args.tokenizer)
    scope = load_scope(scope_path, approval_hash)
    profile = verify_profile(scope)
    assert scope['sources'] == old['sources'] and scope['units'] == old['units']
    assert scope['subscopes'] == old['subscopes'] and scope['requirements'] == old['requirements']
    assert len(scope['units']) == 631 and not scope.get('reextraction')
    result = sizing(scope, profile)
    assert result['every_reservation_fits'] and all(s['all_units_fit'] for s in result['scenarios'].values()), result
    # Real validation and durable run/auditor, with local in-process fake usage.
    # This temporary run is expressly synthetic; never publish it as extraction.
    mean = result['scenarios']['v5_retry_mean']['tokens_per_unit']
    def fake(prompt, text, p):
        value = fake_usage(prompt, text, p)
        value.update(tokens_in=mean // 2, tokens_out=mean - mean // 2)
        value['provider_record']['usage'].update(input_tokens=value['tokens_in'], output_tokens=value['tokens_out'])
        return value
    with tempfile.TemporaryDirectory(prefix='P6y-offline-') as temp, EvidenceReader(args.catalog) as reader:
        output = Path(temp) / 'synthetic-run'
        preflight(scope_path, approval_hash, output, reader)
        receipt = run(scope_path, approval_hash, output, reader, executor=fake)
        audit_run(output, scope, approval_hash)
        assert receipt['state'] == 'complete' and len(receipt['units']) == 631
        result['offline_execution'] = dict(state=receipt['state'], units=len(receipt['units']), tokens_charged=receipt['tokens_charged'],
                                           model_calls=0, executor='in-process fake with v5 aggregate-derived mean; not real extraction')
    result.update(scope_sha256=approval_hash, profile_sha256=profile_hash, selection_sha256=sha(selection_path),
                  catalog=str(args.catalog.resolve()), source_tokens=sum(u['source_tokens'] for u in scope['units']),
                  original_frozen_membership_equal=True, original_selection_sha256=sha(original_path))
    write_new(directory / 'P6y-sizing.json', result)
    write_new(directory / 'P6y-approval.json', dict(schema_version='fp/graph-scope-approval@1',
        date='2026-10-31', approved_by=APPROVER, reason=selection['rebuild']['reason'],
        scope_file=str(scope_path.relative_to(REPO)), approved_scope=approval_hash,
        selection_sha256=sha(selection_path), profile_sha256=profile_hash,
        token_cap=scope['token_cap'], unit_count=631, source_count=17,
        authority='Unit G1 instruction; existing 6,141,862-token cap; one full v5 rebuild',
        transport_bound_review=selection['transport_bound_review']))
    print(json.dumps({k: result[k] for k in ('scope_sha256','unit_count','source_tokens','reservation_min','reservation_max','scenarios','offline_execution')}, indent=2))


if __name__ == '__main__':
    main()
