"""Offline v5 refreeze, delegated approval and 6,400-token fake-run sizing proof.

Run after probe_p6q_dispatch.py passes. Reads the catalog and historical scope;
never starts a model CLI or writes the catalog/production graph.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import tempfile

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from knowledge_base.evidence import EvidenceReader
from knowledge_base.graph.accept import audit_run
from knowledge_base.graph.extract import run
from knowledge_base.graph.scope import PACKAGE, REPO, freeze, load_scope, sha, verify_profile
from knowledge_base.graph.transport import DISPATCH_BASIS, input_admission, invocation_reserve

OLD_APPROVAL = 'c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5'


def write_new(path, value):
    with path.open('x') as stream:
        stream.write(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def fake_usage(prompt, text, profile):
    """Known 6,400-token usage; this executor performs no network or subprocess I/O."""
    admission = input_admission(prompt, text)
    dispatches = [dict(at=datetime.now(timezone.utc).isoformat(), ordinal=1,
                      body_bytes=admission['controlled_input_bytes'] + 3_210,
                      max_tokens=64_000, status=200, forwarded=True)]
    return dict(raw_output='{"entities":[],"relations":[]}', tokens_in=3_200, tokens_out=3_200,
                model_reported=profile['model_id'], transport_status=None,
                dispatches_observed=1, dispatch_count_basis=DISPATCH_BASIS,
                provider_record=dict(model=profile['model_id'], cli_num_turns=1,
                    input_admission=admission, dispatches_observed=1, dispatches=dispatches,
                    dispatch_count_basis=DISPATCH_BASIS,
                    usage=dict(input_tokens=3_200, output_tokens=3_200,
                               cache_read_input_tokens=0, cache_creation_input_tokens=0)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, required=True)
    parser.add_argument('--tokenizer', type=Path, required=True)
    args = parser.parse_args()
    units = REPO / 'research/FP/units'
    old_path = units / 'P6p-scope-v4.md'
    old = load_scope(old_path, OLD_APPROVAL)
    verify_profile(old, historical=True)
    checks_path = units / 'P6q-dispatch-checks.json'
    checks = json.loads(checks_path.read_text())
    from scripts.fp.probe_p6q_dispatch import verify
    evidence_path = units / 'P6q-dispatch-evidence.json'
    evidence = json.loads(evidence_path.read_text())
    # Compare recomputed results with the recorded table, not only its PASS string.
    assert verify(evidence, units / 'P6q-dispatch-provider.jsonl') == checks
    assert checks['verdict'] == 'PASS' and checks['no_cloud_request'] is True
    profile_hash = sha(PACKAGE / 'profile-v5.json')
    assert evidence['pins']['profile'] == profile_hash
    profile = verify_profile(dict(profile_file='profile-v5.json', profile_sha256=profile_hash))
    old_selection = units / 'P6p-selection-v4.json'
    selection = json.loads(old_selection.read_text())
    selection.update(scope_id='fp-P6q/quote-strict-v5', snapshot='fp-P6q/v5', profile_file='profile-v5.json')
    selection['refreeze'] = dict(previous_scope_sha256=OLD_APPROVAL,
        previous_profile_sha256=old['profile_sha256'], previous_selection_sha256=sha(old_selection),
        authority="Gary's Unit P6q instruction; same units and same remaining cap")
    selection['transport_bound_review'] = dict(reviewer="coordinator on Gary's delegation",
        evidence_record='research/FP/units/P6q-dispatch-checks.json sha256:' + sha(checks_path),
        profile_sha256=profile_hash, invocation_bound_verified=True,
        max_dispatches_per_invocation=2, single_request_bound_verified=False,
        per_unit_input_bound_verified=True,
        historical_subscription_attestation=old['transport_bound_review']['evidence_record'])
    selection_path, scope_path = units / 'P6q-selection-v5.json', units / 'P6q-scope-v5.md'
    write_new(selection_path, selection)
    approved = freeze(selection, scope_path, catalog=args.catalog, tokenizer_path=args.tokenizer)
    scope = load_scope(scope_path, approved)
    assert scope['units'] == old['units'] and scope['sources'] == old['sources']
    assert len(scope['units']) == 188 and scope['token_cap'] == old['token_cap'] == 2_155_532
    rows = [dict(unit_id=u['unit_id'], input_upper_bound=scope['input_admissions'][u['unit_id']]['input_upper_bound'],
                 tokens_reserved=invocation_reserve(profile, scope['input_admissions'][u['unit_id']])) for u in scope['units']]
    with tempfile.TemporaryDirectory(prefix='P6q-sizing-') as temp, EvidenceReader(args.catalog) as reader:
        receipt = run(scope_path, approved, Path(temp) / 'fake-run', reader, executor=fake_usage)
        audit_run(Path(temp) / 'fake-run', scope, approved)
        assert receipt['state'] == 'complete' and len(receipt['units']) == 188
        assert receipt['tokens_charged'] == 188 * 6_400
    sizing = dict(schema_version='fp-P6q-sizing/v1', scope_sha256=approved, profile_sha256=profile_hash,
        unit_count=188, token_cap=scope['token_cap'], no_cloud_request=True,
        reservation_min=min(r['tokens_reserved'] for r in rows),
        reservation_max=max(r['tokens_reserved'] for r in rows),
        input_bound_min=min(r['input_upper_bound'] for r in rows),
        input_bound_max=max(r['input_upper_bound'] for r in rows),
        at_6400_tokens_per_unit=dict(state=receipt['state'], units_fit=len(receipt['units']),
            tokens_charged=receipt['tokens_charged'], remaining=scope['token_cap'] - receipt['tokens_charged'],
            max_prior_usage_plus_next_reservation=max(i * 6_400 + r['tokens_reserved'] for i, r in enumerate(rows)),
            instrument='production run + audit_run with offline fake executor, exactly 6,400 recorded tokens per unit in frozen order',
            limitation='Planning scenario based on observed average, not a guarantee of future provider usage'),
        units=rows)
    write_new(units / 'P6q-sizing.json', sizing)
    approval = dict(schema_version='fp/graph-scope-approval@1', date='2026-10-20',
        approver="coordinator on Gary's delegation", scope_file='research/FP/units/P6q-scope-v5.md',
        approved_scope=approved, profile_sha256=profile_hash, selection_sha256=sha(selection_path),
        token_cap=scope['token_cap'], source_count=len(scope['sources']), unit_count=188,
        prompt_file='knowledge_base/graph/' + profile['prompt_file'], prompt_bytes=profile['prompt_bytes'],
        prompt_sha256=profile['prompt_sha256'], evidence_record=selection['transport_bound_review']['evidence_record'],
        authority="Gary's Unit P6q instruction; refreeze and delegated exact-scope approval as in P6p; pi-mind/wiki/decisions.md 2026-10-20 Graph review, absence rule, re-extraction",
        scope_of_approval='Exactly the same 188 quote-only retries and 2,155,532 remaining total; v5 per-unit reservation and continuation guard. Preparation and local fake verification only in P6q.',
        supersedes_scope_sha256=OLD_APPROVAL,
        base_scope_sha256=scope['reextraction']['base_scope_sha256'],
        base_tokens_charged=scope['reextraction']['base_tokens_charged'])
    write_new(units / 'P6q-approval.json', approval)
    assert sha(old_path) == OLD_APPROVAL
    print(json.dumps(dict(scope_sha256=approved, profile_sha256=profile_hash,
                         selection_sha256=sha(selection_path), reservation_min=sizing['reservation_min'],
                         reservation_max=sizing['reservation_max'], units_fit=188), sort_keys=True))


if __name__ == '__main__':
    main()
