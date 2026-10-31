# P1g5 baseline amendment — 2026-10-30

Owner: Huy / coordinator. Worktree: `unit/fp-P1g5`, based on main
`8d24450`. Work is uncommitted; no model call, commit, merge, push or write
to the main checkout is authorized.

**Result: implemented, 97 distinct tests passed, final connected gate exit 0.**
All changes remain uncommitted in this worktree.

## Findings and decisions

- Grounded: repository-wide baseline/amendment search, wiki index and active
  work, `P1g4-left.md`, `P5Lf-report.md`, the frozen inventory, and Git history.
  The existing exact-hash amendments provide the applicable local precedent.
- Pattern: coordinator-direct with mechanical exact-hash discrimination.
  Independent model review is deferred under the user's no-model instruction.
- `.gitignore` is the only mismatch in the entire frozen artifact inventory
  before this unit's edits. Its frozen fingerprint is
  `5c9a03431526a74d314131f4553d2da5a808496d128ebe864cc11859575fae43`
  / 2055 bytes. The worktree matches the committed successor exactly:
  `bafd5394337061e93e59f9aa410d1e5ad1feecae6d19dea33dee04a86e311180`
  / 2290 bytes.
- Owner commit `aec5a58bcb3dd24ad0d5922e2ac324601e983541`
  (2026-10-22) added `.cache/` and `Library/` rules.
  Owner commit `a88491aae48e430ac220fce9270332be0bad59df`
  (2026-10-27) added the `data/wiki/` rules and exceptions.
  Their parent/successor blobs establish the exact before/after bytes.
- `knowledge_base/config.py` and `knowledge_base/search.py` still match both
  after fingerprints in the 2026-10-21 reranker amendment. No additional
  reranker amendment is needed.
- The checker itself is strictly hash-locked. Its necessary P1g5 edit will
  use a separate exact before/after instrument amendment; the `.gitignore`
  approval will remain limited to `.gitignore`. Frozen `baseline.json`,
  `contracts-lock.json`, release references and all other policies stay intact.
- Initial default-runtime attempt stopped at
  `FAIL: changed baseline: validator.jsonschema`: system Python 3.11.5 has
  jsonschema 4.25.1; the main project's venv has 4.26.0. The checker requires
  4.23.0. An isolated temporary pinned runtime will be used; no installed
  runtime or baseline version will be changed.

## Implementation and scope

- [Gitignore approval](../../../data/baseline/gitignore-amendment-2026-10-30.json)
  records only the exact reviewed `.gitignore` transition, the two owner
  commits, frozen baseline/inventory fingerprints, date and
  `approved_by: coordinator on Huy's delegation (2026-10-30)`.
- [Verifier](../../../scripts/fp/gitignore_amendment.py) pins the canonical
  approval digest in code, compares the original fingerprint with the locked
  artifact and committed source, compares the successor with the approved
  committed blob and current file, and enforces repository path confinement.
  Both SHA-256 and byte count must match. A semantic record edit fails even
  if its approval binding is recomputed. With an amendment present, the
  current file must match its exact approved successor.
- [Separate checker approval](../../../data/baseline/baseline-checker-amendment-2026-10-30.json)
  binds the necessary uncommitted integration edit. Its before bytes are from
  `9b69fc4c3ca7f8af5d09b9e8711c0688dfaefddf` and match the frozen inventory;
  its after fingerprint is
  `477b8cee2f6d2a92737328ea915de929ce602f337d79fb5610b32906a8dd3c8a`
  / 11621 bytes. This is this unit's instrument edit, not another merge drift.
- [Checker integration](../../../scripts/fp/check_baseline.py) dispatches only
  `repo:.gitignore` and `repo:scripts/fp/check_baseline.py` to their respective
  verifiers. Missing records use the existing strict verifier and therefore
  reject the changed files. The original expected fingerprints remain in
  reference comparisons; every other artifact follows its existing verifier.
- Rejected: refreshing frozen locks, a general bypass, changing source policies
  or waiving runtime checks. The narrow records preserve the original baseline
  and release-reference bytes. No additional merge-related failure occurred.

