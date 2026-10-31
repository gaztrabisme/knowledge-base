"""Offline acceptance: no model calls; pending prerequisites exit 2, faults exit 1."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from .scope import APPROVED_TOKEN_CAP, DEFAULT_SCOPE, REPO, load_scope, sha, verify_profile

# Gary's 2026-10-20 C078 decision: exact standing text limits, not a wildcard
# exemption for unit-specific omissions or processing/review failures.
C078_STANDING_GAPS = frozenset({
    'Unavailable to text extraction: image',
    'Unavailable to text extraction: audio',
    'Unavailable to text extraction: video',
    'Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.',
    'Known defects preserved: dropped short final group; repeated heading suffixes.',
    'Historical truncation extent and exact quote checks: not found.',
})
PARTIAL_REVIEW_DECISION = ('pi-mind/wiki/decisions.md, 2026-10-20, '
                           '"Graph review, absence rule, re-extraction"')
DEFAULT_RUN = REPO / 'data/fp/graph/P6y/run'
DEFAULT_DATABASE = REPO / 'data/fp/graph/P6y/graph.duckdb'
DEFAULT_FIXTURES = REPO / 'data/fp/graph/P6y/c078-live/fixtures.json'
DEFAULT_APPROVAL = REPO / 'research/FP/units/P6y-approval.json'


def c078_result(tools, case):
    """C078 text-review conclusion; preserve the full certificate and its limits.

    This is deliberately separate from general graph coverage: only C078 labels
    undergo independent review of every required original at the gate below.
    """
    from .tools import GraphTools
    probe = (GraphTools(tools.store, tools.reader, ledger_overrides=case['ledger_overrides'])
             if case['kind'] == 'incomplete' else tools)
    result = probe.call(case['request'])
    data = result['data']
    if data is None:
        return result
    cert = data['certificate']
    data['stated_limits'] = sorted(set(cert['omissions']) & C078_STANDING_GAPS)
    text_cert = dict(cert, omissions=[g for g in cert['omissions'] if g not in C078_STANDING_GAPS])
    if (case['kind'] == 'no-support' and data['conclusion'] == 'unknown'
            and not data['evidence'] and not data['ambiguities']
            and set(case['original_text_checks']) == set(cert['required_units'])
            and probe.complete(text_cert)):
        data['conclusion'] = 'no-indexed-evidence-in-scope'
    return result


def audit_run(directory, scope, approved_scope, *, allow_incomplete=False, historical=True):
    """Audit existing receipts; new extraction has its own current-profile gate."""
    directory = Path(directory)
    receipt = json.loads((directory / 'run.json').read_text())
    if receipt['schema_version'] != 'fp-graph-run/v1' or receipt['approved_scope_sha256'] != approved_scope or receipt['profile_sha256'] != scope['profile_sha256'] or receipt['token_cap'] != scope['token_cap']:
        raise ValueError('run approval/profile/cap differs from frozen scope')
    expected = {u['unit_id'] for u in scope['units']}
    rows = receipt['units']
    if len({r['unit_id'] for r in rows}) != len(rows) or not {r['unit_id'] for r in rows} <= expected:
        raise ValueError('run has duplicate or out-of-scope units')
    total = 0
    profile = verify_profile(scope, historical=historical) if historical else verify_profile(scope)
    from .transport import invocation_reserve
    v5 = profile['schema_version'] == 'fp-graph-profile/v5'
    for row in rows:
        admission = scope['input_admissions'][row['unit_id']] if v5 else None
        reserve = invocation_reserve(profile, admission)
        input_limit = admission['input_upper_bound'] if v5 else profile['per_request_input_limit']
        if v5 and row.get('input_admission') != admission:
            raise ValueError('per-unit input admission differs from frozen scope')
        if row['status'] != 'returned' or row['usage_unknown']:
            raise ValueError('run contains unknown usage or unresolved reservation')
        if any(type(row[k]) is not int or row[k] < 0 for k in ('tokens_in','tokens_out','tokens_charged','tokens_reserved')):
            raise ValueError('invalid per-unit token accounting')
        if row['tokens_in'] + row['tokens_out'] != row['tokens_charged'] or row['tokens_reserved'] != reserve or row['tokens_charged'] > row['tokens_reserved']:
            raise ValueError('per-unit token accounting/envelope differs')
        count = row.get('dispatches_observed')
        if type(count) is not int or not 1 <= count <= profile['max_dispatches_per_invocation']:
            raise ValueError('per-invocation dispatch allowance exceeded or unknown')
        if row['tokens_in'] > count * input_limit or row['tokens_out'] > count * profile['per_request_output_limit']:
            raise ValueError('per-invocation input/output envelope exceeded')
        if total + row['tokens_reserved'] > scope['token_cap']:
            raise ValueError('request admitted without sufficient token reservation')
        total += row['tokens_charged']
        if row['model_reported'] != profile['model_id'] or row['transport_status']:
            raise ValueError('unexpected model or transport failure')
        raw = (directory / row['raw_file']).resolve()
        if not raw.is_relative_to(directory.resolve()) or sha(raw) != row['raw_sha256']:
            raise ValueError('raw response path/hash differs')
        provider_path = (directory / row['provider_file']).resolve()
        if not provider_path.is_relative_to(directory.resolve()) or sha(provider_path) != row['provider_sha256']:
            raise ValueError('provider accounting path/hash differs')
        provider = json.loads(provider_path.read_text())
        from .transport import DISPATCH_BASIS
        if provider.get('dispatches_observed') != count or provider.get('cli_num_turns') != count or provider.get('dispatch_count_basis') != DISPATCH_BASIS or row.get('dispatch_count_basis') != DISPATCH_BASIS:
            raise ValueError('relay dispatch accounting differs from per-invocation record')
        records = provider.get('dispatches')
        if not isinstance(records, list) or records != row.get('dispatches') or len(records) != count:
            raise ValueError('missing or inconsistent relay dispatch receipt')
        for ordinal, dispatch in enumerate(records, 1):
            if (dispatch.get('ordinal') != ordinal or not dispatch.get('at')
                    or dispatch.get('forwarded') is not True or dispatch.get('status') != 200
                    or type(dispatch.get('body_bytes')) is not int
                    or not 0 < dispatch['body_bytes'] <= input_limit
                    or type(dispatch.get('max_tokens')) is not int
                    or not 0 < dispatch['max_tokens'] <= profile['per_request_output_limit']):
                raise ValueError('relay dispatch receipt violates the wire envelope')
        if v5 and provider.get('input_admission') != admission:
            raise ValueError('provider input admission differs from frozen unit')
        admission = provider.get('input_admission', {})
        if admission.get('admitted') is not True or type(admission.get('input_upper_bound')) is not int or admission['input_upper_bound'] > profile['per_request_input_limit']:
            raise ValueError('missing or over-bound input admission')
        usage = provider['usage']
        values = [usage.get(k,0) for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens')]
        if any(type(v) is not int or v < 0 for v in values) or sum(values) != row['tokens_in'] or type(usage.get('output_tokens')) is not int or usage['output_tokens'] != row['tokens_out'] or provider['model'] != row['model_reported']:
            raise ValueError('provider accounting differs from per-unit tokens/model')
    if total != receipt['tokens_charged'] or total > scope['token_cap']:
        raise ValueError('token total differs or cap exceeded')
    if not (allow_incomplete and receipt['state'] == 'running') and (receipt['state'] != 'complete' or {r['unit_id'] for r in rows} != expected):
        raise ValueError('extraction is incomplete; missing units remain unknown')
    return receipt


def audit_graph_runs(store, scopes, approvals, directories, receipts):
    """Bind all approved receipts, including superseded quarantined responses."""
    from scripts.fp.graph_review import bind_scope
    ordered = bind_scope(store, scopes, approvals)
    recorded = store.rows("SELECT value FROM graph_meta WHERE key='build_runs'")
    if not recorded:
        raise ValueError('graph acceptance requires recorded build runs')
    by_hash = {h: (s, Path(d), r) for s, h, d, r in zip(scopes, approvals, directories, receipts)}
    build_runs = json.loads(recorded[0]['value'])
    expected_runs = []
    expected_raws = {}
    for built in build_runs:
        scope, directory, receipt = by_hash[built['scope_sha256']]
        expected_runs.append(dict(scope_sha256=built['scope_sha256'], profile_sha256=scope['profile_sha256'],
                                  run_sha256=sha(directory / 'run.json'), tokens_charged=receipt['tokens_charged']))
        for row in receipt['units']:
            key = (row['unit_id'], scope['profile_sha256'])
            if key in expected_raws:
                raise ValueError('duplicate graph extraction binding')
            expected_raws[key] = (directory / row['raw_file']).read_text()
    if build_runs != expected_runs:
        raise ValueError('graph build run receipt hash/profile/token binding differs')
    total = sum(r['tokens_charged'] for r in receipts)
    if total > APPROVED_TOKEN_CAP:
        raise ValueError('combined run token cap exceeded')
    actual = store.rows('SELECT unit_id,profile,raw_output FROM extractions')
    if (len(actual) != len(expected_raws)
            or any(expected_raws.get((r['unit_id'], r['profile'])) != r['raw_output'] for r in actual)
            or len({(r['unit_id'], r['profile']) for r in actual}) != len(actual)):
        raise ValueError('graph extraction differs from run raw response/profile membership')
    print(f'PASS: exact build scope/run binding; combined {total:,} / {APPROVED_TOKEN_CAP:,} tokens')
    return ordered


def c078(path, tools, scope):
    """Real source fixtures require external, independent original-text labels.

    This gate does not manufacture an independent label from a graph miss.
    The synthetic unit tests remain a separate software regression instrument.
    """
    fixtures = json.loads(Path(path).read_text())
    if fixtures['scope_sha256'] != scope or fixtures['label_author'] == fixtures['independent_checker'] or not fixtures['independent_checker']:
        raise ValueError('C078 labels require scope binding and distinct original-text checker')
    cases = fixtures['cases']
    if len(cases) != 36 or len({c['case_id'] for c in cases}) != 36:
        raise ValueError('C078 needs exactly 36 distinct cases')
    by_id = {c['case_id']:c for c in cases}
    for kind, expected, count in [('known-present','supported',12),('no-support','no-indexed-evidence-in-scope',12),('incomplete','unknown',12)]:
        selected = [c for c in cases if c['kind'] == kind]
        if len(selected) != count:
            raise ValueError('C078 needs 12 cases in each of three populations')
        for case in selected:
            if case['expected'] != expected or not case['original_text_checks'] or not case['independent_review_record']:
                raise ValueError('C078 fixture lacks original-text evidence/review')
            args = case['request']['arguments']
            required, _ = tools.scope(args['scope'])
            checks = case['original_text_checks']
            if not isinstance(checks, dict) or not set(checks) <= set(required):
                raise ValueError('original-text checks must identify required catalog units')
            if kind == 'known-present':
                # Fixtures cite original units, not assertion IDs. Require trusted
                # support there for this topic/predicate; neighbours may be pending.
                topics = tools.resolve_topic(args['topic'])
                support = [a for a in tools.edges(args['scope'])
                           if a['unit_id'] in checks and a['predicate'] == args.get('predicate')
                           and not a['negated'] and any(tools.store.resolve(a[s]) in topics
                                                      for s in ('subject', 'object'))]
                if not support or any(not tools.store.rows(
                        "SELECT 1 FROM reviews WHERE assertion_id=? AND verdict='accepted'", [a['id']])
                        for a in support):
                    raise ValueError('C078 cited support lacks accepted semantic review: ' + case['case_id'])
            else:
                # A pending assertion could contain the relation whose absence is
                # claimed, including when processing is made incomplete by a probe.
                unreviewed = tools.store.rows(
                    'SELECT a.id FROM assertions a WHERE unit_id IN (' + ','.join('?' for _ in required) + ') '
                    "AND (semantic_state='pending' OR NOT EXISTS "
                    '(SELECT 1 FROM reviews r WHERE r.assertion_id=a.id AND r.verdict=a.semantic_state))', required)
                if unreviewed:
                    raise ValueError('C078 required assertions lack semantic review: ' + case['case_id'])
            if kind == 'incomplete':
                base = by_id.get(case.get('base_case_id'))
                if not base or base['kind'] != 'no-support' or case['request'] != base['request'] or not case.get('ledger_overrides'):
                    raise ValueError('incomplete probe must change required processing of a no-support case')
            result = c078_result(tools, case)
            if result['data'] is None or result['data']['conclusion'] != expected:
                raise ValueError('C078 false absence/unknown/positive mismatch: ' + case['case_id'])
            if result['metadata']['omitted_count'] and not result['metadata']['budget_truncation']:
                raise ValueError('C078 silent truncation')
            cert = result['data']['certificate']
            case_result = dict(conclusion=result['data']['conclusion'], stated_limits=result['data']['stated_limits'])
            if (case.get('case_result') is not None or case_result['stated_limits']) and case.get('case_result') != case_result:
                raise ValueError('C078 case result/stated limits differ: ' + case['case_id'])
            for unit_id, check in checks.items():
                units = tools.store.rows('SELECT * FROM units WHERE unit_id=?', [unit_id])
                if len(units) != 1 or check['content_sha256'] != units[0]['content_sha256'] or not check['review_record']:
                    raise ValueError('original-text review/check hash differs')
                u = units[0]
                ev = tools.reader.read(source_id=u['source_id'], locator=json.loads(u['locator']), revision=u['source_revision'])
                if ev['content_sha256'] != check['content_sha256']:
                    raise ValueError('reviewed original no longer opens exactly')
            if kind == 'incomplete' and not set(case['ledger_overrides']) <= set(cert['required_units']):
                raise ValueError('incomplete probe changes a unit outside required scope')
            if kind == 'no-support' and set(case['original_text_checks']) != set(cert['required_units']):
                raise ValueError('no-support label did not check every required original')
            if kind == 'known-present' and not result['data']['evidence']:
                raise ValueError('known-present case has no catalog evidence')
    return len(cases)


def audit_review_boundary(store, reader):
    """Exercise all five real tools at deterministic pending/rejected endpoints.

    Use a disposable graph copy, preserving all original assertions, endpoints,
    extraction states and profiles. Suspend accepted support only in that copy:
    otherwise a reviewed assertion at the same endpoint could legitimately yield
    `supported`, or hide a leak behind an identical evidence-read. Register narrow
    probe scopes/requirements there; never write to the supplied graph or catalog.
    """
    from .store import GraphStore
    from .tools import GraphTools
    counts = {state: 0 for state in ('accepted', 'rejected', 'pending')}
    counts.update({r['semantic_state']: r['n'] for r in store.rows(
        'SELECT semantic_state,count(*) AS n FROM assertions GROUP BY semantic_state')})
    samples = []
    for state in ('pending', 'rejected'):
        # Round-robin predicates, then stable assertion ID; at most 12 per state.
        samples.extend(store.rows(
            'SELECT * FROM assertions WHERE semantic_state=? '
            'QUALIFY row_number() OVER (PARTITION BY predicate ORDER BY id)<=12 '
            'ORDER BY row_number() OVER (PARTITION BY predicate ORDER BY id),predicate,id LIMIT 12', [state]))
    calls = 0
    if samples:
        with tempfile.TemporaryDirectory(prefix='fp-graph-review-') as directory:
            path = Path(directory) / 'probe.duckdb'
            shutil.copyfile(store.path, path)
            with GraphStore.writer(path) as probe:
                probe.db.execute("UPDATE assertions SET semantic_state='pending' WHERE semantic_state='accepted'")
                tools = GraphTools(probe, reader)
                for row in samples:
                    scope_id = 'accept-review:' + row['id']
                    probe.add_scope(scope_id, [row['unit_id']])
                    requests = [('graph_evidence', dict(assertion_id=row['id'], revision=store.snapshot))]
                    for side in ('subject', 'object'):
                        endpoint = row[side]
                        set_id = scope_id + ':' + side
                        probe.db.execute('INSERT INTO requirements VALUES (?,?,?,?)',
                                         [set_id, 'review-boundary', endpoint, row['predicate']])
                        requests.extend([
                            ('graph_evidence', dict(entity_id=endpoint, revision=store.snapshot)),
                            ('graph_subgraph', dict(entity_id=endpoint, predicates=[row['predicate']], direction='both')),
                            ('coverage', dict(topic=endpoint, requirement='review-boundary', predicate=row['predicate'],
                                              scope=scope_id, snapshot=store.snapshot)),
                            ('coverage_gaps', dict(requirement_set_id=set_id, scope=scope_id, snapshot=store.snapshot))])
                    subject = probe.rows('SELECT node_type FROM canonical_nodes WHERE node_id=?',
                                         [probe.resolve(row['subject'])])[0]['node_type']
                    method, problem = ((row['object'], row['subject']) if subject == 'Problem'
                                       else (row['subject'], row['object']))
                    requests.append(('graph_who_tried', dict(method_ids=[method], problem_ids=[problem],
                                                           predicate=row['predicate'], direction='both', scope=scope_id)))
                    for operation, arguments in requests:
                        result = tools.call(dict(schema_version='mind-tool-request/v1', operation=operation,
                                                 arguments=arguments, context=store.context))
                        data, meta = result['data'], result['metadata']
                        safe = data is not None and not meta['errors'] and not meta['omitted_count'] and not meta['sources']
                        if operation in ('graph_evidence', 'graph_subgraph'):
                            safe = safe and data == []
                        elif operation == 'coverage_gaps':
                            # A disappeared requirement would falsely imply support.
                            safe = (safe and len(data) == 1 and data[0]['requirement_id'] == 'review-boundary'
                                    and data[0]['state'] in ('not-acquired', 'not-indexed', 'extraction-incomplete',
                                                            'no-extracted-support', 'insufficient-support')
                                    and not data[0]['nearby_evidence'])
                        elif operation == 'coverage':
                            safe = safe and data['conclusion'] in ('unknown', 'no-indexed-evidence-in-scope') and not data['evidence']
                        else:
                            safe = safe and data['absence_state'] in ('unknown', 'no-indexed-evidence-in-scope') and not data['relationships']
                        if safe and operation in ('coverage', 'coverage_gaps', 'graph_who_tried') and row['semantic_state'] == 'pending':
                            cert = data[0]['certificate'] if operation == 'coverage_gaps' else data['certificate']
                            safe = any(g.endswith(' assertions await semantic review') for g in cert['omissions'])
                            if operation == 'coverage_gaps':
                                safe = safe and data[0]['state'] in ('not-acquired', 'not-indexed', 'extraction-incomplete')
                            else:
                                safe = safe and data['conclusion' if operation == 'coverage' else 'absence_state'] == 'unknown'
                        if not safe:
                            raise ValueError(f'semantic trust boundary: {operation} surfaced untrusted support or invalid probe response ({row["semantic_state"]}, {row["id"]})')
                        calls += 1
    return counts, len(samples), calls


def validate_live_contracts(store, reader, scope):
    """Validate actual stored assertion/evidence values, not only synthetic shapes."""
    from .tools import GraphTools
    tools = GraphTools(store, reader)
    context = scope['context']
    def req(operation, arguments):
        return dict(schema_version='mind-tool-request/v1',operation=operation,arguments=arguments,context=context)
    first = store.rows('SELECT * FROM trusted_assertions ORDER BY id LIMIT 1')[0]
    method = store.rows("SELECT node_id FROM canonical_nodes WHERE node_type='Method' ORDER BY node_id LIMIT 1")
    problem = store.rows("SELECT node_id FROM canonical_nodes WHERE node_type='Problem' ORDER BY node_id LIMIT 1")
    requests = [req('graph_evidence',dict(assertion_id=first['id'],revision=store.snapshot)),
                req('graph_subgraph',dict(entity_id=first['subject'],predicates=[first['predicate']],direction='both')),
                req('graph_who_tried',dict(method_ids=[method[0]['node_id'] if method else 'unresolved-method'],
                                         problem_ids=[problem[0]['node_id'] if problem else 'unresolved-problem'],
                                         predicate='APPLIED_TO',direction='out',scope=scope['scope_id'])),
                req('coverage',dict(topic=first['subject'],requirement='application',predicate=first['predicate'],scope=scope['scope_id'],snapshot=store.snapshot)),
                req('coverage_gaps',dict(requirement_set_id='unregistered-set',scope=scope['scope_id'],snapshot=store.snapshot))]
    cases = [(direction + '.' + r['operation'], r if direction=='request' else tools.call(r)) for r in requests for direction in ('request','response')]
    # Validate every trusted assertion (not only the first bounded page).
    for row in store.rows('SELECT * FROM trusted_assertions ORDER BY id'):
        assertion = tools.assertion(row)
        cases.append(('response.graph_subgraph',dict(schema_version='mind-tool-response/v1',data=[assertion],metadata=tools.metadata(assertion['evidence']))))
    with tempfile.TemporaryDirectory(prefix='fp-graph-contracts-') as directory:
        path = Path(directory) / 'cases.json'
        path.write_text(json.dumps(cases,ensure_ascii=False))
        program = 'import json,sys; from scripts.fp.validate_contracts import Contracts; c=Contracts(); [(c.validate(n,v)) for n,v in json.load(open(sys.argv[1]))]'
        proc = subprocess.run([os.environ.get('FP_CONTRACT_PYTHON','python3'),'-B','-c',program,str(path)],cwd=REPO,capture_output=True,text=True)
        if proc.returncode:
            # Schema errors may contain source text; keep detailed private data in artifacts.
            raise ValueError('actual graph tool/evidence v1 contract validation failed')
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scope', type=Path, action='append', help='repeat with matching approval/run by position')
    parser.add_argument('--approved-scope', action='append')
    parser.add_argument('--run', type=Path, action='append')
    parser.add_argument('--database', type=Path, default=DEFAULT_DATABASE)
    parser.add_argument('--c078-fixtures', type=Path, default=DEFAULT_FIXTURES)
    parser.add_argument('--catalog', type=Path)
    parser.add_argument('--skip-software-tests', action='store_true', help='diagnosis only; cannot produce PASS')
    args = parser.parse_args()
    paths = args.scope or [DEFAULT_SCOPE]
    approvals = args.approved_scope or []
    directories = args.run or ([DEFAULT_RUN] if args.scope is None else [])
    # Defaults use an actual recorded approval, never a digest invented from the
    # current file. Historical/custom scopes still require explicit approvals.
    approval_error = None
    if args.scope is None and args.approved_scope is None:
        try:
            approval = json.loads(DEFAULT_APPROVAL.read_text())
            if ((REPO / approval['scope_file']).resolve() != DEFAULT_SCOPE.resolve()
                    or not approval.get('approved_by') or not approval.get('reason')):
                raise ValueError('default scope approval record is incomplete')
            approvals = [approval['approved_scope']]
        except (OSError, ValueError, KeyError) as exc:
            approval_error = str(exc)
    print(f'Inputs: scopes={paths}; approvals={approvals}; runs={directories}; database={args.database}; C078={args.c078_fixtures}; catalog={args.catalog}', flush=True)
    failures, pending = [], []
    if approval_error:
        pending.append('recorded P6y scope approval: ' + approval_error)
    scopes, receipts = [], []
    if ((approvals and len(approvals) != len(paths))
            or (directories and len(directories) != len(paths))
            or len(set(approvals)) != len(approvals)
            or len({p.resolve() for p in directories}) != len(directories)):
        failures.append('distinct matching scope/approved-scope/run triples required')
    else:
        for index, path in enumerate(paths):
            try:
                draft = load_scope(path, ready=False)
                profile = verify_profile(draft, historical=True)
                print(f"PASS: {path}: {profile['schema_version']} frozen profile asset hashes and copied prompt/adapter provenance", flush=True)
                if draft['status'] != 'frozen-for-approval' or draft['pending']:
                    pending.extend(draft['pending'] or ['frozen scope required'])
                else:
                    scopes.append(load_scope(path, approvals[index] if approvals else None))
            except (ValueError, KeyError, OSError) as exc:
                failures.append(str(exc))
    if not approvals:
        pending.append('Gary approval SHA-256 of each exact frozen scope file')
    missing_deps = [name for name in ('pytest',) if importlib.util.find_spec(name) is None]
    if missing_deps:
        pending.append('Python dependencies in selected interpreter: ' + ', '.join(missing_deps))
        pending.append('offline software/schema/quarantine/C078 regression tests in prepared Python environment')
    elif args.skip_software_tests:
        pending.append('offline software/schema/quarantine/C078 regression tests')
    else:
        result = subprocess.run([sys.executable, '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider',
                                 *[str(p.relative_to(REPO)) for p in sorted((REPO / 'tests').glob('test_fp_graph*.py'))]], cwd=REPO)
        if result.returncode:
            failures.append('offline graph regression/contract tests failed (see output)')
        else:
            print('PASS: software/schema/quarantine/contract and synthetic C078 regression tests')
    if not directories:
        pending.append('coordinator Haiku extraction receipt with per-unit tokens under approved cap')
    elif not failures and len(scopes) == len(paths) and approvals:
        try:
            for scope, approval, directory in zip(scopes, approvals, directories):
                if not (directory / 'run.json').exists():
                    pending.append('complete extraction receipt: ' + str(directory / 'run.json'))
                    continue
                receipt = audit_run(directory, scope, approval)
                receipts.append(receipt)
                print(f"PASS: {directory}: {scope['profile_file']}; scope approval, complete run membership and per-unit/total token cap ({receipt['tokens_charged']:,} / {scope['token_cap']:,})")
        except (ValueError, KeyError, OSError) as exc:
            failures.append(str(exc))
    else:
        pending.append('valid frozen scope/approval before extraction receipt can be accepted')
    if not args.database or not args.database.exists():
        pending.append('built graph with exact catalog quotes and recorded semantic review')
    elif not failures and len(receipts) == len(paths):
        try:
            from knowledge_base.evidence import EvidenceReader
            from .store import GraphStore
            from .tools import GraphTools
            from scripts.fp.graph_review import scope_binding
            with GraphStore(args.database) as store, EvidenceReader(args.catalog) as reader:
                ordered = audit_graph_runs(store, scopes, approvals, directories, receipts)
                trusted = store.check_quotes(reader)
                if not trusted:
                    raise ValueError('no trusted assertions; nonempty exact-quote gate required')
                count = validate_live_contracts(store, reader, ordered[0])
                print(f'PASS: {count} actual graph tool/evidence contract instances')
                if args.c078_fixtures and args.c078_fixtures.exists():
                    count = c078(args.c078_fixtures, GraphTools(store, reader), scope_binding(approvals))
                    print(f'PASS: {count} independently labeled C078 source fixtures')
                    counts, sampled, calls = audit_review_boundary(store, reader)
                    print(f'PASS: scoped semantic review; C078 cited support accepted/reviewed; no-support/incomplete required assertions reviewed; five v1 tools, {calls} calls over {sampled} pending/rejected assertions; decision: {PARTIAL_REVIEW_DECISION}')
                    print(f'STATED LIMIT: semantic assertions reviewed={counts["accepted"] + counts["rejected"]}, accepted={counts["accepted"]}, rejected={counts["rejected"]}, pending={counts["pending"]}, total={sum(counts.values())}; pending/rejected assertions remain untrusted; endpoint probes are a bounded sample')
                print(f'PASS: {trusted} trusted exact quotes reopened through catalog')
        except (ValueError, KeyError, OSError) as exc:
            failures.append(str(exc))
    elif not failures:
        pending.append('all approved scope/run receipts before graph acceptance')
    if not args.c078_fixtures or not args.c078_fixtures.exists():
        pending.append('12 known-present + 12 independently checked no-support labels + 12 incomplete-scope source probes')
    for value in failures:
        print('FAIL: ' + value)
    for value in pending:
        print('PENDING: ' + value)
    return 1 if failures else 2 if pending else 0


if __name__ == '__main__':
    raise SystemExit(main())
