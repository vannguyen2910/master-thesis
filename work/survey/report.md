---
type: "survey-report"
title: "7. Mentee survey report"
order: 7
stage: "Discover"
status: "done"
summary: "Report of the December 2026 mentee survey for the thesis: method, sample, results by theme, data quality and limits, written against published survey-reporting standards. 87 usable responses, convenience sample."
takeaways:
  - "75% of respondents have had a mentor (65 of 87); the main difficulties in finding one are doubt about mentor quality (39 of 71) and price (35 of 71)."
  - "As signs to trust a mentor with no teaching qualification, identity verification (68 of 87), reviews (66) and work examples (62) are rated 4 or 5 most often."
  - "Stated willingness to pay is high (42 yes, 35 only if there is no free option, 10 no; n = 87), but it is intent, not payment."
supports:
  - "[[E1]]"
---
> **AI draft notes (owner removes this box before submission).** Written by the AI tool on 2026-12-20 from `work/sources/anonymised/survey-mentees-2026-12.csv` and `work/survey/results.md`, against [report-checklist.md](report-checklist.md). Open and unconfirmed: (1) Appendix A must be the questionnaire as it ran in Qualtrics: the live survey's answer options for Q4 differ from `questionnaire.md` version 2, so export it from Qualtrics before submission; (2) ethics confirmation, pilot, duplicate-entry settings and recruitment channel are `unknown`; (3) the thesis formatting rules (citation style, numbering, length) are unknown: APA 7 author-year is used as a placeholder; (4) three figures for you to recompute are listed at the end; (5) in-text citations point to three sources I opened, see [source library](../literature/index.md), whose notes mark what I read and did not read. The owner set the status to Done on 2026-12-20; the open items above are still open.

# Mentee survey report

*Discover, step 1.5. Questions served: themes T2, T3 and T7, listed once in [Survey](index.md) (see [Research questions](../research-questions.md)). The report restates counts and does not answer any research question; marking a question as answered is the owner's step.*

## 1 Summary
- **Who answered (n = 87).** An anonymous online survey in English, open from 2026-11-13 to 2026-12-20, produced 87 usable responses from 23 named countries plus "Other"; 37 respondents live in Vietnam. The sample is a convenience sample and is not representative.
- **Experience of mentoring (n = 87).** 65 have had a mentor (24 unpaid, 21 paid, 20 both); 16 never looked for one and 6 looked and did not find one.
- **Difficulties (n = 71 who had or looked for a mentor).** Doubt about the quality of mentors (39), price (35), feeling awkward to ask (25) and not knowing where to look (23).
- **Trust (n = 87).** For a mentor with experience but no teaching qualification, verified identity, reviews and examples of work are rated 4 or 5 most often.
- **Paying (n = 87).** 42 would pay, 35 only if there were no free option, 10 would not; these are stated intentions.

## 2 Purpose and research questions
The survey backs up the mentor and mentee interviews with counts from a larger group. It asks mentees what they have used, what made finding a mentor hard, what they value, what would make them trust an expert without a teaching qualification, how they would like to find a mentor, and what they would pay. It serves the research questions T2.1 (trust signals), T3.1 and RQ2 (criteria for the right mentor), T3.2 (expectations), T3.4 (matching approach), T7.1 (Vietnam conditions), T7.2 (what learners would pay), RQ1 (pain points) and RQ6 (mentee profiles). Mentors are covered by the interviews, not by this survey.

## 3 Method
This section follows the disclosure items of the AAPOR disclosure standards (American Association for Public Opinion Research, n.d.) and the Checklist for Reporting Results of Internet E-Surveys, CHERRIES (Eysenbach, 2004); the mapping is in [report-checklist.md](report-checklist.md).

### 3.1 Design, recruitment and administration
**Table 1. Method at a glance**

