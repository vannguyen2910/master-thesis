# Survey to Insights Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Record on each hypothesis what the mentee survey (n = 121) does and does not show, and add the survey's needs, findings and next-test metrics to the hub's Insights, all linked and checked against the data.

**Architecture:** Follow `_ai/add-insights.md`: the tables below are its step 1 (proposal); the owner's approval of this plan is step 2. New items are created with `_ai/new-item.py`. One new script, `check-insights.py`, compares every survey figure in the items with the anonymised data.

**Tech Stack:** Markdown items, Python 3 standard library.

**Spec:** Owner request of 2026-12-24 ("use the outcome of survey to 1. validate the hypothesis 2. contribute the hub's insights"); `AGENTS.md`; `_ai/add-insights.md`; `work/survey/report.md` section 8.

## What "validate" can mean here

The survey cannot confirm a hypothesis: it is a convenience sample of stated answers, and no pass threshold was set before the data came in. Setting one now, with the answers known, would not be a fair test. So each hypothesis gets an evidence rating, and the pass thresholds are set by the owner **before** the next test.

| | Rating | Survey figures | Why not more |
|---|---|---|---|
| H1 | cannot say | none | Mentors were not surveyed |
| H2 | partly supports (report says "supports") | 57 of 105 unsure of quality; 31 of 105 do not know where to look; 17 of 97 ended for poor fit; 7 of 97 because the mentor was not available | The "no available time" half rests on 7 people. "Lack of time" (26) may be the respondent's own time, so it is dropped as evidence. Whether matching helps is not tested |
| H3 | cannot say | 17 of 97 ended for poor fit | Match quality was not measured |
| H4 | cannot say (report says "partly supports") | none that decides it | Q13 had no answer for "no mentor in my field", so the survey could not have shown a supply problem |
| H5 | partly supports | 59 of 121 yes; 49 of 121 only with no free option; 44 of 108 would pay the same with a free option | Stated intent, about "a mentor", not matched mentoring |
| H6 | partly supports | 88, 86 and 82 of 121 rate identity, reviews and work examples 4 or 5 | Imagined mentor, no comparison with a profile without the signs |

## Proposed items (owner keeps, edits or cuts each row)

| Code | Title | Links | Survey source | Against existing items |
|---|---|---|---|---|
| O1 | Mentees need a way to judge a mentor's quality before they commit | H6 serves it | Q13 57 of 105; Q22 teaching style 92 of 121; Q23 88, 86, 82 of 121 | new |
| O2 | Mentees need to find a mentor who fits their goal and way of learning | H2, H3, H4 serve it | Q13 31 of 105; Q17 17 of 97 | new |
| O3 | Mentees need a price that feels worth it next to free options | H5 serves it | Q13 47 of 105; Q26 49 of 121; Q28 44 of 108 pay less | new |
| F5 | Teaching or coaching style is the item most often rated important when choosing a mentor | found in E1 | Q22 92 of 121 | new; adds to F2 |
| F6 | Poor fit is the most named reason when mentoring ends without the goal being reached | found in E1 | Q17 17 of 45 (32 of 97 reached the goal, 20 of 97 still going) | supports H2; says nothing on H3 |
| F7 | Respondents are split on format: few choose one-to-one mentoring outright | found in E1, affects D2 | Q6 mix 35, depends 28, one-to-one 26, class 26, alone 6 of 121 | questions a mentoring-only scope |
| F8 | People who have had a paid mentor say yes to paying more often than people who have not | found in E1, affects D4 | Q10 by Q26: 40 of 66 against 19 of 55 | adds to F3 |
| M1 | Willingness to book a mentor without a teaching qualification: profile with trust signs against the same profile without them | measures H6 | next test, not the survey | new |
| M2 | Share of participants who choose the paid matched option when a free option is shown beside it | measures H5 | next test | new |
| M3 | Share of participants who find a mentor they would contact and can say why the mentor fits | measures H2 | next test | new |

**Left out on purpose:** Vietnam differences (small groups; the pay gap closes among people who have had a paid mentor), price medians (mixed currencies), topic demand from Q4 as a finding (who saw the link decides it), and the coded open answers (until the owner has recoded the 15).

## Global Constraints

- Figures only from `work/sources/anonymised/survey-mentees-2026-12.csv`. Never read `_personal/` or `work/sources/_raw-private/`.
- Allowed ratings: `partly supports`, `cannot say`. Never write that a hypothesis is confirmed, validated or proven. Every rating is labelled "AI draft, owner decides".
- Owner-only, left blank or unchanged: opportunity `impact`, `confidence`, `rank_reason`; metric `target`; decision `state`; assumptions-map scores; research-question status. Rank follows the creation order and the closing message says so. Finding severity stays 2 with the sentence "Severity is the default placeholder, not rated by the owner."
- Every new O and F body ends with: "Stated answers in a convenience sample, not behaviour."
- English. `index.html` only through `python3 _ai/export-hub.py`. Set `PYTHONDONTWRITEBYTECODE=1`. Commit only when the owner asks.

