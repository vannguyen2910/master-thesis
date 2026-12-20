# Workflow: Export the Hub

Export the hub as **one self-contained HTML file** to view in a browser and send to stakeholders, with no AI tool or other software needed to read it.

*Status: draft.*

| | |
|---|---|
| When | When you need to view the hub in a browser, or send it to someone |
| Before | Save the files you just edited. The tables are rebuilt on every run, so no other step is needed |
| Lệnh | `python3 _ai/export-hub.py` |
| Output | `index.html` ở gốc case folder |

## Why a script, not the AI

Turning Markdown into HTML is a deterministic transformation. The script gives the same result every time, invents no content, sends data nowhere, and uses none of your AI allowance. The AI tool can only **run the command** for you.

## What goes into the report, and what does not

| Có | Không |
|---|---|
| `README.md`, `context/`, `stages/`, `work/`, `insights/`, `standards/` | Sections with "(AI draft)" in the heading, `work/sources/` |
| Mọi file item (O, H, M, D, E) | `_personal/`, `work/sources/`, `AGENTS.md`, `_ai/*.md` |
| `insights/case-log.md`, `standards/principle-checks.md` | `_ai/how-the-hub-works.md` (a guide for the writer) |

"How to fill" blocks are left out of the report. Links to files outside the report appear as dotted-underline text and cannot be clicked.

## How the report is organised

| Mục trong menu | Chứa |
|---|---|
| **Overview** | Item counts by type, the status of the four gates, the alignment table, the warning list |
| **Stages** | The pages by stage (the narrative part); click a card to open the page |
| **Work** | One card per artifact; click to open the page: summary, key points, figures, a prototype that runs, external links, and the items it supports. Filter by stage and type |
| **Insights** | One card per item (O, H, M, D, E), with search and a filter by type; the **Tree** button switches to the view **Opportunity > Hypothesis > Decision / Test / Metric** |
| **Standards** | Gates, principle checks, severity levels |

Items are not in the left menu but in the Insights section, so the report still works with dozens of items. An item not linked to any opportunity is gathered separately at the bottom of the tree.

**The alignment table and the warnings in the report are computed by the script** from the relation lines in the item files (the properties `serves`, `metric`, `tests`, `measures`, `follows`, `pulls_against`), from nowhere else, so they always match the item files.

Each item has its own trace (for example O1 › H1 › D2) and a **"Referenced by"** section, because item files declare relations in one direction only.

## Sending to others: the lean bundle

The report is a folder: `index.html` plus the files it uses (images, HTML prototypes...). To send it, make a lean copy:

```
python3 _ai/export-hub.py --bundle gui-stakeholder --zip
```

The bundle holds only `index.html` and **exactly the files the documents declare** (`media:` or dropped in the artifact folder). It does not hold raw working files, `_raw-private/` or `_personal/`. Images are referenced, not embedded in the HTML, so `index.html` stays light.

## Team version: see the AI drafts too

A working file keeps two sections: `(AI draft)` and `(verified)`. By default the report **hides** every section with `AI draft` in the heading. When you need to see them again (for example to measure the AI's error rate):

```
python3 _ai/export-hub.py --team
```

This version folds the drafts away and marks them "not verified". **Do not send the `--team` version outside.**

## Step 1: Export

**Who:** YOU (or the AI tool, only to run the command)
**Input:** `README.md`, `context/`, `stages/`, `work/`, `insights/`, `standards/`
**Output:** `index.html` ở gốc case folder

```
python3 _ai/export-hub.py
```

The script prints the number of pages, the number of items, and the problems (broken links, IDs that do not match the file name, the number of places that still hold sample data).

**Failure sign:** A `!` line about a broken link or an ID that does not match.

## Step 2: Check before sending

**Who:** YOU
**Input:** file HTML vừa xuất
**Output:** none

Open the file in the browser and check:

- [ ] The black "sample data or unfilled places" bar at the top of the Overview is gone
- [ ] No sample content or empty places remain
- [ ] The agreement status is correct
- [ ] No confidential information or personal data (read every page; the report holds only the hub, but you are the one who wrote the hub)
- [ ] Opened it on another device

**Failure sign:** You send the report while the black bar is still at the top of the page.

## Naming

The file is always named `index.html` and sits at the root of the case folder, as the **home page of the hub**: double-click to open. The template already ships a copy built from sample data, so you can see the hub from day one. Each time you edit the hub, rebuild so the home page matches the new content.

**When sending to others,** copy the file out and rename it so it is recognisable, for example `onboarding-redesign-report-2026-10-11.html`. A file named `index.html` alone in a recipient's inbox says nothing about its content. You can also create the version to send directly with `python3 _ai/export-hub.py --out file-name.html`.
