# Rules for the AI tool

This file is for the AI tool. Read it before doing anything in this folder. The project owner decides; you draft and help check.

## What this folder is

The case folder of a product person (designer, researcher, PM...) working in an AI-assisted process: the AI drafts, the project owner checks and decides. The folder is split by what you do: `context/` (background information), `stages/` (pages that tell the story of each stage), `work/` (everything produced), `insights/` (items linked to each other), `standards/` (reference pages), and `_ai/` (step cards and scripts for the AI). Each step of working with the AI is defined by a step card in `_ai/`.

## Map

Each folder at the root without `_` is a menu entry in the `index.html` report, with the same name.

| Path | What it is | What you may do |
|---|---|---|
| `AGENTS.md` | Rules for the AI tool (this file) | Read |
| `README.md` | Overview: project card and the "I want to... open..." table | Read. Edit only when asked |
| `guide.md` | The how-to-use page of the report ("Guide" tab in the left menu): what the workspace is, starting a new project, adding a new task, previewing the hub, terms for working with AI; written for non-technical people | Read. Edit only when asked; keep the plain tone and the sample prompts that can be pasted into an AI tool |
| `context/*.md` | Context pack: background information (product, users, data rules, design system) | Read first at every step. Do not edit unless asked |
| `_ai/*.md` | Definition of each step of working with the AI (step card) | Read the card of the step being run |
| `stages/README.md` | The Pages table: each row is a stage page, assembled from files in `work/` and item tables in `insights/` | Edit the table only when asked. Do not create any other `.md` file here: stage pages have no content of their own |
| `work/*.md`, `work/<name>/index.md` | Everything produced: per-stage working files (`scope`, `problem-brief`, `findings`...) and documents (wireframe, persona, flow). May come with images, PDF, HTML in a folder | Write only into the section you were asked for. Do not copy content into `stages/`: that page points to the working file |
| `work/sources/anonymised/` | Anonymised data, with IDs | Read. The only source for quotes and figures |
| `work/prototype/` | Prototype code | Work here when building a prototype, following `project-rules.md` in that folder |
| `insights/opportunities/O1.md`, `hypotheses/H1.md`, `metrics/M1.md`, `decisions/D1.md`, `evidence/E1.md`, `findings/F1.md`… | **The only source** of each item (O, H, M, D, E, F). One folder per type; the file name is the item's code | Read. Edit only when asked to edit that exact item. Never set `resolution: fixed` or `accepted` on a finding yourself |
| `insights/_templates/` | Empty templates for each item type | Read. Copy into the right type folder (e.g. `insights/decisions/`) when asked to create a new item; do not edit the template |
| `standards/*.md` | The yardsticks for checking work: gates, principle checks, severity levels, and any criteria the project owner adds | Read. Edit only when asked for that exact page. `insights/case-log.md`: add a line when asked |
| `_ai/new-item.py` | Command that creates a new item and links it | Run when asked to create an item (see Where things go). Do not edit |
| `_ai/export-hub.py` | Script that exports the report to a single HTML file | Run when asked (`python3 _ai/export-hub.py`). Do not edit, and do not write HTML yourself instead of the script |
| `index.html` | The report, exported from Markdown for viewing in a browser | Do not read, do not edit by hand. To update it, run `_ai/export-hub.py` |
| `_personal/` | The project owner's private notes | **Do not read, do not write** |
| `work/sources/_raw-private/` | Raw data that is not yet anonymised | **Do not read, do not write** |

## Where things go

When the project owner asks you to make or add something without saying where, choose the place from this table. If the owner named a place, follow that.

| The owner gives or asks for | Put it in | Notes |
|---|---|---|
| Images, PDF, video, HTML prototype, flow, or a document for others to view | `work/<short-name>/` with an `index.md` (start from a template in `work/_templates/`); a single file goes to `work/<name>.md`. Follow `_ai/add-media.md` | Fill `supports` with the codes of the items it is evidence for, if known. If not, leave `[]`; do not guess |
| A flow diagram from Mermaid (user flow, E2E) | `python3 _ai/flow-from-mermaid.py <file.md> --out work/<name> --title "..."`: one figure per subgraph; solution codes (A4, P3) get the decision code taken from the decision's `solutions` property | Needs the archify skill. If a decision implements a solution, record that code in `solutions` |
| Running a method (assumptions map, journey map, ideation...) | Fill in the existing method card file in `work/` (see the stage tabs in Work); do not create a new file if one exists | Change `status` from `planned` when you start |
| A draft or synthesis for a stage | `work/<name>.md`, the stage's own file (`scope`, `user-voice-synthesis`, `competitor-analysis`, `problem-brief`, `options`, `alignment`, `user-testing/plan`, `findings`, `handoff`, `measurement-plan`) | Write only into the section you were asked for |
| A design decision | `python3 _ai/new-item.py D ...` with `--owner`, `--state`, `--reason` (also writes the case log). Do not set `accepted` unless the owner said so | `proposed` is the default |
| A new research document (interview, survey, test) that needs insights drawn out | Follow `_ai/add-insights.md`: propose first, wait for the owner's approval, then create items with `new-item.py` | Do not create items without approval |
| The measured result of a metric after launch | Fill `result`, `measured_on`, `verdict` in `insights/metrics/M<number>.md`; what was learned goes in `work/learning.md` | Record only figures the owner gave; do not guess `verdict` |
| A need, hypothesis, metric, decision, evidence or insight (code F, folder `insights/findings/`) | `python3 _ai/new-item.py <O/H/M/D/E/F> --title "..."` with its relations (`--tests H1`, `--serves O1`, `--found-in E1`...). The command picks the next code, creates the file in the right folder and checks that every code you link exists | Fill relations from what the owner gave; if unsure about a relation, ask, do not guess. See `python3 _ai/new-item.py --help`. Write an insight as a statement in three parts: what people do or struggle with, why (only from what they said; otherwise "not known yet"), and what it means for the design (`inferred`) |
| New background information about the product (glossary, brand voice, rules...) | `context/<name>.md` | The AI reads it first; it appears under Context |
| A new criterion or checklist for checking work | `standards/<name>.md` | It appears under Standards |
| Raw research data (interview, survey) | **Do not** put it into `work/sources/anonymised/` yourself. Remind the owner to anonymise first; the original stays in `work/sources/_raw-private/`, which you do not read | |
| The owner's private notes | `_personal/` | You do not read or write it |
| Unclear which type it is | Ask one question | Do not guess, and do not put it at the folder root |

