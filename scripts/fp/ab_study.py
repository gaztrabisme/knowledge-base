"""Disk contracts shared by the AB8 stages; no service imports or model calls."""
import contextlib
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import random
import re
import subprocess
import sys

from scripts.fp import ab_common as C

V = C.V
ASSETS = C.HOME / 'ab8'
ARMS = ('control', 'treatment')
ORDINARY = ('search', 'search_book', 'read_chunk', 'get_chapter', 'list_books',
            'grep_books', 'search_philosophy', 'list_philosophy', 'legacy_read',
            'read_metadata', 'source_list', 'source_read', 'mind_status')
ADDED = ('graph_subgraph', 'graph_evidence', 'graph_who_tried', 'coverage', 'coverage_gaps')
LANES = ('fable-5.1', 'codex-astra')
FAILURES = ('timeout', 'crash', 'tool_limit', 'output_limit', 'output_cap_reached', 'blank', 'backend_failure', 'budget_exhausted')


def now():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds').replace('+00:00', 'Z')


def time_value(value):
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    C.require(result.tzinfo is not None, 'timestamp requires timezone')
    return result


def write_once(path, value):
    path = Path(path)
    if path.exists():
        C.require(C.load(path) == value, 'completed record differs; refusing overwrite')
    else:
        C.write(path, value)


@contextlib.contextmanager
def locked(root):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    with (root / '.lock').open('a') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def key(qid, arm):
    return C.sha(C.encoded([qid, arm]))[:24]


def schedule(questions):
    rng = random.Random(42)
    qids = sorted(q['qid'] for q in questions)
    C.require(len(qids) == len(set(qids)), 'duplicate question')
    rng.shuffle(qids)
    result = []
    for qid in qids:
        first = rng.randrange(2)
        for arm in (ARMS[first], ARMS[1 - first]):
            result.append(dict(qid=qid, arm=arm, record_id=key(qid, arm)))
    return result


