#!/usr/bin/env python3
"""Cross-cuts, segments and topline for the mentee survey (reuses summarise.py).

    python3 work/survey/scripts/analyse.py            # cross-cuts and segments as markdown
    python3 work/survey/scripts/analyse.py --tables > work/survey/tables.md   # every question verbatim, all comparisons
    python3 work/survey/scripts/analyse.py --charts   # write the chart-*.svg files
    python3 work/survey/scripts/analyse.py --check    # self-check, exit 1 on failure

House rules (assumed, owner may change): a group with n < MIN_N is not read; a gap under GAP
percentage points is "about as common". No intervals or tests (opt-in sample).
"""
import collections as C, html, os, re, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summarise as S

MIN_N, GAP = 10, 10
TRUST = ("Employer or company shown", "Reviews from other learners", "Examples of work or portfolio",
         "Identity verified", "A trial session", "Platform has checked them")
CHOICE = ("Same job or field", "Years of experience", "Teaching or coaching style", "Similar background",
          "Reviews from other people", "A free trial session", "The price")  # Q22, in questionnaire order
FORMAT = {"A mix of both": "A mix of one-to-one and group", "One-to-one mentoring from an experienced person": "One-to-one mentoring",
          "A class or course for a group, with general knowledge for everyone": "A class or course for a group",
          "Neither, I prefer to learn on my own": "On my own"}  # Q6, shortened for the chart
FIRST = ("Vietnam", "Has had a mentor", "Has had a paid mentor")  # listed first in every table
PAID = ("Yes, a paid mentor", "Yes, both paid and unpaid")
HAD = PAID + ("Yes, an unpaid mentor",)
MULTI = S.OPTS  # Q5, Q12, Q13, Q14


def by_country(r):
    return "Vietnam" if r["Q1"] == "Vietnam" else "Other countries"


def by_experience(r):
    return "Has had a mentor" if r["Q10"] in HAD else "Has not had a mentor"


def by_paid(r):
    return "Has had a paid mentor" if r["Q10"] in PAID else "Has not had a paid mentor"


def by_role(r):
    return r["Q2"] if r["Q2"] in ("Experienced (3 or more years of work)", "Student",
                                  "Early in my career (under 3 years of work)") else "Other roles"


def cross(rows, col, by):
    """group label -> (n answered, Counter of answers). Multi-select columns count each option."""
    out = {}
    for g in sorted({by(r) for r in rows}, key=lambda g: (g not in FIRST, g)):
        vals = [r[col] for r in rows if by(r) == g and r[col] != ""]
        c = C.Counter()
        for v in vals:
            if col in MULTI:
                c.update(S.split_multi(v, MULTI[col])[0])
            else:
                c[v] += 1
        out[g] = (len(vals), c)
    return out


def gap_label(p1, p2):
    """Plain wording for two percentages: never rank a gap under GAP points."""
    d = p1 - p2
    return "about as common" if abs(d) < GAP else ("higher" if d > 0 else "lower")


def trust_share(rows, i, group, by):
    v = [r["Q23_%d" % i][0] for r in rows if by(r) == group and r["Q23_%d" % i]]
    return sum(x in "45" for x in v), len(v)


def gaps(rows):
    """Vietnam vs other countries: only the answers at least GAP points apart, largest first."""
    found = []
    for col in ("Q13", "Q15", "Q24", "Q26", "Q28"):
        res = cross(rows, col, by_country)
        (n1, c1), (n2, c2) = res["Vietnam"], res["Other countries"]
        for a in set(c1) | set(c2):
            found.append((col, a, c1[a], n1, c2[a], n2))
    for i, nm in enumerate(TRUST, 1):
        found.append(("Q23", nm + " (rated 4 or 5)", *trust_share(rows, i, "Vietnam", by_country),
                      *trust_share(rows, i, "Other countries", by_country)))
    out = ["| Question | Answer | Vietnam | Other countries | Gap in points |", "|---|---|---|---|---|"]
    for q, a, x1, n1, x2, n2 in sorted(found, key=lambda f: (-abs(f[2] / f[3] - f[4] / f[5]), f[0], f[1])):
        d = 100 * x1 / n1 - 100 * x2 / n2
        if abs(d) >= GAP:
            out.append("| %s | %s | %d of %d (%.0f%%) | %d of %d (%.0f%%) | %+.0f |" % (
                q, a, x1, n1, 100 * x1 / n1, x2, n2, 100 * x2 / n2, d))
    return "\n".join(out)


