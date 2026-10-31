#!/usr/bin/env python3
"""Frozen paired source-group percentile analysis; no question/arm resampling."""
import argparse
from collections import Counter
from pathlib import Path
import random
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C, V


def agreement(a, b):
    return (a['category'], a['credit']) == (b['category'], b['credit'])


def resolve(questions, answers, grades):
    expected = {S.key(q['qid'], arm) for q in questions for arm in S.ARMS}
    C.require(len(expected) == 192 and set(answers) == expected, 'exactly 192 terminal answers required')
    C.require(set(grades) == set(S.LANES), 'two prescribed grading lanes required')
    C.require(all(set(grades[lane]) == expected for lane in S.LANES), 'missing initial grades')
    before, after, disputes, final = 0, 0, [], {}
    for rid in sorted(expected):
        lanes = [grades[lane][rid] for lane in S.LANES]
        C.require(all(0 in rounds for rounds in lanes), 'missing initial grade')
        initial = [rounds[0] for rounds in lanes]
        was_agreed = agreement(*initial)
        C.require(all(set(rounds) == ({0} if was_agreed else {0, 1}) for rounds in lanes),
                  'required one-round reconciliation missing or excess regrade')
        current = initial if was_agreed else [rounds[1] for rounds in lanes]
        agrees = agreement(*current)
        before += int(was_agreed)
        after += int(agrees)
        failure = answers[rid]['status'] != 'complete'
        masked = not agrees
        credit = 0 if masked or failure else current[0]['credit']
        conservative = 1 if failure and answers[rid]['arm'] == 'control' else credit
        if masked:
            conservative = 0  # Must be LAST, including failed control answers.
        final[rid] = dict(credit=credit, conservative=conservative, disagreement=masked,
                          categories=[g['category'] for g in current], failed=failure)
        if not was_agreed:
            disputes.append(dict(record_id=rid, remaining_disagreement=masked,
                                 categories=final[rid]['categories'], final_credit=credit))
    observations = []
    for q in questions:
        c, t = [final[S.key(q['qid'], arm)] for arm in S.ARMS]
        observations.append(dict(qid=q['qid'], group=q['source_group_id'], kind=q['class'],
                                 medium=q.get('medium', 'book'), control=c, treatment=t))
    return observations, dict(denominator=192, before_count=before, before_rate=before / 192,
                             after_count=after, after_rate=after / 192, disputed=disputes,
                             remaining_disagreement_ids=[rid for rid, value in final.items() if value['disagreement']])


ENDPOINTS = {'primary_d': ('relational', 'coverage'), 'lookup_H': ('lookup',),
             'lookup_d': ('lookup',), 'gap_review_d': ('gap_review',),
             'pooled72_d': ('relational', 'coverage', 'gap_review'),
             **{kind + '_d': (kind,) for kind in C.CLASSES}}


def endpoint_values(observations, field):
    result = {}
    for endpoint, kinds in ENDPOINTS.items():
        values = []
        for row in observations:
            if row['kind'] in kinds:
                c, t = row['control'][field], row['treatment'][field]
                values.append((row['group'], int(c == 1 and t == 0) if endpoint == 'lookup_H' else t - c))
        C.require(values, 'empty endpoint')
        result[endpoint] = values
    return result


def intervals(observations):
    groups = sorted({r['group'] for r in observations})
    C.require(len(groups) >= 8, 'at least 8 independent groups required')
    C.require(all({r['kind'] for r in observations if r['group'] == group} == set(C.CLASSES)
                  for group in groups), 'group missing class')
    values = {field: endpoint_values(observations, field) for field in ('credit', 'conservative')}
    # Aggregate each endpoint within group; every draw duplicates entire groups.
    totals = {field: {endpoint: [(sum(v for g, v in rows if g == group), sum(g == group for g, _ in rows))
                                for group in groups] for endpoint, rows in endpoints.items()}
              for field, endpoints in values.items()}
    samples = {field: {endpoint: [] for endpoint in ENDPOINTS} for field in values}
    rng = random.Random(42)
    for _ in range(10000):
        drawn = [rng.randrange(len(groups)) for _ in groups]
        for field, endpoints in totals.items():
            for endpoint, grouped in endpoints.items():
                numerator = sum(grouped[index][0] for index in drawn)
                denominator = sum(grouped[index][1] for index in drawn)
                C.require(denominator > 0, 'empty cluster resample')
                samples[field][endpoint].append(numerator / denominator)
    result = {}
    for field, endpoints in values.items():
        result[field] = {}
        for endpoint, rows in endpoints.items():
            dist = sorted(samples[field][endpoint])
            point, lo, hi = sum(v for _, v in rows) / len(rows), dist[249], dist[9749]
            result[field][endpoint] = dict(point=point, lower=lo, upper=hi, n=len(rows),
                units='proportion' if endpoint == 'lookup_H' else 'percentage points',
                reported_point=point if endpoint == 'lookup_H' else 100 * point,
                reported_lower=lo if endpoint == 'lookup_H' else 100 * lo,
                reported_upper=hi if endpoint == 'lookup_H' else 100 * hi)
    return result


