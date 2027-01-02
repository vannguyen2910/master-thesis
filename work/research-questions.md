---
type: "generic"
title: "Research questions"
stage: "Setup"
status: "draft"
summary: "All research questions grouped into seven themes, with the planned method, the evidence so far and the status of each."
supports: []
---
*Working tracker of 2026-11-03. **Main** and **RQ1 to RQ9** come from `work/thesis-expose.md`, section 4. The **T** questions (T1.1 to T7.2) are new, proposed on 2026-11-03 from the two research objectives. If you keep them, copy them into the exposé so it stays the source. The methods come from `work/research-timeline.md`. Only the owner marks a question `answered`.*

## How to use
- **Status labels:** `open` means no evidence yet. `partial` means some evidence exists but not from the planned method. `answered` means the planned method is done and you wrote the answer in the last section.
- **Level:** a **Major** question is a theme-level question. A **Supporting** question is one of RQ1 to RQ9 from the exposé, placed under the theme it belongs to.
- **Evidence so far** lists only documents that exist in this project. Desk research gives context and leads, not an answer to a question that needs interviews.
- **Assumptions** points to the rows of the [assumptions map](assumptions-map.md) that test a question. The map is the source: change it there first, then here. `none` means no belief to test.
- Every research document names the questions it feeds (Hard rule 11 in `AGENTS.md`).

## Main question
> How can a peer-to-peer service be designed to match independent experts with learners based on expectations, and enable effective teaching, without relying on formal educator credentials?

Answered by all seven themes together. Its method is the whole process, Discovery 1.1 to Reflection 5.1. Status: `open`. Context only so far: [PESTEL](pestel/index.md). Assumptions: [A10](assumptions-map.md).

## Themes at a glance
| Theme | Objective | Major questions | Supporting (exposé) | Status |
|---|---|---|---|---|
| T1 Expert enablement and value | 1 | T1.1, T1.2 | RQ1, RQ3, RQ7, RQ8 | open |
| T2 Trust and credibility | 1 and 2 | T2.1 | none | partial |
| T3 Matching and fit | 2 | T3.1, T3.2, T3.3, T3.4 | RQ2, RQ4, RQ6 | open |
| T4 Domain generality | 1 and 2 | T4.1 | RQ2 (shared) | open |
| T5 AI in the journey | both | T5.1 | RQ9 | partial |
| T6 Concept validation | both | T6.1 | RQ5 | open |
| T7 Context and price | context | T7.1, T7.2 | none | partial |

## T1 Expert enablement and value
*Objective 1: let independent experts package and share knowledge and capture monetary and non-monetary value, without teaching qualifications.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T1.1 | Major | What do independent experts need to turn expertise into a mentoring offer, and which of those needs can service design meet rather than pedagogy training? | 1.4 mentor interviews, 2.4 5 Whys | None from mentors yet. Competitor draft: none of seven mentoring and tutoring services states help to package a programme (`inferred`, an absence in pages read), while MasterClass does it for experts it selects (`reported`; [competitor analysis](competitor-analysis.md)); desk lead: in recorded tutoring, tutors set nearly all of the agenda (US, students; [contextual inquiry](field-observation.md)) | [A1](assumptions-map.md), [A2](assumptions-map.md), [A10](assumptions-map.md) | open |
| T1.2 | Major | Which mix of monetary and non-monetary value (reputation, recognition, community, career security) keeps experts mentoring, and how should the service deliver it? | 1.4 interviews, 2.2 jobs to be done | None yet | [A7](assumptions-map.md), [A13](assumptions-map.md) | open |
| RQ1 | Supporting | What pain points and workarounds do professionals currently rely on to monetise their expertise and find mentees or mentors? | 1.4 interviews, 1.5 mentee survey, 1.3 competitor analysis | None from users yet. Competitor draft: seven services read from their own pages, gaps `inferred` and unverified ([competitor analysis](competitor-analysis.md)); survey (n = 121, convenience sample): finding a mentor is hard because of mentor quality (54%) and price (45%), and 28 of 121 have used none of the listed services ([survey results](survey/results.md)) | [A2](assumptions-map.md), [A3](assumptions-map.md) | open |
| RQ3 | Supporting | What stops capable experts from packaging their knowledge into paid, teachable formats, and which barriers can service design solve? | 1.4 mentor interviews, 2.4 5 Whys | None yet | [A1](assumptions-map.md) | open |
| RQ7 | Supporting | What distinct mentor profiles exist across the studied domains? | 1.4 mentor interviews, then 2.1 personas | None yet | none | open |
| RQ8 | Supporting | Beyond income, what motivates professionals to package and share their expertise, and how do these motivations shape what they want from the service? | 1.4 interviews, then 2.2 jobs to be done | None yet | [A7](assumptions-map.md) | open |

