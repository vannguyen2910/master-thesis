---
type: "survey-report"
title: "7. Mentee survey report"
order: 7
stage: "Discover"
status: "done"
summary: "Report of the December 2026 mentee survey for the thesis: method, sample, results by theme, data quality and limits, written against published survey-reporting standards. 121 usable responses, convenience sample."
takeaways:
  - "80% of respondents have had a mentor (97 of 121); the main difficulties in finding one are doubt about mentor quality (57 of 105) and price (47 of 105)."
  - "As signs to trust a mentor with no teaching qualification, identity verification (88 of 121), reviews (86) and work examples (82) are rated 4 or 5 most often."
  - "Stated willingness to pay is high (59 yes, 49 only if there is no free option, 13 no; n = 121), but it is intent, not payment."
supports:
  - "[[E1]]"
---
> **AI draft notes (owner removes this box before submission).** Written by the AI tool on 2026-12-20 from `work/sources/anonymised/survey-mentees-2026-12.csv` and `work/survey/results.md`, against [report-checklist.md](report-checklist.md). Open and unconfirmed: (1) Appendix A must be the questionnaire as it ran in Qualtrics: the live survey's answer options for Q4 differ from `questionnaire.md` version 2, so export it from Qualtrics before submission; (2) ethics confirmation, pilot, duplicate-entry settings and recruitment channel are `unknown`; (3) the thesis formatting rules (citation style, numbering, length) are unknown: APA 7 author-year is used as a placeholder; (4) three figures for you to recompute are listed at the end; (5) in-text citations point to three sources I opened, see [source library](../literature/index.md), whose notes mark what I read and did not read. The owner set the status to Done on 2026-12-20; the open items above are still open.

# Mentee survey report

*Discover, step 1.5. Questions served: themes T2, T3 and T7, listed once in [Survey](index.md) (see [Research questions](../research-questions.md)). The report restates counts and does not answer any research question; marking a question as answered is the owner's step.*

## 1 Summary
- **Who answered (n = 121).** An anonymous online survey in English, open from 2026-11-13 to 2026-12-21, produced 121 usable responses from 27 named countries plus "Other"; 60 respondents live in Vietnam. The sample is a convenience sample and is not representative.
- **Experience of mentoring (n = 121).** 97 have had a mentor (31 unpaid, 38 paid, 28 both); 16 never looked for one and 8 looked and did not find one.
- **Difficulties (n = 105 who had or looked for a mentor).** Doubt about the quality of mentors (57), price (47), not knowing where to look (31) and feeling awkward to ask (29).
- **Trust (n = 121).** For a mentor with experience but no teaching qualification, verified identity, reviews and examples of work are rated 4 or 5 most often.
- **Paying (n = 121).** 59 would pay, 49 only if there were no free option, 13 would not; these are stated intentions.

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
| Dates | 2026-11-13 to 2026-12-21 |
| Administration | Anonymous link, no login. No IP address or location stored (no such column in the export). Duplicate-entry prevention: `unknown`. The consent question ends the survey for people who do not agree or are under 18 |
| Ethics and data protection | Consent asked on the first page. Institutional ethics confirmation: `unknown` (the owner states no review is needed; no written source yet). The analysed file uses new IDs (S001 to S123) |

### 3.2 Data processing and exclusions
**Table 2. From export to usable responses**

| Step | Rows removed | n | Reason |
|---|---|---|---|
| Responses in the export | | 135 | |
| Declined consent (S017, S121) | 2 | 133 | Chose "I do not agree, or I am under 18."; Qualtrics marks it finished |
| Stopped early | 12 | 121 | Stopped at 4% to 36% progress; not used |

The export had 135 responses and 12 stopped early. The analysed file has 123 rows: the 121 usable responses plus S017 and S121, which are excluded from every count in this report, so n is at most 121. Completion rate, as defined by CHERRIES (Eysenbach, 2004): finished divided by those who agreed, 121 of 133 (91%, n = 133). View and participation rates are `unknown`: unique visitors are not in the export. No response was removed for speed, duration or similar answers; these are flagged in section 6. No data were imputed and no weights were used (AAPOR, n.d.): every figure is an unweighted count.

### 3.3 Analysis
Closed questions were counted with `work/survey/summarise.py`, which also runs a self-check against known totals. Percentages are shares of the people who answered that question. For multi-select questions the percentages add to more than 100 percent. No significance tests and no margins of error are reported: AAPOR (2012) states that statistically valid margins of sampling error cannot be developed from nonprobability opt-in surveys, so differences between groups are described as leads. Open answers were read once and grouped into themes by one reader; a theme can overlap with another, and answers in Vietnamese were read in the original.

