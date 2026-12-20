# English-first project, context introduction, learning-curve card and system-map research: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make English the primary language of every file and the hub, give the Context library a clear introduction (Challenge and Context, Reframing the Problem), add a Learning Curve model card to Discover, and research which other system-map methods would strengthen the research.

**Architecture:** A read-only checker (`_ai/check-language.py`) defines "English-first" and proves a translation kept codes, links and structure; translation then runs folder by folder against it. The context pages and two Discover cards are Markdown files that the hub already picks up (`context/*.md`, `work/*.md`); one small change to `_ai/build-report.py` orders the new context pages first and names them in the lede.

**Tech Stack:** Python 3 (stdlib), Markdown, the existing hub build (`python3 _ai/export-hub.py`), the `archify` / `diagram-design` skills only if the owner picks a map to draw (Task 6).

**Spec:** This plan has no separate spec. The binding rules are `AGENTS.md` (hard rules 1 to 11, "Writing" section) and the request below, given by the owner on 2026-12-20:
1. In Discover, add one more work about the Learning Curve System / Model.
2. All files and the hub use English as the primary language.
3. The Context library must clearly introduce (a) Challenge and Context and (b) Reframing the Problem.
4. Research whether other system maps exist that would make the research stronger.

## Global Constraints

- `AGENTS.md` "Writing": "Write in English. Quotes stay verbatim in their original language. Material for Vietnamese participants (consent, recruitment posts, interview guide) may be in Vietnamese in `work/`." So the Vietnamese post, the consent text and the participant-facing interview script stay Vietnamese. Nothing under `work/sources/` is touched (hard rules 3 and 4).
- `AGENTS.md` "Writing": "Keep section headings in English, because the step cards and the hub call them by those exact names." Translation never renames a heading the hub or a script looks up (see Review Focus 4).
- Hard rule 10: every figure and claim comes from a source that was actually opened and is in `work/literature/index.md`; a source read only through a summary is marked `verify` with how much was read. No made-up DOIs, page numbers or authors. The two web searches run while writing this plan returned snippets only, so everything they name is a lead, not a source.
- Hard rule 11: each new research document names the questions it serves at the top, and `work/research-questions.md` "Evidence so far" and "Coverage check" are updated; the AI never sets a question to `answered`. Per `standards/code-ids.md`, a group of cards names themes and points to one list.
- Hard rules 1 and 2: AI-written pages say `status: "draft"` and carry an "AI draft" note; never set `status: "verified"`. The owner's wording is translated, not rewritten.
- `_personal/` and `work/sources/_raw-private/` are not read or written.
- `AGENTS.md`, `guide.md`, `README.md` and `insights/_templates/` are edited only because the owner asked for "all files". They are already English or are translated here word for word; any rule change goes into `work/code-ids-review.md`-style notes for the owner, not into the rule text.
- Commit only when the owner says so (the tasks below end with a commit step that the executor skips until asked).

## Review Focus

1. **A translation silently drops a code, a link or a table row.** Expected: `check-language.py --compare HEAD` fails when the set of code IDs, link targets, headings or front-matter keys differs between the old and new file. Pinned in Task 1 (test) and used in Tasks 2 to 4.
2. **Participant-facing Vietnamese gets translated.** Expected: the Vietnamese post in `work/survey/posts.md`, the consent wording and the interview script keep Vietnamese, fenced by `<!-- lang:vi -->` … `<!-- /lang:vi -->`; the checker ignores only those blocks. Pinned in Task 1.
3. **A verbatim quote is translated.** Expected: any quote with a source ID (S0xx, I0x) keeps its original language. Pinned in Task 1 (a quoted line containing an ID is skipped by the language check and compared byte for byte).
4. **Hub or scripts stop finding a heading or label that was Vietnamese.** Expected: `python3 _ai/export-hub.py` keeps 47 warnings or fewer and no new "missing section" warning; the four Vietnamese lines in `_ai/build-report.py` and the one in `_ai/new-item.py` already accept the English alternative. Pinned in Task 2 (build step).
5. **The learning-curve card or the map research cites something nobody opened.** Expected: every citation in the two new cards has a row in `work/literature/index.md` with a read-depth note, else it is written `unknown` or `verify`. Pinned in Tasks 4 and 5 (grep check in the step).

## File Structure

