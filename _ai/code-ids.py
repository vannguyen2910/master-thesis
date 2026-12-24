#!/usr/bin/env python3
"""Audit every code ID in the project (read-only). Usage: python3 _ai/code-ids.py [--selftest]"""
import re, sys, tempfile
from pathlib import Path

import collections as C
from dataclasses import dataclass

SKIP = ("_personal/", "work/sources/_raw-private/", "work/literature/notes/", ".obsidian/", ".claude/",
        ".superpowers/", "_ai/plans/", "node_modules/")
CODE = re.compile(r"(?<![\w/#.\-%])(RQ\d+|T\d\.\d+|[OHMDEFAP]\d+)(?![\w\-]|\.\w)")
LINKS = re.compile(r"\[\[.*?\]\]|\[[^\]]*\]\([^)]*\)")
INLINE = re.compile(r"`[^`]*`")
ITEMS = {"O": ("opportunity", "opportunities"), "H": ("hypothesis", "hypotheses"), "M": ("metric", "metrics"),
         "D": ("decision", "decisions"), "E": ("evidence", "evidence"), "F": ("insight", "findings")}
# family -> (defined in, linked by the hub). Item codes and principles are linked; the rest are plain text.
FAMILIES = {"exposé question": ("work/research-questions.md", False), "theme question": ("work/research-questions.md", False),
            "assumption": ("work/assumptions-map.md", False), "principle": ("standards/principle-checks.md", True),
            "participant": (None, False), "solution": (None, False)}
FAMILIES.update({v[0]: ("insights/%s/" % v[1], True) for v in ITEMS.values()})


@dataclass
class Use:
    code: str
    family: str
    file: str
    line: int
    in_link: bool
    in_code: bool


def classify(code, line, path):
    if code.startswith("RQ"):
        return "exposé question"
    if code[0] == "T":
        return "theme question"
    if code[0] in ITEMS:
        return ITEMS[code[0]][0]
    if re.search(r"solution codes?|`solutions`|mã giải pháp", line, re.I):
        return "solution"
    if code[0] == "P" and (re.match(r"P0\d", code) or "interview" in path):
        return "participant"
    return "assumption" if code[0] == "A" else "principle"


def files(root):
    for f in sorted(Path(root).rglob("*.md")):
        rel = f.relative_to(root).as_posix()
        if not rel.startswith(SKIP) and not any(rel.startswith(x) for x in SKIP):
            yield f, rel


def scan(root):
    out = []
    for f, rel in files(root):
        fence = False
        for n, line in enumerate(f.read_text(encoding="utf-8", errors="ignore").split("\n"), 1):
            if line.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            spans = [m.span() for m in LINKS.finditer(line)]
            codes = [m.span() for m in INLINE.finditer(line)]
            for m in CODE.finditer(line):
                a = m.start()
                out.append(Use(m.group(1), classify(m.group(1), line, rel), rel, n,
                               any(x <= a < y for x, y in spans), any(x <= a < y for x, y in codes)))
    return out


def first_cells(path):
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="ignore").split("\n"):
            if line.startswith("|"):
                yield re.sub(r"[*\[\]]", "", line.split("|")[1]).strip()


def defined(root):
    root, out = Path(root), {}
    for fam, (where, _) in FAMILIES.items():
        if where and where.endswith(".md"):
            out[fam] = {c for c in first_cells(root / where) if CODE.fullmatch(c)}
        elif where:
            out[fam] = {f.stem for f in (root / where).glob("*.md") if not f.name.startswith("_") and f.stem != "README"}
    return out


def definitions(root):
    """code -> (family, file, text) from the table rows that define questions and assumptions."""
    out = {}
    for fam in ("exposé question", "theme question", "assumption"):
        where = FAMILIES[fam][0]
        for line in (Path(root) / where).read_text(encoding="utf-8", errors="ignore").split("\n") if (Path(root) / where).is_file() else []:
            cells = [re.sub(r"[*\[\]]", "", c).strip() for c in line.strip().strip("|").split("|")]
            if line.startswith("|") and CODE.fullmatch(cells[0]) and classify(cells[0], "", where) == fam:
                text = cells[1] if fam == "assumption" else (cells[2] if len(cells) > 2 else "")
                if text and cells[0] not in out:
                    out[cells[0]] = (fam, where, re.sub(r"\(\S+?\.md\)", "", text))
    return out


def audit(root):
    uses = [u for u in scan(root) if not u.in_code]
    defs = defined(root)
    counts = {fam: (sum(u.family == fam for u in uses), len({u.code for u in uses if u.family == fam}))
              for fam in FAMILIES}
    meanings = C.defaultdict(set)
    for u in uses:
        meanings[u.code].add(u.family)
    ambiguous = sorted((c, m) for c, m in meanings.items() if len(m) > 1)
    dangling = []
    for code in sorted({u.code for u in uses if u.family in defs and u.code not in defs[u.family]}):
        where = sorted({u.file for u in uses if u.code == code and u.family in defs})
        example = lambda w: "_templates/" in w or w.endswith("README.md") or w.startswith("_ai/")  # how-to text, not references
        dangling.append((code, "template-only" if all(example(w) for w in where) else where))
    unlinked = {fam: (sum(not u.in_link for u in uses if u.family == fam) / counts[fam][0]) if counts[fam][0] else 0
                for fam in FAMILIES}
    return {"counts": counts, "ambiguous": ambiguous, "dangling": dangling, "unlinked_share": unlinked,
            "defined": {k: len(v) for k, v in defs.items()}}


