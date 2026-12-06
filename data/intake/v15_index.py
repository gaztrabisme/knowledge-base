"""v15 intake: index only the 15 new slugs into developer_knowledge_v11."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from knowledge_base.index import index_book  # noqa: E402
rows = [r for r in json.loads((ROOT / "data/intake/v15-manifest.json").read_text()) if r["action"] == "ingest"]
for r in rows:
    n = index_book(r["slug"])
    print(f"INDEXED {r['slug']} {n}", flush=True)
print("V15 INDEX DONE", flush=True)