### 3.4 Use of AI tools
In line with AAPOR's item on disclosing the use of artificial intelligence (AAPOR, n.d.): the AI tool Claude wrote the counting script, ran it, grouped the open answers into themes and drafted this report. The owner checks three figures against the export (see the end of this report) and is responsible for the final text. Theme coding was not checked by a second human coder.

## 4 Sample
**Table 3. Country of residence** (n = 121; five largest groups shown, all others combined)

| Country | Count | % of n |
|---|---|---|
| Vietnam | 60 | 50% |
| United States | 12 | 10% |
| Australia | 7 | 6% |
| Netherlands | 5 | 4% |
| Germany | 4 | 3% |
| All others (23 values) | 33 | 27% |

**Table 4. Current situation (Q2)** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Experienced (3 or more years of work) | 53 | 44% |
| Student | 40 | 33% |
| Early in my career (under 3 years of work) | 20 | 17% |
| Changing career | 6 | 5% |
| Other | 2 | 2% |

**Table 5. Age (Q3)** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| 25 to 34 | 68 | 56% |
| 18 to 24 | 38 | 31% |
| 35 to 44 | 12 | 10% |
| 45 or older | 3 | 2% |

Vietnam accounts for 60 of 121 (50%) and the United States for 12 (10%). 53 respondents have three or more years of work and 40 are students. 68 are aged 25 to 34 (n = 121). The age and situation of the respondents reflect who saw the invitation, not the population of mentees.

## 5 Results
### 5.1 Experience of mentoring and how mentors were found
**97 of 121 have had a mentor, most often found through an employer, school or university (34 of 97); 28 of 121 had used none of the listed services.**

**Table 6. Have you had a mentor? (Q10)** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Yes, a paid mentor | 38 | 31% |
| Yes, an unpaid mentor | 31 | 26% |
| Yes, both paid and unpaid | 28 | 23% |
| No, I have never looked for one | 16 | 13% |
| No, I looked for one but did not find one | 8 | 7% |

- **Finding the latest mentor (Q11, n = 97):** employer, school or university 34; friends, family or colleagues 18; LinkedIn or another professional network 18; mentoring platform or website 13.
- **Length (Q16, n = 97):** 1 to 3 months 35; 4 to 6 months 33.
- **How it ended (Q17, n = 97):** reached the goal 32; still going 20; not a good fit 17.
- **How much it helped (Q20, n = 97):** a lot 41; somewhat 35; a little 16.

**Table 7. Services respondents have used or looked at (Q12, multi-select)** (n = 121; percentages are of respondents)

| Service | Count | % of n |
|---|---|---|
| None of these | 28 | 23% |
| A university or employer mentoring programme | 28 | 23% |
| A Facebook, Zalo, Discord, Reddit or similar community group | 28 | 23% |
| LinkedIn | 23 | 19% |
| MentorCruise | 19 | 16% |
| Codementor | 19 | 16% |
| Superpeer | 16 | 13% |
| ADPList | 13 | 11% |
| italki | 13 | 11% |
| Preply | 11 | 9% |
| Clarity.fm | 4 | 3% |

28 of 121 (23%) had used none of the listed services, as many as had used an employer or university programme or a community group (28 each). Platforms named in the list were used by few: MentorCruise 19, Codementor 19, Superpeer 16, ADPList 13, italki 13, Preply 11, Clarity.fm 4 (n = 121).

### 5.2 What makes finding a mentor hard
**Doubt about mentor quality (57 of 105) and price (47 of 105) are the most common difficulties; 31 of 105 do not know where to look and 29 find it awkward to ask.**

**Table 8. Difficulties in finding a mentor (Q13, multi-select)** (n = 105; asked of people who had or looked for a mentor; percentages are of respondents)

| Difficulty | Count | % of n |
|---|---|---|
| I am not sure about the quality of mentors | 57 | 54% |
| Price | 47 | 45% |
| I do not know where to look | 31 | 30% |
| It feels awkward to ask | 29 | 28% |
| Lack of time | 26 | 25% |
| Nothing, it is easy | 5 | 5% |

Of the 16 who never looked for a mentor (Q14, n = 16), 6 said they had not needed one and 5 were not sure it would help.

### 5.3 What respondents want and how they choose
**Career direction is the most wanted thing (31 of 121), closely followed by feedback on work (29); a mix of one-to-one and group is the most common way to learn (35 of 121); teaching style matters most when choosing (92 of 121 rate it 4 or 5).**

- **Main thing wanted (Q15, n = 121):** direction for a career 31; feedback on work 29; a specific skill 23; confidence and motivation 17.
- **What led them to look (Q9, n = 121):** feeling stuck and needing direction 45; wanting to learn a specific skill 36.
- **Preferred way to learn (Q6, n = 121):** a mix of one-to-one and group 35; "it depends" 28; one-to-one 26; a group class 26; alone 6.

**Table 9. Importance when choosing a mentor, rated 4 or 5 on a 5-point scale (Q22)**

