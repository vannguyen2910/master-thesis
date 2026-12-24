# Project: P2P mentoring service (Master Thesis)

This file is the front page of the project. Fill in the **Project card** first, then use the "Where to start" table below to choose your next task.

## Project card

| | |
|---|---|
| Project name | P2P mentoring service (Master Thesis) |
| Business question (one sentence) | |
| Current stage | Setup / Discover / Define / Develop / Deliver |
| Project owner | |
| Stakeholders (product, business, engineering) | |
| Start date | |
| Last updated | |
| AI tools allowed for this project | |
| Agreement status | pending *(agreed / pending / not available)* |
| Data rules | See `context/data-rules.md` |

## Where to start

Choose what you want to do, then open the place in the middle column.

| I want to... | Open | Ask the AI to run |
|---|---|---|
| **Start a project:** record the product, users, data rules | `context/product-and-users.md`, then `context/data-rules.md` | |
| **Understand users and the market** (Discover) | `work/scope.md`, `work/user-voice-synthesis.md`, `work/competitor-analysis.md` | `_ai/user-voice-synthesis.md`, `_ai/competitor-analysis.md` |
| **Settle the problem worth solving** (Define) | `work/problem-brief.md` | |
| **Explore solutions, build a prototype** (Develop) | `work/options.md`, `work/alignment.md`, `work/prototype/` | |
| **Test and hand off** (Deliver) | `work/user-testing/` (plan.md, report.md), `work/findings.md`, `work/handoff.md`, `work/measurement-plan.md` | |
| **Record a decision** | `insights/decisions/` (one file per decision) and `insights/case-log.md` (one line) | `python3 _ai/new-item.py D` |
| **Add images, video, PDF or documents to the report** (wireframe, screenshot, persona, flow, prototype) | Drop them into a folder in `work/` (see the section on adding images, video and PDF in `work/README.md`) | `_ai/add-media.md` |
| **Evaluate a design against heuristics, rate severity** | `standards/principle-checks.md`, `standards/severity-levels.md` | |
| **Record an insight, or a usability problem found** | `insights/findings/` (one file per insight, code F; rate severity with `standards/severity-levels.md`) | `python3 _ai/new-item.py F` |
| **Check a gate** | `standards/gates.md` | `python3 _ai/export-hub.py` (automatic-check column) |
| **See progress and what needs another look** | `index.html`, the Overview section | |
| **Send the report to someone** | `index.html` (rename it, then send) | `_ai/export-hub.md` |
| **Add a reference page of your own** (glossary, brand voice...) | Drop a `.md` file into `standards/` | |

**Let the AI put things in the right place.** You do not need to remember folders: give an image, document or decision to the AI tool and say "add this to the project". `AGENTS.md` has a "Where things go" table so the AI can choose the place (images and documents go to `work/`, decisions to `insights/decisions/`...) and tell you where it put them. If it is not sure, it asks you one question.

## Folder map

```
p2p-mentoring-thesis/
├── README.md        OVERVIEW: project card and the "I want to... open..." table
├── index.html       the report: double-click to view it in a browser
├── AGENTS.md        rules for the AI tool (the tool reads it when you open the folder)
│
├── context/         CONTEXT    background: product, users, rules, design system
├── stages/          STAGES     one page per stage, built from work/ and insights/
├── work/            WORK       everything produced: working files, wireframes, prototype, personas, research sources
├── insights/        INSIGHTS   needs, hypotheses, decisions, evidence, insights (findings/), metrics (one folder per type)
├── standards/       REFERENCE  gates, principle checks, severity levels, case log
│
├── _ai/             step cards and scripts for the AI (you rarely open these)
└── _personal/       private notes, never given to the AI
```

**One rule to remember: each folder without `_` is a menu entry in the report, with the same name.** Folders with `_` are not in the report.

### Report menu ↔ folder

The `index.html` report shows a "Folder" and "Add new" line at the top of each section, and "Source file" at the bottom of each page, so from the report you always know where a file lives.

| Report section | Folder | What is in it | To add something new |
|---|---|---|---|
| **Overview** | `README.md` | Project card, progress, things to review (calculated) | Edit `README.md` and the source files, then rebuild the report |
| **Context** | `context/` | Product, users, data rules, design system | Drop a `.md` file into the folder |
| **Stages** | `stages/` | One page per stage, built from `work/` and `insights/` (you do not write here) | Add a row to the Pages table in `stages/README.md`: choose the files in `work/` and the item tables to show |
| **Work** | `work/` | Everything produced: working files, wireframes, prototype, personas, flows | Drop a file into the folder, or make a subfolder (with `index.md`) and drop images, PDF, video into it |
| **Insights** | `insights/` (`opportunities/`, `hypotheses/`, `decisions/`, `evidence/`, `findings/`, `metrics/`) | Items linked to each other | Run `python3 _ai/new-item.py`: it asks one question at a time, picks the next code and links the relations for you |
| **Standards** | `standards/` | Yardsticks for checking: gates, principle checks, severity levels | Drop a `.md` file into the folder |

## Rules

1. **Anonymise before pasting into an AI tool.** Raw data stays in `work/sources/_raw-private/`.
2. **The AI returns one part at a time, and you paste it in yourself.**
3. **The AI draft and your checked version live in two separate places.** The difference between them is the AI's error rate.
4. **Write `assumed` for any figure that is not confirmed.**

## Keeping the project up to date

- **New decision:** run `python3 _ai/new-item.py D` (it creates the file in `insights/decisions/` and writes a line to `insights/case-log.md`).
- **New information:** edit the item file or working file, then rebuild `index.html` (ask the AI to run `python3 _ai/export-hub.py`; it also updates the item tables in `stages/`).
- **Before a big change:** save a checkpoint (commit) or copy the folder as a `-backup`.
- **Sending it to others:** copy `index.html` out and rename it (e.g. `onboarding-redesign-report.html`).
