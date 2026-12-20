# Mentee survey report Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (native, one session). Steps use checkbox (`- [ ]`) syntax.

**Goal:** Write a survey report for the thesis that follows published survey-reporting standards, so a reader can judge how far the 88 responses can be trusted.

**Architecture:** First open and read the expert sources (reporting and disclosure standards), and turn them into a short checklist kept in the project. Then write the report from the existing results page against that checklist, and audit it for gaps. No new analysis beyond what `work/survey/summarise.py` already counts, except what the checklist demands.

**Tech Stack:** Markdown; `python3 work/survey/summarise.py`; `python3 _ai/export-hub.py`; the web-fetch agent (haiku) for reading pages.

**Spec:** the owner's request ("a survey report, follow the best practice from the experts"); `AGENTS.md` hard rules 3, 4, 5, 10, 11; `~/.../skills/plugins/product-workspace/skills/survey/SKILL.md` (n beside every figure, limits written down, owner recomputes three results); `work/survey/results.md` (the counts this report restates).

## Global Constraints
- Only source for figures and quotes: `work/sources/anonymised/survey-mentees-2026-12.csv`. Never open `work/sources/_raw-private/`.
- Every figure carries its `n`; percentages sit next to their `n`.
- Every method claim ("experts recommend...") cites a source I actually opened (author, year, page or section). A source read only as a summary or abstract is marked `verify` with how much was read. No source found: write `unknown`; do not write from memory (rule 10).
- Quotes verbatim with the response ID; no names.
- Convenience sample: never "mentees think"; write "in this sample". Do not report a margin of error unless a source I opened says it is valid for this kind of sample.
- AI never marks a question `answered`, never fills "Answers (verified)", never sets `status: verified` (rules 2 and 11). The owner does.
- Write in English; section headings in English. The report names the research questions it serves.
- **Audience (owner, 2026-12-20):** the report goes into the master thesis, read by the supervisor and classmates. So: academic register, numbered tables and figures with captions, in-text citations (author, year) for every method claim, a reference list, the questionnaire as an appendix, and no first-person AI notes inside the text. Draft labels and `verify` marks live in an "AI draft notes" box the owner removes before submission.

## Review Focus
1. A standard I cite turns out to say less than I remember. Check: each checklist line quotes or paraphrases a passage I opened and names where (section or page).
2. Percentages shown without `n`, or with the wrong base (87 vs 88 vs 71). Check: script that scans the report for `%` and requires an `n` in the same table row or sentence.
3. Multi-select percentages read as shares of answers. Check: every multi-select table states "percent of respondents".
4. A claim about Vietnam versus other countries with groups of 37 and 50 and no test. Check: each such sentence gives both `n` and the word "lead" or "not tested".
5. The report quietly drops the 12 excluded rows or the blank S017. Check: the method section states 100 rows, 11 unfinished, 1 preview, 1 blank, and the owner's decision on S017.

---

### Task 1: Read the expert sources
**Files:** Modify `work/literature/index.md` (add rows only for pages I opened); Create `work/literature/notes/<Author_Year_Short>.md` per source.
**Interfaces:** Produces one note per source with: what the source is, the exact items it asks a survey report to disclose, and the passage location.
- [ ] Step 1: search for the standards and pick at most five. Candidates to look for, not yet verified: AAPOR Transparency Initiative disclosure elements; AAPOR best practices and the guidance on non-probability samples; the CHERRIES checklist for web surveys (Eysenbach, 2004); a survey-design reference such as Dillman and colleagues; a methods text on reporting open-ended answers. Keep only those I can actually open.
- [ ] Step 2: read each with the web-fetch agent (haiku). Ask for the list of required or recommended report items, verbatim headings, and any statement about margin of error and non-probability samples.
- [ ] Step 3: write each note; mark `read in full`, `read in part (which)` or `abstract only (verify)`. Add the library row only after the page was opened, grade A to D as the library defines.
- Expected: no source is cited later that has no note.

