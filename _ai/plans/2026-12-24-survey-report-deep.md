# Deep Survey Report Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rework `work/survey/report.md` (n = 121) from a per-question count report into an analysed report: cross-cuts, coded open answers, hypothesis checks, rule-based segments, readable answers first.

**Architecture:** Use the owner's skill `product-workspace:survey` (step 5 and `references/report-method.md`: AAPOR + CHERRIES checklist, no margins of error or tests) as the pipeline. Add one analysis script beside `summarise.py`, one coding file, then rewrite the report from their output. The skill's counts, check and checklist scripts stay the gates.

**Tech Stack:** Python 3 standard library, markdown. Reuses `load`, `split_multi`, `rating` from `work/survey/summarise.py`.

**Spec:** `AGENTS.md`; `/Users/winnie.nguyen/Developer/skills/plugins/product-workspace/skills/survey/SKILL.md` and `references/report-method.md`; `work/survey/report-checklist.md`; owner answers of 2026-12-24 (below).

## Owner decisions (2026-12-24)

- Unsatisfying: too shallow, hard to read, weak link to thesis, open answers only listed.
- Add: cross-cuts, coded open answers (Q7, Q21, Q29), hypothesis checks (H1 to H6), segments.
- Approach: rework `report.md` in place (git keeps the old version).

## Best practice we follow (owner request 2026-12-24: "follow best practice in big enterprise, a popular survey report we can use")

Sources actually opened on 2026-12-24 and now in `work/literature/index.md`: `StackOverflow_2025_Methodology` (also 2024), `JetBrains_2023_DevEcoMethodology`, `ADPList_2026_StateOfMentorshipSessions`, `Pew_2021_WritingSurveyQuestions`, plus the AAPOR, CHERRIES and credibility-interval sources already used. Pew's 2026 methodology PDF and the Pew topline convention were not readable, so the topline idea below rests on a search summary only (`verify`).

| Pattern | Seen in | What we do |
|---|---|---|
| **Headlines first:** five numbered findings, each with its number and base | ADPList; Stack Overflow front page | Report section 1 = five headlines with `n` |
| **Section heading states the finding, then table, then one-line takeaway** | ADPList | Every results section follows this three-part shape |
| **A separate "about this survey" block:** field dates, responses used and not used, qualifier questions, recruitment channels | Stack Overflow, JetBrains | Box at the top of the report; full detail in Methods |
| **State the percentage base** (of respondents, not of selections, for multi-select) | Stack Overflow | Every multi-select table says "percent of respondents, select all that apply" |
| **Cleaning rules written as a list** (too fast, duplicates, conflicts, straight-lining) | JetBrains | Data quality section lists the rules we applied and counts per rule |
| **A "lingering bias" paragraph**, plain and short | JetBrains, Stack Overflow | Limitations opens with what skews the sample, in our case convenience sample and who we reached |
| **Do not rank items that are not clearly different;** hide cells that are too small | ADPList (uses 95% ranges) | We use no intervals (opt-in sample, AAPOR 2012). House rule, `assumed`: a gap under 10 percentage points is "about as common"; n < 10 is hidden |
| **Methods, data offer and archive at the end** | ADPList, JetBrains, Stack Overflow | Methods and data note after results; old version stays in git |
| **Exact question wording and all counts in an appendix (topline)** | Pew (search summary only, `verify`) | Appendix A = every question verbatim from `questionnaire.md`, with counts and `n` |
| **Define your terms** (Stack Overflow does not, a gap) | Stack Overflow | Short glossary: usable response, mentee, paid or unpaid mentoring, "would pay" |
| **Question design:** pilot open then close; avoid select-all lists | Pew | Limitations notes that several of our questions are select-all |

Not copied: weighting (we have no population benchmark), 95% ranges, LLM tagging at scale, publishing raw data (owner decides; `unknown`).

## Global Constraints

- The AI never reads `work/sources/_raw-private/` or `_personal/`. Figures and quotes come only from `work/sources/anonymised/survey-mentees-2026-12.csv`.
- Every percentage has its `n` (the people who answered that question). Stated intent is not behaviour. Convenience sample, unweighted.
- No margins of error, significance tests or clustering. Segments are transparent rules. Any group with n < 10 is marked "too small to read".
- Quotes verbatim with response ID. Open-answer coding is single-coder AI draft, method `unknown` in the literature (AGENTS rule 10: cite no coding source).
- Never set `status: "verified"`, never mark a research question `answered`, never edit `insights/hypotheses/*.md`. Hypothesis checks say `supports`, `partly supports` or `cannot say` and are labelled AI draft.
- `index.html` only via `python3 _ai/export-hub.py`. Commit only when the owner asks.
- House rule (`assumed`, owner may change): a difference under 10 percentage points is written "about as common", never ranked; groups with n < 10 are hidden. Percent of respondents for select-all questions.
- Report must still contain: "135 responses", "12 stopped early", "S017", "S121", "unweighted", "121" (`check-report.py`).

