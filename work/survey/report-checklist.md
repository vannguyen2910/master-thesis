---
type: "generic"
title: "6. Survey report checklist"
order: 6
stage: "Discover"
status: "done"
summary: "What a survey report should disclose, merged from three sources I read (AAPOR disclosure standards, CHERRIES, AAPOR 2012 statement) and three house rules, with where each item sits in the report and its current status."
supports: []
---
*Discover, step 1.5. AI draft on 2026-12-20. Used to write and audit [report.md](report.md). Sources are in the [source library](../literature/index.md); item names are as printed there, wording is not copied in full.*

*Feeds themes T2, T3 and T7; the questions are listed once in [Survey](index.md). It is a method aid and answers no question.*

## Sources
| Code | Source | Read |
|---|---|---|
| AAPOR | [AAPOR disclosure standards](../literature/notes/AAPOR_2026_DisclosureStandards.md) (items A1 to A12, B1 to B7); dates on the page conflict, `verify` | HTML page in full; PDF not readable |
| CHERRIES | [Eysenbach (2004)](../literature/notes/Eysenbach_2004_CHERRIES.md), 30 items in 8 categories | Full text; table as text; 2012 correction not opened |
| MOE | [AAPOR (2012) statement](../literature/notes/AAPOR_2012_CredibilityInterval.md) | HTML page in full |
| House | Project survey skill (`product-workspace/skills/survey`) | Read |

**Not covered by a source I read:** how to write up open-ended answers and how to word a questionnaire. No source on these was opened, so the report states its coding method plainly and does not cite an expert for it (`unknown`).

## Checklist
Status: `ready` = I can write it from files in the project; `partial` = some of it is `unknown`; `owner` = only the owner can supply it.

| # | Item | Source | Where in the report | Status |
|---|---|---|---|---|
| 1 | Who conducted the research and any sponsor | AAPOR A2 | Methods (3) | ready: student thesis, no sponsor |
| 2 | Exact questionnaire wording and tool, version | AAPOR A3; CHERRIES development | Methods (3); Appendix A | ready: `questionnaire.md`, version 2 |
| 3 | Population, sample frame, and a statement that it is a convenience sample | AAPOR A4, A5; CHERRIES design | Methods (3); Limitations (5.4) | ready |
| 4 | How people were recruited; open versus closed; where it was advertised (announcement as appendix) | AAPOR A5; CHERRIES recruitment | Methods (3); Appendix C | partial: posts are in `posts.md`; channel per respondent `unknown` |
| 5 | Mode, language, context | AAPOR A6; CHERRIES web, context | Methods (3) | ready: anonymous web link, Qualtrics, English only |
| 6 | Dates of data collection | AAPOR A7; CHERRIES time/date | Methods (3) | ready: 2026-11-13 to 2026-12-21 |
| 7 | Number of completed responses, and a statement on precision for a non-probability sample (no margin of error) | AAPOR A8; MOE | Methods (3); Limitations (5.4) | ready |
| 8 | Weighting, or an explicit statement that none was used | AAPOR A9; CHERRIES statistical correction | Methods (3) | ready: none |
| 9 | Processing and data-quality checks: exclusions with counts, incomplete rows, atypical timestamps | AAPOR A10; CHERRIES handling of incomplete, atypical timestamp, completeness check | Methods (3) | partial: owner confirms excluding S017 (declined consent) and whether to flag fast or slow rows |
| 10 | A general statement of limitations of the design and data | AAPOR A11; CHERRIES (convenience sample qualified in the discussion) | Limitations (5.4) | ready |
| 11 | Disclosure of AI use: task and human oversight | AAPOR A12 | Methods (3) | ready: AI counted closed questions with a script and grouped open answers; the owner checks three figures |
| 12 | Ethics approval, informed consent, data protection | CHERRIES IRB, consent, data protection | Methods (3) | owner: consent text is in the questionnaire; ethics confirmation is still open (`unknown`); IP and location were not stored (the export has no such column) |
| 13 | Pre-testing and usability testing | CHERRIES development and testing | Methods (3) | owner: the pilot with 3 to 5 people was never logged (`unknown`) |
| 14 | Mandatory or voluntary, incentives, number of items and screens, conditional questions, randomisation, review step | CHERRIES administration | Methods (3) | partial: from `questionnaire.md`; Qualtrics screen count and randomisation `unknown` |
| 15 | Completion rate and its definition; view and participation rates, or why they cannot be given | CHERRIES response rates; AAPOR B5 | Methods (3) | partial: completion can be computed from the export; unique visitors are not in the export, so view rate is `unknown` |
| 16 | How duplicate entries were prevented or checked | CHERRIES preventing multiple entries | Methods (3) | owner: Qualtrics setting `unknown` |
| 17 | Subgroup results show their own n | AAPOR B6 | Results (4.1 to 4.8); Appendices D and E | ready |
| 18 | Questionnaire and announcement available in an appendix | AAPOR A3; CHERRIES advertising | Appendices A and C | ready |
| 19 | Every figure carries its n; percentages sit beside their n | House | All sections | ready: checked by `check-report.py` |
| 20 | Limits written down, including what multiple-choice questions under-report | House | Limitations (5.4) | ready |
| 21 | The owner recomputes three figures from the export | House | Owner check box | owner |

## Audit of report.md (2026-12-20, section numbers updated 2026-12-25)
All 21 rows are addressed in the report. Rows marked `partial` or `owner` in the table above are listed as `unknown` in section 3 or 5.4 of the report (method table in 3.1, exclusions in 3.2): 4 (channel), 9 (S017 and flags), 12 (ethics), 13 (pilot), 14 (screens, randomisation), 15 (view and participation rates), 16 (duplicates). Row 11 is covered in section 3.4. Checks: `python3 work/survey/scripts/check-report.py` gives `report ok`; `python3 work/survey/scripts/summarise.py --check` gives `check ok`.

## Open before submission
Moved here from the draft notes box, which the owner had removed from the report on 2026-12-24.
- Export the live questionnaire from Qualtrics for Appendix A (Q4 options differ from version 2; Q19 and Q25 are not in the response export).
- Chapter order follows the [SRH thesis briefing](../thesis-brief/index.md) (slides 27 to 32) since 2026-12-25; `check-report.py` tests it. The briefing gives a length of 60 to 80 pages for the whole thesis but no citation style, so APA 7 is still a placeholder.
- The briefing expects inferential statistics "if hypothesis have to be tested"; this report is descriptive only. Ask the supervisor whether that is enough.

## Where sources disagree or say nothing
- AAPOR asks for sampling-error reporting for probability samples only (A8) and says valid margins of error cannot be built for opt-in surveys (MOE); CHERRIES asks only that self-selection and statistical correction be described. All three agree on stating that the sample is non-probability.
- CHERRIES defines three response-rate measures; AAPOR B5 speaks of participation rates for non-probability samples. The report uses the CHERRIES names because they are defined.
- I did not find a minimum number of responses in the items I read (not a claim that no source sets one).
