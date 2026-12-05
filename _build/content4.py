# -*- coding: utf-8 -*-
"""Digital literacy/trust, provider adoption and utilisation sections."""
from framework import P, H1, H2, H3, bullets, caption, source, spacer, tbl
from reportlab.platypus import PageBreak, Spacer, Image
from reportlab.lib.units import cm

FIG3 = "/root/.hermes/cache/scratch/bountix-reports/_build/figures/fig3_retention.png"


def literacy_trust(story):
    story.append(P("6. Digital literacy and cultural trust", "h1"))
    story.append(P(
        "Digital literacy is not a single skill. It includes operating a device, navigating an "
        "application, understanding privacy and consent, interpreting a diagnosis delivered "
        "remotely, and knowing when to seek in-person care. These skills vary by age, education, "
        "occupation, gender, disability and prior experience with health systems. A platform that "
        "assumes smartphone fluency, English or a national language, and a private space will "
        "systematically under-serve some of the populations it is meant to reach. WHO's digital "
        "health strategy treats digital health literacy and gender equality as strategic objectives, "
        "and its 2019 guideline recommends attention to acceptability, equity and support for "
        "users rather than deployment alone (WHO, 2019, 2021).", "body"))
    story.append(P(
        "The evidence on satisfaction is more encouraging than the evidence on usability. Kruse "
        "et al. (2017) synthesised telehealth studies and found high patient satisfaction across "
        "modalities, with convenience and access often outweighing the loss of in-person contact. "
        "A systematic review of 25 studies in geriatric care found that telehealth reduced costs "
        "by up to 15%, improved follow-up compliance and was associated with better quality of "
        "life in some contexts, but that adults aged 80 and over experienced pronounced usability "
        "challenges related to sensory or cognitive limitations, digital illiteracy and a "
        "preference for face-to-face interaction. The same review found that hybrid models "
        "combining telehealth with in-person visits were especially well received by the "
        "oldest-old, and that caregiver support and geriatric-friendly design were important "
        "(Chandak et al., 2025). A 2024 systematic review of telemedicine interventions for "
        "older adults similarly found high or equivalent satisfaction relative to in-person care, "
        "while persistent usability and digital-literacy barriers remained prominent "
        "(Şahin et al., 2024).", "body"))
    story.append(P(
        "Trust is a related but distinct construct. A scoping review of trust barriers in older "
        "adults' telemedicine adoption identified four interrelated vulnerability dimensions - "
        "technological literacy, health status, psychological or cognitive dispositions, and social "
        "support - which clustered into technophobia, privacy concerns, emotional and social impacts, "
        "and preference for in-person care. The authors argue that trust erosion is not merely a "
        "technological problem; it involves bodily autonomy, social identity and the capacity to "
        "capacity to adapt to systemic change (Wang et al., 2026). This framing matters for policy: a "
        "conversation with a familiar community health worker may build more trust than a polished "
        "app, and a privacy breach can undo years of use.", "body"))
    story.append(P(
        "Language and cultural context are often handled as an afterthought. eSanjeevani was "
        "available in 13 languages as of early 2024 (MoHFW, 2024a), and Tele-MANAS was available "
        "in 20 languages by 2026 (PIB, 2026). Those figures indicate commitment, but they do not "
        "show whether the interface, the counselling scripts and the clinical escalation pathway "
        "were validated in each language, or whether dialect, literacy and gender norms affected "
        "use. In Indonesia, more than 400 health applications and multiple regional languages create "
        "a similar challenge (HITAP, 2023). In Brazil, the Telessaúde network operates within a "
        "universal system with regional languages and cultural diversity, but the published "
        "evaluation does not disaggregate use by language or ethnicity (Marcolino et al., 2026).", "body"))
    story.append(P(
        "The report treats \"cultural trust\" carefully. It does not treat cultural groups as "
        "uniform, and it does not attribute low use to culture alone. Trust is shaped by prior "
        "experience of discrimination, cost, confidentiality, the gender of the provider, the "
        "presence of a family member during the consultation, and whether the service is seen as "
        "part of the local health system or as an external experiment. Community health workers, "
        "religious and community leaders, and local language speakers can act as trust intermediaries. "
        "The REaCH process evaluation found that patients and health workers trusted and appreciated "
        "remote consulting because it saved time, although some received calls at inconvenient times "
        "and stakeholders were concerned about quality (Fayehun et al., 2026). That is a trust "
        "finding rooted in workflow, not in cultural attitude.", "body"))
    story.append(caption("Table 5. Digital literacy and cultural-trust mechanisms and design implications"))
    rows = [
        ["Mechanism", "What the evidence shows", "Design implication", "Evidence gap"],
        ["Device and interface literacy", "Adults 80+ face sensory, cognitive and usability barriers; hybrid care is better received.", "Simple interfaces, caregiver support, phone fallback, assisted digital endpoints.", "Few studies report usability by age or disability."],
        ["Health and digital literacy", "WHO (2019, 2021) treat literacy, gender and equity as cross-cutting; 60% of 16-74-year-olds in 32 OECD countries used the internet for health information in 2022.", "Plain-language content, training, community intermediaries, multiple channels.", "Most LMIC evaluations do not measure literacy or health literacy."],
        ["Privacy and consent", "Privacy concerns are one of the four trust clusters in the older-adult review.", "Clear consent, data minimisation, local data governance, visible safeguards.", "Privacy practices are rarely audited in programme evaluations."],
        ["Provider relationship", "Trust and appreciation were linked to time savings and continuity in the REaCH evaluation.", "Continuity with a known clinician or team; warm handover; follow-up.", "Relationship quality is seldom measured."],
        ["Language and cultural fit", "eSanjeevani in 13 languages; Tele-MANAS in 20 languages; 400+ Indonesian health apps.", "Validated translations, local dialect support, community review.", "Translation counts are not evidence of validated usability."],
        ["Gender and social norms", "Gaps in digital access and use intersect with gender, age and income; social support shapes trust.", "Female provider options, household privacy, women's safe access to devices.", "Disaggregated utilisation data are limited."],
        ["Preference for in-person care", "Some patients prefer physical examination and personal interaction; hybrid models address this.", "Clear referral criteria and in-person fallback; hybrid scheduling.", "Preference is often assumed rather than measured."],
    ]
    story.append(tbl(rows, [3.1 * cm, 5.2 * cm, 4.6 * cm, 4.0 * cm], font=7.0))
    story.append(source(
        "Source: author's synthesis of Kruse et al. (2017), Chandak et al. (2025), Wang et al. (2026), "
        "WHO (2019, 2021), OECD (2023b), "
        "MoHFW (2024a), PIB (2026), HITAP (2023) and Fayehun et al. (2026)."))
    story.append(PageBreak())


