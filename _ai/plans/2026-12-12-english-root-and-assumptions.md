# English Root Files and Assumptions Map Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the root files English-only, then finish the assumptions map.

**Architecture:** Translate the three hand-written root files in place, keeping their structure, then rebuild the report. Score the assumptions map from sources already in the repo, with the owner approving the scores before they are written.

**Tech Stack:** Markdown, `_ai/build-report.py` (run through `_ai/export-hub.py`).

**Spec:** Owner's request of 2026-12-12: "1. Change all files on root folder to english, no more Vietnamese. 2. Work on the Assumptions map."

## Global Constraints

- Scope of translation: `AGENTS.md`, `README.md`, `guide.md`. `index.html` is generated; never edit it by hand. Files in subfolders are out of scope, except `work/assumptions-map.md`.
- Translate, do not rewrite: no rule, row, link, path, command or sample prompt is added or dropped.
- File names, section headings the hub and step cards rely on, status values (`assumed`, `inferred`, `unknown`, `verify`) and question codes stay as they are.
- AGENTS.md hard rules 3, 4, 10: only real sources; quotes stay verbatim in their original language.
- Do not read `_personal/` or `work/sources/_raw-private/`.
- Other uncommitted work is in the repo (competitor folders, `index.html`). Do not stage, move or revert it. Commit only if the owner says so, naming files explicitly.

## Review Focus

- The report build reads `README.md` rows: `Project name` and `Agreement status` must still be picked up (Task 4).
- A link, path or command changes during translation (Tasks 1 to 3, structure check).
- A "never" or "only when asked" rule in `AGENTS.md` gets weaker in English (Task 1, read-through).
- `AGENTS.md` still tells the AI to write in Vietnamese, so Vietnamese comes back (Task 1).
- An Evidence score is raised without a source, for example from the 28 survey responses that are not yet in `work/sources/anonymised/` (Task 5).

## Checks used by Tasks 1 to 3

Vietnamese check (expected output: `0`), with `F` set to the file:

```bash
python3 -c "import re,sys;print(len(re.findall('[ăâđêôơưàảãạằắẳẵặầấẩẫậèẻẽẹềếểễệìỉĩịòỏõọồốổỗộờớởỡợùủũụừứửữựỳỷỹỵáíóúý]',open(sys.argv[1]).read().lower())))" "$F"
```

Structure check (expected: the two output lines are identical):

```bash
for src in <(git show HEAD:$F) $F; do python3 -c "import re,sys;t=open(sys.argv[1]).read();print([len(re.findall(p,t,re.M)) for p in (r'^#',r'^\|',r'^\`\`\`',r'^\s*(?:-|\d+\.) ',r'\]\(')], len(set(re.findall(r'\`[^\`\n]*[/.][^\`\n]*\`',t))))" $src; done
```

A difference in the last number is acceptable only where a backticked sample contained Vietnamese words.

---

### Task 1: `AGENTS.md` in English

**Files:** Modify: `AGENTS.md`

- [ ] **Step 1:** Translate the whole file.
- [ ] **Step 2:** In `## Writing`, replace the language rule with: "Write in English. Quotes stay verbatim in their original language. Material for Vietnamese participants (consent, recruitment posts, interview guide) may be in Vietnamese in `work/`." Keep the rule that section headings stay in English.
- [ ] **Step 3:** Run both checks with `F=AGENTS.md`.
- [ ] **Step 4:** Read the diff rule by rule: all 11 hard rules present, each prohibition still a prohibition.

### Task 2: `README.md` in English

**Files:** Modify: `README.md`

**Interfaces:** Produces the labels `Project name` and `Business question (one sentence)` in the Project card, and keeps the row label `Agreement status`.

- [ ] **Step 1:** Translate the whole file with those exact labels.
- [ ] **Step 2:** Run both checks with `F=README.md`.

### Task 3: `guide.md` in English

**Files:** Modify: `guide.md`

- [ ] **Step 1:** Translate, keeping the front matter keys and every fenced sample prompt as a fenced block that can be pasted into an AI tool. Keep the tone plain, for non-technical readers.
- [ ] **Step 2:** Menu names in the text must match the report: Overview, Context, Stages, Work, Insights, Standards, Guide.
- [ ] **Step 3:** Run both checks with `F=guide.md`.

### Task 4: Rebuild and check the report

**Files:** Regenerate: `index.html`

- [ ] **Step 1:** Run `python3 _ai/export-hub.py`. Expected: exit 0; no new warnings other than "supports is empty".
- [ ] **Step 2:** Open `index.html` in the built-in browser. Overview shows the project name and the agreement status `pending`; Guide tab is in English and its Copy buttons appear.
- [ ] **Step 3:** Leave `index.html` uncommitted: it also contains the uncommitted competitor work. It will still show Vietnamese from subfolder pages; report that.

### Task 5: Finish the assumptions map

**Files:**
- Modify: `work/assumptions-map.md`
- Read: `context/product-and-users.md`, `work/scope.md`, `work/research-questions.md`, `work/thesis-expose.md`, `work/competitor-analysis.md`, `work/competitors/evidence.md`, `work/literature/index.md`

**Scales:** Importance if wrong: 1 (minor) to 5 (the thesis concept fails). Evidence: 1 (none) to 5 (several real sources agree). Test first: Importance 4 or 5 and Evidence 1 or 2.

- [ ] **Step 1:** Propose in chat, without writing to the file: a score for each of the 9 rows, each Evidence score above 1 with its source (author or document, year, `verify` if only an abstract or official page was read).
- [ ] **Step 2:** In the same proposal, offer these missing rows for approval: (a) the problem is matching and enablement, not lack of supply; (b) mentor-choice criteria differ between hard and soft skills (RQ2); (c) Business: mentees will pay for matched mentoring; (d) Business: mentors will accept a platform fee.
- [ ] **Step 3:** Check every "Test with" entry against methods the research plan really has (`work/research-questions.md`); flag any row whose method does not exist, such as mentee interviews if none are planned.
- [ ] **Step 4:** **Stop for the owner's approval.**
- [ ] **Step 5:** Write the approved table in English, with the columns `Assumption | Group | Importance (1-5) | Evidence (1-5) | Source of score | Test with | Question`, followed by a `## Test first` list. Translate the rest of the file to English. Put the question codes served at the top (AGENTS.md rule 11).
- [ ] **Step 6:** In `work/research-questions.md`, add an "Assumptions map (1.x)" row to "Coverage check" with those codes. Change no status and leave "Answers (verified)" alone.
- [ ] **Step 7:** Run the Vietnamese check on `work/assumptions-map.md` (expected `0`), then `python3 _ai/export-hub.py` (exit 0).
- [ ] **Step 8:** Ask whether to turn the "Test first" rows into hypotheses with `_ai/new-item.py H`. Create none without a yes.
