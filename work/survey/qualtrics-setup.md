---
type: "generic"
title: "Qualtrics setup"
stage: "Discover"
status: "draft"
summary: "Steps to import the questionnaire into Qualtrics from a text file and the settings to change by hand afterwards, with what is unverified."
order: 5
supports: []
---
*Discover, step 1.5. AI draft on 2026-11-12. The import syntax comes from the Qualtrics help page on importing surveys ([Import and export surveys](https://www.qualtrics.com/support/survey-platform/survey-module/survey-tools/import-and-export-surveys/)); the menu names for the settings below are from memory and Qualtrics may label them differently. The import file has not been tried. I cannot log in to your account, so you do these steps.*

## 1. Import the questions
File: [qualtrics-import.txt](qualtrics-import.txt) in this folder. It uses Qualtrics' Advanced Format, which is needed for the dropdown, the text boxes and the matrix.
1. In Qualtrics create a new survey: Create a new project, Survey, From scratch, name it "Mentee survey".
2. In the Survey tab open Tools, Import/Export, Import survey, choose the `.txt` file, Import. If it fails, the importer names the line to fix.
3. The page says a UTF-16 file will not upload. This file is plain ASCII, so it should be fine.
4. If the whole import fails, import a small part first (the first block and one question) and add the rest in pieces. That tells you which tag Qualtrics rejects.

## 2. Fix by hand after import
| What | Where | Why |
|---|---|---|
| Q1 country list | Q1 choices, "Add from predefined list", Countries | The import file has a placeholder; Qualtrics has its own country list |
| Contact email in the consent text | First question | Placeholder `YOUR EMAIL HERE` |
| "Other" text boxes | Q9, Q10, Q11, Q15: select the choice, enable "Text entry" | Import adds only the label |
| Required answers | Every question except Q19 and Q28 | Not set by the import |
| Q26 amount | Q26, set the Amount field to accept numbers only | Not set by the import |
| Matrix scales | Q16, Q20, Q21: check the labels show in order, and that "Did not reach this stage" shows on Q16 | Import of matrix scales is the least certain part |
| Thank-you message | Survey Flow, End of Survey, custom message | Text in the questionnaire; add the link to the separate interview form once it exists |

## 3. Logic
1. **Consent:** Survey Flow, add an End of Survey element after the first block with the condition "Do you agree to take part?" is "I do not agree, or I am under 18."
2. **Q9:** Display Logic, show only if Q8 is not "No, never".
3. **Page "Your most recent mentoring" (Q13 to Q19):** block Display Logic, show only if Q8 is not "No, never".
4. **Q15:** Display Logic, show only if Q14 is "No, it ended".
5. **Q26 and Q27:** Display Logic, show only if Q25 is not "No, I would not pay".

## 4. Anonymous responses
1. Survey options, Security (the name may differ), turn on anonymised responses so IP address and location are not stored.
2. Whether a free account offers this setting is `unknown`. If it does not, tell respondents in the consent text that Qualtrics may store IP addresses, and say where. Where Qualtrics stores the data for a free account is also `unknown`.
3. Do not add any question or setting that collects a name or an email in this survey.

## 5. Check and publish
1. Preview the survey in English and on a phone. Take it yourself and time it.
2. Check the logic: answer "No, never" at Q8, "Yes, it is still going" at Q14, "No, I would not pay" at Q25, and "I do not agree" at the consent.
3. Do not publish until the pilot is done (see [Pilot](pilot.md)) and the ethics confirmation is in writing.
4. When ready: Distributions, Anonymous link, copy the link. Free accounts have no email distribution (Qualtrics free-account help), so share the link in your channels.
5. After launch: check responses after one day, and write the final n and the channels in the research log.

## Source and limits
The file has 28 questions in 6 blocks and one consent question (29 in all, under the free-account limit of 30). Import tags and file rules are from the Qualtrics page above. The page does not show an example for single-line text or for every tag I used, so some tags may need adjusting. The menu paths in sections 2 to 5 are not verified against the current Qualtrics screens.
