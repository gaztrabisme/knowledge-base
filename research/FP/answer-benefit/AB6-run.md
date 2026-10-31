# AB6: Codex strict output schemas and checker evidence ownership

Owner: Gary. Date: 2026-10-21. Workspace: `knowledge-base-wt/AB1`, branch
`unit/fp-AB1`, base `a3acb23`. Work in progress; changes uncommitted.
No model call is permitted or made. `data/fp/ab2`, `ab4` and `ab5` are read-only;
the main checkout is read-only.

The coordinator's reported HTTP 400 is the regression target:

```text
Invalid schema for response_format 'codex_output_schema': 'schema.properties.findings.items.properties.claim_checks.items.properties.evidence.items.properties.locator.properties' is required for object schemas. (invalid_json_schema)
```

Inspection confirms two bare `locator: {type: object}` nodes in the saved AB5
checker schema. Check, recheck and format repair share this contract.

Pattern: intrinsic-artifact gate. Add deterministic schema validation at the
Codex argv boundary, slim checker evidence to passage/quote/offset hints, and
materialize/audit the remaining metadata from preserved originals. Keep Claude
schemas and accepted outputs unchanged. No model-based review is authorized.

KB grounding: whole local Markdown search (`rg -l -i 'single source of truth|structured outputs|additionalProperties' --glob '*.md' .`) found no local
Structured Outputs guidance (null). Provider rules are checked against
[official OpenAI documentation](https://developers.openai.com/api/docs/guides/structured-outputs),
accessed 2026-10-21. Final checks and artifact hashes follow below.

## Implementation and regression evidence

The checker now returns evidence with exactly `passage_id`, `quote`,
`char_start`, and `char_end`. Both claim evidence and finding evidence omit
`unit_id`, `source_id`, `revision`, `locator`, and `content_sha256`. `unit_id`
also comes from the preserved original selected by `passage_id`. Verdicts,
reasons, claim IDs and scope-review fields remain checker-authored.

`ab_common.materialize_review` deep-copies the raw response, fills all five
identity fields for checker responses, then uses the existing AB5
`rederive_quote` rule: exact substring first, otherwise whitespace-only matching,
nearest original start, earlier occurrence on ties. Tasks still supply their
full evidence references. Unknown passages, evidence outside assigned scope,
fabricated quotes, echoed harness fields and empty positive claim witnesses
remain rejected. Negated bounded absence references still face the full-scope
and exact-reopening gates. Raw `review.json` and `stdout.txt` remain intact.

`materialization.json.reviews` now records `filled_fields` as evidence paths and
values, `raw_review_sha256`, the materialized `review_sha256`, and the existing
quote corrections with model/harness spans and rules. The same materializer and
validator run for initial checks, format repair and fresh rechecks.

Every native Codex argv is checked by `ab_codex_schema.validate` before launch,
including dry commands, runner calls, repairs and rechecks. It walks every
schema node and requires explicit object `properties`, `required` containing
exactly all declared properties with no duplicates, and
`additionalProperties: false`; arrays require an `items` schema. It also checks
standard schema syntax with the existing pinned `jsonschema` dependency.

The wire subset admits only `type`, `enum`, `properties`, `required`,
`additionalProperties`, `items`, `minItems`, `minLength`, `pattern`, `minimum`.
OpenAI's documented unsupported composition keywords (`allOf`, `not`,
`dependentRequired`, `dependentSchemas`, `if`, `then`, `else`) are ruled out.
All other keywords also fail closed, including `oneOf`, `uniqueItems`,
`patternProperties`, `default`, and schema-valued keywords outside the walk.
Some excluded features, such as `$defs`/`$ref` and nested `anyOf`, are supported
by OpenAI but deliberately outside this harness's smaller locally validated
contract. The retained string/number/array constraints target the standard
non-fine-tuned lane; the documentation lists additional fine-tuned restrictions.
This is offline validation against the documented subset, not an API smoke test.

The portable fixture `tests/fixtures/ab6/check-before-strict.json` preserves the
rejected AB5 schema. The regression asserts the exact error quoted above at
the argv boundary without launching anything. Independent test traversal checks
all emitted Codex schema artifacts and planned schema paths. A deterministic
native Codex JSONL transport exercises **48 initial checks + 1 format repair +
1 recheck**, plus a real Python fake Claude reconciliation; all 96 synthetic
items survive. No Codex/Claude model executable is launched by that test.