## Review Focus

- A figure in an item that no longer matches the data after a new export: `check-insights.py` fails and names the item (Task 1).
- A reader takes a rating as proof: no item uses confirming words (Task 1).
- E1 linked to H1, H3 or H4 clears their "no test yet" warning although nothing tested them: E1 `tests` is exactly H2, H5, H6 (Task 2).
- An item code is taken by the time this runs: `new-item.py` picks the next code, so compare the printed code with the table and stop if it differs (Task 3).
- A metric target filled in by the AI: the check requires `target: ""` until the owner sets it (Task 4). The owner's own value must not fail the check later, so this is asserted once at creation, not in the script.

---

### Task 1: Check script and corrected ratings in the report

**Files:**
- Create: `work/survey/scripts/check-insights.py`
- Modify: `work/survey/report.md` (lead line of section 8, Table 15 rows H2 and H4, section 12), `work/research-log.md` (2026-12-24 entry, add a correction line)

**Interfaces:**
- Consumes: `summarise.load()`, `summarise.tables(rows)`, `analyse.key_numbers(rows)`, `analyse.trust_share(rows, i, group, by)`
- Produces: `figures(rows) -> dict[str, list[str]]`, item code to the "X of Y" strings its file must contain; `RATING = {"H1": "cannot say", "H2": "partly supports", "H3": "cannot say", "H4": "cannot say", "H5": "partly supports", "H6": "partly supports"}`; exit 1 with the failing codes, else prints `insights ok`

- [ ] **Step 1: Write the script.** It fails when: an item file is missing; a figure from `figures` is not in the item's body; an H file lacks the line `**Survey rating:** <rating>`; the matching Table 15 row in the report has another rating; an H, O or F body matches `\b(validated|proven|is confirmed)\b` (items only: the report rightly says "None of the six is confirmed"); E1 `tests` is not exactly H2, H5, H6. Expected figures, computed and then asserted against these literals:

```python
assert figures(rows) == {
    "H2": ["57 of 105", "31 of 105", "17 of 97", "7 of 97"],
    "H3": ["17 of 97"],
    "H5": ["59 of 121", "49 of 121", "44 of 108"],
    "H6": ["88 of 121", "86 of 121", "82 of 121"],
    "O1": ["57 of 105", "92 of 121", "88 of 121", "86 of 121", "82 of 121"],
    "O2": ["31 of 105", "17 of 97"],
    "O3": ["47 of 105", "49 of 121", "44 of 108"],
    "F5": ["92 of 121"],
    "F6": ["17 of 45", "32 of 97", "20 of 97"],
    "F7": ["35 of 121", "28 of 121", "26 of 121", "6 of 121"],
    "F8": ["40 of 66", "19 of 55"],
}
```

- [ ] **Step 2: Run it.** `python3 work/survey/scripts/check-insights.py` → exit 1, naming H1 to H6, O1 to O3, F5 to F8, E1, and Table 15 rows H2 and H4.
- [ ] **Step 3: Correct the report.** Lead line: "**None of the six is confirmed. The survey partly supports H2, H5 and H6, and cannot judge H1, H3 and H4.**" Rows H2 and H4 take the rating, figures and reason from the table above. Section 12: "H2, H5 (pay) and H6 (trust) are therefore only partly supported by it, and H1, H3 and H4 cannot be judged." In the research log, add below the old ratings: "Corrected later: H2 partly, H4 cannot be judged (Q13 had no answer for a lack of mentors)."
- [ ] **Step 4: Verify.** `check-insights.py` no longer names Table 15; `python3 work/survey/scripts/check-report.py` → `report ok`.

### Task 2: Evidence on the hypotheses

**Files:** Modify `insights/hypotheses/H1.md` to `H6.md`, `insights/evidence/E1.md`

**Interfaces:** Produces the heading `## Evidence so far` in each H file, which later studies add to.

- [ ] **Step 1: Add to each H file**, after `## Statement`, a section `## Evidence so far` with four lines: `**Survey rating:** <rating> (AI draft, 2026-12-24; owner decides)`; `**What it shows:**` the figures from the table above, or "Nothing: mentors were not surveyed" for H1; `**What it cannot show:**` the "why not more" text; `**Next test:**` H1 and H4 mentor interviews (H4 also asks whether mentors in a field are missing), H2 and H3 mentee interviews, H5 and H6 concept test. Link the report. Leave the Statement unchanged.
- [ ] **Step 2: Change the status text** "Status: `assumed`, not tested." to "Status: `assumed`; survey evidence below." in H2, H5 and H6 only.
- [ ] **Step 3: Update E1.** `tests`: H2, H5, H6. `participants`: 121 (usable; the title keeps 123 completed). Extend "What it can and cannot show" to cover H2 and to say why H1, H3 and H4 are not linked.
- [ ] **Step 4: Verify.** `check-insights.py` names only O1 to O3 and F5 to F8.

