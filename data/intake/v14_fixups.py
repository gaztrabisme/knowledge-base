"""v14 intake: structural fixes applied to data/markdown/<slug>.md after ingest.

These books come out of ingest with unusable headings (page bookmarks, drop caps,
running text promoted to headings) or with back matter that ingest did not cut.
Run once on a freshly ingested file:  python data/intake/v14_fixups.py <slug>...
Cuts made with data/intake/v14-cuts.json were applied separately by hand.
"""
import re
import sys
import unicodedata
from pathlib import Path

MD = Path(__file__).resolve().parents[1] / "markdown"
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}


def unlig(t: str) -> str:
    t = re.sub(r"([ﬁﬂﬀﬃﬄ]) (?=[a-z])", r"\1", t)  # "ﬁ nance" -> "ﬁnance"
    for a, b in LIG.items():
        t = t.replace(a, b)
    return t


def strip_heading(l: str) -> str:
    return re.sub(r"^#{1,6}\s+", "", l)


def financial(L):
    out, i, chap = [], 0, 0
    start = None
    while i < len(L):
        l = L[i]
        m = re.match(r"^# (\d+) ([A-Z]\S.*)$", l)
        nxt = L[i + 1] if i + 1 < len(L) else ""
        if m and (re.match(r"^# [A-Z]$", nxt) or re.match(r"^## [a-z]", nxt)) and int(m.group(1)) == chap + 1:
            chap += 1
            title = m.group(2)
            j = i + 1
            if L[j].startswith("## "):
                title += " " + L[j][3:].strip()
                j += 1
            out.append(f"## Chapter {chap}: {title}")
            if re.match(r"^# [A-Z]$", L[j]) and j + 1 < len(L):  # drop cap
                L[j + 1] = L[j][2:] + L[j + 1]
                j += 1
            i = j + 1
            if start is None:
                start = len(out) - 1
            continue
        if l.strip() == "## Glossary of ﬁ nancial terms":
            out.append("## Glossary of financial terms")
        elif l.strip() == "## Index":
            break
        else:
            out.append(strip_heading(l) if l.startswith("#") else l)
        i += 1
    return out[start:]


def techniques(L):
    out = []
    for l in L:
        if re.match(r"^Technique \d+: \S", l) and len(l) < 100:
            out.append("### " + l)
        else:
            out.append(l)
    return out


def dashboard(L):
    start = [i for i, l in enumerate(L) if l.strip() == "# Chapter 1. Clarifying the Vision"][0]
    out = []
    for l in L[start:]:
        m = re.match(r"^# (Chapter \d+\.|\d+\.\d+(?:\.\d+)*\.)\s+(.*)$", l)
        if m and "...." not in l:
            depth = 2 if m.group(1).startswith("Chapter") else min(2 + m.group(1).count(".") - 0, 4)
            if not m.group(1).startswith("Chapter"):
                depth = 1 + len(m.group(1).rstrip(".").split("."))
            out.append("#" * depth + " " + l[2:])
        elif l.startswith("#"):
            out.append(strip_heading(l))
        else:
            out.append(l)
    return out


VPM_CH = {3: "Why Are Project Requirements a Critical Issue?", 8: "Visualizing the Project Environment",
          19: "Modeling the Five Essentials", 37: "Organizational Commitment", 48: "Project Communication",
          69: "Teamwork", 84: "The Project Cycle", 129: "The Ten Management Elements", 137: "Project Requirements",
          167: "Organization Options", 181: "The Project Team", 196: "Project Planning",
          223: "Opportunities and Their Risks", 254: "Project Control", 278: "Project Visibility",
          292: "Project Status", 312: "Corrective Action", 319: "Project Leadership",
          341: "Principles and Tactics for Mastering Complexity", 361: "Integration, Verification, and Validation",
          381: "Improving Project Performance"}
VPM_AP = {401: "Appendix A: Web Site for Forms and Templates", 403: "Appendix B: The Professional and Standards Environment",
          409: "Appendix C: The Role of Unified Modeling Language in Systems Engineering",
          415: "Appendix D: A Summary of the Eight Phase Estimating Process", 421: "Appendix E: Overview of the SEI-CMMI",
          427: "Glossary: One Hundred Commonly Misunderstood Terms"}


def vpm(L):
    heads = {}
    n = 0
    for k, (pg, t) in enumerate(VPM_CH.items(), 1):
        heads[f"# page_z{pg:04d}.pdf"] = f"## Chapter {k}: {t}"
    for pg, t in VPM_AP.items():
        heads[f"# page_z{pg:04d}.pdf"] = f"## {t}"
    heads["# page_r21.pdf"] = "## Introduction: Using Visual Models to Master Complex Systems"
    start = L.index("# page_r21.pdf")
    end = L.index("# page_z0435.pdf")
    out = []
    for l in L[start:end]:
        if l in heads:
            out.append(heads[l])
        elif re.match(r"^# page_\w+\.pdf$", l):
            continue
        else:
            out.append(l)
    return out


FIX = {"guide-to-financial-management": (financial, True), "business-analysis-techniques": (techniques, True),
       "information-dashboard-design": (dashboard, False), "visualizing-project-management": (vpm, False)}

if __name__ == "__main__":
    for slug in sys.argv[1:]:
        fn, lig = FIX[slug]
        p = MD / f"{slug}.md"
        L = p.read_text(encoding="utf-8").split("\n")
        L = fn(L)
        t = "\n".join(L)
        if lig:
            t = unlig(t)
        title = None
        p.write_text(t.rstrip("\n") + "\n", encoding="utf-8")
        print(slug, len(L), "lines")
