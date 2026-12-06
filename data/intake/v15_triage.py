"""Triage the 15 v15 books: headings, structure, code fences, tables, garble."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from knowledge_base import ingest  # noqa: E402
from knowledge_base.chunk import estimate_tokens  # noqa: E402
from knowledge_base.config import CHUNKS_DIR, MARKDOWN_DIR  # noqa: E402

OUT = ROOT / "data" / "intake" / "v15-triage.json"


def heading_rows(lines):
    rows = []
    in_code = False
    for i, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            rows.append((i, len(match.group(1)), match.group(2)))
    return rows


def main() -> int:
    rows = [row for row in json.loads((ROOT / "data/intake/v15-manifest.json").read_text(encoding="utf-8"))
            if row["action"] == "ingest"]
    report = []
    for row in rows:
        slug = row["slug"]
        path = MARKDOWN_DIR / f"{slug}.md"
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        heads = heading_rows(lines)
        levels = Counter(level for _, level, _ in heads)
        in_code = False
        fences = code_lines = 0
        outside_code = []
        for i, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                fences += 1
                in_code = not in_code
                continue
            if in_code:
                code_lines += 1
            elif re.match(r"^(?:def |class |import |from \S+ import |for .+ in |if __name__|>>> )", line):
                outside_code.append((i, line[:120]))
        table_lines = sum(bool(re.match(r"^\s*\|.*\|\s*$", line)) for line in lines)
        separator_rows = sum(bool(re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", line)) and "-" in line
                              for line in lines)
        long_heads = [h for h in heads if len(h[2]) > 110]
        numeric_heads = [h for h in heads if re.fullmatch(r"[\d.\s]+", h[2])]
        page_heads = [h for h in heads if re.search(r"page_\w+\.pdf", h[2])]
        repeated = [title for title, count in Counter(h[2] for h in heads).items() if count > 1]
        ligatures = len(re.findall(r"[ﬁﬂﬀﬃﬄ]", text))
        garble = ingest._garble_ratio(text)
        chunk_path = CHUNKS_DIR / f"{slug}.json"
        chunks = json.loads(chunk_path.read_text(encoding="utf-8")) if chunk_path.exists() else {"parents": [], "children": []}
        over_child = sum(estimate_tokens(c["text"]) > 250 for c in chunks.get("children", []))
        over_parent = sum(estimate_tokens(p["text"]) > 1900 for p in chunks.get("parents", []))
        report.append({
            "slug": slug,
            "domain": row["domain"],
            "chars": len(text),
            "lines": len(lines),
            "headings": len(heads),
            "levels": {str(k): levels[k] for k in (1, 2, 3, 4, 5, 6)},
            "first_40": heads[:40],
            "last_10": heads[-10:],
            "first_lines": [(i, lines[i - 1][:160]) for i in range(1, min(25, len(lines)) + 1)],
            "last_lines": [(i, lines[i - 1][:160]) for i in range(max(1, len(lines) - 30), len(lines) + 1)],
            "fences": fences,
            "fence_even": fences % 2 == 0,
            "code_lines": code_lines,
            "code_share": round(code_lines / max(1, len(lines)), 4),
            "code_outside_fence": outside_code[:20],
            "code_outside_count": len(outside_code),
            "table_lines": table_lines,
            "table_separators": separator_rows,
            "long_headings": [(i, h[:140]) for i, _, h in long_heads[:10]],
            "numeric_headings": [(i, h) for i, _, h in numeric_heads[:10]],
            "page_headings": [(i, h) for i, _, h in page_heads[:10]],
            "repeated_headings": repeated[:10],
            "ligatures": ligatures,
            "garble_ratio": round(garble, 6),
            "replacement_chars": text.count("\ufffd"),
            "backspaces": text.count("\x08"),
            "parents": len(chunks.get("parents", [])),
            "children": len(chunks.get("children", [])),
            "over_child": over_child,
            "over_parent": over_parent,
        })
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for item in report:
        print(f"{item['slug']:<45} H={item['headings']:<4} H1/2/3={item['levels']['1']}/{item['levels']['2']}/{item['levels']['3']} "
              f"code={item['code_share']:.1%} fences={item['fences']} outside={item['code_outside_count']} "
              f"tables={item['table_lines']} lig={item['ligatures']} garble={item['garble_ratio']:.4%} "
              f"P/C={item['parents']}/{item['children']} over={item['over_child']}/{item['over_parent']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
