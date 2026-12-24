---
type: "factor"
title: "Technological"
stage: "Discover"
status: "draft"
summary: "Phone-first access, Zalo and national ID are the Vietnamese baseline. AI helps most when it assists the human mentor. Trust and data handling need design."
supports:
  - "[[E2]]"
order: 4
---
*Part of the [PESTEL analysis](index.md). Scope, opportunities, threats and implications are on that page. Levels are Claude's rating (`inferred`), to be checked by the owner.*

*Feeds research questions: T5.1 (RQ9) and T2.1, with leads for T3.4. See [Research questions](../research-questions.md).*

## Summary
Technology shapes the service in four ways: how people reach it, how it checks who they are, how AI is used, and how data and trust are handled.

**Access.** Almost everyone reaches the internet by phone: 87.1% of people use the internet, 87.3% use a mobile phone and 93.3% of households are connected, but only 27.4% of households own a computer and 21.5% of people have advanced digital skills (Viet Nam News, 2026c). Networks are fast, with a median mobile download of about 152 Mbps (DataReportal, 2026), so the limit looks like devices and skills rather than bandwidth (`inferred`). The service should be designed for a phone first.

**Channels and identity.** Zalo is used by about 91% of Vietnamese internet users (DataReportal, 2026) and has about 79 million monthly users (Bao Anh & Binh Khanh, 2025), so booking, reminders and chat are likely to be expected there (`inferred`). National digital ID is mainstream: 83.5 million VNeID accounts, about 60 million at level 2 (Thai Khang, 2026), and biometric checks are mandatory for new bank accounts from January 2026 (Liang, 2025). This sets a familiar standard for checking who an expert is (`inferred`).

**AI.** The best evidence is for AI that helps the human. In a randomised trial, tutors given AI suggestions raised student mastery by 4 percentage points, and by 9 points for the lowest-rated tutors (Wang et al., 2024, preprint). Students already use AI widely, 87.3% in one Vietnamese university group, but many worry about reliability and over-dependence (Dinh & Hoang, 2025). The AI-mediated communication work lists misinformation, gender bias, privacy and over-reliance as risks (Wang et al., 2026).

**Trust and data.** Platform trust relies on reputation systems that have known biases (Tadelis, 2016), and chat or video mentoring needs something that keeps both sides engaged (Bell, 2024). Recorded sessions, vendors and unauthorised access are the main data risks (Jekabsone, 2023). Zalo has widened the data it collects from users (Bao Anh & Binh Khanh, 2025).

**Still weak.** Several figures come from news reports of the NSO survey, not the release. The AI trial is a preprint on school maths tutoring, not mentoring. The Vietnamese AI-use study is one university group, read at abstract level.

## Factors
### Digital access and infrastructure

Connectivity is high but digital skills and computer ownership are low, so the service should be mobile-first and low-bandwidth. Online content has no quality control, so the service needs its own signals.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Connectivity is high: 93.3% of households have internet, 87.1% of people use the internet, 80.3% use smartphones (2025). Fixed broadband and mobile subscriptions are among the world's highest for the income level (board). But only 21.5% have advanced digital skills and 27.4% of households own a computer Mobile phone use is 87.3% (84.8% in 2024). The smartphone, feature-phone and mobile figures do not add up cleanly, so check them against the NSO release (National Statistics Office (Viet Nam), 2025; Viet Nam News, 2026c; World Bank, 2021) | Mobile-first and low-bandwidth by default. Do not assume a laptop or strong digital skills | High |
| `[Vietnam]` Weak internet connection and device problems: before the pandemic 9% of children lacked IT devices or had poor conditions, and 37.9% had technical problems joining online classes (board; UNICEF via ADB). IT has been a compulsory subject since 2018, but the claim that city and countryside students get equal digital skills conflicts with World Bank and ADB evidence (Dao et al., 2022; Bao, 2023) | Connection alone does not close the gap. Expect device and skill variation, and check the rural-urban evidence before using it | Medium |
| `[Vietnam]` No quality control of online content (board) (Dao et al., 2022) | Learners and experts cannot rely on platform quality by default; the service needs its own quality signals | Medium |
| `[Vietnam]` Networks are not the weak point: 137 million cellular mobile connections (134% of the population), 85.6 million internet users (84.2%) and 16.1 million people offline in late 2025. Median mobile download speed is 152.17 Mbps and median fixed speed 261.80 Mbps. Some connections may carry only voice and SMS, and internet user figures may lag (DataReportal, 2026) | Speed and coverage are unlikely to be the main barrier; devices and skills are (`inferred`). Plan for phones and ordinary video quality | Medium |


