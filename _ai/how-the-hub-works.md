# How the Hub Works

The hub is where the project records **what it decided and why**. Every design decision is linked back to the user need behind it, so anyone can ask "why did we do this?" and trace the answer.

The word "hub" here is the common name for both the project's body of content and the `index.html` report that displays it. This page has two parts: **Reading the hub** for everyone, and **Updating the hub** for the person who keeps it.

---

# Đọc hub

## Where to view the hub

Double-click `index.html` in the project folder: it opens in the browser, with nothing to install. The left menu has six entries, each matching a folder of the same name:

| Entry | Folder | What you see |
|---|---|---|
| **Overview** | `README.md` | Where the project stands: the number of items of each type, the gates, the places that need review (warnings), and how far decisions are linked back to needs |
| **Context** | `context/` | What the product is, who the users are, the data rules, the design system |
| **Stages** | `stages/` | The project's story by stage: scope, evidence, problem brief, the solution directions, findings, handoff. Assembled from files in `work/` and items in `insights/`, not written separately |
| **Work** | `work/` | Everything produced in the project: working files, competitor analysis, persona, survey, wireframe, prototype |
| **Insights** | `insights/` (`opportunities/`, `hypotheses/`, `decisions/`, `evidence/`, `findings/`, `metrics/`) | All the linked items. You can filter, search, and view them as Cards, a Tree or a Cross-check table |
| **Standards** | `standards/` | The yardsticks for checking: gates, principle checks, severity levels |

## The six item types

| Type | What it is | Example |
|---|---|---|
| **Opportunity** | A user need or difficulty, with evidence. Not a feature | "Travellers want to plan in one place" |
| **Hypothesis** | What the team believes is true, with how it will be known to be right or wrong | "One-tap saving gets information into the plan faster" |
| **Decision** | A specific design choice, with its reason | "Open the Explore tab in Near Me mode" |
| **Evidence** | A test or study that checks a hypothesis, with its result | "Usability test with 8 people" |
| **Metric** | A number that shows whether a hypothesis is right or wrong | "80% of users complete the task without help" |
| **Insight** (code F) | What people do or struggle with, why, and what it means for the design. Also used for a usability problem found in a test, with a severity (0 to 4) | "There is no way to invite someone outside the list" |

The right reading chain is: **Opportunity → Hypothesis → Decision**, and **Evidence** checks the hypothesis, measured by a **Metric**. From the Evidence, an **Insight** shows which problem came to light and which decision it affects.

## A few things to know when reading

- **The ⚠ sign** means that place needs review, not that it is an error. It could be a decision not yet linked to any need, a hypothesis with no test, or evidence that is only a plan.
- **assumed** is a figure nobody has confirmed. Do not treat it as fact.
- **Evidence labelled Simulated or Planned** is not yet evidence from real users. The hub labels it so you are not misled.
- **An item whose `state` is `shipped`, `superseded` or `dropped`** is hidden by default in Insights. Turn on "Show closed items" to see it again.
- **Sharing:** send the `index.html` file (renamed so it is recognisable, for example `onboarding-redesign-report.html`), not the whole folder.

---

# Cập nhật hub

This part is for the person who keeps the hub.

## Folder structure

```
(the project's root folder)
├── README.md              Overview: the project card, and the source of the Overview page in the report
├── context/               background information: product, users, rules, design system
├── stages/                stage pages built from work/ and insights/
│   └── README.md          the Pages table: each row is a page, in report order
├── work/                  everything produced: working files, wireframes, prototypes, personas...
│   ├── README.md          how to add documents, images, video, PDFs
│   ├── sources/           research data (anonymised/ and _raw-private/)
│   └── prototype/
├── insights/
│   ├── opportunities/     O1.md, O2.md ...   one file per item, one folder per type
│   ├── hypotheses/  metrics/  decisions/  evidence/  findings/
│   ├── _templates/        empty templates for each item type (copy into the type folder)
│   └── traceability.base  tables by item type, used when opened in Obsidian
├── standards/             gates, principle checks, severity levels, case log, and this page
├── _ai/                   step cards and scripts for the AI
└── _personal/             private notes
```

The decision log is in `insights/case-log.md`, and the principles (P1 to P10) are in `standards/principle-checks.md`.

