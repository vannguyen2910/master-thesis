#!/usr/bin/env python3
"""Check work/survey/coding.md against the anonymised CSV.

Each question's n equals the answers in the CSV, every answer is coded once in the table,
every count equals the rows carrying that code, and every quote is verbatim under its ID.
"""
import csv, re, sys
SRC = "work/sources/anonymised/survey-mentees-2026-12.csv"
rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8")) if not r["Agree"].startswith("I do not")]
text = open("work/survey/coding.md", encoding="utf-8").read()
bad = []
for q in ("Q7", "Q21", "Q29"):
    ans = {r["ResponseId"]: r[q].strip() for r in rows if r[q].strip()}
    m = re.search(r"### %s\..*?(?=\n### Q|\n## )" % q, text, re.S)
    if not m:
        bad.append("%s section missing" % q)
        continue
    sec = m[0]
    n = int(re.search(r"n = (\d+) answered", sec)[1])
    if n != len(ans):
        bad.append("%s n %d != %d" % (q, n, len(ans)))
    coded = {i: [c.strip() for c in cs.split(",")] for i, cs in re.findall(r"^\| (S\d+) \| ([A-Z, ]+) \|$", sec, re.M)}
    if set(coded) != set(ans):
        bad.append("%s coded IDs differ: %s" % (q, sorted(set(coded) ^ set(ans))[:5]))
    for code, k in re.findall(r"^\| ([A-Z]+) \| [^|]+ \| (\d+) \| \d+% \|$", sec, re.M):
        if int(k) != sum(code in cs for cs in coded.values()):
            bad.append("%s count %s" % (q, code))
    for code, quote, i in re.findall(r'^- ([A-Z]+): > "(.*?)" \((S\d+)\)', sec, re.M):
        if quote not in ans.get(i, "") or code not in coded.get(i, []):
            bad.append("%s quote %s %s" % (q, code, i))
if bad:
    print("CODING CHECK FAILED", bad[:10])
    sys.exit(1)
print("coding ok")