## T2 Trust and credibility
*Objectives 1 and 2: the service depends on trust between two people with no institutional credential behind them.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T2.1 | Major | Which signals make learners trust an expert with no formal credential, and how can the platform show them? | 1.3 competitor analysis (trust mechanisms), 1.4 mentee interviews, 1.5 survey, 4.2 user testing | Desk leads only: reputation systems have known biases, national digital ID is widely used in Vietnam ([Technological](pestel/technological.md)), and in a 2025 online survey only 32% of scam victims reported to the authorities ([Social](pestel/social.md)); competitor draft: vetting varies and no page shows how a non-teacher's ability to help is shown (`inferred`; [competitor analysis](competitor-analysis.md)); survey Q23 (n = 121): identity verified 73%, reviews 71% and work examples 68% rated 4 or 5 as trust signs for a mentor with no teaching qualification ([survey results](survey/results.md)) | [A14](assumptions-map.md) | partial |

## T3 Matching and fit
*Objective 2: let learners find the right-fit mentor against their own expectations, so the relationship lasts longer.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T3.1 | Major | What criteria do learners use to judge the right mentor, and do mentors judge fit the same way? Does this differ by domain? | 1.4 interviews, 1.5 survey | Survey Q22 and Q21 (n = 121, `stated`): counts and open answers in the [survey results](survey/results.md); open answers coded: 9 of 43 ask for matching to their goals, field or personality ([coded answers](survey/coding.md)); no interviews yet; keyword test on the open answers: relationship needs are worded in many ways, price and reviews are not ([semantic search analysis](semantic-search-analysis.md)) | [A3](assumptions-map.md) | open |
| T3.2 | Major | Which expectations (goal, level, format, style, budget, availability) must be aligned at the start for a relationship to continue? | 1.4 retrospective interviews, 2.1 personas, 2.3 journey map | None yet. Related lead on roles: Vietnam scores high on power distance and student mentors in one study saw themselves as authorities ([Social](pestel/social.md)). Survey (n = 121): open answers mention feedback, shared interests and personality fit; expectations such as budget and format not tested as a set. [survey results](survey/results.md); desk lead: in 106 workplace pairs, agreeing on expectations did not go with feeling they were met; perceived effort did ([diary studies](diary-studies.md)) | [A6](assumptions-map.md) | open |
| T3.3 | Major | Is better fit associated with longer mentoring relationships? | 1.4 retrospective interview questions (the exposé names this as a proxy for duration) | None yet. Related only: a meta-analysis of 112 studies links mentoring to favourable outcomes with generally small effects (correlations about 0.05 to 0.20), covering one-on-one mentoring and not online mentoring ([Social](pestel/social.md)). It does not test match quality or duration; desk leads are mixed and none covers adult peer mentoring ([behavioral data analysis](analytics-review.md), [diary studies](diary-studies.md)) | [A8](assumptions-map.md) | open |
| T3.4 | Major | Which matching approach finds the right mentor best: browse and search, a fit questionnaire, AI suggestions, or a mix? | 1.3 competitor analysis, 3.1 to 3.3 design, 4.2 user testing | Competitor draft: matching is browse, filters, onboarding answers or request-and-respond; no page matches on expectations first (`inferred`, pages only; [competitor analysis](competitor-analysis.md)). Related lead: an AI-mediated first-contact prototype was linked to higher motivation and perceived competence in one study, abstract only ([Technological](pestel/technological.md)); survey Q24 (n = 121): recommendation from someone known 35, a mix 31, browse 19, questionnaire 19, AI suggestions 17 ([survey results](survey/results.md)); relationship needs hardly fit a filter (`inferred`; [semantic search analysis](semantic-search-analysis.md)) | [A15](assumptions-map.md) | open |
| RQ2 | Supporting | What criteria do mentees use to judge "the right mentor", and do they hold across a hard skill like coding and a soft skill like leadership coaching? | 1.4 interviews with mentees across domains, 1.5 survey (group comparison) | Survey Q22 (n = 121): importance of same field, experience, style, reviews, trial and price; see [survey results](survey/results.md). Mentor side not yet asked; open answers read by meaning ([semantic search analysis](semantic-search-analysis.md)) | [A11](assumptions-map.md) | open |
| RQ4 | Supporting | Does match quality correlate with how long a mentoring relationship lasts, compared with short one-off engagements? | 1.4 retrospective interview questions | Desk leads only, mixed ([behavioral data analysis](analytics-review.md), [diary studies](diary-studies.md)) | [A6](assumptions-map.md), [A8](assumptions-map.md) | open |
| RQ6 | Supporting | What distinct mentee profiles exist across the studied domains? | 1.4 and 1.5 data, then 2.1 personas | Survey (n = 121): mix of experienced workers (53) and students (40); rule-based segments by mentoring history and willingness to pay in the [survey report](survey/report.md); no profiles built yet ([survey results](survey/results.md)) | [A5](assumptions-map.md) | open |