### Pace of innovation

AI features for mentor-mentee contact are already being tested.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Global]` AI-mediated communication features already tested for mentor-mentee contact: conversation structuring, real-time translation, tone adjustment, content suggestions (board). (Wang et al., 2026) | AI-supported first contact is a tested option the service could consider | Medium |

### AI and automation in mentoring

AI should support preparation, structure and matching, not replace the human mentor. The strongest evidence is for AI that coaches the human, and learners are wary of AI answers.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Global]` AI complements, does not replace, human mentors (board). Generative AI can improve task output without improving learning, and works for learning when built into sound teaching strategies (Chang et al., 2024; OECD, 2026) | AI should support mentors and mentees (preparation, structure, matching), not replace the human relationship | High |
| `[Global]` An AI-mediated communication (AI-MC) framework is proposed for the matching phase. Student-reported benefits: immediate answers, current information, ownership, asking without hesitation. Concerns: misinformation and generic answers, gender bias in advice, privacy versus personalisation, over-reliance and loss of soft skills (board) (Wang et al., 2026; Chang et al., 2024) | Relevant precedent for AI-supported matching, with risks to design against | Medium |
| `[Global]` In a randomised trial of live tutoring, tutors with AI guidance had students 4 percentage points more likely to master a topic (p<0.01), and 9 points more for students of lower-rated tutors. The tool costs about USD 20 per tutor a year. The study is a preprint on K-12 maths tutoring; the two pages that describe it give different sample sizes (700+ or 900 tutors, 1,000 or 1,800 students), and tutors flagged suggestions that were not grade-level appropriate (Wang et al., 2024) | Evidence that AI which coaches the human can lift weaker tutors most, which fits experts without formal credentials (`inferred`). It was tested on tutoring, not mentoring | High |
| `[Vietnam]` In a survey of 300 students at three Thai Nguyen University institutions, 87.3% had used ChatGPT for learning and 72.1% saw a positive effect on learning efficiency. 64.8% were concerned about reliability and 58.6% about over-dependence. Abstract only; one university group (Dinh & Hoang, 2025) | Learners arrive with AI habits and also doubt AI answers, so a human check has value (`inferred`) | Medium |


### Platform technology

Digital mentoring platforms struggle with communication gaps and first rapport, reputation systems are the main trust tool but have known biases, Zalo is where users already communicate, and video or chat needs engagement prompts.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Global]` Traditional digital mentoring platforms often suffer from communication gaps, miscommunication and difficulty building first rapport (board). Reputation and feedback systems are the main trust tool of online platform markets but have known biases and design problems (Wang et al., 2026; Tadelis, 2016) | A service of non-credentialed experts depends on a trust system, and that system can also distort | High |
| `[Vietnam]` Zalo reaches 91.4% of Vietnamese internet users and has 78.3 million monthly users (VNG statements, mid-2025); Facebook reaches 92.3%, TikTok 88.8% of adults and Messenger 67.4%, but these are advertising reach, not unique people (DataReportal, 2026). VNG reports 79.2 million monthly Zalo users in Q3 2025 and about 2.1 billion messages a day, and more than 17,000 official accounts run by government bodies reaching over 40 million followers by end of 2024 (Bao Anh & Binh Khanh, 2025) | Zalo is where users and public bodies already communicate, so booking, reminders and chat there are likely to be expected (`inferred`) | Medium |
| `[Global]` Chat-room and video e-mentoring both offer affordances and collaborative features, and may need a component that keeps mentors and mentees consistently engaged. Systematic review on K-12 educators; abstract only (Bell, 2024) | Video and chat alone do not sustain engagement; the service needs prompts, structure or reminders (`inferred`) | Medium |


### Data, privacy and security technology

Recorded sessions, vendors and unauthorised access are the recurring risks, so collect little data and authenticate every user.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Global]` Online adult education platforms face recurring data issues: recording of sessions, platform providers as processors, unauthorised access, cyberattacks. (Jekabsone, 2023) | Collect little data, define roles with video and payment vendors, authenticate every user | Medium |
| `[Vietnam]` Zalo's updated terms require users to accept wider collection and sharing of personal data, including government-issued ID numbers, location and usage behaviour, or have the account deleted after 45 days. The report dates this before Vietnam's data protection law took effect on 1 January 2026 (Bao Anh & Binh Khanh, 2025) | If sessions run through Zalo, user data also sits with a third party. Consent and channel choice need care (`inferred`) | Medium |

