---
type: "survey-results"
title: "5. Mentee survey: results"
order: 5
stage: "Discover"
status: "done"
summary: "88 completed responses (87 usable) to the mentee survey, counted per question from the anonymised file, with open answers grouped by theme and the limits of the sample. Counts only; no question is marked answered."
takeaways:
  - "Most respondents have had a mentor (65 of 87) and many say they would pay: 42 yes, 35 only if there were no free option, 10 no (stated intent, not payment)."
  - "Trust: identity verified (78%), reviews (76%) and work examples (71%) score highest as signs to trust a mentor with no teaching qualification; employer shown scores lowest (53%)."
  - "The sample is a convenience sample, 37 of 88 from Vietnam, English-only questionnaire, channel unknown. It shows what is common in this group, not in all mentees."
supports:
  - "[[E1]]"
---
*Discover, step 1.5. AI draft on 2026-12-20. Counts come from `work/survey/summarise.py` run on [the anonymised file](../sources/anonymised/survey-mentees-2026-12.csv); open answers were read and grouped by me in one pass and are not double-coded. Owner decides what they mean.*

*Feeds themes T2, T3 and T7; the questions are listed once in [Survey](index.md). See [Research questions](../research-questions.md). Questionnaire: [questionnaire](questionnaire.md). Plan: [plan](plan.md).*

## Sample
- **Collected:** 2026-11-13 to 2026-12-20, anonymous link, English questionnaire only (`UserLanguage` is EN for all, yet at least 10 people wrote open answers in Vietnamese).
- **Export:** 100 rows = 87 consenting completes + 1 consent decline marked finished (S017) + 11 unfinished (stopped at 4% to 36%) + 1 survey preview. Unfinished and preview rows are not counted.
- **Usable:** 87. One response marked as finished (S017, 31 seconds) chose "I do not agree, or I am under 18." at the consent question and answered nothing else, so it is not a respondent and each question below has at most 87 answers. I have not removed it from the file; the owner decides.
- **Country (Q1):** Vietnam 37 of 87 (43%); 22 other named countries and one "Other" make up the rest, the largest being the United States (12).
- **Channel:** `unknown`. The export records every response as `anonymous`.
- **Representativeness:** convenience sample; people who chose to answer. No weighting.

## What the counts say (n = 87 unless stated)
All of these describe this sample only.
- **Who:** experienced workers 39 and students 32 are the two biggest groups (Q2); 50 are aged 25 to 34 and 24 are 18 to 24 (Q3).
- **Preferred way to learn (Q6):** a mix 27, one-to-one 23, depends 23, group class 9, alone 5. Only 23 of 87 pick one-to-one outright.
- **Mentor history (Q10):** 24 unpaid, 21 paid, 20 both (65 had a mentor); 16 never looked; 6 looked and did not find one.
- **What makes finding a mentor hard (Q13, n = 71, multi-select):** unsure of mentor quality 39 (55%), price 35 (49%), feels awkward to ask 25 (35%), do not know where to look 23 (32%).
- **Services already used (Q12, multi-select):** none of these 28 (32%); a university or employer programme 23; LinkedIn 20; community groups 15; Codementor 13; MentorCruise 11; ADPList 10; italki 9; Superpeer 9; Preply 8; Clarity.fm 2.
- **Main thing wanted (Q15):** direction for career 22, a specific skill 19, feedback on work 16, confidence and motivation 14.
- **How much it helped (Q20, n = 65):** a lot 31, somewhat 18, a little 12, completely 3, not at all 1.
- **Would pay (Q26), stated intent:** yes 42, only if there were no free option 35, no 10.
- **If a free option exists (Q28, n = 77):** pay less 34, pay the same 26, would not pay 17.
- **Price for one hour (Q27, n = 76):** answered in many currencies and not converted. In USD (25 people) the median is 50; in VND (17) it is 500,000; in EUR (11) it is 50. Some entries are unclear (for example "1" in VND), so treat these as rough. Exchange rates are `assumed` and not applied.
- **Finding a mentor on a new service (Q24):** recommendation from someone they know 29, a mix 23, browse and search 17, questionnaire with suggestions 9, AI suggestions 9.
- **Trust in a mentor with experience but no teaching qualification (Q23), share choosing 4 or 5:** identity verified 78%, reviews 76%, work examples 71%, platform checked 63%, trial session 62%, employer shown 53%.

