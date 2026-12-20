#!/usr/bin/env python3
"""Check that the project is English-first, and that a translation kept its structure.

    python3 _ai/check-language.py [paths...]            # list Vietnamese lines outside allowed blocks
    python3 _ai/check-language.py --compare REF [paths] # also compare codes, links, headings, front-matter keys with git REF
    python3 _ai/check-language.py --selftest

Allowed Vietnamese: blocks between <!-- lang:vi --> and <!-- /lang:vi -->, fenced code, and quoted lines that carry a source ID (S012, I01).
"""
import importlib.util, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = ("_personal/", "work/sources/", "work/literature/notes/", ".claude/", ".obsidian/", ".superpowers/", "_ai/plans/", "_ai/__pycache__/", "node_modules/")
VI = re.compile(r"[ăâđêôơưàáạảãèéẹẻẽìíịỉĩòóọỏõùúụủũỳýỵỷỹ]", re.I)
QUOTE_ID = re.compile(r"^\s*>.*\b[SI]\d{2,3}\b|\b[SI]\d{2,3}\b.*[\"“]")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)")


def _code_re():
    spec = importlib.util.spec_from_file_location("code_ids", Path(__file__).with_name("code-ids.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.CODE


def _body_lines(text):
    """Yield (line number, line) for lines that count: outside fences and lang:vi blocks."""
    fence = vi = False
    for n, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif "<!-- lang:vi -->" in line:
            vi = True
        elif "<!-- /lang:vi -->" in line:
            vi = False
        elif not fence and not vi:
            yield n, line


LOAN = {"exposé", "résumé", "café", "naïve", "cliché", "façade"}
WORD = re.compile(r"[^\W\d_]+", re.U)


def is_vietnamese(line):
    """A lowercase word with a diacritic is Vietnamese; capitalised words are names, and a few loan words are English."""
    line = re.sub(r'"[^"]*"|“[^”]*”', "", line)   # a quoted source phrase keeps its language
    if "https://" in line:                        # a bibliography line names Vietnamese journals and titles
        return False
    return any(w[0].islower() and VI.search(w) and w.lower() not in LOAN for w in WORD.findall(line))


def vietnamese_lines(text):
    return [n for n, l in _body_lines(text) if is_vietnamese(l) and not QUOTE_ID.search(l)]


def _front(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    return re.findall(r"^([A-Za-z_]+):", m.group(1), re.M) if m else []


def signature(text):
    body = "\n".join(l for _, l in _body_lines(text))
    return {"codes": sorted(set(_code_re().findall(body))), "links": sorted(LINK.findall(re.sub(r"`[^`]*`", "", body))),
            "headings": [len(m) for m in re.findall(r"^(#+) ", body, re.M)], "keys": sorted(set(_front(text)))}


def compare(old, new):
    a, b, out = signature(old), signature(new), []
    for k in ("codes", "links", "keys"):
        for x in sorted(set(a[k]) ^ set(b[k])):
            out.append("%s %s: %s" % (k, "dropped" if x in a[k] else "added", x))
    if a["headings"] != b["headings"]:
        out.append("headings differ: %s vs %s" % (a["headings"], b["headings"]))
    return out


def files(paths):
    if paths:
        return [g for p in paths for g in (sorted(Path(p).rglob("*.md")) if Path(p).is_dir() else [Path(p)])]
    return sorted(f for f in ROOT.rglob("*.md") if not any(s in f.relative_to(ROOT).as_posix() + "/" for s in SKIP))


def selftest():
    assert vietnamese_lines("Hello\nXin chào các bạn\n") == [2]
    assert vietnamese_lines("<!-- lang:vi -->\nXin chào\n<!-- /lang:vi -->\nOK\n") == []
    assert vietnamese_lines("```\nXin chào\n```\n") == []
    assert vietnamese_lines("Competitors: Trà Đá Mentor and the exposé, résumé.\n") == []   # names and loan words are English prose
    assert vietnamese_lines("Báo cáo test\n") == [1]
    assert vietnamese_lines('The form says "Đăng ký tại đây" on the home page.\n') == []   # quoted source text
    assert vietnamese_lines("Nguyen (2019). *Tạp chí Giáo dục*. https://doi.org/x\n") == []   # bibliography
    assert vietnamese_lines('> "tôi muốn học" (S012)\n') == []
    old = "---\ntitle: x\nstage: y\n---\n# H\nSee RQ1 and [a](a.md).\n"
    assert compare(old, "---\ntitle: x\nstage: y\n---\n# H\nSee RQ1 and [a](a.md) now.\n") == []
    assert any("RQ1" in m for m in compare(old, old.replace("RQ1", "")))
    assert compare("see `![x](a/<tên>.png)`\n", "see `![x](a/<name>.png)`\n") == []   # a link shown as an example in code is text
    assert any("b.md" in m for m in compare(old, old.replace("a.md", "b.md")))
    assert any("stage" in m for m in compare(old, old.replace("stage: y\n", "")))
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        selftest(); sys.exit(0)
    ref = a[a.index("--compare") + 1] if "--compare" in a else None
    paths = [x for x in a if x != "--compare" and x != ref]
    bad = 0
    for f in files(paths):
        rel = f.resolve().relative_to(ROOT).as_posix()
        text = f.read_text(encoding="utf-8")
        if ref:
            old = subprocess.run(["git", "show", "%s:%s" % (ref, rel)], cwd=ROOT, capture_output=True, text=True)
            for m in compare(old.stdout, text) if old.returncode == 0 else []:
                print("%s: %s" % (rel, m)); bad += 1
        else:
            for n in vietnamese_lines(text):
                print("%s:%d" % (rel, n)); bad += 1
    sys.exit(1 if bad else 0)