def stratified(rows):
    """Would pay = Yes, by country inside each paid-experience group: does the country gap hold?"""
    out = ["| Group | Vietnam, yes | Other countries, yes | Reading |", "|---|---|---|---|"]
    for lab, keep in (("Everyone", lambda r: True),
                      ("Has had a paid mentor", lambda r: r["Q10"] in PAID),
                      ("Has not had a paid mentor", lambda r: r["Q10"] not in PAID),
                      ("Experienced workers", lambda r: r["Q2"].startswith("Experienced"))):
        c = cross([r for r in rows if keep(r)], "Q26", by_country)
        (n1, c1), (n2, c2) = c["Vietnam"], c["Other countries"]
        p1, p2 = 100 * c1["Yes"] / n1, 100 * c2["Yes"] / n2
        g = gap_label(p1, p2)
        fmt = "| **%s** | **%d of %d (%.0f%%)** | **%d of %d (%.0f%%)** | **%s** |" if lab == "Has had a paid mentor" else "| %s | %d of %d (%.0f%%) | %d of %d (%.0f%%) | %s |"
        out.append(fmt % (
            lab, c1["Yes"], n1, p1, c2["Yes"], n2, p2, g if g == "about as common" else "Vietnam " + g))
    return "\n".join(out)


def key_numbers(rows):
    """The figures the report highlights, counted here so check-report.py can compare them with the text."""
    t = S.tables(rows)
    q13, q26 = dict(t["Q13"][1]), dict(t["Q26"][1])
    style = [r["Q22_3"][0] for r in rows if r["Q22_3"]]
    paid = cross(rows, "Q26", by_paid)
    out = ["%d of %d" % (q13["I am not sure about the quality of mentors"], t["Q13"][0]),
           "%d of %d" % (sum(x in "45" for x in style), len(style)),
           "%d of %d" % (q26["Only if there were no free option"], t["Q26"][0])]
    out += ["%d of %d" % (c["Yes"], n) for n, c in paid.values()]
    out += ["%d of %d" % trust_share(rows, i, g, by) for i, g, by in
            ((2, "Has not had a mentor", by_experience), (2, "Has had a mentor", by_experience))]
    for keep in (True, False):  # "pay the same" with a free option, by country, inside paid / not paid
        c = cross([r for r in rows if (r["Q10"] in PAID) == keep], "Q28", by_country)
        out += ["%d of %d" % (c[g][1]["I would pay the same"], c[g][0]) for g in ("Vietnam", "Other countries")]
    return out


def bar_svg(title, sub, bars, key):
    """Static horizontal bar chart: key bars in the accent, the rest grey, every bar labelled count (percent)."""
    left, full, top, step, h = 330, 330, 74, 34, 20
    height = top + step * len(bars) + 8
    alt = title + ". " + "; ".join("%s %d of %d" % b for b in bars) + "."
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="%s">' % (height, html.escape(alt)),
         '<rect width="800" height="%d" fill="#fff"/>' % height,
         '<text x="16" y="28" font-size="18" font-weight="700" fill="#1c252e">%s</text>' % html.escape(title),
         '<text x="16" y="50" font-size="13" fill="#5a6772">%s</text>' % html.escape(sub)]
    for i, (lab, x, n) in enumerate(bars):
        y, w, on = top + i * step, full * x / n, lab in key
        ink = 'font-weight="700" fill="#1c252e"' if on else 'fill="#5a6772"'
        o.append('<text x="%d" y="%d" font-size="13.5" text-anchor="end" %s>%s</text>' % (left - 10, y + 15, ink, html.escape(lab)))
        o.append('<path d="M%d %d h%.1f a4 4 0 0 1 4 4 v%d a4 4 0 0 1 -4 4 h-%.1f z" fill="%s"/>' % (
            left, y, max(w - 4, 0), h - 8, max(w - 4, 0), "#007867" if on else "#8a96a3"))
        o.append('<text x="%.1f" y="%d" font-size="13.5" %s>%d (%.0f%%)</text>' % (left + w + 8, y + 15, ink, x, 100 * x / n))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#c4cdd5"/></svg>' % (left, top - 6, left, height - 10))
    return "\n".join(o) + "\n"


