"""v15 intake: chunk only the 15 new slugs and write data/chunks/<slug>.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from knowledge_base.chunk import chunk_book  # noqa: E402
from knowledge_base.config import CHUNKS_DIR  # noqa: E402


def main() -> int:
    rows = [row for row in json.loads((ROOT / "data/intake/v15-manifest.json").read_text(encoding="utf-8"))
            if row["action"] == "ingest"]
    for row in rows:
        slug = row["slug"]
        output = CHUNKS_DIR / f"{slug}.json"
        if output.exists():
            print(f"EXISTS {slug}")
            continue
        data = chunk_book(slug)
        output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"{slug}: {len(data['parents'])} parents, {len(data['children'])} children")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
