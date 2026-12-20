# Workflow: Competitor Analysis

Shows **what competitors do**, not why users choose them. Treat the result as hypotheses to test with real users.

*Status: draft. Try the instructions on a real case and adjust them to how you work before relying on them.*

| | |
|---|---|
| Working file | `work/competitor-analysis.md` (each step fills in one section) |
| Nguồn | `work/sources/anonymised/` |
| Final output | `work/competitor-analysis.md` (the Evidence page in Stages is built from this file) |

## Sections of the working file

| Section | Điền ở step | Bởi |
|---|---|---|
| `## Scope` | 1 | YOU |
| `## Competitors` | 2 and 3 | Step 2: the AI's suggestions, labelled. Step 3: your final list |
| `## Evidence (AI draft)` | 5 | AI. **Không sửa** |
| `## Evidence (verified)` | 6 | YOU: the copy you corrected |
| `## Patterns` | 7 | AI |
| `## Insights + decision` | 8 | YOU |

Two rules: the AI returns only its own section, and the AI's draft is always kept apart from the checked version.

## If a gate fails

| Gate | After step | If the answer is no |
|---|---|---|
| A: the right competitors? | 3 | Go back to step 2 and fix the list |
| B: traceable? | 6 | Rerun step 5 with a tighter instruction, then check again |
| C: evidence, not the AI's opinion? | 8 | Go back to step 7 and redo the comparison |

---

## Step 1: Frame the question

**Who:** YOU
**Input:** `work/scope.md`
**Output:** `## Scope`

Fill in: the decision this analysis serves (for example "Should we add a self-service onboarding flow?"), the criteria that matter (at most 6, set by you), and 3 to 5 things you already believe, for step 7 to test.

**Check:** Would a stranger reading it know what a good answer looks like?
**Failure sign:** Criteria like "features" or "UI" that are not tied to the decision; no beliefs written down.

## Step 2: Suggest

**Who:** AI
**Input:** the `## Scope` of the working file (only this section)
**Output:** `## Competitors`, labelled "AI suggestions"

**Instruction:**
> Use only the scope below. Suggest competitors in three groups: direct, indirect and substitutes (including "do nothing" and manual workarounds). One line per competitor saying why it competes for the same user job. State your confidence and what you are unsure of. Do not invent products; if you are not sure a product exists, say so. Then suggest only the criteria that are **missing** from my list and why each matters for the decision. Do not replace my criteria.

**Check:** Is there a name that sounds plausible but that you cannot find online? Mark it for removal.
**Failure sign:** Only famous brands; names that sound made up; your criteria silently changed.

## Step 3: Review the list · Gate A

**Who:** YOU
**Input:** `## Competitors` (the AI's suggestions)
**Output:** `## Competitors` (final list)

Edit the suggestions into the final list, with a reason for each competitor kept and dropped. Add the ones that are missing. Ask someone in sales, support or the customer team.

**Gate A:** Are these real alternatives for **my own users**, or only famous names? Who is missing? Why were the others cut?
**Failure sign:** Everything on the AI's list was kept.

## Step 4: Collect sources

**Who:** YOU
**Input:** the final list in `## Competitors`
**Output:** file trong `work/sources/anonymised/`

Save the pricing page, feature page, onboarding screens, app store reviews and help pages of the competitors you kept, and only those. Name them clearly (for example `competitor-a-pricing-2026-10.png`) and note the date. You open and save every source yourself. Do not let the AI supply information from its memory.

**Failure sign:** A competitor's sources were trimmed; no dates; only links saved instead of copies.

## Step 5: Extract

**Who:** AI
**Input:** `## Scope`, `## Competitors`, and the files in `sources/anonymised/` (one competitor at a time)
**Output:** `## Evidence (AI draft)`

**Instruction:**
> Fill the table using only the sources provided. For each cell, write the source file name and the exact phrase or screen it rests on. If the source does not say, write "unknown"; do not guess and do not use background knowledge. Write "inferred" for anything that is an inference. Return only a markdown table, nothing else, so I can paste it as a separate section.

Các cột: Competitor, Criterion, Finding, Source file, Quote hoặc screen, Status (stated / inferred / unknown).

**Failure sign:** No "unknown" cells; citations of sources that are not in the folder.

## Step 6: Spot-check · Gate B

**Who:** YOU
**Input:** `## Evidence (AI draft)` and the source files
**Output:** `## Evidence (verified)`, with the error rate at the top of the section

Copy the draft table into `## Evidence (verified)`. Check **every cell of the top 2 to 3 criteria**, plus about 20% at random of the rest, plus every "inferred" row and anything surprising. Open the source and compare. Fix the errors.

**Gate B:** Does every cell trace back to a source you opened? Does "unknown" stay unknown? Is the error rate acceptable? If many cells are wrong, go back to step 5.
**Failure sign:** Checking only the easy cells; no error rate recorded.

## Step 7: Compare + challenge

**Who:** AI
**Input:** `## Scope` (including what you already believe) and `## Evidence (verified)`. **Not** the AI's draft
**Output:** `## Patterns`

**Instruction:**
> From the checked table, list the patterns, gaps and differences that matter for the decision in scope. Quote the rows each rests on. Then go through each thing I already believe and say whether the evidence supports it, contradicts it or does not mention it. Then for each pattern, write the strongest argument that it is wrong or misleading, and say what evidence would make you change your mind. Do not propose actions yet. Say what this table cannot tell us. Return only this section.

**Check:** Does each pattern quote its rows? Is the counter-argument real, or one sentence for show? Is any of your beliefs contradicted (that is the most valuable part)?
**Failure sign:** Generic findings ("competitors focus on simplicity"); a counter-argument that agrees with the finding; every belief is "supported".

## Step 8: Interpret + decide · Gate C

**Who:** YOU
**Input:** `## Patterns`, `## Scope`, `standards/principle-checks.md`
**Output:** `## Insights + decision`, rồi trang Evidence trong Stages (tự dựng từ working file)

Weigh each pattern against my own users and the principles. A pattern that appears at many competitors is not necessarily important. Write 3 to 5 insights with evidence links, the **answer to the decision from step 1** in one sentence ("We should / should not do X, because Y", or "not enough evidence" with what is missing), and the open questions to ask real users. Put the checked version on the hub's Evidence page.

**Gate C:** Is each insight tied to my problem and principles? Is it evidence, or an unchecked AI opinion? Can you defend it by opening the source?
**Failure sign:** An insight copied straight from `## Patterns`; no decision; no open questions.

---

## Limits to state plainly

This analysis shows what competitors **do**, not **why** users choose them or whether it works. Use the findings as hypotheses for the interviews in later steps.