## Verification

The connected check exited **0** using the isolated pinned runtime:

```sh
FP_PYTHON=/private/tmp/P1g5-baseline-venv/bin/python bash scripts/fp/check-baseline.sh
```

The runtime is Python 3.11.5, jsonschema 4.23.0 with date/date-time/URI format
checkers. Created only under `/private/tmp`, it was installed from the existing
checker requirements plus `jsonschema[format]==4.23.0` and pytest 8.3.5. A first
minimal venv attempt failed `validator.format.date-time`; installing the format
extras restored the required checkers without changing any frozen version.

The full gate verified **91 schemas, 32 tool pairs, 341 fixtures**, local source
and release hashes, the Mac physical v10 collection and machine versions, and
**420 bppc file hashes**, 330778 IDs/payloads/BM25, 328 sources, the original
438/199/30 controls and M1c redirect. SSH and localhost Qdrant were accessible;
no sandbox fallback or remote amendment was needed. The existing serving,
Mac, bppc and reranker amendments passed unchanged. Captured output:
`/private/tmp/P1g5-check-baseline.txt`.

The initial full inventory comparison checked SHA-256 and byte counts for all
**221 locked artifacts** and found only `.gitignore` changed. After this unit,
only that reviewed change and the exact P1g5 checker edit differ from the lock.
The frozen baseline, contracts lock, release manifest, both reranker sources
and `.gitignore` remain byte-identical to this worktree's starting HEAD.

Tests ran with the same pinned launcher:

```sh
FP_PYTHON=/private/tmp/P1g5-baseline-venv/bin/python bash scripts/fp/run-python.sh -m pytest -q tests/test_fp_gitignore_amendment.py tests/test_fp_baseline.py
FP_PYTHON=/private/tmp/P1g5-baseline-venv/bin/python bash scripts/fp/run-python.sh -m pytest -q tests/test_fp_gitignore_amendment.py -k symlink
```

The combined invocation passed **96 tests in 141.26 seconds**, exit 0; the
subsequently added path-confinement regression passed **1 test, 16 deselected
in 0.20 seconds**, exit 0. Total: **97 distinct cases: 17 P1g5 cases and 80
existing baseline cases**. The final connected gate was rerun after the
path-confinement change and again exited 0. Logs:
`/private/tmp/P1g5-tests.txt`, `/private/tmp/P1g5-symlink-test.txt`.

Coverage includes exact hashes, same-length edits, truncation, extra bytes,
line-ending changes, the intermediate and original Git blobs, missing files,
escaping symlinks, every record leaf with/without rebinding, missing/expanded
scope, matching forged file/record hashes, changed original lock fingerprints,
changed checker bytes, changed frozen baseline/inventory, and real checker
loading/dispatch. The integrated discrimination case changes each of the
**219 other locked artifact hashes** separately and verifies that each still
fails through the ordinary strict artifact verifier. Existing tests retain
the complete source-policy, collection, remote evidence and machine checks.

`ruff check` passed for the checker, new verifier and new test files;
`bandit -q scripts/fp/gitignore_amendment.py` and `git diff --check` passed.
Project tests used their required pinned launcher directly. No model-based
review was run under the user's explicit instruction; this is recorded as
deferred, not represented as independent acceptance evidence.

`wiki lint wiki` exited 0 and reported only existing issues: `wiki/log.md`
has 652 lines (cap 400), and six existing pages lack dates. Those unrelated
pages and the shared chronological log were not edited; this branch has its
own dated log. The report, active-work entry and index link are present.

## Handoff

No remaining implementation or connected-verification blocker. The plain
command in the current default environment still needs the pinned runtime:
export `FP_PYTHON=/private/tmp/P1g5-baseline-venv/bin/python` before running
`bash scripts/fp/check-baseline.sh`. The default and main-project installations
retain their original jsonschema versions; no baseline/runtime waiver was added.

Coordinator review may inspect the uncommitted diff and the two exact records.
No model call, commit, merge, push or main-checkout write was performed.
