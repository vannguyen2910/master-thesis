---
type: "generic"
title: "Research log"
stage: "Discover"
status: "draft"
summary: "Dated log of every research method step, with decisions and reasons."
supports: []
---
# Research Log

**Topic:** Designing a Peer-to-Peer Mentoring Service (global, with a focus on Vietnam)
**Companion file:** [research-timeline.md](research-timeline.md) (plan and status). This file holds the details of what actually happened.

> **How to use**
> - Add one entry per work session or per method step. Newest entry at the top of the Entries section.
> - Always include the date and the timeline number (for example `1.1`), so the log and the timeline stay linked.
> - Record decisions and their reasons, not only results. This is what the methodology chapter and the supervisor will ask about.
> - Copy the entry template below for each new entry.

> **Tag list (keep it short):**
> - Factor: `#political` `#economic` `#social` `#technological` `#environmental` `#legal`
> - Scope: `#vietnam` `#global`
> - Type: `#decision` `#problem` `#quote` `#setup`
> - Add a new tag only if you will search for it later.

> **File naming for research outputs:** prefix with the timeline number and keep outputs in a phase folder, for example `1_Discovery/1.1_PESTEL.md`. Use `_v2` at the end for revisions. The three tracker files keep their plain names.

---

## Entry template

```
### YYYY-MM-DD · <timeline #> <method name> · <sub-topic>
- **Tags:** #factor/scope/type (for example #legal #vietnam #decision)
- **Goal of this session:**
- **What I did:**
- **Sources / data used:** (author, year, link or file name)
- **Findings:**
- **Decisions and why:**
- **Problems / open questions:**
- **Next step:**
- **Time spent:** (hours)
```

---

## Entries

### 2026-12-26 · 1.4 Interviews · Interview material in English and Vietnamese (AI draft)
- **Tags:** #vietnam #global #interviews #decision
- **Goal of this session:** Settle the interview language
- **What I did:** Translated the [mentor guide](interviews/guide.md), the [mentee guide](interviews/mentee-guide.md), the screeners, the recruitment messages and the consent form in the [plan](interviews/plan.md) to English. Updated the [supervisor message](interviews/supervisor-message.md). Later the same day, put the Vietnamese versions back as separate files: [mentor script](interviews/guide-vi.md), [mentee script](interviews/mentee-guide-vi.md) and [participant texts](interviews/participant-texts-vi.md)
- **Sources / data used:** The Vietnamese drafts (in git, commits 0964d23 and 0854913); [ethics plan](../context/ethics-and-consent.md)
- **Findings:** None
- **Decisions and why:** The owner first chose English, then decided the same day to let each participant choose English or Vietnamese. This fits the ethics plan, which says not to exclude people who struggle with English. The owner also asked for a 45-minute and a 30-minute version, because some people can only give 30 minutes; which questions the short version skips is an AI proposal
- **Problems / open questions:** Quotes from Vietnamese interviews need an English translation, marked as such; question wording may work differently in each language. The supervisor has not confirmed the approach
- **Next step:** Owner reads the questions aloud in both languages, sends the supervisor message and pilots both guides
- **Time spent:**

### 2026-12-26 · 1.4 Interviews · First three mentors booked (AI draft)
- **Tags:** #setup #interview
- **Goal of this session:** Record the bookings and move the schedule forward
- **What I did:** The owner recruited three mentors: I01 on 29 December, I02 and I03 on 2 January. Claude updated the [plan](interviews/plan.md), the interview card, the timeline and the [supervisor message](interviews/supervisor-message.md)
- **Sources / data used:** The owner's message of 2026-12-26
- **Findings:** None. No interview has been run
- **Decisions and why:** Codes instead of names, as the ethics plan asks. I01 doubles as the mentor pilot because it comes first (proposal)
- **Problems / open questions:** Interview times, screener answers and consent for all three; the supervisor's answer, contact details and recording tool are still open, and I01 is three days away
- **Next step:** Owner sends the supervisor message, the consent and the screener by 28 December
- **Time spent:**

### 2026-12-25 · 1.5 Survey · Survey report put in the SRH chapter order (AI draft)
- **Tags:** #global #vietnam #survey
- **Goal of this session:** Give the survey report the standard structure of a master thesis
- **What I did:** Reordered the [survey report](survey/report.md) to abstract, introduction, theoretical background, methods, results, discussion, conclusion. Wrote the abstract, introduction, theoretical background and the comparison with earlier research. Moved the design leads from the results to the discussion. `check-report.py` now tests the order
- **Sources / data used:** [SRH thesis briefing](thesis-brief/index.md), slides 27 to 32; sources already in [the library](literature/index.md)
- **Findings:** No new data; no survey figure changed
- **Decisions and why:** Results stay descriptive and interpretation sits in the discussion, because the briefing asks for results "first purely descriptive"
- **Problems / open questions:** The briefing expects inferential statistics if hypotheses are tested; the report has none. Citation style is not stated. Several sources were read only in part
- **Next step:** Owner checks the new text and asks the supervisor about statistics and citation style
- **Time spent:**

