"""AB6 strict Codex wire contracts and harness-owned checker evidence; no models."""
import copy
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from scripts.fp import ab_common as C
from scripts.fp import ab_label_check as L
from scripts.fp import ab_questions as Q
from test_fp_ab import Reader, command, curation_fixture


API_ERROR = (
    "Invalid schema for response_format 'codex_output_schema': "
    "'schema.properties.findings.items.properties.claim_checks.items.properties.evidence.items.properties.locator.properties' "
    "is required for object schemas. (invalid_json_schema)"
)
OWNED = ('unit_id', 'source_id', 'revision', 'locator', 'content_sha256')


def test_saved_ab5_schema_reproduces_exact_api_error_before_launch(tmp_path):
    old = C.load(Path(__file__).parent / 'fixtures/ab6/check-before-strict.json')
    path = tmp_path / 'schema.json'
    C.write(path, old)
    with patch('subprocess.run', side_effect=AssertionError('NO MODEL CALL')):
        with pytest.raises(ValueError) as error:
            C.argv(C.ASTRA, 'codex', path)
    assert str(error.value) == API_ERROR


@pytest.mark.parametrize('damage', ['properties', 'required', 'extra_required', 'additionalProperties', 'keyword'])
def test_codex_guard_checks_every_nested_object_and_rejects_unknown_keywords(tmp_path, damage):
    contract = C.schema('check')
    node = contract['properties']['findings']['items']['properties']['evidence']['items']
    if damage == 'properties':
        del node['properties']
    elif damage == 'required':
        node['required'].pop()
    elif damage == 'extra_required':
        node['required'].append('undeclared')
    elif damage == 'additionalProperties':
        node['additionalProperties'] = True
    else:
        node['not'] = {'type': 'null'}
    path = tmp_path / 'bad.json'
    C.write(path, contract)
    with pytest.raises(ValueError, match='Invalid schema'):
        C.argv(C.ASTRA, 'codex', path)


def check_case():
    curation, evidence = curation_fixture()
    bundle = Q.prepare_bundle(curation, Reader(evidence))
    slot = Q.slots_for(bundle)[0]
    original = bundle['originals'][0]
    hint = dict(passage_id=original['passage_id'], quote='Method A addresses', char_start=9999, char_end=99999)
    raw = dict(question=dict(qid=slot['qid'], wording='Which method addresses the problem?'), label=dict(
        expected_state='answer', required_atomic_claims=[dict(claim_id='c1', text='Method A addresses problem B.',
        direction='', negated=False, conditions='', evidence=[dict(hint, unit_id=original['unit_id'])])],
        acceptable_alternatives=[], evidence=[dict(hint, unit_id=original['unit_id'])],
        scope_qualifications=dict(limitations=['Bounded.'])))
    item, = C.materialize_items([raw], [slot], bundle, {})
    packet = Q.make_packet([slot], bundle, {}, items=[item])
    review = dict(packet_sha256=C.sha(C.encoded(packet)), findings=[dict(qid=slot['qid'], verdict='accept',
        reason='All claims supported.', claim_checks=[dict(claim_id='c1', verdict='supported', reason='Exact witness.',
        evidence=[copy.deepcopy(hint)])], scope_check=dict(scope_id=slot['scope_id'], complete=True,
        checked_passage_ids=bundle['scopes'][0]['passage_ids'], qualifications='Bounded.'), evidence=[hint])])
    return bundle, packet, review


def test_slim_check_materializes_every_owned_field_and_audits_without_mutating_raw():
    bundle, packet, review = check_case()
    before, audit = copy.deepcopy(review), []
    C.check_schema(review, 'check')
    fixed = L.validate_check(review, packet, bundle, audit=audit)
    assert review == before
    paths = ['/findings/0/evidence/0/', '/findings/0/claim_checks/0/evidence/0/']
    original = bundle['originals'][0]
    for ref in [fixed['findings'][0]['evidence'][0], fixed['findings'][0]['claim_checks'][0]['evidence'][0]]:
        assert all(ref[k] == original[k] for k in OWNED)
        C.check_evidence(ref, bundle, [original['unit_id']])
    assert audit[0]['filled_fields'] == {path + key: original[key] for path in paths for key in OWNED}
    assert len(audit[0]['quote_corrections']) == 2
    assert audit[0]['raw_review_sha256'] == C.sha(C.encoded(review))
    assert audit[0]['review_sha256'] == C.sha(C.encoded(fixed))


@pytest.mark.parametrize('field', OWNED)
def test_checker_rejects_even_correct_harness_owned_fields(field):
    bundle, packet, review = check_case()
    review['findings'][0]['evidence'][0][field] = bundle['originals'][0][field]
    with pytest.raises(ValueError):
        C.check_schema(review, 'check')
    with pytest.raises(ValueError, match='harness-owned field'):
        L.validate_check(review, packet, bundle)


@pytest.mark.parametrize('damage', ['unknown', 'outside_scope', 'quote', 'positive_empty'])
def test_slim_check_keeps_identity_scope_and_witness_gates(damage):
    bundle, packet, review = check_case()
    ref = review['findings'][0]['claim_checks'][0]['evidence'][0]
    if damage == 'unknown':
        ref['passage_id'] = 'forged'
    elif damage == 'outside_scope':
        ref['passage_id'] = bundle['originals'][-1]['passage_id']
        ref['quote'] = bundle['originals'][-1]['content'][:12]
    elif damage == 'quote':
        ref['quote'] = 'fabricated witness'
    else:
        ref.update(quote='', char_start=0, char_end=0)
    audit = []
    with pytest.raises(ValueError):
        L.validate_check(review, packet, bundle, audit=audit)
    assert audit == []


