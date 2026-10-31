"""Exact approval and count-only evidence for the P5Fx release exclusion."""
import json
from collections import Counter
from pathlib import Path

from baseline_io import ROOT, compare, fingerprint
from catalog_io import connect
from serving_amendment import approval_binding

EXCLUSION_NAME = 'figure-search-exclusion-2026-10-31.json'
# Pins every approved field independently of the record's self-reported digest.
EXCLUSION_BINDING = 'aca110337d992b1e99545180bc35e5b2192548f1a28cf9f6021ab432e6079049'
OUTCOMES = ('complete', 'budget_exhausted', 'error', 'timeout')


def attempt_counts(directory):
    """Inspect status and arm only; never open answers or inspect question IDs."""
    directory = Path(directory)
    arms = {aid: entry['arm'] for aid, entry in
            json.loads((directory / 'blind-key.json').read_text()).items()}
    compare('trial arm sizes', {'control': 24, 'treatment': 24}, dict(Counter(arms.values())))
    counts = {arm: dict.fromkeys(OUTCOMES, 0) for arm in ('control', 'treatment')}
    seen = set()
    for line in (directory / 'answer-status.jsonl').read_text().splitlines():
        row = json.loads(line)
        aid, status = row['answer_id'], row['status']
        if aid not in arms or aid in seen or status not in OUTCOMES:
            raise ValueError('invalid/duplicate answer-status identity or outcome')
        seen.add(aid)
        counts[arms[aid]][status] += 1
    compare('trial status coverage', 48, len(seen))
    return counts


def catalog_mapping_counts(db):
    """Count frozen catalog text locators; do not infer page links for drifted rows."""
    total, without_page = db.execute("""
        SELECT count(*), sum(CASE WHEN status='mapped' AND
            json_extract(locator,'$.kind') IN ('markdown-lines','legacy-chunk')
            THEN 1 ELSE 0 END) FROM chunks
    """).fetchone()
    return dict(total_chunks=total, chunks_without_page_mapping=without_page,
                status_counts=dict(db.execute('SELECT status,count(*) FROM chunks GROUP BY status')))


def verify_record(record, *, root=ROOT):
    compare('figure exclusion approval binding', EXCLUSION_BINDING, record['approval_binding_sha256'])
    compare('figure exclusion approved record', EXCLUSION_BINDING, approval_binding(record))
    for attempt in record['attempts']:
        directory = Path(root) / attempt['directory']
        compare('figure exclusion answer-status ' + attempt['directory'],
                attempt['answer_status'], fingerprint(directory / 'answer-status.jsonl'))
        compare('figure exclusion outcome counts ' + attempt['directory'],
                attempt['outcome_counts'], attempt_counts(directory))
    db = connect()
    try:
        compare('figure exclusion catalog mapping counts', record['chunk_mapping']['counts'],
                catalog_mapping_counts(db))
    finally:
        db.close()