### 2026-12-25 · 1.5 Survey · Survey report rewritten as findings (AI draft)
- **Tags:** #global #vietnam #survey
- **Goal of this session:** Present each insight with its evidence the way the Nielsen Norman Group article on AI in UX does
- **What I did:** Rewrote the [survey report](survey/report.md) as eight findings, each with a key number, a chart, a quote, a design lead and a caveat. Moved group comparisons, segments and coded answers to appendices. Drew twelve figures from the data in different forms (pictograms, an example profile, a flow, dot and split bars) with `charts.py`, and made the checks stricter. Corrected one wrong translation (S081) in [coding](survey/coding.md)
- **Sources / data used:** `survey-mentees-2026-12.csv` (n = 121); NNg_2026_AIinUXSurvey in [the library](literature/index.md), for structure only
- **Findings:** No new data. Three claims are worded more carefully: teaching style is not ranked above price (gap just under 10 points), the platform check is close to the top three trust signs, and a questionnaire and AI together draw about as many people as a recommendation
- **Decisions and why:** The owner approved the outline and the insight style before the rewrite
- **Problems / open questions:** The titles of F2 and F4 still use the stronger wording; the owner decides whether to change them
- **Next step:** Owner checks the report, the quotes and the translations
- **Time spent:**

### 2026-12-24 · 1.1, 1.4, 1.5 Discover · Four method cards (AI draft)
- **Tags:** #global #vietnam #interview #survey
- **Goal of this session:** Add behavioral data analysis, semantic search analysis, contextual inquiry and diary studies to Discover
- **What I did:** Researched each topic in published sources, ran a keyword test on the open survey answers (Q21, Q29), and wrote four cards: [behavioral](analytics-review.md), [semantic](semantic-search-analysis.md), [contextual inquiry](field-observation.md), [diary](diary-studies.md)
- **Sources / data used:** 27 sources in the [source library](literature/index.md), section "Discover methods sources", plus the data law already listed; the anonymised survey file
- **Findings:** Evidence that better fit makes relationships last longer is mixed, and none covers adult peer mentoring. No study found on Vietnam for behaviour, observation or diaries
- **Decisions and why:** Semantic search studies learners' language, not matching technology (owner, 2026-12-24)
- **Problems / open questions:** Sources read as extracts, so quotes need checking. The ethics plan does not cover observation or diaries
- **Next step:** Owner decides whether to run the observation and the two-week diary
- **Time spent:**

### 2026-12-24 · 1.4 Interviews · Mentee interview guide (AI draft)
- **Tags:** #global #vietnam #interviews
- **Goal of this session:** Draft questions that find the reasons the survey did not ask for
- **What I did:** Wrote a second mentee guide in English and Vietnamese, then added its questions on teaching style (F5) and poor fit (F6) to the [mentee guide](interviews/mentee-guide.md) and removed the second draft (still in git, commit 1093373)
- **Sources / data used:** Insights F1 to F8, [survey questionnaire](survey/questionnaire.md), [mentor guide](interviews/guide.md)
- **Findings:** None; no interview has been run
- **Decisions and why:** Priority on F1, F5 and F6, because their reasons matter most for the design (proposal)
- **Problems / open questions:** Dates, recruitment, ethics confirmation and consent wording for mentees
- **Next step:** Owner edits the guide and runs a pilot
- **Time spent:**

### 2026-12-24 · 1.5 Survey · Findings renamed to insights and written as statements (AI draft)
- **Tags:** #global #insights
- **Goal of this session:** Call the F items insights and describe each with an insight statement
- **What I did:** Renamed the label in the hub, the template and the rules; the codes F1 to F8 and the folder stay the same. Rewrote F1 to F8 in three parts: what people do or struggle with, why, and what it means for the design
- **Sources / data used:** [survey report](survey/report.md), Q7 answers in [coding](survey/coding.md)
- **Findings:** The survey gives a stated reason for F7 only; for the other seven the reason is not known yet
- **Decisions and why:** Reasons are not guessed. What an insight means for the design is marked `inferred`
- **Problems / open questions:** Why mentees doubt quality (F1), what a good teaching style is (F5) and what "not a good fit" means (F6)
- **Next step:** Ask these in mentee interviews
- **Time spent:**

