"""Map the approved P6i curator sections to exact frozen catalog parents, offline."""
import argparse
import hashlib
import json
from pathlib import Path

from knowledge_base.evidence import EvidenceReader

ROOT = Path(__file__).resolve().parents[2]
TRIALS = [
    ('understanding-deep-learning', '0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1'),
    ('generative-deep-learning', '3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26'),
    ('strengthening-deep-neural-networks', '5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30'),
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(curator, output, catalog=None):
    proposal = json.loads(curator.read_text())
    assert len(proposal['works']) == 14 and len(proposal['units']) == 48
    records = ROOT / 'data/catalog-fp'
    catalogs = {}
    sources, units, sections = [], [], []
    with EvidenceReader(catalog) as reader:
        def add_source(source_id, revision, role):
            source = reader.registry[source_id]
            assert source['source_revision'] == revision and source['kind'] == 'book'
            slug = source_id.removeprefix('book:')
            assert digest(records / 'revisions' / (slug + '.json')) == revision.removeprefix('sha256:')
            catalogs[source_id] = json.loads((records / 'catalog' / ('book_' + slug + '.json')).read_text())
            sources.append(dict(source_id=source_id, source_revision=revision, role=role))

        for work in proposal['works']:
            assert work['medium'] == 'book'
            add_source(work['source_id'], work['revision'], 'answer-benefit')
        for slug, revision in TRIALS:
            add_source('book:' + slug, 'sha256:' + revision, 'figure-trial')

        def add_parent(source_id, revision, parent_id, ordinal, locator=None, expected_hash=None):
            record = catalogs[source_id]
            assert record['ordered_membership'][ordinal] == parent_id
            row = reader.resolve_chunk(parent_id)
            assert row['role'] == 'parent' and row['source_id'] == source_id
            ev = reader.read(source_id=source_id, locator=locator, revision=revision) if locator else reader.read(chunk_id=parent_id, revision=revision)
            assert ev['evidence_id'] == parent_id and ev['source_id'] == source_id
            assert expected_hash is None or ev['content_sha256'] == expected_hash
            omissions = ['Unavailable to text extraction: ' + m for m in record['omitted_modalities']]
            omissions.extend(record['gaps'])
            omissions.extend(e['message'] for e in ev['metadata']['errors'])
            units.append(dict(unit_id=parent_id, source_id=source_id, source_revision=revision,
                              medium='book', locator=ev['locator'], ordinal=ordinal,
                              omissions=omissions))

        for n, section in enumerate(proposal['units'], 1):
            members = [section['unit_id']]
            add_parent(section['source_id'], section['revision'], section['unit_id'],
                       section['ordinal'], section['locator'], section['content_sha256'])
            for continuation in section.get('scope_extension', []):
                add_parent(section['source_id'], section['revision'], continuation['parent_id'],
                           continuation['ordinal'], continuation['locator'], continuation['content_sha256'])
                members.append(continuation['parent_id'])
            sections.append(dict(scope_id=f'answer-benefit/section-{n:02d}', required_units=members,
                                 curator_unit_id=section['unit_id'], context_note=section['context_note'],
                                 scope_bound=section.get('scope_bound', 'Whole curator parent section; overlap convention in notes applies.')))
        assert len(units) == 52
        for slug, revision in TRIALS:
            for ordinal, parent_id in enumerate(catalogs['book:' + slug]['ordered_membership']):
                add_parent('book:' + slug, 'sha256:' + revision, parent_id, ordinal)
    assert len({s['source_id'] for s in sources}) == 17
    assert len({u['unit_id'] for u in units}) == len(units)
    subscopes = sections + [dict(scope_id=s['role'] + '/' + s['source_id'].removeprefix('book:'),
                                 required_units=[u['unit_id'] for u in units if u['source_id'] == s['source_id']])
                           for s in sources]
    profile = ROOT / 'knowledge_base/graph/profile.json'
    selection = dict(
        scope_id='fp-P6i-bounded/v1', snapshot='fp-P6i/v1',
        context=dict(owner_scope='gary', project_scope='fp', privacy_scope='owner-private'),
        sources=sources, units=units, subscopes=subscopes, requirements=[],
        transport_bound_review=dict(reviewer='coordinator', evidence_record='PENDING coordinator',
                                    profile_sha256=digest(profile), single_request_bound_verified=False),
        notes=dict(
            curator_input=dict(path=str(curator), sha256=digest(curator)),
            source_checks=[dict(path=str(p), sha256=digest(p)) for p in sorted(curator.parent.glob('source-check*.json'))],
            mapping='The 14 works and 48 primary section IDs retain curator order. Each primary parent is immediately followed by its explicitly listed continuation parents, in curator order: 48 sections become 52 extraction parents. The first 48 subscopes preserve the 48 study units and their bounds; no neighbouring parent was inferred.',
            claim_bounds='All selected parents are read in full. Leading overlap from preceding sections and trailing openings of subsequent sections are outside the study unit claims, as defined by curator context_note and scope_bound. Parent granularity does not expand those claims; semantic review must honor the section bounds.',
            trials='The three books explicitly named in the P6i instruction replace the stale d2l-en/lbdl candidates in the old P6-scope.md. Exact revisions are checked against registry, revision manifests and the read-only catalog. All frozen parents, in ordered_membership order, are selected for each trial book, in the requested book order.',
            limitations='Books only. Exactness means frozen derived indexed text, not an original-edition/page or complete multimodal archive. Per-unit omissions preserve catalog gaps; missing modalities are unavailable, not evidence of absence. Parse, extraction and semantic review remain pending.',
            requirements='Empty: no source-grounded topic/predicate requirement set was supplied. This scope does not invent C078 labels, study questions or requirement claims.',
            counts=dict(answer_benefit_works=14, answer_benefit_sections=48, answer_benefit_parents=52,
                        figure_trial_books=3, figure_trial_parents=len(units)-52, extraction_parents=len(units))))
    if output.exists():
        raise ValueError('refusing to overwrite selection')
    output.write_text(json.dumps(selection, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(selection['notes']['counts'], sort_keys=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--curator', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--catalog', type=Path)
    args = parser.parse_args()
    prepare(args.curator, args.output, args.catalog)
