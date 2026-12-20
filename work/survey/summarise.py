#!/usr/bin/env python3
"""Count the closed questions of the mentee survey as markdown tables.

    python3 work/survey/summarise.py            # print tables
    python3 work/survey/summarise.py --check    # self-check, exit 1 on failure

Source: work/sources/anonymised/survey-mentees-2026-12.csv. Free text is not counted here.
"""
import csv, collections as C, statistics, sys

SRC = "work/sources/anonymised/survey-mentees-2026-12.csv"
OPTS = {
    "Q5": ["Online courses or videos", "Books or articles", "Practising on my own projects",
           "Learning with friends or a study group", "Asking someone more experienced",
           "A formal class or degree", "AI tools", "Other"],
    "Q12": ["ADPList", "MentorCruise", "Codementor", "Preply", "italki", "Superpeer", "Clarity.fm",
            "LinkedIn", "A university or employer mentoring programme",
            "A Facebook, Zalo, Discord, Reddit or similar community group", "None of these"],
    "Q13": ["I do not know where to look", "I am not sure about the quality of mentors", "Price",
            "Lack of time", "It feels awkward to ask", "Nothing, it is easy", "Other"],
    "Q14": ["I have not needed one", "I do not know where to start", "I am not sure it would help me",
            "Price", "Lack of time", "It feels awkward to ask", "Other"],
}
FREE = {"Q7", "Q21", "Q29", "Q27_1", "Q27_2"}
META = {"StartDate", "EndDate", "Status", "Progress", "Duration (in seconds)", "Finished",
        "RecordedDate", "ResponseId", "DistributionChannel", "UserLanguage", "Agree"}


def load(path=SRC):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def split_multi(cell, options):
    """Split a comma-joined cell: some option names contain commas, so match longest first."""
    found, rest = [], cell
    for o in sorted(options, key=len, reverse=True):
        if o in rest:
            found.append(o)
            rest = rest.replace(o, "", 1)
    leftover = rest.replace(",", "").strip()
    return found, leftover


def rating(v):
    return v.split(" ")[0] if v[:1].isdigit() else v


def tables(rows):
    """question column -> (n answered, list of (answer, count)); multi: counts per option."""
    out = {}
    for col in rows[0]:
        if col in META or col in FREE or col.endswith("_TEXT"):
            continue
        vals = [r[col] for r in rows if r[col] != ""]
        if col in OPTS:
            c = C.Counter()
            for v in vals:
                found, left = split_multi(v, OPTS[col])
                c.update(found)
                if left:
                    c["(unmatched text) " + left] += 1
            out[col] = (len(vals), c.most_common())
        elif col.startswith(("Q18_", "Q22_", "Q23_")):
            out[col] = (len(vals), sorted(C.Counter(rating(v) for v in vals).items()))
        else:
            out[col] = (len(vals), C.Counter(vals).most_common())
    return out


def md(rows):
    n = len(rows)
    lines = []
    for col, (k, items) in tables(rows).items():
        extra = ""
        if col.startswith(("Q18_", "Q22_", "Q23_")):
            nums = [int(r[col][0]) for r in rows if r[col][:1].isdigit()]
            extra = ", median %s" % statistics.median(nums) if nums else ""
        lines.append("\n**%s** (n = %d%s)\n\n| Answer | Count | %% of n |\n|---|---|---|" % (col, k, extra))
        for a, c in items:
            lines.append("| %s | %d | %.0f%% |" % (a, c, 100 * c / k))
    return "\n".join(lines)


def extras(rows):
    d = sorted(((float(r["Duration (in seconds)"]), r["ResponseId"]) for r in rows))
    blank = [r["ResponseId"] for r in rows if r["Q1"] == ""]
    return "Fastest: %s\nSlowest: %s\nBlank Q1: %s" % (
        [(int(s), i) for s, i in d[:5]], [(int(s), i) for s, i in d[-5:]], blank)


def cut(rows, col, label):
    c = C.Counter(r[col] for r in rows if r[col])
    k = sum(c.values())
    return "| %s | %d | %s |" % (label, k, "; ".join("%s %d" % (a, n) for a, n in c.most_common()))


def cuts(rows):
    vn = [r for r in rows if r["Q1"] == "Vietnam"]
    rest = [r for r in rows if r["Q1"] not in ("Vietnam", "")]
    paid = [r for r in rows if r["Q10"] in ("Yes, a paid mentor", "Yes, both paid and unpaid")]
    nopaid = [r for r in rows if r["Q10"] and r not in paid]
    out = []
    for q, name in (("Q26", "Would you pay (Q26)"), ("Q24", "How to find a mentor (Q24)"),
                    ("Q28", "If a free option exists (Q28)")):
        out.append("\n**%s**\n\n| Group | n answered | Answers |\n|---|---|---|" % name)
        out += [cut(vn, q, "Vietnam"), cut(rest, q, "Other countries")]
        if q == "Q26":
            out += [cut(paid, q, "Has had a paid mentor (Q10)"), cut(nopaid, q, "Has not had a paid mentor")]
    out.append("\n**Q23 trust signals, share who chose 4 or 5**\n\n| Signal | n | 4 or 5 |\n|---|---|---|")
    names = ["Employer or company shown", "Reviews from other learners", "Examples of work or portfolio",
             "Identity verified", "A trial session", "Platform has checked them"]
    for i, nm in enumerate(names, 1):
        v = [r["Q23_%d" % i][0] for r in rows if r["Q23_%d" % i]]
        out.append("| %s | %d | %d (%.0f%%) |" % (nm, len(v), sum(x in "45" for x in v), 100 * sum(x in "45" for x in v) / len(v)))
    return "\n".join(out)


def check():
    rows = load()
    assert len(rows) == 88, len(rows)
    t = tables(rows)
    for col, (k, items) in t.items():
        if col not in OPTS:
            assert sum(c for _, c in items) == k, col
    assert dict(t["Q1"][1])["Vietnam"] == 37
    assert dict(t["Q26"][1]) == {"Yes": 42, "Only if there were no free option": 35, "No, I would not pay": 10}
    for col in OPTS:
        assert not [a for a, _ in t[col][1] if a.startswith("(unmatched")], (col, t[col][1])
    print("check ok:", len(t), "closed questions, n =", len(rows))


if __name__ == "__main__":
    if "--check" in sys.argv:
        try:
            check()
        except AssertionError as e:
            print("CHECK FAILED", e)
            sys.exit(1)
    elif "--cuts" in sys.argv:
        print(cuts(load()))
    else:
        r = load()
        print(md(r))
        print("\n" + extras(r))