### 2026-12-24 · 1.1 Desk research · Desk research linked to findings (AI draft)
- **Tags:** #global #vietnam #insights
- **Goal of this session:** Check the desk research against F1 to F8 and link what matches
- **What I did:** Created E2 (published studies) and E3 (competitor review) and linked them to F1, F2 and F3, with limits written in each finding
- **Sources / data used:** VJOL_WTPFeeBasedContent, Tadelis_2016_ReputationFeedback in [the library](literature/index.md); [competitor analysis](competitor-analysis.md)
- **Findings:** Supports F3; partly supports F1 and F2; only indirect for F4, F6 and F7; nothing found for F5 and F8
- **Decisions and why:** E2 and E3 are not linked to hypotheses, because they do not test them with our own users
- **Problems / open questions:** Tadelis (2016) was read as an abstract only. No source yet on what mentees value in a mentor (F5) or why mentoring ends early (F6)
- **Next step:** Look for studies for F5 and F6; read Wang et al. (2026) in full
- **Time spent:**

### 2026-12-24 · 1.5 Survey · Survey evidence added to hypotheses and insights (AI draft)
- **Tags:** #global #survey #insights
- **Goal of this session:** Use the survey to rate the hypotheses and add its needs and findings to the hub
- **What I did:** Added an evidence section to H1 to H6; created O1 to O3, F5 to F8 and M1 to M3 from the table the owner approved; added survey notes to D2 to D5; added `check-insights.py`, which compares the figures with the data
- **Sources / data used:** `survey-mentees-2026-12.csv` (n = 121), [survey report](survey/report.md)
- **Findings:** The survey partly supports H2, H5 and H6 and cannot judge H1, H3 and H4. This corrects the first reading of H2 and H4
- **Decisions and why:** No hypothesis is called confirmed: stated answers, a convenience sample, and no threshold set before the data. Vietnam differences, price medians and the coded open answers were left out as too weak or not yet checked
- **Problems / open questions:** The concept test needs targets for M1 to M3 before it runs
- **Next step:** Owner accepts or changes the ratings, sets rank, impact and confidence for O1 to O3, severity for F1 to F8, targets for M1 to M3, and decides whether to close D5
- **Time spent:**

### 2026-12-24 · 1.4 Interviews · Re-planned, mentee guide added (AI draft)
- **Tags:** #vietnam #setup
- **Goal of this session:** Restart the interviews that were planned for November
- **What I did:** Claude proposed new dates (pilots 4 to 6 January, interviews 7 to 17 January 2027), added survey-based probes to the mentor guide, and drafted a [mentee guide](interviews/mentee-guide.md), mentee recruitment texts and a [supervisor message](interviews/supervisor-message.md)
- **Sources / data used:** [survey results](survey/results.md), findings F1 to F4, assumptions map, monetization plan, ethics plan
- **Findings:** None. No interview has been run
- **Decisions and why:** None; the dates and the target of 4 to 6 mentees are proposals
- **Problems / open questions:** Supervisor's answer on ethics and retention, contact details in the consent, and the recording tool are still open
- **Next step:** Owner sends the supervisor message and the invitations
- **Time spent:**

### 2026-12-24 · 1.5 Survey · Survey report reworked (AI draft)
- **Tags:** #global #vietnam #survey
- **Goal of this session:** A deeper, easier to read survey report, following how published surveys report
- **What I did:** Read method or report pages from Stack Overflow, JetBrains, ADPList and Pew (through a fetch agent). Added group comparisons, segments, coded open answers and hypothesis checks; rewrote [survey report](survey/report.md)
- **Sources / data used:** `survey-mentees-2026-12.csv` (n = 121); StackOverflow_2025_Methodology, JetBrains_2023_DevEcoMethodology, ADPList_2026_StateOfMentorshipSessions, Pew_2021_WritingSurveyQuestions in [the library](literature/index.md)
- **Findings:** More people in Vietnam say they would pay (34 of 60 against 25 of 61), but among people who have paid a mentor the groups are about the same (25 of 40, 15 of 26). H2 supported; H4, H5 and H6 partly; H1 and H3 cannot be judged (AI reading). Corrected later the same day: H2 partly, H4 cannot be judged (Q13 had no answer for a lack of mentors)
- **Decisions and why:** No tests or intervals (opt-in sample, AAPOR 2012). A gap under 10 points is not ranked (`assumed` house rule)
- **Problems / open questions:** One coder only; many polished English answers of unknown origin; recruitment channel, pilot and ethics confirmation still `unknown`
- **Next step:** Owner recomputes three figures, recodes 15 open answers, and decides on the 10-point rule and the hypothesis ratings
- **Time spent:**

