#!/usr/bin/env python3
"""Check that the survey figures and ratings in insights/ match the anonymised data.

    python3 work/survey/scripts/check-insights.py    # exit 1 and name the item on a mismatch
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as A
S = A.S
HYPOTHESES = ["H1", "H2", "H3", "H4", "H5", "H6"]  # the owner may change a rating: the file and the report's hypothesis table must agree
TESTS = ["H2", "H5", "H6"]  # H1, H3, H4 were not tested by the survey, so they keep their warning


def figures(rows):
    """item code -> the "X of Y" strings its body must contain."""
    t = S.tables(rows)
    of = lambda q, *answers: ["%d of %d" % (dict(t[q][1])[a], t[q][0]) for a in answers]
    style = "%d of %d" % (sum(r["Q22_3"][:1] in ("4", "5") for r in rows), t["Q22_3"][0])
    signs = ["%d of %d" % A.trust_share(rows, i, "all", lambda r: "all") for i in (4, 2, 3)]
    quality, where, price = of("Q13", "I am not sure about the quality of mentors", "I do not know where to look", "Price")
    fit, gone, goal, going = of("Q17", "It ended: it was not a good fit", "It ended: the mentor was not available",
                                "It ended: I reached my goal", "It is still going")
    other_end = sum(c for a, c in t["Q17"][1] if a.startswith("It ended") and a != "It ended: I reached my goal")
    easy, hard = ["%d of %d" % (sum(dict(t["Q18_1"][1]).get(a, 0) for a in answers), t["Q18_1"][0]) for answers in ("45", "12")]
    yes, only, no = of("Q26", "Yes", "Only if there were no free option", "No, I would not pay")
    same, less, none = of("Q28", "I would pay the same", "I would pay less", "I would not pay")
    cond = [r["Q28"] for r in rows if r["Q26"] == "Only if there were no free option"]
    still = "%d of %d" % (sum(a != "I would not pay" for a in cond), len(cond))
    paid = A.cross(rows, "Q26", A.by_paid)
    return {
        "H2": [quality, where, fit, gone, easy, hard],
        "H3": [fit],
        "H5": [yes, only, no, same, less, none, still],
        "H6": signs,
        "O1": [quality, style] + signs,
        "O2": [where, fit],
        "O3": [price, only, less, still],
        "F5": [style],
        "F6": ["%s of %d" % (fit.split()[0], other_end), goal, going],
        "F7": of("Q6", "A mix of both", "It depends on what I want to learn", "One-to-one mentoring from an experienced person",
                 "Neither, I prefer to learn on my own") + ["%d of %d" % (
                     sum(r["Q6"] in ("A mix of both", "One-to-one mentoring from an experienced person") for r in rows), len(rows))],
        "F8": ["%d of %d" % (paid[g][1]["Yes"] + extra * paid[g][1]["Only if there were no free option"], paid[g][0])
               for extra in (0, 1) for g in ("Has had a paid mentor", "Has not had a paid mentor")],
        "D3": ["%s %d" % (name, dict(t["Q4"][1])[a]) for name, a in (("design", "Design"), ("a language", "A Language"),
               ("development", "Development"), ("IT and software", "IT & Software"))],
        "D4": [only, still],
    }


def item(code):
    found = glob.glob("insights/*/%s.md" % code)
    return open(found[0], encoding="utf-8").read() if found else ""


def problems(rows):
    bad = []
    report = open("work/survey/report.md", encoding="utf-8").read()
    for code, figs in figures(rows).items():
        text = item(code)
        if not text:
            bad.append("%s: file missing" % code)
            continue
        bad += ["%s: missing %s" % (code, f) for f in figs if not re.search(r"\b%s\b" % f, text)]
        if re.search(r"\b(validated|proven|is confirmed)\b", text):
            bad.append("%s: uses a confirming word" % code)
    for code in HYPOTHESES:
        line = re.search(r"\*\*Survey rating:\*\* (.*?) \(", item(code))
        rate = line[1] if line else None
        if not rate:
            bad.append("%s: rating line missing" % code)
        row = re.search(r"^\| \[%s\]\([^)]*\)[^|]*\| ([^|]*) \|" % code, report, re.M)
        if not row or row[1] != rate:
            bad.append("%s: rating is %s, the report says %s" % (code, rate, row[1] if row else "nothing"))
    front = item("E1").split("---")[1]
    tests = re.findall(r"\[\[(H\d+)\]\]", front.split("tests:")[1].split("measures:")[0])
    if tests != TESTS:
        bad.append("E1: tests is %s" % tests)
    return bad


if __name__ == "__main__":
    rows = S.load()
    assert figures(rows) == {
        "H2": ["57 of 105", "31 of 105", "17 of 97", "7 of 97", "55 of 97", "12 of 97"],
        "H3": ["17 of 97"],
        "H5": ["59 of 121", "49 of 121", "13 of 121", "44 of 108", "44 of 108", "20 of 108", "37 of 49"],
        "H6": ["88 of 121", "86 of 121", "82 of 121"],
        "O1": ["57 of 105", "92 of 121", "88 of 121", "86 of 121", "82 of 121"],
        "O2": ["31 of 105", "17 of 97"],
        "O3": ["47 of 105", "49 of 121", "44 of 108", "37 of 49"],
        "F5": ["92 of 121"],
        "F6": ["17 of 45", "32 of 97", "20 of 97"],
        "F7": ["35 of 121", "28 of 121", "26 of 121", "6 of 121", "61 of 121"],
        "F8": ["40 of 66", "19 of 55", "62 of 66", "46 of 55"],
        "D3": ["design 23", "a language 18", "development 10", "IT and software 9"],
        "D4": ["49 of 121", "37 of 49"],
    }, "the data changed: update the items and these figures"
    bad = problems(rows)
    if bad:
        print("INSIGHTS CHECK FAILED")
        print("\n".join("  " + b for b in bad))
        sys.exit(1)
    print("insights ok")