## T4 Domain generality
*The thesis contribution: whether one model works across very different kinds of expertise.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T4.1 | Major | Does one service model hold across a hard skill (coding), a language, a hybrid skill (design) and a soft skill (leadership), and where does it have to bend? | 1.4 sample across four domains, 3.2 blueprint for at least two domains, 4.2 testing, 5.1 reflection | None yet. RQ2 (shared with T3) is the first place the domains are compared | [A11](assumptions-map.md) | open |

## T5 AI in the journey
*AI is used across packaging, matching, onboarding and support, not only as a market trend.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T5.1 | Major | Where across the journey does AI reduce friction, and where does it weaken trust or the human relationship? | 1.1 desk research, 1.4 interviews, 3.2 blueprint, 4.2 user testing | Desk leads only, from sources and not from mentors or learners: AI that coaches the human tutor helped weaker tutors most in one trial, and learners worry about reliability and over-dependence. See [Technological](pestel/technological.md) and [Political](pestel/political.md); competitor draft: only italki lists AI features (in its terms, `stated`), the other six `unknown`; MasterClass sells voice calls with AI versions of its experts (`stated`) ([competitor analysis](competitor-analysis.md)); desk lead: automated feedback changed some tutor habits but not how much they talk (groups; [contextual inquiry](field-observation.md)) | [A9](assumptions-map.md) | partial |
| RQ9 | Supporting | Where across the journey (matching, onboarding, content packaging, ongoing support) can AI meaningfully reduce friction, and where might it undermine trust instead? | 1.1 desk research, 1.4 interviews, 3.2 blueprint, 4.2 user testing | Same as T5.1 | [A9](assumptions-map.md) | partial |

## T6 Concept validation
*Does the designed concept hold up with real people.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T6.1 | Major | Does the concept work when tested with real mentors and learners, in task success, trust and desirability? | 4.1 hi-fi prototype, 4.2 user testing, 4.3 iteration | None yet | none | open |
| RQ5 | Supporting | How does a prototype of the matching and onboarding flow hold up when tested with real mentors and mentees? | 4.1 hi-fi prototype, 4.2 user testing, 4.3 iteration | None yet | none | open |

## T7 Context and price
*Why now, why Vietnam, and what people would pay. These are context questions, but they shape the concept.*

| ID | Level | Question | Planned method (timeline step) | Evidence so far | Assumptions | Status |
|---|---|---|---|---|---|---|
| T7.1 | Major | Which Vietnam conditions (payment, trust, regulation, access) change the model compared with the global baseline? Vietnam is the lens, not the scope (decision [D1](../insights/decisions/D1.md)). | 1.1 desk research, 1.4 Vietnamese participants, 1.5 survey (Vietnam versus global) | Desk research only: see [PESTEL](pestel/index.md), especially [Political](pestel/political.md), [Legal](pestel/legal.md) and [Technological](pestel/technological.md). The Environmental page adds storm and grid risks: Typhoon Yagi cut power and communications in five areas, and Vietnam's data centre power demand is a concern. The Legal page now rests on the English texts of the data, cybersecurity and AI laws and the platform tax decree. Whether they apply to a mentoring service is unknown. The exposé does not mention Vietnam, and `work/scope.md` lists the Vietnam scope as open; competitor draft: two Vietnamese services read (MentorX.me, Trà Đá), two others unreadable ([competitor analysis](competitor-analysis.md)); survey (n = 121): 60 from Vietnam. Would pay: Vietnam yes 34, only if no free option 24, no 2; other countries yes 25, only if no free option 25, no 11 ([survey results](survey/results.md)); survey: more say yes to paying in Vietnam (34 of 60) than elsewhere (25 of 61), but about the same among people who have paid a mentor (25 of 40, 15 of 26) ([survey report](survey/report.md)) | [A16](assumptions-map.md) | partial |
| T7.2 | Major | What would learners pay and what would experts charge, and how does a free benchmark platform change that? | 1.5 survey, 1.4 interviews | Desk leads only: a 2017 survey of 309 Vietnamese internet users found a free mentality is the strongest drag on attitude to paying for online content, and the best-known peer mentoring platform is free for mentees ([Economic](pestel/economic.md)). Nothing on paying for mentoring itself; monetization plan (competitor pages re-read 2026-12-20): mentor-side fees 10% to 33%, mentee-side fees rarely printed, and no peer-reviewed study of willingness to pay for mentoring found ([monetization plan](monetization-plan/index.md)); competitor draft: stated fees 10% to 33% and paid multi-session formats, which show offers, not sales ([competitor analysis](competitor-analysis.md)); survey Q26 (n = 121): would pay yes 59, only if no free option 49, no 13 (stated intent); median hour price 50 USD (n = 27) and 200,000 VND (n = 31), currencies not converted ([survey results](survey/results.md)); people who have had a paid mentor say yes more often (40 of 66 against 19 of 55) ([survey report](survey/report.md)); desk lead: people overstate what they would pay by about 21% on average, consumer goods ([behavioral data analysis](analytics-review.md)) | [A4](assumptions-map.md), [A12](assumptions-map.md), [A13](assumptions-map.md) | partial |

