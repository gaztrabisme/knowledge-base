# P1g6 baseline amendments — 2026-10-31

Owner: Huy / coordinator. Branch: `unit/fp-P1g6`, starting HEAD
`67cea3bc127f10d00685a353cd27aa89984d2c36` (merged main).
Only this worktree and temporary files are writable task destinations.
No model call, commit, merge, push or main-checkout write is authorized.

**Result: implemented; 109 focused tests pass. Connected verification is blocked
by sandbox Qdrant/SSH permissions after all local source/release hashes pass.
All changes remain uncommitted.**

## Findings and decisions

- Pattern: coordinator-direct with mechanical exact-byte discrimination.
  Independent model review is deferred under the user's no-model instruction.
- Grounded: existing exact-record verifier and both P1g5 records, frozen
  baseline/inventory, repository-wide artifact/history inspection, wiki index
  and active work, and P1g5/P5Lg/P5Fx reports. Knowledge-base model search is
  skipped under the explicit no-model-call constraint; local precedent supplies
  the implementation contract.
- Plain `bash scripts/fp/check-baseline.sh` initially exits 1 at
  `FAIL: changed baseline: validator.jsonschema`: default Python 3.11.5 uses
  jsonschema 4.25.1; the gate requires 4.23.0. The existing isolated
  `/private/tmp/P1g5-baseline-venv/bin/python` passes the real runtime check.
  No dependency pin, installed environment or frozen policy will be changed.
- With that interpreter, the initial gate exits 1 at
  `FAIL: missing/changed artifact: repo:scripts/fp/check_latency.py`.
  Log: `/private/tmp/P1g6-baseline-0.txt`.
- The complete 221-entry locked-artifact scan finds the already approved
  `.gitignore` and checker changes plus three new mismatches:
  `scripts/fp/check_latency.py`, `scripts/fp/latency_health.py`, and
  `tests/test_fp_latency.py`. Each last changed in reviewed owner/unit P5Lg
  commit `d2c2bf3f0d6e45edb0ef1b04032467b989c80ff6`, merged by
  `887b69b45ba7860db1b7d1c4a12a507861612ddc`. The change implements the explicit
  `--allow-idle-kb-servers` opt-in and its offline regression tests.
- Figure merges `d45e9c38a9a881fafdea3690abb3a4a473e573da` and
  `67cea3bc127f10d00685a353cd27aa89984d2c36` introduce no other locked-artifact
  mismatches. `67cea3b` changes the representation manifest's `home` from the
  P5F worktree to main's permanent `data/fp`. That manifest and figure scripts
  are not artifacts referenced by this frozen baseline/lock/release; no
  amendment is justified for them.
- Decision: extend the existing bound-record verifier for one dated batch of
  exact artifact transitions; separately date and bind this unit's checker
  integration. Keep original records, baseline.json, contracts-lock.json,
  source verification policies, versions and data requirements intact.

## Verification and handoff

The existing verifier now accepts a batch of individually scoped files using
the same pinned canonical-record digest, frozen baseline/inventory checks,
committed before/after blobs, exact SHA-256 and bytes, and confined local-path
resolution as P1g5. Missing records fall through to the original strict check.
The new dated records use exactly
`approved_by: coordinator on Huy's delegation (2026-10-31)`.

- [Reviewed artifact record](../../../data/baseline/reviewed-artifacts-amendment-2026-10-31.json)
  binds only the three P5Lg paths. Their original fingerprints match both the
  unchanged lock and commit `9b69fc4c3ca7f8af5d09b9e8711c0688dfaefddf`; approved
  bytes match `d2c2bf3f0d6e45edb0ef1b04032467b989c80ff6` and this worktree.
- [Checker record](../../../data/baseline/baseline-checker-amendment-2026-10-31.json)
  separately approves this unit's necessary uncommitted checker edit and names
  predecessor P1g5 commit `47ac41d7ab1b7e033c91379dd00e3538b163c849` plus the
  preserved 2026-10-30 record. Its before fingerprint still matches the frozen
  inventory/source; its after matches the exact new checker bytes.
- Both 2026-10-30 approval files remain byte-identical to HEAD. The original
  baseline, contracts lock, release manifest, all three P5Lg artifacts and the
  figure manifest are also byte-identical to HEAD. No frozen policy, runtime
  version, remote fact or data requirement was amended.

