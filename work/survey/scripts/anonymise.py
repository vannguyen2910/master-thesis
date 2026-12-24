#!/usr/bin/env python3
"""Anonymise a Qualtrics CSV export. The OWNER runs this, not the AI tool.

    python3 work/survey/scripts/anonymise.py "<raw.csv>" work/sources/anonymised/survey-mentees-2026-12.csv

Keeps only finished, non-preview responses. Replaces ResponseId with S001... Drops the
question-text and import-id header rows (questions are in questionnaire.md) and the two
flow-id columns. Does NOT clean free text: cells that look like an email, link, phone number
or @handle are listed so you can edit the output by hand before anyone reads it.
"""
import csv, re, sys

DROP = {"Last Seen Flow Element ID", "Last Seen Question IDs"}
RISK = re.compile(r"[\w.+-]+@[\w-]+\.\w+|https?://|www\.|(?<!\d)\+?\d[\d\s().-]{8,}\d|@\w{3,}")

src, dst = sys.argv[1], sys.argv[2]
with open(src, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f))
head, data = rows[0], rows[3:]  # rows[1] question text, rows[2] import ids
col = {n: i for i, n in enumerate(head)}
keep = [i for i, n in enumerate(head) if n not in DROP]
out = [[head[i] for i in keep]]
for r in data:
    if r[col["Finished"]] != "True" or r[col["Status"]] != "IP Address":
        continue
    r = list(r)
    r[col["ResponseId"]] = "S%03d" % (len(out))
    out.append([r[i] for i in keep])
with open(dst, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(out)
print(len(out) - 1, "responses kept of", len(data), "rows")
for n, row in enumerate(out[1:], 1):
    for h, v in zip(out[0], row):
        if RISK.search(v):
            print("CHECK S%03d column %s: %s" % (n, h, v[:80]))
print("Now read the free-text columns (Q7, Q21, Q29 and every *_TEXT) yourself and remove names or companies.")
