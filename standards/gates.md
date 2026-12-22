# Gates

The four gates (checkpoints) that the project passes through. Each check has a status: `open` (not done), `passed` or `failed` (not met). **Do not rename a check, only change its status.** A gate passes when all its checks pass.

## Gate 1: Discover (Question + evidence)

| Check | What is checked | Status |
|---|---|---|
| 1a | The business question and outcome are agreed with the product owner, or written as **assumed** with an agreement status | open |
| 1b | Every insight can be traced back to an origin you can open | open |
| 1c | Nothing is guessed: unknowns and counterexamples are recorded; the AI draft sits next to the checked version, with an error rate | open |

## Gate 2: Define (Evidence + agreement)

| Check | What is checked | Status |
|---|---|---|
| 2a | Each opportunity points to the evidence behind it | open |
| 2b | The problem brief is co-signed by product and business, or the agreement status is recorded | open |
| 2c | Each hypothesis has a test and a metric (an unconfirmed metric is written as **assumed**) | open |
| 2d | The principle checks are written as yes/no questions | open |

## Gate 3: Develop (Alignment)

| Check | What is checked | Status |
|---|---|---|
| 3a | At least three different directions were explored; the choice and the reason are recorded | open |
| 3b | Each decision traces back to an opportunity with evidence and a hypothesis (no decision without a user need, no opportunity overlooked) | open |
| 3c | Each decision passes the principle checks, or the conflict is recorded as a trade-off | open |
| 3d | The prototype uses the design system and the accessibility rules that were checked | open |

## Gate 4: Deliver (Real users + buildability)

| Check | What is checked | Status |
|---|---|---|
| 4a | Real users have tested the hypotheses; results are set next to the baseline | open |
| 4b | Findings trace back to the original notes or recordings and are ranked by importance | open |
| 4c | A developer can build without asking again (the handoff pack and decision log are complete) | open |
| 4d | The measurement plan has been given to the product owner | open |

The **Automatic check** column (in the report) shows whether the data available so far passes that check. It does not change the status you set; if you set `passed` while the data does not pass, the report shows a warning.

After changing a status here, ask the AI tool to update the Gates table on the Overview page ([`README.md`](../README.md)).