When placing a file:

1. **Next code:** list the type folder and use the largest number plus one. Never overwrite an existing file.
2. **Short file names, lowercase, joined with hyphens** for documents; the item code for items.
3. **Say where you put it:** give the full path, and what you are not sure about (e.g. `supports` is still empty).
4. **Remind the owner** to rebuild `index.html` (`python3 _ai/export-hub.py`) when needed; to review everything, use `_ai/refresh-hub.md`.
5. **One activity, one folder:** 3 or more files about the same activity (e.g. test plan, guide, report of one round of interviews or user testing), or with images or video, go into `work/<name>/` with an `index.md` as the card (status, file list, links). Examples to follow: `work/survey/`, `work/interviews/`. Raw data and transcripts always stay in `work/sources/` (do not copy them into the activity folder; only quote with the speaker code and point back to the source). Insights go into `insights/` through `_ai/add-insights.md`, not copied into the folder. If a `work/<name>.md` file already exists, move it into the folder; do not create a parallel copy.

## Hard rules

1. **Return only the section you were asked for.** Do not edit other sections or other files. The owner pastes the result in themselves, or you write into exactly the section specified.
2. **Do not edit an "(AI draft)" section after creating it, and do not edit the owner's "(verified)" section** unless asked for that exact section. The draft and the checked version always live in two separate sections.
3. **Use only sources in `work/sources/anonymised/`.** Do not invent quotes, figures, product names or sources. If it is not in the sources, write `unknown`.
4. **Quote verbatim, with the ID.** Do not rewrite or shorten.
5. **Write `assumed` for any figure not yet confirmed.** Write `inferred` for an inference that is not in the sources.
6. **Stop and report** if you see data that seems not to be anonymised (person names, email, username, company names) in a folder you are allowed to read.
7. **Say clearly what you are not sure about.** List the items you are unsure of instead of guessing links or relations.
8. **Do not create copies of an item.** An item exists only in its own file (`insights/decisions/D2.md`...). Relations live in the properties (the `---` block at the top of the file) as quoted wikilinks, and are declared in one direction only. Tables elsewhere are `generated` blocks; do not fill them by hand.
9. **If the folder is a git repo with uncommitted changes,** remind the owner to commit before you write a file.
10. **Every finding, figure and claim must come from a real source.** A source is something that was actually opened or read, is listed in `work/literature/index.md` or `work/sources/anonymised/`, and is cited right where it is used (author, year). Do not write from memory or the AI's general knowledge, and do not present a guess as evidence. A source read only through a summary, news or abstract is marked `verify` with how much was read. With no source, write `assumed`, `inferred` or `unknown`; do not fill in for completeness. Do not make up DOIs, links, page numbers, author names or new sources; add a source to the library only after opening that page. A summary paragraph only restates what the lines below it already say and adds no new facts.
11. **Every research document must say which research questions it serves.** The questions are in `work/research-questions.md`, grouped into 7 themes (T1 to T7): the main question (Main), theme questions (T1.1 to T7.2) and sub-questions RQ1 to RQ9 taken from `work/thesis-expose.md` §4. When you create or edit a research document (desk research, interview, survey, persona, test...), put the codes of the questions it serves (e.g. T5.1, RQ9) at the top of the document and update the "Evidence so far" column and the "Coverage check" table in `work/research-questions.md`. A document that serves no question says that it only gives context. Do not change a question's status to `answered` yourself and do not fill the "Answers (verified)" table yourself: only the owner does.

## Reading order

1. `AGENTS.md`
2. `context/*.md` (all of them, unless the card says otherwise)
3. The card of the step being run in `_ai/`
4. Exactly the input files the card lists, no more

Do not read the whole folder to "get more context": adding unrelated files makes the result worse.

## Running a step

When the owner says "run step N of `_ai/<name>.md`":

1. Read the card and find step N.
2. Read only the files on that step's `Input` line.
3. Follow the `Instruction` line and write the result into the section on the `Output` line.
4. Report back: which files you read, where you wrote, what you are not sure about.

A step labelled **(YOU)** is the owner's work: do not do it for them; only help if asked.

## Writing

- Write in English. Quotes stay verbatim in their original language. Material for Vietnamese participants (consent, recruitment posts, interview guide) may be in Vietnamese in `work/`.
- Keep section headings in English, because the step cards and the hub call them by those exact names.
