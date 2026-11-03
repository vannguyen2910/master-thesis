---
type: "pestel-analysis"
title: "PESTEL analysis"
stage: "Discover"
status: "draft"
summary: "External context for a peer-to-peer mentoring service, at global level plus a Vietnam layer, 2026 to 2028, organised by factor and subgroup."
takeaways:
  - "Strongest constraints: data protection and cybersecurity rules for Vietnamese users (National Assembly of Viet Nam, 2025a; 2025b)."
  - "Design phone-first: connectivity is high, but digital skills and computer ownership are low (National Statistics Office, 2025; World Bank, 2021)."
  - "Keep humans in the loop: AI supports the mentor and does not replace the mentor (Chang et al., 2024; OECD, 2026)."
supports: []
# source: "../../work/pestel-analysis.md"
# media: []
# links: []
# embed: false
---
*Feeds research questions: Main, T7.1, T5.1, T2.1. Context for why now, Vietnam and constraints; desk research alone answers no question. See [Research questions](../research-questions.md).*

*Cleaned on 2026-11-01: rows whose sources were not opened or read were removed (Hard rule 10). The leads are listed at the end. Working draft of 2026-10-12, second research round added (timeline 1.1, still in progress). Subgroups follow the PESTEL section of the FigJam board "Master Thesis - Mentorship Platform" (Technology and Social); the other factors use subgroups proposed by Claude, for you to edit. Items from the board are marked "board". Levels (high / medium / low) are Claude's rating (`inferred`), not a measured value. The owner has to check and confirm.*

## Scope
- **Product:** a peer-to-peer mentoring service that matches independent experts (no formal educator credentials) with learners across domains.
- **Market and layers:** global level first, with a Vietnam layer for each factor. Decided on 2026-11-03: the thesis is scoped globally and Vietnam is the lens (decision D1). Tags in the Factor column: `[Global]`, `[Vietnam]`, `[EU]` (SRH and GDPR apply to the research itself).
- **Time horizon:** 2026 to 2028 (about 24 months).
- **Decisions this serves:** (1) thesis positioning in the exposé: why now, why Vietnam, which constraints matter; (2) service concept choices: matching, trust, pricing, data handling.

## Prompts
Not repeated here. All six groups are kept because timeline 1.1 asks for the full set. Environmental is rated low and kept short.

## Factors
The six factor pages are the cards above. Citations in the sections below are listed in the References of each factor page.

## Opportunities and threats
Drawn only from the rows that remain, each backed by a source that was read.

**Opportunities**
- **Mobile-ready, cashless market:** high internet and smartphone use (National Statistics Office, 2025; World Bank, 2021) and mainstream QR payments (State Bank of Vietnam, 2026) make remote paid one-to-one sessions feasible.
- **AI as helper:** AI that supports preparation, structure and matching (Chang et al., 2024; OECD, 2026) can reduce the effort for non-credentialed experts.

**Threats**
- **Data protection and localisation:** consent and cross-border transfer rules (National Assembly of Viet Nam, 2025a) and the Cybersecurity Law's account checks, storage in Vietnam and branch duties for foreign providers (National Assembly of Viet Nam, 2025b) add design constraints and cost. The AI law's disclosure duties (National Assembly of Viet Nam, 2025c; Gibson Dunn, 2026) and tax withholding by platforms (Government of Viet Nam, 2025) add more, and several duties wait for decrees.
- **Trust:** reputation systems are the main trust tool of platform markets but have known biases (Tadelis, 2016), and first contact is a friction point (Wang et al., 2026). Trust in non-credentialed experts needs design.
- **Free anchor:** the best-known peer mentoring platform is free for mentees (ADPList, 2026), which sets a price anchor. A 2017 Vietnamese survey found a free mentality is the strongest drag on attitude to paying for online content (Nguyen & Tran, 2017).

## Implications
1. **Design phone-first and low-bandwidth, and test with learners who have weaker devices and skills.** (National Statistics Office, 2025; World Bank, 2021; Bao, 2023; Dao et al., 2022)
2. **Use AI to support the human relationship, not replace it, and label AI content.** Keep a human in every mentoring session and plan transparency for AI-generated content. (Chang et al., 2024; OECD, 2026; National Assembly of Viet Nam, 2025c; Gibson Dunn, 2026)
3. **Put consent, data minimisation and a localisation check into the service blueprint and the research plan now.** Cover session recording, vendors and storage location, and ask a lawyer or the supervisor whether the Cybersecurity Law applies. This should feed the open questions in `context/ethics-and-consent.md`. (Jekabsone, 2023; National Assembly of Viet Nam, 2025a; 2025b)
4. **Treat trust as a design problem and test it in the expert interviews (1.4) instead of assuming it.** Check identity verification, in-platform payment and communication, and how review context is shown. (Wang et al., 2026; Tadelis, 2016)
5. **Test who pays and how much early, in the survey (1.5), against the free anchor and the free-content habit.** (World Bank, 2026a; ADPList, 2026; Nguyen & Tran, 2017)