### Identity and verification technology

Vietnam's national digital ID is widely used, and banks now require biometric checks. This is a familiar standard for verifying experts.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` VNeID had over 83.5 million registered accounts by mid-2025, about 60 million at level 2, the level needed for online public services, and 2.1 billion transactions to September 2025. Many banks, e-wallets and government services now require level 2 (Thai Khang, 2026). Biometric checks are mandatory for opening bank accounts and issuing cards from 5 January 2026, using the chip ID card, VNeID or earlier biometric data, and online airline check-in needs a level-2 account (Liang, 2025) | Identity checks through national ID are normal for Vietnamese users, so asking experts to verify is unlikely to feel unusual (`inferred`). Whether a private platform may use VNeID is `unknown` | High |

## Images
Charts use the numbers cited in this page. Diagrams show a design idea built from the cited sources and are marked `inferred`. The editable versions are the `.html` files in `work/pestel/figures/`.

![Bar chart: 93.3% of households have internet and 87.3% of people use a mobile phone, but only 27.4% of households own a computer and 21.5% of people have advanced digital skills](figures/1-access-to-skills.svg)

*Figure 1. Access and digital skills in Vietnam, 2025. Source: Viet Nam News (2026c), quoting the National Statistics Office household living standards survey. The smartphone figure does not add up with the other phone figures, so check it against the NSO release.*

![Bar chart: Facebook 92.3%, Zalo 91.4%, TikTok 88.8%, YouTube 72.5% and Messenger 67.4% of Vietnamese internet users](figures/2-where-users-are.svg)

*Figure 2. Share of Vietnamese internet users on main platforms, late 2025. Source: DataReportal (2026). Most bars are advertising reach, not unique people. Zalo is the company-reported monthly user count.*

![Swimlane: the learner asks for a mentor, the AI suggests a match and hints, and the mentor reviews, decides and adds context and care](figures/3-human-and-ai-roles.svg)

*Figure 3. Human and AI roles in a session. Roles follow Wang et al. (2024), Wang et al. (2026) and Chang et al. (2024). Design idea, `inferred`.*

![Process: identity check, in-platform payment, chat and video, reviews with context](figures/4-trust-infrastructure.svg)

*Figure 4. Trust infrastructure. Sources: Thai Khang (2026), Bell (2024), Tadelis (2016). The payment step has no source on this page. Design idea, `inferred`.*

![Data flow: learner and mentor use the platform, which sends video and payments to vendors and session data to a storage location](figures/5-where-session-data-goes.svg)

*Figure 5. Where session data goes. Sources: Jekabsone (2023), Allen & Gledhill (2026). Design idea, `inferred`.*

**Figures from the sources (saved in `work/pestel/figures/from-sources/`)**
These are cut straight from the PDFs in `work/literature/`. Each keeps its own source line. Credit the authors when you reuse one in the paper.

![Sequential Integration Mentorship Model: AI mentors as first point of contact, then human mentors, with an iterative loop](figures/from-sources/chang-2024-fig3-sequential-model.png)

*Figure 6. Sequential Integration Mentorship Model. From Chang et al. (2024), Figure 3. Licence: CC BY, stated on page 1 of the article. Original image, no changes.*

![Concurrent Collaboration Mentorship Model: AI mentors and human mentors work side by side with strengths and concerns](figures/from-sources/chang-2024-fig4-concurrent-model.png)

*Figure 7. Concurrent Collaboration Mentorship Model. From Chang et al. (2024), Figure 4. Licence: CC BY, stated on page 1 of the article. Original image, no changes.*

![Bar chart: in a randomised trial in Türkiye, students practising with a GPT tutor or base GPT scored higher in practice, but the base GPT group scored 17% lower in the exam](figures/from-sources/oecd-2026-fig1-5-task-vs-learning.png)