def charts(rows):
    """file name -> SVG. Neutral titles: the takeaway is the caption in the report. All bars share one 0 to 100 percent scale."""
    t = S.tables(rows)

    def answers(q, short=lambda a: a):
        n, counts = t[q]
        return [(short(a), k, n) for a, k in counts]

    rated = lambda q, names: sorted(((nm, sum(r["%s_%d" % (q, i)][:1] in ("4", "5") for r in rows), t["%s_%d" % (q, i)][0])
                                     for i, nm in enumerate(names, 1)), key=lambda b: -b[1])
    signs = rated("Q23", TRUST)
    paid = cross(rows, "Q26", by_paid)
    return {
        "chart-found.svg": bar_svg("How respondents found their most recent mentor",
            "Q11. Percent of the %d who have had a mentor." % t["Q11"][0], answers("Q11"), ("A mentoring platform or website",)),
        "chart-difficulties.svg": bar_svg("Difficulties in finding a mentor",
            "Q13, select all that apply. Percent of the %d who had or looked for a mentor." % t["Q13"][0],
            answers("Q13"), ("I am not sure about the quality of mentors", "Price")),
        "chart-choosing.svg": bar_svg("What is important when choosing a mentor",
            "Q22, rated 4 or 5 of 5. Percent of %d." % len(rows), rated("Q22", CHOICE), ("Teaching or coaching style",)),
        "chart-trust.svg": bar_svg("Signs of trust in a mentor without a teaching qualification",
            "Q23, rated 4 or 5 of 5. Percent of %d." % len(rows), signs, tuple(b[0] for b in signs[:3])),
        "chart-ways.svg": bar_svg("Preferred way to find a mentor on a new service",
            "Q24, one answer. Percent of %d." % t["Q24"][0], answers("Q24"), ("Get a recommendation from someone I know",)),
        "chart-format.svg": bar_svg("Preferred way to learn",
            "Q6, one answer. Percent of %d." % t["Q6"][0], answers("Q6", lambda a: FORMAT.get(a, a)), ()),
        "chart-paying.svg": bar_svg("Would you pay for a mentor?",
            "Q26, stated intent. Percent of %d." % t["Q26"][0], answers("Q26"), ("Only if there were no free option",)),
        "chart-paid-before.svg": bar_svg("Would pay for a mentor, by past experience",
            "Q26 answered \"Yes\", by Q10. Percent of each group.",
            [("%s (n = %d)" % (g, n), c["Yes"], n) for g, (n, c) in paid.items()],
            ("Has had a paid mentor (n = %d)" % paid["Has had a paid mentor"][0],)),
        "chart-ending.svg": bar_svg("How the most recent mentoring ended",
            "Q17. Percent of the %d who have had a mentor." % t["Q17"][0],
            answers("Q17", lambda a: a.replace("It ended: ", "Ended: ")), ("Ended: it was not a good fit",))}


def segments(rows):
    """Rule-based segments: had a mentor (Q10) x would pay (Q26). Returns label -> rows."""
    out = C.OrderedDict()
    for e in ("Has had a mentor", "Has not had a mentor"):
        for p, lab in (("Yes", "would pay"), ("Only if there were no free option", "only if no free option"),
                       ("No, I would not pay", "would not pay")):
            out["%s, %s" % (e, lab)] = [r for r in rows if by_experience(r) == e and r["Q26"] == p]
    return out


def table(rows, col, by, title):
    res = cross(rows, col, by)
    groups = list(res)
    opts = sorted({a for _, c in res.values() for a in c}, key=lambda a: (-sum(c[a] for _, c in res.values()), a))
    out = ["\n**%s**%s\n" % (title, " (percent of respondents, select all that apply)" if col in MULTI else ""),
           "| Answer | " + " | ".join("%s (n = %d)" % (g, res[g][0]) for g in groups) + " |",
           "|---|" + "---|" * len(groups)]
    for a in opts:
        cells = []
        for g in groups:
            n, c = res[g]
            cells.append("n < %d, too small to read" % MIN_N if n < MIN_N else "%d (%.0f%%)" % (c[a], 100 * c[a] / n))
        out.append("| %s | %s |" % (a, " | ".join(cells)))
    return "\n".join(out)


def trust(rows, by, title):
    groups = sorted({by(r) for r in rows}, key=lambda g: (g not in FIRST, g))
    out = ["\n**%s** (share who chose 4 or 5)\n" % title, "| Signal | " + " | ".join(groups) + " |", "|---|" + "---|" * len(groups)]
    for i, nm in enumerate(TRUST, 1):
        cells = []
        for g in groups:
            v = [r["Q23_%d" % i][0] for r in rows if by(r) == g and r["Q23_%d" % i]]
            cells.append("n < %d, too small to read" % MIN_N if len(v) < MIN_N else
                         "%d of %d (%.0f%%)" % (sum(x in "45" for x in v), len(v), 100 * sum(x in "45" for x in v) / len(v)))
        out.append("| %s | %s |" % (nm, " | ".join(cells)))
    return "\n".join(out)