### Task 2: Build the project checklist
**Files:** Create `work/survey/report-checklist.md`.
**Interfaces:** Consumes the Task 1 notes. Produces a table `Item | Source (author, year, section) | Where in our report | Status (done / partial / unknown)`.
- [ ] Step 1: merge the sources' items into one list (aim for 15 to 25), one source per row; where sources disagree, say so in a row.
- [ ] Step 2: add three rows from the project's own survey skill: n beside every figure, limits written down, owner recomputes three results.
- [ ] Step 3: fill "Where in our report" with the section name the report will have.

### Task 3: Write the report
- [ ] Step 0: ask the owner for the thesis formatting rules (citation style, heading levels, table and figure numbering, length) or the supervisor's template; until then use APA-style author-year and flag the choice.
**Files:** Create `work/survey/report.md` (front matter: `type: "survey-report"`, `status: "draft"`, `supports: ["[[E1]]"]`); Modify `work/survey/index.md` (link only).
**Interfaces:** Consumes `results.md` tables and `report-checklist.md`. Produces sections in this order, each answering a checklist row.
- [ ] Step 1: write "Summary" (five bullets, each with `n`) and "Questions served" (T2.1, T3.1, T3.2, T3.4, T7.1, T7.2, RQ1, RQ2, RQ6).
- [ ] Step 2: write "Method": instrument and version, dates, mode (anonymous web link), language, consent, recruitment (channel `unknown`), who could answer, pilot (`unknown`), incentives (none), anonymisation steps, exclusion rules and counts (100 rows, 11 unfinished, 1 preview, 88 completed, 87 usable).
- [ ] Step 3: write "Sample": country, role, age against the questionnaire, with the skew stated and no weighting.
- [ ] Step 4: write "Results" by theme, not by question order: finding a mentor, what they value, trust, paying, how they want to find one. Each theme: table or sentence with `n`, one chart only where counts are 5 or more categories (use the dataviz skill; label axes with `n`).
- [ ] Step 5: write "Open answers" (themes and verbatim quotes, reusing `results.md`), "Data quality" (S017, S064, the similar-sounding answers, durations), "Limits" (self-selection, convenience sample, English only, stated not behaviour, mixed currencies), "What this does and does not support", "Next steps" (what the interviews must test).
- [ ] Step 5b: add "References" (only sources with a Task 1 note) and "Appendix A: questionnaire" (from `questionnaire.md`, as sent) and "Appendix B: full tables" (from `results.md`). Quotes in the body are anonymous (ID only), short, and each chosen for one theme.
- [ ] Step 6: add an "Owner check" box: three figures for the owner to recompute (suggest Q1 Vietnam = 37, Q26 yes = 42, Q23 identity verified 4 or 5 = 68).

### Task 4: Audit against the checklist
- [ ] Step 1: for each checklist row set Status; every `partial` or `unknown` is listed in the report's Limits.
- [ ] Step 2: run the Review Focus checks: a short script `work/survey/check-report.py` that fails if a `%` has no nearby `n` or if the exclusion counts are missing; run it; Expected: `report ok`.
- [ ] Step 3: re-run `python3 work/survey/summarise.py --check`; Expected: `check ok`.

### Task 5: Link, rebuild, hand over
- [ ] Step 1: add the report to the "Coverage check" row for the survey in `work/research-questions.md`; add a line to `work/research-log.md`.
- [ ] Step 2: run `python3 _ai/export-hub.py`; Expected: `Written:` and no new warning for the report.
- [ ] Step 3: show the owner `git status`; commit with named files only after they ask.

## Self-review
- Spec coverage: expert practice (Tasks 1, 2), report (Task 3), honesty about limits (Tasks 3, 4), owner-only fields (constraints). Gap: the exact standards are not known until Task 1; the plan names candidates only.
- Proportion: the report is a restatement of existing counts organised by standard, not new analysis.
- Audience decided: thesis (supervisor and classmates). Thesis rules on length, citation style and chapter placement are `unknown`; Task 3 step 0 asks the owner for the SRH thesis template or rules before formatting.