| File | Action | Responsibility |
|---|---|---|
| `_ai/check-language.py` | Create | Report Vietnamese lines outside allowed blocks; `--compare REF` checks a translation kept codes, links, headings, front-matter keys; `--selftest` |
| `README.md`, `work/README.md`, `stages/README.md`, `context/*.md`, `standards/*.md`, `insights/README.md`, `insights/case-log.md`, `insights/_templates/*.md`, `work/_templates/*.md`, `work/sources/README.md` | Modify | Translate to English (Task 2) |
| `_ai/*.md` (step cards, hub docs) | Modify | Translate to English (Task 3) |
| `work/*.md`, `work/interviews/*.md`, `work/user-testing/plan.md` | Modify | Translate to English, keep fenced Vietnamese (Task 3) |
| `context/challenge-and-context.md`, `context/reframing-the-problem.md` | Create | The two introduction pages (Task 4) |
| `_ai/build-report.py` | Modify (`cfirst` list near line 494, Context `lede` near line 2571) | Show the two pages first and say what they are |
| `work/learning-curve.md` | Create | Discover card on learning-curve models (Task 5) |
| `work/system-map-methods.md` | Create | Researched comparison of other system-map methods (Task 6) |
| `work/literature/index.md`, `work/research-questions.md`, `work/research-log.md` | Modify | Rows for new sources, coverage, log entries |
| `_ai/build-report.py` `METHOD_ORDER` | Modify | Add `"system-map"`, `"learning-curve"`, `"system-map-methods"` after `"stakeholder-map"` so the cards sit in Discover order |

---

### Task 1: Language checker

**Files:**
- Create: `_ai/check-language.py`

**Interfaces:**
- Produces: `vietnamese_lines(text: str) -> list[int]` (1-based line numbers with Vietnamese diacritics, skipping `<!-- lang:vi -->` blocks, fenced code, and lines containing a source ID matched by `\b[SI]\d{2,3}\b` inside a quote); `signature(text: str) -> dict` with keys `codes` (sorted list of IDs from `_ai/code-ids.py` `CODE`), `links` (sorted link targets), `headings` (list of `#` lines count by level), `keys` (front-matter keys); `compare(old: str, new: str) -> list[str]` (differences, empty when equal); CLI `python3 _ai/check-language.py [--compare REF] [paths…]`, exit 1 on any finding; `--selftest`.
- Consumes: `CODE` from `_ai/code-ids.py` (load with `importlib`, as `_ai/rename-code.py` does).

- [ ] **Step 1: Write the failing selftest** in `_ai/check-language.py` (`selftest()` before any implementation). Cases: (a) `"Hello\nXin chào các bạn\n"` → `vietnamese_lines == [2]`; (b) the same line inside `<!-- lang:vi -->…<!-- /lang:vi -->` → `[]`; (c) inside a fenced code block → `[]`; (d) `'> "tôi muốn học" (S012)'` → `[]`; (e) `compare` returns a message naming `RQ1` when a translation drops it, one naming a link target when `[x](a.md)` becomes `[x](b.md)`, one naming `title` when a front-matter key is missing, and `[]` for an identical-structure translation.
- [ ] **Step 2: Run it.** `python3 _ai/check-language.py --selftest` → Expected: fails with `NameError: name 'vietnamese_lines' is not defined`.
- [ ] **Step 3: Implement** the four functions and the CLI. Diacritic test: reuse the character class from the audit in this plan's session (`[ăâđêôơưàáạảãèéẹẻẽìíịỉĩòóọỏõùúụủũỳýỵỷỹ]`, case-insensitive). `--compare REF` reads the old text with `git show REF:<path>`; paths default to every `*.md` outside `_personal/`, `work/sources/`, `work/literature/notes/`, `.claude/`, `.obsidian/`, `_ai/plans/`.
- [ ] **Step 4: Run it.** `python3 _ai/check-language.py --selftest` → Expected: `selftest ok`.
- [ ] **Step 5: Baseline.** `python3 _ai/check-language.py | tail -1` → Expected: a count near 52 files (the audit counted 52 files with more than 3% Vietnamese letters). Save the file list to the scratchpad; Tasks 2 and 3 work through it.
- [ ] **Step 6: Commit** (only when the owner asks): `git add _ai/check-language.py && git commit -m "Add language checker"`.

### Task 2: Translate the Context, Standards, templates and root pages, and check the hub

**Files:**
- Modify: `README.md`, `stages/README.md`, `work/README.md`, `work/sources/README.md`, `context/README.md`, `context/product-and-users.md`, `context/open-questions.md`, `context/accessibility-rules.md`, `context/data-rules.md`, `context/design-system-notes.md`, `context/glossary.md`, `context/ethics-and-consent.md` (only the English-primary parts; consent wording for participants stays Vietnamese inside lang blocks), `standards/*.md`, `insights/README.md`, `insights/case-log.md`, `insights/_templates/*.md`, `work/_templates/*.md`

