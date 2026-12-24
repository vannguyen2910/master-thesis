# Code IDs

Every short code in this project (`RQ1`, `T2.1`, `A12`, `D3`...) means one thing and is defined in one place. The report links each code to its definition when you hover or click it.

## The codes

<!-- generated:code-ids -->
| Family | Looks like | Means | Defined in | Example |
|---|---|---|---|---|
| exposé question | `RQ<n>` | Sub-question taken from the thesis exposé | `work/research-questions.md` | RQ1 |
| theme question | `T<theme>.<n>` | Question inside one of the seven research themes | `work/research-questions.md` | T2.1 |
| assumption | `A<n>` | Belief to test, scored in the assumptions map | `work/assumptions-map.md` | A12 |
| principle | `P<n>` | Design principle used in principle checks | `standards/principle-checks.md` | P3 |
| opportunity | `O<n>` | User need, one file per item | `insights/opportunities/` | O1 |
| hypothesis | `H<n>` | Testable statement about an assumption | `insights/hypotheses/` | H1 |
| metric | `M<n>` | How a result is measured | `insights/metrics/` | M1 |
| decision | `D<n>` | Design decision with its reason | `insights/decisions/` | D1 |
| evidence | `E<n>` | Source document that insights come from | `insights/evidence/` | E1 |
| insight | `F<n>` | What people do or struggle with, found in evidence, with severity | `insights/findings/` | F1 |
| participant | `I0<n>` | Interview participant (no transcript yet) | `interview plan` | I01 |
<!-- /generated:code-ids -->

The table is written by `python3 _ai/code-ids.py --legend`. Do not edit it by hand.

## Rules

1. **One code, one meaning.** A letter-and-number code belongs to one family. Interview participants use `I0<n>` so that `P<n>` stays for principles. Solution codes are not used in new work.
2. **Define once, link everywhere.** The definition lives in the file named in the table. Other pages write the bare code; the report turns it into a link with the definition as a tooltip.
3. **Do not list long strings of codes.** A document that serves many questions names its themes and points to the one canonical list (for example the [survey card](../work/survey/index.md)). The Coverage check in [Research questions](../work/research-questions.md) stays the full map.
4. **Examples use `<n>`.** Method cards and READMEs write `O<n>`, not `O1`, so an example is never read as a real item.
5. **Rename with the script.** `python3 _ai/rename-code.py OLD NEW` lists what would change; add `--apply` to write it. It skips `work/sources/` and code fences and refuses a code that already exists.
6. **Check after changes.** `python3 _ai/code-ids.py` prints the audit (ambiguous and undefined codes); the report build warns about every code with no definition.