*Figure 8. Successfully performing a task with GenAI does not automatically lead to learning. From OECD (2026), Figure 1.5, with data from Bastani et al. (2024). Licence: CC BY 4.0, stated on page 4 of the report. Cropped from the PDF page.*

![Bar chart: in a United States physics course trial, students learning at home with a GenAI tutor gained more than students in class](figures/from-sources/oecd-2026-fig1-6-genai-tutoring-rct.png)

*Figure 9. Educational GenAI tutoring can outperform in-class learning. From OECD (2026), Figure 1.6, with data from Kestin et al. (2025). Licence: CC BY 4.0. Cropped from the PDF page.*

![Chart: share of internet users accessing ChatGPT in 2024 and 2025 across OECD, accession and key partner countries](figures/from-sources/oecd-2026-fig1-1-chatgpt-share-of-internet-users.png)

*Figure 10. Increase of ChatGPT users as a share of internet users, 2024 to 2025. From OECD (2026), Figure 1.1, with data from Liu and Wang (World Bank). Licence: CC BY 4.0. Vietnam is not in this chart. Cropped from the PDF page.*

Check before reuse: the OECD licence covers OECD material, and these charts use data from other authors, who are named in each source line. Look at the OECD terms for third-party content.

**Not reusable**
- The AI-MC process figure in Wang et al. (2026): the copy in `work/literature/` is a web print with no licence, so I did not take it.

**Other images to consider (not copied)**
- Figures in the Tutor CoPilot paper: arXiv shows a CC BY 4.0 licence. The PDF is not in the library yet, so I have not looked at its figures.
- Figures in the World Bank "Taking stock: Digital Vietnam" report: the repository listing shows CC BY 3.0 IGO. Verify before reuse.
- DataReportal slides: reuse terms not checked. Link to them instead of copying.

## References
APA 7, copied from `work/literature/index.md`. Tier A is peer-reviewed, B official, C industry, D news. Check the status before citing a figure in the paper.

