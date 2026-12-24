---
type: "survey-results"
title: "5. Mentee survey: results"
order: 5
stage: "Discover"
status: "done"
summary: "123 completed responses (121 usable) to the mentee survey, with the main counts, open answers grouped by theme, data quality notes and the limits of the sample. Counts for every question are in the full tables. Counts only; no question is marked answered."
takeaways:
  - "Most respondents have had a mentor (97 of 121) and many say they would pay: 59 yes, 49 only if there were no free option, 13 no (stated intent, not payment)."
  - "Trust: identity verified (73%), reviews (71%) and work examples (68%) score highest as signs to trust a mentor with no teaching qualification; employer shown scores lowest (50%)."
  - "The sample is a convenience sample, 60 of 121 from Vietnam, English-only questionnaire, channel unknown. It shows what is common in this group, not in all mentees."
supports:
  - "[[E1]]"
---
*Discover, step 1.5. AI draft on 2026-12-20, updated 2026-12-22. Counts come from `work/survey/scripts/summarise.py` run on [the anonymised file](../sources/anonymised/survey-mentees-2026-12.csv); open answers were read and grouped by me in one pass and are not double-coded. Owner decides what they mean.*

*Feeds themes T2, T3 and T7; the questions are listed once in [Survey](index.md). See [Research questions](../research-questions.md). Questionnaire: [questionnaire](questionnaire.md). Plan: [plan](plan.md).*

## Sample
- **Collected:** 2026-11-13 to 2026-12-21, anonymous link, English questionnaire only (`UserLanguage` is EN for all, yet at least 10 people wrote open answers in Vietnamese).
- **Export:** 135 responses = 121 consenting completes + 2 consent declines marked finished (S017, S121) + 12 unfinished (stopped at 4% to 36%) Unfinished responses are not counted.
- **Usable:** 121. Two responses marked as finished (S017, 31 seconds; S121, 5 seconds) chose "I do not agree, or I am under 18." at the consent question and answered nothing else, so they are not respondents. They stay in the file and `summarise.py` leaves them out.
- **Country (Q1):** Vietnam 60 of 121 (50%); 26 other named countries and one "Other" make up the rest, the largest being the United States (12).
- **Channel:** `unknown`. The export records every response as `anonymous`.
- **Representativeness:** convenience sample; people who chose to answer. No weighting.

## What the counts say (n = 121 unless stated)
All of these describe this sample only.
- **Who:** experienced workers 53 and students 40 are the two biggest groups (Q2); 68 are aged 25 to 34 and 38 are 18 to 24 (Q3).
- **Preferred way to learn (Q6):** a mix 35, depends 28, one-to-one 26, group class 26, alone 6. Only 26 of 121 pick one-to-one outright.
- **Mentor history (Q10):** 38 paid, 31 unpaid, 28 both (97 had a mentor); 16 never looked; 8 looked and did not find one.
- **What makes finding a mentor hard (Q13, n = 105, multi-select):** unsure of mentor quality 57 (54%), price 47 (45%), do not know where to look 31 (30%), feels awkward to ask 29 (28%).
- **Services already used (Q12, multi-select):** none of these 28 (23%); a university or employer programme 28; community groups 28; LinkedIn 23; MentorCruise 19; Codementor 19; Superpeer 16; ADPList 13; italki 13; Preply 11; Clarity.fm 4.
- **Main thing wanted (Q15):** direction for career 31, feedback on work 29, a specific skill 23, confidence and motivation 17.
- **How much it helped (Q20, n = 97):** a lot 41, somewhat 35, a little 16, completely 4, not at all 1.
- **Would pay (Q26), stated intent:** yes 59, only if there were no free option 49, no 13.
- **If a free option exists (Q28, n = 108):** pay less 44, pay the same 44, would not pay 20.
- **Price for one hour (Q27, n = 108):** entered in two free boxes, in many currencies, not converted. `summarise.py` reads the currency and takes a number typed in the currency box over the amount box; ranges are dropped, and a bare number of 30,000 or more with no currency is read as dong (`assumed`). Median in USD 50 (27 people), in VND 200,000 (31), in EUR 50 (11). This rule replaces the hand reading of the first draft, so the medians are not comparable with it. Some entries are unclear (for example "1" in VND), so treat these as rough.
- **Finding a mentor on a new service (Q24):** recommendation from someone they know 35, a mix 31, browse and search 19, questionnaire with suggestions 19, AI suggestions 17.
- **Trust in a mentor with experience but no teaching qualification (Q23), share choosing 4 or 5:** identity verified 73%, reviews 71%, work examples 68%, platform checked 64%, trial session 61%, employer shown 50%.

