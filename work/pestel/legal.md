---
type: "factor"
title: "Legal"
stage: "Discover"
status: "draft"
summary: "Data protection, cybersecurity and platform tax rules are the main constraints, and the AI law adds disclosure duties. Several duties wait for decrees, and EU rules were not read in full."
supports: []
order: 6
---
*Part of the [PESTEL analysis](index.md). Scope, opportunities, threats and implications are on that page. Levels are Claude's rating (`inferred`), to be checked by the owner.*

*Feeds research questions: T7.1 (legal constraints), T6.1 (RQ5, data handling in the prototype) and T5.1 (AI regulation). See [Research questions](../research-questions.md).*

## Summary
Vietnam's new laws all came into force between mid-2025 and mid-2026, and they touch a mentoring platform at five points. Whether each applies is partly unknown, because several duties wait for government decrees.

**Personal data.** The Personal Data Protection Law (in force 1 January 2026) applies to foreign organisations that process data of Vietnamese citizens. Consent must be specific to each purpose, and using a platform located outside Vietnam to process data collected in Vietnam counts as a cross-border transfer that needs an impact assessment filed within 60 days. Violating the transfer rules can cost up to 5% of the previous year's revenue (National Assembly of Viet Nam, 2025a). Small enterprises and start-ups may skip some duties for five years, unless they handle sensitive data or data of many people.

**Cybersecurity.** The Cybersecurity Law (in force 1 July 2026) makes providers of internet and value-added services in Vietnam verify users when they register, hand over user data within 24 hours of a request, and remove illegal content within 24 hours. Those that process users' personal data in Vietnam must store it in Vietnam for a period set by the Government, and foreign enterprises must set up a branch or representative office (National Assembly of Viet Nam, 2025b). The law sets no threshold, so a decree decides who is in scope.

**AI.** The AI law (in force 1 March 2026) applies to foreign organisations involved in AI in Vietnam. Systems that talk to people must make clear that they are AI, and AI-generated audio, image and video must be marked. Education is named as a sector for stricter management. Only systems already running before 1 March 2026 get transition time (National Assembly of Viet Nam, 2025c).

**Payments and tax.** Platforms with payment functions must withhold tax for individuals who sell on them. For services the rates are 5% VAT and 2% personal income tax for residents (Government of Viet Nam, 2025). The decree does not name teaching or mentoring.

**EU.** GDPR applies to the research and to EU learners (Jekabsone, 2023), and the EU AI Act adds transparency rules from 2 August 2026 (Gibson Dunn, 2026).

**Still weak.** The laws were read in English translations, not the official Vietnamese. Implementing decrees were not read, including the one for the data law and any decree on storage in Vietnam. Decree 147 was read through a law firm summary. The EU Platform Work Directive and the AI Act articles were not read. Whether any of this applies to a peer mentoring service is `unknown`, and a lawyer or the supervisor should confirm.

## Factors
### Data protection and privacy

Vietnam's data law and GDPR both reach the research and the service. They shape consent, storage location, vendor choice and who can use the service.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Law 91/2025/QH15 on Personal Data Protection was passed on 26 June 2025 and takes effect on 1 January 2026 (Article 38). It applies to Vietnamese bodies, foreign bodies based in Vietnam, and foreign bodies directly engaged in processing personal data of Vietnamese citizens (Article 1). Consent must be voluntary and informed of the data, purpose, controller and rights; clear and specific; given for each specific purpose; not tied to agreeing to other purposes; and silence is not consent (Article 9). Processing already consented under Decree 13/2023 before 1 January 2026 may continue (Article 39). Read from an English translation (National Assembly of Viet Nam, 2025a) | The service and the research with Vietnamese participants need purpose-by-purpose consent that can be shown later, and the Article 39 carry-over does not help a new service (`inferred`) | High |
| `[Vietnam]` Cross-border transfer includes sending data to a storage system outside Vietnam, to organisations abroad, and using a platform located outside Vietnam to process data collected in Vietnam (Article 20). The organisation must file a transfer impact assessment within 60 days of the first transfer, once for its whole operation and updated when things change. The maximum fine for violating the transfer rules is 5% of the previous year's revenue (Article 8). The text lists exemptions in Article 20(6) that I did not read in full (National Assembly of Viet Nam, 2025a) | A foreign video, cloud or AI vendor counts as a transfer, so vendor location is a design and filing decision (`inferred`) | High |
| `[Vietnam]` Controllers must file a data processing impact assessment within 60 days of first processing (Article 21). Small enterprises and start-ups may choose whether to comply with Articles 21 and 22 for five years from 1 January 2026, except those that provide data processing services, directly process sensitive personal data, or process data of a large number of data subjects (Article 38). The lists of basic and sensitive data are issued by the Government and were not read (National Assembly of Viet Nam, 2025a) | An early-stage service may delay some filings, but not if it handles sensitive data or many users. Whether the service counts as a start-up enterprise is `unknown` | Medium |
| `[Vietnam]` For children and people with limited capacity, the legal representative exercises the data subject's rights, and for processing a child's data to publish private life information, a child aged seven or older needs consent of both the child and the legal representative (Article 24). The definition of a child is not in the articles read (National Assembly of Viet Nam, 2025a) | An adults-only service avoids these extra consents. Allowing learners under 18 would add them (`inferred`). The age limit is `unknown` | Medium |
| `[Vietnam]` Services using big data or AI must be built with suitable data protection, authentication and access controls, and AI processing of personal data must be categorised by risk level (Article 30) (National Assembly of Viet Nam, 2025a) | AI matching or suggestions that use learner or expert data need protection measures and a risk level (`inferred`). How the level is set depends on later rules | Medium |
| `[EU]` GDPR applies to the research and to EU learners. Consent must be freely given, specific and informed; platform providers are processors and may be joint controllers (Jekabsone, 2023) | Needs consent, processor contracts and a lawful basis for recording sessions | Medium |