### Task 3: Needs and findings

**Files:** Create `insights/opportunities/O1.md` to `O3.md`, `insights/findings/F5.md` to `F8.md`; modify `serves` in H2 to H6 and `affects` in F3

**Interfaces:** Consumes the approved rows of "Proposed items".

- [ ] **Step 1: Create the items** in table order, for example `python3 _ai/new-item.py O --title "<title>" --evidence-note "E1: Q13, Q22, Q23" --no-build` and `python3 _ai/new-item.py F --title "<title>" --area survey --severity 2 --found-in E1 --affects D2 --no-build`. The printed code must match the table.
- [ ] **Step 2: Replace the template bodies.** O: `## The need` (figures, question numbers), `## What is not known yet`. F: `## What happened`, `## Why it matters`, as in F1. No template placeholder text left. F6 must say that 45 is everyone whose mentoring ended for a reason other than reaching the goal.
- [ ] **Step 3: Link.** H6 `serves` O1; H2, H3, H4 `serves` O2; H5 `serves` O3; H1 stays `[]` (no mentor evidence). F3 `affects` D4.
- [ ] **Step 4: Verify.** `check-insights.py` → `insights ok`; `grep -rn "\[Why it ranks\|\[What\|How to use" insights/opportunities insights/findings` → no output.

### Task 4: Metrics for the next tests

**Files:** Create `insights/metrics/M1.md` to `M3.md`; modify `metric` in H2, H5, H6

- [ ] **Step 1: Create** with `python3 _ai/new-item.py M --title "<title>" --status assumed --baseline unknown --no-build`. Set `measured_by: "concept test"`. No `--target`.
- [ ] **Step 2: Body**, in two lines: what is compared, and "The owner sets the target before the test runs. A small test gives counts, not percentages."
- [ ] **Step 3: Link.** H6 `metric` M1; H5 M2; H2 M3.
- [ ] **Step 4: Verify.** `grep -c 'target: ""' insights/metrics/M*.md` → 1 for each file.

### Task 5: What the survey adds to the open decisions

**Files:** Modify `insights/decisions/D2.md` to `D5.md`

- [ ] **Step 1: Add `## What the survey adds`** after `## Why`. `state`, `owner` and `decided_on` do not change.
  - D2: the Q6 counts (F7). The survey does not settle the scope; the interviews are still open.
  - D3: Q4 top answers: Design 23, a language 18, leadership and soft skills 16, development 10 of 121. Weak guide: it reflects who saw the link.
  - D4: 49 of 121 pay only with no free option (F3); 40 of 66 against 19 of 55 (F8). Subscription was not asked. Set `tests` to H5.
  - D5: 121 usable responses, above the 50 it was waiting for, so the condition no longer applies; the owner can close it.
- [ ] **Step 2: Verify.** `git diff insights/decisions | grep -E '^[-+](state|owner|decided_on)'` → no output.

### Task 6: Link back, rebuild, view

**Files:** Modify `work/survey/report.md` (`supports`), `work/assumptions-map.md` (evidence text of A3, A4, A8, A10), `work/research-log.md`, `index.html` (generated)

- [ ] **Step 1: `supports` in the report:** E1, H2, H5, H6, O1, O2, O3, F1 to F8. Add teaching style row link F5 in Table 16.
- [ ] **Step 2: Assumptions map, evidence text only, scores unchanged.** A3: the H2 figures. A4: 47 of 105 name price. A8: "Survey cannot judge it: match quality was not measured." A10: "Survey cannot judge it: no answer option for a lack of mentors."
- [ ] **Step 3: Research log:** one entry with what was added, the two corrected ratings and what waits for the owner.
- [ ] **Step 4: Run all checks.** `summarise.py --check`, `analyse.py --check`, `check-report.py`, `check-coding.py`, `check-insights.py` in `work/survey/scripts/`, then `python3 _ai/check-language.py` → all ok, no language output.
- [ ] **Step 5: Rebuild.** `python3 _ai/export-hub.py`: no Traceback. Gone: H2 "no test yet"; H2, H5, H6 "no metric"; D4 "not traced". Still there, correctly: H1, H3, H4 "no test yet". New and expected, for the owner: three opportunities with no rank reason, three metrics with no target, O1 and O2 with no decision.
- [ ] **Step 6: View** the Insights page and O1, H4 and F6 in the hub (`preview_start`, name `hub`), then stop the server.
- [ ] **Step 7: Commit only when the owner asks.**

## Owner's work afterwards

1. Accept or change each hypothesis rating.
2. Set impact, confidence, rank and rank reason for O1 to O3, and severity for F1 to F8.
3. Set the targets of M1 to M3 before the concept test.
4. Decide whether to close D5.
