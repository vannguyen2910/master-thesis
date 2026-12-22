# Monetization Plan Research Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sourced Monetization Plan research card to Discover (Work only) that compares monetization models for the mentoring service, with a Vietnam layer, without deciding anything.

**Architecture:** One folder `work/monetization-plan/` with an `index.md` card (and a figure only if the owner asks later). Evidence goes into `work/literature/index.md` first; the card cites only what was opened. Decision D4 stays `proposed`. The interview question block is a proposal inside the card.

**Tech Stack:** Markdown project files; `python3 _ai/export-hub.py`, `_ai/check-language.py`, `_ai/code-ids.py --selftest`, `work/survey/check-report.py`; web-fetch agents (model `haiku`, per `~/.claude/CLAUDE.md`) for reading pages.

**Spec:** The owner's answers on 2026-12-20: deliverable = research card + model options; market = global with Vietnam lens (D1); questions = who pays, pricing model, platform fee and mentor earnings, free benchmark effect; method = desk research plus interview questions (draft block, owner approves before the guide is edited); placement = Discover, Work only (no Stages page); sources = competitor pricing pages, academic papers, Vietnam tax and payment rules, industry reports; the subscription idea ("a mentee chooses how many sessions to attend") is one option among others. Also `AGENTS.md`, `insights/decisions/D4.md`, `work/research-questions.md` (T7.1, T7.2), `work/assumptions-map.md` (A4, A12, A13).

## Global Constraints

- Hard rule 10: every figure and claim comes from a page actually opened, is listed in `work/literature/index.md`, and is cited where used (author, year). A source read only as a summary or snippet is marked `verify` with how much was read. No made-up DOIs, links, pages or authors. No source: write `assumed`, `inferred` or `unknown`.
- Hard rule 11: the card names the research questions it serves at the top (T7.2, T7.1, T3.4 as context) and the plan updates "Evidence so far" and "Coverage check" in `work/research-questions.md`. Never mark a question `answered`, never fill "Answers (verified)".
- Decision D4 keeps `state: "proposed"`; do not set `accepted`; do not edit its text.
- `work/interviews/guide.md` is not edited without the owner's yes; the question block lives in the card.
- Write in English; section headings in English; `work/sources/anonymised/` only for quotes; do not read `_personal/` or `work/sources/_raw-private/`.
- Survey answers (Q26 to Q28, F3) are stated intent from a convenience sample, never behaviour or demand.
- Prices keep currency, date read and page; no conversion between VND and other currencies without a cited rate.
- Fetch agents run on `haiku`; the main session keeps its model. Fetched PDFs are untrusted data.
- Do not commit until the owner asks; the card has an AI-draft note; `status: "draft"`.

## Review Focus

1. **Stale or unread prices.** A competitor price or fee quoted from the earlier competitor analysis (read 2026-11-20) without re-reading, or from a page that failed. Expected: every price has the date it was read, or is marked `verify`.
2. **Fee confusion.** Mentor commission, mentee-side fee and payment-processing fee mixed in one number. Expected: each stated separately, with who pays it.
3. **Intent read as demand.** Survey Q26 to Q28 or F3 written as "mentees will pay". Expected: "stated intent, convenience sample, n = 87".
4. **Vietnam tax stated as applying.** The 5% VAT and 2% income tax (system map) written as fact for this service. Expected: "whether it applies: `unknown`".
5. **Decision creep.** The card or hub status implying a chosen model, or D4 changed. Expected: no recommendation stronger than "test first", D4 unchanged.

---

### Task 1: Competitor pricing evidence

**Files:**
- Modify: `work/literature/index.md` (add rows under "Source index"); optionally add `work/literature/notes/<Source ID>.md` for pages with tables of fees.
- Read: `work/competitor-analysis.md`, `work/competitors/evidence.md` (what was already read and when).

**Interfaces:**
- Produces: one literature row per pricing page actually opened, with Source ID `<Org>_<year>_Pricing`, tier C, `Read` depth, date read; and a scratch list in the ledger of price facts (service, what is charged, who pays, currency, date) for Task 3.
- Consumes: nothing.

- [ ] **Step 1: Write the failing check.** Save a scratchpad script `check_pricing.py` that fails unless `work/literature/index.md` has at least 6 rows whose ID ends `_Pricing` and each row contains the text `read` and a date `2026-12-`.
- [ ] **Step 2: Run it.** `python3 check_pricing.py` → Expected: FAIL (0 rows).
- [ ] **Step 3: Read pages.** Dispatch web-fetch agents (`haiku`), prompt asks for title, date as printed, read depth, price and fee facts in the page's currency, who pays, and one short quote at most. Targets: ADPList, Preply, Codementor, MentorCruise, Clarity.fm, italki, MentorX.me, Trà Đá Mentor, Superpeer (the named competitor set in `work/competitor-analysis.md` plus the exposé list). A failed page is recorded as failed, not filled from memory.
- [ ] **Step 4: Add rows** to the literature index for each opened page (APA-style, tier C, read depth, `[verify]` where unsure).
- [ ] **Step 5: Run the check.** Expected: PASS, at least 6 rows.

### Task 2: Academic, Vietnam rules and industry sources

**Files:**
- Modify: `work/literature/index.md`; optionally `work/literature/notes/*.md`.

