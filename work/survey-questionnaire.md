---
type: "generic"
title: "Survey questionnaire (English)"
stage: "Discover"
status: "draft"
summary: "The English mentee survey, ready to paste into Qualtrics: consent page, 17 questions with answer options and display rules, and the thank-you page."
takeaways:
  - "17 questions plus consent, about 5 minutes, under the 30-question limit of a free Qualtrics account."
  - "Price is asked as an open amount, so no price bands are guessed."
  - "Not piloted yet; wording and timing are untested."
supports: []
---
*Discover, step 1.5. AI draft on 2026-11-12 from [survey plan](survey-plan.md). Copy the text between the lines into Qualtrics. Square brackets are things you fill in or settings, not text for respondents. Each question names the research question it serves, for your reference only: remove those tags before building. Not piloted. Owner decides.*

*Feeds research questions: T2.1, T3.1, T7.1, T7.2, RQ1, RQ2 and RQ6; T4.1 and T5.1 as cuts only. See [Research questions](research-questions.md).*

## Purpose
The mentee survey that backs up the interviews. It is open to anyone worldwide and is anonymous.

## Content

### Page 1. Consent
> **Mentoring survey**
>
> This anonymous survey is part of a master thesis at SRH Fernhochschule about mentoring services. It takes about 5 minutes. You do not need to have had a mentor: we want to hear from anyone who has had one, would like one, or has looked for one.
>
> Taking part is voluntary and you can stop at any time. No name or email is collected in this survey. [Qualtrics: anonymise responses.] Your answers are used only for this thesis and are reported in groups, never one by one. [Add where the data is stored once checked.] Contact: [your email].
>
> ☐ I am 18 or older, I have read this information and I agree to take part.

[Required. If not ticked, end the survey.]

### Page 2. About you
**Q1. Which country do you live in?** [Dropdown, full list in alphabetical order for everyone; required] *(T7.1 cut)*

**Q2. Which best describes you now?** [Single choice; required] *(RQ6 cut)*
- Student
- Early in my career (under 3 years of work)
- Experienced (3 or more years of work)
- Changing career
- Other

**Q3. What is your age?** [Single choice; required] *(RQ6 cut)*
- 18 to 24
- 25 to 34
- 35 to 44
- 45 or older
- Prefer not to say

**Q4. Which topic would you most want a mentor for?** [Single choice; required] *(T4.1, RQ6 cut)*
- Coding or technology
- A language
- Design
- Leadership or soft skills
- Something else

### Page 3. Your experience
**Q5. Have you had a mentor before?** [Single choice; required] *(RQ1, RQ6 cut)*
- No, never
- Yes, an unpaid mentor
- Yes, a paid mentor
- Yes, both paid and unpaid

**Q6. Where do you look, or would you look, for a mentor? Select all that apply.** [Multi choice; required] *(RQ1)*
- Friends, family or colleagues
- LinkedIn or other professional networks
- A mentoring platform or website
- A course, school or university
- Social media groups
- Other: [short text]

**Q7. What makes it hard to find a mentor? Select all that apply.** [Multi choice; required] *(RQ1)*
- I do not know where to look
- I am not sure about the quality of mentors
- Price
- Lack of time
- It feels awkward to ask
- Nothing, it is easy
- Other: [short text]

### Page 4. Choosing a mentor
**Q8. How important is each of these when you choose a mentor?** [Matrix, one row each; scale: 1 Not important, 2, 3, 4, 5 Very important; required] *(T3.1, RQ2)*
- They work in the same job or field
- Their years of experience
- Their teaching or coaching style
- They have a similar background to mine
- Reviews from other people
- A free trial session
- The price

**Q9. Which one of these matters most to you?** [Single choice, the same seven options as Q8; required] *(T3.1, RQ2)*

**Q10. Imagine a mentor has real experience but no teaching qualification. How much would each of these make you trust them?** [Matrix; scale: 1 Not at all, 2, 3, 4, 5 A lot; required] *(T2.1)*
- Their employer or company is shown
- Reviews from other learners
- Examples of their work or a portfolio
- Their identity is verified
- A trial session
- The platform has checked them

**Q11. Would you want artificial intelligence (AI) to help you find a mentor?** [Single choice; required] *(T5.1, cut only)*
- No
- Yes, but only if I am told it is AI
- Yes, whether or not I am told
- I am not sure

### Page 5. Paying
**Q12. Would you pay for a mentor?** [Single choice; required] *(T7.2)*
- No, I would not pay
- Only if there were no free option
- Yes

[Q13 and Q14 are shown only if Q12 is not "No, I would not pay".]

**Q13. What is the most you would pay for one hour with a mentor?** [Two fields: amount (number) and currency (dropdown or short text); required] *(T7.2)*

**Q14. If a free mentoring option were available (for example ADPList), what would you do?** [Single choice; required] *(T7.2)*
- I would pay the same
- I would pay less
- I would not pay

**Q15. Who else would influence your decision to pay? Select all that apply.** [Multi choice; required] *(T7.2)*
- Family
- Friends or colleagues
- My employer
- Nobody, it is my own decision

**Q16. What is the one thing that would make you try a new mentoring service?** [Short text; optional] *(T2.1, T3.1)*

### Page 6. Thank you
> Thank you for taking part.
>
> **Q17. Would you like to take part in a 30-minute interview?** If yes, please use this separate form: [link to a separate form that collects an email]. It is not linked to your survey answers.
>
> If you would like a summary of the results, use the same link.

[Keep Q17 off the survey itself so answers stay anonymous: it is only a link on the last page. Count of questions in the survey: 16.]

## Source and limits
- Items and answer options are my design from the survey plan, not taken from a validated scale. Whether people understand them is untested; pilot with 3 to 5 people and time it.
- Q13 is open so no price bands are guessed. Expect many currencies; convert only for a table, and say which rates you used.
- Q4 lists the four domains in your exposé plus "something else", so it will lean towards them.
- Stated willingness to pay (Q12 to Q14) is not behaviour.
- The consent wording follows `context/ethics-and-consent.md` section 5.2, shortened to 5 minutes. Retention period, data location and whether ethics review is needed are not confirmed.