### 2026-12-20 · 1.1 Desk research · Monetization plan (AI draft)
- **Tags:** #economic #competitor #vietnam #legal
- **Goal of this session:** Collect sourced evidence on who could pay, pricing models, fees and the free benchmark for decision D4
- **What I did:** Re-read the pricing pages of seven services, read two abstracts (Wang 2025; Rochet and Tirole 2003), Sharetribe's take-rate guidance, GrowthMentor, one opinion piece on Plato, and the English text of Decree 117/2025 (partly) plus two commentaries on Decree 252/2026. Wrote [monetization plan](monetization-plan/index.md) with an interview question block (not yet in the guide).
- **Sources / data used:** the `_Pricing` rows, Wang_2025_TutoringPayment, Rochet_2003_TwoSidedMarkets, Sharetribe_2024_TakeRate, LuatVietnam_2025_Decree117Text, KPMG_2026_Decree252, EY_2026_Decree252 in [the library](literature/index.md)
- **Findings:** Mentor-side fees 10% to 33% (plus 100% on a Preply trial); mentee-side fees rarely printed; no peer-reviewed study of willingness to pay for mentoring found; Decree 117 rates (5% VAT, 2% PIT on services) may be superseded by Decree 252 from 1 July 2026, unconfirmed
- **Decisions and why:** None. D4 stays proposed; the owner decides
- **Problems / open questions:** MentorCruise fees (403), the full Rochet and Tirole paper, the J-PAL study and Decree 252 text could not be read; the current withholding rates are `unknown`
- **Next step:** Owner approved the mentor questions (added to guide block H as probes, 2026-12-20); mentee questions still need a mentee guide; check Decree 252 with a lawyer or the supervisor
- **Time spent:**

### 2026-12-22 · 1.5 Survey · Survey figures refreshed to 121 usable responses (AI draft)
- **Tags:** #global #vietnam #survey
- **Goal of this session:** Replace the 2026-12-20 figures with the latest export
- **What I did:** Owner ran `anonymise.py`; updated `summarise.py` (consent declines left out, repeatable price parsing), the results page, the report, E1, F1 to F4 and the files that cite them
- **Sources / data used:** `work/sources/anonymised/survey-mentees-2026-12.csv` (123 rows, S001 to S123). Collected 2026-11-13 to 2026-12-21
- **Findings:** 121 usable; Vietnam 60; 97 of 121 have had a mentor; 59 would pay, 49 only with no free option, 13 would not. All stated answers
- **Decisions and why:** None
- **Problems / open questions:** More open answers look alike (possible AI help, not proven); several responses started close together; channel `unknown`
- **Next step:** Owner recomputes the three figures in the report's "Owner check"
- **Time spent:**

### 2026-12-20 · 1.5 Survey · Survey report for the thesis (AI draft)
- **Tags:** #global #vietnam #survey
- **Goal of this session:** Write a survey report for the thesis that follows published reporting standards
- **What I did:** Read three sources (AAPOR disclosure standards, Eysenbach 2004 CHERRIES, AAPOR 2012 statement on margins of error), made a 21-row checklist, wrote [survey report](survey/report.md), added `work/survey/check-report.py`
- **Sources / data used:** [AAPOR_2026_DisclosureStandards](literature/notes/AAPOR_2026_DisclosureStandards.md), [Eysenbach_2004_CHERRIES](literature/notes/Eysenbach_2004_CHERRIES.md), [AAPOR_2012_CredibilityInterval](literature/notes/AAPOR_2012_CredibilityInterval.md); the anonymised survey file
- **Findings:** Corrected an earlier mistake: S017 is a consent decline marked finished, not a blank completed response. 87 usable responses; 98 agreed, 87 finished (completion 89%)
- **Decisions and why:** No margin of error or significance tests, because AAPOR (2012) says valid margins cannot be built from opt-in surveys. The owner decided the report is for the thesis (supervisor and classmates)
- **Problems / open questions:** The live Qualtrics questionnaire differs from `questionnaire.md` (Q4 options); export it for Appendix A. Ethics confirmation, pilot, duplicate-entry setting and channel are `unknown`. Thesis formatting rules unknown
- **Next step:** Owner recomputes three figures, confirms excluding S017, supplies the Qualtrics export and the thesis rules
- **Time spent:**

