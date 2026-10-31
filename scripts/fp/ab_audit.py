#!/usr/bin/env python3
"""Export study-only gateway authority rows read-only, then seal answer logs.

No database table outside the supplied study budget IDs is exported. This is an
operator audit, never an evidence route available to the answer model.
"""
import argparse
from pathlib import Path
import sqlite3
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.fp import ab_study as S
from scripts.fp.ab_study import C


def export(database, answers, digest, config):
    terminal = {p.parent.name: C.load(p) for p in Path(answers).glob('records/*/terminal.json')}
    C.require(len(terminal) == 192, '192 terminals required for authority audit')
    delivery_rows, budgets, clients = [], [], set()
    with sqlite3.connect(Path(database).resolve().as_uri() + '?mode=ro', uri=True) as db:
        db.row_factory = sqlite3.Row
        for row in C.load(Path(answers) / 'schedule.json'):
            record = terminal[row['record_id']]
            bid = record['budget_id']
            budget = db.execute('SELECT * FROM budgets WHERE id=?', (bid,)).fetchone()
            C.require(budget is not None and budget['cap'] == 6000 and 0 <= budget['used'] <= 6000 and
                      budget['counter'] == config['protocol']['budget']['counter'] and
                      budget['serialization'] == config['protocol']['budget']['renderer_revision'] and
                      budget['client'] not in clients, 'authority budget pins/identity differ')
            clients.add(budget['client'])
            budgets.append(dict(budget_id=bid, client=budget['client'], cap=budget['cap'], used=budget['used']))
            rows = db.execute('SELECT * FROM deliveries WHERE budget_id=? ORDER BY rowid', (bid,)).fetchall()
            C.require(sum(r['tokens'] for r in rows) == budget['used'], 'unaccounted authority budget use')
            delivery_rows.extend(dict(budget_id=bid, read_id=r['read_id'], charge=r['tokens'],
                                      rendered_sha256=r['rendered_sha256']) for r in rows)
    return dict(manifest_sha256=digest, deliveries=delivery_rows, budgets=budgets, unaccounted_deliveries=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('manifest', 'answers', 'database', 'admission'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    args = parser.parse_args()
    try:
        _, digest, config, _ = S.load_freeze(args.manifest, args.expected_sha256)
        with S.locked(args.answers):
            if (args.answers / 'seal.json').exists():
                S.verify_seal(args.answers, digest)
                print('PASS: existing answer audit seal verified')
                return
            S.write_once(args.answers / 'admission.json', C.load(args.admission))
            S.write_once(args.answers / 'authority-deliveries.json', export(args.database, args.answers, digest, config))
            S.seal(args.answers, digest)
        print('PASS: study authority rows exported and answers sealed')
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error):
        parser.exit(1, 'AB8 authority audit refused: incomplete or inconsistent study budgets.\n')


if __name__ == '__main__':
    main()