## Cuts
Groups are small; no significance test was run, so read differences as leads. Each row gives how many answered.

**Would you pay (Q26)**

| Group | n answered | Answers |
|---|---|---|
| Vietnam | 60 | Yes 34; Only if there were no free option 24; No, I would not pay 2 |
| Other countries | 61 | Only if there were no free option 25; Yes 25; No, I would not pay 11 |
| Has had a paid mentor (Q10) | 66 | Yes 40; Only if there were no free option 22; No, I would not pay 4 |
| Has not had a paid mentor | 55 | Only if there were no free option 27; Yes 19; No, I would not pay 9 |

**How to find a mentor (Q24)**

| Group | n answered | Answers |
|---|---|---|
| Vietnam | 60 | Get a recommendation from someone I know 19; A mix of these 15; Get suggestions from AI 9; Answer a short questionnaire and get suggestions 9; Browse and search profiles myself 8 |
| Other countries | 61 | A mix of these 16; Get a recommendation from someone I know 16; Browse and search profiles myself 11; Answer a short questionnaire and get suggestions 10; Get suggestions from AI 8 |

**If a free option exists (Q28)**

| Group | n answered | Answers |
|---|---|---|
| Vietnam | 58 | I would pay the same 31; I would pay less 23; I would not pay 4 |
| Other countries | 50 | I would pay less 21; I would not pay 16; I would pay the same 13 |

**Q23 trust signals, share who chose 4 or 5**

| Signal | n | 4 or 5 |
|---|---|---|
| Employer or company shown | 121 | 61 (50%) |
| Reviews from other learners | 121 | 86 (71%) |
| Examples of work or portfolio | 121 | 82 (68%) |
| Identity verified | 121 | 88 (73%) |
| A trial session | 121 | 74 (61%) |
| Platform has checked them | 121 | 78 (64%) |

Vietnam versus other countries is a different mix of people (age, work stage) as well as location; the counts do not separate these.

## Open answers
*A later coding with a codebook and per-response codes is in [coding.md](coding.md) (2026-12-24); the [report](report.md) uses those counts. Q29 has 43 answers: an earlier count of 44 included S076, who left only blank lines.*

Questions Q7 (why that way of learning, 45 answers), Q21 (best or worst mentor experience, 43) and Q29 (one thing that would make you try a new service, 43). Themes can overlap, so counts do not add to the number of answers. Quotes are verbatim; those written in Vietnamese are shown in English, translated by the AI tool (originals in the anonymised file).

### Q7: why that way of learning (45)
| Theme | People | Examples |
|---|---|---|
| Both formats help in different ways | 14 | S032: "Having a class helps me with learning from other students, seeing how we approach a topic in different ways. Having a mentor helps me with untangling and solving specific questions from an seasoned perspective." |
| Personal, focused feedback and guidance | 10 | S029: "Its more focused they can point out what im doing right and wrong" |
| Prefer learning alone, by doing, own pace | 5 | S010: "I tend to learn best by doing." |
| Group energy, structure and exchange of views | 6 | S087: "can exchange many opinions with everyone" |
| Comfort, less pressure | 2 | S047: "Lessens pressure." |
| Price | 1 | S081: "the price will be cheaper" |
| Short, unclear or other (S019, S045, S064, S066, S069, S074, S078) | 7 | S064: "like" |

### Q21: best or worst mentor experience (43)
| Theme | People | Examples |
|---|---|---|
| Clear or honest feedback, step-by-step guidance | 20 | S061: "My best experience was when my mentor gave me clear, honest feedback and encouraged me to keep going when I wanted to give up. It helped me stay confident and reach my goal." |
| Confidence, motivation, safe to ask | 14 | S070: "My best mentor always created a safe to ask questions and guided me to find answers myself instead of just giving them away." |
| Shared interests or personality made it easier | 4 | S085: "I happened to find that I shared interests and personality with the mentor, and after that we had a very enjoyable talk" |
| Something bad (S029, S030, S036, S038, S043, S048, S097, S110) | 8 | S036: "Bad when they just give critical feedback. Good when they make the process collaborative and offer validation, guidance, and corrective feedback" |
| It ended or faded (S038, S048) | 2 | S048: "It was nice that my mentor gave me help for a topic I was unsure of, but after awhile we lost touch naturally." |
| Progress to a goal, good fit or regular meetings (S100, S106, S109, S114) | 4 | S114: "I am close to reaching my goal thanks to the mentor" |
| Off topic or unclear (S023, S064) | 2 | S064: "two" |

