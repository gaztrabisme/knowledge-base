"""v15 intake: structural fixes applied to data/markdown/<slug>.md after ingest.

Run once on freshly ingested files:  .venv/bin/python data/intake/v15_fixups.py <slug>...
The cuts in data/intake/v15-cuts.json are applied first; every step is idempotent.
"""
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MD = ROOT / "data" / "markdown"
CUTS = ROOT / "data" / "intake" / "v15-cuts.json"
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}


def unlig(text: str) -> str:
    text = re.sub(r"([ﬁﬂﬀﬃﬄ]) (?=[a-z])", r"\1", text)
    for a, b in LIG.items():
        text = text.replace(a, b)
    return text


def unhtml(text: str) -> str:
    return html.unescape(text)


def clean_controls(text: str) -> str:
    # PDF layout extraction leaks C0 controls (for example \x13) into prose.
    return "".join(ch if ch in "\n\t" or unicodedata.category(ch)[0] != "C" else " " for ch in text)


def apply_cuts(lines: list[str], slug: str) -> list[str]:
    cuts = [c for c in json.loads(CUTS.read_text(encoding="utf-8")) if c["slug"] == slug] if CUTS.exists() else []
    for cut in cuts:
        marker = cut["marker"]
        at = next((i for i, line in enumerate(lines) if line.startswith(marker)), None)
        if at is None:
            continue
        lines = lines[at:] if cut["mode"] == "head" else lines[:at]
    return lines


CHAPTER = re.compile(r"^(#{1,3})\s+((?:Part|Chapter|Appendix)\b.*)$", re.IGNORECASE)


def demote_h1(lines: list[str]) -> list[str]:
    """EPUBs that promote every section to H1: keep Part/Chapter/Appendix as H1."""
    out = []
    for line in lines:
        match = re.match(r"^#\s+(.+)$", line)
        if match and not re.match(r"^(Part|Chapter|Appendix|Bibliography|References|Index)\b",
                                  match.group(1), re.IGNORECASE):
            line = "## " + match.group(1)
        out.append(line)
    return out


def join_wrapped_headings(lines: list[str]) -> list[str]:
    """Join a heading whose title wrapped onto the next line before a blank."""
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        match = re.match(r"^(#{1,4})\s+(.+?)\s*$", line)
        if match and i + 2 < len(lines):
            nxt, after = lines[i + 1].strip(), lines[i + 2].strip()
            title = match.group(2).rstrip()
            if (nxt and not nxt.startswith("#") and not after
                    and len(nxt) <= 90 and len(nxt.split()) <= 12
                    and (nxt[:1].isupper() or re.match(r"^(the|a|an|of|and|to|for|with|in|on|by|from)\b", nxt, re.IGNORECASE))
                    and (title[-1:].islower() or title.endswith((",", ":", "and", "of", "the", "a", "to", "with", "Using", "using")))):
                out.append(f"{match.group(1)} {title} {nxt}")
                i += 2
                continue
        out.append(line)
        i += 1
    return out


def drop_heading_echoes(lines: list[str]) -> list[str]:
    """Drop PDF body lines that repeat a heading printed on the same page."""
    recent = []
    out = []
    for index, line in enumerate(lines):
        heading = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if heading:
            recent.append((index, heading.group(1)))
            out.append(line)
            continue
        stripped = line.strip()
        if stripped and not stripped.startswith(("```", "|")):
            flat = re.sub(r"\s+", " ", stripped).lower()
            for at, title in recent[-12:]:
                flat_title = re.sub(r"\s+", " ", title).lower()
                if index - at <= 30 and flat == flat_title:
                    break
                numbered = re.match(r"^(\d+(?:\.\d+)*)\s+(.*)$", flat_title)
                if numbered and index - at <= 30 and flat == numbered.group(2):
                    break
                if (index - at <= 15 and len(flat.split()) >= 4
                        and flat_title.endswith(" " + flat)):
                    break
            else:
                out.append(line)
                continue
            continue
        out.append(line)
    return out


