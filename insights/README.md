# Insights

This folder holds the **linked items**: user needs, what the team believes, design decisions, evidence, problems found, and measured numbers. Each item is one file, and each type has its own folder:

| Folder | Type | Code | What it is |
|---|---|---|---|
| `opportunities/` | Opportunity | O1, O2... | A user need or difficulty, with evidence |
| `hypotheses/` | Hypothesis | H1... | What the team believes is true, with a way to learn whether it is right |
| `decisions/` | Decision | D1... | A design choice, with its reason |
| `evidence/` | Evidence | E1... | A test or study that checks a hypothesis |
| `findings/` | Insight | F1... | What people do or struggle with, why, and what it means for the design; or a usability problem, with severity 0 to 4 |
| `metrics/` | Metric | M1... | A number that shows whether a hypothesis is right or wrong |

## Adding an item

1. Copy a file from `_templates/` into the folder of the matching type.
2. Name the file with the next code (for example `D4.md`). A code is unique across the whole project.
3. Fill in the information at the top of the file, above all the lines that link to other items (`tests`, `serves`, `found_in`...).

The report shows these items in the **Insights** section, links them into a tree from need to decision, and warns where a link is missing. The details of linking are in `_ai/how-the-hub-works.md`.

This `README.md` file does not appear in the report.