## Coverage check
What each piece of work feeds, so nothing is done that answers no question.

| Output | Feeds | Note |
|---|---|---|
| Desk research, PESTEL (1.1) | Main, T7.1, T5.1, T2.1 | Context and constraints: why now, Vietnam, regulation. The Technological page leads to T5.1 and T2.1 |
| Context pages: [Challenge and Context](../context/challenge-and-context.md), [Reframing the Problem](../context/reframing-the-problem.md) | Main (context only) | Introduction for the Context library, restating the exposé, PESTEL and survey findings F1 to F4; answers no question |
| Learning curve models (1.1) | T3.3, RQ4 (context only) | Compares three model families for how long guidance must last; no read source ties them to mentoring. See [learning curve models](learning-curve/index.md) |
| Rich picture (1.1) | Main, T7.1 (context only) | One-page overview of the service and its surroundings, from existing pages and survey findings F1 to F4. See [rich picture](rich-picture/index.md) |
| Monetization plan (1.1) | T7.2, T7.1, T3.4 (context only) | Who could pay, five pricing models, competitor fees and the Vietnam layer; chooses no model, D4 stays proposed. See [monetization plan](monetization-plan/index.md) |
| Causal loop diagram (1.1) | T3.3, RQ4, Main, T7.1 (context only) | Draft loops of the service; every link a hypothesis, to be tested in interviews. See [causal loop diagram](causal-loop-diagram/index.md) |
| System map methods (1.1) | Main, T3.3, T7.1 (context only) | Compares other mapping methods for the Discover phase; recommends none until the owner chooses. See [system map methods](system-map-methods.md) |
| Stakeholder map (1.1) | T1.1, T2.1, T3.4, T7.1, T7.2, Main | Who needs what, from the PESTEL sources; mentors' and mentees' needs stay `assumed` until interviews. See [stakeholder map](stakeholder-map.md) |
| System map (1.1) | T1.1, T2.1, T3.4, T7.1, T7.2, Main | Value, money, information and trust flows between the stakeholders, drawn from the PESTEL sources; every mentor-mentee link stays `assumed` until interviews. See [system map](system-map.md) |
| Lean UX Canvas (1.2) | Main, T1.1, T1.2, T3.2, T7.2, RQ1, RQ3, RQ8 as context | Boxes 1 to 4 drafted from the owner's answers and the exposé; every line is assumed. It supplies the hypotheses for 1.4 and 1.5. See [Lean UX Canvas](lean-ux-canvas.md) |
| Competitor analysis (1.3) | Main (positioning), T1.1, T2.1, T3.4, T5.1, T7.1, T7.2, RQ1 | Eight services read, MasterClass added 2027-01-02 as a direct competitor; gaps and patterns drafted from pages only, to be verified. See [competitor analysis](competitor-analysis.md) |
| Competitor analysis (1.3) | T3.4, T2.1, RQ1, Main | Matching approaches, trust mechanisms, the gap statement |
| Competitor screens (1.3) | Main (positioning), T3.4, T7.2, RQ1 | Web screens for five services (rows 1 to 4 and 11 where public), none on mobile; internal evidence for [competitor analysis](competitor-analysis.md), not thesis figures. See [competitor screens](competitors/README.md) |
| Survey results (1.5) | T2.1, T3.1, T3.2, T3.4, T7.1, T7.2, RQ1, RQ2, RQ6 | 123 completed responses (121 usable), counts and open answers; convenience sample, 60 from Vietnam, English only. See [survey results](survey/results.md) |
| Survey report, coded open answers and full tables (1.5) | T2.1, T3.1, T3.2, T3.4, T7.1, T7.2, RQ1, RQ2, RQ6 | Same 121 responses, compared by country, mentoring history and situation; open answers coded; H1 to H6 checked (AI draft). See [survey report](survey/report.md) |
| Behavioral data analysis (1.1) | T3.3, RQ4, T7.2 (context only) | Published platform studies set against the survey; no platform data of our own. See [behavioral data analysis](analytics-review.md) |
| Semantic search analysis (1.5) | T3.1, T3.4, RQ2 (context only) | Keyword test on 43 + 43 open survey answers, plus published studies. See [semantic search analysis](semantic-search-analysis.md) |
| Contextual inquiry (1.4) | T1.1, T3.2, T5.1 (context only) | Observation studies and a protocol; fieldwork not run. See [contextual inquiry](field-observation.md) |
| Diary studies (1.4) | T3.2, T3.3, RQ4 (context only) | Repeated-measure studies and a diary plan; fieldwork not run. See [diary studies](diary-studies.md) |
| Expert interviews (1.4) | T1.1, T1.2, T2.1, T3.1, T3.2, T3.3, T3.4, T4.1, T5.1, T7.1, T7.2, RQ1 to RQ4, RQ6 to RQ9 | The main source for most questions. The guide must cover each. Mentor guide, mentee guide and plan: [interviews](interviews/index.md). |
| Survey (1.5) | T2.1, T3.1, T3.2, T3.4, T7.1, T7.2, RQ1, RQ2, RQ6 (T3.3 and RQ4 as pointers only) | Mentees only, open worldwide, aim for 100+ (soft target); country asked of everyone. Mentors are covered by interviews. Also feeds the competitor list (1.3), personas (2.1) and the journey map (2.3). See [survey plan](survey/plan.md) |
| Assumptions map (1.x) | Main, T1.1, T1.2, T2.1, T3.1, T3.2, T3.3, T3.4, T4.1, T5.1, T7.1, T7.2, RQ1 to RQ4, RQ6, RQ8, RQ9 | [Assumptions map](assumptions-map.md): scored from desk research only; ranks what to test first, answers no question |
| Personas, JTBD, journey map, 5 Whys (2.1 to 2.4) | T1.1, T1.2, T3.2, RQ3, RQ6 to RQ8 | Synthesis of 1.4 and 1.5 |
| Blueprint, flows, wireframes (3.1 to 3.4) | Main, T3.4, T4.1, T5.1 | Where AI sits and which matching approach is designed |
| Prototype and user testing (4.1 to 4.3) | T6.1, T2.1, T3.4, T4.1, T5.1, RQ5 | Tests the concept, trust signals and AI roles |
| Reflection (5.1) | Main, T4.1 | Whether one model generalises across domains |

