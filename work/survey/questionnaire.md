---
type: "generic"
title: "Questionnaire (English)"
stage: "Discover"
status: "draft"
summary: "The English mentee survey, ready to paste into Qualtrics: consent, 29 questions with answer options and display rules, and the thank-you message. Version 2 adds learning behaviour and a journey section for personas and the journey map."
takeaways:
  - "29 questions plus consent, about 7 minutes (a guess until the pilot); 9 minutes or more on the path for people who have had a mentor."
  - "Version 2 collects what personas (2.1) and the journey map (2.3) need: learning behaviour, trigger, how they found a mentor, how long it lasted and why it ended, feelings by stage, and the hardest stage."
  - "Price is asked as an open amount, so no price bands are guessed. Not piloted yet."
order: 2
supports: []
---
*Discover, step 1.5. Version 2, AI draft on 2026-11-12 from [survey plan](plan.md), after the owner said the survey should also feed mentee personas and the journey map. Copy the text into Qualtrics, or import [qualtrics-import.txt](qualtrics-import.txt). Square brackets are settings or placeholders, not text for respondents. The italic tag after each question names what it serves, for your reference only. Not piloted. Owner decides.*

*Feeds research questions: T2.1, T3.1, T3.2, T3.4, T7.1, T7.2, RQ1, RQ2 and RQ6; T3.3, RQ4, T4.1 and T5.1 only as pointers or cuts. Also feeds the competitor list (step 1.3), personas (2.1) and the journey map (2.3). See [Research questions](../research-questions.md).*

## Purpose
The mentee survey that backs up the interviews. It is open to anyone worldwide and is anonymous. Version 2 also records how people learn and what happened in their last mentoring, so the personas and the journey map have survey data beside the interviews.

## Content

### Page 1. Consent
> **Finding a mentor: a short survey**
>
> This anonymous survey is part of a master thesis at SRH Fernhochschule about mentoring services. It takes about 7 minutes. You do not need to have had a mentor: we want to hear from anyone who has had one, would like one, or has looked for one. Taking part is voluntary and you can stop at any time. No name or email is collected in this survey. Your answers are used only for this thesis and are reported in groups, never one by one. Contact: [YOUR EMAIL].
>
> Question: **Do you agree to take part?**
> - I am 18 or older, I have read this information and I agree to take part.
> - I do not agree, or I am under 18.

[Put the consent text and this question in one Qualtrics question. If "I do not agree" is chosen, end the survey.]

### Page 2. About you
**Q1. Which country do you live in?** [Dropdown, full country list in alphabetical order for everyone; required] *(T7.1 cut)*

**Q2. Which best describes you now?** [Single choice; required] *(RQ6 cut, persona)*
- Student
- Early in my career (under 3 years of work)
- Experienced (3 or more years of work)
- Changing career
- Other: [short text]

**Q3. What is your age?** [Single choice; required] *(RQ6 cut, persona)*
- 18 to 24
- 25 to 34
- 35 to 44
- 45 or older
- Prefer not to say

**Q4. Which topic would you most want a mentor for?** [Single choice; required] *(T4.1, RQ6 cut, persona)*
- Coding or technology
- A language
- Design
- Leadership or soft skills
- Something else: [short text]

### Page 3. How you learn
**Q5. How do you usually learn a new skill? Select all that apply.** [Multi choice; required] *(Learning behaviour, persona)*
- Online courses or videos
- Books or articles
- Practising on my own projects
- Learning with friends or a study group
- Asking someone more experienced
- A formal class or degree
- AI tools
- Other: [short text]

**Q6. When you want to learn something new, which would you prefer?** [Single choice; required] *(Mentoring vs class, persona, context for the Main question)*
- One-to-one mentoring from an experienced person
- A class or course for a group, with general knowledge for everyone
- A mix of both
- It depends on what I want to learn
- Neither, I prefer to learn on my own