**Interfaces:**
- Consumes: `check-language.py` (Task 1).

- [ ] **Step 1: Fence the allowed Vietnamese.** In `context/ethics-and-consent.md` wrap participant-facing consent wording in `<!-- lang:vi -->` blocks; leave other pages unfenced. Run `python3 _ai/check-language.py context/ethics-and-consent.md` → Expected: only non-consent lines listed.
- [ ] **Step 2: Translate each file in the list** to plain English, keeping: front-matter keys and values the hub reads (`type`, `stage`, `status`, `order`, `supports`, `hub`), every code ID and link target, every table column count, and every heading the scripts name. Terms keep one fixed English word across files (record them in `context/glossary.md`: for example "Giai đoạn" is "stage", "bản nháp" is "draft"). Headings that are already English stay as they are. Verbatim Vietnamese quotes with IDs stay.
- [ ] **Step 3: Check each batch.** `python3 _ai/check-language.py --compare HEAD <files>` → Expected: no output and exit 0; then `python3 _ai/check-language.py <files>` → Expected: no output.
- [ ] **Step 4: Rebuild.** `python3 _ai/export-hub.py 2>&1 | grep -E "^Warnings|Traceback"` → Expected: `Warnings (47)` or fewer and no Traceback. `python3 _ai/code-ids.py --selftest` and `python3 work/survey/check-report.py` still print `selftest ok` and `report ok`.
- [ ] **Step 5: Commit** (when asked): one commit, message "Translate context, standards and templates to English".

### Task 3: Translate the AI step cards and the Work pages

**Files:**
- Modify: `_ai/*.md` (all step cards and hub docs, including `how-the-hub-works.md`, `export-hub.md`, `refresh-hub.md`, `add-insights.md`, `add-media.md`, `competitor-analysis.md`, `user-voice-synthesis.md`, `README.md`), `work/scope.md`, `work/options.md`, `work/alignment.md`, `work/findings.md`, `work/handoff.md`, `work/measurement-plan.md`, `work/learning.md`, `work/problem-brief.md`, `work/user-voice-synthesis.md`, `work/interviews/{guide,plan,index}.md`, `work/user-testing/plan.md`
- Modify: `_ai/build-report.py`, `_ai/new-item.py`: leave the Vietnamese-or-English regexes as they are (they already accept English); remove nothing.

**Interfaces:**
- Consumes: `check-language.py`.

- [ ] **Step 1: Fence the Vietnamese that must stay**: in `work/interviews/guide.md` and `work/interviews/plan.md` the questions read aloud to participants and the consent script; in `work/survey/posts.md` the Vietnamese post (already allowed by AGENTS.md; add the fence markers, do not translate).
- [ ] **Step 2: Translate** the remaining Vietnamese to English with the same rules as Task 2 Step 2. The step cards keep the section names the hub uses (`Input`, `Instruction`, `Output`).
- [ ] **Step 3: Check.** `python3 _ai/check-language.py` → Expected: no output (whole project clean). `python3 _ai/check-language.py --compare HEAD` → Expected: no output.
- [ ] **Step 4: Rebuild and compare.** `python3 _ai/export-hub.py` → Expected: `Warnings (47)` or fewer. Open the hub in the preview, list every top-level view, and confirm no Vietnamese text remains (`grep -c "[ăâđêôơư]" index.html` is allowed only for the fenced Vietnamese blocks, so spot-check the count against the fence list).
- [ ] **Step 5: Commit** (when asked): "Translate AI step cards and work pages to English".

### Task 4: Context introduction pages and hub ordering

**Files:**
- Create: `context/challenge-and-context.md`, `context/reframing-the-problem.md`
- Modify: `_ai/build-report.py` (`cfirst`, Context `lede`), `context/README.md`, `work/research-questions.md` (Coverage), `work/research-log.md`

**Interfaces:**
- Consumes: sources already in the folder: `work/thesis-expose.md` §1 to §2 and §6, `context/product-and-users.md`, `work/survey/results.md` and `insights/findings/F1.md` to `F4.md` only for figures they already state, `work/pestel/*` for the Vietnam context.
- Produces: context page ids `challenge-and-context` and `reframing-the-problem`, shown first in the Context view.