**Checks before work starts**
- [ ] The interview guide (1.4) has at least one question for each of T1.1, T1.2, T2.1, T3.1, T3.2, T3.3, T7.1, T7.2 and RQ1 to RQ4, RQ6 to RQ9.
- [ ] The survey questionnaire (1.5) says which question each item serves. Step 1.5 in the timeline defines its own research questions, so link them to the T questions.
- [ ] The test plan (4.2) says which of T6.1, T2.1, T3.4, T5.1 and RQ5 each task answers.
- [ ] The T questions you keep are copied into the exposé, section 4.

## Answers (verified)
*Fill in each answer yourself once its method is done, in one or two sentences, with the documents it rests on. Leave a question empty until then.*

| ID | Answer | Rests on | Gap or limit |
|---|---|---|---|
| Main | | | |
| T1.1 | | | |
| T1.2 | | | |
| T2.1 | | | |
| T3.1 | | | |
| T3.2 | | | |
| T3.3 | | | |
| T3.4 | | | |
| T4.1 | | | |
| T5.1 | | | |
| T6.1 | | | |
| T7.1 | | | |
| T7.2 | | | |
| RQ1 | | | |
| RQ2 | | | |
| RQ3 | | | |
| RQ4 | | | |
| RQ5 | | | |
| RQ6 | | | |
| RQ7 | | | |
| RQ8 | | | |
| RQ9 | | | |
