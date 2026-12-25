#!/usr/bin/env python3
"""Draw the survey report's charts and infographics from the data, one form per kind of question.

    python3 work/survey/scripts/charts.py          # write work/survey/assets/chart-*.svg
    python3 work/survey/scripts/charts.py --check  # exit 1 if a file no longer matches the data

Green marks the point of the figure and grey is context. Every figure prints its counts, so colour is never
the only cue. Titles are neutral: the takeaway is the caption in the report.
"""
import collections as C, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as A
S = A.S
OUT = "work/survey/assets/"
W = 760
INK, MUTED, KEY, MID, SOFT, TINT = "#1c252e", "#4b5762", "#007867", "#5fa89b", "#b9dcd5", "#eaf5f2"
GREY, PALE, LINE, WARM, WARMSOFT = "#8a96a3", "#e3e8ec", "#c4cdd5", "#b5561c", "#ecc3a8"
CHOICE = ("Same job or field", "Years of experience", "Teaching or coaching style", "Similar background",
          "Reviews from other people", "A free trial session", "The price")  # Q22, in questionnaire order
STAGES = ("Finding a mentor", "Making first contact", "The first session", "Carrying on after that")  # Q18
YES, ONLY, NO = "Yes", "Only if there were no free option", "No, I would not pay"  # Q26
SAME, LESS, NONE = "I would pay the same", "I would pay less", "I would not pay"  # Q28


# ---- drawing helpers
def text(x, y, s, size=15, fill=INK, bold=False, anchor="start"):
    return '<text x="%.1f" y="%.1f" font-size="%g" fill="%s"%s text-anchor="%s">%s</text>' % (
        x, y, size, fill, ' font-weight="700"' if bold else "", anchor, html.escape(str(s)))


def rect(x, y, w, h, fill, r=0):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%g" fill="%s"/>' % (x, y, max(w, 0), h, r, fill)


def line(x1, y1, x2, y2, stroke=LINE, width=1):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%g"/>' % (x1, y1, x2, y2, stroke, width)


def dot(x, y, r, fill):
    return '<circle cx="%.1f" cy="%.1f" r="%g" fill="%s" stroke="#fff" stroke-width="2"/>' % (x, y, r, fill)


def person(x, y, fill, k=1.0):
    """A person about 12 wide and 24 high at k = 1; x, y is the top left corner."""
    return '<g transform="translate(%.1f %.1f) scale(%g)" fill="%s"><circle cx="6" cy="4.5" r="4.5"/><path d="M0 24 v-7 a6 6 0 0 1 12 0 v7 z"/></g>' % (x, y, k, fill)


def pct(a, b):
    return "%.0f%%" % (100 * a / b)


def frame(title, sub, height, alt, body):
    return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="%s">' % (
        W, height, html.escape(title + ". " + alt)), rect(0, 0, W, height, "#fff"),
        text(12, 26, title, 19, INK, True), text(12, 50, sub, 14.5, MUTED), *body, "</svg>"]) + "\n"


def listed(items, n=None):
    return "; ".join("%s %d of %d" % (a, k, n or m) for a, k, m in items) + "."


