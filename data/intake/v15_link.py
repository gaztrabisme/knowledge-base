"""v15 intake: stage sources into their domain folders.

Hard links are the intake convention and what scripts/check_intake.py verifies.
The agent sandbox refuses link(2) from the read-only staging tree (EPERM), so
this helper falls back to a byte copy and says so per row. Run it from a host
shell that can hard-link to replace the copies:

    .venv/bin/python -I data/intake/v15_link.py
"""
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "data" / "intake" / "v15-manifest.json"
SOURCE = Path("/Users/GaryT/Documents/books/v15").resolve()
DOMAINS = {
    "hypermodern-python-tooling": "software-engineering",
    "python-polars": "data-science",
    "powerful-python": "software-engineering",
    "high-performance-python": "software-engineering",
    "causal-inference-in-python": "applied-ml",
    "machine-learning-with-python-cookbook-2e": "applied-ml",
    "test-driven-development-with-python": "software-engineering",
    "python-data-science-handbook-2e": "data-science",
    "fluent-python-2e": "software-engineering",
    "evals-for-ai-engineers": "ai-engineering",
    "working-effectively-with-legacy-code": "software-engineering",
    "specification-by-example": "software-engineering",
    "writing-great-specifications": "software-engineering",
    "domain-driven-design-distilled": "software-engineering",
    "software-requirements-essentials": "management",
}


def main() -> int:
    rows = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for row in rows:
        if row["action"] != "ingest":
            continue
        slug = row["slug"]
        source = (SOURCE / row["file"]).resolve()
        target = (ROOT / "knowledge-base" / DOMAINS[slug] / f"{slug}{source.suffix.lower()}").resolve()
        if source.parent != SOURCE:
            raise SystemExit(f"unexpected source outside v15: {source}")
        if ROOT / "knowledge-base" not in target.parents:
            raise SystemExit(f"unexpected target outside knowledge-base: {target}")
        if target.exists():
            source_stat, target_stat = source.stat(), target.stat()
            same = (source_stat.st_dev, source_stat.st_ino) == (target_stat.st_dev, target_stat.st_ino)
            if same:
                print(f"linked {slug}")
                continue
            if target_stat.st_size != source_stat.st_size:
                raise SystemExit(f"target exists with a different size: {target}")
            # A copy from an earlier sandboxed run can be replaced by a hard link
            # when this helper is run from a host shell.
            try:
                target.unlink()
                os.link(source, target)
                print(f"relinked {slug} -> {target.relative_to(ROOT)}")
            except OSError as error:
                if error.errno != 1:
                    raise
                if not target.exists():
                    shutil.copy2(source, target)
                print(f"copy {slug} (link denied by sandbox; rerun from a host shell)")
            continue
        try:
            os.link(source, target)
            print(f"linked {slug} -> {target.relative_to(ROOT)}")
        except OSError as error:
            if error.errno != 1:  # EPERM: link(2) is blocked for the external tree
                raise
            shutil.copy2(source, target)
            print(f"copy {slug} -> {target.relative_to(ROOT)} (link denied by sandbox)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
