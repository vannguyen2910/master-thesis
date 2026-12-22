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
need = ["135 responses", "12 stopped early", "S017", "S121", "unweighted", "121"]
missing = [t for t in need if t not in body]
if re.search(r'status:\s*"verified"', s):
    bad.append((0, "status verified"))
if bad or missing:
    print("REPORT CHECK FAILED", bad[:10], missing)
    sys.exit(1)
print("report ok")