### 2026-12-20 · 1.5 Survey · Mentee survey closed, first counts (AI draft)
- **Tags:** #global #vietnam #survey
- **Goal of this session:** Turn the survey export into counts per question and see what it supports
- **What I did:** Ran `work/survey/anonymise.py` (owner), counted all closed questions with `work/survey/summarise.py`, read and grouped the open answers (Q7, Q21, Q29), wrote [survey results](survey/results.md)
- **Sources / data used:** `work/sources/anonymised/survey-mentees-2026-12.csv` (88 completed responses, S001 to S088; raw export in `_raw-private/`). Collected 2026-11-13 to 2026-12-20
- **Findings:** Counts only, see the results page. Examples: 65 of 87 have had a mentor; 42 would pay, 35 only if there is no free option, 10 would not; identity verified, reviews and work examples are the strongest trust signs in Q23. All `stated` by respondents in this sample
- **Decisions and why:** The owner decided no further anonymisation is needed (no sensitive information, respondents agreed to the use of their answers). 11 unfinished rows and 1 preview are not counted. S017 declined consent and should be excluded (87 usable); the owner confirms
- **Problems / open questions:** Channel unknown; Vietnam is 37 of 88; English-only questionnaire; the pilot was never logged; eight similar-sounding English answers from Vietnam (possible AI help, not proven); the 100 target was not reached after cleaning (88)
- **Next step:** Owner reviews data-quality notes; propose insights from the results (`_ai/add-insights.md`); decide the exact n to report
- **Time spent:**

### 2026-10-12 · Setup · Moving problem, objectives and key questions into the workspace files
- **Tags:** #setup #global #vietnam
- **Goal of this session:** Put the owner's raw notes (problem, objectives, why now, key questions) into the related files
- **What I did:** Filled `context/product-and-users.md`, `context/open-questions.md`, `work/scope.md` and `work/assumptions-map.md`. Added to `work/thesis-expose.md`: AI-across-the-journey sentence in §3, RQ9 in §4, an open-domain sentence in §5
- **Sources / data used:** Owner's notes in chat; `work/thesis-expose.md`. No new external sources
- **Findings:** Most of the notes were already in the exposé. Three ideas were new: AI across the whole journey, the open choice of first domain, and AI as a trust risk
- **Decisions and why:** All pain points and beliefs are marked `assumed` because no interview data exists yet. No O/H items created: opportunities need evidence
- **Problems / open questions:** First domain not chosen; no success metric or baseline; agreement status "not available"
- **Next step:** Plan the interview guide and recruitment per domain; verify "Not verified yet" items in the PESTEL file
- **Time spent:**

---

### 2026-10-12 · 1.1 Desk research · PESTEL, second round (new insights beyond the library)
- **Tags:** #pestel #economic #social #technological #legal #vietnam #global #decision
- **Goal of this session:** Find new insights outside the existing library: willingness to pay, trust, cultural barrier, payments, regulation, market benchmarks
- **What I did:** Claude ran 19 web searches and opened 6 pages; added 15 rows to `work/pestel/index.md` and 19 sources to the library. Renumbered the Ref column
- **Sources / data used:** See `literature/index.md` rows added in this round (SBV, ADPList, MPS, Allen & Gledhill and others)
- **Findings:** (1) Free benchmark platform and "free mentality" make pricing the main economic risk; (2) online fraud and weak star ratings make trust the main design risk; (3) the Cybersecurity Law (1 Jul 2026) may require local data storage and a local presence; (4) hierarchy is real but negotiable; (5) QR payments and Zalo are the local rails; (6) mentoring effectiveness evidence is positive but small
- **Decisions and why:** Added subgroups for market benchmarks, trust and online safety, tax and payments, online platform duties. Kept B-tier claims flagged where only news reports were read
- **Problems / open questions:** No Vietnam-specific willingness-to-pay data for mentoring; several pages were not reachable; Springer page for Vassileva 2015 blocked; law texts not read
- **Next step:** Verify the "Not verified yet" list, then ask the supervisor or a lawyer about the Cybersecurity Law scope
- **Time spent:**

---