| Item | What was done |
|---|---|
| Instrument | Qualtrics web questionnaire, version 2, English only: a consent page and 29 questions (Appendix A). Pre-test: `unknown` (a pilot with 3 to 5 people was planned, not logged) |
| Routing | Q11 and Q16 to Q21 only for people with mentoring experience; Q13 only for those who had or looked for a mentor; Q14 only for those who never looked; Q27 only for those who did not answer "No, I would not pay" at Q26. Randomisation and number of screens: `unknown` |
| Population | Anyone aged 18 or over who has had, would like or has looked for a mentor, worldwide. No sample frame |
| Recruitment | Open link, self-selected sample, the usual case for open web surveys (Eysenbach, 2004). Announcements were drafted for community groups, LinkedIn or Reddit and Vietnamese groups (Zalo, Facebook) in English and Vietnamese (Appendix C). Where each was posted: `unknown`. Channel per respondent: `unknown` (Qualtrics recorded every response as "anonymous") |
| Incentive | None planned; the announcements say there is no reward. Use of a survey exchange or paid panel: `unknown` |
| Dates | 2026-11-13 to 2026-12-20 |
| Administration | Anonymous link, no login. No IP address or location stored (no such column in the export). Duplicate-entry prevention: `unknown`. The consent question ends the survey for people who do not agree or are under 18 |
| Ethics and data protection | Consent asked on the first page. Institutional ethics confirmation: `unknown` (the owner states no review is needed; no written source yet). The analysed file uses new IDs (S001 to S088) |

### 3.2 Data processing and exclusions
**Table 2. From export to usable responses**

| Step | Rows removed | n | Reason |
|---|---|---|---|
| Rows in the export | | 100 | |
| Survey preview | 1 | 99 | Test run, not a respondent |
| Declined consent (S017) | 1 | 98 | Chose "I do not agree, or I am under 18."; Qualtrics marks it finished |
| Stopped early | 11 | 87 | Stopped at 4% to 36% progress; not used |

The export had 100 rows and 11 stopped early. The analysed file has 88 rows: the 87 usable responses plus S017, which is excluded from every count in this report, so n is at most 87. Completion rate, as defined by CHERRIES (Eysenbach, 2004): finished divided by those who agreed, 87 of 98 (89%, n = 98). View and participation rates are `unknown`: unique visitors are not in the export. No response was removed for speed, duration or similar answers; these are flagged in section 6. No data were imputed and no weights were used (AAPOR, n.d.): every figure is an unweighted count.

### 3.3 Analysis
Closed questions were counted with `work/survey/summarise.py`, which also runs a self-check against known totals. Percentages are shares of the people who answered that question. For multi-select questions the percentages add to more than 100 percent. No significance tests and no margins of error are reported: AAPOR (2012) states that statistically valid margins of sampling error cannot be developed from nonprobability opt-in surveys, so differences between groups are described as leads. Open answers were read once and grouped into themes by one reader; a theme can overlap with another, and answers in Vietnamese were read in the original.

### 3.4 Use of AI tools
In line with AAPOR's item on disclosing the use of artificial intelligence (AAPOR, n.d.): the AI tool Claude wrote the counting script, ran it, grouped the open answers into themes and drafted this report. The owner checks three figures against the export (see the end of this report) and is responsible for the final text. Theme coding was not checked by a second human coder.

## 4 Sample
**Table 3. Country of residence** (n = 87; five largest groups shown, all others combined)

| Country | Count | % of n |
|---|---|---|
| Vietnam | 37 | 43% |
| United States | 12 | 14% |
| Australia | 5 | 6% |
| Netherlands | 5 | 6% |
| Germany | 4 | 5% |
| All others (19 values) | 24 | 28% |

**Table 4. Current situation (Q2)** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Experienced (3 or more years of work) | 39 | 45% |
| Student | 32 | 37% |
| Early in my career (under 3 years of work) | 12 | 14% |
| Other | 2 | 2% |
| Changing career | 2 | 2% |

**Table 5. Age (Q3)** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| 25 to 34 | 50 | 57% |
| 18 to 24 | 24 | 28% |
| 35 to 44 | 10 | 11% |
| 45 or older | 3 | 3% |

Vietnam accounts for 37 of 87 (43%) and the United States for 12 (14%). 39 respondents have three or more years of work and 32 are students. 50 are aged 25 to 34 (n = 87). The age and situation of the respondents reflect who saw the invitation, not the population of mentees.

