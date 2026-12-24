---
type: "generic"
title: "System map"
stage: "Discover"
status: "draft"
summary: "Who gives what to whom in the mentoring service: value, money, information and trust flows between the stakeholders, with what each flow depends on and what is still unknown."
takeaways:
  - "Money has the most Vietnamese rules attached (platform withholding of 5% VAT and 2% income tax); trust has the fewest sources."
  - "Information leaves the platform in two directions that the law covers differently: to vendors abroad and to authorities on request."
  - "Almost every link between mentor and mentee is assumed until the interviews."
supports: []
---
*Discover. AI draft on 2026-11-08, built from the [stakeholder map](stakeholder-map.md) and the PESTEL pages, with no new research. On 2026-12-24 two rows were updated from the [competitor analysis](competitor-analysis.md) and the [survey results](survey/results.md). Citations are the ones in the References of those pages. Every flow is my reading of those sources (`inferred`) unless a citation is given, and the owner decides. Anything not in a source is marked `assumed`, `inferred` or `unknown`.*

*Feeds research questions: T1.1, T2.1, T3.4, T7.1 and T7.2, and the Main question as context. See [Research questions](research-questions.md).*

## Purpose
The stakeholder map says who matters. This page says what moves between them, so the Define step can see where the service creates value and where it can break. It is a map of the planned service, not of a running one.

## Content
![System map: mentors guide mentees directly; the platform receives offers from mentors and matches mentees; mentees pay a payment provider that pays mentors out; the platform sends session data to vendors and tax and data to authorities, and receives an ID check from VNeID](pestel/figures/system-map-flows.svg)

*Drawn from the table below. Reach channels (Zalo, Facebook), families and peers, and the trust signals shown to mentees are left out to keep the picture readable.*


### Four flows
| Flow | From → to | What moves | Depends on | Evidence |
|---|---|---|---|---|
| Value | Mentor → mentee | Practical guidance on a career topic, in sessions or chat | The match being right, and the mentor being able to package what they know | Mentee demand: resume and portfolio review, changing roles, career path, mock interviews on the best-known free platform, US data only (ADPList, 2026). Mentor packaging problem: `assumed` (exposé) |
| Value | Platform → mentor and mentee | Matching, scheduling, a place to meet | How matching works (T3.4); competing platforms set expectations | ADPList is free to start, and some mentors offer paid sessions; whether its mentors are unpaid is `unknown`. Seven services are compared in the [competitor analysis](competitor-analysis.md); none of the pages read describes matching on expectations before booking (`inferred`) |
| Money | Mentee → payment provider → platform → mentor | The price of a session, minus fees | Whether learners will pay at all and how much (T7.2); a provider willing to onboard a marketplace | A free mentality is the strongest drag on attitude to paying (Nguyen & Tran, 2017). Cashless payments were about 28 times GDP in 2025 (State Bank of Vietnam, 2026); 30 million active e-wallets (Vietstock, 2025). Provider terms: `unknown` |
| Money | Platform → tax authorities | Withheld VAT and personal income tax | Whether the platform counts as the paying party | 5% VAT and 2% income tax on a service by a resident individual, and mentoring is not named (Government of Viet Nam, 2025). Whether it applies: `unknown` |
| Information | Mentor and mentee → platform → vendors | Profiles, chat, session recordings or transcripts | A vendor shortlist and where each one runs | A vendor outside Vietnam is a cross-border transfer needing a filing, and consent is per purpose (National Assembly of Viet Nam, 2025a); under GDPR vendors act as processors (Jekabsone, 2023). Vendor terms: `unknown` |
| Information | Platform → regulators | Account data on request | Account verification and fast replies | Data requests answered within 24 hours, and account verification (National Assembly of Viet Nam, 2025b). Whether it applies to this service: `unknown` |
| Information | Platform → users, through Zalo and Facebook | Reach, notifications, sign-in | Channel terms | Zalo reaches 91.4% of Vietnamese internet users (DataReportal, 2026); its terms widened the personal data it collects (Bao Anh & Binh Khanh, 2025) |
| Trust | Identity infrastructure → platform | A check that a person is who they say | Whether a private platform may use it | VNeID has 83.5 million accounts, about 60 million at level 2 (Thai Khang, 2026). Permission to use it: `unknown` |
| Trust | Platform → mentee | Signals that a mentor is safe and credible | Verification, reviews, disclosure of AI use | Only 32% of scam victims reported to the authorities (VietNamNet Global, 2026). AI use must be disclosed (National Assembly of Viet Nam, 2025c). First answer from the survey (Q23, n = 121): identity verified 73%, reviews 71% and work examples 68% rated 4 or 5 ([F2](../insights/findings/F2.md)). These are stated answers in a convenience sample; whether the signals change what mentees do is `unknown` (T2.1) |
| Trust | Peers and families → mentee | Opinion on whether the service is worth paying for | Who the learner's circle is | Peer opinion raised attitude to paying by 0.46 (Nguyen & Tran, 2017). Adult learners' families: `unknown` |

### Where the flows collide
- **Money and trust meet at the platform.** An account check is asked for by the authorities (2025b) and VNeID could do identity, and payment onboarding probably needs one too (`inferred`), but whether one check can serve all three is `unknown`.
- **Information goes to vendors abroad and to authorities at home.** The first needs consent and a filing, the second needs speed (National Assembly of Viet Nam, 2025a, 2025b). A recording stored with a vendor is exposed to both. Inferred.
- **The free benchmark sets the price floor.** If mentees expect free mentoring (ADPList, 2026; Nguyen & Tran, 2017), the money flow only exists if the value flow is clearly better or different. Inferred.

### What this suggests for Define (inferred, not decisions)
1. The first thing to test with mentees is whether they would pay, and for what, before any payment design (T7.2).
2. The first thing to ask a lawyer or the supervisor is whether the platform withholds tax and files cross-border transfers, since both change the model.
3. Trust signals are the least-sourced flow, so interviews should spend time there (T2.1).

### How the flows could change over time (draft)
The four flows above are a snapshot. The [causal loop diagram](causal-loop-diagram/index.md) draws how they could reinforce or limit each other: trust and proof (the trust flow), mentor earnings and supply (the money flow), and mentor capacity. Every link in it is `assumed` or `inferred`.

![Causal loop diagram, drawn from the system map and survey findings; see the diagram page for the evidence behind each link](causal-loop-diagram/causal-loop.svg)

## Source and limits
Built from the stakeholder map and the PESTEL pages, with two rows updated on 2026-12-24 from the competitor analysis and the survey; no source was opened for this page. Mentor and mentee needs are the owner's exposé and not external evidence. Rows marked `unknown` are open questions, not findings. The diagram shows eight of the flows and leaves out channels, peers and the trust signals to mentees. No flow here was checked with a real mentor, mentee or lawyer.
