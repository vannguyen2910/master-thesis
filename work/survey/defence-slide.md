---
type: "generic"
title: "10. Mentee survey: defence slide"
order: 10
stage: "Discover"
status: "draft"
summary: "One slide that sums up the mentee survey for the thesis defence, with speaker notes and answers to likely questions."
supports:
  - "[[E1]]"
---
*Discover, step 1.5. AI draft of 2026-12-24 for the owner to check. The figures come from the [survey report](report.md), which names the research questions they serve. This page adds no new findings.*

![Defence slide: 54% are not sure about mentor quality (57 of 105), 76% rate teaching style as important (92 of 121), 40% would pay only if there were no free option (49 of 121), each with what the design should do](assets/defence-slide.svg)

Files for the deck: [PDF](assets/defence-slide.pdf) (sharp at any size) and [PNG](assets/defence-slide.png) (3200 x 1800).

## Speaker notes
About one minute (`assumed`).

1. **Open:** "I asked 121 mentees, about half of them in Vietnam. One thing stands out: many are not sure about the quality of mentors."
2. **The problem:** "Of the 105 who had or looked for a mentor, 57 named doubt about quality. Price is close behind, with 47."
3. **What they look for:** "Teaching style is rated important most often, by 92 of 121. For a mentor without a teaching qualification, three signs lead: verified identity, reviews and work examples."
4. **Paying:** "59 say they would pay. But 49 would pay only if there were no free option, so a free option is my main pricing risk."
5. **Close:** "This is a convenience sample, so I use it to guide the design, not to describe all mentees."

## Likely questions
| Question | Short answer |
|---|---|
| Is this representative? | No. It is a convenience sample from an open link, so I report counts and make no claim about all mentees. |
| Why 105 in one place and 121 in the others? | The question on difficulties was asked only of people who had or looked for a mentor. |
| Is Vietnam different? | Some answers differ, but the groups are small and differ in experience, so I do not plan a Vietnam price from this survey. |
| Will people really pay? | The survey shows what people say. People who have had a paid mentor say yes more often (40 of 66, against 19 of 55). Real behaviour still needs a test. |

## Updating the slide
The slide is drawn from the survey data by `work/survey/scripts/defence_slide.py`. If the data changes, run it, then export the PNG and PDF again from the SVG. `python3 work/survey/scripts/defence_slide.py --check` tells whether the SVG is current; it does not check the PNG or PDF.