## 5 Results
### 5.1 Experience of mentoring and how mentors were found
**65 of 87 have had a mentor, most often found through an employer, school or university (24 of 65); 28 of 87 had used none of the listed services.**

**Table 6. Have you had a mentor? (Q10)** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Yes, an unpaid mentor | 24 | 28% |
| Yes, a paid mentor | 21 | 24% |
| Yes, both paid and unpaid | 20 | 23% |
| No, I have never looked for one | 16 | 18% |
| No, I looked for one but did not find one | 6 | 7% |

- **Finding the latest mentor (Q11, n = 65):** employer, school or university 24; friends, family or colleagues 13; mentoring platform or website 10.
- **Length (Q16, n = 65):** 1 to 3 months 22; 4 to 6 months 23.
- **How it ended (Q17, n = 65):** reached the goal 23; still going 15; not a good fit 9.
- **How much it helped (Q20, n = 65):** a lot 31; somewhat 18; a little 12.

**Table 7. Services respondents have used or looked at (Q12, multi-select)** (n = 87; percentages are of respondents)

| Service | Count | % of n |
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

28 of 87 (32%) had used none of the listed services. Platforms named in the list were used by few: Codementor 13, MentorCruise 11, ADPList 10, italki 9, Superpeer 9, Preply 8, Clarity.fm 2 (n = 87).

### 5.2 What makes finding a mentor hard
**Doubt about mentor quality (39 of 71) and price (35 of 71) are the most common difficulties; 25 of 71 find it awkward to ask.**

**Table 8. Difficulties in finding a mentor (Q13, multi-select)** (n = 71; asked of people who had or looked for a mentor; percentages are of respondents)

| Difficulty | Count | % of n |
|---|---|---|
| I am not sure about the quality of mentors | 39 | 55% |
| Price | 35 | 49% |
| It feels awkward to ask | 25 | 35% |
| I do not know where to look | 23 | 32% |
| Lack of time | 17 | 24% |
| Nothing, it is easy | 3 | 4% |

Of the 16 who never looked for a mentor (Q14, n = 16), 6 said they had not needed one and 5 were not sure it would help.

### 5.3 What respondents want and how they choose
**Career direction is the most wanted thing (22 of 87); a mix of one-to-one and group is the most common way to learn (27 of 87); teaching style matters most when choosing (72 of 87 rate it 4 or 5).**

- **Main thing wanted (Q15, n = 87):** direction for a career 22; a specific skill 19; feedback on work 16; confidence and motivation 14.
- **What led them to look (Q9, n = 87):** feeling stuck and needing direction 37; wanting to learn a specific skill 26.
- **Preferred way to learn (Q6, n = 87):** a mix of one-to-one and group 27; one-to-one 23; "it depends" 23; a group class 9; alone 5.

**Table 9. Importance when choosing a mentor, rated 4 or 5 on a 5-point scale (Q22)**

| Item | n | Rated 4 or 5 | % of n |
|---|---|---|---|
| Same job or field | 87 | 61 | 70% |
| Years of experience | 87 | 58 | 67% |
| Teaching or coaching style | 87 | 72 | 83% |
| Similar background | 87 | 31 | 36% |
| Reviews from other people | 87 | 53 | 61% |
| A free trial session | 87 | 48 | 55% |
| The price | 87 | 60 | 69% |

Teaching or coaching style is rated 4 or 5 by the most respondents, and similar background by the fewest.

### 5.4 Trust in a mentor without a teaching qualification
**Verified identity (68 of 87), reviews (66 of 87) and work examples (62 of 87) are rated 4 or 5 most often; showing the mentor's employer is rated lowest (46 of 87).**

**Table 10. Signs that make respondents trust a mentor with real experience but no teaching qualification, rated 4 or 5 (Q23)**

| Item | n | Rated 4 or 5 | % of n |
|---|---|---|---|
| Their employer or company is shown | 87 | 46 | 53% |
| Reviews from other learners | 87 | 66 | 76% |
| Examples of their work or a portfolio | 87 | 62 | 71% |
| Their identity is verified | 87 | 68 | 78% |
| A trial session | 87 | 54 | 62% |
| The platform has checked them | 87 | 55 | 63% |

