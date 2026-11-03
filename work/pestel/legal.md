---
type: "factor"
title: "Legal"
stage: "Discover"
status: "draft"
summary: "Data protection and cybersecurity rules are the main constraints. AI rules are still being written."
supports: []
order: 6
---
*Part of the [PESTEL analysis](index.md). Scope, opportunities, threats and implications are on that page. Levels are Claude's rating (`inferred`), to be checked by the owner.*

*Feeds research questions: T7.1 (legal constraints), T6.1 (RQ5, data handling in the prototype) and T5.1 (AI regulation). See [Research questions](../research-questions.md).*

## Summary
Data protection and cybersecurity rules are the main constraints. AI rules are still being written.

## Factors
### Data protection and privacy

Vietnam's personal data law and GDPR both apply to research and service. They shape consent, storage location and vendor choice.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Personal Data Protection Law (Law 91/2025/QH15), in force since 1 Jan 2026, replaces Decree 13/2023. Applies to foreign organisations handling data of people in Vietnam. Consent must be specific, provable, withdrawable and not bundled. Cross-border transfer needs conditions and an impact assessment filed with the Ministry of Public Security (A05). (Uniconsent, n.d.) | Any service with Vietnamese users, and my own research with Vietnamese participants, must follow it. Shapes consent design, data storage location and vendor choice | High |
| `[EU]` GDPR applies to the research and to EU learners. Consent must be freely given, specific and informed; platform providers are processors and may be joint controllers (Jekabsone, 2023) | Needs consent, processor contracts and a lawful basis for recording sessions | Medium |

### Online platform and cybersecurity duties

The Cybersecurity Law may require local data storage and a local presence. Thresholds are still to be confirmed.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Cybersecurity Law (Law 116/2025/QH15), in force 1 Jul 2026: providers of telecom, internet and value-added cyberspace services that process personal or user data in Vietnam must store it in Vietnam, and foreign providers in scope must set up a branch or representative office; account verification and content removal duties. Thresholds and decrees still to confirm (Allen & Gledhill, 2026) | If the service counts as in scope, data hosting and a local presence are architecture and cost decisions that must be taken early | High |

### AI regulation

Both Vietnam's AI law and the EU AI Act add transparency duties, with detailed rules still pending.

| Factor | Impact on the product | Level |
|---|---|---|
| `[Vietnam]` Law on Artificial Intelligence (Law 134/2025/QH15) passed 10 Dec 2025, in force 1 Mar 2026. Risk-based (high, medium, low), machine-readable marking of AI-generated content, covers foreign providers. Systems already operating get 12 months, or 18 months for health, education and finance (Baker McKenzie, 2026) | If the service uses AI matching or AI content in Vietnam it may be in scope. Detailed rules (decrees, high-risk list) are still pending. Whether a new service gets the transition time is `inferred`: probably not | Medium |
| `[EU]` EU AI Act: AI literacy duty since Feb 2025, general-purpose AI duties since Aug 2025, transparency rules from 2 Aug 2026; high-risk (Annex III) deadline moved to 2 Dec 2027 by a provisional "omnibus" deal that was not yet in the Official Journal when last checked (Gibson Dunn, 2026) | If the service serves EU users it needs AI transparency. The high-risk delay gives time but does not remove duties | Medium |

## Images
*None yet. Drop image files in this folder, number the names (`1-`, `2-`). Add the line `Source: title or link, date accessed` under each image here. Without a source line the caption reads `source unknown`.*

**Figures from the sources**
Cut from the PDF in `work/literature/`. The PDF does not state a licence, although the journal page lists the article as open access. **Check the licence before reusing the figure in the paper.**

![Five boxes: recording of online lectures, compliance of online platform providers with GDPR, unauthorised access, data loss, and cyberattacks](figures/from-sources/jekabsone-2023-fig1-gdpr-challenges.png)

*Figure 1. The main challenges experienced by adult education institutions in offering online learning and teaching in the context of data protection. From Jekabsone (2023), Figure 1. Licence not stated in the PDF. Cropped from the PDF page.*

## References
APA 7, copied from `work/literature/index.md`. Tier A is peer-reviewed, B official, C industry, D news. Check the status before citing a figure in the paper.

- Allen & Gledhill. (2026, January). *Vietnam's new Cybersecurity Law to come into effect 1 July 2026*. https://www.allenandgledhill.com/perspectives/publications/bulletins-vietnam/2026/vietnam-s-new-cybersecurity-law-to-come-into-effect-1-july-2026/ *Tier C · Read, law text not read · `AllenGledhill_2026_VNCybersecurityLaw`*
- Baker McKenzie. (2026, February). *Vietnam artificial intelligence law: Foundation and outlook*. https://www.bakermckenzie.com/en/insight/publications/2026/02/vietnam-artificial-intelligence-law-foundation-and-outlook *Tier C · Read, law text not read · `BakerMcKenzie_2026_VNAILaw`*

- Gibson Dunn. (2026, May 27). *EU AI Act omnibus agreement: Postponed high-risk deadlines and other key changes*. https://www.gibsondunn.com/eu-ai-act-omnibus-agreement *Tier C · Read · `GibsonDunn_2026_AIActOmnibus`*
- Jekabsone, I. (2023). Selected legal issues in online adult education: Compliance of online learning and teaching process with GDPR. *TalTech Journal of European Studies, 13*(2), 46–58. https://doi.org/10.2478/bjes-2023-0015 `[verify pages/year]` *Tier A · Read, see [notes](../literature/notes/Jekabsone_2023_GDPROnlineAdultEducation.md) · `Jekabsone_2023_GDPROnlineAdultEducation`*

- Uniconsent. (n.d.). *Vietnam Personal Data Protection Law (PDPL)*. https://www.uniconsent.com/vietnam-pdpl `[verify date]` *Tier C · Read, law text not read · `Uniconsent_2026_VNPDPL`*