### 2026-10-12 · 1.1 Desk research · PESTEL, all six factors (first full draft)
- **Tags:** #pestel #political #economic #social #technological #environmental #legal #vietnam #global #decision
- **Goal of this session:** Fill the PESTEL template for all six factors, global level plus a Vietnam layer, 2026 to 2028, to serve thesis positioning and service concept choices
- **What I did:** Copied the PESTEL template into `work/_templates/`. Claude ran web searches and opened 11 pages (World Bank, law-firm and news pages) and drafted `work/pestel/index.md`. Reused the existing Technological notes. Added 12 sources to the library
- **Sources / data used:** See `literature/index.md` rows dated 2026-10-12, plus the existing Technological notes
- **Findings:** Strongest demand signals are youth labour-market stress in Vietnam and AI-driven skill change; strongest constraints are the Vietnam PDPL (in force 1 Jan 2026), the Vietnam AI law (in force 1 Mar 2026), the EU rules, and trust in non-credentialed experts. Most Vietnam figures came through news or law-firm summaries
- **Decisions and why:** Scope = global + Vietnam layer, English, Tier A/B for claims, Tier C only flagged. Environmental kept short because it has low impact on the decision
- **Problems / open questions:** No Tier A source yet for the cultural factor (hierarchy and peer mentoring in Vietnam). Law texts and official statistics releases not read. Unclear whether the EU AI omnibus was published
- **Next step:** Verify the items listed under "Not verified yet" in the PESTEL file, then build the stakeholder map and system map (1.1)
- **Time spent:**

---

### 2026-10-11 · 1.1 Desk research · PESTEL, Technological: replacement sources for tech-data
- **Tags:** #pestel #technological #tech-data #legal
- **Goal of this session:** Replace the dropped Tandirerung source with stronger sources for `#tech-data`
- **What I did:** Searched and read Jekabsone 2023 in full (GDPR in online adult education); added the Article 29 Working Party profiling guidelines (official, not read yet)
- **Sources / data used:** Jekabsone_2023_GDPROnlineAdultEducation, A29WP_2018_ProfilingGuidelines
- **Findings:** Five GDPR challenges for online adult education; consent must be freely given; platforms are processors or joint controllers. Not about AI profiling and not about Vietnam
- **Decisions and why:** Jekabsone is the main `#tech-data` source; A29WP covers AI matching and profiling. Vietnam data protection (Decree 13/2023 and newer law) goes to the Legal factor
- **Problems / open questions:** Need the official text of Vietnam's data protection decree or law (not only law-firm summaries)
- **Next step:** Read A29WP guidelines (focus on Art. 22 and profiling), then `#tech-pace`
- **Time spent:**

---

### 2026-10-11 · 1.1 Desk research · PESTEL, Technological: Tadelis 2016 (abstract only)
- **Tags:** #pestel #technological #tech-platform
- **Goal of this session:** Get the main points of Tadelis (2016) for `#tech-platform`
- **What I did:** Full text is paywalled, so I used the abstract and wrote a note file. Corrected the library summary: the specific flaws (inflation, retaliation, selective reviewing) came from other search results, not from Tadelis
- **Sources / data used:** Tadelis_2016_ReputationFeedback
- **Findings:** Reputation and feedback systems build trust under asymmetric information; the article reviews theory, mechanisms, evidence, bias problems and design improvements
- **Decisions and why:** Use as a theory base for the trust mechanism of the platform. Do not cite specific flaws until the full text is read
- **Problems / open questions:** Need the full text via the SRH library. Check the related NBER paper 20830
- **Next step:** Read the Stanford AI Index and WEF summaries for `#tech-pace`
- **Time spent:**

---