**Q7. Why would you prefer that? (optional)** [Text box; optional] *(Mentoring vs class, reasons, persona voice)*

**Q8. How much time could you give each week to learning with a mentor, including preparation?** [Single choice; required] *(Learning behaviour, persona)*
- Less than 1 hour
- 1 to 2 hours
- 3 to 5 hours
- More than 5 hours
- I am not sure

**Q9. What made you first look for a mentor, or what would make you?** [Single choice; required] *(Journey trigger, T3.2)*
- Starting a new job or role
- Changing career
- Feeling stuck and needing direction
- Wanting to learn a specific skill
- Preparing for a promotion, interview or exam
- Someone suggested it
- Something else: [short text]

### Page 4. Your experience
**Q10. Have you had a mentor before?** [Single choice; required] *(RQ1, RQ6 cut, persona, journey branch (splits the survey into three paths))*
- Yes, an unpaid mentor
- Yes, a paid mentor
- Yes, both paid and unpaid
- No, I looked for one but did not find one
- No, I have never looked for one

**Q11. How did you find your most recent mentor?** [Single choice; required; shown only if Q10 is any "Yes" choice] *(RQ1, competitor list, journey touchpoint)*
- Friends, family or colleagues
- My employer, school or university
- LinkedIn or another professional network
- A mentoring platform or website
- An online course
- Social media or an online community group
- A search engine
- Other: [short text]

**Q12. Which of these have you used, or looked at, to find a mentor, tutor or coach? Select all that apply.** [Multi choice; required] *(RQ1, T3.4, competitor list, journey touchpoint)*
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
- Other website or app, please write the name
- None of these

**Q13. What makes it hard to find a mentor? Select all that apply.** [Multi choice; required; shown only if Q10 is any "Yes" choice or "No, I looked for one but did not find one"] *(RQ1, journey pain point)*
- I do not know where to look
- I am not sure about the quality of mentors
- Price
- Lack of time
- It feels awkward to ask
- Nothing, it is easy
- Other: [short text]

**Q14. Why have you not looked for a mentor? Select all that apply.** [Multi choice; required; shown only if Q10 is "No, I have never looked for one"] *(RQ1, persona (non-adopters))*
- I have not needed one
- I do not know where to start
- I am not sure it would help me
- Price
- Lack of time
- It feels awkward to ask
- Other: [short text]

**Q15. What is the main thing you want from a mentor?** [Single choice; required] *(T3.2, RQ6, persona goal)*
- Direction for my career
- Learning a specific skill
- Feedback on my work
- Preparing for interviews or a job change
- Confidence and motivation
- Introductions and a network
- Something else: [short text]

### Page 5. Your most recent mentoring
[Show this whole page only if Q10 is "Yes, an unpaid mentor", "Yes, a paid mentor" or "Yes, both paid and unpaid".]
**Q16. How long did your most recent mentoring last, or has lasted so far?** [Single choice; required] *(RQ4 pointer, T3.3 pointer, journey)*
- One session
- Less than 1 month
- 1 to 3 months
- 4 to 6 months
- 7 to 12 months
- More than a year

**Q17. Is it still going, and if it ended, why?** [Single choice; required] *(Journey, RQ4 pointer)*
- It is still going
- It ended: I reached my goal
- It ended: it was not a good fit
- It ended: price
- It ended: lack of time
- It ended: the mentor was not available
- It ended: we lost touch
- It ended: other reason: [short text]

**Q18. How did you feel at each stage? Choose from 1 = Very negative to 5 = Very positive.** [Matrix, one row each; required] *(Journey emotion)*
Rows:
- Finding a mentor
- Making first contact
- The first session
- Carrying on after the first few sessions
Scale: 1 Very negative / 2 / 3 / 4 / 5 Very positive / Did not reach this stage

**Q19. Which stage was the hardest?** [Single choice; required] *(Journey pain point)*
- Finding a mentor
- Making first contact
- The first session
- Carrying on after the first few sessions
- None was hard

