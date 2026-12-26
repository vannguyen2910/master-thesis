# Work

This folder is **where everything produced in the project lives together**: the working file of each stage (`scope.md`, `problem-brief.md`, `findings.md`...), and the documents (competitor analysis, persona, wireframe, prototype, user flow...).

Each file, or folder with an `index.md`, here becomes a card in the **Work** section of the `index.html` report, and is linked to the items it is evidence for (opportunity, hypothesis, decision, evidence, metric). From a decision the reader can click through to the document behind it, and back. Sections with "(AI draft)" in the heading are hidden from the report.

Two subfolders do not become cards: `sources/` (research data, including `_raw-private/`, which is never given to the AI) and `original-docs/` if present. A subfolder becomes a card only when it has an `index.md`.

## Reading order

The report builds the **Work** page from this table: the groups, the order of the cards, which pages sit inside another card, and the "Read before", "Read next" and "Used by" links on each page. To change any of it, edit the table and rebuild the report. No file has to move.

| Group | Question | Document | Inside | Read before |
|---|---|---|---|---|
| Start here | What is the thesis about, and what does it ask? | `thesis-expose.md` | | |
| Start here | | `research-questions.md` | | `thesis-expose.md` |
| Write the paper | How does it all become the thesis? | `paper-writing/` | `paper-writing/structure.md` | `thesis-expose.md`, `research-questions.md` |
| 1. Frame | What do we believe the problem is? | `scope.md` | | `thesis-expose.md` |
| 1. Frame | | `lean-ux-canvas.md` | | `scope.md` |
| 2. Look outside | What is already out there? | `pestel/` | | `research-questions.md` |
| 2. Look outside | | `competitor-analysis.md` | `competitors/evidence.md` | `thesis-expose.md` |
| 2. Look outside | | `analytics-review.md` | | `competitor-analysis.md`, `survey/` |
| 2. Look outside | | `semantic-search-analysis.md` | | `competitor-analysis.md`, `survey/` |
| 3. Map the service | Who is involved, and what moves between them? | `stakeholder-map.md` | | `scope.md`, `pestel/` |
| 3. Map the service | | `system-map.md` | `rich-picture/`, `causal-loop-diagram/`, `system-map-methods.md` | `stakeholder-map.md`, `pestel/` |
| 4. Ask people | What do mentees and mentors say and do? | `survey/` | `survey/report.md` | `research-questions.md`, `pestel/` |
| 4. Ask people | | `interviews/` | `interviews/plan.md`, `interviews/guide.md`, `user-voice-synthesis.md` | `research-questions.md`, `lean-ux-canvas.md` |
| 4. Ask people | | `field-observation.md` | | `interviews/` |
| 4. Ask people | | `diary-studies.md` | | `interviews/` |
| 5. Make sense | What does it mean for the service? | `learning-curve/` | | `survey/` |
| 5. Make sense | | `monetization-plan/` | | `competitor-analysis.md`, `system-map.md`, `survey/` |
| 5. Make sense | | `assumptions-map.md` | | `pestel/`, `competitor-analysis.md`, `survey/` |
| Reference shelf | Look things up here; no need to read in order. | `research-timeline.md` | | |
| Reference shelf | | `research-log.md` | | |
| Reference shelf | | `literature/` | | |
| Reference shelf | | `thesis-brief/` | | |
| Reference shelf | | `research-process-map/` | | |

- **Question** is shown once per group, from the group's first row.
- **Inside** lists pages that open from the card and have no card of their own. The other pages in a document's own folder are added after them by themselves.
- A document that is not in the table still appears, under its stage. In a stage that has groups, documents with `status: planned` are folded under "Not started".
- The "Read 1 of 11" numbers are only the reading order. They are not the step numbers (1.1 to 1.5) of `research-timeline.md`.

## Adding a file or document

Choose your situation:

| You have | What to do |
|---|---|
| One text file (`.md`) | Put the file in the `work/` folder, for example `competitor-analysis.md` |
| Several files: images, PDF, HTML, video | Create a subfolder in `work/` (for example `user-flow/`), add an `index.md` that describes it, then **drop the files into that folder** |
| Content that already lives elsewhere in the project (for example `work/sources/`) | Create a `.md` file here and use `source:` to point to that file, so the content is not copied twice |
| A Figma, Miro or Notion link... | Write the link into the document (see "External links" below) |

