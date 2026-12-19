# Competitor research: skill gaps and Mobbin screens

> **For agentic workers:** use superpowers:executing-plans. Steps use checkboxes.

**Goal:** Add mobile/app screens for the competitors (from Mobbin) and fix the gaps in the `competitor-research` skill so the next run needs no manual fixing.

**Spec:** the owner's message of 2026-12-19; `AGENTS.md` (hard rules 3, 10, 11); `work/competitors/README.md`.

## Blocker (decide first)
The Mobbin connector returned: "Mobbin MCP requires a paid plan." Nothing was fetched. Pick one path before Task 2:
- **A. Paid Mobbin plan:** I search and download via the connector (`image_url`, downloaded at once because links expire in 30 days).
- **B. Owner's own Mobbin login:** the owner opens Mobbin in a browser and exports or screenshots; I log and tie back. Downloading needs the owner's yes per file.
- **C. Skip Mobbin:** the owner captures phone screens from the real apps (checklist rows 5 to 10 are already written for this).

## Gaps found in the skill (read 2026-12-19)
1. `SKILL.md` points to `../toolkit/...` paths and `build-report.py`; this workspace uses `_ai/` and `python3 _ai/export-hub.py`.
2. Step 2 says one `work/competitors/index.md`; the workspace now has `README.md` + one folder and `index.md` per competitor + `board/` + `evidence.md`. The skill describes none of this.
3. No method for mobile/app screens or for third-party libraries (Mobbin): no field for source link, licence limit, app version.
4. Checklist covers 5 products; Clarity.fm and italki (in `evidence.md`) have no screen rows.
5. `README.md` is stale and self-contradicting: "Plan only; nothing has been captured" vs the log; rule 1 "crop or blur" vs the owner's no-blur decision.
6. `lessons.md` has only 2026-11-20 entries; later findings (blocked sites, board fix) are not there.

## Tasks
### Task 1: Fix the skill (repo `/Users/winnie.nguyen/Developer/skills`)
- [ ] Edit `plugins/product-workspace/skills/competitor-research/SKILL.md`: paths to `_ai/`, new folder layout, a Step "Mobile and library screens".
- [ ] Add `references/mobbin-method.md`: search per product and row, download file, name `NN-feature-product-app.png`, log source `mobbin_url`, date, "Mobbin, internal use only", app version `unknown` unless shown.
- [ ] Add dated lessons to `references/lessons.md`. Commit (do not push).

### Task 2: Capture (after the blocker is decided)
- [ ] Add rows/columns for Clarity.fm and italki to `work/competitors/README.md` checklist (owner confirms the product list).
- [ ] For each product and rows 3 to 10 on iOS: search, look at each image, keep only screens that show what the row asks; no real-person screens without the owner's no-blur decision applying.
- [ ] Save to `work/competitors/<product>/`, add one log row per file in `README.md` and the product's `index.md`; tick `✔ M`.
- Expected: every new file has a row; unseen rows stay `☐` or `unknown`.

### Task 3: Tie back and rebuild
- [ ] Link new screens to claims in `work/competitor-analysis.md` (only sections asked), mark `stated`/`inferred`.
- [ ] Fix README stale lines (Gap 5). Run `python3 _ai/export-hub.py`; check the board.
- [ ] Remind the owner to commit; the folder has unrelated uncommitted work.

## Review focus
- Mobbin screens are other companies' images: internal evidence only, not thesis figures (rule in README).
- Mobbin shows app UI of the date it was captured, not today's: log that, never write "currently".
- Do not mix with the uncommitted competitor-move changes already in git status.
