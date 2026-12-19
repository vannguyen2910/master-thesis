# Assumptions and Research Questions Link Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every research question that rests on a belief has an assumption to test it.

**Architecture:** Keep one link, in one direction: the `Question` column of `work/assumptions-map.md` points at question codes. Do not add an assumption column to `work/research-questions.md`, so the two files cannot drift apart (same idea as AGENTS.md hard rule 8).

**Tech Stack:** Markdown, `_ai/export-hub.py`.

**Spec:** Owner's question of 2026-12-12: "should assumption and research question be connected together?"

## Global Constraints

- English. Scales, columns and `A<number>` IDs stay as in `work/assumptions-map.md`; next free ID is A14.
- Scores above 1 need a source (AGENTS.md rule 10). Question statuses and "Answers (verified)" stay untouched.
- Remind the owner that the repo has uncommitted changes before writing (rule 9).

## Review Focus

- A score is raised from desk research that does not test the assumption (Task 1).
- A question that only describes or validates gets a forced assumption (Task 1).
- The coverage row in `research-questions.md` lists codes that the map no longer has (Task 2).

## Current gap

No assumption covers T2.1, T3.4, T7.1, RQ5, RQ7 or T6.1. The last three need none: RQ7 asks you to describe mentor profiles, and RQ5 and T6.1 are answered by testing the prototype.

### Task 1: Propose three assumptions

**Files:** Read: `work/competitor-analysis.md`, `work/pestel/index.md`, `work/research-questions.md`

- [ ] **Step 1:** Show these in chat and stop for approval:

| # | Assumption | Group | Importance | Evidence | Test with | Question |
|---|---|---|---|---|---|---|
| A14 | Learners trust a mentor without formal credentials when the platform shows other signs of ability | Solution | 5 | 1 | Mentee interviews, survey | T2.1 |
| A15 | A fit questionnaire with AI suggestions finds a better mentor than browse and search alone | Solution | 3 | 1 | Concept test, usability test | T3.4 |
| A16 | Vietnam conditions (payment, trust, regulation, access) change the model compared with the global baseline | Business | 3 | 2 (desk research only, `inferred`) | Vietnamese interviews, survey by country | T7.1 |

### Task 2: Write the approved rows

**Files:** Modify: `work/assumptions-map.md`, `work/research-questions.md`

- [ ] **Step 1:** Add the approved rows with a `Source of score` cell. If A14 keeps importance 5 and evidence 2 or lower, add it to `## Test first`; update the count in `summary` and the "Research questions served" line.
- [ ] **Step 2:** In the "Assumptions map (1.x)" coverage row, add the new codes.
- [ ] **Step 3:** Run `python3 _ai/export-hub.py`. Expected: a `Written:` line, no traceback.
- [ ] **Step 4:** Ask whether A14 should become a hypothesis. Create none without a yes.