| Artifact | Before SHA-256 / bytes | Approved SHA-256 / bytes | Source of change |
| --- | --- | --- | --- |
| `scripts/fp/check_latency.py` | `6fd31d3a28126bba230d16c2fd4ed2e54d205f504d86147f936de57840d11775` / 16410 | `e36e75d99b22365e3e80a0be89db753e9f589bcc50248ce344739bc31e181308` / 16826 | P5Lg `d2c2bf3` |
| `scripts/fp/latency_health.py` | `c2602cc22d83dc5294d1f6ac6e2bcd89f8ded1a2edd387bca6a772a13bf1b232` / 10458 | `0cb60e5e3d757c4ebe65960ede255230df587ad765648304b88ebc3af1c69d7e` / 11687 | P5Lg `d2c2bf3` |
| `tests/test_fp_latency.py` | `7ea24486b5cd47a7dc620c9e5cd98ff6f8b71dbcf9cb8218a2c36f5f4c921810` / 46234 | `1f3b5db9a36d8cecb57459c7dde85e0abbf7403fbed8294a00152c37abcb6db9` / 53554 | P5Lg `d2c2bf3` |
| `scripts/fp/check_baseline.py` | `5af875f0d140757594d9f03fa200d3974dbb11cf9d02670fc0b9bafefaf4630e` / 10936 | `67f02164db1dc386139bb07cb998c2a1c6b62ddabdbaa3d0401efa40ba2de2ae` / 11872 | P1g6 integration, uncommitted |

The reviewed record's pinned canonical binding is
`9f4596383855c3051ab0161541f33ac0b46913c2575577edaddb0cf365a3bf2c`;
the new checker record's binding is
`7c746767de504df83e1369450c14a73d72b94fb37666ac42d0aadedc2bb6db32`.

## Repeated connected gate

Each run uses the real pinned launcher with no verifier stubs:

```sh
FP_PYTHON=/private/tmp/P1g5-baseline-venv/bin/python bash scripts/fp/check-baseline.sh
```

| Run log under `/private/tmp/` | Result, exit 1 |
| --- | --- |
| `P1g6-baseline-0.txt` | First mismatch: `repo:scripts/fp/check_latency.py` |
| `P1g6-baseline-1.txt` | After approving only that file: `repo:scripts/fp/latency_health.py` |
| `P1g6-baseline-2.txt` | After approving the second file: `repo:tests/test_fp_latency.py` |
| `P1g6-baseline-3.txt` | All local hashes pass; Qdrant connection denied by sandbox |

Run 3 prints **PASS: 91 schemas, 32 tool pairs, 341 fixtures; local
source/release hashes**, then fails at the first local Qdrant request with
`FAIL: <urlopen error [Errno 1] Operation not permitted>`. A separate read-only
SSH connectivity probe (`ssh -o BatchMode=yes -o ConnectTimeout=3 -o
StrictHostKeyChecking=yes bppc@192.168.1.17 true`) also fails with
`connect to host 192.168.1.17 port 22: Operation not permitted`.
The actual Mac collection/machine and bppc evidence/version checks remain
unverified here; no remote-data or version amendment was made. No missing-data
or untraceable artifact failure was encountered before the connectivity block.

## Focused tests

All **109 tests pass in 161.79 seconds**, exit 0: 29 exact-approval cases
(12 new and 17 retained/extended) plus 80 existing baseline cases. Command:

```sh
FP_PYTHON=/private/tmp/P1g5-baseline-venv/bin/python bash scripts/fp/run-python.sh -m pytest -q -p no:cacheprovider tests/test_fp_gitignore_amendment.py tests/test_fp_baseline.py
```

Log: `/private/tmp/P1g6-focused-tests.txt`. Coverage includes exact committed bytes, same-size edits,
original blobs, truncation, line-ending changes, absent files, escaping symlinks,
every record leaf with/without rebinding, expanded/reordered/deleted batch scope,
forged matching content/record hashes, both Git fingerprint fields, missing
records and integrated per-artifact failures. The strictness case retains all
219 other locked-before hash probes: 216 ordinary strict artifacts plus three
new exact approvals. Separate probes retain `.gitignore` and checker strictness.

`ruff check --no-cache` passes for both changed scripts and both test files;
`bandit -q scripts/fp/gitignore_amendment.py` and `git diff --check` pass.
An additional standalone SHA-256 calculation independently confirms both new
record bindings against the literal verifier constants and every current
approved file fingerprint. Project HEAD remains the starting `67cea3b`.

`wiki lint wiki` exits 0 with the same seven existing findings documented in
P1g5: shared `wiki/log.md` has 652 lines and six existing pages lack dates.
Those unrelated files were not changed. The report, active-work entry, index
link and branch journal are present. Local diff review found only the narrow
dispatch/record extension; independent model review remains deferred under the
no-model instruction and is not claimed as acceptance evidence.

## Coordinator next step

Run the connected command above **outside this sandbox**, from this P1g6
worktree. The existing temporary runtime requires Python 3.11.5, jsonschema
4.23.0 with its format extras; the ordinary default interpreter still fails
the required runtime guard. No connected PASS is claimed here. Any subsequent
untraceable artifact, bppc version drift or missing-data failure must stop
amendment work and be reported without an approval.
