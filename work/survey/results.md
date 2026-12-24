---
type: "survey-results"
title: "5. Mentee survey: results"
order: 5
stage: "Discover"
status: "done"
summary: "123 completed responses (121 usable) to the mentee survey, counted per question from the anonymised file, with open answers grouped by theme and the limits of the sample. Counts only; no question is marked answered."
takeaways:
  - "Most respondents have had a mentor (97 of 121) and many say they would pay: 59 yes, 49 only if there were no free option, 13 no (stated intent, not payment)."
  - "Trust: identity verified (73%), reviews (71%) and work examples (68%) score highest as signs to trust a mentor with no teaching qualification; employer shown scores lowest (50%)."
  - "The sample is a convenience sample, 60 of 121 from Vietnam, English-only questionnaire, channel unknown. It shows what is common in this group, not in all mentees."
supports:
  - "[[E1]]"
---
*Discover, step 1.5. AI draft on 2026-12-20, updated 2026-12-22. Counts come from `work/survey/summarise.py` run on [the anonymised file](../sources/anonymised/survey-mentees-2026-12.csv); open answers were read and grouped by me in one pass and are not double-coded. Owner decides what they mean.*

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
*A later coding with a codebook and per-response codes is in [coding.md](coding.md) (2026-12-24); the [report](report.md) uses those counts. Q29 has 43 answers, not 44.*

Questions Q7 (why that way of learning, 45 answers), Q21 (best or worst mentor experience, 43) and Q29 (one thing that would make you try a new service, 44). Themes can overlap, so counts do not add to the number of answers. Quotes are verbatim; those written in Vietnamese are shown in English, translated by the AI tool (originals in the anonymised file).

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

### Q29: what would make you try a new service (44)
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

## All closed questions
Percentages are of the people who answered that question. Multi-select questions (Q5, Q12, Q13, Q14) add up to more than 100%.

**Q1. Which country do you live in?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Vietnam | 60 | 50% |
| United States | 12 | 10% |
| Australia | 7 | 6% |
| Netherlands | 5 | 4% |
| Germany | 4 | 3% |
| Canada | 3 | 2% |
| United Kingdom | 2 | 2% |
| Brazil | 2 | 2% |
| India | 2 | 2% |
| China | 2 | 2% |
| Singapore | 2 | 2% |
| Algeria | 2 | 2% |
| Afghanistan | 2 | 2% |
| Andorra | 2 | 2% |
| Japan | 1 | 1% |
| Austria | 1 | 1% |
| Sri Lanka | 1 | 1% |
| Other | 1 | 1% |
| Cyprus | 1 | 1% |
| Egypt | 1 | 1% |
| Poland | 1 | 1% |
| Bangladesh | 1 | 1% |
| Pakistan | 1 | 1% |
| Bulgaria | 1 | 1% |
| Kenya | 1 | 1% |
| Oman | 1 | 1% |
| Antigua and Barbuda | 1 | 1% |
| Armenia | 1 | 1% |

**Q2. Which best describes you now?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Experienced (3 or more years of work) | 53 | 44% |
| Student | 40 | 33% |
| Early in my career (under 3 years of work) | 20 | 17% |
| Changing career | 6 | 5% |
| Other | 2 | 2% |

**Q3. What is your age?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| 25 to 34 | 68 | 56% |
| 18 to 24 | 38 | 31% |
| 35 to 44 | 12 | 10% |
| 45 or older | 3 | 2% |

**Q4. Which topic would you most want a mentor for?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Design | 23 | 19% |
| A Language | 18 | 15% |
| Leadership &  Soft Skills | 16 | 13% |
| Business | 12 | 10% |
| Marketing | 11 | 9% |
| Development | 10 | 8% |
| IT & Software | 9 | 7% |
| Teaching & Academic | 6 | 5% |
| Finance & Accounting | 5 | 4% |
| Health & Fitness | 4 | 3% |
| Photography, Video & Music | 4 | 3% |
| Something else | 3 | 2% |

**Q5. How do you usually learn a new skill?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Online courses or videos | 74 | 61% |
| Practising on my own projects | 59 | 49% |
| Asking someone more experienced | 51 | 42% |
| Books or articles | 49 | 40% |
| A formal class or degree | 39 | 32% |
| Learning with friends or a study group | 38 | 31% |
| AI tools | 33 | 27% |

**Q6. When you want to learn something new, which would you prefer?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| A mix of both | 35 | 29% |
| It depends on what I want to learn | 28 | 23% |
| One-to-one mentoring from an experienced person | 26 | 21% |
| A class or course for a group, with general knowledge for everyone | 26 | 21% |
| Neither, I prefer to learn on my own | 6 | 5% |

**Q8. How much time could you give each week to learning with a mentor, including preparation?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| 3 to 5 hours | 60 | 50% |
| 1 to 2 hours | 46 | 38% |
| More than 5 hours | 9 | 7% |
| Less than 1 hour | 3 | 2% |
| I am not sure | 3 | 2% |