### Online platform and cybersecurity duties

The Cybersecurity Law may require local data storage and a local presence, and it sets fast response duties. Who is in scope depends on a decree.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Law 116/2025/QH15 on Cybersecurity takes effect on 1 July 2026 and ends the 2015 and 2018 cybersecurity laws (Article 44). Domestic and foreign enterprises providing telecommunications, internet and value-added services in cyberspace in Vietnam must verify information when users register digital accounts, give user information to the Ministry of Public Security's forces within 24 hours of a request (3 hours in emergencies), remove content within 24 hours of a request (6 hours in emergencies), and keep users' personal information and data such as account names, service use time, payment information and IP addresses after they stop using the service (Article 25). Those that collect and process users' personal data in Vietnam must store it in Vietnam for a period set by the Government, and foreign enterprises must establish a branch or representative office in Vietnam (Article 25, clause 3). The Law sets no threshold and leaves details to the Government (National Assembly of Viet Nam, 2025b) | If the service counts as a value-added service in cyberspace, it needs account verification, a response process for authority requests, and a plan for where data is kept (`inferred`). Whether it counts, and whether a foreign operator needs a local office, is `unknown` until the decree is read | High |
| `[Vietnam]` Decree 147/2024/ND-CP, in force 25 December 2024, replaces Decree 72/2013. As summarised by KPMG: offshore providers of public information services that lease data storage in Vietnam or have 100,000 or more monthly visits from Vietnam for six consecutive months must notify the ministry within 60 days and may offer livestream and revenue-generating services only after notifying; they must authenticate social network accounts with a Vietnamese mobile number or ID. Domestic social networks need a licence at 10,000 or more visits a month or 1,000 active users a month, and otherwise a notification certificate. This is a law firm summary; the decree text was not read (KPMG, 2025) | Applies only if the service is a social network or public information service. A mentoring marketplace with profiles and messaging may or may not be one, so it is `unknown` | Medium |

### AI regulation

Vietnam's AI law and the EU AI Act both add transparency duties. A new service gets no transition time under the Vietnamese law.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Law 134/2025/QH15 on Artificial Intelligence was passed on 10 December 2025 and takes effect on 1 March 2026. It applies to foreign organisations and individuals involved in AI-related activities in Vietnam (Article 2). AI systems are classified as high, medium or low risk; medium risk means systems that may confuse or manipulate users because they do not recognise they are dealing with AI or AI-generated content (Article 9). Providers self-classify and notify the Ministry of Science and Technology for medium and high risk (Article 10). AI systems that interact with people must let users know it is AI, and AI-generated audio, image and video must be marked in a machine-readable format (Article 11). In education, AI must suit learners' age and development, avoid risks in assessment and protect data (Article 6). Only systems already operating before 1 March 2026 get 12 months (18 in education) to comply (Article 35). Government decrees are to detail several articles (National Assembly of Viet Nam, 2025c) | AI matching, chat or suggestions in the service must say that they are AI, and AI-made content needs marking. A new service gets no transition period (`inferred` from Article 35). The risk level for this use is `unknown` | High |
| `[EU]` EU AI Act: AI literacy duty since Feb 2025, general-purpose AI duties since Aug 2025, transparency rules from 2 Aug 2026; high-risk (Annex III) deadline moved to 2 Dec 2027 by a provisional "omnibus" deal that was not yet in the Official Journal when last checked (Gibson Dunn, 2026) | If the service serves EU users it needs AI transparency. The high-risk delay gives time but does not remove duties | Medium |

### Tax and payments

If experts are paid through the platform, the platform may have to withhold tax. The decree does not name mentoring.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Decree 117/2025/ND-CP (9 June 2025, in force 1 July 2025) makes administrators of e-commerce exchanges and digital platforms with payment functions, domestic and foreign, credit and pay value-added tax and personal income tax on behalf of households and individuals who do business on the platform, per transaction, when payment is accepted (Articles 4 and 5). For services the rates are 5% VAT, and personal income tax of 2% for resident individuals and 5% for non-resident individuals. Where the platform cannot tell goods from services, the highest rate applies. Declaration is monthly (Article 6). The articles read do not name teaching, tutoring or mentoring and show no revenue threshold. I read Articles 1 to 6, 11 and 12 (Government of Viet Nam, 2025) | If experts are paid through the platform, it probably has to withhold about 7% of each session for a resident individual (5% plus 2%), and more for non-residents (`inferred` from the stated rates). Whether mentoring sessions count, and any exemption thresholds, are `unknown`. Later amendments may apply | High |