## Cuts
Groups are small; no significance test was run, so read differences as leads. Each row gives how many answered.

**Would you pay (Q26)**

| Group | n answered | Answers |
|---|---|---|
| Vietnam | 37 | Yes 23; Only if there were no free option 12; No, I would not pay 2 |
| Other countries | 50 | Only if there were no free option 23; Yes 19; No, I would not pay 8 |
| Has had a paid mentor (Q10) | 41 | Yes 28; Only if there were no free option 12; No, I would not pay 1 |
| Has not had a paid mentor | 46 | Only if there were no free option 23; Yes 14; No, I would not pay 9 |

**How to find a mentor (Q24)**

| Group | n answered | Answers |
|---|---|---|
| Vietnam | 37 | Get a recommendation from someone I know 14; A mix of these 8; Browse and search profiles myself 6; Answer a short questionnaire and get suggestions 6; Get suggestions from AI 3 |
| Other countries | 50 | A mix of these 15; Get a recommendation from someone I know 15; Browse and search profiles myself 11; Get suggestions from AI 6; Answer a short questionnaire and get suggestions 3 |

**If a free option exists (Q28)**

| Group | n answered | Answers |
|---|---|---|
| Vietnam | 35 | I would pay the same 18; I would pay less 15; I would not pay 2 |
| Other countries | 42 | I would pay less 19; I would not pay 15; I would pay the same 8 |

**Q23 trust signals, share who chose 4 or 5**

| Signal | n | 4 or 5 |
|---|---|---|
| Employer or company shown | 87 | 46 (53%) |
| Reviews from other learners | 87 | 66 (76%) |
| Examples of work or portfolio | 87 | 62 (71%) |
| Identity verified | 87 | 68 (78%) |
| A trial session | 87 | 54 (62%) |
| Platform has checked them | 87 | 55 (63%) |


Vietnam versus other countries is a different mix of people (age, work stage) as well as location; the counts do not separate these.

## Open answers
Questions Q7 (why that way of learning, 38 answers), Q21 (best or worst mentor experience, 30) and Q29 (one thing that would make you try a new service, 31). Themes can overlap, so counts do not add to the number of answers. Quotes are verbatim.

### Q7: why that way of learning (38)
| Theme | People | Examples |
|---|---|---|
| Both formats help in different ways | 12 | S032: "Having a class helps me with learning from other students, seeing how we approach a topic in different ways. Having a mentor helps me with untangling and solving specific questions from an seasoned perspective." |
| Personal, focused feedback and guidance | 8 | S029: "Its more focused they can point out what im doing right and wrong" |
| Prefer learning alone, by doing, own pace | 5 | S010: "I tend to learn best by doing." |
| Group energy and exchange of views | 3 | S087: "có thể trao đổi nhiều ý kiến với mọi người" |
| Comfort, less pressure | 2 | S047: "Lessens pressure." |
| Price | 1 | S081: "giá cả sẽ rẻ hơn" |
| Short, unclear or other (S019, S045, S064, S066, S069, S074, S078) | 7 | S064: "like" |