- [ ] **Step 1: Write the failing check.** In the scratchpad write `check_context.py`: parse `index.html`; assert the first two cards in `#v-context` have ids `challenge-and-context`, `reframing-the-problem`, and that the lede contains the words "Challenge and Context" and "Reframing the Problem". Run it → Expected: fails (pages do not exist).
- [ ] **Step 2: Draft `challenge-and-context.md`** (front matter `type: "generic"`, `stage: "Setup"`, `status: "draft"`, a one-line `summary`). Sections, each paragraph traceable to a named source: **The challenge** (supply and demand exist; the gap between them, from exposé §1); **Who is affected** (mentors, mentees; point to `product-and-users.md`, do not copy it); **Why now** (exposé §2 figures with their citations: WEF 39% by 2030, Gloat 2026, 360iResearch 2026); **The Vietnam lens** (what PESTEL and the survey establish, with the table or figure they already carry); **What is unknown** (list with `assumed`/`unknown`). Under 700 words, plain headings, the AI-draft note and "Questions served" line (themes only) at the top.
- [ ] **Step 3: Draft `reframing-the-problem.md`** in the same format. Sections: **The first framing** ("not enough mentors / hard to find one", exposé §1); **What the evidence changes** (short, transactional engagements treated as a symptom of mismatch, exposé §1; the survey figures that support or contradict it, citing `F1` to `F4` and `work/survey/report.md` table numbers, reporting contradictions as such); **The reframed problem** as one sentence in the form of the thesis question, copied from exposé §4 (not reworded); **How-might-we** prompts clearly marked `inferred`; **What would change the frame** (what result from interviews would reverse it). The owner decides the final frame, so state the two or three candidate framings side by side where the sources allow more than one, without choosing.
- [ ] **Step 4: Hub ordering.** In `_ai/build-report.py` put `"challenge-and-context", "reframing-the-problem"` at the start of the `cfirst` list and change the Context `lede` to: "Start with the challenge and the reframed problem, then the product, rules, design system and open questions." Update `context/README.md` table accordingly (English).
- [ ] **Step 5: Run the check.** `python3 _ai/export-hub.py && python3 <scratchpad>/check_context.py` → Expected: exit 0. `python3 _ai/check-language.py context/` → no output. Warnings still 47 or fewer.
- [ ] **Step 6: Rule 11 bookkeeping.** Add the pages to "Evidence so far" and "Coverage check" in `work/research-questions.md` as context-only (they answer nothing); add a research-log entry "Context introduction pages (AI draft)". The owner marks nothing `answered`.
- [ ] **Step 7: Commit** (when asked): "Add Challenge and Context and Reframing the Problem pages".

### Task 5: Learning curve card in Discover

**Files:**
- Create: `work/learning-curve.md`
- Modify: `_ai/build-report.py` (`METHOD_ORDER`), `work/literature/index.md`, `work/research-questions.md`, `work/research-log.md`

**Interfaces:**
- Consumes: `_ai/` hub card rules (`stage: "Discover"` puts it in Discover; `METHOD_ORDER` orders it).
- Produces: card id `learning-curve`.

**Open question for the owner (does not block the draft):** "Learning Curve System / Model" can mean (a) the quantitative learning curve (Wright 1936, Ebbinghaus 1885, the experience curve), (b) stage models of skill acquisition (Dreyfus), or (c) learner-support models (Vygotsky's zone of proximal development, Kram's mentoring phases, Lave and Wenger on legitimate peripheral participation). The draft compares all three families in one table and marks which mentoring questions each can inform; the owner then names the one to build on. The first web search lead list (snippets only, `verify`): Dreyfus model summary on pressbooks.pub/mentoring; a medical-education paper on learning curves at PMC10696298; a Wikipedia article on the learning curve.

- [ ] **Step 1: Write the failing check.** `grep -c "learning-curve" index.html` after a rebuild → Expected: `0`.
- [ ] **Step 2: Read the sources before citing.** Open and read, with the depth noted in `work/literature/index.md` (new rows with tier, `verify` if only an abstract or summary was read): the PMC paper above; one primary or textbook source per model family (Ebbinghaus 1885 or a faithful translation; Wright 1936; Dreyfus and Dreyfus 1980 report; Vygotsky 1978 ch. 6; Kram 1983 on mentoring phases; Wenger 1998, already in the exposé). Anything not opened stays out of the card or is marked `verify`. Create literature notes under `work/literature/notes/` in the existing format.
- [ ] **Step 3: Draft `work/learning-curve.md`** (`type: "generic"`, `stage: "Discover"`, `status: "draft"`, `summary`, `takeaways`). Sections: **Purpose** (why a learning-curve view matters: the exposé treats short engagements as the symptom, so the question is how long guidance must last for progress); **Models compared** (Table: model, what the curve or stage shows, what it assumes, evidence base and read depth, where it informs the service, limits); **What it would change in the service** (session cadence, handover between stages, when a mentee needs a different mentor) each marked `inferred`; **What we can test** (link to assumption rows and survey or interview questions that could show a curve-like pattern, e.g. retrospective accounts of how long a relationship lasted); **Unknown** list. "Questions served" line names the themes (expected T3 and RQ2); update `work/research-questions.md` coverage as context-only until the interviews run.
- [ ] **Step 4: Order and rebuild.** Add `"learning-curve"` to `METHOD_ORDER` after `"stakeholder-map"`. `python3 _ai/export-hub.py` → Expected: `grep -c "learning-curve" index.html` is at least `1`, the card sits under Discover, warnings 47 or fewer.
- [ ] **Step 5: Citation check.** Run `python3 - <<EOF` (inline, in the step) that reads every `(Author, Year)` in the card and asserts each author appears in `work/literature/index.md` → Expected: no missing author.
- [ ] **Step 6: Commit** (when asked): "Add learning-curve card to Discover".