## What this cannot tell us
- It does not tell us what learners and experts need, what they would pay, or whether they would trust a non-credentialed mentor. Those come from the interviews and survey.
- Several kept rows rest on news reports or law-firm summaries, not on the official releases or the law text. Treat their figures as pointers until verified.
- The Vietnam AI law, personal data law and Cybersecurity Law still depend on decrees. Which duties apply to this exact service model needs a lawyer or the supervisor.
- Ratings are Claude's judgement.

**Removed on 2026-11-01 because the source was not opened. Read the source first, then add the row back:**
- Youth unemployment and NEET: now on the Political page from news reports of the statistics office (Q4 2025). The release itself is still to open (`GSO_2025_YouthLabour`).
- Digital economy size: now on the Economic page through a news article (Vietstock, 2025). The e-Conomy SEA report PDF is still to open (`eConomySEA_2025`).
- Skill change by 2030: `WEF_2025_FutureOfJobs`. The World Economic Forum pages returned an access error (HTTP 403), so no figure could be read. `unknown`.
- Market size of online education in Vietnam: `KenResearch_2025_VNeLearning`. The willingness-to-pay study (`VJOL_WTPFeeBasedContent`) is now on the Economic page.
- Freelancers and side income: `VietnamBriefing_2025_GigEconomy`.
- Digital strategy: Resolution 57 is now on the Political page (about 60% of the English translation read). The text of Decision 131/QD-TTg is still to read.
- Hierarchy norms in Vietnamese mentoring: Hofstede's power distance score and one peer-mentoring study (abstract only) are now on the Social page. The 2022 study on academic mentors (`VNMentors_2022_HierarchyNegotiation`) could not be opened (HTTP 403), so it stays `unknown`.
- Career guidance and skills gap: `Tran_2013_SkillsHigherEdVN` is still unread. An ILO 2014 piece is on the Social page, and the 2025 paper by Andre, Webster and Le could not be reached.
- Online fraud: now on the Social page from news reports of ministry figures and a National Cybersecurity Association survey. The ministry's own release is still to open (`MPS_2025_OnlineFraud`).
- Influencers and career advice: `Vero_2025_VNInfluencers`, `Zety_2025_GenZMisinfluence`.
- Population and demographics: now on the Social page from DataReportal (UN data, October 2025). The UN or census release is still to open.
- Zalo as the main channel: `Zalo_2026_UsageVN`.
- AI quality in Vietnamese: `VMLU_2025_VietnameseBenchmark`.
- Review patterns and advisor credibility: `Vassileva_2015_AdvisorCredibility`.
- Regional AI use: `HAI_2026_AIIndex`.
- E-mentoring versus face to face: `Cotton_2018_EMentoringIT`.
- Law on Data (`Tilleke_2024_VNDataLaw`) and the EU Platform Work Directive (`EU_2024_PlatformWorkDirective`): still unread, so `unknown`. Decree 117 is now on the Legal page from its English text, and Decree 147 through a KPMG summary.
- Energy and carbon cost of AI: `unknown`. The IEA report is behind a bot check and was not read, and I did not bypass it. Vietnam's data centre capacity is now on the Environmental page.

**Still to verify in the rows that remain:**
- The National Statistics Office release behind the household internet and smartphone figures.
- The implementing decrees: Decree 356/2025/ND-CP for the data law, the Government lists of basic and sensitive data, any decree on storage in Vietnam and on who is in scope of the Cybersecurity Law, and the decrees detailing the AI law. The three laws themselves were read in English translations, not the official Vietnamese texts.
- Whether the EU AI omnibus was published in the Official Journal.
- The rest of Resolution 57 and Decision 146 (about 40% of each page was not visible), the decision number of the National AI Strategy, and whether Decision 127 really ended.
- Whether Circular 29/2024 reaches adult career mentoring: ask a lawyer or the supervisor.
- UNESCO's full guidance (blocked with HTTP 403), including its seven steps for regulation.

## Source and limits
Research done 2026-10-12 in two rounds with web search and page reads. Only rows backed by a source with status `Read` in `work/literature/index.md` are kept; the library entries marked `To read` are not used here. Board items were copied from the FigJam board and checked against the source notes where a note exists.

*Images, video and PDFs for this document: drop them in the same folder as this file and the report shows them automatically. See `work/README.md`.*