## Principle: each piece of information is written in one place

**Each item is its own file, and that file is the only source.** Every summary table in the hub (cross-check, warnings, item list, gate status, the tables on the stage pages) is built by `export-hub.py` from the item files, `gates.md` and the files in `work/`. You do not fill them in by hand and you do not copy an item anywhere else. To change a decision, edit that decision's file, then ask the AI to update the tables.

| You write | The report builds (do not edit by hand) |
|---|---|
| Item files (`O*.md`, `H*.md`, `M*.md`, `D*.md`, `E*.md`, `F*.md`) | The cross-check table, the Warnings and the item list |
| Working files in `work/` (scope, problem brief, options, findings, learning...) | The stage pages in the Stages section |
| The status of each check in `standards/gates.md` | The Gates table and the gate line at each stage |
| Your verdict in `work/alignment.md` | The Outcomes table on the Learning page |

## Tạo một item

1. Copy a file from `insights/_templates/` into the folder of the matching type (for example `insights/decisions/`).
2. Name the file with the next code (for example `D4.md`). A code is unique across the whole hub; the first letter shows the type: O, H, M, D, E.
3. Fill in the information at the top of the file and a few lines of description.

The information at the top of the file (between the two `---` lines) is the only place that records **the relations between items**. A relation is written in one direction only, from the later item back to the earlier one:

| Type | What to fill in | Points to |
|---|---|---|
| Opportunity | `title`, `rank`, `evidence` | a quote code or a source |
| Hypothesis | `title`, `serves`, `metric` | Opportunity, Metric |
| Metric | `title`, `status`, `baseline`, `measured_by` | a value |
| Decision | `title`, `tests`, `follows`, `pulls_against` | Hypothesis, principle |
| Evidence | `title`, `tests`, `measures`, `participants`, `result`; optional `status` (`planned` if not yet run) and `participants_type` (`simulated` if not real people) | Hypothesis, Metric |
| Insight | `title`, `severity` (0 to 4), `principle`, `found_in`, `affects`, `resolution` (`open`, `fixed`, `accepted`, `deferred`) | Principle, Evidence, Decision |

How to write a relation:

```
---
type: "decision"
title: "Add a progress bar to the checklist"
tests:
  - "[[H1]]"
follows:
  - "[[principle-checks|P1]]"
pulls_against:
  - "[[principle-checks|P8]]"
---
```

Rules:

1. **Write each link as `"[[H1]]"`**, with the quotation marks and two pairs of square brackets. For a principle, write `"[[principle-checks|P8]]"`.
2. **If there is none yet, write `[]`.** Do not delete the line.
3. **In Obsidian you do not need to type it by hand:** click that field, type `[[`, choose the file.
4. A decision that goes against a principle gets `pulls_against`, with the reason for accepting it in the description.
5. If it cannot be confirmed yet, write `assumed`.

The reverse direction (which hypothesis serves this opportunity, which evidence this hypothesis has) is **not written into the file**: the report infers it and shows it in the "Linked from" section.

## Themes and state (optional)

When the hub has many items, these two fields help filter. They work for every item type:

| Field | Value | Effect |
|---|---|---|
| `area` | a word you choose, for example `onboarding`, `pricing` | Filters by theme in Insights. An item with no `area` always shows, even when you filter |
| `state` | `active` (default), `proposed`, `accepted`, `shipped`, `superseded`, `dropped` | `shipped`, `superseded`, `dropped` are hidden by default in Insights and no longer raise warnings. `proposed` and `accepted` are used for decisions: proposed, then accepted |

## Tài liệu (artifact)

Items say **what was decided and why**. Documents are **what was made** behind the decisions: competitor analysis, persona, survey results, user flow, prototype, test report. Each document has its own page in the Work section and is linked to the items it supports.

How to add a document is in `work/README.md`. A document points back to the original working file instead of copying the content, so a piece of information lives in only one place.

## Adding images, video, PDF

Drop an image, video or PDF into a folder in `work/`, or insert an image in the middle of a page with `![description](path)`. The report recognises the format by itself; details and warnings are in `work/README.md`.

## Mỗi lần cập nhật