### Q21: best or worst mentor experience (30)
| Theme | People | Examples |
|---|---|---|
| Clear or honest feedback, step-by-step guidance | 12 | S061: "My best experience was when my mentor gave me clear, honest feedback and encouraged me to keep going when I wanted to give up. It helped me stay confident and reach my goal." |
| Confidence, motivation, safe to ask | 10 | S070: "My best mentor always created a safe to ask questions and guided me to find answers myself instead of just giving them away." |
| Shared interests or personality made it easier | 4 | S085: "vô tình phát hiện mình có chung sở thích và tính cách với mentor, sau đấy bọn mình đã nói chuyện rất vui" |
| Something bad (S029, S030, S036, S038, S043, S048) | 6 | S036: "Bad when they just give critical feedback. Good when they make the process collaborative and offer validation, guidance, and corrective feedback" |
| It ended or faded (S038, S048) | 2 | S048: "It was nice that my mentor gave me help for a topic I was unsure of, but after awhile we lost touch naturally." |
| Off topic or unclear (S023, S064) | 2 | S064: "two" |

### Q29: what would make you try a new service (31)
| Theme | People | Examples |
|---|---|---|
| Mentor quality, experience, real help | 9 | S067: "Mentors with proven, real-world experience in my field and verified reviews from other working professionals." |
| Price | 6 | S055: "Competitive price" |
| Recommendation, reviews or verification | 5 | S029: "Recommendation from a trusted friend or family" |
| Personal motive or need | 5 | S043: "teaching something i do not know" |
| Free trial, intro call or matching first | 3 | S068: "A short intro call or trial session to make sure the mentor understands my career goals before committing" |
| Fit of personality | 3 | S086: "sự phù hợp giữa tính cách" |
| Link to an institution | 2 | S056: "Not being able to find a mentor through my university." |
| Unclear (S026, S064) | 2 | S064: "make" |

A trial or matching step shows up in Q29 (S061, S068, S077) and a verified, matched mentor in S077: "Verified mentors with real, recent work in my exact niche and a clear matching process before I pay."

## Data quality notes (owner decides)
- **S017:** answered "I do not agree, or I am under 18." at consent, then the survey ended (Qualtrics counts that as finished). Not a respondent; suggest excluding (n = 87).
- **S064:** open answers are "like", "two" and "make". Low effort; its closed answers may still be real.
- **Very long durations:** S081 100,269 s (page left open), S022 5,719 s, S046 4,028 s. Not an error in the answers, only in the clock.
- **Similar-sounding English answers:** eight open answers from Vietnam (S058, S060, S061, S065, S067, S068, S070, S077) are fluent, polished and share a form ("My best experience was..."). I cannot tell whether people wrote them with an AI tool, and I do not treat that as proven. If the owner knows the channel, check it.
- **Vietnamese answers in an English survey:** at least 10 people wrote in Vietnamese, so a Vietnamese version would likely have reached more people; `unknown`.
- **Fast clusters:** S078 to S087 (except S081) started within about 70 minutes on the evening of 2026-12-18, probably one community post.

## All closed questions
Percentages are of the people who answered that question. Multi-select questions (Q5, Q12, Q13, Q14) add up to more than 100%.

**Q1. Which country do you live in?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Vietnam | 37 | 43% |
| United States | 12 | 14% |
| Australia | 5 | 6% |
| Netherlands | 5 | 6% |
| Germany | 4 | 5% |
| United Kingdom | 2 | 2% |
| Brazil | 2 | 2% |
| India | 2 | 2% |
| China | 2 | 2% |
| Singapore | 2 | 2% |
| Japan | 1 | 1% |
| Austria | 1 | 1% |
| Sri Lanka | 1 | 1% |
| Other | 1 | 1% |
| Cyprus | 1 | 1% |
| Egypt | 1 | 1% |
| Canada | 1 | 1% |
| Poland | 1 | 1% |
| Bangladesh | 1 | 1% |
| Pakistan | 1 | 1% |
| Bulgaria | 1 | 1% |
| Kenya | 1 | 1% |
| Algeria | 1 | 1% |
| Oman | 1 | 1% |

**Q2. Which best describes you now?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Experienced (3 or more years of work) | 39 | 45% |
| Student | 32 | 37% |
| Early in my career (under 3 years of work) | 12 | 14% |
| Other | 2 | 2% |
| Changing career | 2 | 2% |

