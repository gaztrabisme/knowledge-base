"""Explicit writer and read-only DuckDB reader; no schema creation on reads."""
import hashlib
import json
import uuid
from pathlib import Path

import duckdb

from .vendor.m3_validator import validate

ROOT = Path(__file__).resolve().parent
PREDICATES = ('CONTAINS', 'IMPORTS', 'DEFINES', 'EXPLAINS', 'APPLIED_TO', 'USES',
              'ASSUMES', 'COMPARES_WITH', 'CONTRADICTS', 'RECOMMENDS_AGAINST',
              'PREREQUISITE_OF', 'IMPLEMENTS')
TYPE_MAP = {'Repo': 'Repository', 'Module': 'File', 'Function': 'Symbol'}


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


class GraphStore:
    def __init__(self, path, *, create=False, snapshot=None, profile=None, context=None):
        self.path = Path(path)
        if create and (self.path.exists() or not snapshot or not profile or not context):
            raise ValueError('new database path, snapshot, profile and context required')
        self.db = duckdb.connect(str(path), read_only=not create)
        self.writable = create
        if create:
            self.db.execute((ROOT / 'schema.sql').read_text())
            for key, value in {'schema_version': 'fp-graph/v1', 'snapshot': snapshot,
                               'profile': profile, 'context': encoded(context)}.items():
                self.db.execute('INSERT INTO graph_meta VALUES (?,?)', [key, value])
        meta = dict(self.db.execute('SELECT key,value FROM graph_meta').fetchall())
        if meta['schema_version'] != 'fp-graph/v1':
            raise ValueError('unsupported graph schema')
        self.snapshot, self.profile = meta['snapshot'], meta['profile']
        self.profiles = json.loads(meta.get('profiles', encoded([self.profile])))
        self.context = json.loads(meta['context'])

    @classmethod
    def writer(cls, path):
        """Open existing storage explicitly for coordinator ingestion/review."""
        obj = cls.__new__(cls)
        obj.path, obj.writable = Path(path), True
        if not obj.path.is_file():
            raise ValueError('graph does not exist')
        obj.db = duckdb.connect(str(path))
        meta = dict(obj.db.execute('SELECT key,value FROM graph_meta').fetchall())
        if meta['schema_version'] != 'fp-graph/v1':
            raise ValueError('unsupported graph schema')
        obj.snapshot, obj.profile = meta['snapshot'], meta['profile']
        obj.profiles = json.loads(meta.get('profiles', encoded([obj.profile])))
        obj.context = json.loads(meta['context'])
        return obj

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.db.close()

    def write_guard(self):
        if not self.writable:
            raise ValueError('read-only graph')

    def rows(self, sql, params=()):
        cur = self.db.execute(sql, params)
        keys = [x[0] for x in cur.description]
        return [dict(zip(keys, row)) for row in cur.fetchall()]

    def add_unit(self, unit, reader, *, profile=None):
        self.write_guard()
        evidence = reader.read(source_id=unit['source_id'], locator=unit['locator'],
                               revision=unit['source_revision'])
        if evidence['source_id'] != unit['source_id'] or evidence['content_sha256'] != unit['content_sha256']:
            raise ValueError('unit identity/text differs from catalog')
        if evidence['privacy_scope'] != self.context['privacy_scope']:
            raise ValueError('unit privacy differs from graph context')
        self.db.execute('INSERT INTO units VALUES (?,?,?,?,?,?,?,?,?,false)',
                        [unit['unit_id'], unit['source_id'], unit['source_revision'],
                         encoded(evidence['locator']), unit['content_sha256'], profile or self.profile,
                         unit.get('state', 'pending'), encoded(unit.get('omissions', [])), '[]'])

    def add_scope(self, scope_id, units):
        self.write_guard()
        known = {r[0] for r in self.db.execute('SELECT unit_id FROM units').fetchall()}
        if not units or len(set(units)) != len(units) or not set(units) <= known:
            raise ValueError('nonempty distinct known required units needed')
        self.db.execute('INSERT INTO scopes VALUES (?,?)', [scope_id, encoded(units)])

    def entity(self, name, kind, namespace, version, *, external_id=None, context=''):
        self.write_guard()
        kind = TYPE_MAP.get(kind, kind)
        # Explicit identifiers take precedence. Names are local mentions, never global identity.
        identity = external_id if external_id else 'mention:' + name
        node_id = 'entity:' + digest(encoded([kind, namespace, version, identity]))
        self.db.execute('INSERT INTO canonical_nodes VALUES (?,?,?,?,?,?) ON CONFLICT DO NOTHING',
                        [node_id, kind, name, namespace, external_id, version])
        self.db.execute('INSERT INTO aliases VALUES (?,?,?,?,?) ON CONFLICT DO NOTHING',
                        [name, node_id, namespace, context, 'identifier' if external_id else 'mention'])
        return node_id

    def candidates(self, name, kind, namespace, limit=12):
        if not 1 <= limit <= 12:
            raise ValueError('candidate limit must be 1..12')
        return self.rows('SELECT DISTINCT c.* FROM canonical_nodes c JOIN aliases a USING(node_id) '
                         'WHERE c.node_type=? AND a.namespace=? AND lower(a.alias_name)=lower(?) '
                         'ORDER BY node_id LIMIT ?', [kind, namespace, name, limit])

    def resolve(self, node_id):
        seen = set()
        while node_id not in seen:
            seen.add(node_id)
            latest = self.db.execute('SELECT new_id,action FROM resolution_history WHERE old_id=? ORDER BY created_at DESC,decision_id DESC LIMIT 1', [node_id]).fetchone()
            links = [(latest[0],)] if latest and latest[1] == 'merge' else []
            if not links:
                if not self.db.execute('SELECT 1 FROM canonical_nodes WHERE node_id=?', [node_id]).fetchone():
                    raise KeyError('unresolved entity')
                return node_id
            if len(links) != 1:
                raise ValueError('ambiguous identity redirects')
            node_id = links[0][0]
        raise ValueError('identity redirect cycle')

    def resolution(self, old_id, new_id, action, reviewer, evidence):
        self.write_guard()
        if action not in ('merge', 'split') or not reviewer.strip() or not evidence.strip():
            raise ValueError('recorded reviewer and evidence required')
        a = self.rows('SELECT * FROM canonical_nodes WHERE node_id=?', [old_id])
        b = self.rows('SELECT * FROM canonical_nodes WHERE node_id=?', [new_id])
        if not a or not b or a[0]['node_type'] != b[0]['node_type'] or old_id == new_id:
            raise ValueError('distinct same-type entities required')
        if action == 'merge' and (self.resolve(new_id) == old_id or self.resolve(old_id) != old_id):
            raise ValueError('redirect cycle or already redirected identity')
        self.db.execute('INSERT INTO resolution_history(decision_id,old_id,new_id,action,reviewer,evidence) VALUES (?,?,?,?,?,?)',
                        [str(uuid.uuid4()), old_id, new_id, action, reviewer, evidence])

    def ingest(self, unit_id, raw, reader, *, profile=None, replace_quarantined=False):
        """Atomic ingestion. Even invalid JSON is preserved as TEXT, never trusted."""
        self.write_guard()
        unit = self.rows('SELECT * FROM units WHERE unit_id=?', [unit_id])[0]
        profile = profile or self.profile
        if profile not in self.profiles:
            raise ValueError('extraction profile is not registered for this graph generation')
        existing = self.rows('SELECT * FROM extractions WHERE unit_id=? AND superseded_by IS NULL', [unit_id])
        if existing:
            if not replace_quarantined:
                raise ValueError('immutable extraction already exists; use a new generation for retries')
            if (len(existing) != 1 or existing[0]['status'] != 'quarantined'
                    or json.loads(existing[0]['errors']) != ['non-exact quotation']
                    or existing[0]['profile'] == profile):
                raise ValueError('replacement requires one quote-only quarantine and a new profile')
        elif replace_quarantined:
            raise ValueError('replacement requires a prior quarantined extraction')
        ev = reader.read(source_id=unit['source_id'], locator=json.loads(unit['locator']), revision=unit['source_revision'])
        if ev['content_sha256'] != unit['content_sha256']:
            raise ValueError('catalog content drift')
        errors, quotes, obj = [], [], None
        try:
            obj = json.loads(raw)
            errors, quotes = validate(obj, ev['content'])
        except (ValueError, TypeError, KeyError):
            errors = ['invalid JSON or schema']
        if any(not q['verified'] for q in quotes):
            errors.append('non-exact quotation')
        status = 'quarantined' if errors else 'ok' if obj['relations'] else 'ok_empty'
        xid = 'extraction:' + digest(encoded([unit_id, profile, raw]))
        self.db.execute('BEGIN')
        try:
            self.db.execute('INSERT INTO extractions(extraction_id,unit_id,profile,raw_output,status,errors) VALUES (?,?,?,?,?,?)',
                            [xid, unit_id, profile, raw, status, encoded(errors)])
            if existing:
                self.db.execute('UPDATE extractions SET superseded_by=? WHERE extraction_id=?',
                                [xid, existing[0]['extraction_id']])
            omissions = json.loads(unit['omissions'])
            if not errors:
                nodes = {}
                for i, ent in enumerate(obj['entities']):
                    # BlogPost has no design ontology equivalent; quarantine rather than relabel.
                    if ent['type'] in ('BlogPost', 'Module'):
                        omissions.append('unmapped entity type ' + ent['type'])
                        continue
                    nid = self.entity(ent['name'], ent['type'], unit['source_id'], unit['source_revision'], context=unit_id)
                    nodes[(ent['name'], ent['type'])] = nid
                    self.db.execute('INSERT INTO mentions VALUES (?,?,?,?,?)', [xid + ':' + str(i), xid, ent['type'], ent['name'], nid])
                for i, (rel, quote) in enumerate(zip(obj['relations'], quotes)):
                    if rel['edge_type'] not in PREDICATES or rel['edge_type'] in ('CONTAINS', 'IMPORTS', 'DEFINES'):
                        omissions.append('relation requires ontology/structural review: ' + rel['edge_type'])
                        continue
                    endpoints = [(rel[s + '_name'], rel[s + '_type']) for s in ('src', 'dst')]
                    if any(p not in nodes for p in endpoints):
                        omissions.append('unmapped endpoint')
                        continue
                    aid = 'assertion:' + digest(encoded([xid, i, rel]))
                    self.db.execute('INSERT INTO assertions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                                    [aid, self.snapshot, xid, unit_id, nodes[endpoints[0]], rel['edge_type'], nodes[endpoints[1]],
                                     '', False, rel['evidence'], quote['char_start'], quote['char_end'], profile,
                                     'exact', 'unreviewed; source revision ' + unit['source_revision'], 'pending'])
            state = 'failed' if errors else 'completed' if obj['relations'] else 'valid-empty'
            self.db.execute('UPDATE units SET state=?,omissions=?,errors=?,profile=?,attempted=true WHERE unit_id=?',
                            [state, encoded(sorted(set(omissions))), encoded(errors), profile, unit_id])
            self.db.execute('COMMIT')
        except BaseException:
            self.db.execute('ROLLBACK')
            raise
        return xid, status

    def review(self, assertion_id, *, reviewer, verdict, rationale, conditions, negated, applicability):
        self.write_guard()
        if verdict not in ('accepted', 'rejected') or not all(x.strip() for x in (reviewer, rationale, applicability)) or type(negated) is not bool:
            raise ValueError('explicit semantic review fields required')
        if not self.db.execute('SELECT 1 FROM assertions WHERE id=?', [assertion_id]).fetchone():
            raise KeyError('assertion not found')
        self.db.execute('BEGIN')
        try:
            self.db.execute('INSERT INTO reviews(review_id,assertion_id,reviewer,verdict,rationale,conditions,negated,applicability) VALUES (?,?,?,?,?,?,?,?)',
                            [str(uuid.uuid4()), assertion_id, reviewer, verdict, rationale, conditions, negated, applicability])
            self.db.execute('UPDATE assertions SET semantic_state=?,conditions=?,negated=?,applicability=? WHERE id=?',
                            [verdict, conditions, negated, applicability, assertion_id])
            self.db.execute('COMMIT')
        except BaseException:
            self.db.execute('ROLLBACK')
            raise

    def check_quotes(self, reader):
        rows = self.rows('SELECT a.*,u.source_id,u.source_revision,u.locator,u.content_sha256 '
                         'FROM trusted_assertions a JOIN units u USING(unit_id)')
        for row in rows:
            unit_profile = self.db.execute('SELECT profile FROM units WHERE unit_id=?', [row['unit_id']]).fetchone()[0]
            if row['profile'] not in self.profiles or row['profile'] != unit_profile or row['revision'] != self.snapshot:
                raise ValueError('trusted assertion profile/revision differs from graph')
            ev = reader.read(source_id=row['source_id'], locator=json.loads(row['locator']), revision=row['source_revision'])
            if ev['content_sha256'] != row['content_sha256'] or ev['content'][row['char_start']:row['char_end']] != row['quote']:
                raise ValueError('trusted assertion quote/catalog mismatch')
            if not self.db.execute("SELECT 1 FROM reviews WHERE assertion_id=? AND verdict='accepted'", [row['id']]).fetchone():
                raise ValueError('trusted assertion lacks semantic review history')
            extraction = self.rows('SELECT status,profile FROM extractions WHERE extraction_id=?', [row['extraction_id']])[0]
            if extraction['status'] != 'ok' or extraction['profile'] != row['profile']:
                raise ValueError('quarantined/mismatched assertion leaked into trusted reads')
        return len(rows)
