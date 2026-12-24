---
type: "generic"
title: "Monetization plan"
stage: "Discover"
status: "draft"
summary: "Who could pay for the mentoring service, five pricing models compared, what competitors charge and what the survey says, with a Vietnam layer. It chooses nothing; it says what to test first."
takeaways:
  - "Seven competitor pages read on 2026-12-20 show platform fees from 10% to 33% on the mentor side; the mentee-side fee is rarely printed."
  - "In the survey 59 of 121 said yes to paying and 49 only if there is no free option; that is stated intent, not demand."
  - "No peer-reviewed study of willingness to pay for mentoring was found, and the Vietnam withholding rules may have changed on 1 July 2026."
supports: []
---
*Discover. AI draft, 2026-12-20. Questions served: T7.2 (what learners would pay, what experts would charge, the free benchmark), T7.1 (Vietnam conditions) and T3.4 (platform and matching design) as context. It answers no question. See [Research questions](../research-questions.md). Sources are the rows in the [source library](../literature/index.md) cited below by their ID. Prices keep the currency and date they were read; nothing is converted. Decision [D4](../../insights/decisions/D4.md) stays `proposed`: this page does not decide a model, and the owner decides.*

## Purpose
Decision D4 asks which pricing and monetisation model to use, including the owner's idea of a subscription in which a mentee chooses how many sessions to attend. This page collects what the sources say so the interviews and the decision start from evidence, not guesses.

## Content
### Who could pay
| Payer | What the sources say | Status |
|---|---|---|
| Mentee | In every competitor read the mentee pays for sessions or a membership, except ADPList sign-up, which is free (`ADPList_2026_Pricing`) | Stated by the platforms |
| Mentor | Pays a platform fee out of earnings: 10% to 33% across the seven services (table below) | Stated by the platforms |
| Platform funded by memberships | GrowthMentor says it takes no commission and is funded by mentee Pro memberships (`GrowthMentor_2026_Pricing`); a mentor-side critic says Plato mentors are unpaid and mentees pay about $299 a month (`Orosz_2021_PlatoMentoring`, opinion about 2021) | Stated; the second is opinion |
| Employers, schools, career services | Whether they would fund mentees is `unknown`: the employers' evidence could not be read, and the [stakeholder map](../stakeholder-map.md) lists them as unknown | `unknown` |

### Models compared
| Model | How it works at competitors | Evidence for | Evidence against | Verdict (`inferred`) |
|---|---|---|---|---|
| **Per session** | Codementor: $8 to $15 per 15 minutes for a typical new mentor, $15 to $30 for some experienced ones, 15-minute minimum (`Codementor_2026_Pricing`). Clarity: the expert's per-minute rate, rate not printed (`Clarity_2026_Pricing`). Preply: sample tutor cards $15 to $40 per lesson (`Preply_2026_Pricing`) | Common and easy to understand. Survey: the median price named for one hour is 50 in USD (25 people), 500,000 in VND (17), 50 in EUR (11), unconverted and rough ([survey results](../survey/results.md), Q27) | ADPList's paid option does not allow per-session charging (below) | Test first |
| **Package** | ADPList Advance: the mentor's price covers all sessions in a booking, for example $599 for 3 sessions (`ADPList_2026_Pricing`). Trà Đá Mentor: 899,000 dong for 4 weeks, 1,299,000 dong for 8 weeks, 399,000 dong for group mentoring (`TraDaMentor_2026_Pricing`). italki: packages expire after 6 months (`Italki_2026_Pricing`) | Fits relationships that should last, the thesis's concern (T3.3) | Commits the mentee before they trust the mentor, and trust is the most chosen difficulty (F1) | Test first |
| **Subscription** | Preply: recurring every 28 days, 1 to 5 hours a week, price not printed (`Preply_2026_Pricing`). Codementor Pro: monthly or quarterly, price not printed (`Codementor_2026_Pricing`). MentorX: illustrative member tiers (`MentorX_2026_Pricing`). The owner's idea, a mentee chooses how many sessions to attend, is closest to Preply's hours per week | Recurring revenue is common among the services read | One abstract on online maths tutoring found subscription sessions had the shortest conversations and that engagement may not rise with money spent (`Wang_2025_TutoringPayment`, abstract only; not about willingness to pay). No source read tests a choose-your-sessions plan for mentoring | Test first, as the owner's option |
| **Tiered** | MentorX: Free, 490k and 2.9M VND a month, all labelled illustrative (`MentorX_2026_Pricing`). Mentor-side tiers: Codementor fee 13% to 22% by weekly activity; Preply 100% on a new student's trial then 33% falling to 18% | Rewards the most active mentors | Needs scale; MentorX figures are not real prices | Skip for now |
| **Free tier** | ADPList: sign-up and browsing free, approved mentors never pay, mentees pay at the first booking with a Verified membership, amount not printed (`ADPList_2026_Pricing`) | Survey: 49 of 121 would pay only if there were no free option; if a free option exists, 44 of 108 would pay less, 44 the same, 20 not at all (F3, Q28) | Sets the price floor the system map warned about | Test first, as a response to the benchmark |