**Q9. What made you first look for a mentor, or what would make you?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Feeling stuck and needing direction | 45 | 37% |
| Wanting to learn a specific skill | 36 | 30% |
| Starting a new job or role | 17 | 14% |
| Preparing for a promotion, interview or exam | 13 | 11% |
| Changing career | 8 | 7% |
| Something else | 2 | 2% |

**Q10. Have you had a mentor before?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Yes, a paid mentor | 38 | 31% |
| Yes, an unpaid mentor | 31 | 26% |
| Yes, both paid and unpaid | 28 | 23% |
| No, I have never looked for one | 16 | 13% |
| No, I looked for one but did not find one | 8 | 7% |

**Q11. How did you find your most recent mentor?** (n = 97)

| Answer | Count | % of n |
|---|---|---|
| My employer, school or university | 34 | 35% |
| Friends, family or colleagues | 18 | 19% |
| LinkedIn or another professional network | 18 | 19% |
| A mentoring platform or website | 13 | 13% |
| An online course | 7 | 7% |
| Social media or an online community group | 6 | 6% |
| A search engine | 1 | 1% |

**Q12. Which of these have you used, or looked at, to find a mentor, tutor or coach?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| A university or employer mentoring programme | 28 | 23% |
| A Facebook, Zalo, Discord, Reddit or similar community group | 28 | 23% |
| None of these | 28 | 23% |
| LinkedIn | 23 | 19% |
| MentorCruise | 19 | 16% |
| Codementor | 19 | 16% |
| Superpeer | 16 | 13% |
| ADPList | 13 | 11% |
| italki | 13 | 11% |
| Preply | 11 | 9% |
| Clarity.fm | 4 | 3% |

**Q13. What makes it hard to find a mentor?** (n = 105)

| Answer | Count | % of n |
|---|---|---|
| I am not sure about the quality of mentors | 57 | 54% |
| Price | 47 | 45% |
| I do not know where to look | 31 | 30% |
| It feels awkward to ask | 29 | 28% |
| Lack of time | 26 | 25% |
| Nothing, it is easy | 5 | 5% |

**Q14. Why have you not looked for a mentor?** (n = 16)

| Answer | Count | % of n |
|---|---|---|
| I have not needed one | 6 | 38% |
| I am not sure it would help me | 5 | 31% |
| I do not know where to start | 4 | 25% |
| It feels awkward to ask | 4 | 25% |
| Lack of time | 4 | 25% |
| Other | 2 | 12% |
| Price | 2 | 12% |

**Q15. What is the main thing you want from a mentor?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Direction for my career | 31 | 26% |
| Feedback on my work | 29 | 24% |
| Learning a specific skill | 23 | 19% |
| Confidence and motivation | 17 | 14% |
| Preparing for interviews or a job change | 11 | 9% |
| Introductions and a network | 7 | 6% |
| Something else | 3 | 2% |

**Q16. How long did your most recent mentoring last, or has lasted so far?** (n = 97)

| Answer | Count | % of n |
|---|---|---|
| 1 to 3 months | 35 | 36% |
| 4 to 6 months | 33 | 34% |
| Less than 1 month | 11 | 11% |
| 7 to 12 months | 10 | 10% |
| More than a year | 7 | 7% |
| One session | 1 | 1% |

**Q17. Is it still going, and if it ended, why?** (n = 97)

| Answer | Count | % of n |
|---|---|---|
| It ended: I reached my goal | 32 | 33% |
| It is still going | 20 | 21% |
| It ended: it was not a good fit | 17 | 18% |
| It ended: lack of time | 9 | 9% |
| It ended: price | 8 | 8% |
| It ended: the mentor was not available | 7 | 7% |
| It ended: we lost touch | 4 | 4% |