| Item | n | Rated 4 or 5 | % of n |
|---|---|---|---|
| Same job or field | 121 | 79 | 65% |
| Years of experience | 121 | 79 | 65% |
| Teaching or coaching style | 121 | 92 | 76% |
| Similar background | 121 | 46 | 38% |
| Reviews from other people | 121 | 72 | 60% |
| A free trial session | 121 | 66 | 55% |
| The price | 121 | 80 | 66% |

Teaching or coaching style is rated 4 or 5 by the most respondents, and similar background by the fewest.

### 5.4 Trust in a mentor without a teaching qualification
**Verified identity (88 of 121), reviews (86 of 121) and work examples (82 of 121) are rated 4 or 5 most often; showing the mentor's employer is rated lowest (61 of 121).**

**Table 10. Signs that make respondents trust a mentor with real experience but no teaching qualification, rated 4 or 5 (Q23)**

| Item | n | Rated 4 or 5 | % of n |
|---|---|---|---|
| Their employer or company is shown | 121 | 61 | 50% |
| Reviews from other learners | 121 | 86 | 71% |
| Examples of their work or a portfolio | 121 | 82 | 68% |
| Their identity is verified | 121 | 88 | 73% |
| A trial session | 121 | 74 | 61% |
| The platform has checked them | 121 | 78 | 64% |

This shows which signs respondents say matter, not that they change whether they book.

### 5.5 How to find a mentor and willingness to pay
**Recommendation from someone they know is the most chosen way to find a mentor (35 of 121). 59 of 121 would pay and 49 only if there were no free option; these are stated intentions.**

**Table 11. Preferred way to find a mentor on a new service (Q24)** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Get a recommendation from someone I know | 35 | 29% |
| A mix of these | 31 | 26% |
| Browse and search profiles myself | 19 | 16% |
| Answer a short questionnaire and get suggestions | 19 | 16% |
| Get suggestions from AI | 17 | 14% |

**Table 12. Would you pay for a mentor? (Q26, stated intent)** (n = 121)

| Answer | Count | % of n |
|---|---|---|
| Yes | 59 | 49% |
| Only if there were no free option | 49 | 40% |
| No, I would not pay | 13 | 11% |

Among the 108 asked what they would do if a free option existed (Q28, n = 108), 44 would pay less, 44 the same and 20 would not pay.

**Table 13. Would you pay (Q26), by country group and by mentoring history**

| Group | n | Yes | Only if no free option | No |
|---|---|---|---|---|
| Vietnam | 60 | 34 (57%) | 24 (40%) | 2 (3%) |
| Other countries | 61 | 25 (41%) | 25 (41%) | 11 (18%) |

| Group | n | Yes | Only if no free option | No |
|---|---|---|---|---|
| Has had a paid mentor | 66 | 40 (61%) | 22 (33%) | 4 (6%) |
| Has not had a paid mentor | 55 | 19 (35%) | 27 (49%) | 9 (16%) |

The groups are small (60 and 61; 66 and 55) and no test was run; the difference between Vietnam and other countries is a lead, not a finding. The two groups also differ in situation and age, which the counts do not separate.

Price for one hour (Q27, n = 108) was entered as an open amount in many currencies, which were not converted. In US dollars (n = 27) the median is 50; in Vietnamese dong (n = 31) it is 200,000; in euros (n = 11) it is 50. `summarise.py` takes a number typed in the currency box over the amount box, drops ranges and reads a bare number of 30,000 or more as dong (`assumed`). A few entries are unclear (for example "1" in dong) and some currencies appear once, so these medians are rough.

### 5.6 Open answers
Questions Q7 (why that way of learning, 45 answers), Q21 (best or worst mentor experience, 43) and Q29 (one thing that would make you try a new service, 44). Themes can overlap, so counts do not add to the number of answers. Quotes are verbatim, except those marked as translated, which the AI tool translated; the originals are in the anonymised file.

#### Q7: why that way of learning (45)
| Theme | People | Examples |
|---|---|---|
| Both formats help in different ways | 14 | S032: "Having a class helps me with learning from other students, seeing how we approach a topic in different ways. Having a mentor helps me with untangling and solving specific questions from an seasoned perspective." |
| Personal, focused feedback and guidance | 10 | S029: "Its more focused they can point out what im doing right and wrong" |
| Prefer learning alone, by doing, own pace | 5 | S010: "I tend to learn best by doing." |
| Group energy, structure and exchange of views | 6 | S087: "can exchange many opinions with everyone" (translated from Vietnamese) |
| Comfort, less pressure | 2 | S047: "Lessens pressure." |
| Price | 1 | S081: "the price will be cheaper" (translated from Vietnamese) |
| Short, unclear or other (S019, S045, S064, S066, S069, S074, S078) | 7 | S064: "like" |

