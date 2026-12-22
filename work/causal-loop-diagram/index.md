---
type: "generic"
title: "Causal loop diagram"
stage: "Discover"
status: "draft"
summary: "A first causal loop diagram of the planned mentoring service: nine variables, three outside drivers and three loops, with every link rated by the evidence behind it."
takeaways:
  - "Two reinforcing loops (proof and trust; mentor earnings and supply) and one balancing loop (capacity, fit, relationship length, recommendations) are drafted."
  - "Only five of the fourteen links have any survey answer pointing the same way, and those are stated opinions, not behaviour."
  - "The balancing loop depends on the link no source tests: whether better fit gives longer relationships (A8, H3)."
supports: []
---
*Discover. AI draft, 2026-12-20, chosen by the owner from [System map methods](../system-map-methods.md). Built from the [system map](../system-map.md), the [assumptions map](../assumptions-map.md), the [thesis exposé](../thesis-expose.md) and survey findings [F1](../../insights/findings/F1.md) to [F4](../../insights/findings/F4.md). It adds no new research. Every link is a hypothesis (`assumed` or `inferred`) and the owner decides what stays.*

*Feeds research questions: T3.3 and RQ4 as context (the fit-to-length link), and Main and T7.1. It answers no question. See [Research questions](../research-questions.md).*

## Purpose
The stakeholder map says who matters and the system map says what moves between them. Neither shows how the service could grow or stall over time. This diagram draws the loops that could do that, so the mentor interviews can test the links one by one.

## Content
![Causal loop diagram: paid bookings sit at the centre of three loops. R1: bookings give reviewed sessions, which raise trust, which gives bookings. R2: bookings give mentor earnings, which keep active mentors, which give mentees more choice and bookings. B1: bookings reduce mentor availability per mentee, which lowers match fit, shortens relationships and cuts recommendations, which reduces bookings. Outside drivers: free alternatives, AI tools, and identity checks with work examples and reviews.](causal-loop.svg)

### How to read it
- **+** means the two variables move the same way; **–** means they move in opposite ways. **R** is a reinforcing loop (it amplifies a change), **B** a balancing loop (it pushes back).
- **Solid arrows** have a survey answer pointing the same way. **Dashed arrows** are assumed or inferred.
- **Dashed grey boxes** are outside drivers, not part of a loop.

### The loops
| Loop | Path | What it would mean if true (`inferred`) |
|---|---|---|
| R1 proof and trust (reinforcing) | Paid bookings → visible proof from completed sessions → mentee trust in mentor quality → paid bookings | A new service starts with no proof, so trust, and bookings, start slowly; early reviews matter most |
| R2 supply (reinforcing) | Paid bookings → mentor earnings → active mentors → paid bookings | Mentors stay only if earning, and more mentors give mentees more choice. Hypothesis [H4](../../insights/hypotheses/H4.md) says supply is not the problem, so this loop may be weak |
| B1 capacity (balancing) | Paid bookings → mentor availability per mentee (–) → match fit → relationship length → recommendations → paid bookings | Growth is capped by how much time each mentor has, unless fit improves length enough to feed recommendations |

### The links
| # | Link | Sign | Evidence | Status |
|---|---|---|---|---|
| 1 | Paid bookings → visible proof | + | More sessions give more material to review | `inferred` |
| 2 | Visible proof → mentee trust | + | Reviews from other learners were rated 4 or 5 by 71% of 121 as a sign to trust a mentor without teaching qualifications ([F2](../../insights/findings/F2.md)) | Stated; effect on trust untested |
| 3 | Mentee trust → paid bookings | + | Doubt about mentor quality was the most chosen difficulty: 57 of 105 ([F1](../../insights/findings/F1.md)) | Stated; effect on booking untested |
| 4 | Paid bookings → mentor earnings | + | Follows from the price | `inferred` |
| 5 | Mentor earnings → active mentors | + | Mentors want more than money: passion, community, recognition, career security ([A7](../assumptions-map.md)), so earnings alone may not keep them | `assumed` |
| 6 | Active mentors → paid bookings | + | More choice may help mentees find a fit; but [A10](../assumptions-map.md) says supply is not the problem | `assumed`, in tension with A10 |
| 7 | Paid bookings → mentor availability per mentee | – | Mentees already report mentors with no available time ([A3](../assumptions-map.md), [H2](../../insights/hypotheses/H2.md)) | `assumed` |
| 8 | Mentor availability → match fit | + | Fit includes the mentor having time (H2) | `assumed` |
| 9 | Match fit → relationship length | + | The hypothesis itself ([A8](../assumptions-map.md), [H3](../../insights/hypotheses/H3.md)); no source tests it | `assumed`, untested |
| 10 | Relationship length → recommendations | + | Longer relationships may give more to recommend | `assumed` |
| 11 | Recommendations → paid bookings | + | A recommendation from someone they know was the most chosen way to find a mentor: 35 of 121 ([F4](../../insights/findings/F4.md)) | Stated; effect on booking untested |
| 12 | Free alternatives → paid bookings | – | 49 of 121 would pay only if there were no free option ([F3](../../insights/findings/F3.md)); ADPList is free for mentees (ADPList, 2026) | Stated intent |
| 13 | AI tools → active mentors | + | The exposé argues AI lowers the packaging work ([A9](../assumptions-map.md)); only one preprint on K-12 maths tutoring is cited there | `assumed` |
| 14 | Identity check, work examples, reviews → mentee trust | + | Identity verified 73%, reviews 71%, work examples 68% rated 4 or 5 ([F2](../../insights/findings/F2.md)) | Stated; effect on trust untested |

### What to ask in the interviews
- **Link 9** carries the whole of B1, so retrospective questions on how long relationships lasted and why are the priority (T3.3, RQ4, step 1.4).
- **Links 5 and 6**: do mentors leave for lack of earnings or for other reasons, and do mentees feel short of mentors or short of the right mentor?
- **Links 7 and 8**: when a mentor is too busy, does the mentee read it as a bad fit?
- Variables not drawn because no source mentions them: price level, mentor fees (A13), AI in matching (A15) and Vietnam-specific limits (A16).

### Where it is used
- [System map](../system-map.md): shows how the four flows could change over time.
- [Learning curve models](../learning-curve/index.md): relates to the fit and relationship-length links.

## Source and limits
- **Method:** a causal loop diagram needs data from the people in the system. Moons et al. (2023) say there is no clear protocol for this in design research and propose one that builds the diagram from qualitative data. I read only their abstract and method section (see the [source library](../literature/index.md)), and I did not follow their protocol: it needs interview data that does not exist yet. This page is a draft to be replaced by one built from interviews.
- **Simplifications:** nine variables, one outside driver of each kind, no delays and no stocks. Real loops have delays, for example proof builds slowly. Nothing here has been modelled or tested.
- **Evidence:** survey figures are stated answers from a convenience sample (n = 121) and show no behaviour.