### Platform fee and mentor earnings
| Service | Mentor-side fee | Mentee-side fee | Read |
|---|---|---|---|
| ADPList (Advance) | Flat 10% | 3.9% plus 30c card fee (page dated 2023-12-18, `$`) | `ADPList_2026_Pricing` |
| Clarity.fm | 15% of each completed call | Not printed | `Clarity_2026_Pricing` |
| Codementor | 13% to 22% by weekly activity | Service fee per transaction, amount not printed | `Codementor_2026_Pricing` |
| Preply | 100% on the trial with a new student, then 33% falling to 18% | Not printed | `Preply_2026_Pricing` |
| MentorX.me | Fixed 10% | Not printed | `MentorX_2026_Pricing` |
| italki | Commission fee, rate not printed | Platform service fee at checkout, rate not printed | `Italki_2026_Pricing` |
| GrowthMentor | None (says it is not a commission marketplace) | Pro membership, price not printed | `GrowthMentor_2026_Pricing` |

- **Reference point:** a vendor study of the top 100 online marketplaces gives an average take rate of 10% to 30%, sellers pay the fee about 90% of the time, and the advice is to charge the side that is not the constraint (`Sharetribe_2024_TakeRate`, vendor guidance, not independent). Two-sided pricing theory says a platform splits prices between the sides to get both on board (`Rochet_2003_TwoSidedMarkets`, abstract only).
- **What mentors would accept** is `unknown`: assumption [A13](../assumptions-map.md) is untested. The interview block below asks it.

### The free benchmark
- ADPList is free for mentees to join and does not charge approved mentors (`ADPList_2026_Pricing`).
- In the survey, 59 of 121 said yes to paying, 49 only if there were no free option and 13 no. In Vietnam 34 of 60 said yes, in other countries 25 of 61 ([F3](../../insights/findings/F3.md)). Stated intent from a convenience sample.
- A 2017 survey of Vietnamese internet users linked a free mentality to lower attitude to paying for online content ([assumptions map](../assumptions-map.md), A4; `verify`, not re-read here).

### Vietnam layer
- **Price points seen:** Trà Đá Mentor charges 399,000 dong to 1,299,000 dong per person; MentorX listings show 200,000 to 500,000 VND a month for communities and 500,000 VND as an illustrative one-hour call. The survey's median hour is 500,000 in VND (17 people). Nothing is converted, because no rate is cited.
- **Platform withholding:** Decree 117/2025 text, Article 5(2), has platforms withhold VAT of 5% and personal income tax of 2% on services by resident individual sellers (`LuatVietnam_2025_Decree117Text`, Articles 1 to 8 read). Education, tutoring and consulting are not named.
- **This may be out of date.** Decree 252/2026/ND-CP took effect on 1 July 2026 and widens who withholds (`KPMG_2026_Decree252`, `EY_2026_Decree252`). Neither page opened mentions Decree 117 or prints rates, and one search result said Decree 252 replaced Decree 117, which I could not confirm (`verify`).
- **Whether any of this applies to this service is `unknown`.** It needs a lawyer or the supervisor, as the [system map](../system-map.md) already says.

### What is not known
- What a mentee pays at ADPList's first booking, and the mentee-side fees of Clarity, Codementor, Preply, MentorX and italki.
- Subscription prices at Preply, Codementor Pro and GrowthMentor; MentorX and Trà Đá prices may be illustrative or early-stage.
- Whether any competitor lets a mentee choose how many sessions to attend.
- Whether employers or schools would pay.
- Willingness to pay for mentoring from behaviour: no peer-reviewed study of it was found; the one 2025 tutoring study read (abstract only) is about engagement.
- The current Vietnamese withholding rates.

### Interview question block (proposal)
*Mentor questions 2 to 6 were added to block H of the [interview guide](../interviews/guide.md) on 2026-12-20, as Vietnamese probes (owner approved; untested); since the guide was reordered on 2026-12-24 they are in block E (Money). Question 1 is covered by ★7 in that block. The mentee questions were added to the draft [mentee guide](../interviews/mentee-guide.md) on 2026-12-24 (untested).*

**Mentors**
1. What do you charge today, if anything, and how did you decide? (T7.2)
2. How do you prefer to be paid: per session, a package or a monthly amount? (pricing model)
3. What platform fee would feel fair, and what would make it too much? (A13)
4. Who should pay: the mentee, or someone else such as an employer or school? (who pays)
5. If a free mentoring platform existed in your field, what would you do? (free benchmark)
6. Would you offer a plan in which the mentee chooses how many sessions per month? What worries you? (owner's idea)

**Mentees**
1. What have you paid for mentoring or tutoring, and what did you get? (T7.2)
2. When is a free mentor enough, and when would you pay? (free benchmark)
3. Would you rather pay per session, for a block of sessions, or monthly? (pricing model)
4. Would you like to choose how many sessions to attend each month? What would make you hesitate? (owner's idea)
5. Would your employer or school ever pay for this? (who pays)

### What would change this
- Mentors who say they would accept at most 10%: favours the lower fee end seen at ADPList and MentorX.
- Mentees who say free is enough for most needs: favours a free tier plus a paid option, as ADPList does.
- Mentees who like choosing their sessions: moves the subscription row to a design question; those who dislike committing: favours per session.
- A confirmed Vietnamese withholding rule that applies to mentoring: changes net earnings and the fee level.

## Source and limits
- Competitor prices were read on 2026-12-20 through a fetch agent; several figures sit in help articles dated years ago (ADPList 2023) or labelled illustrative (MentorX), and prices change.
- Only the italki payment policy was read fully; the teacher policy was read in part. MentorCruise's fee page (403), the J-PAL study, the full Rochet and Tirole paper and a Baker McKenzie note could not be read, and are not cited.
- Survey figures are stated answers, not payments. Fees are quoted per the page, with who pays each.