#### Q21: best or worst mentor experience (43)
| Theme | People | Examples |
|---|---|---|
| Clear or honest feedback, step-by-step guidance | 20 | S061: "My best experience was when my mentor gave me clear, honest feedback and encouraged me to keep going when I wanted to give up. It helped me stay confident and reach my goal." |
| Confidence, motivation, safe to ask | 14 | S070: "My best mentor always created a safe to ask questions and guided me to find answers myself instead of just giving them away." |
| Shared interests or personality made it easier | 4 | S085: "I happened to find that I shared interests and personality with the mentor, and after that we had a very enjoyable talk" (translated from Vietnamese) |
| Something bad (S029, S030, S036, S038, S043, S048, S097, S110) | 8 | S036: "Bad when they just give critical feedback. Good when they make the process collaborative and offer validation, guidance, and corrective feedback" |
| It ended or faded (S038, S048) | 2 | S048: "It was nice that my mentor gave me help for a topic I was unsure of, but after awhile we lost touch naturally." |
| Progress to a goal, good fit or regular meetings (S100, S106, S109, S114) | 4 | S114: "I am close to reaching my goal thanks to the mentor" (translated from Vietnamese) |
| Off topic or unclear (S023, S064) | 2 | S064: "two" |

#### Q29: what would make you try a new service (44)
| Theme | People | Examples |
|---|---|---|
| Mentor quality, experience, real help | 15 | S067: "Mentors with proven, real-world experience in my field and verified reviews from other working professionals." |
| Price | 10 | S055: "Competitive price" |
| Recommendation, reviews or verification | 10 | S029: "Recommendation from a trusted friend or family" |
| Personal motive or need | 5 | S043: "teaching something i do not know" |
| Free trial, intro call or matching first | 10 | S068: "A short intro call or trial session to make sure the mentor understands my career goals before committing" |
| Fit of personality | 3 | S086: "a match between personalities" (translated from Vietnamese) |
| Link to an institution | 2 | S056: "Not being able to find a mentor through my university." |
| Flexible schedule or support (S098, S123) | 2 | S098: "Having experienced mentors, clear guidance, and flexible support that meets my needs." |
| Unclear (S026, S064, S094, S122) | 4 | S064: "make" |

A trial or matching step shows up in Q29 (S061, S068, S077, S092, S097, S101, S108, S110, S112, S117) and a verified, matched mentor in S077: "Verified mentors with real, recent work in my exact niche and a clear matching process before I pay."


## 6 Data quality
- **S017, S121:** answered "I do not agree, or I am under 18." at consent, then the survey ended. Not respondents; left out of every count (n = 121).
- **S064, S107, S122:** answers such as "like", "two", "1000" and "10000" look low effort; closed answers were kept.
- **Very long durations:** S081 100,269 s, S118 86,015 s, S108 83,436 s, S104 82,278 s, S022 5,719 s, S046 4,028 s (page left open). Not an error in the answers, only in the clock.
- **Similar-sounding English answers:** open answers from S058, S060, S061, S065, S067, S068, S070, S077 (Vietnam) and S094, S096, S101, S108, S110, S111, S123 (several countries) are fluent, polished and share a form ("My best experience was..."). I cannot tell whether people wrote them with an AI tool, and I do not treat that as proven. Please check the channel.
- **Vietnamese answers in an English survey:** many people wrote in Vietnamese, so a Vietnamese version would likely have reached more; `unknown`.
- **Fast clusters:** S078 to S087 (except S081) on the evening of 2026-12-18, S094 to S102 on 2026-12-20 around 20:10, and much of S103 to S123 on 2026-12-21 from about 19:00 started close together, probably community posts.

## 7 Limitations
- **Sample.** A self-selected convenience sample, 50% from Vietnam (60 of 121), recruited through the owner's channels; the channel for each person is unknown. Results describe this group only (Eysenbach, 2004; AAPOR, 2012).
- **Representativeness and error.** No weights, no margin of error, no significance test; between-group differences are leads.
- **Stated, not observed.** Willingness to pay, trust signs and preferences are answers to questions, not behaviour. Intent to pay is usually larger than payment; this survey cannot measure the gap.
- **Language.** English only; people who do not read English are not represented.
- **Open answers.** Grouped by one reader (the AI tool) in one pass; no second coder.
- **Unknowns.** Pilot, ethics confirmation, duplicate-entry prevention, unique visitors and the recruitment channel are `unknown`.
- **Attrition.** 12 of 133 consenting respondents stopped early; whether they differ from those who finished is unknown.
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
Recompute these three figures from the export before relying on this report (the survey skill asks for this): (1) Q1 = Vietnam is 60 of 121 usable responses; (2) Q26 = "Yes" is 59 of 121; (3) Q23 "Their identity is verified" rated 4 or 5 is 88 of 121.