**Q3. What is your age?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| 25 to 34 | 50 | 57% |
| 18 to 24 | 24 | 28% |
| 35 to 44 | 10 | 11% |
| 45 or older | 3 | 3% |

**Q4. Which topic would you most want a mentor for?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Design | 17 | 20% |
| Leadership &  Soft Skills | 11 | 13% |
| A Language | 11 | 13% |
| IT & Software | 9 | 10% |
| Development | 7 | 8% |
| Business | 7 | 8% |
| Marketing | 6 | 7% |
| Finance & Accounting | 5 | 6% |
| Teaching & Academic | 5 | 6% |
| Something else | 3 | 3% |
| Health & Fitness | 3 | 3% |
| Photography, Video & Music | 3 | 3% |

**Q5. How do you usually learn a new skill?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Online courses or videos | 61 | 70% |
| Practising on my own projects | 50 | 57% |
| Asking someone more experienced | 40 | 46% |
| Books or articles | 39 | 45% |
| A formal class or degree | 35 | 40% |
| AI tools | 28 | 32% |
| Learning with friends or a study group | 27 | 31% |

**Q6. When you want to learn something new, which would you prefer?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| A mix of both | 27 | 31% |
| It depends on what I want to learn | 23 | 26% |
| One-to-one mentoring from an experienced person | 23 | 26% |
| A class or course for a group, with general knowledge for everyone | 9 | 10% |
| Neither, I prefer to learn on my own | 5 | 6% |

**Q8. How much time could you give each week to learning with a mentor, including preparation?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| 3 to 5 hours | 40 | 46% |
| 1 to 2 hours | 39 | 45% |
| I am not sure | 3 | 3% |
| More than 5 hours | 3 | 3% |
| Less than 1 hour | 2 | 2% |

**Q9. What made you first look for a mentor, or what would make you?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Feeling stuck and needing direction | 37 | 43% |
| Wanting to learn a specific skill | 26 | 30% |
| Starting a new job or role | 11 | 13% |
| Preparing for a promotion, interview or exam | 6 | 7% |
| Changing career | 5 | 6% |
| Something else | 2 | 2% |

**Q10. Have you had a mentor before?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Yes, an unpaid mentor | 24 | 28% |
| Yes, a paid mentor | 21 | 24% |
| Yes, both paid and unpaid | 20 | 23% |
| No, I have never looked for one | 16 | 18% |
| No, I looked for one but did not find one | 6 | 7% |

**Q11. How did you find your most recent mentor?** (n = 65)

| Answer | Count | % of n |
|---|---|---|
| My employer, school or university | 24 | 37% |
| Friends, family or colleagues | 13 | 20% |
| A mentoring platform or website | 10 | 15% |
| LinkedIn or another professional network | 9 | 14% |
| Social media or an online community group | 4 | 6% |
| An online course | 4 | 6% |
| A search engine | 1 | 2% |

**Q12. Which of these have you used, or looked at, to find a mentor, tutor or coach?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| None of these | 28 | 32% |
| A university or employer mentoring programme | 23 | 26% |
| LinkedIn | 20 | 23% |
| A Facebook, Zalo, Discord, Reddit or similar community group | 15 | 17% |
| Codementor | 13 | 15% |
| MentorCruise | 11 | 13% |
| ADPList | 10 | 11% |
| italki | 9 | 10% |
| Superpeer | 9 | 10% |
| Preply | 8 | 9% |
| Clarity.fm | 2 | 2% |

**Q13. What makes it hard to find a mentor?** (n = 71)

| Answer | Count | % of n |
|---|---|---|
| I am not sure about the quality of mentors | 39 | 55% |
| Price | 35 | 49% |
| It feels awkward to ask | 25 | 35% |
| I do not know where to look | 23 | 32% |
| Lack of time | 17 | 24% |
| Nothing, it is easy | 3 | 4% |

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

