#!/bin/bash
# Acceptance for v15 intake phase 1 (register, ingest, chunk, fix). Written by the coordinator.
set -e
cd /Users/GaryT/Documents/Work/tools/knowledge-base
M=data/intake/v15-manifest.json
test -f data/intake/v15-curation.json
test -f "$M"
test -f data/intake/v15-report.md
.venv/bin/python -I scripts/check_intake.py --source-dir /Users/GaryT/Documents/books/v15 --manifest "$M" --block "v15 intake"
.venv/bin/python scripts/audit_markdown.py --slugs-from "$M" --strict
.venv/bin/python -I - "$M" <<'PY'
import json, sys, pathlib
m = json.load(open(sys.argv[1]))
ing = [r for r in m if r["action"] == "ingest"]
skip = [r for r in m if r["action"].startswith("skip")]
assert len(ing) == 15, f"expected 15 ingest rows, got {len(ing)}"
assert len(skip) == 3, f"expected 3 skip rows, got {len(skip)}"
for r in ing:
    s = r["slug"]
    md = list(pathlib.Path("data/markdown").rglob(f"{s}.md"))
    ch = list(pathlib.Path("data/chunks").rglob(f"{s}*.json"))
    assert md, f"no markdown for {s}"
    assert ch, f"no chunks for {s}"
print("v15 phase-1 acceptance: OK", len(ing), "ingested,", len(skip), "skipped")
PY