The easiest way: **start from a template in the `_templates/` folder** (copy it out and rename it). Or ask the AI tool: *"Create a persona document from the template in `work/_templates/`."*

The document type is **free**: you can use a type such as `journey-map` or `brand-guidelines`, and the report still shows it normally.

## Adding images, video, PDF

The report recognises the format by the file extension, **so you need no configuration**. There are two ways, depending on whether you want the media to be a document of its own or to sit in the middle of a page.

### Way 1: Drop it into a document's folder (recommended)

1. Create the folder `work/<short-name>/`, for example `work/wireframes/`.
2. Drop the images, video and PDFs into it.
3. Add an `index.md` file (copy from a template in `_templates/`) with a `title` and a `type`.

Done. The report builds a document page with a **card in the Work section**, the first image as the cover, and every file in the folder shown on the page. You can ask the AI tool to do all three steps: *"Add these images to the project as a wireframe document."*

| You drop in | The report shows |
|---|---|
| `.png` `.jpg` `.jpeg` `.gif` `.webp` `.svg` `.avif` `.bmp` | An image grid; click to see the full size. **The file name becomes the caption** |
| `.mp4` `.webm` | A video player right on the page |
| `.pdf` | A card with an open button; add `embed: true` to view it right in the page |
| `.html` (prototype, flow) | An "Open in new tab" card; add `embed: true` to run it right in the page |
| `.csv` | A table (first 40 rows) |
| `.xlsx` `.docx` `.pptx` and other files | An attachment card with an open button |

**Naming tip:** the file name becomes the caption (`2-discover.png` shows "2 discover") and images are ordered by name, so put a number at the start of the name (`1-`, `2-`, `3-`) to control the order.

### Way 2: Put an image in the middle of a page

In any page or item (a stage page, decision, evidence, finding), write:

```
![Image description](path/to/image.png)
```

The path is counted **from the file you are writing in**. For example in `insights/decisions/D4.md`, an image at `work/wireframes/3-plan.png` is written `![Plan screen](../../work/wireframes/3-plan.png)`. Video is inserted with the same syntax (`![demo](../../work/flow/demo.mp4)`). For PDF and HTML, use an ordinary link or Way 1.

### Files the report does not take

- Files in `_personal/` or `work/sources/_raw-private/` (the private zone): ignored.
- Files outside the project folder: not packaged. Copy them into the project folder.

### The report will warn you when something is wrong

A warning appears right on the document page (and in the output when building the report) if: a file is not found, an image is heavier than 2.5 MB (compress it under 2 MB), the browser cannot display the format (`.heic`, `.tiff`, `.psd`, `.fig`: export to PNG or JPG), or a `.mov` video (export to `.mp4`).

## Drafts written by the AI

A working file has two parts: **(AI draft)** is the version the AI originally wrote, **(verified)** is the version you have checked. By default the report **hides** every section with "AI draft" in the heading, so viewers only see checked content. There is a mode for the working team that shows the draft sections folded away and marked "not verified". Do not send that version to outsiders.

## Sending the report to others

Ask the AI tool: *"Export a report package for stakeholders, with a zip file."* The AI creates a tidy folder that holds only `index.html` and exactly the files the documents use. This package **does not contain** raw working files, raw data that has not been anonymised, or your private notes.

---

# Technical details (optional)

This part is for people who want to write the front matter themselves or run the commands themselves.

## Front matter

Each `.md` document has a block between two `---` lines at the top of the file:

```
---
type: "competitor-analysis"      # document type, free
title: "Competitor analysis"
stage: "Discover"                # Setup, Discover, Define, Develop or Deliver
status: "verified"               # verified, draft, simulated or planned
summary: "One-sentence summary."
takeaways:                       # 2 to 4 key points
  - "First key point"
supports:                        # items this document is evidence for
  - "[[O1]]"
  - "[[D3]]"
source: "competitor-analysis.md"   # optional: take the content from a working file
media:                           # optional: files elsewhere in the project
  - "prototype/index.html"
links:                           # optional: external links, as "Label | URL"
  - "Prototype on Figma | https://www.figma.com/..."
embed: true                      # optional: embed an HTML or PDF file right in the page
embed_url: ""                    # optional: embed a web address in the page
---
```

Only `title` and `type` are required. The other lines make the page fuller.

## Export command

```
python3 _ai/export-hub.py --bundle send-stakeholder --zip
```

This command creates the tidy folder and the zip file described above. Run it with `--team` and the AI draft sections appear (folded away).