def views(observations, field):
    lookups = [r for r in observations if r['kind'] == 'lookup']
    losses = [r['qid'] for r in lookups if r['control'][field] == 1 and r['treatment'][field] == 0]
    gains = [r['qid'] for r in lookups if r['control'][field] == 0 and r['treatment'][field] == 1]
    output = dict(lookup=dict(losses=len(losses), loss_qids=losses, H=len(losses) / 24,
                             gains=len(gains), gain_qids=gains, signed_d=(len(gains) - len(losses)) / 24),
                  per_group={}, per_class={}, per_medium={})
    for name, key in (('per_group', 'group'), ('per_class', 'kind'), ('per_medium', 'medium')):
        for value in sorted({r[key] for r in observations}):
            rows = [r for r in observations if r[key] == value]
            control, treatment = [sum(r[arm][field] for r in rows) for arm in S.ARMS]
            output[name][value] = dict(n=len(rows), control=control, treatment=treatment,
                                      control_rate=control / len(rows), treatment_rate=treatment / len(rows),
                                      difference_pp=100 * (treatment - control) / len(rows))
    return output


def analyze(questions, answers, grades, digest, *, validity=True, maximum_losses=0):
    observations, agreements = resolve(questions, answers, grades)
    ci = intervals(observations)
    main, conservative = views(observations, 'credit'), views(observations, 'conservative')
    harm = all(v['lookup']['losses'] <= maximum_losses for v in (main, conservative))
    primary = all(ci[field]['primary_d']['lower'] > 0 for field in ('credit', 'conservative'))
    gates = dict(validity=validity, grading=True, lookup_harm=harm, positive_main_and_conservative_lower_bound=primary)
    if not validity:
        decision = 'invalid'
    elif not harm:
        decision = 'lookup_harm_exceeds_allowance'
    elif primary:
        decision = 'benefit_under_two_independent_model_reviewers'
    elif ci['credit']['primary_d']['upper'] < 0:
        decision = 'evidence_of_loss_in_this_pilot'
    else:
        decision = 'inconclusive_no_benefit_claim'
    transitions = Counter()
    categories = {arm: Counter() for arm in S.ARMS}
    for row in observations:
        c, t = [tuple(row[arm]['categories']) for arm in S.ARMS]
        transitions[str(c) + ' -> ' + str(t)] += 1
        for arm, cats in zip(S.ARMS, (c, t)):
            categories[arm].update({' | '.join(cats): 1})
    return dict(manifest_sha256=digest, approved_by=V.DELEGATED, decision=decision, gates=gates,
                agreement=agreements, intervals=ci, main=main, failure_conservative=conservative,
                category_transitions=dict(transitions), category_counts={k: dict(v) for k, v in categories.items()},
                category_qids={arm: {category: [r['qid'] for r in observations if category in r[arm]['categories']]
                                    for category in ('wrong', 'unsupported', 'supported', 'partial', 'abstained')}
                               for arm in S.ARMS},
                reviewer_guesses={lane: dict(Counter(rounds[0]['arm_guess'] for rounds in grades[lane].values()))
                                  for lane in S.LANES},
                item_scores=observations,
                failures=[dict(record_id=rid, qid=a['qid'], arm=a['arm'], status=a['status'])
                          for rid, a in sorted(answers.items()) if a['status'] != 'complete'],
                limitations=['Purposive books-only pilot, not a library-wide or human-judgment claim.',
                             'Marginal descriptive secondary intervals cannot rescue the primary gate.',
                             'Two model reviewers can share blind spots; Fable also curated labels.',
                             'Arm inference from substantive wording may remain; retain guesses.',
                             'A degenerate harm interval does not establish zero future risk.'])


def load_grades(scoring, config, freeze):
    from scripts.fp import ab_score as score
    scoring, freeze = Path(scoring), Path(freeze).resolve()
    mapping = C.load(scoring / 'private-mapping.json')
    assets = config['scoring_assets']
    prompts = [V.local_file(freeze, a['path']).read_text() for a in assets[:2]]
    schema = C.load(V.local_file(freeze, assets[2]['path']))
    grades, entries = {}, {}
    for lane in S.LANES:
        grades[lane] = {}
        for entry in mapping['lanes'][lane]:
            rid, bid = entry['record_id'], entry['blind_id']
            C.require(rid not in grades[lane], 'duplicate mapped answer')
            entries[lane, rid] = entry
            grades[lane][rid] = {int(p.parent.name): C.load(p) for p in (scoring / 'reviews' / lane / bid).glob('*/review.json')}
    for lane in S.LANES:
        other = S.LANES[1 - S.LANES.index(lane)]
        for rid, rounds in grades[lane].items():
            for round_, value in rounds.items():
                entry = entries[lane, rid]
                initial = rounds[0] if round_ else None
                peer = score.peer_notes(grades[other][rid][0]) if round_ else None
                msg = score.message(entry, '\n'.join(prompts) if round_ else prompts[0], schema, initial, peer)
                score.validate(value, entry, round_, schema, msg)
                directory = scoring / 'reviews' / lane / entry['blind_id'] / str(round_)
                C.require(C.load(directory / 'prompt.json') == msg and C.load(directory / 'validation.json')['valid'] is True,
                          'review prompt/validation mismatch')
    return grades


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--answers', type=Path, required=True)
    parser.add_argument('--scoring', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        from scripts.fp.ab_check import audit_inputs
        manifest, digest, questions, answers, grades = audit_inputs(
            args.manifest, args.expected_sha256, args.receipt, args.answers, args.scoring)
        result = analyze(questions, answers, grades, digest, maximum_losses=manifest['protocol']['maximum_lookup_losses'])
        S.write_once(args.output, result)
        print(result['decision'])
    except (ValueError, OSError, KeyError, TypeError):
        parser.exit(1, 'AB8 analysis refused: missing, changed or invalid records.\n')


if __name__ == '__main__':
    main()
