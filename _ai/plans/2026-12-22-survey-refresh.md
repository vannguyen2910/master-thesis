# Survey Refresh (121 usable responses) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Replace the 2026-12-20 survey figures (88 rows, 87 usable) with the 2026-12-22 export everywhere they are used.

**Architecture:** Same pipeline as before: owner anonymises, `summarise.py` counts, the markdown files are updated from its output. No new scripts or files.

**Tech Stack:** Python 3 standard library, markdown, hand-written SVG.

**Spec:** `AGENTS.md`, `work/survey/plan.md`, `work/survey/report-checklist.md`.

## Global Constraints

- The AI tool never reads the raw export. Quotes and figures come only from `work/sources/anonymised/`.
- Quotes verbatim with ID. Anything not in the sources is `unknown`, `assumed` or `inferred`.
- No `status: "verified"`, no `answered` research question, no new items without the owner's approval.
- Do not edit `index.html` by hand.

## Expected numbers (counted from export columns Status, Finished, Agree only)

136 rows = 1 preview + 135 responses. 135 = 12 unfinished + 123 finished. 123 = 2 consent declines + **121 usable**. Latest start date 2026-12-21. The first 88 kept rows have the same start times as S001 to S088, so old IDs stay valid.

## Review Focus

- Old quote IDs now pointing at a different person: first 88 rows must be identical.
- Names, companies or links in the new free text (S089 to S123).
- A second consent decline left in the counts: exclude both from every n.
- A claim that was true at n = 87 but not now (rank order, "most chosen", "29 of 87").
- A new multi-select or country value that the script does not list.

---

### Task 1 (OWNER): anonymise the new export

- [ ] Commit current work first (the repo has uncommitted changes).
- [ ] Move the CSV from Downloads to `work/sources/_raw-private/`.
- [ ] Run (it overwrites the old anonymised file; git keeps the old one):

```bash
python3 work/survey/anonymise.py "work/sources/_raw-private/Thesis - Mentee survey - 2026-11_December 22, 2026_19.42.csv" work/sources/anonymised/survey-mentees-2026-12.csv
```

Expected: `123 responses kept of 136 rows`.

- [ ] Read the new free text (Q7, Q21, Q29, `*_TEXT`, S089 onwards), remove names and companies, then tell the AI "anonymised".

### Task 2: counting script and results page

**Files:** Modify `work/survey/summarise.py`, `work/survey/results.md`

**Interfaces:** Produces `load()` returning usable rows only (consent declines removed), so tables, cuts and extras all use n = 121.

- [ ] Run `git diff --stat` and confirm the first 88 data rows of the CSV are unchanged; stop and report if not.
- [ ] Change the self-check first: `assert len(rows) == 121` and `all(r["Agree"].startswith("I am 18") for r in rows)`; run `python3 work/survey/summarise.py --check`, expected `CHECK FAILED`.
- [ ] Filter declines in `load()`. Recompute the pinned Q1 Vietnam and Q26 totals from the script output, update them, rerun, expected `check ok`.
- [ ] Update `results.md` from `summarise.py` and `summarise.py --cuts`: front matter, Sample, counts, cuts, open answers (add new quotes to themes, keep old ones), data quality notes (both declines, fast clusters), all closed tables.
- [ ] Commit `survey: results for 121 usable responses`.

### Task 3: report

**Files:** Modify `work/survey/report.md`, `work/survey/check-report.py`

- [ ] In `check-report.py` set `need` to the new export row count, `"12 stopped early"`, both declined IDs, `"unweighted"`, `"121"`. Run `python3 work/survey/check-report.py`, expected `REPORT CHECK FAILED`.
- [ ] Update summary, Table 2, sample and result tables, open-answer themes, data quality, limitations (attrition, Vietnam share), dates, and the three "Owner check" figures. Rerun, expected `report ok`.
- [ ] Commit `survey: report for 121 usable responses`.
- [ ] Make the same changes in `master-thesis/work/survey/report.md` (a second clone of the same GitHub repo). Keep the owner's removal of the "AI draft notes" box; do not commit or push there unless asked.

### Task 4: files that cite the old figures

**Files:** Modify
- `work/survey/index.md`
- `insights/evidence/E1.md` (title, `participants`), `insights/findings/F1.md` to `F4.md`
- `work/research-questions.md` ("Evidence so far", "Coverage check"), `work/assumptions-map.md`
- `work/rich-picture/index.md`, `rich-picture.svg`, `work/causal-loop-diagram/index.md`
- `work/monetization-plan/index.md`, `context/challenge-and-context.md`, `context/reframing-the-problem.md`
- `work/research-log.md`: add a new entry, leave old entries as they are

- [ ] Update each figure from `results.md`. Where the conclusion itself changes, list it for the owner instead of rewriting the argument.
- [ ] Run `grep -rnwE "87|88" work context insights --include="*.md" --include="rich-picture.svg" --exclude-dir=sources --exclude-dir=literature`; expected: only old log entries and unrelated statistics.
- [ ] Run `python3 _ai/export-hub.py`, expected exit 0.
- [ ] Commit `survey: refresh cited figures`.

### Task 5 (OWNER): check

- [ ] Recompute the three "Owner check" figures and read the list of changed conclusions.