1. Create or edit the item files of the stage you are working on.
2. Write the narrative part of the stage page, from the checked version. Do not put the AI's draft on the hub.
3. Cập nhật status trong `gates.md`.
4. Ask the AI tool to update the hub (see below) to rebuild the tables and warnings.
5. Read the warnings, decide on each, and record the verdict in `alignment.md`.
6. Add a line to `../insights/case-log.md`.
7. Rebuild `index.html` so others can see the new version.

## Asking the AI to review the hub

Save a checkpoint first (a commit in GitHub Desktop, or copy the folder into a `-backup` copy), then tell the AI tool:

> Run `_ai/refresh-hub.md` (review where items are unlinked or missing).

This step only returns a list of the problems found; it writes to no file. After running it, compare a few rows of the table with the item files to make sure the AI has not inferred a wrong relation.

To rebuild `index.html`, ask the AI tool to run `python3 _ai/export-hub.py`. To see changes as soon as you save a file, run `python3 _ai/serve-hub.py` (details in `_ai/export-hub.md`).

## Decisions, rank and the outcome loop

Three groups of information help the hub answer "why" and "what was the result". All are optional, but the report reminds you when they are missing:

| Item | Property | Meaning |
|---|---|---|
| Decision | `owner`, `decided_on`, `state` | Who is responsible, the date of the decision, and whether it is `proposed` or `accepted`. An `accepted` decision with no `owner` is flagged |
| Opportunity | `rank`, `impact`, `confidence`, `rank_reason` | The rank with its reason: the impact (`high`/`medium`/`low`), how certain the evidence is, and one or two sentences of explanation |
| Metric | `target`, `result`, `measured_on`, `verdict` | The success threshold, the measured result, the date measured, and the conclusion: `pending`, `met`, `missed`, `inconclusive` |

After launch, fill `result` and `verdict` in the metric file, then open the **Learning** page in Stages: the Outcomes table links each metric back to the hypothesis and opportunity behind it, and a `missed` metric marks the opportunity "to revisit". The written part (what was learned, which opportunities to reopen) you write in `work/learning.md`.

## What the report checks by itself

The report does not only display; it also cross-checks the parts against each other:

- **Gates:** for the checks that data can answer (1b, 2a, 2c, 2d, 3b, 3c, 4a, 4b), the "Automatic check" column on the Gates page shows whether the data passes yet. The status you set is still yours; if you set `passed` while the data does not pass, the report shows a warning.
- **Insights:** an unresolved level 4 blocks handoff, an unresolved level 3 needs a decision, and the affected decision is also marked.
- **Case log:** the codes mentioned in the Items column must exist, and each decision should have at least one line in the log. A code becomes a link.

## Gates

The four gates and checks 1a to 4d are in [`gates.md`](../standards/gates.md). For each check, set the status to `open`, `passed` or `failed`. **Do not rename a check, only change its status.** A gate is `passed` when all checks are `passed`, `failed` when any check is `failed`, and `open` otherwise.

## Common mistakes

| Lỗi | Cách sửa |
|---|---|
| Editing an automatic table by hand | The next update overwrites it. Edit the item file and ask the AI to update again |
| Copying an item onto a stage page or working file | Only link to the item file; do not copy the content |
| Two items sharing one code | Change one item to a new code, and rename the file too |
| A code in the file that does not match the file name | Change it to match |
| A link that points to a file that does not exist | Create the missing item file, or fix the code |
| Writing a relation at both ends | Keep it at the `serves` / `tests` / `follows` end and delete the other end |
| A decision with `tests: []` | Link it to a hypothesis, or cut it. Record it in the verdict in `alignment.md` |
| `[[ ]]` links that cannot be clicked on GitHub | As designed: only Obsidian turns them into links. Use the `index.html` report to share |

## Notes

- The hub is private by default. How to let others view it is in `guides/04-share-your-hub.md` in the workspace root folder.
- P1 to P10 are Nielsen's 10 usability heuristics. Add your organisation's own principles from P11 onward in `standards/principle-checks.md`.
- The hub works with any tool that can open the whole folder: an AI coding tool, VS Code or Obsidian. Obsidian adds Graph view and Backlinks (see `guides/05-obsidian.md`).
