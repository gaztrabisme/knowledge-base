"""Redact incidental account email from completed local request-body evidence.

Original wire hashes, lengths and counts remain intact. Never rewrite an active
pass; this operates only after all ten run_end records are present.
"""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
UNITS = ROOT / 'research/FP/units'
EMAIL = re.compile(r'[A-Za-z0-9.!#$%&\x27*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+')


def redact(value):
    if isinstance(value, str):
        return EMAIL.sub(lambda m: '<email-sha256:' + hashlib.sha256(m.group().encode()).hexdigest() + '>', value)
    if isinstance(value, dict):
        return {k: redact(v) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v) for v in value]
    return value


def main():
    for path in sorted(UNITS.glob('P6k-*-evidence.json')):
        evidence = json.loads(path.read_text())
        if len(evidence['invocations']) != 10:
            continue
        log = ROOT / evidence['provider_log']['path']
        rows = [json.loads(line) for line in log.read_text().splitlines()]
        assert sum(r['kind'] == 'run_end' for r in rows) == 10
        for row in rows:
            if row['kind'] == 'request_body':
                row['body'] = redact(row['body'])
                row['redactions'] = 'metadata values and incidental account email hashed; wire hash/length/count unchanged'
        log.write_text(''.join(json.dumps(row) + '\n' for row in rows))
        evidence['provider_log']['sha256'] = hashlib.sha256(log.read_bytes()).hexdigest()
        evidence['body_log_sanitization'] = dict(
            method='Hash email-shaped strings in body representation only; original wire SHA-256 and length preserved',
            script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n')
        print(evidence['pass_name'], 'sanitized completed log')


if __name__ == '__main__':
    main()
