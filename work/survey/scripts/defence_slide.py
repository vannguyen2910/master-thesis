#!/usr/bin/env python3
"""Build the one-page defence slide (16:9 SVG) from the survey data.

    python3 work/survey/scripts/defence_slide.py          # write defence-slide.svg
    python3 work/survey/scripts/defence_slide.py --check  # exit 1 if the file no longer matches the data
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as A
S = A.S
OUT = "work/survey/assets/defence-slide.svg"
INK, MUTED, KEY, GREY, TINT = "#1c252e", "#4f5b66", "#007867", "#8a96a3", "#eaf5f2"
W, X0, GAP = 466, 60, 41


def text(x, y, s, size, fill=INK, bold=False, anchor="start"):
    return '<text x="%g" y="%g" font-size="%g" fill="%s"%s text-anchor="%s">%s</text>' % (
        x, y, size, fill, ' font-weight="700"' if bold else "", anchor, html.escape(s))


def column(i, label, share, claim, sub, bars, key, action):
    """One column: big share, the claim in two lines, bars (label, count, n), then the design consequence."""
    x = X0 + i * (W + GAP)
    o = [text(x, 208, label, 24, KEY, True), text(x - 4, 318, share, 112, INK, True)]
    o += [text(x, 362 + 32 * k, l, 25, INK) for k, l in enumerate(claim)]
    o.append(text(x, 450, sub, 20, MUTED))
    for k, (lab, c, n) in enumerate(bars):
        y, on = 474 + 62 * k, lab in key
        o.append(text(x, y + 20, lab, 21, INK if on else MUTED, on))
        o.append(text(x + W, y + 20, "%d of %d" % (c, n), 21, INK if on else MUTED, on, "end"))
        o.append('<rect x="%g" y="%g" width="%g" height="14" rx="4" fill="#e6eaed"/>' % (x, y + 30, W))
        o.append('<rect x="%g" y="%g" width="%.1f" height="14" rx="4" fill="%s"/>' % (x, y + 30, W * c / n, KEY if on else GREY))
    o.append('<rect x="%g" y="684" width="%g" height="112" rx="10" fill="%s"/>' % (x, W, TINT))
    o.append(text(x + 22, 718, "So the design should", 20, KEY, True))
    o += [text(x + 22, 748 + 30 * k, l, 24, INK, True) for k, l in enumerate(action)]
    return "\n".join(o)


def svg(rows):
    t = S.tables(rows)
    n13, d13 = t["Q13"][0], dict(t["Q13"][1])
    n26, d26 = t["Q26"][0], dict(t["Q26"][1])
    N, vn = len(rows), sum(r["Q1"] == "Vietnam" for r in rows)
    style = sum(r["Q22_3"][:1] in ("4", "5") for r in rows)
    q = d13["I am not sure about the quality of mentors"]
    free = d26["Only if there were no free option"]
    sign = lambda i: A.trust_share(rows, i, "all", lambda r: "all")
    pct = lambda a, b: "%.0f%%" % (100 * a / b)
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="Helvetica Neue, Helvetica, Arial, sans-serif" role="img" aria-label="Survey summary: %d of %d doubt mentor quality; %d of %d rate teaching style 4 or 5; %d of %d would pay only without a free option">' % (q, n13, style, N, free, n26),
        '<rect width="1600" height="900" fill="#fff"/>',
        text(X0, 88, "Mentees doubt mentor quality, and want to see proof", 50, INK, True),
        text(X0, 134, "Mentee survey, %d usable responses, %d from Vietnam" % (N, vn), 26, MUTED),
        '<line x1="60" y1="164" x2="1540" y2="164" stroke="#c4cdd5"/>',
        column(0, "The problem", pct(q, n13), ["are not sure about the quality", "of mentors"],
               "What makes finding a mentor hard",
               [("Quality of mentors", q, n13), ("Price", d13["Price"], n13), ("Where to look", d13["I do not know where to look"], n13)],
               ("Quality of mentors",), ["let people judge quality", "before they pay"]),
        column(1, "What they look for", pct(style, N), ["rate teaching style as important", "when choosing a mentor"],
               "What builds trust without a qualification",
               [("Verified identity", *sign(4)), ("Reviews", *sign(2)), ("Work examples", *sign(3))],
               ("Verified identity", "Reviews", "Work examples"), ["show how a mentor teaches,", "with proof up front"]),
        column(2, "Paying", pct(free, n26), ["would pay only if there were", "no free option"],
               "Would you pay for a mentor?",
               [("Yes", d26["Yes"], n26), ("Only if nothing is free", free, n26), ("No", d26["No, I would not pay"], n26)],
               ("Only if nothing is free",), ["test the price against", "a free option"]),
        text(X0, 838, "Convenience sample, not representative of all mentees. Answers are what people say, not what they do.", 20, MUTED),
        text(X0, 866, "Online survey, 13 November to 21 December 2026. Difficulties: people who had or looked for a mentor. Important, trust: rated 4 or 5 of 5.", 20, MUTED),
        "</svg>"]) + "\n"


if __name__ == "__main__":
    new = svg(S.load())
    if "--check" in sys.argv:
        ok = os.path.exists(OUT) and open(OUT, encoding="utf-8").read() == new
        print("slide ok" if ok else "SLIDE OUT OF DATE: run defence_slide.py and export again")
        sys.exit(not ok)
    open(OUT, "w", encoding="utf-8").write(new)