**Q20. How much did it help you reach your goal?** [Single choice; required] *(Journey outcome)*
- Not at all
- A little
- Somewhat
- A lot
- Completely

**Q21. In a sentence or two, tell us about your best or worst experience with a mentor. (optional)** [Text box; optional] *(Journey voice, quotes)*

### Page 6. Choosing a mentor
**Q22. How important is each of these when you choose a mentor? Choose from 1 = Not important to 5 = Very important.** [Matrix, one row each; required] *(T3.1, RQ2, persona)*
Rows:
- They work in the same job or field
- Their years of experience
- Their teaching or coaching style
- They have a similar background to mine
- Reviews from other people
- A free trial session
- The price
Scale: 1 Not important / 2 / 3 / 4 / 5 Very important

**Q23. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them? Choose from 1 = Not at all to 5 = A lot.** [Matrix, one row each; required] *(T2.1, persona)*
Rows:
- Their employer or company is shown
- Reviews from other learners
- Examples of their work or a portfolio
- Their identity is verified
- A trial session
- The platform has checked them
Scale: 1 Not at all / 2 / 3 / 4 / 5 A lot

**Q24. How would you most like to find a mentor on a new service?** [Single choice; required] *(T3.4)*
- Browse and search profiles myself
- Answer a short questionnaire and get suggestions
- Get suggestions from AI
- Get a recommendation from someone I know
- A mix of these

**Q25. Would you want artificial intelligence (AI) to help you find a mentor?** [Single choice; required] *(T5.1 cut only, persona)*
- No
- Yes, but only if I am told it is AI
- Yes, whether or not I am told
- I am not sure

### Page 7. Paying
[Q27 and Q28 only if Q26 is not "No, I would not pay".]
**Q26. Would you pay for a mentor?** [Single choice; required] *(T7.2, persona)*
- No, I would not pay
- Only if there were no free option
- Yes

**Q27. What is the most you would pay for one hour with a mentor?** [Two fields: amount (number) and currency; required; shown only if Q26 is not "No, I would not pay"] *(T7.2, persona)*
- Field: Amount
- Field: Currency

**Q28. If a free mentoring option were available (for example ADPList), what would you do?** [Single choice; required; shown only if Q26 is not "No, I would not pay"] *(T7.2)*
- I would pay the same
- I would pay less
- I would not pay

**Q29. What is the one thing that would make you try a new mentoring service? (optional)** [Text box; optional] *(T2.1, T3.1)*

### Last page. Thank you (set as the End of Survey message)
> Thank you for taking part.
>
> Would you like to take part in a 30-minute interview, or get a summary of the results? Please use this separate form: [link to a separate form that collects an email]. It is not linked to your survey answers.

## Source and limits
- Items and answer options are my design, not a validated scale. Whether people understand them is untested; pilot with 3 to 5 people and time it.
- Count for Qualtrics' free limit of 30 questions: 29 questions plus the consent question is 30, so there is no spare. Each person sees only one of three paths, set by Q10 (see the plan): about 28 questions on path A, about 21 on paths B and C. Adding anything means removing something. The thank-you page is an End of Survey message, not a question.
- Q27 is open so no price bands are guessed. Expect many currencies; convert only for a table, and say which rates you used.
- Q12 lists names, which can prompt people to tick services they only half know. The "Other" field is how you find competitors you have not listed. Treat ticks as awareness or use, not market share. The names are the competitors in your exposé and timeline; I did not research whether they are the right ones.
- Q16 to Q21 rely on memory of the last mentoring, so feelings and reasons are recalled, not observed.
- Stated willingness to pay (Q26 to Q28) is not behaviour.
- The consent wording follows `context/ethics-and-consent.md` section 5.2, changed to about 7 minutes. Retention period, data location and whether ethics review is needed are not confirmed.
