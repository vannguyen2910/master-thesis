---
type: "finding"
title: ""
area: ""
severity: 2
principle:
  - "[[principle-checks|P1]]"
found_in:
  - "[[E1]]"
affects:
  - "[[D1]]"
resolution: "open"
---
*How to use: copy this file into `insights/findings/`, name it with the next code (for example `F1.md`), fill in the title (one sentence saying what people do or struggle with, from their point of view), then delete this line.*

- `severity`: a number from 0 to 4, see [Severity levels](../../standards/severity-levels.md). For levels 3 and 4, give a short reason in the description.
- `principle`: the principle that is violated (P1 to P10). Leave empty if it cannot be tied to one yet.
- `found_in`: the evidence the insight comes from (one or more).
- `affects`: the decision that is affected (may be `[]`).
- `resolution`: `open` (not yet handled), `fixed`, `accepted` (accepted as a trade-off) or `deferred`.

## Insight statement
- **What people do or struggle with:** one sentence, from the evidence.
- **Why:** from what they said, not a guess. If the evidence does not say, write "not known yet".
- **What it means for the design (`inferred`):** one sentence.

## The evidence
The figures or quotes with their source, or what the user did, where, and what problem happened.

## Why it matters
Frequency, impact and persistence (see Severity levels).

*Image that illustrates the problem: drop it into `work/<name>/` and insert it with `![description](../../work/<name>/<image>.png)`.*