def report(root):
    r = audit(root)
    L = ["| Family | Mentions | Distinct | Defined | Plain text | Linked by hub |", "|---|---|---|---|---|---|"]
    for fam, (n, k) in r["counts"].items():
        L.append("| %s | %d | %d | %s | %.0f%% | %s |" % (fam, n, k, r["defined"].get(fam, "n/a"),
                                                         100 * r["unlinked_share"][fam], "yes" if FAMILIES[fam][1] else "no"))
    L += ["", "**Ambiguous (one code, several meanings):** " + (", ".join("%s (%s)" % (c, " / ".join(sorted(m))) for c, m in r["ambiguous"]) or "none")]
    L += ["", "**Used but not defined:**"] + ["- %s: %s" % (c, w if isinstance(w, str) else ", ".join(w[:4]) + (" ..." if len(w) > 4 else "")) for c, w in r["dangling"]]
    return "\n".join(L)


LEGEND = [  # family, looks like, means, example. Participant codes use I, so P stays free for principles.
    ("exposé question", "`RQ<n>`", "Sub-question taken from the thesis exposé", "RQ1"),
    ("theme question", "`T<theme>.<n>`", "Question inside one of the seven research themes", "T2.1"),
    ("assumption", "`A<n>`", "Belief to test, scored in the assumptions map", "A12"),
    ("principle", "`P<n>`", "Design principle used in principle checks", "P3"),
    ("opportunity", "`O<n>`", "User need, one file per item", "O1"),
    ("hypothesis", "`H<n>`", "Testable statement about an assumption", "H1"),
    ("metric", "`M<n>`", "How a result is measured", "M1"),
    ("decision", "`D<n>`", "Design decision with its reason", "D1"),
    ("evidence", "`E<n>`", "Source document that insights come from", "E1"),
    ("insight", "`F<n>`", "What people do or struggle with, found in evidence, with severity", "F1"),
    ("participant", "`I0<n>`", "Interview participant (no transcript yet)", "I01"),
]


def legend(root):
    """Markdown table of every code family and where it is defined."""
    L = ["| Family | Looks like | Means | Defined in | Example |", "|---|---|---|---|---|"]
    for fam, look, means, ex in LEGEND:
        where = FAMILIES.get(fam, (None,))[0] or "interview plan"
        if where.startswith("insights/"):  # an item type shows a real example, or none yet
            found = sorted((Path(root) / where).glob("*.md"), key=lambda f: (len(f.stem), f.stem))
            ex = found[0].stem if found else "none yet"
        L.append("| %s | %s | %s | `%s` | %s |" % (fam, look, means, where, ex))
    return "\n".join(L)


def write_legend(root):
    """Replace the generated block in standards/code-ids.md with the current legend."""
    f = Path(root) / "standards" / "code-ids.md"
    s = f.read_text(encoding="utf-8")
    a, b = "<!-- generated:code-ids -->", "<!-- /generated:code-ids -->"
    i, j = s.index(a) + len(a), s.index(b)
    f.write_text(s[:i] + "\n" + legend(root) + "\n" + s[j:], encoding="utf-8")
    print("legend written to", f)


def selftest():
    d = Path(tempfile.mkdtemp())
    def w(p, t):
        (d / p).parent.mkdir(parents=True, exist_ok=True); (d / p).write_text(t, encoding="utf-8")
    w("work/assumptions-map.md", "| # | Assumption |\n|---|---|\n| A1 | x |\n| A10 | y |\n")
    w("standards/principle-checks.md", "| ID | Principle |\n|---|---|\n| P1 | Visibility |\n")
    w("work/interviews/plan.md", "Participant P1 and P02 said.\n")
    w("work/notes.md", "A1 and A10 and RQ1 and T1.1. See E1.md. url/it%E2%80%99s-x\n```\nD9\n```\n[T2.1](x.md) and `H1` and P1 here.\n")
    w("work/_templates/t.md", "Solution code A1 here and O9.\n")
    w("_personal/secret.md", "A1 A1 A1\n")
    w("insights/hypotheses/H1.md", "---\ntype: hypothesis\n---\n")
    uses = scan(d)
    m = [(u.code, u.family) for u in uses if u.file.endswith("notes.md") and not u.in_code]
    assert ("A1", "assumption") in m and ("A10", "assumption") in m, m        # A1 is not read inside A10
    assert not any(c == "E2" for c, _ in m), m                                 # percent-encoded character in a URL
    assert not any(c == "E1" for c, _ in m) and not any(c == "D9" for c, _ in m)  # file name, code fence
    assert [u.in_link for u in uses if u.code == "T2.1"] == [True]
    assert not any("_personal" in u.file for u in uses)
    assert not any(u.code == "H1" and not u.in_code for u in uses if u.file.endswith("notes.md"))  # inline code
    r = audit(d)
    amb = dict(r["ambiguous"])
    assert amb["P1"] == {"principle", "participant"}, amb
    assert amb["A1"] == {"assumption", "solution"}, amb
    assert "RQ1" in dict(r["dangling"]) and "O9" in dict(r["dangling"]), r["dangling"]
    assert "A1" not in dict(r["dangling"]) and "H1" not in dict(r["dangling"])
    assert dict(r["dangling"])["O9"] == "template-only"
    assert r["counts"]["assumption"][0] >= 3
    lg = legend(d)
    assert lg.startswith("| Family | Looks like |") and "| assumption | `A<n>` |" in lg and "work/assumptions-map.md" in lg, lg
    assert "participant" in lg and "`I<n>`" not in lg.split("participant")[0]
    t = d / "standards/code-ids.md"; t.write_text("x\n<!-- generated:code-ids -->\nold\n<!-- /generated:code-ids -->\ny\n")
    write_legend(d); out = t.read_text()
    assert out.startswith("x\n") and out.endswith("y\n") and "old" not in out and "| Family |" in out
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--legend" in sys.argv:
        write_legend(Path(__file__).resolve().parent.parent)
    else:
        print(report(Path(__file__).resolve().parent.parent))
