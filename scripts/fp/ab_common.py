"""Shared offline contracts and a bounded, fresh-process runner for AB2.

No graph imports or graph reads. Model subprocesses are reachable only from an
explicit --execute command; custom commands use {review, usage} envelopes.
"""
import copy
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shlex
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
HOME = ROOT / 'research/FP/answer-benefit'
ASSETS = HOME / 'ab2'
FABLE = 'claude -p --model claude-fable-5-1 --tools ""'
ASTRA = 'codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh -s read-only'
CLASSES = ('lookup', 'relational', 'coverage', 'gap_review')


def validator():
    spec = importlib.util.spec_from_file_location('ab_manifest', HOME / 'validate_manifest.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


V = validator()


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n'


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def load(path):
    return V.decode(Path(path).read_text(encoding='utf-8'))


def write(path, value):
    """Durable reservation/progress before any subprocess; never resume silently."""
    atomic_text(path, encoded(value))


def atomic_text(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    with temp.open('w', encoding='utf-8') as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())
    temp.replace(path)
    fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def jsonl(path, rows):
    atomic_text(path, ''.join(encoded(r).replace('\n', '') + '\n' for r in rows))


def artifact(path, base):
    path = Path(path)
    return dict(path=str(path.relative_to(base)), sha256=sha(path.read_bytes()), bytes=path.stat().st_size)


def schema(name):
    return load(ASSETS / 'schemas' / (name + '.json'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_schema(value, name):
    contract = schema(name)
    V.check(value, contract, contract, name)


def prompt(role, packet):
    return dict(role=role, instructions=(ASSETS / 'prompts' / (role + '.txt')).read_text(),
                packet=packet, packet_sha256=sha(encoded(packet)))


def argv(command, protocol, schema_path):
    result = shlex.split(command)
    require(bool(result), 'empty command')
    if protocol == 'claude':
        result += ['--output-format', 'json', '--json-schema', encoded(load(schema_path)),
                   '--no-session-persistence', '--strict-mcp-config', '--mcp-config', '{"mcpServers":{}}',
                   '--disable-slash-commands', '--setting-sources', '', '--safe-mode']
    elif protocol == 'codex':
        result += ['--json', '--output-schema', str(Path(schema_path).resolve()),
                   '--skip-git-repo-check', '--ephemeral', '--ignore-user-config',
                   '-c', 'features.shell_tool=false', '-c', 'features.unified_exec=false',
                   '-c', 'features.apps=false', '-c', 'features.web_search=false', '-']
    return result


def decode_output(raw, protocol):
    def parse(text):
        try:
            return V.decode(text)
        except ValueError:
            return text  # Valid usage envelope permits one structured-output repair.
    if protocol == 'codex':
        events = [V.decode(line) for line in raw.splitlines() if line.strip()]
        require(all(isinstance(e, dict) for e in events), 'bad Codex envelope')
        finals = [e['item']['text'] for e in events if e.get('type') == 'item.completed'
                  and e.get('item', {}).get('type') == 'agent_message']
        usages = [e['usage'] for e in events if e.get('type') == 'turn.completed' and 'usage' in e]
        require(bool(finals) and len(usages) == 1, 'missing Codex final output/usage')
        return parse(finals[-1]), usages[0]
    obj = V.decode(raw)
    require(isinstance(obj, dict), 'bad output envelope')
    if protocol == 'claude':
        require(not obj.get('is_error'), 'Claude error envelope')
        value = obj.get('structured_output')
        return (parse(obj.get('result', '')) if value is None else value), obj.get('usage')
    return obj.get('review'), obj.get('usage')


def token_usage(usage, protocol):
    require(isinstance(usage, dict), 'unknown usage')
    keys = ['input_tokens', 'output_tokens']
    if protocol == 'claude':
        keys += ['cache_creation_input_tokens', 'cache_read_input_tokens']
    require(all(k in usage for k in keys[:2]) and all(
        type(usage.get(k, 0)) is int and usage.get(k, 0) >= 0 for k in keys), 'unknown usage')
    # Codex cached_input_tokens is already included in input_tokens.
    return sum(usage.get(k, 0) for k in keys)


class Runner:
    def __init__(self, output, *, max_calls=100, max_tokens=4_000_000,
                 max_prompt_bytes=180_000, timeout=1800, call_token_reserve=120_000,
                 prior_tokens_charged=0):
        require(all(type(n) is int and n >= 0 for n in (max_calls, max_tokens, prior_tokens_charged))
                and type(max_prompt_bytes) is int and max_prompt_bytes > 0
                and type(call_token_reserve) is int and call_token_reserve > 0
                and math.isfinite(timeout) and timeout > 0, 'invalid runner limits')
        self.output = Path(output)
        self.limits = dict(max_calls=max_calls, max_tokens=max_tokens, max_prompt_bytes=max_prompt_bytes,
                           timeout=timeout, call_token_reserve=call_token_reserve)
        self.report = dict(state='running', calls=[], tokens_charged=prior_tokens_charged,
                           prior_tokens_charged=prior_tokens_charged, limits=self.limits)
        self.save()

    def save(self):
        write(self.output / 'run.json', self.report)

    def invoke(self, message, command, protocol, contract, validate, repair_of=None):
        if self.report['state'] != 'running':
            return None  # Preserve the first stop cause, even if a caller asks again.
        raw = encoded(message)
        reserve = max(self.limits['call_token_reserve'], math.ceil(len(raw.encode()) / 2) + 12_000 + 64_000)
        if len(raw.encode()) > self.limits['max_prompt_bytes']:
            self.report['state'] = 'prompt-size-stop'
        elif len(self.report['calls']) >= self.limits['max_calls'] or self.report['tokens_charged'] + reserve > self.limits['max_tokens']:
            self.report['state'] = 'budget-stop'
        if self.report['state'] != 'running':
            self.save()
            return None
        number = len(self.report['calls']) + 1
        base = self.output / 'calls' / f'{number:04}'
        base.mkdir(parents=True)
        write(base / 'prompt.json', message)
        write(base / 'schema.json', schema(contract))
        command_argv = argv(command, protocol, base / 'schema.json')
        call = dict(ordinal=number, role=message['role'], packet_sha256=message['packet_sha256'],
                    protocol=protocol, argv=command_argv, prompt_bytes=len(raw.encode()),
                    tokens_reserved=reserve, tokens_charged=reserve, status='reserved',
                    repair_of=repair_of, directory=str(base.relative_to(self.output)))
        self.report['calls'].append(call)
        self.report['tokens_charged'] += reserve
        self.save()
        try:
            # No project files, authoring transcripts, graph, or answer cache in cwd.
            with tempfile.TemporaryDirectory(prefix='ab2-isolated-') as cwd:
                with (base / 'stdout.txt').open('w') as out, (base / 'stderr.txt').open('w') as err:
                    proc = subprocess.run(command_argv, input=raw, text=True, stdout=out, stderr=err,
                                          cwd=cwd, timeout=self.limits['timeout'])
            call['returncode'] = proc.returncode
            require(proc.returncode == 0, 'command failed')
            value, usage = decode_output((base / 'stdout.txt').read_text(), protocol)
            call['usage'] = usage
            charged = token_usage(usage, protocol)
            call['tokens_charged'] = charged
            self.report['tokens_charged'] += charged - reserve
            overrun = charged > reserve
            if overrun:
                self.report['state'] = 'reservation-exceeded'
            try:
                check_schema(value, contract)
                validate(value)
            except (ValueError, KeyError, TypeError, IndexError) as exc:
                call.update(status='invalid-output', error=str(exc))
                return None
            call['status'] = 'reservation-exceeded' if overrun else 'returned'
            write(base / 'review.json', value)
            return value
        except subprocess.TimeoutExpired:
            call.update(status='timeout', error=f'command timed out after {self.limits["timeout"]} seconds; usage unknown, reservation retained')
            self.report['state'] = 'usage-or-command-stop'
            return None
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
            call.update(status='command-or-usage-error', error=str(exc))
            self.report['state'] = 'usage-or-command-stop'
            return None
        finally:
            for name in ('stdout', 'stderr'):
                path = base / (name + '.txt')
                if path.exists():
                    call[name + '_sha256'] = sha(path.read_bytes())
            self.save()

    def call(self, message, command, protocol, contract, validate):
        result = self.invoke(message, command, protocol, contract, validate)
        if result is None and self.report['state'] == 'running':
            last = self.report['calls'][-1]
            # Same packet and schema; a fresh process repairs format, not semantics.
            repair = dict(message, validation_error=last['error'])
            result = self.invoke(repair, command, protocol, contract, validate, last['ordinal'])
        return result


def add_runner_args(parser):
    parser.add_argument('--fable-command', default=FABLE)
    parser.add_argument('--astra-command', default=ASTRA)
    parser.add_argument('--max-calls', type=int, default=100)
    parser.add_argument('--max-tokens', type=int, default=4_000_000,
                        help='cumulative authoring + checking cap, including resume charges')
    parser.add_argument('--max-prompt-bytes', type=int, default=180_000)
    parser.add_argument('--timeout', type=float, default=1800)
    parser.add_argument('--call-token-reserve', type=int, default=120_000,
                        help='total per-call floor; also reserves prompt/CLI overhead + 64000 output tokens')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--execute', action='store_true', help='permit subprocess calls (never used by dry run)')
    mode.add_argument('--dry-run', action='store_true', help='default; write packets only')


def runner_options(args):
    return {k: getattr(args, k) for k in ('max_calls', 'max_tokens', 'max_prompt_bytes', 'timeout', 'call_token_reserve')}


def protocol(command, default, native):
    return native if command == default else 'custom'


def check_evidence(ref, bundle, allowed):
    originals = {o['passage_id']: o for o in bundle['originals']}
    original = originals.get(ref['passage_id'])
    require(original is not None and original['unit_id'] in allowed, 'evidence outside required units')
    require(all(ref[k] == original[k] for k in ('unit_id', 'source_id', 'revision', 'content_sha256', 'locator')),
            'evidence identity/locator/hash drift')
    start, end = ref['char_start'], ref['char_end']
    require(type(start) is int and type(end) is int and 0 <= start <= end <= len(original['content'])
            and original['content'][start:end] == ref['quote'], 'evidence quote does not reopen')


def materialize_items(items, slots, bundle, tasks, *, audit=None):
    """Expand the strict author contract from trusted slots/originals, then validate.

    Raw model output stays untouched. Only harness-owned fields are filled;
    authored states, claims, selected units/passages, offsets and quotes survive
    verbatim and must pass the same complete-record checks as before.
    """
    check_schema(dict(items=items), 'author')
    by_id = {s['qid']: s for s in slots}
    scopes = {s['scope_id']: s for s in bundle['scopes']}
    units = {u['unit_id']: u for u in bundle['units']}
    works = {w['source_id']: w for w in bundle['works']}
    originals = {o['passage_id']: o for o in bundle['originals']}
    result, records = copy.deepcopy(items), []
    for item in result:
        q, label = item['question'], item['label']
        require(q['qid'] in by_id, 'unexpected qid')
        slot = by_id[q['qid']]
        scope = scopes[slot['scope_id']]
        sources = sorted({units[u]['source_id'] for u in scope['required_unit_ids']})
        filled = {}

        def fill(target, values, path):
            for key, value in values.items():
                require(key not in target, 'model returned harness-owned field: ' + path + key)
                target[key] = copy.deepcopy(value)
                filled[path + key] = copy.deepcopy(value)

        fill(q, dict(scope_id=slot['scope_id'], **{'class': slot['class']},
                     required_unit_ids=scope['required_unit_ids'], source_ids=sources,
                     source_revisions={s: works[s]['revision'] for s in sources},
                     requirement_set_id=slot['requirement_set_id'],
                     origin=dict(kind='new', original_qid=None, original_path=None, edits=[]),
                     source_group_id=works[sources[0]]['source_group_id']), '/question/')
        fill(label, dict(qid=q['qid'], source_group_id=q['source_group_id']), '/label/')
        fill(label['scope_qualifications'], dict(scope_id=scope['scope_id'],
             processing_basis=scope['processing_basis']), '/label/scope_qualifications/')
        refs = [(ref, f'/label/evidence/{index}/') for index, ref in enumerate(label['evidence'])]
        for index, claim in enumerate(label['required_atomic_claims']):
            refs.extend((ref, f'/label/required_atomic_claims/{index}/evidence/{n}/')
                        for n, ref in enumerate(claim['evidence']))
        for ref, path in refs:
            original = originals.get(ref['passage_id'])
            require(original is not None and original['unit_id'] == ref['unit_id']
                    and ref['unit_id'] in scope['required_unit_ids'], 'evidence outside required units')
            fill(ref, {k: original[k] for k in ('source_id', 'revision', 'locator', 'content_sha256')}, path)
        records.append(dict(qid=q['qid'], slot_sha256=sha(encoded(slot)), scope_sha256=sha(encoded(scope)),
                            item_sha256=sha(encoded(item)), filled_fields=filled))
    validate_items(result, slots, bundle, tasks)
    if audit is not None:
        audit.extend(records)  # Record only fully validated batches.
    return result


def legacy_author_schema():
    """Exact pre-AB4 author contract, accepted only for read-only strict replay."""
    contract = schema('author')
    contract['properties']['items']['items'] = schema('item')
    return contract


def validate_items(items, slots, bundle, tasks):
    require(len(items) == len(slots), 'missing/extra question records')
    slots = {s['qid']: s for s in slots}
    units = {u['unit_id']: u for u in bundle['units']}
    scopes = {s['scope_id']: s for s in bundle['scopes']}
    seen = set()
    for item in items:
        check_schema(item, 'item')
        q, label = item['question'], item['label']
        qid = q['qid']
        require(qid in slots and qid not in seen, 'duplicate/unexpected qid')
        seen.add(qid)
        slot = slots[qid]
        require(q['class'] == slot['class'] and q['scope_id'] == slot['scope_id'], 'slot class/scope changed')
        require(label['qid'] == qid and label['source_group_id'] == q['source_group_id'], 'label identity mismatch')
        require(label['expected_state'] == slot['expected_state'] or
                (slot['class'] == 'gap_review' and label['expected_state'] in ('answer', 'unknown', 'no_support')),
                'slot expected state changed')
        required = scopes[q['scope_id']]['required_unit_ids']
        require(q['required_unit_ids'] == required,
                f'scope required units changed/withheld for {qid}: required_unit_ids must equal '
                f'scope_ledger[{q["scope_id"]}]; expected {required}, got {q["required_unit_ids"]}')
        sources = sorted({units[u]['source_id'] for u in required})
        require(sorted(q['source_ids']) == sources and len(set(q['source_ids'])) == len(sources), 'source dependencies differ')
        require(q['source_revisions'] == {s: next(u['revision'] for u in units.values() if u['source_id'] == s)
                                          for s in sources}, 'source revisions changed')
        require(q['requirement_set_id'] == slot['requirement_set_id'], 'requirement set changed')
        if q['class'] == 'gap_review':
            require(q['requirement_set_id'] in tasks, 'gap task must precede question writing')
        origin = q['origin']
        require(origin == dict(kind='new', original_qid=None, original_path=None, edits=[]),
                'AB2 packets use new questions only; bench adaptation needs positive source and edit audit')
        refs = list(label['evidence'])
        claim_ids = set()
        for claim in label['required_atomic_claims']:
            require(claim['claim_id'] not in claim_ids, 'duplicate claim ID')
            claim_ids.add(claim['claim_id'])
            refs.extend(claim['evidence'])
            require(bool(claim['evidence']) and any(r['quote'] for r in claim['evidence']), 'atomic claim requires a witness')
        for ref in refs:
            check_evidence(ref, bundle, required)
        if label['expected_state'] == 'answer':
            require(bool(label['required_atomic_claims']) and any(r['quote'] for r in refs), 'answer label needs claims/witnesses')
        qualifications = label['scope_qualifications']
        require(qualifications['scope_id'] == q['scope_id'] and
                qualifications['processing_basis'] == 'preserved-original-text-read', 'scope qualification changed')
        if label['expected_state'] == 'no_support':
            require(scopes[q['scope_id']]['text_read_complete'] and
                    set(r['passage_id'] for r in refs) == set(scopes[q['scope_id']]['passage_ids']),
                    'no-support requires every preserved scope original')


def assign_groups(items, bundle, development=None):
    """Closure includes all question AND label/task/scope dependencies, before exclusions."""
    parent = {w['source_id']: w['source_id'] for w in bundle['works']}
    def find(s):
        require(s in parent, 'unselected source dependency')
        while parent[s] != s:
            s = parent[s]
        return s
    def union(sources):
        roots = sorted({find(s) for s in sources})
        for root in roots[1:]:
            parent[root] = roots[0]
    aliases = {}
    for work in bundle['works']:
        aliases.setdefault(work['source_group_id'], []).append(work['source_id'])
    for sources in aliases.values():
        union(sources)
    units = {u['unit_id']: u['source_id'] for u in bundle['units']}
    scopes = {s['scope_id']: s for s in bundle['scopes']}
    dependencies = {}
    for item in items:
        q, label = item['question'], item['label']
        refs = label['evidence'] + [r for c in label['required_atomic_claims'] for r in c['evidence']]
        sources = set(q['source_ids']) | {r['source_id'] for r in refs}
        sources |= {units[u] for u in q['required_unit_ids']}
        sources |= {units[u] for u in scopes[q['scope_id']]['required_unit_ids']}
        dependencies[q['qid']] = sorted(sources)
        union(sources)
    members = {}
    for source in parent:
        members.setdefault(find(source), []).append(source)
    mapping = {s: 'ab2-group-' + sha(encoded(sorted(sources)))[:12]
               for sources in members.values() for s in sources}
    dev = development or dict(source_ids=[], source_group_ids=[])
    require(set(dev) == {'source_ids', 'source_group_ids'} and all(
        isinstance(dev[k], list) and all(isinstance(s, str) and s for s in dev[k]) for k in dev),
        'development inventory needs source_ids and source_group_ids arrays')
    require(not set(dev['source_ids']) & set(parent) and not set(dev['source_group_ids']) & set(aliases),
            'development/calibration overlaps held-out test work, edition, or neighboring section')
    classes = {}
    for item in items:
        q, label = item['question'], item['label']
        group = mapping[dependencies[q['qid']][0]]
        q['source_group_id'] = label['source_group_id'] = group
        classes.setdefault(group, set()).add(q['class'])
    issues = []
    if len(classes) < 8:
        issues.append('fewer than 8 independent source groups; new pre-results design required')
    if any(c != set(CLASSES) for c in classes.values()):
        issues.append('every source group must occur in every class')
    return dict(source_to_group=mapping, question_dependencies=dependencies,
                group_count=len(classes), issues=issues,
                assignment='all selected works, all neighboring sections, editions and translations are held-out test',
                development=dev, development_policy='only separate works/groups; test labels never tune extraction, prompts, model, cutoffs')
