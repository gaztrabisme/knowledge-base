-- Adapted from LitGraph db.py; see NOTICE.md. Versioned FP graph, no legacy mutation.
CREATE TABLE graph_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE units (
 unit_id TEXT PRIMARY KEY, source_id TEXT NOT NULL, source_revision TEXT NOT NULL,
 locator JSON NOT NULL, content_sha256 TEXT NOT NULL, profile TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('missing','locked','failed','skipped','truncated','pending','valid-empty','completed')),
 omissions JSON NOT NULL, errors JSON NOT NULL, attempted BOOLEAN NOT NULL DEFAULT false
);
CREATE TABLE scopes (scope_id TEXT PRIMARY KEY, required_units JSON NOT NULL);
CREATE TABLE extractions (
 extraction_id TEXT PRIMARY KEY, unit_id TEXT NOT NULL REFERENCES units(unit_id),
 profile TEXT NOT NULL, raw_output TEXT NOT NULL, status TEXT NOT NULL,
 errors JSON NOT NULL, created_at TIMESTAMP DEFAULT current_timestamp,
 superseded_by TEXT
);
CREATE TABLE canonical_nodes (
 node_id TEXT PRIMARY KEY, node_type TEXT NOT NULL CHECK(node_type IN
 ('Book','Course','Lesson','Paper','Repository','File','Symbol','Concept','Method','Problem','Dataset','Metric','Claim','Assumption','EvidenceSpan')),
 canonical_name TEXT NOT NULL, namespace TEXT NOT NULL, external_id TEXT, version TEXT NOT NULL
);
CREATE TABLE aliases (
 alias_name TEXT NOT NULL, node_id TEXT NOT NULL REFERENCES canonical_nodes(node_id),
 namespace TEXT NOT NULL, context TEXT NOT NULL, method TEXT NOT NULL,
 PRIMARY KEY(alias_name,node_id,namespace,context)
);
CREATE TABLE mentions (
 mention_id TEXT PRIMARY KEY, extraction_id TEXT NOT NULL REFERENCES extractions(extraction_id),
 original_type TEXT NOT NULL, name TEXT NOT NULL, node_id TEXT NOT NULL REFERENCES canonical_nodes(node_id)
);
CREATE TABLE resolution_history (
 decision_id TEXT PRIMARY KEY, old_id TEXT NOT NULL, new_id TEXT NOT NULL,
 action TEXT NOT NULL CHECK(action IN ('merge','split')), reviewer TEXT NOT NULL,
 evidence TEXT NOT NULL, created_at TIMESTAMP DEFAULT current_timestamp
);
CREATE TABLE assertions (
 id TEXT PRIMARY KEY, revision TEXT NOT NULL, extraction_id TEXT NOT NULL REFERENCES extractions(extraction_id),
 unit_id TEXT NOT NULL REFERENCES units(unit_id), subject TEXT NOT NULL, predicate TEXT NOT NULL CHECK(predicate IN
 ('CONTAINS','IMPORTS','DEFINES','EXPLAINS','APPLIED_TO','USES','ASSUMES','COMPARES_WITH','CONTRADICTS','RECOMMENDS_AGAINST','PREREQUISITE_OF','IMPLEMENTS')),
 object TEXT NOT NULL, conditions TEXT NOT NULL, negated BOOLEAN NOT NULL,
 quote TEXT NOT NULL, char_start INTEGER NOT NULL, char_end INTEGER NOT NULL,
 profile TEXT NOT NULL, verification TEXT NOT NULL CHECK(verification IN ('exact','fuzzy','failed','unchecked')),
 applicability TEXT NOT NULL, semantic_state TEXT NOT NULL CHECK(semantic_state IN ('pending','accepted','rejected'))
);
CREATE TABLE reviews (
 review_id TEXT PRIMARY KEY, assertion_id TEXT NOT NULL REFERENCES assertions(id),
 reviewer TEXT NOT NULL, verdict TEXT NOT NULL, rationale TEXT NOT NULL,
 conditions TEXT NOT NULL, negated BOOLEAN NOT NULL, applicability TEXT NOT NULL,
 created_at TIMESTAMP DEFAULT current_timestamp
);
CREATE TABLE requirements (
 set_id TEXT NOT NULL, requirement_id TEXT NOT NULL, topic TEXT NOT NULL,
 predicate TEXT NOT NULL, PRIMARY KEY(set_id,requirement_id)
);
CREATE VIEW trusted_assertions AS SELECT a.* FROM assertions a
 JOIN extractions e ON a.extraction_id=e.extraction_id
 WHERE a.verification='exact' AND a.semantic_state='accepted' AND e.status='ok'
 AND e.superseded_by IS NULL;