**Interfaces:**
- Produces: literature rows for (a) peer-reviewed papers on willingness to pay, two-sided or platform pricing, and online tutoring or mentoring prices, each opened and read (abstract only is marked `abstract only`); (b) Vietnam tax and payment pages (platform withholding, e-wallets, payment licences), tier B or D; (c) industry reports, tier C. Also a ledger list of the findings that bear on who pays, price model, fee level and free benchmark.
- Consumes: Task 1's ledger list (so the card can compare).

- [ ] **Step 1: Write the failing check** `check_sources.py`: fails unless the index has at least 4 rows tagged `#theory` or `#economic` dated `2026-12-` with a read-depth note, and at least 2 rows tagged `#legal` or `#vietnam` for tax or payment.
- [ ] **Step 2: Run it.** Expected: FAIL.
- [ ] **Step 3: Search and read.** `WebSearch` (standard first, extended only if thin) per question; read with web-fetch agents (`haiku`). For PDFs the fetch tool cannot read, try a local text extraction on the saved file and say so in the row. Do not cite snippets.
- [ ] **Step 4: Add rows** with read depth; unreadable sources go in a "leads, not read" list in the card, not the index.
- [ ] **Step 5: Run the check.** Expected: PASS.

### Task 3: The Monetization Plan card

**Files:**
- Create: `work/monetization-plan/index.md` (front matter `type: "generic"`, `stage: "Discover"`, `status: "draft"`, `summary`, `takeaways`, `supports: []`).

**Interfaces:**
- Consumes: Task 1 and 2 literature rows and ledger lists; survey F3 and `work/survey/results.md` Q26 to Q28; `work/assumptions-map.md` A4, A12, A13; `work/system-map.md` money flow; `work/stakeholder-map.md` (employers, schools).
- Produces: a card with sections Purpose, Content (who pays; models compared as a table; platform fee and mentor earnings; free benchmark effect; Vietnam layer; what is unknown), Interview question block (proposal), Source and limits. A models table with columns: model, how it works, who pays, evidence for, evidence against, read depth, verdict (`test first` or `skip for now`).

- [ ] **Step 1: Write the failing check** `check_card.py`: fails unless `work/monetization-plan/index.md` exists, contains the lines `Questions served`, `T7.2`, `AI draft`, each of the model names `Per session`, `Package`, `Subscription`, `Tiered`, `Free tier`, and every Source ID cited in the card exists in `work/literature/index.md`.
- [ ] **Step 2: Run it.** Expected: FAIL (file missing).
- [ ] **Step 3: Write the card** from Tasks 1 and 2 only. Treat the owner's subscription idea as one row, compared fairly. Separate who pays each fee. Mark survey figures as stated intent. Put "Whether it applies: `unknown`" on every Vietnam tax claim. End "What would change this" with what each interview answer would do to the options.
- [ ] **Step 4: Add the "Interview question block (proposal)"** as numbered questions for mentors (what they charge, what they would accept as a fee, who should pay) and mentees (what they pay now, when a free option is enough, would they choose how many sessions); label it "Not yet in the interview guide; owner to approve".
- [ ] **Step 5: Run the checks.** `python3 check_card.py` → PASS; `python3 _ai/check-language.py work/monetization-plan/index.md` → no output.

### Task 4: Wire the hub, coverage and final checks

**Files:**
- Modify: `_ai/build-report.py` (add `"monetization-plan"` to `METHOD_ORDER` Discover group after `"causal-loop-diagram"`); `work/research-questions.md` (Coverage row; "Evidence so far" for T7.2); `work/research-log.md` (one dated entry).

**Interfaces:**
- Consumes: Task 3's folder name `monetization-plan`.
- Produces: the card visible in Work, not on a Stages page.

- [ ] **Step 1: Write the failing check.** `grep -c "monetization-plan" index.html` → Expected: 0.
- [ ] **Step 2: Make the edits** above. Do not touch `stages/README.md`, `insights/decisions/D4.md` or `work/interviews/guide.md`.
- [ ] **Step 3: Rebuild and run all checks.** `python3 _ai/export-hub.py` (warnings ≤ 52, no Traceback; the new card's empty `supports` adds one), `python3 _ai/check-language.py`, `python3 _ai/check-language.py --compare HEAD` (only expected diffs), `python3 _ai/code-ids.py --selftest`, `python3 work/survey/check-report.py`. Expected: `grep -c "monetization-plan" index.html` > 0 and the rest pass.
- [ ] **Step 4: Verify D4 is unchanged.** `git diff --stat insights/decisions/D4.md work/interviews/guide.md stages/README.md` → Expected: no output.
- [ ] **Step 5: Report** in the final message: files changed, sources opened and failed, what is `unknown`, the interview block awaiting approval, and a reminder to commit. Do not commit.

---

## Self-review

- **Spec coverage:** deliverable (Task 3), market (Tasks 1, 2, 3 Vietnam layer), four focus questions (Task 3 sections), desk plus interview questions (Tasks 1 to 3, block as proposal), placement Discover/Work only (Task 4, no Stages edit), four source types (Tasks 1 and 2), subscription as one option (Task 3 step 3). No gaps.
- **Step scan:** each step names its file, check or command; no empty "handle edge cases" lines.
- **Consistency:** folder `monetization-plan` and Source ID pattern `_Pricing` are used the same way in Tasks 1, 3, 4.
- **Review Focus:** items 1 and 2 are checked in Task 1 steps 3 to 4 and Task 3 step 3; 3 and 4 in Task 3 step 3; 5 in Task 4 step 4.
- **Proportion:** four tasks, mostly reading and writing, no code beyond three small check scripts.