This shows which signs respondents say matter, not that they change whether they book.

### 5.5 How to find a mentor and willingness to pay
**Recommendation from someone they know is the most chosen way to find a mentor (29 of 87). 42 of 87 would pay and 35 only if there were no free option; these are stated intentions.**

**Table 11. Preferred way to find a mentor on a new service (Q24)** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Get a recommendation from someone I know | 29 | 33% |
| A mix of these | 23 | 26% |
| Browse and search profiles myself | 17 | 20% |
| Answer a short questionnaire and get suggestions | 9 | 10% |
| Get suggestions from AI | 9 | 10% |

**Table 12. Would you pay for a mentor? (Q26, stated intent)** (n = 87)

| Answer | Count | % of n |
|---|---|---|
| Yes | 42 | 48% |
| Only if there were no free option | 35 | 40% |
| No, I would not pay | 10 | 11% |

Among the 77 asked what they would do if a free option existed (Q28, n = 77), 34 would pay less, 26 the same and 17 would not pay.

**Table 13. Would you pay (Q26), by country group and by mentoring history**

| Group | n | Yes | Only if no free option | No |
|---|---|---|---|---|
| Vietnam | 37 | 23 (62%) | 12 (32%) | 2 (5%) |
| Other countries | 50 | 19 (38%) | 23 (46%) | 8 (16%) |

| Group | n | Yes | Only if no free option | No |
|---|---|---|---|---|
| Has had a paid mentor | 41 | 28 (68%) | 12 (29%) | 1 (2%) |
| Has not had a paid mentor | 46 | 14 (30%) | 23 (50%) | 9 (20%) |

The groups are small (37 and 50; 41 and 46) and no test was run; the difference between Vietnam and other countries is a lead, not a finding. The two groups also differ in situation and age, which the counts do not separate.

Price for one hour (Q27, n = 77) was entered as an open amount in many currencies, which were not converted. In US dollars (n = 24) the median is 50; in Vietnamese dong (n = 16) it is 500,000; in euros (n = 9) it is 80. A few entries are unclear (for example "1" in dong) and some currencies appear once, so these medians are rough.

### 5.6 Open answers
Questions Q7 (why that way of learning, 38 answers), Q21 (best or worst mentor experience, 30) and Q29 (one thing that would make you try a new service, 31). Themes can overlap, so counts do not add to the number of answers. Quotes are verbatim.

#### Q7: why that way of learning (38)
| Theme | People | Examples |
|---|---|---|
| Both formats help in different ways | 12 | S032: "Having a class helps me with learning from other students, seeing how we approach a topic in different ways. Having a mentor helps me with untangling and solving specific questions from an seasoned perspective." |
| Personal, focused feedback and guidance | 8 | S029: "Its more focused they can point out what im doing right and wrong" |
| Prefer learning alone, by doing, own pace | 5 | S010: "I tend to learn best by doing." |
| Group energy and exchange of views | 3 | S087: "có thể trao đổi nhiều ý kiến với mọi người" |
| Comfort, less pressure | 2 | S047: "Lessens pressure." |
| Price | 1 | S081: "giá cả sẽ rẻ hơn" |
| Short, unclear or other (S019, S045, S064, S066, S069, S074, S078) | 7 | S064: "like" |

#### Q21: best or worst mentor experience (30)
| Theme | People | Examples |
|---|---|---|
| Clear or honest feedback, step-by-step guidance | 12 | S061: "My best experience was when my mentor gave me clear, honest feedback and encouraged me to keep going when I wanted to give up. It helped me stay confident and reach my goal." |
| Confidence, motivation, safe to ask | 10 | S070: "My best mentor always created a safe to ask questions and guided me to find answers myself instead of just giving them away." |
| Shared interests or personality made it easier | 4 | S085: "vô tình phát hiện mình có chung sở thích và tính cách với mentor, sau đấy bọn mình đã nói chuyện rất vui" |
| Something bad (S029, S030, S036, S038, S043, S048) | 6 | S036: "Bad when they just give critical feedback. Good when they make the process collaborative and offer validation, guidance, and corrective feedback" |
| It ended or faded (S038, S048) | 2 | S048: "It was nice that my mentor gave me help for a topic I was unsure of, but after awhile we lost touch naturally." |
| Off topic or unclear (S023, S064) | 2 | S064: "two" |