**Q15. What is the main thing you want from a mentor?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Direction for my career | 22 | 25% |
| Learning a specific skill | 19 | 22% |
| Feedback on my work | 16 | 18% |
| Confidence and motivation | 14 | 16% |
| Preparing for interviews or a job change | 7 | 8% |
| Introductions and a network | 6 | 7% |
| Something else | 3 | 3% |

**Q16. How long did your most recent mentoring last, or has lasted so far?** (n = 65)

| Answer | Count | % of n |
|---|---|---|
| 4 to 6 months | 23 | 35% |
| 1 to 3 months | 22 | 34% |
| 7 to 12 months | 7 | 11% |
| Less than 1 month | 6 | 9% |
| More than a year | 6 | 9% |
| One session | 1 | 2% |

**Q17. Is it still going, and if it ended, why?** (n = 65)

| Answer | Count | % of n |
|---|---|---|
| It ended: I reached my goal | 23 | 35% |
| It is still going | 15 | 23% |
| It ended: it was not a good fit | 9 | 14% |
| It ended: the mentor was not available | 7 | 11% |
| It ended: lack of time | 5 | 8% |
| It ended: we lost touch | 4 | 6% |
| It ended: price | 2 | 3% |

**Q18_1. How did you feel at each stage?: Finding a mentor** (n = 65, median 4.0)

| Answer | Count | % of n |
|---|---|---|
| 1 | 2 | 3% |
| 2 | 6 | 9% |
| 3 | 20 | 31% |
| 4 | 25 | 38% |
| 5 | 11 | 17% |
| Did not reach this stage | 1 | 2% |