def providers(story):
    story.append(P("7. Provider adoption, incentives and training", "h1"))
    story.append(P(
        "Telemedicine does not scale because a platform is licensed. It scales because clinicians, "
        "nurses, community health workers and managers decide that it is worth their time, that it "
        "is safe, that it fits their workload and that they are compensated or credited for it. "
        "WHO's 2019 guideline lists digital learning for health workers and provider-to-provider "
        "telemedicine among the interventions to be implemented, with attention to resource use and "
        "equity (WHO, 2019). The provider evidence is therefore as important as the patient evidence, "
        "and it is often thinner.", "body"))
    story.append(P(
        "The REaCH evaluation in Nigeria and Tanzania is the clearest sub-Saharan African evidence. "
        "It studied a cascaded health-worker training intervention plus airtime and a facility "
        "mobile phone for remote consulting for patients with long-term conditions: 35 primary care "
        "facilities in urban and peri-urban Nigeria and 21 in rural Tanzania, with 115 and 136 "
        "health workers trained respectively. The process evaluation included 82 semi-structured "
        "interviews (40 patients in Nigeria and 42 in Tanzania) and assessed readiness in seven "
        "countries (Fayehun et al., 2026). Health workers were already doing informal remote "
        "consulting. REaCH training helped facilities plan and implement remote consulting and "
        "addressed safety and ethical concerns, but provision of airtime was critical. None of the "
        "study countries provided airtime for remote consulting or had guidance or recording systems, "
        "and remote consulting was not yet in the scope of practice of healthcare workers in any "
        "of them. The conclusion was not that remote consulting failed, but that health systems in "
        "seven sub-Saharan African countries were not yet fully prepared to sustain it.", "body"))
    story.append(P(
        "This finding has direct implications for incentives. If a health worker must pay for "
        "airtime, document the consultation outside the facility, or work after hours, the "
        "intervention transfers cost to the individual and creates burnout risk. The process "
        "evaluation found that health workers reported reduced stress but that off-duty calls "
        "could be burdensome, and that receiving calls while consulting in person could delay "
        "care. Compensation and scope-of-practice rules are therefore not administrative details; "
        "they determine whether the service is part of the job or an extra. The related REaCH "
        "stepped-wedge trials tested training, a mobile data allowance and implementation, and "
        "reported on safety and upscaling of remote consulting (Sturt et al., 2023).", "body"))
    story.append(P(
        "Brazil's regulatory model places professional liability and in-person follow-up at the "
        "centre. CFM Resolution 2,314/2022 defines telemedicine, permits teleconsultation, "
        "telediagnosis, telesurgery, telemonitoring and tele-consultancy, requires patient "
        "authorisation, and states that for chronic diseases or long-term follow-up, in-person "
        "consultations must occur at least once every 180 days. Physicians remain liable for "
        "decisions to use telemedicine rather than in-person care, and services must be provided "
        "by Brazil-based professionals registered with the regional council in the relevant state "
        "(CFM, 2022; Lei 14,510/2022). These rules protect patients and clarify liability, but "
        "they also raise the operational cost of remote care and may deter providers in areas "
        "where in-person follow-up is difficult. The policy tension is real: the same rule that "
        "safeguards continuity can constrain access if the system cannot guarantee the in-person visit.",
        "body"))
    story.append(P(
        "India's scale depends on a large trained workforce. eSanjeevani had 230,235 practitioners "
        "on board by 31 December 2024, operating through 131,147 spokes, 16,849 hubs and 681 "
        "online OPDs (MoHFW, 2024b). The hub-and-spoke design allows specialists to support "
        "primary care facilities, but it requires supervision, referral protocols, quality "
        "assurance and continuing education. The published data do not report training completion, "
        "competency assessment, clinician satisfaction or attrition. Those are the provider-side "
        "variables that predict whether the platform will be used at full capacity.", "body"))
    story.append(P(
        "Indonesia's regulatory sandbox is a provider-governance intervention: it tested 14 digital "
        "health platforms, recommended six conditionally, required corrections from six and "
        "assigned supervision status to the rest (Kemenkes RI, 2023). This is relevant to providers "
        "because it establishes a pathway for legal and operational clarity, but it says little "
        "about clinical training or workload. The broader lesson is that provider adoption depends "
        "on a bundle: training, compensation, tools, liability clarity, peer support and a credible "
        "escalation pathway. Any single element is insufficient.", "body"))
    story.append(caption("Table 6. Provider adoption enablers, barriers and design implications"))
    rows = [
        ["Factor", "Enabler", "Barrier", "Evidence / design implication"],
        ["Training and competency", "Cascaded training, accreditation, simulation, peer support", "One-off training; no refresher; no competency assessment", "REaCH trained 115 (Nigeria) and 136 (Tanzania) health workers; accreditation in three countries (Fayehun et al., 2026)."],
        ["Time and workload", "Scheduled slots, team-based tasks, documentation templates", "Off-duty calls, documentation outside work, competing duties", "Health workers reported reduced stress but off-duty calls were burdensome (Fayehun et al., 2026)."],
        ["Airtime and connectivity", "Facility data allowance, reimbursed airtime, store-and-forward options", "Workers pay out of pocket; patients lack data", "Airtime provision was identified as critical; no country provided it (Fayehun et al., 2026)."],
        ["Scope of practice and liability", "Clear regulations, professional registration, defined escalation", "Unclear liability; remote care outside scope; fear of litigation", "CFM rules require in-person follow-up every 180 days for chronic conditions (CFM, 2022)."],
        ["Reimbursement", "Payment for remote consultations, capitation or blended models", "No payment; unpaid extra work; fee schedule mismatch", "OECD (2023c) identifies payment design as a post-pandemic implementation gap."],
        ["Supervision and referral", "Specialist hubs, warm handover, quality review", "Referral loops not closed; no feedback to primary care", "India's hub-and-spoke scale (MoHFW, 2024b); loop closure rarely reported."],
        ["Workforce supply", "Task-shifting, community health workers, retention incentives", "Shortage, attrition, unequal distribution", "WHO (2019) emphasises health-system context; most evaluations do not report workforce supply."],
        ["Data and documentation", "Standardised templates, integrated records, audit", "Fragmented systems, duplicate registration", "HITAP (2023) documents fragmentation in Indonesia; WHO (2021) calls for interoperability."],
    ]
    story.append(tbl(rows, [3.1 * cm, 4.1 * cm, 4.2 * cm, 5.5 * cm], font=7.0))
    story.append(source(
        "Source: author's synthesis of Fayehun et al. (2026), Sturt et al. (2023), CFM (2022), "
        "Lei 14,510/2022, MoHFW (2024b), WHO (2019, 2021), OECD (2023c), HITAP (2023)."))
    story.append(PageBreak())