#### Q29: what would make you try a new service (31)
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


## 6 Data quality
- **S017:** declined consent; excluded (n = 87). Please confirm.
- **S064:** open answers are "like", "two" and "make", which look low effort; its closed answers were kept.
- **Duration:** one response stayed open for about 28 hours (S081), two for more than an hour (S022, S046). Not an error in the answers, only in the clock. The four fastest usable completions took 75 to 88 seconds (S039, S011, S041, S084) and were kept.
- **Similar-sounding answers:** eight English open answers from respondents in Vietnam (S058, S060, S061, S065, S067, S068, S070, S077) are fluent and share a form ("My best experience was..."). I cannot tell whether an AI writing tool was used and do not treat it as proven; the owner may check the recruitment channel.
- **Language:** the questionnaire was English only; at least ten people wrote open answers in Vietnamese.

## 7 Limitations
- **Sample.** A self-selected convenience sample, 43% from Vietnam (37 of 87), recruited through the owner's channels; the channel for each person is unknown. Results describe this group only (Eysenbach, 2004; AAPOR, 2012).
- **Representativeness and error.** No weights, no margin of error, no significance test; between-group differences are leads.
- **Stated, not observed.** Willingness to pay, trust signs and preferences are answers to questions, not behaviour. Intent to pay is usually larger than payment; this survey cannot measure the gap.
- **Language.** English only; people who do not read English are not represented.
- **Open answers.** Grouped by one reader (the AI tool) in one pass; no second coder.
- **Unknowns.** Pilot, ethics confirmation, duplicate-entry prevention, unique visitors and the recruitment channel are `unknown`.
- **Attrition.** 11 of 98 consenting respondents stopped early; whether they differ from those who finished is unknown.
- **Multiple choice.** Closed options can under-report reasons that were not listed; "other" text was used by few.

## 8 What the survey supports and does not support
It supports describing, for this group, how common mentoring is, what makes finding a mentor hard, which trust signs are rated highest and how many say they would pay. It does not test whether any of these will change behaviour, does not represent mentees in general or in Vietnam, and does not cover mentors. Hypotheses H5 (pay) and H6 (trust) are therefore not confirmed or rejected by it.

## 9 Next steps
Use the interviews to test why quality doubt and price matter and how mentees decide in practice; test the strongest trust signs (identity, reviews, work examples) in the concept test; ask mentors the pay and fee questions; clarify the recruitment channel and ethics confirmation before the thesis is submitted.

## References
American Association for Public Opinion Research. (n.d.). *Disclosure standards* (Section III of the AAPOR Code of Professional Ethics and Practices). https://www.aapor.org/standards-and-ethics/disclosure-standards

AAPOR Ad Hoc Committee on Credibility Interval. (2012). *Understanding a "credibility interval" and how it differs from the "margin of sampling error" in a public opinion poll*. American Association for Public Opinion Research. https://aapor.org/statements/understanding-a-credibility-interval-and-how-it-differs-from-the-margin-of-sampling-error-in-a-public-opinion-poll/

Eysenbach, G. (2004). Improving the quality of web surveys: The Checklist for Reporting Results of Internet E-Surveys (CHERRIES). *Journal of Medical Internet Research, 6*(3), e34. https://doi.org/10.2196/jmir.6.3.e34

## Appendices
- **Appendix A:** the questionnaire. Source file [questionnaire.md](questionnaire.md), version 2 (to be replaced by the export from Qualtrics, see the draft notes).
- **Appendix B:** all closed-question tables: [results.md](results.md).
- **Appendix C:** the survey announcements: [posts.md](posts.md).

## Owner check
Recompute these three figures from the export before relying on this report (the survey skill asks for this): (1) Q1 = Vietnam is 37 of 87 usable responses; (2) Q26 = "Yes" is 42 of 87; (3) Q23 "Their identity is verified" rated 4 or 5 is 68 of 87.
