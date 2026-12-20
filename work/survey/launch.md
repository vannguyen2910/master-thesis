---
type: "generic"
title: "3. Pilot and launch"
stage: "Discover"
status: "done"
summary: "How to pilot the questionnaire with 3 to 5 people, the clean copy to send them, and the steps to build and publish it in Qualtrics."
takeaways:
  - "Pilot on the text first, one person at a time, thinking aloud; fix the wording, then build in Qualtrics."
  - "Check time, understanding, answer options that do not fit, and the Q12 competitor list."
  - "Do not publish until the pilot is done and the ethics confirmation is in writing."
order: 3
supports: []
---
*Discover, step 1.5. AI draft, 2026-11-12. Part 1 is my proposal with no external source. Part 3 follows the Qualtrics help page on importing surveys ([Import and export surveys](https://www.qualtrics.com/support/survey-platform/survey-module/survey-tools/import-and-export-surveys/)); its menu names are from memory and the import file ([qualtrics-import.txt](qualtrics-import.txt)) has not been tried. I cannot log in to your Qualtrics account, so you do those steps. The pilot copy in part 2 is generated from [questionnaire](questionnaire.md); if you change the questionnaire, ask me to regenerate it.*

*Feeds research questions: none directly. It checks that the [questionnaire](questionnaire.md) will answer the ones in the [plan](plan.md).*

## Part 1. Pilot
### Purpose
Find wording that people misread, options that do not fit them, and the real time it takes, before you send the survey to 100+ people. After launch you cannot change the questions without making the answers hard to compare.

### Who
3 to 5 people, different from each other:
| Pilot person | Why |
|---|---|
| 1 has had a mentor (path A) | Tests Q10 to Q21, including the journey page |
| 1 looked for a mentor but did not find one (path B) | Tests the path with Q13 and no journey page |
| 1 has never looked for a mentor (path C) | Tests Q14 and whether the imagined questions on trust and price still make sense |
| 1 who is not a native English speaker | Tests plain wording |
| 1 living in Vietnam or another country than you | Tests the country list, currency and price answers |
| 1 optional: someone outside your field | Tests whether jargon creeps in |

Rules: volunteers only, nobody who depends on you (see `context/ethics-and-consent.md`), and tell them it is a test of the questions, not of them. Do not record names with their answers. Pilot answers are not counted in the results.

### How (about 20 minutes each)
1. Put the questionnaire text in a shared document or on paper, without the research-question tags. Qualtrics is not built yet, so this tests wording and order, not the tool. Test the tool in a second short round once it is built.
2. Ask them to read each question aloud and say what they think it asks, then answer it. Do not explain. Note where they pause, reread or ask.
3. Time the whole thing with a clock, from the consent page to the last question.
4. Ask three closing questions: What was unclear? Was any question hard to answer honestly? Is anything missing that you expected?
5. Write what happened in the log below straight away.

### Check these four things
1. **Time.** Target is about 7 minutes; time the path for people who have had a mentor separately, since it is longer. If the median is over 8, cut questions. First candidates: Q24, Q8, Q7, Q5.
2. **Understanding.** Anyone who answers a question differently from what it means. Rewrite it, then ask the next pilot person.
3. **Options that do not fit.** Anyone who picks "Other" or says "none of these". Add or reword the option.
4. **Q12, the competitor list.** Do they recognise the names? Do they name a service you did not list? Does ticking from the list feel like guessing? This decides how much to trust Q9 for the competitor analysis.

Specific points to watch:
- Q1 and Q27: is the country list and currency entry easy to use?
- Q11: do people who had a mentor find their route in the list?
- Q16 to Q21: can people remember their last mentoring well enough? Does the stage matrix (Q18) make sense, and is "Did not reach this stage" clear?
- Q22 and Q23: do the two matrices feel repetitive, and does "no teaching qualification" read clearly?
- Q25: does "artificial intelligence (AI)" need an example?
- Q26 to Q28: do people feel pushed to say they would pay?

### Decide after the pilot
| Result | Action |
|---|---|
| A question was misread by 2 or more people | Rewrite it and ask one more person |
| One person had trouble with a question | Note it; change only if the fix is cheap |
| Median time over 8 minutes (or over 10 for people who have had a mentor) | Cut questions before launch |
| A good new option appears more than once | Add it to the list |
| Everything is clear and under 8 minutes | Build in Qualtrics and test the link yourself |

### Log
| Date | Pilot person (type only) | Time | Questions that caused trouble | What they said | Change made |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Part 2. Pilot copy to send
### Instructions for the pilot person (send with the copy)
> Thank you for helping me test a short survey. I am testing the questions, not you. Please read each question aloud, say what you think it is asking, then answer it. If something is unclear or none of the answers fits, say so. I will time it. I will not record your name, and your answers will not be used in the results. Some questions only apply to some people; they are marked, so skip the ones that do not apply to you.

### The survey
#### Consent
> **Finding a mentor: a short survey**
>
> This anonymous survey is part of a master thesis at SRH Fernhochschule about mentoring services. It takes about 7 minutes. You do not need to have had a mentor: we want to hear from anyone who has had one, would like one, or has looked for one. Taking part is voluntary and you can stop at any time. No name or email is collected in this survey. Your answers are used only for this thesis and are reported in groups, never one by one. Contact: [your email here].
>
> ☐ I am 18 or older, I have read this information and I agree to take part.

#### About you
**Q1. Which country do you live in?** *(A list of all countries, in alphabetical order.)*

**Q2. Which best describes you now?**
- Student
- Early in my career (under 3 years of work)
- Experienced (3 or more years of work)
- Changing career
- Other: ______

**Q3. What is your age?**
- 18 to 24
- 25 to 34
- 35 to 44
- 45 or older
- Prefer not to say

**Q4. Which topic would you most want a mentor for?**
- Coding or technology
- A language
- Design
- Leadership or soft skills
- Something else: ______

#### How you learn
**Q5. How do you usually learn a new skill? Select all that apply.**
- Online courses or videos
- Books or articles
- Practising on my own projects
- Learning with friends or a study group
- Asking someone more experienced
- A formal class or degree
- AI tools
- Other: ______

**Q6. When you want to learn something new, which would you prefer?**
- One-to-one mentoring from an experienced person
- A class or course for a group, with general knowledge for everyone
- A mix of both
- It depends on what I want to learn
- Neither, I prefer to learn on my own

**Q7. Why would you prefer that? (optional)** *(Optional.)*
______

**Q8. How much time could you give each week to learning with a mentor, including preparation?**
- Less than 1 hour
- 1 to 2 hours
- 3 to 5 hours
- More than 5 hours
- I am not sure

**Q9. What made you first look for a mentor, or what would make you?**
- Starting a new job or role
- Changing career
- Feeling stuck and needing direction
- Wanting to learn a specific skill
- Preparing for a promotion, interview or exam
- Someone suggested it
- Something else: ______

#### Your experience
**Q10. Have you had a mentor before?**
- Yes, an unpaid mentor
- Yes, a paid mentor
- Yes, both paid and unpaid
- No, I looked for one but did not find one
- No, I have never looked for one

**Q11. How did you find your most recent mentor?** *(Answer only if you have had a mentor.)*
- Friends, family or colleagues
- My employer, school or university
- LinkedIn or another professional network
- A mentoring platform or website
- An online course
- Social media or an online community group
- A search engine
- Other: ______

**Q12. Which of these have you used, or looked at, to find a mentor, tutor or coach? Select all that apply.**
- ADPList
- MentorCruise
- Codementor
- Preply
- italki
- Superpeer
- Clarity.fm
- LinkedIn
- A university or employer mentoring programme
- A Facebook, Zalo, Discord, Reddit or similar community group
- Other website or app, please write the name ______
- None of these

**Q13. What makes it hard to find a mentor? Select all that apply.** *(Answer only if you have had a mentor or have looked for one.)*
- I do not know where to look
- I am not sure about the quality of mentors
- Price
- Lack of time
- It feels awkward to ask
- Nothing, it is easy
- Other: ______

**Q14. Why have you not looked for a mentor? Select all that apply.** *(Answer only if you have never looked for a mentor.)*
- I have not needed one
- I do not know where to start
- I am not sure it would help me
- Price
- Lack of time
- It feels awkward to ask
- Other: ______

**Q15. What is the main thing you want from a mentor?**
- Direction for my career
- Learning a specific skill
- Feedback on my work
- Preparing for interviews or a job change
- Confidence and motivation
- Introductions and a network
- Something else: ______

#### Your most recent mentoring
**Q16. How long did your most recent mentoring last, or has lasted so far?** *(Answer this page only if you have had a mentor.)*
- One session
- Less than 1 month
- 1 to 3 months
- 4 to 6 months
- 7 to 12 months
- More than a year

**Q17. Is it still going, and if it ended, why?**
- It is still going
- It ended: I reached my goal
- It ended: it was not a good fit
- It ended: price
- It ended: lack of time
- It ended: the mentor was not available
- It ended: we lost touch
- It ended: other reason: ______

**Q18. How did you feel at each stage? Choose from 1 = Very negative to 5 = Very positive.**
*Choose one answer in each row.*
- Finding a mentor
- Making first contact
- The first session
- Carrying on after the first few sessions

**Q19. Which stage was the hardest?**
- Finding a mentor
- Making first contact
- The first session
- Carrying on after the first few sessions
- None was hard

**Q20. How much did it help you reach your goal?**
- Not at all
- A little
- Somewhat
- A lot
- Completely

**Q21. In a sentence or two, tell us about your best or worst experience with a mentor. (optional)** *(Optional.)*
______

#### Choosing a mentor
**Q22. How important is each of these when you choose a mentor? Choose from 1 = Not important to 5 = Very important.**
*Choose one answer in each row.*
- They work in the same job or field
- Their years of experience
- Their teaching or coaching style
- They have a similar background to mine
- Reviews from other people
- A free trial session
- The price

**Q23. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them? Choose from 1 = Not at all to 5 = A lot.**
*Choose one answer in each row.*
- Their employer or company is shown
- Reviews from other learners
- Examples of their work or a portfolio
- Their identity is verified
- A trial session
- The platform has checked them

**Q24. How would you most like to find a mentor on a new service?**
- Browse and search profiles myself
- Answer a short questionnaire and get suggestions
- Get suggestions from AI
- Get a recommendation from someone I know
- A mix of these

**Q25. Would you want artificial intelligence (AI) to help you find a mentor?**
- No
- Yes, but only if I am told it is AI
- Yes, whether or not I am told
- I am not sure

#### Paying
**Q26. Would you pay for a mentor?**
- No, I would not pay
- Only if there were no free option
- Yes

**Q27. What is the most you would pay for one hour with a mentor?** *(Write an amount and the currency. Answer Q27 and Q28 only if you did not choose "No, I would not pay".)*
- Amount: ______
- Currency: ______

**Q28. If a free mentoring option were available (for example ADPList), what would you do?**
- I would pay the same
- I would pay less
- I would not pay

**Q29. What is the one thing that would make you try a new mentoring service? (optional)** *(Optional.)*
______

#### Last page
> Thank you for taking part. [The interview and results link is not part of the pilot.]


## Part 3. Qualtrics setup
### 1. Import the questions
File: [qualtrics-import.txt](qualtrics-import.txt) in this folder. It uses Qualtrics' Advanced Format, which is needed for the dropdown, the text boxes and the matrix.
1. In Qualtrics create a new survey: Create a new project, Survey, From scratch, name it "Mentee survey".
2. In the Survey tab open Tools, Import/Export, Import survey, choose the `.txt` file, Import. If it fails, the importer names the line to fix.
3. The page says a UTF-16 file will not upload. This file is plain ASCII, so it should be fine.
4. If the whole import fails, import a small part first (the first block and one question) and add the rest in pieces. That tells you which tag Qualtrics rejects.

### 2. Fix by hand after import
| What | Where | Why |
|---|---|---|
| Q1 country list | Q1 choices, "Add from predefined list", Countries | The import file has a placeholder; Qualtrics has its own country list |
| Contact email in the consent text | First question | Placeholder `YOUR EMAIL HERE` |
| "Other" text boxes | Q2, Q4, Q5, Q9, Q11, Q13, Q14, Q15, Q17 (the "Other", "Something else" or "other reason" choice) and the "Other website or app" choice in Q12: select the choice, enable "Text entry" | Import adds only the label |
| Required answers | Every question except Q7, Q21 and Q29 | Not set by the import |
| Q27 amount | Q27, set the Amount field to accept numbers only | Not set by the import |
| Matrix scales | Q18, Q22, Q23: check the labels show in order, and that "Did not reach this stage" shows on Q18 | Import of matrix scales is the least certain part |
| Thank-you message | Survey Flow, End of Survey, custom message | Text in the questionnaire; add the link to the separate interview form once it exists |

### 3. Logic
*Status on 2026-11-12 in the draft Qualtrics project "Thesis 1.5 Mentee survey v2, 2026-11": built and previewed. Preview results (desktop preview, answers not recorded as responses): declining consent ends the survey; path A ("Yes, a paid mentor") shows Q11, Q12, Q13, Q15 and the journey page, not Q14; path B ("looked but did not find one") shows Q12, Q13, Q15 and skips the journey page; path C ("never looked") shows Q12, Q14, Q15 and skips Q11, Q13 and the journey page; "No, I would not pay" skips Q27 and Q28; "Yes" shows them; "abc" in the Amount field gives "Please enter a valid number"; required answers block Next. Not tested: the phone layout beyond a quick look, the matrix on a small screen, and Vietnamese or other-language use. Still open: the contact email in the consent text and the end message with the interview link. Qualtrics' checker shows one harmless warning (no screen-out flag on the consent exit).*
1. **Consent:** Survey Flow, add an End of Survey element after the first block with the condition "Do you agree to take part?" is "I do not agree, or I am under 18."
2. **Q11:** Display Logic, show only if Q10 is "Yes, an unpaid mentor", "Yes, a paid mentor" or "Yes, both paid and unpaid".
3. **Page "Your most recent mentoring" (Q16 to Q21):** block Display Logic, same condition as Q11.
4. **Q13:** Display Logic, show if Q10 is any "Yes" choice or "No, I looked for one but did not find one".
5. **Q14:** Display Logic, show only if Q10 is "No, I have never looked for one".
6. **Q27 and Q28:** Display Logic, show only if Q26 is not "No, I would not pay".
There is no logic on Q17 any more: "still going" and "why it ended" are one question.

### 4. Anonymous responses
1. Survey options, Security (the name may differ), turn on anonymised responses so IP address and location are not stored.
2. A free account does offer "Anonymize responses" (Survey options, Security), and it is on in the draft project. Where Qualtrics stores the data for a free account is still `unknown`. If you need to, tell respondents in the consent text that Qualtrics may store IP addresses, and say where. Where Qualtrics stores the data for a free account is also `unknown`.
3. Do not add any question or setting that collects a name or an email in this survey.

### 5. Check and publish
1. Preview the survey in English and on a phone. Take it yourself and time it.
2. Check the logic: walk all three paths (done once in preview on 2026-11-12; repeat after any change). Answer "Yes, a paid mentor" at Q10 (you should see Q11, Q13 and Q16 to Q21 but not Q14); then "No, I looked for one but did not find one" (Q13 but not Q11, Q14 or Q16 to Q21); then "No, I have never looked for one" (Q14 but not Q11, Q13 or Q16 to Q21). Also answer "No, I would not pay" at Q26 (Q27 and Q28 hidden) and "I do not agree" at the consent (the survey ends).
3. Do not publish until the pilot is done (see Part 1) and the ethics confirmation is in writing.
4. When ready: Distributions, Anonymous link, copy the link. Free accounts have no email distribution (Qualtrics free-account help), so share the link in your channels.
5. After launch: check responses after one day, and write the final n and the channels in the research log.

## Part 4. Distribution plan (draft 2026-11-18)
Goal: 50 responses as a first milestone, with 100+ still the soft aim. My proposal; no response rates are known, so none are promised.

### What the survey needs from a channel
Mentees only, from anywhere, including people who never had a mentor (paths A, B and C). The questionnaire is English only, so channels that need another language reach fewer people.

### Channels, in the order I suggest
| # | Channel | Cost | Reaches | Watch out for |
|---|---|---|---|---|
| 1 | Your own network: a personal LinkedIn post, direct messages, and a request to share | Free | People like you, mostly professionals | Skews to your circle. Do not ask people who depend on you (`context/ethics-and-consent.md`) |
| 2 | SRH students and alumni, through the course or supervisor channel | Free | Students, a narrow group | Ask the supervisor or course director before posting |
| 3 | ADPList community and mentors who can pass it to their mentees | Free | People already into mentoring, so mostly path A | Check the community rules first; this will over-represent people with a mentor |
| 4 | Vietnamese communities (Zalo and Facebook groups) | Free | The Vietnam lens (T7.1) | Needs the group admin's permission. An English-only form may lose people: a Vietnamese version is not built |
| 5 | Survey exchange: [SurveyCircle](https://www.surveycircle.com/en/faq/) | Free in time (a points exchange: you take others' surveys to move yours up the ranking) | Students and researchers | Recruiting is slow at first, and reviewers say the sample is self-selected and cannot be targeted by age, gender or origin. I did not confirm whether it is free of charge |
| 6 | Reddit r/SampleSize | Free | Anyone online, global | Posts need a flair and a topic title; I only found a 2022 copy of the rules, so read the current ones before posting |
| 7 | Paid panel: [Prolific](https://researcher-help.prolific.com/en/article/2273bd) | Paid. Minimum reward £6 / $8 per hour, recommended £9 / $12, plus platform fees and VAT that I could not confirm | Anyone who signs up, can be screened | Your ethics file says no compensation is planned (`[decide]`). Participants are not necessarily people who want a mentor |

Rough cost for channel 7, my arithmetic and not a quote: at the minimum rate a 7.5-minute survey is about $1.00 per person and at the recommended rate about $1.50, so 50 people is about $50 to $75 before fees and VAT. Prolific checks the rate against the median completion time, and path A may run longer than 7.5 minutes.

### Suggested order and targets (my guess, not measured)
| Week | Channels | Milestone |
|---|---|---|
| 1 | 1, 2, 3 | About 20 responses; check the data after one day |
| 2 | 4, 5 | About 40 in total |
| 3 | 6, then decide on 7 for the gap | 50 |
Re-plan after week 1: how many each channel really gives is `unknown` until you see the counts.

### Make the channels comparable
Give each channel its own tag so you can see where responses come from. In Qualtrics this is an embedded-data field read from the link (for example `?src=linkedin`) set up in Survey Flow. I have not built it. Without it you only see the total.

### Before you post anywhere
1. Pilot done, and any wording fixes made (part 1).
2. Contact email in the consent text, and the thank-you message with the interview link (part 3).
3. Ethics confirmation in writing; consent text matches what you say in the posts.
4. Publish in Qualtrics and copy the anonymous link. Check the free-account limit of 500 responses applies the way you expect.
5. Post text: say it is a short anonymous master thesis survey, about 7 minutes, open to anyone who has had, wants or has looked for a mentor; say there is no reward unless you decide otherwise; give your contact. Do not mention Vietnam as a requirement.

### Open questions
- Is any paid recruitment allowed and affordable (Prolific)? Owner: maybe, decide later; tracked as [D5](../../insights/decisions/D5.md). If yes, the consent text must say people are paid.
- Do you want a Vietnamese version before channel 4?
- Has the pilot been done?

## Source and limits
The pilot guide is a proposal from the plan and questionnaire. With 3 to 5 people you will find obvious problems, not every problem, and friends may be more patient than strangers. The pilot does not test whether the survey reaches 100+ people. The Qualtrics steps use syntax from the page above; the page shows no example for single-line text or for every tag used, and the menu paths are unverified.