def seg_md(rows):
    out = ["\n**Segments** (had a mentor, Q10, by would pay, Q26; n = %d)\n" % len(rows),
           "| Segment | n | Top difficulty (Q13 or Q14) | Main thing wanted (Q15) | Price for one hour (Q27, unconverted) |", "|---|---|---|---|---|"]
    for lab, g in segments(rows).items():
        if len(g) < MIN_N:
            out.append("| %s | %d | too small to read | | |" % (lab, len(g)))
            continue
        d = C.Counter()
        for r in g:
            for col in ("Q13", "Q14"):
                if r[col]:
                    d.update(S.split_multi(r[col], S.OPTS[col])[0])
        q15 = C.Counter(r["Q15"] for r in g if r["Q15"]).most_common(1)
        pr = S.prices(g)
        out.append("| %s | %d | %s | %s | %s |" % (lab, len(g), "; ".join("%s %d" % x for x in d.most_common(2)),
                   "%s %d" % q15[0] if q15 else "", "; ".join("%s median %g (%d)" % (k, m, n) for k, (n, m) in pr.items() if n >= MIN_N) or "too few to read"))
    return "\n".join(out)


def contrast_md(rows):
    res = cross(rows, "Q26", by_country)
    (g1, (n1, c1)), (g2, (n2, c2)) = list(res.items())
    out = ["\n**Would pay (Q26): %s vs %s**\n" % (g1, g2), "| Answer | %s (n = %d) | %s (n = %d) | Reading |" % (g1, n1, g2, n2), "|---|---|---|---|"]
    for a in ("Yes", "Only if there were no free option", "No, I would not pay"):
        p1, p2 = 100 * c1[a] / n1, 100 * c2[a] / n2
        gl = gap_label(p1, p2)
        out.append("| %s | %d (%.0f%%) | %d (%.0f%%) | %s |" % (a, c1[a], p1, c2[a], p2, gl if gl == "about as common" else "%s %s" % (g1, gl)))
    return "\n".join(out)


def md(rows):
    parts = [contrast_md(rows)]
    for col, t in (("Q28", "If a free option exists (Q28)"), ("Q24", "How to find a mentor (Q24)"),
                   ("Q13", "What makes it hard to find a mentor (Q13)"), ("Q15", "Main thing wanted (Q15)")):
        parts.append(table(rows, col, by_country, t + ": Vietnam vs other countries"))
    for col, t in (("Q26", "Would you pay (Q26)"), ("Q28", "If a free option exists (Q28)")):
        parts.append(table(rows, col, by_paid, t + ": paid mentoring experience"))
        parts.append(table(rows, col, by_role, t + ": who you are (Q2)"))
    parts.append(table(rows, "Q6", by_experience, "Mentor or class (Q6): mentoring experience"))
    parts.append(trust(rows, by_country, "Trust signals (Q23): Vietnam vs other countries"))
    parts.append(trust(rows, by_experience, "Trust signals (Q23): mentoring experience"))
    parts.append(seg_md(rows))
    return "\n".join(parts)


def questions(path="work/survey/questionnaire.md"):
    out = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^\*\*(Q\d+)\.\s*(.*?)\*\*", line)
        if m:
            out.append((m[1], m[2].strip()))
    return out


# item names of the rating questions, in the column order of the export
ITEMS = {"Q18": ("Finding a mentor", "Making first contact", "The first session", "Carrying on after the first few sessions"),
         "Q22": ("Same job or field", "Years of experience", "Teaching or coaching style", "Similar background",
                 "Reviews from other people", "A free trial session", "The price"),
         "Q23": TRUST}


def rating_table(rows, q):
    out = ["| Item | n | 4 or 5 | Median | 1 | 2 | 3 | 4 | 5 |", "|---|---|---|---|---|---|---|---|---|"]
    away = 0
    for i, name in enumerate(ITEMS[q], 1):
        v = [r["%s_%d" % (q, i)] for r in rows if r["%s_%d" % (q, i)]]
        nums = [int(x[0]) for x in v if x[0].isdigit()]
        away += len(v) - len(nums)
        high = sum(x > 3 for x in nums)
        out.append("| %s | %d | %d (%.0f%%) | %g | %s |" % (
            name, len(v), high, 100 * high / len(v), statistics.median(nums), " | ".join(str(nums.count(k)) for k in range(1, 6))))
    if away:
        out.append("\nn includes %d answers \"Did not reach this stage\"; the median leaves them out." % away)
    return "\n".join(out)


