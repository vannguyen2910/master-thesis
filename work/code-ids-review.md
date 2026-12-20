---
type: "generic"
title: "Code ID review"
stage: "Setup"
hub: false
status: "draft"
summary: "Audit of every code ID in the project (what families exist, where each is defined, which clash, which are plain text) and six decisions for the owner to tick before anything is renamed."
supports: []
---
*AI draft, 2026-12-20, from `python3 _ai/code-ids.py` (read-only). Plan: `_ai/plans/2026-12-20-code-ids.md`. This page only gives context and proposals; it answers no research question. **Nothing has been renamed.** Tick a box under each decision, then tell the AI tool to continue with Task 3.*

## 1 What the audit found
**Table 1. Code families** (counts are mentions outside code spans and fences, 136 `.md` files; `_personal/`, raw data, literature notes and plans skipped)

| Family | Mentions | Distinct codes | Defined | Plain text | Linked by the hub |
|---|---|---|---|---|---|
| Theme question (T1.1 to T7.2) | 418 | 12 | 21 rows with RQ in `research-questions.md` | 94% | no |
| Exposé question (RQ1 to RQ9) | 228 | 9 | same file | 94% | no |
| Assumption (A1 to A16) | 70 | 16 | 16 rows in `assumptions-map.md` | 63% | no |
| Principle (P1 to P11) | 31 | 11 | 11 rows in `principle-checks.md` | 97% | yes |
| Decision (D) | 42 | 5 | 5 files | 31% | yes |
| Hypothesis (H) | 24 | 6 | 6 files | 58% | yes |
| Evidence (E) | 11 | 2 | 1 file | 36% | yes |
| Opportunity (O) | 10 | 2 | 0 files | 90% | yes |
| Metric (M) | 5 | 2 | 0 files | 60% | yes |
| Finding (F) | 1 | 1 | 4 files | 100% | yes |
| Interview participant (P0n, now I0n) | 8 | 4 | none | 100% | no |
| Solution code | 8 | 6 | none | 100% | no |

"Plain text" is the share of mentions that are not a link. Bare theme labels T1 to T7 and survey codes (S001 to S088, Q1 to Q29) were not scanned. My first quick scan gave slightly different numbers (for example 86 assumption mentions); the script is the one to trust.

**Table 2. Problems**

| # | Problem | Evidence |
|---|---|---|
| 1 | Two question schemes, 646 mentions together, almost all plain text | Table 1 |
| 2 | Long tag lists in document headers | 33 documents have a "questions served" line; 16 of them list 5 or more codes, 3 list 18 (`work/interviews/plan.md`, `index.md`, `guide.md`) |
| 3 | A code with two meanings | `P1`, `P2` (principle, and interview participant in `work/_templates/interview-synthesis.md`); `A4` and `P3` (assumption or principle, and the "solution code" example in `AGENTS.md` and `insights/_templates/_template-decision.md`) |
| 4 | Codes with no definition | Opportunity and metric example codes in method cards and READMEs (for instance "Record the opportunity as an item (O<n>)"), so probably not references to missing items. `E2`: appears inside a literature citation, probably not an evidence code |
| 5 | The most used codes are not links | T, RQ and A are 94%, 94% and 63% plain text |

## 2 Decisions (owner)
Each has my recommendation first. **The owner chose "use all recommended" on 2026-12-20**, so the recommended box is ticked in all six.

### D-1 Question tags in document headers
Today a header lists every question the document feeds (rule 11 of `AGENTS.md`).
- [x] **Recommended:** a header names the **theme** (T1 to T7) and at most the 3 questions the document mainly feeds. The full document-to-question map stays in the Coverage check table of `research-questions.md`. Headers shrink from up to 18 codes to 2 to 5. Rule 11 needs new wording (see section 3), which you paste.
- [ ] Keep headers as they are.
- Cost if wrong: the question-level trace lives in one table, not in each document.

