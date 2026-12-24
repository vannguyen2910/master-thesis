# Stages

Each stage of the project has a page in the report, in the **Stages** section. **You do not write the stage pages.** The report assembles each page from two sources:

- the working files in `work/` (the **From work** column), with the `status` of each file (verified, draft...);
- the item tables taken from `insights/` (the **Item tables** column): opportunities, hypotheses, metrics, decisions, evidence, findings.

To change the content: edit the file in `work/` or the item in `insights/`, then rebuild `index.html`. To change the order or add a stage: edit the table below (the order of the rows is the order in the report).

## Pages

| Id | Page | Stage | Content | From work | Item tables |
|---|---|---|---|---|---|
| `scope` | Scope | Discover | Business question, outcome, agreement | `scope.md` | |
| `evidence` | Evidence | Discover | What was learned from sources, one source per claim | `survey/results.md`, `competitor-analysis.md`, `user-voice-synthesis.md` | |
| `problem-brief` | Problem brief | Define | Opportunity, hypothesis, metric, principle | `problem-brief.md` | opportunities, hypotheses, metrics |
| `develop` | Options, flows, prototype | Develop | The directions explored, decisions | `options.md`, `prototype/` | decisions |
| `alignment` | Alignment check | Develop | Principle audit, verdict | `alignment.md` | |
| `findings` | Findings | Deliver | Results of testing with users | `findings.md` | evidence, findings |
| `handoff` | Handoff and measurement | Deliver | Handoff pack, measurement plan | `handoff.md`, `measurement-plan.md` | |
| `learning` | Learning | Learn | What was learned after launch: metric against target, traced back to the opportunity | `learning.md` | outcomes |
| `decision-log` | Decision log | All stages | One decision per line, with its reason | `insights/case-log.md` | |

## How to read the table

| Column | Meaning |
|---|---|
| **Id** | A short name, lowercase, no accents. Used as the page address. |
| **From work** | A file in `work/` (write the file name, for example `scope.md`) or a folder with an `index.md` (for example `prototype/`). Several files are allowed, separated by commas. |
| **Item tables** | Which tables appear on this page: `opportunities`, `hypotheses`, `metrics`, `decisions`, `evidence`, `findings`, or `outcomes` (metrics, measured results and the opportunity behind them). Leave empty if not needed. |

Each source file is shown with its status. A file that is still `draft` is shown, but labelled "Draft, not verified" so the reader knows it is not something that has been checked: change `status` to `verified` once you have checked it.