def topline(rows):
    t = S.tables(rows)
    out = []
    for q, text in questions():
        out.append("\n**%s. %s**" % (q, text))
        if q in S.FREE or q == "Q27":
            k = sum(1 for r in rows if (r.get(q) or r.get(q + "_1") or "").strip())
            out.append("\nOpen or typed answers: n = %d answered (see the coded answers or Q27 notes)." % k)
            continue
        if q in ITEMS:
            out.append("\n" + rating_table(rows, q))
        elif q in t:
            k, items = t[q]
            out.append("\nn = %d\n\n| Answer | Count | %% of n |\n|---|---|---|" % k)
            out += ["| %s | %d | %.0f%% |" % (a, n, 100 * n / k) for a, n in items]
        else:
            out.append("\nNot in the export: no answers to count.")
    return "\n".join(out)


def tables_file(rows):
    return """---
type: "generic"
title: "9. Mentee survey: full tables"
order: 9
stage: "Discover"
status: "draft"
summary: "Every survey question word for word with its counts, then all group comparisons. Generated from the anonymised file; look here to check a figure in the report."
supports:
  - "[[E1]]"
---
*Discover, step 1.5. Generated by `python3 work/survey/scripts/analyse.py --tables > work/survey/tables.md`; do not edit by hand. Gives the figures behind the [survey report](report.md), which names the questions it serves. n is the number who answered that question; at most 121. Groups under 10 people are not shown. Questions with "Select all that apply" add up to more than 100%.*

## Question by question
""" + topline(rows) + "\n\n## Group comparisons\n" + md(rows) + "\n"


def check():
    rows = S.load()
    assert len(rows) == 121
    for col, by in (("Q26", by_country), ("Q26", by_experience), ("Q28", by_paid), ("Q26", by_role)):
        res = cross(rows, col, by)
        assert sum(n for n, _ in res.values()) == sum(1 for r in rows if r[col]), (col, by.__name__)
        for n, c in res.values():
            assert sum(c.values()) == n
    cc = cross(rows, "Q26", by_country)
    assert cc["Vietnam"][0] == 60 and cc["Other countries"][0] == 61
    assert sum(len(g) for g in segments(rows).values()) == 121
    assert gap_label(45, 40) == "about as common" and gap_label(60, 40) == "higher" and gap_label(20, 40) == "lower"
    assert "too small to read" in table(rows[:9], "Q26", by_country, "t")
    q = questions()
    assert len(q) == 29 and q[0][0] == "Q1" and q[-1][0] == "Q29", len(q)
    tl = topline(rows)
    assert len(re.findall(r"^\*\*Q\d+\. ", tl, re.M)) == len(q)
    blocks = dict(re.findall(r"\*\*(Q\d+)\. [^\n]*\n\n(.*?)(?=\n\n\*\*Q|\Z)", tl, re.S))
    assert len(blocks) == len(q) and all(b.strip() for b in blocks.values()), "a question has no result"
    assert "n = 43 answered" in blocks["Q29"] and "Not in the export" in blocks["Q19"] and "Not in the export" in blocks["Q25"]
    assert "| Teaching or coaching style | 121 | 92 (76%) | 4 | 4 | 3 | 22 | 44 | 48 |" in blocks["Q22"]
    assert "| Price | 47 | 45% |" in blocks["Q13"]
    assert "(2)" not in seg_md(rows)  # no median from a handful of people
    g = gaps(rows)
    assert "| Q26 | Yes | 34 of 60 (57%) | 25 of 61 (41%) | +16 |" in g and "Identity verified" not in g
    assert "| **Has had a paid mentor** | **25 of 40 (62%)** | **15 of 26 (58%)** | **about as common** |" in stratified(rows)
    assert key_numbers(rows) == ["57 of 105", "92 of 121", "49 of 121", "40 of 66", "19 of 55", "22 of 24", "64 of 97",
                                 "19 of 40", "9 of 22", "12 of 18", "4 of 28"], key_numbers(rows)
    c = charts(rows)
    assert [v.count("#007867") for v in c.values()] == [1, 2, 1, 3, 1, 0, 1, 1, 1] and "57 (54%)" in c["chart-difficulties.svg"]
    assert "92 (76%)" in c["chart-choosing.svg"] and "40 (61%)" in c["chart-paid-before.svg"] and "17 (18%)" in c["chart-ending.svg"]
    print("analyse ok")


if __name__ == "__main__":
    if "--check" in sys.argv:
        try:
            check()
        except AssertionError as e:
            print("CHECK FAILED", e)
            sys.exit(1)
    elif "--charts" in sys.argv:
        for name, svg in charts(S.load()).items():
            open("work/survey/assets/" + name, "w", encoding="utf-8").write(svg)
    elif "--tables" in sys.argv:
        sys.stdout.write(tables_file(S.load()))
    else:
        print(md(S.load()))