@pytest.mark.parametrize('name', ['author', 'tasks', 'reconcile'])
def test_claude_contracts_and_native_argv_keep_accepting_the_ab5_schemas(tmp_path, name):
    # AB5 canonical schema byte hashes: keep this regression portable/offline.
    hashes = dict(author='420bf91944697b9aa35f8eb26da37074ec2534a26cc33331aa39b504ab9e4afb',
                  tasks='15cf7e13de99ecf1a70bccb9127e345b7064ddec24a59d5afba6904085c61b2b',
                  reconcile='07f7e2b0e5a9c3e28a630bce98f340080306264907fc77f4b7f2eec1cf9c28f5')
    assert C.sha((C.ASSETS / 'schemas' / (name + '.json')).read_bytes()) == hashes[name]
    path = tmp_path / (name + '.json')
    C.write(path, C.schema(name))
    argv = C.argv(C.FABLE, 'claude', path)
    assert C.V.decode(argv[argv.index('--json-schema') + 1]) == C.schema(name)


def assert_strict_tree(node):
    """Independent instrument over emitted artifacts, not the production guard."""
    allowed = {'type', 'enum', 'properties', 'required', 'additionalProperties',
               'items', 'minItems', 'minLength', 'pattern', 'minimum'}
    assert not set(node) - allowed
    if node.get('type') == 'object':
        assert isinstance(node['properties'], dict)
        assert set(node['required']) == set(node['properties'])
        assert len(node['required']) == len(set(node['required']))
        assert node['additionalProperties'] is False
        for child in node['properties'].values():
            assert_strict_tree(child)
    if node.get('type') == 'array':
        assert_strict_tree(node['items'])


def test_every_emitted_codex_schema_initial_repair_and_recheck_is_strict(tmp_path):
    curation, evidence = curation_fixture()
    bundle = Q.prepare_bundle(curation, Reader(evidence))
    authored = Q.new_output(tmp_path / 'author')
    Q.prepare(curation, bundle, authored, execute=True, fable_command=command())
    output = Q.new_output(tmp_path / 'check')
    real_run, seen = subprocess.run, []

    def transport(argv, *, input, text, stdout, stderr, cwd, timeout):
        if argv[0] != 'codex':
            return real_run(argv, input=input, text=text, stdout=stdout, stderr=stderr, cwd=cwd, timeout=timeout)
        path = Path(argv[argv.index('--output-schema') + 1])
        emitted = C.load(path)
        assert_strict_tree(emitted)
        assert emitted == C.schema('check')
        seen.append(path)
        message = C.V.decode(input)
        packet = message['packet']
        findings = []
        scopes = {s['scope_id']: s for s in packet['scope_ledger']}

        def slim(refs):
            return [{k: r[k] for k in ('passage_id', 'quote', 'char_start', 'char_end')} for r in refs]

        for item in packet['items']:
            q, label = item['question'], item['label']
            disputed = q['qid'] == 'ab2-lookup-001' and 'Reconciled.' not in q['wording']
            findings.append(dict(qid=q['qid'], verdict='revise' if disputed else 'accept', reason='Synthetic bounded check.',
                claim_checks=[dict(claim_id=c['claim_id'], verdict='supported', reason='Exact witness.',
                                   evidence=slim(c['evidence'])) for c in label['required_atomic_claims']],
                scope_check=dict(scope_id=q['scope_id'], complete=True,
                                 checked_passage_ids=scopes[q['scope_id']]['passage_ids'], qualifications='Bounded.'),
                evidence=slim(label['evidence'])))
        review = {} if len(seen) == 1 else dict(packet_sha256=message['packet_sha256'], findings=findings)
        events = [dict(type='item.completed', item=dict(type='agent_message', text=json.dumps(review))),
                  dict(type='turn.completed', usage=dict(input_tokens=100, output_tokens=50))]
        stdout.write(''.join(json.dumps(e) + '\n' for e in events))
        return SimpleNamespace(returncode=0)

    with patch('subprocess.run', side_effect=transport):
        report = L.run(authored, output, bundle, execute=True, fable_command=command())
    assert report['accepted'] == 96 and report['unresolved'] == 0
    ledger = C.load(output / 'label_review/checker/run.json')
    codex = [c for c in ledger['calls'] if c['protocol'] == 'codex']
    assert len(codex) == len(seen) == 50  # 48 initial + 1 format repair + 1 recheck.
    assert codex[1]['repair_of'] == 1
    assert any(c['role'] == 'reconcile' for c in ledger['calls'])
    for call in codex:
        path = output / 'label_review/checker' / call['directory'] / 'schema.json'
        assert path in seen
        assert_strict_tree(C.load(path))
    for planned in C.load(output / 'commands.json'):
        argv = planned['argv']
        assert_strict_tree(C.load(argv[argv.index('--output-schema') + 1]))
    audits = [a for a in C.load(output / 'materialization.json')['reviews'] if a['role'] == 'check']
    assert len(audits) == 49
    assert all(a['filled_fields'] for a in audits)