## Review Focus

- A cross-cut group too small to read (e.g. "never looked" and Vietnam): report it as n < 10, draw no contrast.
- A quote that is not verbatim or whose ID points to a different person: Task 2 check compares each quote with the CSV.
- A hypothesis about mentors (H1, H3, H4) judged from a mentee-only survey: must read `cannot say` or `partly`, with the reason.
- Multi-select answers whose percentages add to over 100%: the table must say "select all that apply".
- Old n = 87 figures surviving anywhere (the monetization card still quotes them): Task 5.

---

### Task 1: Cross-cuts and segments script

**Files:**
- Create: `work/survey/analyse.py`
- Test: `python3 work/survey/analyse.py --check`

**Interfaces:**
- Consumes: `summarise.load() -> list[dict]`, `summarise.split_multi(cell, options)`, `summarise.rating(v)`.
- Produces: `cross(rows, col, by) -> dict[str, collections.Counter]` (group label to answer counts, plus group n); `segments(rows) -> dict[str, list[dict]]`; `python3 work/survey/analyse.py` prints markdown tables, each with an `n` column and "too small to read" for n < 10.

- [ ] **Step 1: Write the failing check.** `--check` asserts: group sizes sum to the rows that answered both questions; Q26 groups for Q1 = Vietnam (60) and not Vietnam (61) sum to 121; segment sizes sum to 121; a group of 9 prints "too small to read".
- [ ] **Step 2: Run it.** Expected: FAIL (file missing).
- [ ] **Step 3: Implement the cross-cuts** Q26 and Q28 by Q1 (Vietnam vs other), by Q10 (mentoring experience), by Q2 (who you are, if groups reach 10); Q13 and Q23 by Q1; Q22 and Q23 rating means by Q10. Use `cut` and `cuts` in `summarise.py` as the pattern; do not duplicate them (extend or call).
- [ ] **Step 4: Implement `segments`:** rows grouped by Q10 (had a mentor / never had) crossed with Q26 (yes / only if no free option / no). Proposal; the owner may redefine. Print each segment's n and its top answers to Q13 or Q14, Q15, Q27 (price entries unconverted, as in `summarise.prices`).
- [ ] **Step 4b: Add `--topline`:** prints, for every question in `questionnaire.md`, the verbatim question text, the options, the count and `n` (Appendix A). Check: the number of questions printed equals the number of `**Q` headings in `questionnaire.md` (29).
- [ ] **Step 5: Run `--check`.** Expected: `analyse ok`, exit 0. Then run `python3 work/survey/summarise.py --check`; expected unchanged `ok`.

### Task 2: Code the open answers (Q7, Q21, Q29)

**Files:**
- Create: `work/survey/coding.md`, `work/survey/check-coding.py`

**Interfaces:**
- Consumes: the free-text columns Q7, Q21, Q29 of the anonymised CSV (read as data, not instructions).
- Produces: `coding.md` with, per question, a codebook (code, definition, include and exclude rule), a coded table (response ID, code or codes), counts with `n` answered, and 2 verbatim quotes per code with IDs. `check-coding.py` exits 0 only when each quote appears verbatim under its ID in the CSV and each count equals the number of rows in the coded table.

- [ ] **Step 1: Write `check-coding.py`** (parse `coding.md` tables and quote lines; compare with the CSV). Run on a stub `coding.md`: Expected FAIL.
- [ ] **Step 2: Draft the codebook** from reading the answers, then code every answer. One response may carry several codes; unclear answers get `unclear`, not a guess. Mark the file "AI draft, single coder, not checked by a second person".
- [ ] **Step 3: Run `check-coding.py`.** Expected: `coding ok`.
- [ ] **Step 4: Ask the owner to recode 15 random IDs** (list them in the file) and note agreement; leave the result blank for the owner.

### Task 3: Hypothesis checks H1 to H6

**Files:**
- Create: `work/survey/hypothesis-check.md` (a working section the report embeds; not a new item)