**Q18_2. How did you feel at each stage?: Making first contact** (n = 65, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 2 | 3% |
| 2 | 4 | 6% |
| 3 | 21 | 32% |
| 4 | 21 | 32% |
| 5 | 17 | 26% |

**Q18_3. How did you feel at each stage?: The first session** (n = 65, median 4.0)

| Answer | Count | % of n |
|---|---|---|
| 2 | 5 | 8% |
| 3 | 16 | 25% |
| 4 | 27 | 42% |
| 5 | 16 | 25% |
| Did not reach this stage | 1 | 2% |

**Q18_4. How did you feel at each stage?: Carrying on after the first few sessions** (n = 65, median 4.0)

| Answer | Count | % of n |
|---|---|---|
| 1 | 1 | 2% |
| 2 | 6 | 9% |
| 3 | 15 | 23% |
| 4 | 13 | 20% |
| 5 | 29 | 45% |
| Did not reach this stage | 1 | 2% |

**Q20. How much did it help you reach your goal?** (n = 65)

| Answer | Count | % of n |
|---|---|---|
| A lot | 31 | 48% |
| Somewhat | 18 | 28% |
| A little | 12 | 18% |
| Completely | 3 | 5% |
| Not at all | 1 | 2% |

**Q22_1. How important is each of these when you choose a mentor?: Same job or field** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 4 | 5% |
| 2 | 7 | 8% |
| 3 | 15 | 17% |
| 4 | 33 | 38% |
| 5 | 28 | 32% |

**Q22_2. How important is each of these when you choose a mentor?: Years of experience** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 3 | 3% |
| 2 | 6 | 7% |
| 3 | 20 | 23% |
| 4 | 29 | 33% |
| 5 | 29 | 33% |

**Q22_3. How important is each of these when you choose a mentor?: Teaching or coaching style** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 3 | 3% |
| 3 | 12 | 14% |
| 4 | 32 | 37% |
| 5 | 40 | 46% |

**Q22_4. How important is each of these when you choose a mentor?: Similar background** (n = 87, median 3)

| Answer | Count | % of n |
|---|---|---|
| 1 | 11 | 13% |
| 2 | 20 | 23% |
| 3 | 25 | 29% |
| 4 | 20 | 23% |
| 5 | 11 | 13% |

**Q22_5. How important is each of these when you choose a mentor?: Reviews from other people** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 6 | 7% |
| 2 | 8 | 9% |
| 3 | 20 | 23% |
| 4 | 32 | 37% |
| 5 | 21 | 24% |

**Q22_6. How important is each of these when you choose a mentor?: A free trial session** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 6 | 7% |
| 2 | 8 | 9% |
| 3 | 25 | 29% |
| 4 | 29 | 33% |
| 5 | 19 | 22% |

**Q22_7. How important is each of these when you choose a mentor?: The price** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 1 | 1% |
| 2 | 5 | 6% |
| 3 | 21 | 24% |
| 4 | 30 | 34% |
| 5 | 30 | 34% |

**Q23_1. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Employer or company shown** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 2 | 8 | 9% |
| 3 | 33 | 38% |
| 4 | 29 | 33% |
| 5 | 17 | 20% |

**Q23_2. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Reviews from other learners** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 3 | 3% |
| 2 | 6 | 7% |
| 3 | 12 | 14% |
| 4 | 35 | 40% |
| 5 | 31 | 36% |

**Q23_3. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Examples of work or portfolio** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 4 | 5% |
| 2 | 4 | 5% |
| 3 | 17 | 20% |
| 4 | 36 | 41% |
| 5 | 26 | 30% |

**Q23_4. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: Identity verified** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 5 | 6% |
| 2 | 2 | 2% |
| 3 | 12 | 14% |
| 4 | 29 | 33% |
| 5 | 39 | 45% |

**Q23_5. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: A trial session** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 5 | 6% |
| 2 | 5 | 6% |
| 3 | 23 | 26% |
| 4 | 25 | 29% |
| 5 | 29 | 33% |

**Q23_6. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?: The platform has checked them** (n = 87, median 4)

| Answer | Count | % of n |
|---|---|---|
| 1 | 3 | 3% |
| 2 | 4 | 5% |
| 3 | 25 | 29% |
| 4 | 25 | 29% |
| 5 | 30 | 34% |

**Q24. How would you most like to find a mentor on a new service?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Get a recommendation from someone I know | 29 | 33% |
| A mix of these | 23 | 26% |
| Browse and search profiles myself | 17 | 20% |
| Answer a short questionnaire and get suggestions | 9 | 10% |
| Get suggestions from AI | 9 | 10% |

**Q26. Would you pay for a mentor?** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Yes | 42 | 48% |
| Only if there were no free option | 35 | 40% |
| No, I would not pay | 10 | 11% |

**Q28. If a free mentoring option were available (for example ADPList), what would you do?** (n = 77)

| Answer | Count | % of n |
|---|---|---|
| I would pay less | 34 | 44% |
| I would pay the same | 26 | 34% |
| I would not pay | 17 | 22% |



## Limits
- Convenience sample; Vietnam is 43% and the rest is spread over 22 named countries, so no country other than Vietnam and the United States has more than 5 people.
- Self-selected: people who answer a survey about mentoring are probably interested in it. Non-users are only 22 of 87.
- Stated intent to pay (Q26, Q27, Q28) is not payment; a stated price in mixed currencies is rough.
- English questionnaire only; the pilot with 3 to 5 people (planned in `plan.md`) is not logged, so `unknown`.
- 12 of the 100 rows are not counted (11 unfinished, 1 preview). The unfinished share is 11 of 99 real starts (11%).
- Open answers were grouped by one reader (me) in one pass.

## Source and limits
Source: `work/sources/anonymised/survey-mentees-2026-12.csv` (88 rows, response IDs S001 to S088, made with `work/survey/anonymise.py`; the owner confirmed no further anonymisation is needed and that respondents agreed to the use of their answers). The raw export is in `work/sources/_raw-private/`. This page restates counts; it does not answer any research question. Marking a question `answered` is the owner's step.
