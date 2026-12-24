# Severity levels

*A scale for how severe a usability problem is, used when you evaluate a design (Heuristic Evaluation) or record findings from a user test. Based on Nielsen's 0 to 4 scale. Use the same scale for every finding so the levels can be compared.*

## The 0 to 4 scale

| Level | Name | Meaning | Example | What to do |
|---|---|---|---|---|
| **0** | Not a problem | You do not agree this is a usability problem | One evaluator finds a label slightly odd, but real users understand it at once | Record it and drop it, with the reason |
| **1** | Cosmetic | Only a matter of appearance; it does not stop users from working | Two icons are a few pixels out of line; label capitalisation is inconsistent | Fix only if time allows |
| **2** | Minor | A small problem: annoying or slightly slow, but users still finish | A button is a bit far away so users scroll more; an error message does not say how to fix it | Low priority; add to the backlog |
| **3** | Major | A big problem: many users are blocked, lose a lot of time or must take a detour | Cannot find where to share; must re-enter data after an error | Important, high priority; fix before launch, or record why it is accepted |
| **4** | Catastrophe | So serious that users cannot complete the main task, or it causes loss of data or money | The payment button does not work; an accidental delete cannot be undone | **Must be fixed before release** |

## How to decide a level

A problem is rated on three factors, taken together rather than added up:

| Factor | Question | Leans to a higher level when |
|---|---|---|
| **Frequency** | How often does this problem happen? How many people meet it? | Most users meet it, or meet it in the main task |
| **Impact** | When users meet it, is it easy or hard to get past? | They are blocked, lose data, or do not know how to continue |
| **Persistence** | Is it met once, or again and again? | Users cannot learn to avoid it and meet it every time |

Example: a rare error that loses all the data can be level 4. An annoyance that happens in every session but costs one second can be level 2.

## How to rate

1. **Rate after you have seen the whole design,** not midway. You need the overall picture to compare problems with each other.
2. **Each person rates alone,** then you compare. A single rater is often off; the average of 3 or more people is more reliable.
3. **Rate the problem, not the solution.** Severity is about the impact on users, not about how easy the fix is.
4. **Write a short reason** for levels 3 and 4, so others understand why.

## Using this scale in the hub

- Each insight (called a finding when it comes from a usability test) is a file in `insights/findings/` with the properties `severity` (0 to 4) and `principle` (see [Principle checks](principle-checks.md)). The report sorts findings by level automatically, and the Findings page in Stages shows the list.
- At the Deliver gate, check 4b requires findings to be ranked by importance: use this scale.
- Level **4** blocks handoff: the report warns while a level-4 finding still has `resolution: open`, and marks the decision it affects.
- Level **3** needs a clear decision: fix it, or accept it as a trade-off and record it in `insights/case-log.md`.
- Levels **0 to 2** can go to the backlog after launch.

## How to record a finding

| Finding | Principle violated | Severity (0 to 4) | Evidence | Action |
|---|---|---|---|---|
| One sentence describing the problem, from the user's point of view | The principle code, for example P1 | 0 to 4, with a short reason if 3 or 4 | An evidence code or a recording | Fix / accept / defer |

## Source

- Nielsen, J. (1994). *Severity Ratings for Usability Problems.* Nielsen Norman Group.
- Nielsen, J. (1994). *How to Conduct a Heuristic Evaluation.* Nielsen Norman Group.