### Q29: what would make you try a new service (43)
| Theme | People | Examples |
|---|---|---|
| Mentor quality, experience, real help | 15 | S067: "Mentors with proven, real-world experience in my field and verified reviews from other working professionals." |
| Price | 10 | S055: "Competitive price" |
| Recommendation, reviews or verification | 10 | S029: "Recommendation from a trusted friend or family" |
| Personal motive or need | 5 | S043: "teaching something i do not know" |
| Free trial, intro call or matching first | 10 | S068: "A short intro call or trial session to make sure the mentor understands my career goals before committing" |
| Fit of personality | 3 | S086: "a match between personalities" |
| Link to an institution | 2 | S056: "Not being able to find a mentor through my university." |
| Flexible schedule or support (S098, S123) | 2 | S098: "Having experienced mentors, clear guidance, and flexible support that meets my needs." |
| Unclear (S026, S064, S094, S122) | 4 | S064: "make" |

A trial or matching step shows up in Q29 (S061, S068, S077, S092, S097, S101, S108, S110, S112, S117) and a verified, matched mentor in S077: "Verified mentors with real, recent work in my exact niche and a clear matching process before I pay."

## Data quality notes (owner decides)
- **S017, S121:** answered "I do not agree, or I am under 18." at consent, then the survey ended. Not respondents; left out of every count (n = 121).
- **S064, S107, S122:** answers such as "like", "two", "1000" and "10000" look low effort; closed answers were kept.
- **Very long durations:** S081 100,269 s, S118 86,015 s, S108 83,436 s, S104 82,278 s, S022 5,719 s, S046 4,028 s (page left open). Not an error in the answers, only in the clock.
- **Similar-sounding English answers:** open answers from S058, S060, S061, S065, S067, S068, S070, S077 (Vietnam) and S094, S096, S101, S108, S110, S111, S123 (several countries) are fluent, polished and share a form ("My best experience was..."). I cannot tell whether people wrote them with an AI tool, and I do not treat that as proven. Please check the channel.
- **Vietnamese answers in an English survey:** many people wrote in Vietnamese, so a Vietnamese version would likely have reached more; `unknown`.
- **Fast clusters:** S078 to S087 (except S081) on the evening of 2026-12-18, S094 to S102 on 2026-12-20 around 20:10, and much of S103 to S123 on 2026-12-21 from about 19:00 started close together, probably community posts.

## Counts for every question
Every question word for word, with counts and percentages, is in [full tables](tables.md). That page is generated from the anonymised file, so the counts are kept in one place only.

## Limits
- Convenience sample; Vietnam is 50% and the rest is spread over 26 named countries, so no country other than Vietnam and the United States has more than 7 people.
- Self-selected: people who answer a survey about mentoring are probably interested in it. Non-users are only 24 of 121.
- Stated intent to pay (Q26, Q27, Q28) is not payment; a stated price in mixed currencies is rough.
- Q19 (hardest stage) and Q25 (AI to help find a mentor) are in the questionnaire but not in the export, so there are no answers to them; the reason is `unknown`.
- English questionnaire only; the pilot with 3 to 5 people (planned in `plan.md`) is not logged, so `unknown`.
- 14 of the 135 responses are not counted (12 unfinished, 2 declines). The unfinished share is 12 of 135 real starts (9%).
- Open answers were grouped by one reader (me) in one pass.

## Source and limits
Source: `work/sources/anonymised/survey-mentees-2026-12.csv` (123 rows, response IDs S001 to S123, made with `work/survey/scripts/anonymise.py`; the owner confirmed no further anonymisation is needed and that respondents agreed to the use of their answers). The raw export is in `work/sources/_raw-private/`. This page restates counts; it does not answer any research question. Marking a question `answered` is the owner's step.
