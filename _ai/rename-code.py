#!/usr/bin/env python3
"""Rename one code ID across the project's Markdown. Dry run unless --apply.

    python3 _ai/rename-code.py P01 I01            # list the files that would change
    python3 _ai/rename-code.py P01 I01 --apply    # write them
    python3 _ai/rename-code.py P01 I01 --skip=context/   # leave a folder alone
"""
import importlib.util, re, sys, tempfile
from pathlib import Path

def _code_ids():
    spec = importlib.util.spec_from_file_location("code_ids", Path(__file__).with_name("code-ids.py"))
    ci = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ci)
    return ci


def rename(root, old, new, apply=False, skip=()):
    """Replace the whole code `old` by `new`; returns [(file, replacements)]. Skips sources, fences, the paths code-ids skips."""
    ci, root = _code_ids(), Path(root)
    pat = lambda c: re.compile(r"(?<![\w/#.\-%%])%s(?![\w\-]|\.\w)" % re.escape(c))
    done, hits = [], []
    for f, rel in ci.files(root):
        if rel.startswith(("work/sources/",) + tuple(skip)):
            continue  # anonymised data and raw data are quoted verbatim
        fence, out, n = False, [], 0
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.lstrip().startswith("```"):
                fence = not fence
            elif not fence:
                if pat(new).search(line):
                    raise ValueError("%s already exists in %s" % (new, rel))
                line, k = pat(old).subn(new, line)
                n += k
            out.append(line)
        if n:
            hits.append((rel, n))
            done.append((f, "\n".join(out)))
    if apply:
        for f, text in done:
            f.write_text(text, encoding="utf-8")
    return hits


def selftest():
    d = Path(tempfile.mkdtemp())
    def w(p, t):
        (d / p).parent.mkdir(parents=True, exist_ok=True); (d / p).write_text(t, encoding="utf-8")
    w("work/interviews/plan.md", "Code P01 and P010 and `P01` and url/P01.\n```\nP01\n```\nP01 again\n")
    w("work/sources/anonymised/t.md", "P01 said\n")
    w("_personal/n.md", "P01\n")
    got = rename(d, "P01", "I01", apply=False)
    assert got == [("work/interviews/plan.md", 3)], got              # P010, URL part and fence untouched; sources skipped
    assert "P01 and P010" in (d / "work/interviews/plan.md").read_text()   # dry run wrote nothing
    w("context/c.md", "P01 here\n")
    assert [r for r, _ in rename(d, "P01", "I01", False, skip=("context/",))] == ["work/interviews/plan.md"]
    assert {r for r, _ in rename(d, "P01", "I01", False)} == {"work/interviews/plan.md", "context/c.md"}
    rename(d, "P01", "I01", apply=True, skip=("context/",))
    t = (d / "work/interviews/plan.md").read_text()
    assert t.startswith("Code I01 and P010 and `I01` and url/P01.") and t.endswith("I01 again\n"), t
    assert (d / "work/sources/anonymised/t.md").read_text() == "P01 said\n"
    try:
        rename(d, "P010", "I01", apply=False)
        raise SystemExit("rename accepted a code that already exists")
    except ValueError:
        pass
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif len(sys.argv) >= 3:
        hits = rename(Path(__file__).resolve().parent.parent, sys.argv[1], sys.argv[2], "--apply" in sys.argv,
                      tuple(a[7:] for a in sys.argv if a.startswith("--skip=")))
        for rel, n in hits:
            print("%s: %d" % (rel, n))
        print("%s %d replacements in %d files" % ("changed" if "--apply" in sys.argv else "would change (dry run)", sum(n for _, n in hits), len(hits)))