### D-2 Theme questions (T) and exposé questions (RQ)
- [x] **Recommended:** keep both, because RQ1 to RQ9 come from the exposé. Use T-codes only inside `research-questions.md` and refer to them elsewhere by theme (follows D-1).
- [ ] Merge into one `Q` series (renames all 646 mentions).
- Cost if wrong: option 2 touches almost every file.

### D-3 Assumptions (A1 to A16)
- [x] **Recommended:** keep A-codes in the assumptions map, and everywhere else cite the hypothesis (H) that tests the assumption. Each hypothesis names its assumption in the text.
- [ ] Make assumptions item files (a new item type; changes `new-item.py`).
- [ ] Keep as is.
- Cost if wrong: option 2 is a tool change; option 1 means rewriting the mentions of A-codes outside the map by hand (count not measured).

### D-4 Clashing codes
- [x] **Recommended:** interview participants get codes of the form `I0n` instead of `P0n` (no transcript exists yet, so no source is edited). Remove the "A4, P3" solution example from `AGENTS.md` and the decision template; solution codes become labels local to one figure.
- [ ] Keep `P0n` for participants and rename principles to `PR1` to `PR10`.
- Cost if wrong: option 2 touches the hub's principle linking.

### D-5 Codes with no definition
- [x] **Recommended:** leave the example codes `O<n>` and `M<n>` in method cards as examples but write them as `O<n>`, `M<n>` so they are not read as real items; check `E2` and fix it if it is a stray code.
- [ ] Leave as is.

### D-6 Step numbers (1.5, 2.3)
- [x] **Recommended:** keep, and write them once as "Step 1.5 Survey" with a link to the timeline row.
- [ ] Drop them and use the stage name only.

## 3 Proposed wording for rule 11 (only if D-1 is ticked "Recommended")
You paste this into `AGENTS.md`; the AI tool does not edit that file.

> **11. Every research document must say which research questions it serves.** Put the **theme** it belongs to (T1 to T7) and, if it mainly feeds one or two questions, those codes (for example T5.1, RQ9) at the top. Update the "Evidence so far" column and the "Coverage check" table in `work/research-questions.md`, which holds the full map from document to question. A document that serves no question says that it only gives context. Do not change a question's status to `answered` and do not fill the "Answers (verified)" table yourself: only the owner does.

## 4 What I am not sure about
- The audit reads text, not meaning. The `E2` and O/M cases are my reading of their context, not a check against the owner's intent.
- "Defined" counts a code as defined when it is the first cell of a table row, or an item file name. A code defined in prose only would show as undefined.
- Bare T1 to T7 theme labels are not in the audit, so the theme level is not measured.
- The audit has been run once; no independent reviewer has checked it.

## 5 Next
After you tick D-1 to D-6: Task 3 (the hub links every registered code and warns on the rest), Task 4 (renames with a dry run first), Task 5 (a registry page `standards/code-ids.md`).

## 6 Done on 2026-12-20, and what is left for you
**Done by the AI:** the hub links every defined `T`, `RQ`, `A`, item and principle code with the definition as a tooltip; one warning per undefined code; `_ai/rename-code.py`; participant codes `P01`, `P02` became `I01`, `I02` in the interview cards and research log; long question lists in 9 cards now name themes and point to one list; `standards/code-ids.md` holds the registry (table generated by `python3 _ai/code-ids.py --legend`).

**Left for you (files the AI may not edit):**
1. `AGENTS.md` rule 11: replace "put the codes of the questions it serves" with: "put the themes it serves (T1 to T7) at the top and, if the document is one of a group (survey, interviews), point to the group's index card, which lists the questions. Update the Coverage check in `work/research-questions.md`." Keep the other rule 11 sentences.
2. `AGENTS.md` line 40 and `insights/_templates/_template-decision.md` line 16: remove the solution-code example "A4, P3" (it collides with an assumption and a principle).
3. `work/_templates/interview-synthesis.md` line 16: change the examples `P1, P2` to `I01, I02`.
4. `context/ethics-and-consent.md` line 50: change `P01`, `P02` to `I01`, `I02`.
5. Commit when you are ready: nothing is committed yet.
