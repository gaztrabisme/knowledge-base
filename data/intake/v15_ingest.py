"""v15 intake: ingest only the 15 new slugs in the v15 manifest."""
import json
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from knowledge_base.config import MARKDOWN_DIR, SOURCE_DIRS  # noqa: E402
from knowledge_base.ingest import ingest_epub, ingest_pdf  # noqa: E402


def main() -> int:
    rows = [row for row in json.loads((ROOT / "data/intake/v15-manifest.json").read_text(encoding="utf-8"))
            if row["action"] == "ingest"]
    for row in rows:
        slug = row["slug"]
        folder = SOURCE_DIRS[row["domain"]]
        source = next(path for path in folder.iterdir()
                      if path.stem == slug and path.suffix.lower() in (".epub", ".pdf"))
        output = MARKDOWN_DIR / f"{slug}.md"
        if output.exists():
            print(f"EXISTS {slug} {output.stat().st_size}")
            continue
        print(f"INGEST {slug} {source.name}")
        try:
            if source.suffix.lower() == ".epub":
                ingest_epub(source, output)
            else:
                ingest_pdf(source, output)
            print(f"  -> {output.stat().st_size} chars")
        except Exception as error:  # keep going; triage reports the failure
            print(f"  ERROR {type(error).__name__}: {error}")
            traceback.print_exc()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