def render(result):
    C.require(all(c.get('type') == 'text' and isinstance(c.get('text'), str)
                  for c in result.get('content', [])), 'nontext evidence is prohibited')
    metadata = result.get('_meta')
    def ordinary(value):
        if isinstance(value, dict):
            return all(isinstance(k, str) and not re.fullmatch(r'0|[1-9][0-9]*', k) and
                       all(ord(c) <= 0xffff for c in k) and ordinary(v) for k, v in value.items())
        if isinstance(value, list):
            return all(ordinary(v) for v in value)
        return not isinstance(value, float) and not (type(value) is int and abs(value) > 2**53)
    if ordinary(metadata):
        suffix = json.dumps(metadata, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
    else:
        # The gateway's ECMAScript serializer differs for floats, integer keys and
        # UTF-16 key order. Use that runtime rather than approximate its numbers.
        source = ('let s="";process.stdin.setEncoding("utf8");process.stdin.on("data",x=>s+=x);'
                  'process.stdin.on("end",()=>process.stdout.write(JSON.stringify(JSON.parse(s),'
                  '(_k,v)=>v&&typeof v==="object"&&!Array.isArray(v)?'
                  'Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])):v)));')
        suffix = subprocess.run(['node', '-e', source], input=json.dumps(metadata, ensure_ascii=True, allow_nan=False),
                                text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=10, check=True).stdout
    return '\n'.join(c['text'] for c in result.get('content', [])) + '\n' + suffix


def clean_secrets(value):
    text = C.encoded(value)
    C.require(not re.search(r'Bearer\s+\S+|https?://[^\s"<>]*[?](?:[^\s"<>]*&)?(?:token|signature|sig|key|access_token|api[_-]?key|x-amz-(?:signature|credential|security-token)|x-goog-signature)=',
                            text, re.I), 'secret or signed URL in public artifact')
    def walk(item):
        if isinstance(item, dict):
            for name, child in item.items():
                C.require(name.lower() not in {'api_key', 'authorization', 'bearer', 'access_token',
                                              'password', 'secret', 'token'}, 'secret field in public artifact')
                walk(child)
        elif isinstance(item, list):
            for child in item:
                walk(child)
    walk(value)


def load_freeze(manifest, expected=None):
    manifest = Path(manifest).resolve()
    value = V.validate(manifest, expected)
    digest = V.digest(manifest)
    config = C.load(V.local_file(manifest.parent, value['files']['configuration']['path']))
    questions = V.rows(V.local_file(manifest.parent, value['files']['questions']['path']))
    return value, digest, config, questions


def role_file(manifest_path, manifest, role):
    return V.local_file(Path(manifest_path).resolve().parent, manifest['files'][role]['path'])


def verify_inventory(base, inventory):
    C.require(isinstance(inventory, dict) and inventory.get('files'), 'empty dependency inventory')
    paths = set()
    for item in inventory['files']:
        path = V.local_file(base, item['path'])
        C.require(path not in paths, 'duplicate inventory dependency')
        paths.add(path)
        C.require(V.digest(path) == item['sha256'] and path.stat().st_size == item['bytes'],
                  'dependency bytes/hash changed')


def runtime_check(config):
    C.require(config['protocol']['execution']['python_version'] == '.'.join(map(str, sys.version_info[:3])),
              'Python runtime differs from freeze')
    C.require(config['protocol']['answer_model']['id'] == 'swift-1.5-iq3_s' and
              config['protocol']['answer_model']['family'] == 'qwen', 'answer model decision differs')
    C.require(config['protocol']['maximum_lookup_losses'] == 0, 'lookup allowance differs')
    C.require(config.get('memory_writes') is False and config.get('image_reads') == 0 and
              config.get('hyde_passage') == '', 'write/image/search isolation configuration differs')
    if 'generation_policy' in config:
        from scripts.fp import ab_live as L
        policy = config['generation_policy']
        C.require(L.enabled(config) and policy['sampling'] == dict(temperature=0, top_p=1.0, top_k=1, seed=42) and
                  config['protocol']['execution']['model_seed'] == 42 and policy['reasoning_limit_seconds'] == 600 and
                  policy['default_output_limit'] is None, 'AB9 generation policy differs from amendment')
    for arm in ARMS:
        names = [t['function']['name'] for t in config['tools'][arm]]
        C.require(len(names) == len(set(names)) and set(names) == set(ORDINARY + (ADDED if arm == 'treatment' else ())),
                  'tool allowlist differs')
    common = {t['function']['name']: t for t in config['tools']['control']}
    other = {t['function']['name']: t for t in config['tools']['treatment']}
    C.require(all(common[n] == other[n] for n in common), 'ordinary tool schemas differ across arms')


def validate_grade(value, blind_id, round_, schema):
    V.check(value, schema, schema, 'review')
    C.require(value['blind_id'] == blind_id and value['round'] == round_, 'review identity/round mismatch')
    C.require(value['credit'] == int(value['category'] == 'supported'), 'category/credit mismatch')
    C.require(value.get('gold_error') is False, 'post-answer gold error invalidates confirmatory grading')


def audit_tree(root):
    root = Path(root)
    return [C.artifact(p, root) for p in sorted(root.rglob('*'))
            if p.is_file() and p.name not in {'.lock', 'seal.json'}]


def seal(root, digest):
    write_once(Path(root) / 'seal.json', dict(manifest_sha256=digest, files=audit_tree(root)))


def verify_seal(root, digest):
    record = C.load(Path(root) / 'seal.json')
    C.require(record == dict(manifest_sha256=digest, files=audit_tree(root)), 'result tree changed after sealing')


def receipt(path, digest, manifest):
    result = C.load(path)
    C.require(result['manifest_sha256'] == digest and result['approved_by'] == V.DELEGATED,
              'registration digest/approval provenance differs')
    C.require(time_value(result['registered_at']) >= time_value(manifest['frozen_at']),
              'registration predates freeze')
    return result