def clean_pdf_noise(lines: list[str]) -> list[str]:
    """Drop running chapter headers and page-number funnels around them."""
    out = []
    title = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        heading = re.match(r"^#{1,3}\s+(?:Chapter|Part)\s+\d+[.:]?\s+(.+)$", line, re.IGNORECASE)
        if heading:
            title = heading.group(1).strip()
        if re.match(r"^CHAPTER\s+\d+\s*$", line):
            i += 1
            # A PDF repeats the chapter title under its running header; drop
            # those lines while they still form a prefix of the heading title.
            joined = ""
            while i < len(lines) and len(joined.split()) < 14:
                candidate = lines[i].strip()
                if not candidate or candidate.startswith("#") or not candidate[:1].isupper():
                    break
                joined = f"{joined} {candidate}".strip()
                if title.lower().startswith(joined.lower()):
                    i += 1
                    continue
                break
            continue
        if re.match(r"^Chapter\s+\d+:\s+", line):
            i += 1
            continue
        if (re.match(r"^\s*\d{1,3}\s*$", line) and i + 1 < len(lines)
                and lines[i + 1].strip() == "|"):
            i += 2
            if i < len(lines) and re.match(r"^(Chapter|CHAPTER|PART|Part)\b", lines[i].strip()):
                i += 1
            continue
        out.append(line)
        i += 1
    return out


def fence_gherkin(lines: list[str], min_lines: int = 2) -> list[str]:
    keyword = re.compile(r"^(Feature|Scenario|Scenario Outline|Background|Examples|Given|When|Then|And|But)\b")
    out = []
    i = 0
    in_code = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            i += 1
            continue
        if in_code:
            out.append(line)
            i += 1
            continue
        if keyword.match(line.strip()):
            block = []
            j = i
            while j < len(lines):
                current = lines[j]
                stripped = current.strip()
                if not stripped:
                    block.append(current)
                    j += 1
                    continue
                if keyword.match(stripped) or (block and stripped.startswith("|")):
                    block.append(current)
                    j += 1
                    continue
                break
            while block and not block[-1].strip():
                block.pop()
            if sum(1 for b in block if b.strip()) >= min_lines:
                out.append("```gherkin")
                out.extend(block)
                out.append("```")
                i = j
                continue
        out.append(line)
        i += 1
    return out