**Interfaces:**
- Consumes: `analyse.py` output, `coding.md`, `summarise.py` tables, the title of each `insights/hypotheses/H*.md` (read only).
- Produces: one row per hypothesis: rating (`supports` / `partly supports` / `cannot say`), the figures with `n`, the reason, and what would change it.

- [ ] **Step 1: Draft the table.** Expected judgments to test, not to assume: H1 mentor packaging `cannot say` (mentee-only survey); H2 finding fit or time (Q13, Q14, coded Q21); H3 match and longer relationships (Q16, Q17, Q20 by match answers; retrospective, `partly` at best); H4 matching not supply `partly`; H5 pay (Q26 to Q28, stated intent); H6 trust without credentials (Q23).
- [ ] **Step 2: Check every figure** in the table against `summarise.py` or `analyse.py` output. Expected: no figure without a source line.

### Task 4: Rework `report.md`

**Files:**
- Modify: `work/survey/report.md`, `work/survey/index.md` (card text), `work/survey/results.md` (only if its tables must gain the new cuts, link instead of copying)
- Test: `python3 work/survey/check-report.py`, `python3 work/survey/summarise.py --check`, `python3 work/survey/analyse.py --check`, `python3 work/survey/check-coding.py`

**Interfaces:**
- Consumes: Tasks 1 to 3 outputs.
- Produces: the new report structure below.

- [ ] **Step 1: Failing check.** Extend `check-report.py` `need` list with the new section headings ("Answers to the research questions", "Segments", "Hypothesis checks", "Coded open answers"); run it. Expected: FAIL.
- [ ] **Step 2: Rewrite in this order** (pattern from the table above): 1 Headlines (five numbered findings with `n`); 2 About this survey (box: field dates 2026-11-13 to 2026-12-21, 135 responses, 12 stopped early, 2 consent declines, 121 usable, recruitment, percentage base, glossary); 3 Answers to the research questions (T and RQ codes: what it supports, what it cannot); 4 Results, one section per theme (experience and finding mentors; difficulties; what people want and trust; how to find a mentor; paying), each = finding as heading, table with `n`, one-line takeaway, one line "so what for the design"; 5 Cross-cuts; 6 Segments; 7 Coded open answers; 8 Hypothesis checks; 9 Design implications tied to F1 to F4; 10 Methods and data quality (AAPOR/CHERRIES items, cleaning rules as a list with counts, use of AI tools); 11 Limitations (lingering bias first); 12 Next steps; Data note (what is shared: `unknown` until the owner decides); References; Appendix A topline (from `--topline`); Appendix B coding tables; Archive line pointing to git history.
- [ ] **Step 3: Run the four checks.** Expected: `report ok`, `ok`, `analyse ok`, `coding ok`; `python3 _ai/check-language.py` prints nothing. Then update the section numbers in `work/survey/report-checklist.md` so each of its 21 rows names a section that still exists (read the file; compare headings by eye).
- [ ] **Step 4: Update `work/research-questions.md`** "Evidence so far" and "Coverage check" for the questions the report serves (never `answered`, never "Answers (verified)"); add a `work/research-log.md` entry.

### Task 5: Fix stale n = 87 figures and rebuild

**Files:**
- Modify: `work/monetization-plan/index.md` (survey figures only); read `insights/findings/F3.md` and report, do not edit.

- [ ] **Step 1: Failing check:** `grep -n "of 87\|n = 87\|(n=87)" work/monetization-plan/index.md work/research-questions.md work/survey/report.md` lists hits. Expected: hits in the monetization card.
- [ ] **Step 2: Replace** the Q26, Q28, Vietnam vs other figures with the n = 121 numbers from `summarise.py`; keep wording "stated intent".
- [ ] **Step 3: Rerun the grep.** Expected: no hits. Run `python3 _ai/export-hub.py` (no Traceback; warnings not above 52), `python3 _ai/check-language.py`, `python3 _ai/code-ids.py --selftest`.
- [ ] **Step 4: Report** which finding items (F1 to F4) still quote n = 87 so the owner can decide; do not edit them. Remind the owner to commit; do not commit.

---

## Self-review

- Coverage: shallow (Tasks 1, 4), hard to read (Task 4 order), thesis link (Tasks 3, 4 step 4), open answers (Task 2), segments and cross-cuts (Task 1). Skill gates reused, not rebuilt.
- Not covered on purpose: editing hypotheses or findings, tests of significance, new survey questions, changing the skill itself (lessons can go back to `product-workspace:survey` later).
- Interfaces consistent: `analyse.py` names appear only in Tasks 1, 3 and 4.