### 2026-10-11 · 1.1 Desk research · PESTEL, Technological: Tandirerung (abstract only)
- **Tags:** #pestel #technological #tech-data
- **Goal of this session:** Get the main points of the JESSI narrative review on security and privacy threats in AI education
- **What I did:** The journal site blocked my reader, so I used the abstract from a search index and wrote a note file. Renamed the entry to Tandirerung_2025 (author found)
- **Sources / data used:** Tandirerung_2025_AIEducationSecurity
- **Findings:** Five risk clusters (minors' data exposure, prompt-injection, profiling, misinformation, governance gaps) and four responses (privacy by design, cybersecurity, AI governance, educator training). Scope is K-12, so indirect for mentoring
- **Decisions and why:** Low weight source (single author, narrative review, embedded-systems journal). **Update, same day: dropped as not relevant** (K-12 scope). `#tech-data` still needs a stronger source besides UNESCO 2023 and Chang 2024
- **Problems / open questions:** Full text not read. Year not confirmed
- **Next step:** Get the full text through the DOI or the SRH library
- **Time spent:**

---

### 2026-10-10 · 1.1 Desk research · PESTEL, Technological: sources for thin subtopics
- **Tags:** #pestel #technological #tech-platform #tech-pace #tech-data
- **Goal of this session:** Find Tier A and B sources for `#tech-platform`, `#tech-pace` and `#tech-data`
- **What I did:** Claude searched and added 7 sources to the library as "To read" (3 for platform, 2 for pace, 2 for data)
- **Sources / data used:** Tadelis_2016, UU_P2PReputationMeta, Qooper_n.d., HAI_2026_AIIndex, WEF_2025_FutureOfJobs, UNESCO_2023_GenAIGuidance, JESSI_n.d.
- **Findings:** None yet. Nothing has been read
- **Decisions and why:** Platform evidence will come from the general platform-market literature (reputation and trust), because I found no peer-reviewed work on mentoring-platform features; only vendor sources
- **Problems / open questions:** Gap: no Tier A or B source on mentoring-specific platform features. Several citation details need verification (authors and years for the meta-analysis and the JESSI review; UNESCO document page)
- **Next step:** Read Tadelis 2016 and the Stanford and WEF summaries, then decide if the Technological factor is covered enough
- **Time spent:**

---

### 2026-10-10 · 1.1 Desk research · PESTEL, Technological: Bao 2023 read
- **Tags:** #pestel #technological #tech-access #social #vietnam
- **Goal of this session:** Read the last Tier A source on Vietnam access
- **What I did:** Read the full PDF and wrote `notes/Bao_2023_OnlineLearningVN.md`. Renamed the entry from ELTJ_2024 to Bao_2023 (author and year were wrong in my first listing)
- **Sources / data used:** Bao_2023_OnlineLearningVN
- **Findings:** It is a reflective essay with no primary data. Useful for framing (motivation, engagement, home environment) and as a pointer to underlying Vietnamese studies. It claims city and countryside students get equal digital skills education, which conflicts with World Bank 2021 and ADB 2022
- **Decisions and why:** Treat as low-weight evidence. Chase the studies it cites (Tran 2020/2021, Van & Thi 2021, Pham & Van Nghiem 2022, Dinh & Nguyen 2020)
- **Problems / open questions:** Resolve the rural–urban conflict by reading Tran et al. (2020) and the World Bank Table 2.1
- **Next step:** Find the missing Tier A/B sources for tech-platform, tech-pace and tech-data, and newer Vietnam figures (ITU or GSO)
- **Time spent:**

---

### 2026-10-08 · 1.1 Desk research · PESTEL, Technological: Vietnam access sources
- **Tags:** #pestel #technological #tech-access #vietnam
- **Goal of this session:** Fill the Vietnam access gap with Tier A and B sources and decide how to capture sources for the paper
- **What I did:** Claude found 3 new sources (World Bank, ADB, one journal article), added them to the library as "To read", and I updated the library with a capture rule (link + archive copy + evidence cards, not whole-article markdown)
- **Sources / data used:** WorldBank_2020_DigitalEconomyVN (renamed from 2022; a 2020 blog), ADB_2022_UnequalAccessVN, ELTJ_2024_OnlineLearningVN. Correction on 2026-10-08: the CHIP and rural-gap findings belong to WorldBank_2021_TakingStockDigitalVN, not the blog
- **Findings:** None yet. Internet-use figures for Vietnam differ by source and year, so pick one primary official source and state its year
- **Decisions and why:** Keep evidence as short cards with page numbers instead of converting full articles, for copyright, link rot and manageability
- **Problems / open questions:** No GSO or ITU page confirmed yet (ITU DataHub: datahub.itu.int). Find the original World Bank report behind the blog post
- **Next step:** Download PDFs of the Tier A and B sources and start evidence cards
- **Time spent:**

---

### 2026-10-08 · 1.1 Desk research · PESTEL, Technological: 5 subtopics
- **Tags:** #pestel #technological #decision
- **Goal of this session:** Break the Technological factor into manageable subtopics
- **What I did:** Compared my initial list (technology intensity, innovation, automation, R&D) with a topic-specific one, and tagged the 8 starter sources
- **Sources / data used:** See literature/index.md
- **Findings:** Coverage by subtopic: tech-ai 6 sources (no gaps in volume, but only 2 Tier A/B); tech-access 2 (both Tier C, no A/B); tech-platform 1 (Tier A); tech-pace 1 (Tier B); tech-data 1 (Tier A)
- **Decisions and why:** Use 5 subtopics: (1) AI and automation in mentoring, (2) digital access and infrastructure, (3) platform technology, (4) pace of innovation, (5) data, privacy and security technology (cross-linked to Legal). R&D activity moved to Political or Economic, since it is a national-level topic. "Technology intensity" split into access and adoption
- **Problems / open questions:** Need Tier A/B sources for tech-access (Vietnam), tech-platform, tech-pace and tech-data
- **Next step:** Read the Tier A and B sources, then find the missing ones
- **Time spent:**

---

### 2026-10-08 · 1.1 Desk research · PESTEL, Technological: starter sources
- **Tags:** #pestel #technological #global #vietnam
- **Goal of this session:** Get a starter reading list for the Technological factor, one set per quality tier. Claude supplies the links only; the analysis and writing are mine
- **What I did:** Claude searched and listed 8 sources (2 Tier A, 1 Tier B, 3 Tier C, 2 Tier D), added to the source library as "To read"
- **Sources / data used:** See literature/index.md (Wang 2026, Chang 2024, OECD 2026, DataReportal 2025, Ken Research, Mentorloop, GovTech, eLearning Industry)
- **Findings:** None yet. Nothing has been read
- **Decisions and why:** Start with Technological only. Vietnam internet figures differ between sources (DataReportal early 2025 vs Ken Research end 2025), so cross-check dates
- **Problems / open questions:** No Tier B Vietnam source found yet (try ITU, World Bank, Vietnam General Statistics Office, Ministry of Information and Communications). Check 1 or 2 more Tier A sources on AI tutoring and on platform technology
- **Next step:** Read the Tier A and B sources and take notes in the source library
- **Time spent:**

---

### 2026-10-08 · 0.5 Set-up · Ethics and consent draft
- **Tags:** #setup #legal #global #vietnam #decision
- **Goal of this session:** Work out the ethics and consent requirements for interviews, survey and user testing
- **What I did:** Read the SRH "Preparing for your Master Thesis" briefing and wrote `context/ethics-and-consent.md`: the 7 SRH principles applied to the project, a GDPR and Vietnam data plan, recruitment rules, three consent form templates and a checklist
- **Sources / data used:** SRH briefing, work/thesis-brief/general-information-master-thesis.pdf (Tier B)
- **Findings:** SRH expects ethics in the planning phase; typical empirical work is 100+ survey respondents and 5+ interviews
- **Decisions and why:** Survey target set to 100+ and interviews to 5+ (SRH benchmark). No under-18 participants. Participants coded I01, I02…
- **Problems / open questions:** (1) Formal ethics review needed? (2) Retention period for recordings? (3) Is APA 7 required? Also decide the storage place and transcription tool. Vietnam legal references are marked `[verify]`
- **Next step:** Send the three questions to the supervisor, then finalise the consent forms and Vietnamese versions
- **Time spent:**

---

### 2026-10-08 · 0.4 Set-up · Source library created
- **Tags:** #setup #decision
- **Goal of this session:** Set up the source library with naming and tagging
- **What I did:** Created `work/literature/index.md` with the ID convention, quality tiers, reading status, tags, an index table, a note template and pre-submission checks
- **Sources / data used:** None
- **Findings:** None
- **Decisions and why:** Markdown (not Zotero) so it can be updated automatically from our chats and syncs with Drive. Citation style APA 7. Each source records quality tier, summary, quotes with page numbers, and where it was used
- **Problems / open questions:** Confirm with the supervisor that APA 7 is the required style. Zotero can still be added later for the final reference list
- **Next step:** 0.5 ethics and consent check
- **Time spent:**

---

### 2026-10-08 · 0.3 Set-up · Research log created
- **Tags:** #setup #decision
- **Goal of this session:** Plan the research process and create the tracking files
- **What I did:** Converted the chosen design process into a timeline file, confirmed the deadline (28 Mar 2027), and created this log
- **Sources / data used:** None
- **Findings:** None
- **Decisions and why:** Market scope is global with a Vietnam layer, and the work is for the thesis. Topic and supervisor were confirmed on 2026-09-08
- **Problems / open questions:** Ethics and consent requirements still to check (0.5). Source library still to set up (0.4)
- **Next step:** Finish 0.4 and 0.5, then start 1.1 Desk research (PESTEL) on 2026-10-12
- **Time spent:**

---

## Decision register (short list of key decisions)

| Date | Decision | Reason | Timeline # |
|---|---|---|---|
| 2026-09-08 | Topic and supervisor confirmed | Agreed with professor | 0.1 |
| 2026-10-08 | Scope: global, with a Vietnam layer | Thesis requirement | 1.1 |
| 2026-10-08 | Submission deadline 28 Mar 2027, with a 1-week buffer | Fit the plan to the deadline | 0.2 |

---

## Source index (running list; move to the reference manager later)

| # | Author, year, title | Type | Used in | Notes |
|---|---|---|---|---|
| | | | | |
