---
type: "generic"
title: "Semantic search analysis"
stage: "Discover"
status: "draft"
summary: "How learners describe the mentor they want, grouped by meaning instead of keywords, from your survey's open answers and published studies."
takeaways:
  - "In your survey, learners use the same few words for price, reviews and trials, but describe a good relationship in many different ways."
  - "The clearest keyword gap in your answers is language: an English keyword misses every need written only in Vietnamese."
  - "With 43 answers per question, reading each answer has to lead; software grouping would be a second check, not a finding."
supports: []
---
*Discover, step 1.5. AI draft, 2026-12-24. It studies learners' language, not AI matching technology (owner's choice, 2026-12-24). Published sources were read through a tool that returns extracts; check quotes against the originals before citing in the thesis.*

*Feeds research questions: T3.1, T3.4 and RQ2 as context. It answers none of them. See [Research questions](research-questions.md).*

## Purpose
If a service lets people search or filter for a mentor, it assumes they name their needs the way the service does. This card checks that assumption on the survey's open answers and compares it with published studies.

## Content
### How it was done
- **Data:** two open questions from the [anonymised survey](sources/anonymised/survey-mentees-2026-12.csv): Q21, best or worst mentor experience (43 answers), and Q29, the one thing that would make you try a new service (43 answers).
- **Meaning:** the themes already in [coded answers](survey/coding.md), made by the AI reading each answer. A second person has not checked them, and they were not recoded here.
- **Keyword test:** for each theme, one plain English search word or pair, checked against every answer in that theme.
- **No embedding model was run.** The groups come from reading, because the sample is too small for software to lead (see Method note).

### Would a keyword find the need?
Figure 1 shows which open answers an English search word finds. Practical needs are found most reliably, and no Vietnamese answer is found.

**Figure 1**

*Open Survey Answers Found by an English Search Word, by Need and Language*

![Dot chart of nine needs, one dot per answer: English keywords find most English answers, such as price 6 of 6, fewer for patient and safe to ask, 3 of 5, and none of the Vietnamese answers](discover-figures/2-keywords-and-needs.svg)

*Note.* Each dot is one answer that names the need. Answers come from Q21 and Q29 of the mentee survey for this thesis (43 answers each), and one answer can name several needs. Search words were chosen after reading the answers. Groups are too small to read as rates.

The same counts as a table:

| Need (theme) | Question | Search word | English answers found | Vietnamese answers found |
|---|---|---|---|---|
| Feedback on my work | Q21 | feedback | 9 of 9 | 0 of 1 |
| Confidence, motivation | Q21 | confident, confidence | 8 of 10 | none written |
| Asks questions instead of giving answers | Q21 | question | 3 of 4 | 0 of 1 |
| Patient, friendly, safe to ask | Q21 | patient, friendly | 3 of 5 | 0 of 6 |
| Price | Q29 | price, pricing | 6 of 6 | 0 of 3 |
| Reviews and proof | Q29 | review, verified | 7 of 8 | 0 of 2 |
| Trial session | Q29 | trial, free | 4 of 4 | 0 of 1 |
| Experienced mentor | Q29 | experience | 8 of 8 | 0 of 4 |
| Match to my goals or personality | Q29 | match | 5 of 6 | 0 of 3 |

The search words were picked after reading the answers, so this is the best case for keywords. The groups are tiny: read them as examples, not rates.

**What stands out**
- **English answers share a vocabulary** for things a profile can list: price, reviews, trial, experience.
- **Relationship needs do not.** English answers say "no question was too stupid" (S038) and "a safe to ask questions" (S070). Neither contains "patient" or "friendly".
- **In Vietnamese the relationship is described as ease, care and things in common.**

<!-- lang:vi -->
> "hiểu rõ vấn đề đang cần học hỏi, thoải mái và được take care" (S079)

> "mentor có chung sở thích với tôi vậy nên khi nói chuyện cũng như học hỏi tôi cảm thấy thoải mái và dễ hiểu hơn" (S082)
<!-- /lang:vi -->

English gloss (my translation): S079, "clearly understands what I need to learn, comfortable and taken care of"; S082, "the mentor shares my interests, so talking and learning feel comfortable and easier to understand".

### Which needs fit a filter? (`inferred`)
| Need in learners' words | Can it be a filter? | What could show it instead |
|---|---|---|
| Price, trial, field, verified, reviews | Yes | Not needed |
| "understands my career goals" (S068) | Partly: a goal can be ticked, understanding cannot | A short intro call, or the mentor's reply to the learner's goal |
| Guides me to the answer instead of giving it (S070, S094) | Partly, if mentors describe how they teach | A sample of real feedback, or a short clip |
| Comfortable, safe to ask, shared interests (S078, S082, S085) | Hardly | Personal tone in the profile, a first conversation |

The [competitor analysis](competitor-analysis.md) found that no page read describes matching on expectations before booking (`inferred` there). The filter labels themselves have not been audited.

### What published studies add
- **The relationship leads in learners' own words.** Among 1,488 learners on language platforms, bias for native speakers was present, "but rapport emerges as a more common theme" ([Curran, 2023](https://research.polyu.edu.hk/en/publications/more-like-a-friend-than-a-teacher-ideal-teachers-and-the-gig-econ/), abstract only).
- **Few mention qualifications.** Asked openly about the ideal teacher, 7% of learners named qualifications, 30% native status ([Zhen et al., 2025](https://hgalper.github.io/paper4.pdf)).
- **Words and choices can differ.** In the same study's choice test, the odds of picking a native speaker without credentials were about three times those of a credentialed non-native speaker, with price held fixed.
- **Two people rarely pick the same word.** The classic figure is under 20% (Furnas et al., 1987, read [through a secondary page](https://scrapbox.io/UIPedia/George_Furnas:_The_vocabulary_problem_in_human-system_communication), `verify`). It is about naming in computer systems, not mentoring.

## Method note
No agreed minimum size for grouping short answers by meaning was found. In the closest study in scale, 55 to 266 answers per question, human and AI groupings agreed at 0.61 on average, from 0.31 to 0.89, where 1 is identical ([Bergmann et al., preprint](https://arxiv.org/pdf/2608.22417)). That spread is why reading leads here, and why your second-coder check matters.

## What this cannot tell us
- **What people type into a search box.** These are survey answers, not search queries.
- **How often filters fail.** No study found measures it for tutoring or mentoring platforms.
- **The view of people who skipped the question.** 43 of 121 answered each one, and one coder (the AI) made the themes.

## What it means for the service (`inferred`)
- Let learners describe their need in a sentence, in Vietnamese or English, next to the filters.
- Keep filters for price, field, trial and reviews. Show teaching style and personality in other ways.
- This fits [F5](../insights/findings/F5.md): teaching style is what respondents most often rate as important.

## Next step
Do the 15-answer second-coder check in [coded answers](survey/coding.md), then ask each mentee in the interviews: "If you typed one sentence to find your mentor, what would you write?"

## Sources
Listed with read depth in the [source library](literature/index.md), section "Discover methods sources".
