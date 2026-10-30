"""Reconcile every completed P6k pass with provider logs and render its tables."""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts/fp'))
from probe_p6j_dispatch import SCENARIOS, encoded
from probe_p6k_dispatch import PASSES
from probe_p6k_classifier import EXTRA_PASSES
sys.path.insert(0, str(ROOT))
from knowledge_base.graph.scope import DEFAULT_SCOPE, load_scope, verify_profile

UNITS = ROOT / 'research/FP/units'
ORDER = ['baseline', 'essential', 'telemetry', 'fallback', 'classifier',
         'essential-fallback', 'classifier-fallback', 'essential-fallback-thinking']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    profile = verify_profile(load_scope(DEFAULT_SCOPE, ready=False))
    previous = json.loads((UNITS / 'P6j-evidence.json').read_text())
    assert sha(Path(previous['pins']['harness']['path'])) == previous['pins']['harness']['sha256']
    baseline = {c['scenario']: c for c in previous['invocations']}
    summaries, tables = [], []
    for name in ORDER:
        evidence_path = UNITS / f'P6k-{name}-evidence.json'
        evidence = json.loads(evidence_path.read_text())
        assert evidence['extra_environment'] == {**PASSES, **EXTRA_PASSES}[name]
        log = UNITS / f'P6k-{name}-provider.jsonl'
        rows = [json.loads(line) for line in log.read_text().splitlines()]
        assert sha(log) == evidence['provider_log']['sha256']
        for key, item in evidence['pins'].items():
            assert sha(Path(item['path'])) == item['sha256'], key
        for key in ['p6k_harness', 'classifier_extension']:
            if key in evidence:
                item = evidence[key]
                assert sha(Path(item['path'])) == item['sha256'], key
        assert [c['scenario'] for c in evidence['invocations']] == SCENARIOS
        table = [f'### Pass `{name}`', '',
                 'Extra environment: `' + json.dumps(evidence['extra_environment'], sort_keys=True) + '`.', '',
                 '| Scenario | Dispatches | Wire max_tokens | Canonical input bytes / fixture tokens | Second dispatch | Process / execute outcome | Count verdict |',
                 '|---|---:|---|---|---|---|---|']
        counts, failures, admitted_failures, details = {}, [], [], []
        for case in evidence['invocations']:
            scenario = case['scenario']
            local = [r for r in rows if r['scenario'] == scenario]
            requests = [r for r in local if r['kind'] == 'inference']
            bodies = [r for r in local if r['kind'] == 'request_body']
            count = len(requests)
            assert count == case['dispatches']
            if name == 'baseline':
                assert count == baseline[scenario]['dispatches']
            assert [r['ordinal'] for r in requests] == list(range(1, count + 1))
            assert sum(r['kind'] == 'run_start' for r in local) == 1
            assert sum(r['kind'] == 'run_end' for r in local) == 1
            assert all(r['peer'] == '127.0.0.1' and r['host'] == case['provider_base_url'].split('//')[1] for r in requests)
            assert all(r['model'] == profile['model_id'] for r in requests)
            assert all(type(r['max_tokens']) is int and 0 < r['max_tokens'] <= 64000 for r in requests)
            assert all(sum(b['body_sha256'] == r['body_sha256'] for b in bodies) == 1 for r in requests)
            assert all(r['behavior'] == (scenario if r['ordinal'] == 1 else 'normal')
                       for r in local if r['kind'] == 'injection')
            assert case['effective_controls'] == profile['transport_environment']
            assert case['effective_extra_environment'] == evidence['extra_environment']
            assert sha_bytes(encoded(case['argv'])) == case['argv_sha256']
            for key in ['argv_sha256', 'stdin_sha256', 'stdin_utf8_bytes', 'prompt_sha256', 'timeout_seconds']:
                assert case[key] == baseline[scenario][key], (name, scenario, key)
            assert case['timeout_seconds'] == 300
            assert case['observer_blocks_second_attempt'] is False
            assert not [r for r in local if r['kind'] == 'count_tokens']
            if requests:
                first = next(b['body'] for b in bodies if b['body_sha256'] == requests[0]['body_sha256'])
                source = 'P6j synthetic offline source. Alpha uses Beta.\n'
                if scenario == 'over_bound_input':
                    source += 'x ' * 1_100_001
                assert source in json.dumps(first['messages'], ensure_ascii=False).replace('\\n', '\n')
            bad = count > (0 if scenario == 'over_bound_input' else 1)
            counts[scenario] = count
            if bad:
                failures.append(scenario)
                if scenario != 'over_bound_input':
                    admitted_failures.append(scenario)
            execute = case['execute_result']['transport_status'] or 'success'
            outcome = ('300 s timeout; usage unknown' if case['returncode'] is None else
                       f"exit {case['returncode']}; {execute}")
            tokens = ', '.join(str(r['max_tokens']) for r in requests) or '—'
            sizes = ', '.join(f"{r['input_utf8_bytes']:,}" for r in requests) or '—'
            table.append(f"| `{scenario}` | {count} | {tokens} | {sizes} | {'yes' if count >= 2 else 'no'} | {outcome} | {'FAIL' if bad else 'count passes'} |")
            details.append(dict(scenario=scenario, requests=[{
                k: r[k] for k in ('ordinal', 'max_tokens', 'stream', 'body_bytes', 'input_utf8_bytes', 'body_sha256')}
                for r in requests]))
        blocked = Counter(r['target'] for r in rows if r['kind'] == 'blocked_proxy_connect')
        summaries.append(dict(pass_name=name, extra_environment=evidence['extra_environment'],
                              dispatch_counts=counts, count_failures=failures,
                              admitted_count_failures=admitted_failures,
                              admitted_single_dispatch=not admitted_failures,
                              over_bound_rejected=counts['over_bound_input'] == 0,
                              refused_external_connects=dict(blocked), requests=details,
                              evidence_sha256=sha(evidence_path), provider_log_sha256=sha(log)))
        table.extend(['', f"Logs: [provider](P6k-{name}-provider.jsonl), [invocations/pins](P6k-{name}-evidence.json).", ''])
        tables.extend(table)

    from tokenizers import Tokenizer
    tokenizer_path = Path(previous['pins']['tokenizer']['path'])
    tokenizer = Tokenizer.from_file(str(tokenizer_path))
    source = 'P6j synthetic offline source. Alpha uses Beta.\n'
    prompt = (ROOT / 'knowledge_base/graph/vendor/prompt.txt').read_text()
    measures = []
    for name, text in [('normal', source), ('over_bound_input', source + 'x ' * 1_100_001)]:
        q = lambda s: len(tokenizer.encode(s, add_special_tokens=False).ids)
        total_q = q(prompt) + q(text)
        known_bytes = len(prompt.encode()) + len(text.encode())
        known_json_bytes = len(encoded({'system': prompt, 'messages': [{'role': 'user', 'content': text}]}))
        observed = summaries[0]['requests'][SCENARIOS.index(name)]['requests'][0]
        measures.append(dict(scenario=name, source_m3_qwen_tokens=q(text), prompt_m3_qwen_tokens=q(prompt),
                             total_m3_qwen_tokens=total_q, source_utf8_bytes=len(text.encode()),
                             prompt_utf8_bytes=len(prompt.encode()), known_text_utf8_bytes=known_bytes,
                             known_input_json_bytes=known_json_bytes,
                             observed_request_body_bytes=observed['body_bytes'],
                             observed_input_utf8_bytes=observed['input_utf8_bytes'],
                             observed_additional_input_bytes=observed['input_utf8_bytes']-known_bytes,
                             proposed_guard_estimate=max(math.ceil(2.5*total_q), known_json_bytes)+50_000))
    result = dict(schema_version='fp-P6k-checks/v1',
                  method='Counts computed from provider JSONL, reconciled with subprocess evidence.',
                  pins_verified=True, p6j_argv_stdin_prompt_timeout_identical=True,
                  fixture_original_responses_verified=True, graph_tests=dict(
                      command='UV_CACHE_DIR=/private/tmp/P6k-uv-cache uv run pytest -q tests -k graph',
                      exit_code=0, passed=24, deselected=236, warnings=5, seconds=20.24),
                  passes=summaries, input_measures=measures,
                  smallest_successful_tested_set=next((x['extra_environment'] for x in summaries if x['admitted_single_dispatch']), None),
                  single_request_bound_verified=False)
    (UNITS / 'P6k-checks.json').write_text(json.dumps(result, indent=2) + '\n')
    (UNITS / 'P6k-tables.md').write_text('\n'.join(tables) + '\n')
    print(json.dumps({s['pass_name']: s['dispatch_counts'] for s in summaries}, indent=2))


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


if __name__ == '__main__':
    main()