- Bao Anh, & Binh Khanh. (2025, December 29). *Vietnam's 80-million-user messaging giant Zalo puts spotlight on parent VNG's business*. Tuoi Tre News. https://news.tuoitre.vn/vietnams-80-million-user-messaging-giant-zalo-puts-spotlight-on-parent-vngs-business-103251229150347905.htm *Tier D · Read · `TuoiTre_2025_ZaloVNG`*
- Bao, D. (2023). The impacts of the global pandemic on online learning in Vietnam. *English Language Teaching Educational Journal, 6*(2), 84–94. https://doi.org/10.12928/eltej.v6i2.9217 `[verify year: PDF says Aug 2023, DOAJ says Jan 2024]` *Tier A · Read, see [notes](../literature/notes/Bao_2023_OnlineLearningVN.md) · `Bao_2023_OnlineLearningVN`*
- Bell, K. (2024). Affordances, constraints and collaborative potential of e-mentoring platforms and their features for K–12 educators: A systematic literature review. *International Journal of Mentoring and Coaching in Education, 13*(3), 346–360. https://doi.org/10.1108/IJMCE-07-2023-0056 *Tier A · Read (abstract only; full text paywalled) · `Bell_2024_EMentoringPlatforms`*
- Chang, C.-N., Hui, J., Justus-Smith, C., & Wang, T.-W. (2024). Navigating STEM careers with AI mentors: A new IDP journey. *Frontiers in Artificial Intelligence*. https://doi.org/10.3389/frai.2024.1461137 `[verify vol/article no.]` *Tier A · Read, see [notes](../literature/notes/Chang_2024_AIMentorsSTEM.md) · `Chang_2024_AIMentorsSTEM`*
- Dao, N. D., Phan, T. H., & Chau, H. M. T. (2022). *Tackling unequal access to digital education in Viet Nam during the COVID-19 pandemic* (ADBI Development Case Study No. 2022-3). Asian Development Bank Institute. https://doi.org/10.56506/OMLV4181 `[verify author order]` *Tier B · Read, see [notes](../literature/notes/ADB_2022_UnequalAccessVN.md) · `ADB_2022_UnequalAccessVN`*
- DataReportal. (2026). *Digital 2026: Vietnam*. https://datareportal.com/reports/digital-2026-vietnam `[verify author and date: read through a summary]` *Tier C · Read (page; first part verbatim) · `DataReportal_2026_Vietnam`*
- Dinh, D. H., & Hoang, T. M. H. (2025). The current state of ChatGPT adoption in learning among students at Thai Nguyen University. *Tạp chí Giáo dục & Xã hội* (Special issue, December). https://doi.org/10.64410/VAQA6987 *Tier A- · Read (abstract only; PDF not opened) · `Dinh_2025_ChatGPTThaiNguyen`*
- Jekabsone, I. (2023). Selected legal issues in online adult education: Compliance of online learning and teaching process with GDPR. *TalTech Journal of European Studies, 13*(2), 46–58. https://doi.org/10.2478/bjes-2023-0015 `[verify pages/year]` *Tier A · Read, see [notes](../literature/notes/Jekabsone_2023_GDPROnlineAdultEducation.md) · `Jekabsone_2023_GDPROnlineAdultEducation`*
- Liang, L.-H. (2025, December 8). *Vietnam integrating biometrics into daily life in digital transformation drive*. Biometric Update. https://www.biometricupdate.com/202512/vietnam-integrating-biometrics-into-daily-life-in-digital-transformation-drive *Tier D · Read · `BiometricUpdate_2025_VNBiometrics`*
- National Statistics Office (Viet Nam). (2025). *Household living standards survey 2025*, as reported by VietnamPlus (2026, July 20). https://en.vietnamplus.vn/more-than-80-of-vietnams-population-uses-smartphones-post348546.vnp `[find the NSO release]` *Tier B · Read via news report · `NSO_2025_HouseholdSurvey`*
- OECD. (2026). *OECD digital education outlook 2026: Exploring effective uses of generative AI in education*. OECD Publishing. `[verify DOI]` https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html *Tier B · Read via secondary summary only, see [notes](../literature/notes/OECD_2026_DigitalEducationOutlook.md) · `OECD_2026_DigitalEducationOutlook`*
- Tadelis, S. (2016). Reputation and feedback systems in online platform markets. *Annual Review of Economics, 8*, 321–340. https://doi.org/10.1146/annurev-economics-080315-015325 `[verify DOI]` *Tier A · Read (abstract only), see [notes](../literature/notes/Tadelis_2016_ReputationFeedback.md) · `Tadelis_2016_ReputationFeedback`*
- Thai Khang. (2026). *Vietnam's digital revolution runs on VNeID*. VietNamNet Global. https://vietnamnet.vn/en/vietnam-s-digital-revolution-runs-on-vneid-2478961.html `[verify date: page shows 06/01/2026]` *Tier D · Read · `VietNamNet_2026_VNeID`*
- Viet Nam News. (2026c, July 17). *More than 80 per cent of Việt Nam's population uses smartphones*. https://vietnamnews.vn/economy/1785685/more-than-80-per-cent-of-viet-nam-s-population-uses-smartphones.html *Tier D · Read · `VietnamNews_2026_Smartphones`*
- Wang, R. E., Ribeiro, A. T., Robinson, C. D., Loeb, S., & Demszky, D. (2024). *Tutor CoPilot: A human-AI approach for scaling real-time expertise*. arXiv. https://arxiv.org/abs/2410.03017 `[preprint; NSSA page lists 2025]` *Tier A- · Read (study page and arXiv abstract; PDF not read) · `Wang_2024_TutorCoPilot`*
- Wang, S.-M., Yaqin, M. A., & Phan, M. N. (2026). Optimizing mentor-mentee matching: A framework for AI-MC as a UX approach in online learning. *Interactive Learning Environments, 34*(4). `[verify pages/DOI]` https://rnd.ntut.edu.tw/p/16-1042-155956.php?Lang=en *Tier A · Read (abstract only), see [notes](../literature/notes/Wang_2026_AIMCMatching.md) · `Wang_2026_AIMCMatching`*
- World Bank. (2021). *Taking stock: Digital Vietnam, the path to tomorrow* (Vietnam Taking Stock report). World Bank Group. https://documents.worldbank.org/en/publication/documents-reports/documentdetail/522031629469673810 `[verify DOI/series]` *Tier B · Read (text version), see [notes](../literature/notes/WorldBank_2021_TakingStockDigitalVN.md) · `WorldBank_2021_TakingStockDigitalVN`*
