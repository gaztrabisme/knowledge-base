"""Frozen M3 constants and validate function, copied verbatim; see ../NOTICE.md."""
NODE_TYPES = ['Paper', 'BlogPost', 'Repo', 'Method', 'Problem', 'Dataset',
              'Metric', 'Claim', 'Assumption', 'Book', 'Course', 'Lesson',
              'Module', 'Function', 'Concept']

EDGE_TYPES = ['USES', 'IMPROVES_ON', 'CONTRADICTS', 'EVALUATED_ON', 'ASSUMES',
              'MOTIVATED_BY', 'APPLIED_TO', 'IMPLEMENTS', 'CITES', 'EXPLAINS',
              'CONTAINS', 'PREREQUISITE_OF', 'RECOMMENDS_AGAINST']

def validate(obj, source):
    errors, quotes = [], []
    if not isinstance(obj, dict) or set(obj) != {'entities', 'relations'}:
        return ['root must have exactly entities and relations'], []
    entities, relations = obj['entities'], obj['relations']
    if not isinstance(entities, list) or not isinstance(relations, list):
        return ['entities and relations must be arrays'], []
    names = set()
    for i, ent in enumerate(entities):
        if not isinstance(ent, dict) or set(ent) != {'name', 'type'}:
            errors.append(f'entity {i}: invalid keys'); continue
        if not isinstance(ent['type'], str) or ent['type'] not in NODE_TYPES or not isinstance(ent['name'], str) or not 1 <= len(ent['name']) <= 300:
            errors.append(f'entity {i}: invalid name/type'); continue
        names.add((ent['name'], ent['type']))
    required = {'src_name','src_type','edge_type','dst_name','dst_type','evidence'}
    for i, rel in enumerate(relations):
        if not isinstance(rel, dict) or set(rel) != required:
            errors.append(f'relation {i}: invalid keys'); continue
        for side in ['src', 'dst']:
            if not isinstance(rel[side+'_name'], str) or not isinstance(rel[side+'_type'], str):
                errors.append(f'relation {i}: invalid endpoint'); continue
            if (rel[side+'_name'], rel[side+'_type']) not in names:
                errors.append(f'relation {i}: unresolved {side} endpoint')
        if rel['edge_type'] not in EDGE_TYPES:
            errors.append(f'relation {i}: invalid edge type')
        quote = rel['evidence']
        if not isinstance(quote, str) or not 1 <= len(quote) <= 1000:
            errors.append(f'relation {i}: invalid evidence length/type')
        pos = source.find(quote) if isinstance(quote, str) and quote else -1
        quotes.append(dict(relation_index=i, verified=pos >= 0,
                           char_start=pos if pos >= 0 else None,
                           char_end=pos+len(quote) if pos >= 0 else None,
                           line_start=source[:pos].count('\n')+1 if pos >= 0 else None))
    return errors, quotes