### Task 6: Research other system-map methods

**Files:**
- Create: `work/system-map-methods.md`
- Modify: `work/literature/index.md`, `work/research-log.md`, `_ai/build-report.py` (`METHOD_ORDER`)

**Interfaces:**
- Consumes: current `work/system-map.md` (a four-flow table and one figure built from PESTEL and the stakeholder map) and `work/stakeholder-map.md`.

**Candidate list to research (leads from one standard web search plus method names the project already uses; each must be opened and read before it is rated):**
- Systemic Design Toolkit (Namahn, shiftN; its rich context map, actors map, system map, intervention steps).
- Causal loop diagram (the system-map research protocol on Cambridge Core lists it for systemic-design research).
- Actor and domain mapping (University of Manchester Synergistics toolkit).
- Miro Systems Mapping Toolkit (framing, mapping, reflecting).
- Methods named in the project but not yet used as maps: ecosystem map, value-network analysis, rich picture, Platform Design Toolkit, Wardley map (supported by the `diagram-design` skill), service blueprint (in the exposé's theory section).
- Web search found no verified source for the last five yet: they stay `unknown` until opened.

- [ ] **Step 1: Write the failing check.** `grep -c "system-map-methods" index.html` after rebuild → Expected: `0`.
- [ ] **Step 2: Research with sources actually opened.** For each candidate, open at least the toolkit page, paper or book chapter; record in `work/literature/index.md` the source, tier and read depth (`verify` for summary-only). Use `WebSearch` in "extended" mode only if a candidate has no usable page after the standard search.
- [ ] **Step 3: Draft `work/system-map-methods.md`** (`stage: "Discover"`, `status: "draft"`). Sections: **What the current system map covers and misses** (from `work/system-map.md`: flows only, no feedback loops, no boundaries, trust flows thin); **Methods compared** (Table: method, what it shows that the flows table does not, evidence read and depth, effort, research question it would strengthen, verdict `build`, `consider` or `skip`); **Recommendation** (at most two to build, with the reason each strengthens a named question); **Not found** (candidates with no opened source). Questions served: `Main` and themes T1 and T2 as context; coverage updated as context-only.
- [ ] **Step 4: Decision gate.** Stop and ask the owner which of the recommended maps to build. Only then, for each pick: write the map content as a table or Mermaid file in `work/system-map-<name>/`, render it with the `archify` skill or `_ai/flow-from-mermaid.py`, link it from `work/system-map-methods.md`, and add a row to the research log. If the owner picks none, the card is the deliverable.
- [ ] **Step 5: Order and rebuild.** Add `"system-map-methods"` to `METHOD_ORDER` after `"learning-curve"`. `python3 _ai/export-hub.py` → Expected: `grep -c "system-map-methods" index.html` is at least `1`, warnings 47 or fewer.
- [ ] **Step 6: Final checks.** `python3 _ai/check-language.py` → no output; `python3 _ai/code-ids.py --selftest` → `selftest ok`; `python3 work/survey/check-report.py` → `report ok`.
- [ ] **Step 7: Commit** (when asked): "Add system-map methods research".

## Self-review (run while writing)

- **Spec coverage:** request 1 → Task 5; request 2 → Tasks 1 to 3 (plus the skills repo, see below); request 3 → Task 4; request 4 → Task 6. No gaps.
- **Not in this plan:** the skills repo `/Users/winnie.nguyen/Developer/skills/plugins/product-workspace` generates the Vietnamese templates for new projects. Translating those templates is a separate piece of work in another repository; propose it after Task 3 so new projects start English-first.
- **Proportion:** the code is small (one checker, one `build-report.py` edit); most of the plan is documents, so tasks specify structure, checks and sources, not text.
- **Risk to confirm with the owner before Task 2:** translating `status: "verified"` pages. The repo has none at the moment (the survey cards are `done`); if one appears, translate only when the owner confirms.
