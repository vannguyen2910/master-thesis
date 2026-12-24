# Workflow: Add insights from new research

Turn a new research document (interview, survey, test result) into items in `insights/`, so the new insight appears on the Insights page and can be linked to the needs, hypotheses and decisions behind it.

*Status: draft. Try it on one real document and adjust it to how you work before relying on it.*

| | |
|---|---|
| When | After you add a research file to `work/` (or `work/<name>/index.md`) and want to bring what it taught into the hub |
| Before | Anonymise the data, save a checkpoint (commit or copy the folder) |
| Working file | None. The result is written into `insights/` and the `supports` property of the document |
| Related | `_ai/new-item.py` (creates items), `_ai/refresh-hub.md` (checks the warnings afterwards) |

The hub **does not draw insights by itself** from files in `work/`. This workflow is the step that does it, and you are the one who approves before any file is created.

## Step 1: Propose (AI)

**Who:** AI
**Input:** The new document (a single file), the list of existing items in `insights/` (code and title), `standards/principle-checks.md`
**Output:** A table of proposals right in the chat. **No file is created yet.**

**Instruction:**
> Read the new document. Propose the insights that are in the document itself, one table row per insight with: (1) a short excerpt or quote code as the source, (2) the proposed item type (evidence, opportunity, insight, hypothesis), (3) a one-sentence title; for an insight also the statement in three parts: what people do or struggle with, why (only from what they said, otherwise "not known yet"), and what it means for the design (`inferred`), (4) the relation to existing items (`tests`, `serves`, `found_in`...) using real codes, (5) whether it **supports**, **contradicts** or is **new** compared with existing items, (6) the certainty: one source or several.
>
> Rules: use only what is in the document, with no extra inference. An interview or a test is always one evidence item; propose a new opportunity only when the need is not already in the list. If an insight contradicts an existing item, say so and do not merge them. Do not set any decision to `accepted`, and do not choose the rank or impact yourself: leave them blank for me to decide.

**Check:** Open the document and check any three rows: is the source really there?
**Failure sign:** An insight has no source in the document; an item code in the relation column does not exist; the AI merged a contradicting insight into an old item without saying so.

## Step 2: Decide (YOU)

**Who:** YOU
**Input:** The table of proposals from step 1
**Output:** The list of approved rows, with your edits

For each row choose one: keep, edit the title or relation, or cut. For a new opportunity, state the `impact`, `confidence` and the reason for the rank yourself (or leave them blank and add them later).

**Check:** Can you defend each kept row by pointing to the passage in the document?
**Failure sign:** Keeping a row only because the AI's wording sounded right.

## Step 3: Create the items (AI)

**Who:** AI
**Input:** The rows approved in step 2
**Output:** New files in `insights/<type>/`

**Instruction:**
> For each approved row, run `python3 _ai/new-item.py <type> --title "..." <relations> --no-build`. For the evidence of an interview or test that has taken place: `--status run --participants <number of people>`. Do not overwrite files. After creating them, fill in the body of each file with what is in the document, with the source. If the command says a code does not exist, stop and ask me; do not guess.

**Check:** Open the two files just created: do the title, relations and source match the row you approved?
**Failure sign:** More files were created than rows approved; an item has `status: run` but the test never ran.

## Step 4: Link the document (AI)

**Who:** AI
**Input:** The new document and the codes of the items just created or affected
**Output:** The `supports` property at the top of the document

**Instruction:**
> Fill the document's `supports` with the codes of the items just created and the existing items that the document supports or contradicts. Edit only this property; do not edit the content of the document.

**Check:** Open the document in the report: does the "Supports" line list the right items?
**Failure sign:** `supports` points to an unrelated item.

## Step 5: Rebuild and read the warnings (YOU)

**Who:** YOU
**Input:** Toàn bộ hub
**Output:** `index.html` mới

Run `python3 _ai/export-hub.py`, open the **Insights** page to see the new items, then read the warnings section on the Overview: a new opportunity with no decision, a hypothesis with no test, a metric with no target are the next jobs. If you want this research session to appear on the Evidence page in Stages, add the file name to the **From work** column of the `evidence` row in `stages/README.md`.

**Check:** Can each insight you approved be found in Insights, and traced back to the document?
**Failure sign:** A new item is linked to nothing (it sits in the group "Not linked to any opportunity").
