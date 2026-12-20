# Mentee survey results Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (native, one session). Steps use checkbox (`- [ ]`) syntax.

**Goal:** Turn the 88 completed survey responses into a results page with counts and limits, and bring every file that cites the survey up to date, without claiming more than the data shows.

**Architecture:** One small script counts every closed question from the anonymised CSV and prints markdown tables, so numbers are reproducible and nothing is typed by hand. Free text is read and coded by me, quoted verbatim with the response ID. Then the log, research questions, assumptions, competitor analysis and survey card are updated from the results page.

**Tech Stack:** Python 3 standard library (`csv`, `collections`), Markdown, `python3 _ai/export-hub.py`.

**Spec:** `AGENTS.md` (hard rules 3, 4, 5, 6, 10, 11), `work/survey/plan.md` (what each question answers), `work/survey/questionnaire.md` (question text and tags), `_ai/add-insights.md`.

## Global Constraints
- Only source: `work/sources/anonymised/survey-mentees-2026-12.csv`. Do not read `work/sources/_raw-private/`.
- n = 88 completed responses (finished, not preview). The 11 unfinished and 1 preview row are excluded; say so on the page.
- Every figure is a count and a percentage of the people who answered that question. Quotes are verbatim, with the ID (`S017`).
- Convenience sample (my posts and channels, Vietnam 37 of 88): never write "mentees think", write "in this sample".
- Do not mark any question `answered`, do not fill "Answers (verified)", do not change assumption scores, do not set `accepted` on anything. The owner does.
- Stop and report if free text shows a person's name, company or contact detail (rule 6).
- Write in English; section headings in English.

## Review Focus
1. One respondent left every question blank: n per question is 87, not 88. Test: counts per question sum to the non-blank total.
2. Multi-select questions (Q5, Q12, Q13, Q14) sum to more than n; percentages are of respondents, not of answers. Test: the page states the base.
3. Vietnam is 37 of 88: any Vietnam-versus-rest cut is small (about 37 vs 51). Test: the page prints both n and no claim of difference without the counts.
4. Very short or very long durations (S022 took about 95 minutes; some under 2 minutes). Test: the script lists the duration outliers; the owner decides, I do not drop rows.
5. "Would you pay" (Q26) is stated intent, not payment. Test: the page labels it `stated intent`.

---

### Task 1: Counting script
**Files:** Create `work/survey/summarise.py`; Test: assertions inside the script (`--check`).
**Interfaces:** Produces `tables(path: str) -> dict[str, list[tuple[str,int]]]` (question column to answer counts, blanks excluded) and a CLI that prints markdown.
- [ ] Step 1: write `--check` asserts: 88 rows; for each single-choice column the counts sum to the number of non-blank cells; Q1 `Vietnam` is 37; Q26 counts are 42, 35, 10.
- [ ] Step 2: run `python3 work/survey/summarise.py --check`; Expected: FAIL (function missing).
- [ ] Step 3: implement `tables`; multi-select columns (Q5, Q12, Q13, Q14) split on comma with a check against the option list in `questionnaire.md`; rating columns (Q18, Q22, Q23) get counts per 1 to 5 plus median.
- [ ] Step 4: run `--check`; Expected: PASS. Print Duration outliers and the blank row's ID.
- [ ] Step 5: commit `work/survey/summarise.py`.

### Task 2: Free-text reading
**Files:** Create `work/survey/results.md` (section "Open answers" only in this task).
- [ ] Step 1: read Q7, Q21, Q29 and every `*_TEXT` column in the anonymised file. If a name, company or contact appears, stop and report.
- [ ] Step 2: group answers into themes (3 to 8), each with a count, and 1 to 3 verbatim quotes with IDs. Mark any theme from fewer than 3 people as `single mention`.
- [ ] Step 3: list what is `unknown` (for example, motives not stated).

### Task 3: Results page
**Files:** Modify `work/survey/results.md` (header, per-question tables, cuts, limits); put the questions it serves at the top.
- [ ] Step 1: header: questions served (T2.1, T3.1, T3.2, T3.4, T7.1, T7.2, RQ1, RQ2, RQ6 as in the survey card), sample (n, dates 2026-11-13 to 2026-12-20, channels `unknown`), exclusions.
- [ ] Step 2: paste the script's tables per question, in questionnaire order, each tagged with its question code.
- [ ] Step 3: four cuts only, each with both n: Vietnam vs rest (Q26, Q27, Q24), Q10 had paid mentor vs not (Q26), Q23 trust signals, Q24 how to find. State no significance test was run.
- [ ] Step 4: "Limits" section: convenience sample, self-selected, English-only version, intent not behaviour, 12% of starts unfinished.
- [ ] Step 5: run `python3 _ai/export-hub.py`; Expected: `Written:` and no new warning.

### Task 4: Bring other files up to date
**Files:** Modify `work/research-log.md`, `work/research-questions.md`, `work/survey/index.md`, `work/assumptions-map.md`, `work/competitor-analysis.md`.
- [ ] Step 1: `research-log.md`: dated entry (collected 2026-11-13 to 2026-12-20, n = 88, what was done, what the owner decided: no anonymisation needed, consent given).
- [ ] Step 2: `research-questions.md`: "Evidence so far" for each served question points to `survey/results.md` with the key count; add a Coverage-check row. Status stays `open` or `partial`.
- [ ] Step 3: `survey/index.md`: status text "Not launched" to launched and closed with n = 88; link results.
- [ ] Step 4: `assumptions-map.md`: for A6, A12, A14, A15, A16 add the survey counts to "Source of score" only; list in my reply which scores the owner might raise (I do not change them).
- [ ] Step 5: `competitor-analysis.md`: Q11/Q12 gives which services respondents use; add one line to the Q12 note only if the competitor list is named there. Do not add services I have not read (they stay leads).
- [ ] Step 6: rebuild report; Expected: `Written:`.

### Task 5: Insights proposal and commit
- [ ] Step 1: following `_ai/add-insights.md`, propose (do not create) findings or evidence items and hypotheses to update (H1 to H6), with the counts behind each. Wait for approval.
- [ ] Step 2: show the owner `git status`; commit the survey files in one commit (CSV, script, results, log) and the cross-file updates in a second, naming files.

## Self-review
- Spec coverage: counts (T1, T3), free text (T2), limits (T3), rules 10 and 11 (T4), owner-only fields (constraints). Gap: pilot of the questionnaire was never logged, noted in limits as `unknown`.
- Proportion: plan is about the size of the output it asks for.