def utilisation(story):
    story.append(P("8. Patient utilisation and retention", "h1"))
    story.append(P(
        "Utilisation is usually measured as the number of consultations, the number of users or "
        "the share of a population that used a service. Each metric answers a different question. "
        "Consultation counts can rise because demand rose, because the platform was promoted, "
        "because a one-off campaign drove use, or because the same patient consulted repeatedly. "
        "Registered users can exceed active users. Unique patients cannot be inferred from "
        "consultation counts without an identifier. Retention requires a denominator and a time "
        "window: of the patients who began using a service in a given period, how many were still "
        "using it 6, 12 or 24 months later? Most telemedicine evaluations do not report this, "
        "which makes it difficult to distinguish a durable service from a launch spike.", "body"))
    story.append(P(
        "The best available retention evidence in this review comes from a high-income veteran "
        "cohort, and it is included as a comparator rather than as evidence about middle-income "
        "countries. Among 1,383,070 high-risk patients in the US Veterans Health Administration, "
        "92.7% became regular telehealth users between March 2020 and March 2021; in the following "
        "year, 83.4% of high-risk patients remained regular users, but only 38.2% of those newly "
        "engaged in 2020 were retained. For video and secure messaging, 81.7% of newly engaged "
        "patients were retained in year two (Schuttner et al., 2024). The pattern is instructive: "
        "continuing users stabilise, while new users churn. A programme that counts all users "
        "will look healthier than a programme that tracks new-user survival.", "body"))
    story.append(Image(FIG3, width=15.0 * cm, height=6.25 * cm))
    story.append(source(
        "Figure 3. Telehealth initiation and retention among high-risk US Veterans Health "
        "Administration patients, 2019-2022. Source: Schuttner et al. (2024), JAMA Network Open "
        "7(7):e2424921. This is a high-income comparator; it is not a middle-income estimate and "
        "should not be generalised to Brazil, India, Kenya or Indonesia."))
    story.append(P(
        "Middle-income programme data are mostly counts. India's eSanjeevani completed 204,136,598 "
        "teleconsultations by 30 January 2024 and was serving around 400,000 patients per day; "
        "by 31 December 2024 it had served more than 330 million patients through 131,147 spoke "
        "facilities, 16,849 hubs and 681 online OPDs (MoHFW, 2024a, 2024b; Lok Sabha, 2024). "
        "Tele-MANAS handled more than 14.7 lakh calls in its first two years and 32.84 lakh calls "
        "by 2 February 2026, with 53 cells in 36 states and union territories (PIB, 2024, 2026). "
        "These are impressive scale figures, but they are administrative counts. They do not tell "
        "us how many unique individuals used the service, how many returned after a gap, how many "
        "were referred to in-person care, or how many dropped out after one contact.", "body"))
    story.append(P(
        "Brazil's TNMG reports operational volumes rather than patient-level retention: more than "
        "11.9 million ECGs interpreted between June 2006 and October 2025, over 43,000 telespirometry "
        "tests from December 2021 to October 2025, and a tele-acute myocardial infarction programme "
        "scaled to 450 prehospital ambulances in 2024 (Marcolino et al., 2026). These volumes "
        "demonstrate integration into routine care, but they also show the limitation of service-level "
        "metrics: an ECG count includes repeat tests, emergency pathways and laboratory workflows. "
        "The report does not convert them into unique patients or outcomes.", "body"))
    story.append(P(
        "Indonesia's industry data are the largest single-country consultation count in the review: "
        "more than 17.9 million telemedicine consultation activities from 19 telemedicine companies "
        "in 2022, according to the Indonesian Telemedicine Alliance (Atensi), as reported by Antara "
        "News (2023). This is an industry estimate, not a government census, and it may include "
        "repeat consultations, multiple modalities and providers outside the regulatory sandbox. "
        "It is useful for showing scale and private-sector participation, but it cannot support "
        "claims about clinical quality or retention. Kenya's sources describe policy, device "
        "deployment and readiness rather than national telemedicine volumes; the absence of a "
        "published volume is itself a finding, because it limits accountability and planning.",
        "body"))
    story.append(P(
        "Utilisation patterns also differ by purpose. Provider-to-provider consultation is often "
        "high-volume and low-cost per patient, while patient-to-provider consultation is more "
        "direct but more expensive in clinician time. Tele-ECG and tele-epidemiology are "
        "pathway services that depend on a laboratory or ambulance chain; tele-mental health is "
        "frequently anonymous, repeat-based and text or telephone-led. A single \"telehealth "
        "utilisation rate\" would conflate these models. The report therefore treats service type "
        "as a stratifier in the synthesis and does not compare raw counts across countries.",
        "body"))
    story.append(caption("Table 7. Utilisation and retention evidence across the four cases and comparator studies"))
    rows = [
        ["Programme / study", "Setting", "Scale or metric reported", "Retention / equity note", "Evidence type"],
        ["eSanjeevani (India)", "National public service; hub-and-spoke", "204,136,598 consultations to 30 Jan 2024; >330m patients to 31 Dec 2024; 131,147 spokes, 16,849 hubs, 681 OPDs; ~400,000 patients/day in 2024", "No new-user retention denominator; state variation not resolved", "Administrative statistics; parliamentary answer"],
        ["Tele-MANAS (India)", "National tele-mental health", "14.7 lakh calls in first two years (Oct 2024); 32.84 lakh calls by 2 Feb 2026; 53 cells in 36 states/UTs; 20 languages", "No retention by cell or language; call counts may include repeat contacts", "Government reporting; PIB"],
        ["TNMG (Brazil)", "Regional public telehealth network, 1,374 municipalities, 14 states", "11.9m ECGs (Jun 2006-Oct 2025); 43,000+ spirometry (Dec 2021-Oct 2025); tele-AMI scaled to 450 ambulances in 2024", "Operational volumes; no unique-patient retention; retrospective", "Retrospective operational analysis"],
        ["Indonesian telemedicine industry", "Private and public providers, 2022", "17.9m consultation activities from 19 companies (Atensi estimate)", "Industry estimate; may include repeats and multiple modalities; no retention", "Industry report via news"],
        ["REaCH (Nigeria/Tanzania)", "35 Nigeria and 21 Tanzania primary care facilities", "115 and 136 health workers trained; 82 interviews; remote consulting for long-term conditions", "Training and implementation, not patient retention; no country provided airtime", "Process evaluation with trials"],
        ["US veterans comparator", "US Veterans Health Administration, high-risk patients", "1,383,070 patients; 92.7% became regular users; 83.4% continued; 38.2% new-user retention; 81.7% video/messaging retention", "High-income comparator; not generalisable to middle-income settings", "Retrospective cohort"],
        ["Digital mental health meta-analysis", "LMICs, 80 studies", "12,070 participants; pooled SMD -0.61 (depression) and -0.73 (anxiety)", "Effect sizes, not retention; high heterogeneity likely", "Systematic review and meta-analysis"],
    ]
    story.append(tbl(rows, [3.0 * cm, 3.2 * cm, 4.6 * cm, 3.8 * cm, 2.8 * cm], font=6.8))
    story.append(source(
        "Source: author's synthesis of MoHFW (2024a, 2024b), Lok Sabha (2024), PIB (2024, 2026), "
        "Marcolino et al. (2026), Antara News (2023), Fayehun et al. (2026), Schuttner et al. (2024) "
        "and Kim et al. (2023)."))
    story.append(P(
        "The synthesis suggests four patterns. First, scale is achievable when a national platform "
        "is integrated with existing facilities and workflows. Second, retention is weaker for new "
        "users than for continuing users, and few programmes measure it. Third, industry and "
        "platform counts can overstate unique reach because they count contacts, not people. "
        "Fourth, equity is rarely reported as a dimension of utilisation: sex, age, disability, "
        "rural residence and income are often absent from the denominator. A programme that "
        "achieves high average use may still leave the intended rural or low-income population "
        "under-served.", "body"))
    story.append(PageBreak())