def is_code(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if line.startswith("#") and re.match(r"^#{1,6}\s", line):
        return False
    if re.match(r"^(```|\||[•*]\s|\d+\.\s|-\s)", stripped):
        return False
    if re.match(r"^(>>>|\.\.\. |\$ |In \[\d+\]:|Out\[\d+\]:)", stripped):
        return True
    if re.match(r"^(import |from \S+ import |def |class |return |yield |raise |assert |print\(|await |async def |@)", stripped):
        return True
    if re.match(r"^(if|elif|for|while|with|try|except|finally|else)\b.*:$", stripped):
        if re.match(r"^(if|elif|for|while|with)\s+(the|a|an|our|this|that|these|those|its|their)\b", stripped) and not re.search(r"[=(]", stripped):
            return False
        return True
    if stripped.startswith("#") and line[:1] in (" ", "\t"):
        return True
    if re.match(r"^(public|private|protected|static|void|String|int|float|bool)\b", stripped) and re.search(r"[;{(=]", stripped):
        return True
    if stripped in ("end", "}", "{", ");"):
        return True
    if re.match(r"^(require |puts )", stripped):
        return True
    if re.match(r"^[\w.]+\s*\(.*\)\s*$", stripped) and len(stripped.split()) <= 8:
        return True
    words = len(stripped.split())
    if words <= 12 and len(stripped) <= 120 and re.search(r"[={}\[\];]", stripped):
        if stripped.endswith((".", "?", "!")) and words >= 6:
            return False
        return True
    if len(line) - len(line.lstrip()) >= 2 and words <= 12:
        return True
    return False


def fence_code(lines: list[str], min_lines: int = 2) -> list[str]:
    out = []
    i = 0
    in_code = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            i += 1
            continue
        if in_code:
            out.append(line)
            i += 1
            continue
        if is_code(line):
            block = []
            j = i
            while j < len(lines):
                current = lines[j]
                if current.strip().startswith("```") or re.match(r"^#{1,6}\s", current):
                    break
                if is_code(current):
                    block.append(current)
                    j += 1
                    continue
                if not current.strip():
                    block.append(current)
                    j += 1
                    continue
                break
            while block and not block[-1].strip():
                block.pop()
            if sum(1 for b in block if b.strip()) >= min_lines:
                out.append("```python")
                out.extend(block)
                out.append("```")
                i = j
                continue
        out.append(line)
        i += 1
    return out


def wgs_headings(lines: list[str]) -> list[str]:
    """Writing Great Specifications: rebuild 1,269 layout headings as chapters and sections."""
    out = []
    i = 0
    current = None
    seen = set()
    while i < len(lines):
        line = lines[i]
        if re.match(r"^#\s+(?:Chapter \d+:|Appendix:)", line):
            out.append(line)
            i += 1
            continue
        chapter = re.match(r"^#\s*CHAPTER\s+(\d+)\s*$", line)
        if chapter:
            number = int(chapter.group(1))
            title = ""
            look = i + 1
            while look < len(lines) and not lines[look].strip():
                look += 1
            if (look < len(lines) and re.match(r"^#{1,3}\s+", lines[look])
                    and not re.match(r"^#{1,3}\s+\d+\.", lines[look])):
                title = re.sub(r"^#{1,3}\s+", "", lines[look]).strip()
                look += 1
            if number not in seen:
                seen.add(number)
                current = title
                out.append(f"# Chapter {number}" + (f": {title}" if title else ""))
            i = look
            continue
        appendix = re.match(r"^#\s*appendix\s*$", line)
        if appendix:
            titles = []
            look = i + 1
            while look < len(lines) and len(titles) < 3:
                candidate = re.sub(r"^#{1,3}\s+", "", lines[look]).strip()
                if not candidate:
                    break
                if re.match(r"^A\.\d+", candidate):
                    break
                if not lines[look].startswith("#") and (len(candidate) > 60 or candidate.endswith(".")):
                    break
                titles.append(candidate)
                look += 1
            out.append("# Appendix: " + " ".join(titles))
            i = look
            continue
        numbered = re.match(r"^#{1,3}\s+(\d+(?:\.\d+){1,2})\.?\s*(.+)$", line)
        if numbered and numbered.group(2).strip():
            number, title = numbered.group(1), numbered.group(2).strip()
            level = 2 if number.count(".") == 1 else 3
            out.append("#" * level + f" {number} {title}")
            i += 1
            continue
        if line.startswith("#"):
            stripped = re.sub(r"^#{1,6}\s+", "", line).strip()
            if re.match(r"^Summary\b", stripped, re.IGNORECASE):
                out.append("## Summary")
            elif stripped:
                out.append(stripped)
            i += 1
            continue
        out.append(line)
        i += 1
    return out


STEPS = {
    "causal-inference-in-python": [("demote_h1", {})],
    "domain-driven-design-distilled": [("unhtml", {}), ("clean_pdf_noise", {}), ("drop_heading_echoes", {})],
    "evals-for-ai-engineers": [("demote_h1", {})],
    "fluent-python-2e": [("fence_code", {"min_lines": 2})],
    "high-performance-python": [("clean_pdf_noise", {}), ("drop_heading_echoes", {}), ("fence_code", {"min_lines": 2})],
    "hypermodern-python-tooling": [("demote_h1", {})],
    "machine-learning-with-python-cookbook-2e": [("join_wrapped_headings", {}), ("clean_pdf_noise", {}), ("fence_code", {"min_lines": 2})],
    "powerful-python": [("clean_pdf_noise", {}), ("drop_heading_echoes", {}), ("fence_code", {"min_lines": 2})],
    "python-data-science-handbook-2e": [("clean_pdf_noise", {}), ("drop_heading_echoes", {}), ("fence_code", {"min_lines": 2})],
    "python-polars": [("demote_h1", {})],
    "software-requirements-essentials": [("clean_pdf_noise", {})],
    "specification-by-example": [("clean_controls", {})],
    "test-driven-development-with-python": [("join_wrapped_headings", {}), ("clean_pdf_noise", {}), ("drop_heading_echoes", {}), ("fence_code", {"min_lines": 2})],
    "working-effectively-with-legacy-code": [("unlig", {}), ("clean_pdf_noise", {}), ("drop_heading_echoes", {}), ("fence_code", {"min_lines": 2})],
    "writing-great-specifications": [("clean_controls", {}), ("wgs_headings", {}), ("fence_gherkin", {}), ("fence_code", {"min_lines": 2})],
}

FUNCS = {"unlig": unlig, "unhtml": unhtml, "clean_controls": clean_controls,
         "demote_h1": demote_h1, "join_wrapped_headings": join_wrapped_headings,
         "clean_pdf_noise": clean_pdf_noise, "drop_heading_echoes": drop_heading_echoes,
         "fence_gherkin": fence_gherkin,
         "fence_code": fence_code, "wgs_headings": wgs_headings}


def main() -> int:
    for slug in sys.argv[1:]:
        path = MD / f"{slug}.md"
        lines = path.read_text(encoding="utf-8").split("\n")
        lines = apply_cuts(lines, slug)
        for name, options in STEPS.get(slug, []):
            if name in ("unlig", "unhtml", "clean_controls"):
                lines = FUNCS[name]("\n".join(lines)).split("\n")
                continue
            result = FUNCS[name](lines, **options)
            if isinstance(result, str):
                lines = result.split("\n")
            else:
                lines = result
        path.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
        print(f"{slug}: {len(lines)} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