## Images
Figures use the laws and decree cited on this page. The mapping to the service journey is a design idea and is marked `inferred`. The editable versions are the `.html` files in `work/pestel/figures/`.

![Process of five steps: sign up, match and chat, session, payment and data kept, with the Vietnamese rule that may apply at each step](figures/legal-1-journey-duties.svg)

*Figure 1. Where Vietnam's new rules touch a mentoring session. Sources: National Assembly of Viet Nam (2025a, 2025b, 2025c); Government of Viet Nam (2025). Laws read in English translation. The mapping is `inferred`, and whether the service is in scope is `unknown`.*

![Bar chart of rates in Decree 117: VAT on services 5%, personal income tax 2% for resident individuals and 5% for non-resident individuals](figures/legal-2-platform-tax-rates.svg)

*Figure 2. Tax a platform credits on a service transaction. Source: Government of Viet Nam (2025), Decree 117/2025/ND-CP, Article 5. Whether mentoring counts as a service on a digital platform is unknown.*

![Timeline of six rules: Decree 147 in December 2024, Decree 117 in July 2025, the Data Protection Law in January 2026, the AI Law in March 2026, the Cybersecurity Law in July 2026 and EU AI Act transparency rules in August 2026](figures/legal-3-effective-dates.svg)

*Figure 3. Six digital rules took effect in about 20 months. Events are evenly spaced, not to scale. Sources: see the References. The EU date is from Gibson Dunn (2026).*

**Figures from the sources**
Cut from the PDF in `work/literature/`. The PDF does not state a licence, although the journal page lists the article as open access. **Check the licence before reusing the figure in the paper.**

![Five boxes: recording of online lectures, compliance of online platform providers with GDPR, unauthorised access, data loss, and cyberattacks](figures/from-sources/jekabsone-2023-fig1-gdpr-challenges.png)

*Figure 4. The main challenges experienced by adult education institutions in offering online learning and teaching in the context of data protection. From Jekabsone (2023), Figure 1. Licence not stated in the PDF. Cropped from the PDF page.*

## References
APA 7, copied from `work/literature/index.md`. Tier A is peer-reviewed, B official, C industry, D news. Check the status before citing a figure in the paper.

- Gibson Dunn. (2026, May 27). *EU AI Act omnibus agreement: Postponed high-risk deadlines and other key changes*. https://www.gibsondunn.com/eu-ai-act-omnibus-agreement *Tier C · Read · `GibsonDunn_2026_AIActOmnibus`*
- Government of Viet Nam. (2025). *Decree No. 117/2025/ND-CP prescribing tax administration for business activities on e-commerce platforms and digital platforms by households and individuals* (June 9, 2025; English copy). https://apolatlegal.com/wp-content/uploads/2025/06/Decree-117-2025-ND-CP.pdf `[translator not named]` *Tier B · Read (Articles 1 to 6, 11, 12) · `VN_2025_Decree117`*
- Jekabsone, I. (2023). Selected legal issues in online adult education: Compliance of online learning and teaching process with GDPR. *TalTech Journal of European Studies, 13*(2), 46–58. https://doi.org/10.2478/bjes-2023-0015 `[verify pages/year]` *Tier A · Read, see [notes](../literature/notes/Jekabsone_2023_GDPROnlineAdultEducation.md) · `Jekabsone_2023_GDPROnlineAdultEducation`*
- KPMG. (2025, February). *Understanding Vietnam's new internet regulations: Key updates and compliance requirements* [Legal update]. https://assets.kpmg.com/content/dam/kpmg/vn/pdf/Legal-Update/2025/02/decree-147-on-internet-services-en.pdf *Tier C · Read (summary of Decree 147; decree text not read) · `KPMG_2025_Decree147`*
- National Assembly of Viet Nam. (2025a). *Law No. 91/2025/QH15 on Personal Data Protection* (June 26, 2025; LuatVietnam's English translation). https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf `[translation, not the official Vietnamese text]` *Tier B · Read (full English text) · `VN_2025_PDPL`*
- National Assembly of Viet Nam. (2025b). *Law No. 116/2025/QH15 on Cybersecurity* (December 10, 2025; English copy). https://www.qtsc.com.vn/uploads/files/2026/02/02/116_2025_QH15_688491.pdf `[translator not named; not the official Vietnamese text]` *Tier B · Read (full English text) · `VN_2025_CyberLaw`*
- National Assembly of Viet Nam. (2025c). *Law No. 134/2025/QH15 on Artificial Intelligence* (December 10, 2025; LuatVietnam's English translation). https://static3.luatvietnam.vn/uploaded/vietlawfile/2026/1/law_134_2025_qh15_090126160152.pdf `[translation, not the official Vietnamese text]` *Tier B · Read (full English text) · `VN_2025_AILaw`*