# ---- one function per figure
def glance(cells, n, vietnam):
    """Infographic: four shares, each as ten people."""
    o = []
    for i, (big, l1, l2, a, b) in enumerate(cells):
        x, y = 12 + (i % 2) * 374, 72 + (i // 2) * 164
        o += [rect(x, y, 362, 150, TINT, 10), text(x + 18, y + 58, big, 46, INK, True)]
        full = 10.0 * a / b
        for k in range(10):
            px, py = x + 132 + k * 21.5, y + 24
            o.append(person(px, py, "#c3ced4", 1.4))
            if full > k:  # the last person is filled in part
                cid = "g%d-%d" % (i, k)
                o.append('<clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" height="40"/></clipPath><g clip-path="url(#%s)">%s</g>' % (
                    cid, px, py, 16.8 * min(1, full - k), cid, person(px, py, KEY, 1.4)))
        o += [text(x + 18, y + 90, l1, 16, INK, True), text(x + 18, y + 110, l2, 16, INK, True), text(x + 18, y + 134, "%d of %d" % (a, b), 14.5, MUTED)]
    return frame("The survey at a glance", "%d mentees, %d of them in Vietnam. Each row of ten people stands for 100 percent of those asked." % (n, vietnam), 392,
                 listed([(l1 + " " + l2, a, b) for _, l1, l2, a, b in cells]), o)


def people_rows(title, sub, items, key):
    """Pictogram: one person drawn per respondent."""
    o, y = [], 70
    for lab, k, n in items:
        on = lab in key
        o.append(text(262, y + 18, lab, 15, INK if on else MUTED, on, "end"))
        o += [person(274 + j * 11.6, y + 2, KEY if on else GREY, 0.8) for j in range(k)]
        o.append(text(274 + k * 11.6 + 8, y + 18, "%d (%s)" % (k, pct(k, n)), 15, INK if on else MUTED, on))
        y += 36
    return frame(title, sub, y + 4, listed(items), o)


def bars(title, sub, items, key):
    o, y = [line(330, 66, 330, 66 + 36 * len(items))], 70
    for lab, k, n in items:
        on = lab in key
        o += [text(320, y + 17, lab, 15, INK if on else MUTED, on, "end"), rect(331, y + 2, 330 * k / n, 22, KEY if on else GREY, 3),
              text(331 + 330 * k / n + 8, y + 18, "%d (%s)" % (k, pct(k, n)), 15, INK if on else MUTED, on)]
        y += 36
    return frame(title, sub, y + 4, listed(items), o)


def feelings(title, sub, rows_):
    """Diverging bar centred on the neutral answer. rows_: (stage, counts of 1 to 5, n answered)."""
    x0, k, y, o = 384, 3.7, 104, []
    lx = 196
    for lab, c in (("1", WARM), ("2", WARMSOFT), ("3", PALE), ("4", MID), ("5", KEY)):
        o += [rect(lx, 66, 14, 14, c, 2), text(lx + 20, 78, {"1": "1 Very negative", "5": "5 Very positive"}.get(lab, lab), 14, MUTED)]
        lx += 140 if lab == "1" else 44
    for lab, c, n in rows_:
        o.append(text(184, y + 20, lab, 15, INK, True, "end"))
        x = x0 - (c[0] + c[1] + c[2] / 2) * k
        for v, col in zip(c, (WARM, WARMSOFT, PALE, MID, KEY)):
            o.append(rect(x, y, v * k - 2, 28, col))
            x += v * k
        low, high = c[0] + c[1], c[3] + c[4]
        o += [text(x0 - (low + c[2] / 2) * k - 8, y + 20, low, 15, MUTED, False, "end"), text(x + 6, y + 20, "%d (%s)" % (high, pct(high, n)), 15, INK, True)]
        y += 44
    return frame(title, sub, y + 2, "Rated 4 or 5: " + listed([(lab, c[3] + c[4], n) for lab, c, n in rows_]), o)


def lollipops(title, sub, items, key):
    x0, span, y, bottom, o = 262, 410, 84, 78 + 36 * len(items), []
    for v in (0, 25, 50, 75, 100):
        x = x0 + span * v / 100
        o += [line(x, 68, x, bottom, PALE), text(x, bottom + 20, "%d%%" % v, 14, MUTED, False, "middle")]
    for lab, k, n in items:
        on, x = lab in key, x0 + span * k / n
        c = KEY if on else GREY
        o += [text(x0 - 12, y + 5, lab, 15, INK if on else MUTED, on, "end"), line(x0, y, x, y, c, 3), dot(x, y, 9, c),
              text(x + 16, y + 5, "%d (%s)" % (k, pct(k, n)), 15, INK if on else MUTED, on)]
        y += 36
    return frame(title, sub, bottom + 34, listed(items), o)


def profile(title, sub, items, key):
    """Infographic: each trust sign drawn where it could sit on a mentor profile."""
    o, y0, step = [rect(12, 70, 300, 6 * 66 + 12, "#f4f6f8", 14)], 78, 66
    tick = lambda x, y: '<circle cx="%g" cy="%g" r="9" fill="%s"/><path d="M%g %g l3 3.5 l6 -7" stroke="#fff" stroke-width="2.2" fill="none"/>' % (x, y, KEY, x - 4.5, y)
    star = lambda x, y: '<path transform="translate(%g %g)" fill="%s" d="M0 -9 L2.6 -3.2 L8.8 -2.6 L4.1 1.6 L5.5 7.8 L0 4.5 L-5.5 7.8 L-4.1 1.6 L-8.8 -2.6 L-2.6 -3.2 Z"/>' % (x, y, KEY)
    art = {
        "Identity verified": lambda y: [dot(52, y + 32, 23, GREY), '<circle cx="52" cy="%g" r="7" fill="#fff"/><path d="M39 %g a13 11 0 0 1 26 0 z" fill="#fff"/>' % (y + 26, y + 46),
                                        rect(88, y + 20, 110, 10, INK, 5), rect(88, y + 38, 76, 8, LINE, 4), tick(214, y + 25)],
        "Reviews from other learners": lambda y: [star(42 + 22 * i, y + 22) for i in range(5)] + [rect(34, y + 40, 230, 7, LINE, 3), rect(34, y + 52, 160, 7, LINE, 3)],
        "Examples of work or portfolio": lambda y: [rect(34 + 88 * i, y + 10, 78, 46, c, 5) for i, c in enumerate((SOFT, MID, SOFT))],
        "Platform has checked them": lambda y: ['<path d="M50 %g l17 6 v13 c0 11 -8 18 -17 22 c-9 -4 -17 -11 -17 -22 v-13 z" fill="%s"/><path d="M42 %g l6 6 l11 -12" stroke="#fff" stroke-width="3" fill="none"/>' % (y + 12, KEY, y + 32),
                                                rect(84, y + 24, 140, 8, LINE, 4), rect(84, y + 39, 96, 8, LINE, 4)],
        "A trial session": lambda y: [rect(34, y + 13, 250, 40, KEY, 8), text(159, y + 38, "Try a first session", 15, "#fff", True, "middle")],
        "Employer or company shown": lambda y: [rect(34, y + 14, 32, 40, GREY, 3)] + [rect(40 + 12 * (i % 2), y + 20 + 11 * (i // 2), 7, 6, "#fff") for i in range(6)] + [rect(84, y + 24, 150, 8, LINE, 4), rect(84, y + 39, 90, 8, LINE, 4)]}
    for i, (lab, k, n) in enumerate(items):
        y, on = y0 + i * step, lab in key
        if i:
            o.append(line(28, y, 296, y, PALE))
        o += art[lab](y) + [line(312, y + 34, 336, y + 34, LINE, 1.5), text(348, y + 26, lab, 15.5, INK if on else MUTED, on),
              rect(348, y + 36, 300, 12, PALE, 4), rect(348, y + 36, 300 * k / n, 12, KEY if on else GREY, 4), text(664, y + 48, pct(k, n), 21, INK if on else MUTED, True), text(712, y + 48, k, 14.5, MUTED)]
    return frame(title, sub, y0 + 6 * step + 16, listed(items), o)


def split_bar(title, sub, items, key, group, group_label):
    """One whole split into parts, with a bracket over the last two."""
    n, x, o, pos = items[0][2], 12, [], []
    for i, (lines, k, _) in enumerate(items):
        w = 736 * k / n
        fill, ink = ((KEY, "#fff") if i == key else (SOFT, INK) if i in group else (PALE, INK))
        o += [rect(x, 104, w - 2, 74, fill), text(x + 10, 137, pct(k, n), 23, ink, True), text(x + 10, 162, "%d of %d" % (k, n), 14, ink)]
        o += [text(x + 4, 200 + 19 * j, l, 14.5, INK if i == key else MUTED, i == key) for j, l in enumerate(lines)]
        pos.append((x, x + w - 2))
        x += w
    a, b, both = pos[group[0]][0], pos[group[-1]][1], sum(items[g][1] for g in group)
    o += ['<path d="M%.1f 98 v-8 H%.1f v8" fill="none" stroke="%s" stroke-width="1.5"/>' % (a, b, INK),
          text(b, 82, "%s: %d (%s)" % (group_label, both, pct(both, n)), 15, INK, True, "end")]
    return frame(title, sub, 262, listed([(" ".join(l), k, m) for l, k, m in items]) + " %s together %d of %d." % (group_label, both, n), o)


def waffles(title, sub, items):
    """Five small grids of 100 squares, one per answer."""
    o = []
    for i, (lines, k, n) in enumerate(items):
        x, full = 12 + i * 150, round(100 * k / n)
        o += [rect(x + (j % 10) * 13, 72 + (9 - j // 10) * 13, 11, 11, KEY if j < full else PALE, 2) for j in range(100)]
        o += [text(x, 232, pct(k, n), 23, INK, True), text(x + 52, 232, "(%d)" % k, 14.5, MUTED)]
        o += [text(x, 255 + 19 * j, l, 14.5, INK) for j, l in enumerate(lines)]
    return frame(title, sub, 304, listed([(" ".join(l), k, n) for l, k, n in items]), o)


def flow(title, sub, left, right, links, hot, aside):
    """Flow from the first answer to the second. links: (left, right) -> count; hot links are green."""
    k, gap, top, o, front = 2.2, 26, 98, [], []
    lx, rx = 226, 520
    ly, y = {}, top
    for lab, n in left:
        ly[lab] = y
        y += n * k + gap
    ry, y2 = {}, top + 8
    for lab, n in right:
        ry[lab] = y2
        y2 += n * k + gap + 4
    o += [text(lx + 12, 82, "Would you pay?", 14.5, MUTED, False, "end"), text(rx, 82, "And if a free option existed?", 14.5, MUTED)]
    out, into = dict(ly), dict(ry)
    for l, _ in left:
        for r, _ in right:
            c = links.get((l, r), 0)
            if not c:
                continue
            a, b, h, m = out[l], into[r], c * k, (lx + 12 + rx) / 2
            on = (l, r) in hot
            p = '<path d="M%g %.1f C%.1f %.1f %.1f %.1f %g %.1f V%.1f C%.1f %.1f %.1f %.1f %g %.1f Z" fill="%s" stroke="#fff" stroke-width="1.5"/>' % (
                lx + 12, a, m, a, m, b, rx, b, b + h, m, b + h, m, a + h, lx + 12, a + h, SOFT if on else "#e9edf0")
            o.append(p)
            front.append(text(lx + 24, a + h / 2 + 5, c, 14.5, INK if on else MUTED, on))
            out[l] += h
            into[r] += h
    o += front
    for lab, n in left:
        on = any(l == lab for l, _ in hot)
        words = {ONLY: ["Only if there were", "no free option"], NO: ["No"]}.get(lab, [lab])
        o.append(rect(lx, ly[lab], 12, n * k, KEY if on else GREY, 2))
        mid = ly[lab] + n * k / 2 - 9 * (len(words) - 1) - 3
        o += [text(lx - 12, mid + 18 * j, w, 15, INK, on, "end") for j, w in enumerate(words)]
        o.append(text(lx - 12, mid + 18 * len(words), n, 15, MUTED, False, "end"))
    for lab, n in right:
        o += [rect(rx, ry[lab], 12, n * k, GREY, 2), text(rx + 24, ry[lab] + n * k / 2 - 2, lab, 15, INK), text(rx + 24, ry[lab] + n * k / 2 + 17, "%d (%s)" % (n, pct(n, sum(c for _, c in right))), 15, MUTED)]
    last = left[-1]
    o.append(text(lx + 24, ly[last[0]] + last[1] * k / 2 + 5, aside, 14.5, MUTED))
    return frame(title, sub, int(y - gap + 18), listed([(l + ", then " + r, c, sum(v for (a, _), v in links.items() if a == l)) for (l, r), c in sorted(links.items())]), o)


def stacked(title, sub, groups, names):
    """100 percent bars, one per group, the same three answers in the same order."""
    o, lx, y = [], 214, 104
    cols = ((KEY, "#fff"), (SOFT, INK), (PALE, INK))
    for nm, (c, _) in zip(names, cols):
        o += [rect(lx, 66, 14, 14, c, 2), text(lx + 20, 78, nm, 14.5, MUTED)]
        lx += 48 + len(nm) * 6.7
    for lab, counts, n in groups:
        o += [text(202, y + 22, lab, 15, INK, True, "end"), text(202, y + 41, "%d people" % n, 14.5, MUTED, False, "end")]
        x = 214
        for v, (c, ink) in zip(counts, cols):
            w = 534 * v / n
            o.append(rect(x, y, w - 2, 52, c))
            o.append(text(x + w / 2 - 1, y + 32, "%s (%d)" % (pct(v, n), v) if w > 80 else pct(v, n), 15.5 if w > 80 else 14, ink, c == KEY, "middle"))
            x += w
        y += 70
    return frame(title, sub, y, " ".join("%s: %s" % (lab, listed([(nm, v, n) for nm, v in zip(names, c)])) for lab, c, n in groups), o)


def dumbbells(title, sub, items, names):
    """Two groups per row on one scale. items: (label, count1, n1, count2, n2)."""
    x0, span, o, y = 236, 480, [], 128
    bottom = 104 + 54 * len(items)
    o += [dot(x0 + 8, 73, 8, KEY), text(x0 + 24, 78, names[0], 15, INK, True), dot(x0 + 118, 73, 8, GREY), text(x0 + 134, 78, names[1], 15, MUTED)]
    for v in (0, 25, 50, 75, 100):
        x = x0 + span * v / 100
        o += [line(x, 94, x, bottom, PALE), text(x, bottom + 20, "%d%%" % v, 14, MUTED, False, "middle")]
    for lab, a, n, b, m in items:
        xa, xb = x0 + span * a / n, x0 + span * b / m
        o += [text(x0 - 14, y + 5, lab, 15, INK, True, "end"), line(xb, y, xa, y, LINE, 5), dot(xb, y, 9, GREY), dot(xa, y, 9, KEY),
              text(xa + 15, y + 5, "%d of %d" % (a, n), 14.5, INK, True), text(xb - 15, y + 5, "%d of %d" % (b, m), 14.5, MUTED, False, "end")]
        y += 54
    return frame(title, sub, bottom + 34, " ".join("%s: %s %d of %d, %s %d of %d." % (lab, names[0], a, n, names[1], b, m) for lab, a, n, b, m in items), o)


def breakout(title, sub, top, rest, key):
    """One bar for everyone; its last part opens into its reasons."""
    n, x, o = sum(k for _, k in top), 12, []
    for i, (lab, k) in enumerate(top):
        w, last = 736 * k / n, i == len(top) - 1
        o += [rect(x, 70, w - 2, 60, SOFT if last else PALE), text(x + 12, 96, "%d (%s)" % (k, pct(k, n)), 18, INK, True), text(x + 12, 118, lab, 14.5, INK if last else MUTED)]
        x += w
    a, m = 736 - 736 * top[-1][1] / n + 12, top[-1][1]
    o.append('<path d="M%.1f 130 H746 V168 H250 Z" fill="%s"/>' % (a, TINT))
    h = 36 * len(rest) + 34
    o += [rect(250, 168, 496, h, TINT), text(266, 192, "Why these %d ended" % m, 15, INK, True)]
    y = 206
    for lab, k in rest:
        on = lab in key
        o += [text(446, y + 17, lab, 15, INK if on else MUTED, on, "end"), rect(456, y + 1, 220 * k / rest[0][1], 22, KEY if on else GREY, 3),
              text(456 + 220 * k / rest[0][1] + 8, y + 17, k, 15, INK if on else MUTED, on)]
        y += 36
    return frame(title, sub, y + 8, listed([(l, k, n) for l, k in top]) + " Of the %d: " % m + listed([(l, k, m) for l, k in rest]), o)


def charts(rows):
    """file name -> SVG, all counted from the data."""
    t, N = S.tables(rows), len(rows)
    ans = lambda q: [(a, k, t[q][0]) for a, k in t[q][1]]
    num = lambda q: dict(t[q][1])
    high = lambda q: sum(r[q][:1] in ("4", "5") for r in rows)
    rated = lambda q, names: sorted(((nm, high("%s_%d" % (q, i)), N) for i, nm in enumerate(names, 1)), key=lambda b: -b[1])
    n13, n17 = t["Q13"][0], t["Q17"][0]
    q6, q17, q24, q26 = num("Q6"), num("Q17"), num("Q24"), num("Q26")
    had = sum(r["Q10"] in A.HAD for r in rows)
    signs = rated("Q23", A.TRUST)
    stages = [(nm, [sum(r["Q18_%d" % i][:1] == v for r in rows) for v in "12345"], t["Q18_%d" % i][0]) for i, nm in enumerate(STAGES, 1)]
    links = dict(C.Counter((r["Q26"], r["Q28"]) for r in rows if r["Q28"]))
    paid = A.cross(rows, "Q26", A.by_paid)
    yes = []
    for lab, keep in (("Everyone", lambda r: True), ("Has had a paid mentor", lambda r: r["Q10"] in A.PAID),
                      ("Has not had a paid mentor", lambda r: r["Q10"] not in A.PAID), ("Experienced workers", lambda r: r["Q2"].startswith("Experienced"))):
        c = A.cross([r for r in rows if keep(r)], "Q26", A.by_country)
        yes.append((lab, c["Vietnam"][1][YES], c["Vietnam"][0], c["Other countries"][1][YES], c["Other countries"][0]))
    end = lambda s: q17["It ended: " + s]
    reasons = sorted([("Not a good fit", end("it was not a good fit")), ("Lack of time", end("lack of time")), ("Price", end("price")),
                      ("Mentor not available", end("the mentor was not available")), ("Lost touch", end("we lost touch"))], key=lambda b: -b[1])
    doubt = num("Q13")["I am not sure about the quality of mentors"]
    style = high("Q22_3")
    return {
        "chart-glance.svg": glance([(pct(had, N), "have had", "a mentor", had, N), (pct(doubt, n13), "are not sure about", "the quality of mentors", doubt, n13),
                                    (pct(style, N), "rate teaching style as", "important in a mentor", style, N),
                                    (pct(q26[ONLY], N), "would pay only if there", "were no free option", q26[ONLY], N)], N, sum(r["Q1"] == "Vietnam" for r in rows)),
        "chart-found.svg": people_rows("How respondents found their most recent mentor", "Q11. One figure is one person; %d have had a mentor." % t["Q11"][0],
                                       [(a.replace("LinkedIn or another professional network", "LinkedIn or similar network").replace("Social media or an online community group", "Social media or online group"), k, n) for a, k, n in ans("Q11")],
                                       ("A mentoring platform or website",)),
        "chart-difficulties.svg": bars("Difficulties in finding a mentor", "Q13, select all that apply. Percent of the %d who had or looked for a mentor." % n13,
                                       ans("Q13"), ("I am not sure about the quality of mentors", "Price")),
        "chart-feelings.svg": feelings("How people felt at each stage of mentoring", "Q18. Number of people; at right, those who rated the stage 4 or 5 (percent of %d)." % had, stages),
        "chart-choosing.svg": lollipops("What is important when choosing a mentor", "Q22, rated 4 or 5 of 5. Percent of %d." % N, rated("Q22", CHOICE), ("Teaching or coaching style",)),
        "chart-trust.svg": profile("Signs of trust, placed on an example mentor profile", "Q23, rated 4 or 5 of 5. Percent and number of %d. The profile is an illustration." % N,
                                   signs, tuple(b[0] for b in signs[:3])),
        "chart-ways.svg": split_bar("Preferred way to find a mentor on a new service", "Q24, one answer. The whole bar is %d people." % N,
                                    [(["Recommendation from", "someone I know"], q24["Get a recommendation from someone I know"], N), (["A mix of these"], q24["A mix of these"], N),
                                     (["Browse and", "search profiles"], q24["Browse and search profiles myself"], N), (["Questionnaire", "with suggestions"], q24["Answer a short questionnaire and get suggestions"], N),
                                     (["Suggestions", "from AI"], q24["Get suggestions from AI"], N)], 0, (3, 4), "Matching"),
        "chart-format.svg": waffles("Preferred way to learn", "Q6, one answer. Each grid is 100 percent of %d people; one square is 1 percent." % N,
                                    [(["A mix of one-to-", "one and group"], q6["A mix of both"], N), (["It depends on what", "I want to learn"], q6["It depends on what I want to learn"], N),
                                     (["One-to-one", "mentoring"], q6["One-to-one mentoring from an experienced person"], N),
                                     (["A class or course", "for a group"], q6["A class or course for a group, with general knowledge for everyone"], N), (["On my own"], q6["Neither, I prefer to learn on my own"], N)]),
        "chart-paying.svg": flow("Would people pay, and what does a free option change?", "Q26, then Q28. Stated intent, %d people; the second question went to %d." % (N, t["Q28"][0]),
                                 [(a, q26[a]) for a in (YES, ONLY, NO)], [(a, num("Q28")[a]) for a in (SAME, LESS, NONE)], links, {(ONLY, SAME), (ONLY, LESS)}, "Not asked"),
        "chart-paid-before.svg": stacked("Would pay for a mentor, by past experience", "Q26 by Q10. Percent (number) of each group.",
                                         [(g, [c[a] for a in (YES, ONLY, NO)], n) for g, (n, c) in paid.items()], ("Yes", "Only if there were no free option", "No")),
        "chart-vietnam.svg": dumbbells('Share who say "Yes" to paying, Vietnam and elsewhere', "Q26. Percent of each group; small groups, so read the counts too.", yes, ("Vietnam", "Other countries")),
        "chart-ending.svg": breakout("How the most recent mentoring ended", "Q17. %d people who have had a mentor." % n17,
                                     [("Reached my goal", end("I reached my goal")), ("Still going", q17["It is still going"]), ("Ended for another reason", sum(k for _, k in reasons))], reasons, ("Not a good fit",)),
    }


if __name__ == "__main__":
    drawn = charts(S.load())
    if "--check" in sys.argv:
        old = [f for f, svg in drawn.items() if not os.path.exists(OUT + f) or open(OUT + f, encoding="utf-8").read() != svg]
        print("CHARTS OUT OF DATE: " + ", ".join(old) if old else "charts ok")
        sys.exit(bool(old))
    for f, svg in drawn.items():
        open(OUT + f, "w", encoding="utf-8").write(svg)
