#!/usr/bin/env python3
"""Check work/survey/report.md: every % has an n, exclusion counts are stated, no verified/answered claim."""
import re, sys
s = open("work/survey/report.md", encoding="utf-8").read()
body = s.split("---", 2)[2]
lines = body.split("\n")
caption, header, bad = "", "", []
for i, line in enumerate(lines):
    if line.startswith("**Table") or line.startswith("**Q"):
        caption, header = line, ""
    if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
        header = line  # table header row; it must have an n column
        continue
    if "%" not in line or line.startswith(">"):
        continue
    if line.startswith("|"):
        ok = re.search(r"\| n \|", header) or re.search(r"n = \d+", caption)
    else:
        ok = re.search(r"n = \d+|\bof \d+\b", line)
    if not ok:
        bad.append((i + 1, line[:90]))
need = ["About the numbers", "## 9 Conclusion", "From insights to design leads", "Answers to the research questions", "Hypothesis checks",
        "Survey methodology", "Limitations", "Comparing groups", "Segments", "Coded open answers", "Handle with care", "135 responses", "12 stopped early", "S017", "S121", "unweighted", "121"]
missing = [t for t in need if t not in body]
# generated tables must match the script, so the report cannot drift from the data
sys.path.insert(0, "work/survey/scripts")
import analyse
rows = analyse.S.load()
for block in (analyse.gaps(rows), analyse.stratified(rows), analyse.seg_md(rows)):
    missing += [l[:60] for l in block.split("\n") if l.startswith("|") and l not in body]
if open("work/survey/tables.md", encoding="utf-8").read() != analyse.tables_file(rows):
    missing.append("tables.md is out of date: run analyse.py --tables")
# every highlighted number must be the one the script counts
missing += ["key number " + k for k in analyse.key_numbers(rows) if k not in body]
# sections 1 to 8 are findings: each needs a chart with a caption, a quote with its ID, a design lead and a caveat
found = re.findall(r"^## [1-8] .*?(?=^## )", body, re.M | re.S)
if len(found) != 8:
    missing.append("eight finding sections, found %d" % len(found))
for f in found:
    for part, rule in (("chart", r"\]\(assets/chart-"), ("caption", r"^\*\*Figure \d+\. "), ("quote with ID", r"^> \".*\((S\d{3})"),
                       ("design lead", r"^\*\*What it means for the design:\*\*"), ("caveat", r"^\*\*Keep in mind:\*\*")):
        if not re.search(rule, f, re.M):
            missing.append("%s: no %s" % (f.split("\n")[0], part))
# quotes must be verbatim under their ID
said = {r["ResponseId"]: " ".join(" ".join(r[q] for q in ("Q7", "Q21", "Q29")).split()) for r in rows}
for quote, who in re.findall(r'^> "(.*)" \((S\d{3})', body, re.M):
    if " ".join(quote.split()) not in said.get(who, ""):
        missing.append("quote not verbatim: " + who)
import charts
for name, svg in charts.charts(rows).items():
    try:
        ok = open("work/survey/assets/" + name, encoding="utf-8").read() == svg
    except FileNotFoundError:
        ok = False
    if not ok or "](assets/%s)" % name not in body:
        missing.append(name + " missing, out of date or not in the report: run charts.py")
if re.search(r'status:\s*"verified"', s):
    bad.append((0, "status verified"))
if bad or missing:
    print("REPORT CHECK FAILED", bad[:10], missing)
    sys.exit(1)
print("report ok")
