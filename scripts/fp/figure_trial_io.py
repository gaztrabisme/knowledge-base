"""Small, model-free artifact and deadline helpers for the frozen trial."""
import contextlib
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import signal
import time
import urllib.request

ARTIFACTS = (
    'gpu-receipt.json', 'gpu-window.json', 'anonymous-answers.json', 'blind-key.json',
    'fable-scores.json', 'astra-scores.json', 'calls.jsonl', 'answer-prompt.txt',
)
AUDITS = ('model-calls.jsonl', 'tool-attempts.jsonl', 'answer-attempts.jsonl',
          'answer-status.jsonl', 'review-calls.jsonl', 'review-run.json')


def load(path):
    return json.loads(Path(path).read_text())


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def write(path, value):
    path = Path(path)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    temporary.replace(path)


def append(path, value):
    with Path(path).open('a') as stream:
        stream.write(json.dumps(value, ensure_ascii=False) + '\n')
        stream.flush()


def now():
    return datetime.now(timezone.utc).isoformat()


def blind_text(text):
    return re.sub(r'\b(?:text_search|figure_search|page_read|figure_read|control|treatment)\b',
                  '[redacted]', text, flags=re.IGNORECASE)


class DeadlineExceeded(TimeoutError):
    pass


@contextlib.contextmanager
def deadline(seconds):
    """Unix main-thread watchdog, including HTTP body reads and image decoding.

    Do not wrap/retry this exception inside a backend. Leave a small accounting
    reserve before the protocol's outer 60-second limit.
    """
    def expired(*_):
        raise DeadlineExceeded('question wall-time budget exhausted')
    previous = signal.signal(signal.SIGALRM, expired)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield time.monotonic() + seconds
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def request_json(url, body=None, *, timeout=60, api_key=None):
    headers = {'Content-Type': 'application/json'}
    if api_key:
        headers['Authorization'] = 'Bearer ' + api_key
    request = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(),
                                     headers=headers)
    with urllib.request.urlopen(request, timeout=max(.001, timeout)) as response:
        return json.load(response)


def update_hashes(home, run):
    run['files'] = {name: sha(home / name) for name in ARTIFACTS if (home / name).exists()}
    run['audit_files'] = {name: sha(home / name) for name in AUDITS if (home / name).exists()}
    write(home / 'trial-run.json', run)
