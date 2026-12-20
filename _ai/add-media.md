# Workflow: Add media to the Hub

Put an image, video, PDF or a document into the hub so it appears in the report in the right place and is linked to the items it is evidence for.

*Status: draft.*

| | |
|---|---|
| When | When you have images (wireframes, screenshots, photos of test sessions), video, PDFs or an HTML prototype needed for the report |
| Before | Save a checkpoint (commit or copy the folder) |
| Working file | None. The result is written into `work/` |
| Full guide | `work/README.md`, the section "Adding images, video, PDF" |

## Step 1: Place the files (AI)

**Who:** AI
**Input:** The files you provide, and the list of folders in `work/`
**Output:** A folder `work/<short-name>/` holding the files, or single files placed into an existing folder

**Instruction:**
> Put the provided files into `work/<short-name>/`. Name folders and files in lowercase joined with hyphens, and add a number at the start of the name (`1-`, `2-`...) to images in the order they should appear, because the file name becomes the caption. Convert `.heic`, `.tiff`, `.psd` or `.mov` to `.png`, `.jpg`, `.pdf` or `.mp4` if possible, otherwise say so clearly. Do not overwrite existing files and do not put files in `_personal/` or `work/sources/`. If a file seems to contain real names or personal data, stop and ask.

**Check:** Open the folder and compare the file names with the list you gave.
**Failure sign:** A file was overwritten or placed outside `work/`.

## Step 2: Describe it (AI)

**Who:** AI
**Input:** The files from step 1, the templates in `work/_templates/`, and the list of items in `insights/`
**Output:** `work/<short-name>/index.md`

**Instruction:**
> Create `index.md` from the nearest template. Fill in `type` (free), `title`, `stage`, `status` (`draft` if not yet checked) and a one-sentence `summary`. Fill `takeaways` only with what can be seen in the files themselves. Fill `supports` with the item codes this document is clearly evidence for; if unsure, leave `[]` and list the possibly related items at the end of the answer. Do not invent content that is not in the files.

**Check:** Open `index.md`: does every code in `supports` have a matching item file?
**Failure sign:** `takeaways` says something that is not in the image; `supports` points to an item that does not exist.

## Step 3: Rebuild and look (YOU)

**Who:** YOU
**Input:** `work/<short-name>/`
**Output:** `index.html` mới

Ask the AI tool to run `python3 _ai/export-hub.py`, open `index.html`, go to the **Work** section and click the new card.

**Check:** The images all show and in the right order, the captions are easy to understand, and there are no yellow warnings (heavy file, format not displayed, file not found).
**Failure sign:** A warning is still on the document page: follow what the warning says, then rebuild the report.