**Q18_1. How did you feel at each stage?: Finding a mentor** (n = 97, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 3 | 3% |
| 2 | 9 | 9% |
| 3 | 28 | 29% |
| 4 | 36 | 37% |
| 5 | 19 | 20% |
| Did not reach this stage | 2 | 2% |

**Q18_2. How did you feel at each stage?: Making first contact** (n = 97, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 2 | 2% |
| 2 | 7 | 7% |
| 3 | 30 | 31% |
| 4 | 30 | 31% |
| 5 | 28 | 29% |

**Q18_3. How did you feel at each stage?: The first session** (n = 97, median 4)

| Answer | Count | % of n |
|---|---|---|
| 2 | 9 | 9% |
| 3 | 23 | 24% |
| 4 | 44 | 45% |
| 5 | 20 | 21% |
| Did not reach this stage | 1 | 1% |

**Q18_4. How did you feel at each stage?: Carrying on after the first few sessions** (n = 97, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 1 | 1% |
| 2 | 9 | 9% |
| 3 | 20 | 21% |
| 4 | 28 | 29% |
| 5 | 38 | 39% |
| Did not reach this stage | 1 | 1% |

**Q20. How much did it help you reach your goal?** (n = 97)

| Answer | Count | % of n |
|---|---|---|
| A lot | 41 | 42% |
| Somewhat | 35 | 36% |
| A little | 16 | 16% |
| Completely | 4 | 4% |
| Not at all | 1 | 1% |

**Q22_1. How important is each of these when you choose a mentor?: Same job or field** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 4 | 3% |
| 2 | 13 | 11% |
| 3 | 25 | 21% |
| 4 | 47 | 39% |
| 5 | 32 | 26% |

**Q22_2. How important is each of these when you choose a mentor?: Years of experience** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 4 | 3% |
| 2 | 10 | 8% |
| 3 | 28 | 23% |
| 4 | 47 | 39% |
| 5 | 32 | 26% |

**Q22_3. How important is each of these when you choose a mentor?: Teaching or coaching style** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 4 | 3% |
| 2 | 3 | 2% |
| 3 | 22 | 18% |
| 4 | 44 | 36% |
| 5 | 48 | 40% |

**Q22_4. How important is each of these when you choose a mentor?: Similar background** (n = 121, median 3)

| Answer | Count | % of n |
|---|---|---|
| 1 | 12 | 10% |
| 2 | 24 | 20% |
| 3 | 39 | 32% |
| 4 | 27 | 22% |
| 5 | 19 | 16% |

**Q22_5. How important is each of these when you choose a mentor?: Reviews from other people** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 6 | 5% |
| 2 | 14 | 12% |
| 3 | 29 | 24% |
| 4 | 48 | 40% |
| 5 | 24 | 20% |

**Q22_6. How important is each of these when you choose a mentor?: A free trial session** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 6 | 5% |
| 2 | 11 | 9% |
| 3 | 38 | 31% |
| 4 | 42 | 35% |
| 5 | 24 | 20% |

**Q22_7. How important is each of these when you choose a mentor?: The price** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 1 | 1% |
| 2 | 10 | 8% |
| 3 | 30 | 25% |
| 4 | 39 | 32% |
| 5 | 41 | 34% |

**Q23_1. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Employer or company shown** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 2 | 2% |
| 2 | 14 | 12% |
| 3 | 44 | 36% |
| 4 | 42 | 35% |
| 5 | 19 | 16% |

**Q23_2. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Reviews from other learners** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 4 | 3% |
| 2 | 9 | 7% |
| 3 | 22 | 18% |
| 4 | 46 | 38% |
| 5 | 40 | 33% |

**Q23_3. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Examples of work or portfolio** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 5 | 4% |
| 2 | 7 | 6% |
| 3 | 27 | 22% |
| 4 | 55 | 45% |
| 5 | 27 | 22% |

**Q23_4. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Identity verified** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 7 | 6% |
| 2 | 4 | 3% |
| 3 | 22 | 18% |
| 4 | 39 | 32% |
| 5 | 49 | 40% |

**Q23_5. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: A trial session** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 6 | 5% |
| 2 | 9 | 7% |
| 3 | 32 | 26% |
| 4 | 36 | 30% |
| 5 | 38 | 31% |

**Q23_6. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: The platform has checked them** (n = 121, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 3 | 2% |
| 2 | 8 | 7% |
| 3 | 32 | 26% |
| 4 | 38 | 31% |
| 5 | 40 | 33% |

**Q24. How would you most like to find a mentor on a new service?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Get a recommendation from someone I know | 35 | 29% |
| A mix of these | 31 | 26% |
| Browse and search profiles myself | 19 | 16% |
| Answer a short questionnaire and get suggestions | 19 | 16% |
| Get suggestions from AI | 17 | 14% |

**Q26. Would you pay for a mentor?** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Yes | 59 | 49% |
| Only if there were no free option | 49 | 40% |
| No, I would not pay | 13 | 11% |

**Q28. If a free mentoring option were available (for example ADPList), what would you do?** (n = 108)

| Answer | Count | % of n |
|---|---|---|
| I would pay the same | 44 | 41% |
| I would pay less | 44 | 41% |
| I would not pay | 20 | 19% |



## Limits
- Convenience sample; Vietnam is 50% and the rest is spread over 26 named countries, so no country other than Vietnam and the United States has more than 7 people.
- Self-selected: people who answer a survey about mentoring are probably interested in it. Non-users are only 24 of 121.
- Stated intent to pay (Q26, Q27, Q28) is not payment; a stated price in mixed currencies is rough.
- English questionnaire only; the pilot with 3 to 5 people (planned in `plan.md`) is not logged, so `unknown`.
- 14 of the 135 responses are not counted (12 unfinished, 2 declines). The unfinished share is 12 of 135 real starts (9%).
- Open answers were grouped by one reader (me) in one pass.

## Source and limits
Source: `work/sources/anonymised/survey-mentees-2026-12.csv` (123 rows, response IDs S001 to S123, made with `work/survey/anonymise.py`; the owner confirmed no further anonymisation is needed and that respondents agreed to the use of their answers). The raw export is in `work/sources/_raw-private/`. This page restates counts; it does not answer any research question. Marking a question `answered` is the owner's step.
