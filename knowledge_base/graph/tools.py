"""Five v1 graph operations. Catalog evidence is re-opened on every trusted read.

These are library/JSON CLI operations for every harness; they do not import the
search server or allocate a model. Context is an equality boundary, not login.
"""
import base64
import copy
import json
import uuid

from .store import digest, encoded, PREDICATES


class ToolError(ValueError):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


class GraphTools:
    def __init__(self, store, reader, *, page_size=40, ledger_overrides=None):
        if not 1 <= page_size <= 100:
            raise ValueError('page_size must be 1..100')
        self.store, self.reader, self.page_size = store, reader, page_size
        self.ledger_overrides = ledger_overrides or {}

    @staticmethod
    def validate_request(req):
        if not isinstance(req, dict) or req.get('schema_version') != 'mind-tool-request/v1' or set(req) != {'schema_version','operation','arguments','context'}:
            raise ToolError('validation', 'v1 tool envelope required')
        shapes = {
            'graph_evidence': ({'revision'}, {'entity_id','assertion_id','revision','cursor'}),
            'graph_subgraph': ({'entity_id','predicates','direction'}, {'entity_id','predicates','direction','cursor'}),
            'graph_who_tried': ({'method_ids','problem_ids','predicate','direction','scope'}, {'method_ids','problem_ids','predicate','direction','scope'}),
            'coverage': ({'topic','requirement','scope','snapshot'}, {'topic','requirement','predicate','scope','snapshot','as_of'}),
            'coverage_gaps': ({'requirement_set_id','scope','snapshot'}, {'requirement_set_id','scope','snapshot'})}
        if req['operation'] not in shapes or not isinstance(req['arguments'], dict) or not isinstance(req['context'], dict):
            raise ToolError('validation', 'unknown operation or invalid arguments/context')
        a, ctx = req['arguments'], req['context']
        required, allowed = shapes[req['operation']]
        if not required <= set(a) <= allowed or not {'owner_scope','project_scope','privacy_scope'} <= set(ctx) <= {'owner_scope','project_scope','privacy_scope','question_budget_id'}:
            raise ToolError('validation', 'missing or extra v1 fields')
        if any(not isinstance(v, str) or not v for v in ctx.values()) or ctx['privacy_scope'] not in ('owner-private','project-private'):
            raise ToolError('validation', 'invalid v1 context')
        for key, val in a.items():
            if key == 'cursor' and val is None:
                continue
            if key in ('method_ids','problem_ids','predicates'):
                if not isinstance(val, list) or not val or any(not isinstance(v,str) or not v for v in val):
                    raise ToolError('validation', 'nonempty string array required')
            elif not isinstance(val, str) or not val:
                raise ToolError('validation', 'nonempty string argument required')
        if req['operation'] == 'graph_evidence' and not ({'entity_id','assertion_id'} & set(a)):
            raise ToolError('validation', 'entity_id or assertion_id required')

    def metadata(self, evidence=(), *, omitted=0, cursor=None, error=None):
        mappings = {}
        for ev in evidence:
            for m in ev['metadata']['sources']:
                mappings[encoded(m)] = m
        source_snapshots = sorted({e['selected_snapshot'] for e in evidence})
        return dict(schema_version='mind-read/v1', read_id=str(uuid.uuid4()),
                    backend_availability='partial' if error or omitted else 'ready',
                    source_snapshot=source_snapshots[0] if len(source_snapshots) == 1 else self.store.snapshot,
                    index_snapshot=None, graph_snapshot=self.store.snapshot,
                    privacy_scope=self.store.context['privacy_scope'], sources=list(mappings.values()),
                    legacy_character_truncation=False, budget_truncation=bool(omitted),
                    omitted_count=omitted, cursor=cursor, errors=[error] if error else [], budget=None)

    def scope(self, scope_id):
        rows = self.store.rows('SELECT required_units FROM scopes WHERE scope_id=?', [scope_id])
        if not rows:
            raise ToolError('not_found', 'scope not found; absence is unknown')
        required = json.loads(rows[0]['required_units'])
        placeholders = ','.join('?' for _ in required)
        units = self.store.rows('SELECT * FROM units WHERE unit_id IN (' + placeholders + ') ORDER BY unit_id', required)
        if len(units) != len(required):
            raise ToolError('internal', 'scope ledger has missing membership')
        for unit in units:
            if unit['unit_id'] in self.ledger_overrides:
                state = self.ledger_overrides[unit['unit_id']]
                if state not in ('missing','locked','failed','skipped','truncated','pending'):
                    raise ToolError('validation', 'C078 override must make processing incomplete')
                unit['state'] = state
        return required, units

    def certificate(self, scope_id, predicate):
        required, units = self.scope(scope_id)
        errors = [e for u in units for e in json.loads(u['errors'])]
        omissions = [e for u in units for e in json.loads(u['omissions'])]
        pending_review = self.store.db.execute("SELECT count(*) FROM assertions WHERE semantic_state='pending' AND unit_id IN (" + ','.join('?' for _ in required) + ')', required).fetchone()[0]
        if pending_review:
            omissions.append(f'{pending_review} assertions await semantic review')
        unverified = self.store.db.execute("SELECT count(*) FROM assertions WHERE verification!='exact' AND unit_id IN (" + ','.join('?' for _ in required) + ')', required).fetchone()[0]
        if unverified:
            omissions.append(f'{unverified} assertions lack an exact quote')
        for u in units:
            if u['profile'] not in self.store.profiles:
                omissions.append('profile mismatch: ' + u['unit_id'])
        complete = sum(u['state'] in ('completed', 'valid-empty') and u['profile'] in self.store.profiles for u in units)
        missing = [u for u in units if u['state'] not in ('completed', 'valid-empty')]
        state = missing[0]['state'] if missing else 'completed'
        num = lambda n: dict(value=n, reason=None)
        return dict(snapshot=self.store.snapshot, scope=scope_id, predicate=predicate,
                    profile=self.store.profile, required_units=required,
                    processing=dict(state=state, expected=num(len(required)),
                                    attempted=num(sum(u['attempted'] for u in units)), completed=num(complete),
                                    profile=self.store.profile, errors=errors),
                    omissions=sorted(set(omissions)), review_state='pending')

    @staticmethod
    def complete(cert):
        stage = cert['processing']
        return stage['state'] in ('completed', 'valid-empty') and not cert['omissions'] and not stage['errors'] and stage['completed']['value'] == len(cert['required_units'])

    def evidence(self, row):
        u = self.store.rows('SELECT * FROM units WHERE unit_id=?', [row['unit_id']])[0]
        ev = self.reader.read(source_id=u['source_id'], locator=json.loads(u['locator']), revision=u['source_revision'])
        if ev['content_sha256'] != u['content_sha256'] or ev['content'][row['char_start']:row['char_end']] != row['quote']:
            raise ToolError('revision_conflict', 'trusted quote cannot be opened exactly in catalog')
        if ev['privacy_scope'] != self.store.context['privacy_scope']:
            raise ToolError('permission', 'catalog privacy differs')
        return ev

    def assertion(self, row):
        keys = ('id','revision','subject','predicate','object','conditions','negated','profile','verification','applicability')
        result = {k: row[k] for k in keys}
        result['subject'] = self.store.resolve(result['subject'])
        result['object'] = self.store.resolve(result['object'])
        result['evidence'] = [self.evidence(row)]
        return result

    def edges(self, scope=None):
        rows = self.store.rows('SELECT * FROM trusted_assertions ORDER BY id')
        required = set(self.scope(scope)[0]) if scope else None
        return [r for r in rows if required is None or r['unit_id'] in required]

    def page(self, items, req):
        args = copy.deepcopy(req['arguments'])
        cursor = args.pop('cursor', None)
        fingerprint = digest(encoded([self.store.snapshot, self.store.profile, req['operation'], args, req['context'], items]))
        offset = 0
        if cursor:
            try:
                decoded = json.loads(base64.urlsafe_b64decode(cursor))
                offset = decoded['offset']
                if decoded['query'] != fingerprint or type(offset) is not int or offset < 0 or offset >= len(items):
                    raise ValueError('cursor mismatch')
            except (ValueError, TypeError, KeyError):
                raise ToolError('validation', 'cursor belongs to another query/snapshot or is invalid') from None
        kept = items[offset:offset + self.page_size]
        omitted = max(0, len(items) - offset - len(kept))
        next_cursor = base64.urlsafe_b64encode(encoded(dict(query=fingerprint, offset=offset + len(kept))).encode()).decode() if omitted else None
        # who_tried/coverage/gaps contracts have no cursor argument; still disclose omission.
        if req['operation'] not in ('graph_subgraph', 'graph_evidence'):
            next_cursor = None
        return kept, omitted, next_cursor

    def resolve_topic(self, value):
        try:
            return [self.store.resolve(value)]
        except KeyError:
            rows = self.store.rows('SELECT DISTINCT node_id FROM aliases WHERE alias_name=? ORDER BY node_id LIMIT 13', [value])
            if len(rows) >= 13:
                return []  # Candidate overflow is ambiguity, never a chosen identity.
            ids = sorted({self.store.resolve(r['node_id']) for r in rows})
            return ids if len(ids) == 1 else []

    def coverage(self, topic, requirement, predicate, scope_id):
        cert = self.certificate(scope_id, predicate)
        ids = self.resolve_topic(topic)
        matches = [r for r in self.edges(scope_id) if r['predicate'] == predicate and not r['negated'] and
                   any(self.store.resolve(r[s]) in ids for s in ('subject','object'))]
        # The request's named requirement fixes what kind of support is sought.
        # Only the explicit predicate can establish support; no default to arbitrary edges.
        state = 'supported' if matches else 'no-indexed-evidence-in-scope' if ids and self.complete(cert) else 'unknown'
        return dict(conclusion=state, certificate=cert, evidence=[self.evidence(r) for r in matches],
                    ambiguities=[] if ids else ['unresolved or ambiguous topic; absence is unknown'])

    def call(self, req):
        try:
            self.validate_request(req)
            ctx = req['context']
            if any(ctx.get(k) != v for k, v in self.store.context.items()):
                raise ToolError('permission', 'owner/project/privacy context does not match graph')
            op, a = req['operation'], req['arguments']
            if op not in ('graph_evidence','graph_subgraph','graph_who_tried','coverage','coverage_gaps'):
                raise ToolError('validation', 'unknown operation')
            if 'snapshot' in a and a['snapshot'] != self.store.snapshot or 'revision' in a and a['revision'] != self.store.snapshot:
                raise ToolError('revision_conflict', 'requested graph snapshot/revision is unavailable')
            evidence, omitted, cursor = [], 0, None
            if op in ('graph_evidence','graph_subgraph'):
                rows = self.edges()
                entity = self.store.resolve(a['entity_id']) if 'entity_id' in a else None
                if entity:
                    rows = [r for r in rows if entity in (self.store.resolve(r['subject']), self.store.resolve(r['object']))]
                if 'assertion_id' in a:
                    rows = [r for r in rows if r['id'] == a['assertion_id']]
                if op == 'graph_subgraph':
                    if a['direction'] not in ('in','out','both') or not set(a['predicates']) <= set(PREDICATES):
                        raise ToolError('validation', 'invalid direction or predicate')
                    rows = [r for r in rows if r['predicate'] in a['predicates'] and
                            (a['direction'] == 'both' or self.store.resolve(r['subject' if a['direction']=='out' else 'object']) == entity)]
                rows, omitted, cursor = self.page(rows, req)
                evidence = [self.evidence(r) for r in rows]
                data = evidence if op == 'graph_evidence' else [self.assertion(r) for r in rows]
            elif op == 'graph_who_tried':
                cert = self.certificate(a['scope'], a['predicate'])
                if a['direction'] not in ('in','out','both') or a['predicate'] not in PREDICATES:
                    raise ToolError('validation', 'invalid direction or predicate')
                try:
                    methods = {self.store.resolve(x) for x in a['method_ids']}
                    problems = {self.store.resolve(x) for x in a['problem_ids']}
                    for ids, kind in ((methods,'Method'), (problems,'Problem')):
                        if not ids or any(self.store.rows('SELECT node_type FROM canonical_nodes WHERE node_id=?', [x])[0]['node_type'] != kind for x in ids):
                            raise KeyError('unresolved typed IDs')
                    resolved = True
                except KeyError:
                    resolved, methods, problems = False, set(), set()
                rows = []
                for r in self.edges(a['scope']):
                    s, o = self.store.resolve(r['subject']), self.store.resolve(r['object'])
                    out_match, in_match = s in methods and o in problems, s in problems and o in methods
                    if r['predicate'] == a['predicate'] and not r['negated'] and (out_match and a['direction'] in ('out','both') or in_match and a['direction'] in ('in','both')):
                        rows.append(r)
                state = 'supported' if rows else 'no-indexed-evidence-in-scope' if resolved and self.complete(cert) else 'unknown'
                kept, omitted, cursor = self.page(rows, req)
                data = dict(relationships=[self.assertion(r) for r in kept], certificate=cert, absence_state=state)
                evidence = [e for r in data['relationships'] for e in r['evidence']]
            elif op == 'coverage':
                if a.get('as_of'):
                    raise ToolError('version_mismatch', 'historical applicability filtering is unavailable; select a pinned snapshot')
                predicate = a.get('predicate')
                if predicate is None:
                    data = dict(conclusion='unknown', certificate=self.certificate(a['scope'], 'unspecified'), evidence=[],
                                ambiguities=['An explicit predicate is needed to evaluate this requirement.'])
                elif predicate not in PREDICATES:
                    raise ToolError('validation', 'unsupported ontology predicate')
                else:
                    data = self.coverage(a['topic'], a['requirement'], predicate, a['scope'])
                data['evidence'], omitted, cursor = self.page(data['evidence'], req)
                evidence = data['evidence']
            else:
                requirements = self.store.rows('SELECT * FROM requirements WHERE set_id=? ORDER BY requirement_id', [a['requirement_set_id']])
                if not requirements:
                    raise ToolError('not_found', 'named requirement set not found')
                data = []
                for r in requirements:
                    cov = self.coverage(r['topic'], r['requirement_id'], r['predicate'], a['scope'])
                    if cov['conclusion'] == 'supported':
                        continue
                    required, units = self.scope(a['scope'])
                    states = {u['state'] for u in units}
                    state = ('not-acquired' if 'missing' in states else 'not-indexed' if 'locked' in states else
                             'extraction-incomplete' if not self.complete(cov['certificate']) else
                             'insufficient-support' if cov['ambiguities'] else 'no-extracted-support')
                    data.append(dict(requirement_id=r['requirement_id'], state=state, certificate=cov['certificate'],
                                     nearby_evidence=[], missing_units=[u['unit_id'] for u in units if u['state'] not in ('completed','valid-empty')],
                                     latest_source_date=dict(value=None, reason='not found'), next_action='Review required original source units and processing state.'))
                data, omitted, cursor = self.page(data, req)
            return dict(schema_version='mind-tool-response/v1', data=data,
                        metadata=self.metadata(evidence, omitted=omitted, cursor=cursor))
        except (ToolError, KeyError, ValueError, TypeError) as exc:
            code = exc.code if isinstance(exc, ToolError) else 'not_found' if isinstance(exc, KeyError) else 'validation'
            return dict(schema_version='mind-tool-response/v1', data=None,
                        metadata=self.metadata(error=dict(code=code, message=str(exc) or 'invalid request', retryable=False, retry_after_ms=None)))