Claude author/tasks/reconcile schema bytes match the recorded AB5 hashes.
Their accepted outputs are unchanged; the existing full fake pipeline and
full-reference task identity regression continue to pass. No Claude schema or
prompt file was edited. The three pre-existing stale Claude prompt hashes in
the versioned freeze draft were refreshed to the unchanged current files.

## Guarded real dry runs

New outputs: `data/fp/ab6/dry-author-verified/` and
`data/fp/ab6/dry-check-verified/`. Reproduction script:
`data/fp/ab6/verify_dry_runs.py`; output folders must be new. Exact argv, CLI
stdout receipts, all source hashes, report hashes and assertions are preserved
in `data/fp/ab6/verification.json`. Both actual CLI entry points ran through
`runpy.run_path(..., run_name='__main__')` with `subprocess.run` patched to raise
`AssertionError` throughout. The guard observed **zero attempted subprocesses**;
both reports say **model_calls: 0**. **No model call was made in AB6.**

The author reopens **48 units / 52 preserved parents / 14 books**. All **74**
question/label pairs, both task sets, `requirement-sets.json`, and
`resume-items.json` are **byte-for-byte identical to AB5**. The checker receives
those same 74 items. Its missing dependencies remain explicit templates; none
are presented as checked labels. The same 22 gap questions and 12 requirement
sets remain pending, with 11 author + 10 task + 48 initial check calls planned.
Prior charge remains **2,062,116**, cap **4,000,000**. Budget behavior is unchanged.

SHA-256 snapshots before/after prove all **1,128 files** under `data/fp/ab2`,
`data/fp/ab4`, and `data/fp/ab5` are unchanged. The main checkout's catalog is
opened with SQLite `mode=ro` and has the same before/after SHA-256
`128bebd4731169b35fd6974e2576cf99e66a345ff36f26961120b650dfd07d88`.
All output writes stay in this worktree or temporary directories.

New checker schema SHA-256:
`a66b2163a78459f3706cca3b9b1e07b4a218a24be48887c6c83242d4ba2d02a0`.
It is bound in both generated AB6 freeze drafts and the versioned
`ab2/freeze-packet-draft.json` checker lane/protocol inventory. The latter keeps
its historical AB4 report fields and links the current AB6 draft and verification
under `schema_compatibility_verification`. All referenced artifact hashes pass.
The versioned draft remains a draft.

AB5-run.md's live commands now use fresh `data/fp/ab6/author-live6` and
`data/fp/ab6/check-live6` outputs. Flags and budget settings are unchanged.
Saved AB5 check argv must not be executed: it still points to the immutable
invalid schema. Preparation must run with current protocol assets. **No live
command was executed.**

## Final verification

**185 relevant pytest tests pass** (165 prior + 20 AB6) in 124.10 seconds.
The final portable AB6-only rerun also passes all 20 tests. Receipts:
`/tmp/fp-AB6-pytest.txt` and `/tmp/fp-AB6-new-tests.txt`, copied into
`data/fp/ab6/pytest.txt` and `data/fp/ab6/pytest-ab6.txt`. Commands:

```sh
python3 -m pytest -q tests/test_fp_ab6.py tests/test_fp_ab5.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/test_fp_ab.py tests/test_fp_catalog.py tests/test_fp_baseline.py
python3 research/FP/answer-benefit/validate_manifest.py --self-test
ruff check scripts/fp/ab_codex_schema.py scripts/fp/ab_common.py scripts/fp/ab_questions.py scripts/fp/ab_recovery.py scripts/fp/ab_label_check.py tests/test_fp_ab.py tests/test_fp_ab_recovery.py tests/test_fp_ab4.py tests/test_fp_ab5.py tests/test_fp_ab6.py tests/fixtures/ab2/fake_lane.py
git diff --check
```

The manifest validator passes **66 offline synthetic checks**. Ruff and
whitespace checks pass. Model-backed independent review is omitted under the
explicit no-model-call instruction; deterministic contract regressions and a
local diff review supply verification. Changes remain **uncommitted** on
`unit/fp-AB1`; the main checkout was not written.
