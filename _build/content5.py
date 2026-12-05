# -*- coding: utf-8 -*-
"""Clinical outcomes and case vignettes."""
from framework import P, H1, H2, H3, bullets, caption, source, spacer, tbl
from reportlab.platypus import PageBreak, Spacer, KeepTogether
from reportlab.lib.units import cm


def outcomes(story):
    story.append(P("9. Care-seeking, wait times and clinical outcomes", "h1"))
    story.append(P(
        "This section deals with the claims most likely to be over-read. Telemedicine can change "
        "whether, when and where people seek care; it can reduce waiting for a specialist opinion; "
        "and it can improve or worsen clinical outcomes depending on the service, the condition "
        "and the surrounding system. These are different outcomes with different evidence. "
        "Care-seeking is a behaviour: it may increase because of convenience, or it may delay "
        "care if patients treat a remote consultation as sufficient when an examination is needed. "
        "Waiting time is a process measure: it can be measured from request to consultation, from "
        "referral to specialist, or from test to result. Clinical outcome is a health result: "
        "mortality, blood pressure, HIV transmission, symptom score, adherence or quality of life. "
        "A service can improve one and worsen another. The report therefore keeps them separate.",
        "body"))
    story.append(P(
        "Care-seeking evidence is largely qualitative or descriptive. The REaCH evaluation found "
        "that patients sought advice, test results, prescriptions, referrals and emergency help "
        "through remote consulting, and that they trusted the service because it saved time; some "
        "received calls at inconvenient times (Fayehun et al., 2026). That is a care-seeking "
        "finding, but it is not a measure of whether care was appropriate or whether patients "
        "delayed needed in-person assessment. The TNMG report describes teleconsultations "
        "associated with the prevention of 80% of unnecessary referrals in earlier work, and "
        "later expanded to risk stratification, direct consultation and telemonitoring; the 80% "
        "figure is an operational claim from the programme's earlier literature, not a controlled "
        "estimate of avoided referrals (Marcolino et al., 2026).", "body"))
    story.append(P(
        "Waiting-time evidence is equally uneven. TNMG reports average response times of one minute "
        "for emergency ECG interpretation and 41 minutes for routine examinations (Marcolino et "
        "al., 2026). These are system response times, not patient-reported waiting times from "
        "symptom onset to care, and they do not include transport, appointment scheduling or "
        "clinical escalation. India's hub-and-spoke model implies a referral pathway, but the "
        "published statistics do not report how long patients wait for a hub consultation or a "
        "spoke appointment. Kenya's plan specifies backbone connectivity and telemedicine "
        "integration, not measured waits. The honest conclusion is that wait-time reductions are "
        "plausible and operationally reported in some settings, but there is insufficient "
        "standardised evidence in these four cases to support a quantitative claim.", "body"))
    story.append(P(
        "Clinical outcome evidence is strongest for chronic disease management and maternal "
        "childhealth, where randomised or pooled data exist. The hypertension meta-analysis is "
        "the most policy-relevant for middle-income systems: 22 randomised controlled trials from "
        "12 countries, 12,892 participants. Digital health interventions reduced systolic blood "
        "pressure by a mean difference of 4.43 mmHg (95% CI -6.19 to -2.67; I-squared 92%) and "
        "increased the odds of blood-pressure control by an odds ratio of 2.20 (95% CI 1.64 to "
        "2.94; I-squared 78%) compared with usual care. Subgroup estimates were -5.75 mmHg for "
        "short message service interventions (95% CI -7.77 to -3.73; I-squared 86%), +3.08 mmHg "
        "for mobile phone calls (95% CI -6.16 to 12.32; I-squared 87%) and -4.06 mmHg for smartphone "
        "apps (95% CI -6.56 to -1.55; I-squared 79%); the difference between subgroups was not "
        "statistically significant (p = 0.14). Only two included studies were from Africa, and "
        "12 of 22 trials were at low risk of bias, 3 had some concerns and 7 were at high risk "
        "(Boima et al., 2024). The confidence interval for the overall systolic effect excludes "
        "no effect, but the high heterogeneity means the average hides substantial variation.",
        "body"))
    story.append(P(
        "The maternal-child HIV evidence is narrower but important. A systematic review and "
        "meta-analysis of 17 studies and 9,118 participants found that telemedicine was associated "
        "with a 4% relative increase in early infant diagnosis at six weeks (RR 1.04; 95% CI 1.00 "
        "to 1.09), a 12% relative increase in exclusive breastfeeding (RR 1.12; 95% CI 1.01 to "
        "1.24) and a 34% relative increase in PMTCT retention (RR 1.34; 95% CI 1.16 to 1.55). "
        "It did not find a significant effect on infant prophylaxis, HIV transmission or "
        "antiretroviral adherence (Li et al., 2024). The retention result is the most policy-relevant: "
        "telemedicine may help keep mothers and infants engaged in care, but it did not demonstrably "
        "change transmission or prophylaxis in this synthesis.", "body"))
    story.append(P(
        "Digital mental health tools show moderate-to-high pooled effects. Across 80 studies and "
        "12,070 participants, depression scores changed by a standardised mean difference of -0.61 "
        "(95% CI -0.78 to -0.44; 67 comparisons) and anxiety scores by -0.73 (95% CI -0.93 to "
        "-0.53; 65 comparisons); the review included 96 studies in total (Kim et al., 2023). These "
        "are standardised mean differences, not raw symptom points, and they compare digital tools "
        "with controls in settings that vary widely in care quality. They support effectiveness "
        "for symptoms, not a claim about severe illness, emergency risk or long-term functioning.",
        "body"))
    story.append(P(
        "The Brazilian tele-STEMI experience provides a clinical signal but not a causal estimate. "
        "In-hospital mortality in the tele-acute myocardial infarction project was reported as "
        "falling from 17.2% to 11.6%, an absolute difference of 5.6 percentage points, and the "
        "programme scaled nationally in 2024 to 450 prehospital ambulances (Marcolino et al., "
        "2026). The study is a retrospective analysis of operational data; it does not report a "
        "concurrent control group, case-mix adjustment or confidence intervals. The decline is "
        "consistent with the expected effect of faster ECG interpretation and reperfusion, but "
        "it could also reflect changes in ambulance response, patient selection, treatment "
        "protocols or reporting. It should be described as an associated change, not a proven "
        "telemedicine effect.", "body"))
    story.append(P(
        "The diabetes and COVID-19 literatures reinforce the same pattern: telemedicine can be "
        "a viable substitute or complement for defined services, but the evidence is often "
        "limited to small or context-specific studies. The COVID-19 telemedicine review found "
        "that the three included studies reported effects comparable to face-to-face care, "
        "particularly in post-COVID rehabilitation, and were cost-effective, but cost data were "
        "limited (Okafor et al., 2025). This is consistent with the broader caution that "
        "efficacy under pandemic conditions does not automatically establish routine-service "
        "effectiveness, cost-effectiveness or equity.", "body"))
    story.append(caption("Table 8. Clinical and access outcome evidence, with effect sizes and limitations"))
    rows = [
        ["Study / population", "Design and sample", "Outcome", "Effect (95% CI) as reported", "Interpretation and caveat"],
        ["Boima et al. (2024), hypertension, LMICs", "SR/MA of 22 RCTs, 12 countries, n=12,892", "Systolic blood pressure; BP control", "SBP MD -4.43 mmHg (-6.19 to -2.67), I²=92%; BP control OR 2.20 (1.64-2.94), I²=78%; SMS -5.75 (-7.77 to -3.73); calls +3.08 (-6.16 to 12.32); apps -4.06 (-6.56 to -1.55)", "Modest average BP reduction; high heterogeneity; only 2 African trials; 7/22 high risk of bias."],
        ["Li et al. (2024), PMTCT for HIV, LMICs", "SR/MA of 17 studies, n=9,118", "Early infant diagnosis; exclusive breastfeeding; PMTCT retention; prophylaxis; transmission; ART adherence", "EID RR 1.04 (1.00-1.09); exclusive BF RR 1.12 (1.01-1.24); retention RR 1.34 (1.16-1.55); no significant effect on prophylaxis, transmission or adherence", "Retention benefit is clearest; transmission and adherence null; small effects for EID and BF."],
        ["Kim et al. (2023), depression/anxiety, LMICs", "SR/MA, 80 studies, n=12,070 (96 studies in review)", "Depression; anxiety symptoms", "Depression SMD -0.61 (-0.78 to -0.44), 67 comparisons; anxiety SMD -0.73 (-0.93 to -0.53), 65 comparisons", "Moderate pooled effects; standardised metrics; settings and controls vary; not a severity or emergency-care claim."],
        ["Marcolino et al. (2026), tele-STEMI, Brazil", "Retrospective operational analysis, 20-year network", "In-hospital mortality; ECG response; cost-benefit", "Mortality 17.2% to 11.6% (5.6 percentage point absolute change; no CI); ECG response 1 min emergency / 41 min routine; cost-benefit 2.24:1 to 1.14:1", "Associated change, not causal; no concurrent control or case-mix adjustment; operational metrics."],
        ["Chandak et al. (2025), adults 65+ in geriatric care", "Systematic review, 25 studies, 2013-2024", "Cost; satisfaction; follow-up; quality of life; usability", "Cost reductions up to 15% in some contexts; high or equivalent satisfaction; 80+ usability barriers", "Most studies from high-income settings; only three primary empirical studies; heterogeneous; not a general LMIC estimate."],
        ["Okafor et al. (2025), COVID-19, LMICs", "SR using Proctor's implementation framework, 3 studies", "Feasibility, adoption, cost-effectiveness, sustainability; post-COVID rehabilitation", "Comparable to face-to-face; cost-effective; limited cost data", "Small evidence base; pandemic context; vendor and setting heterogeneity."],
        ["Kruse et al. (2017), telehealth satisfaction", "SR/narrative analysis", "Patient satisfaction", "High satisfaction across modalities; no pooled effect size", "Satisfaction is not clinical effectiveness; study quality varied."],
        ["Schuttner et al. (2024), US high-risk veterans", "Retrospective cohort, n=1,383,070", "Telehealth initiation and retention", "92.7% became regular users; 83.4% continued; 38.2% new-user retention; 81.7% video/messaging retention", "High-income comparator; utilisation, not clinical outcome; not generalisable."],
    ]
    story.append(tbl(rows, [3.0 * cm, 3.2 * cm, 2.9 * cm, 4.5 * cm, 3.9 * cm], font=6.6))
    story.append(source(
        "Source: author's synthesis of Boima et al. (2024), Li et al. (2024), Kim et al. (2023), "
        "Marcolino et al. (2026), Chandak et al. (2025), Okafor et al. (2025), "
        "Kruse et al. (2017) and Schuttner et al. (2024). "
        "Effect sizes are reproduced as reported; no new pooling was performed."))
    story.append(P(
        "Three qualifications follow. First, statistical significance is not the same as clinical "
        "importance. A 4.43 mmHg reduction in systolic blood pressure is modest at the population "
        "level but can matter at scale, particularly for people near treatment thresholds; the "
        "confidence interval and heterogeneity should temper any claim of a large effect. Second, "
        "the comparison group matters. A digital intervention added to usual care is different "
        "from telemedicine replacing in-person care, and both are different from a standalone app. "
        "Third, the outcome must match the decision. Blood-pressure control is a surrogate for "
        "cardiovascular events; retention is a surrogate for engagement; satisfaction is not "
        "effectiveness. Reports that present a satisfaction score as proof of clinical value are "
        "making an inferential leap.", "body"))
    story.append(PageBreak())


def cases(story):
    story.append(P("10. Case vignettes: Brazil, India, Kenya and Indonesia", "h1"))
    story.append(P(
        "The four vignettes follow the same structure: policy architecture, service model, "
        "documented scale, equity findings and evidence gaps. They are not a ranked comparison. "
        "Each country has a different starting point, a different financing logic and a different "
        "type of published evidence. The purpose is to show how the same barrier categories "
        "manifest differently.", "body"))
    story.append(H2("10.1 Brazil: a long-running regional network"))
    story.append(P(
        "Brazil combines a federal telehealth law, professional regulation and a mature regional "
        "network. Law 14,510/2022 regulates telehealth across health professions, and CFM Resolution "
        "2,314/2022 defines telemedicine, permits multiple modalities, requires patient authorisation "
        "and mandates in-person follow-up at least once every 180 days for chronic diseases or "
        "long-term care. The Ministry of Health's Portaria 1,348/2022 operationalises Telessaúde "
        "within the unified health system. The National Supplementary Health Agency has treated "
        "distance-mediated services as a form of non-face-to-face service rather than a new "
        "procedure, supporting coverage under private plans (Lei 14,510/2022; CFM, 2022; "
        "Ministério da Saúde, 2022).", "body"))
    story.append(P(
        "The Telehealth Network of Minas Gerais is the emblematic service. Created to integrate "
        "primary and specialised care in a large, socio-economically diverse state, it developed "
        "in-house software, trained workforces, piloted projects and integrated them into routine "
        "care. Over two decades it reached 1,374 municipalities in 14 states, interpreted more "
        "than 11.9 million ECGs between June 2006 and October 2025, completed over 43,000 "
        "telespirometry tests from December 2021 to October 2025, and scaled a tele-acute "
        "myocardial infarction project to 450 prehospital ambulances in 2024. Its economic analysis "
        "reported a cost-benefit ratio of 2.24 to 1.14, and tele-STEMI in-hospital mortality was "
        "associated with a fall from 17.2% to 11.6% (Marcolino et al., 2026).", "body"))
    story.append(P(
        "The equity case is strong on geographic reach and weaker on measured outcomes. The network "
        "was designed for underserved areas and has reached many small municipalities, but the "
        "published evaluation does not stratify utilisation or mortality by rural/urban status, "
        "income, race or digital literacy. The report acknowledges persistent infrastructure "
        "limitations, digital-literacy gaps and regulatory barriers. The policy lesson is that "
        "a 20-year institutional commitment, in-house technical capacity and primary care "
        "integration can sustain a telemedicine network; the cautionary lesson is that scale and "
        "sustainability are not the same as demonstrated equity.", "body"))
    story.append(H2("10.2 India: national scale through hub-and-spoke and tele-mental health"))
    story.append(P(
        "India's eSanjeevani platform provides doctor-to-doctor and patient-to-doctor consultations "
        "through a hub-and-spoke model, with specialist hubs supporting Ayushman Aarogya Mandirs "
        "and a separate patient OPD module launched in April 2020. By 30 January 2024 the platform "
        "had completed 204,136,598 teleconsultations and operated in more than 135,759 Ayushman "
        "Aarogya Mandirs; by 31 December 2024 it had served more than 330 million patients through "
        "131,147 spokes, 16,849 hubs and 681 online OPDs, with 230,235 practitioners and service "
        "in 13 languages (MoHFW, 2024a, 2024b; Lok Sabha, 2024). The OPD module was free at home, "
        "and the platform is integrated with the National Health Mission's infrastructure support.",
        "body"))
    story.append(P(
        "Tele-MANAS illustrates a second model: national tele-mental health with a toll-free "
        "helpline, state cells and a mobile app. It was launched on 10 October 2022; by 13 October "
        "2024 it had served more than 14.7 lakh calls in two years, with 52 cells, 23 mentoring "
        "institutes and 5 regional coordinating centres, and it offered tele-counselling in 20 "
        "languages (PIB, 2024). By 2 February 2026 there were 53 cells in 36 states and union "
        "territories, 20 languages and more than 32.84 lakh calls (PIB, 2026). The scale is "
        "impressive, but the evidence is call volume and service reach, not clinical outcomes "
        "or retention by state.", "body"))
    story.append(P(
        "India's equity challenge is the gap between national scale and local usability. A rural "
        "patient may have access to a spoke facility, a language interface and a trained worker, "
        "but still face device, data, digital-literacy and privacy constraints. The state-level "
        "annexure to the parliamentary answer shows large variation in consultation volumes, "
        "which is consistent with differences in facility readiness, connectivity and demand. "
        "The policy lesson is that national platforms can achieve scale quickly when they plug "
        "into existing primary care infrastructure; the cautionary lesson is that scale metrics "
        "can mask persistent inequities and that outcome evaluation is lagging far behind rollout.",
        "body"))
    story.append(H2("10.3 Kenya: reform, devices and a readiness gap"))
    story.append(P(
        "Kenya's digital health reform is recent and institutional. The Digital Health Act 2023 "
        "established a legal and regulatory framework and led to the creation of a Digital Health "
        "Agency. The agency's 2025-2028 strategic plan prioritises a secure, integrated, "
        "citizen-centred ecosystem, electronic health records, telemedicine, device deployment, "
        "biometric identification and health financing. By August 2025, 15,000 digital devices "
        "had been distributed to public facilities against a target of 74,000, and the Ministry "
        "reported progress on the Taifa Care digital platform, community health promoter "
        "digitisation and supply-chain tracking (DHA, 2025; Ministry of Health [Kenya], 2025).",
        "body"))
    story.append(P(
        "The health sector plan 2023-2027 links level 4 and 5 facilities to referral hospitals "
        "through the National Optic Fibre Backbone Infrastructure and promotes a health information "
        "exchange, electronic records and telemedicine (Ministry of Health [Kenya], 2023). The "
        "sub-Saharan African process evidence is sober. In Nigeria and Tanzania, trained health "
        "workers delivered remote consulting for long-term conditions, but none of the seven "
        "assessment countries provided airtime, guidance or recording systems, and remote "
        "consulting was not yet in scope of practice; health systems were not yet fully prepared "
        "to sustain it (Fayehun et al., 2026). Kenya's plan is ambitious, but the implementation "
        "evidence from the region suggests that connectivity and devices are necessary conditions, "
        "not sufficient ones.", "body"))
    story.append(P(
        "The equity question for Kenya is whether the device and backbone investments reach "
        "peripheral facilities and the communities they serve, or whether they concentrate in "
        "county and referral hospitals. The published data are national aggregates; the report "
        "does not have facility-level distribution or utilisation data. The recommendation is "
        "therefore to instrument the rollout: report devices per facility, connectivity uptime, "
        "consultations by facility level, and referrals completed, before scaling further.",
        "body"))
    story.append(H2("10.4 Indonesia: private scale and public governance"))
    story.append(P(
        "Indonesia combines a large private telemedicine market with a public insurance system and "
        "a new regulatory sandbox. Presidential Regulation 82/2018 identified telemedicine as a "
        "priority, and JKN piloted telemedicine in Yogyakarta and Central Java from 1 April 2022 "
        "for a planned 20 months, with plans to integrate it into claims processing (HITAP, 2023). "
        "A 2022 industry count attributed 17.9 million telemedicine consultation activities to "
        "19 companies (Atensi, via Antara News, 2023). The Health Ministry's regulatory sandbox "
        "assessed 14 digital health platforms: six were conditionally recommended, six were "
        "required to make corrections, and the rest received supervision status (Kemenkes RI, 2023).",
        "body"))
    story.append(P(
        "The public-private split is the defining feature. Private platforms can scale quickly and "
        "invest in user experience, but they may serve urban, insured, smartphone-using populations "
        "first. Public payers and the ministry control benefit inclusion, data governance and "
        "equity, but they move more slowly and face fragmented systems: more than 400 health "
        "applications from central and local governments, with data integration still in progress "
        "(HITAP, 2023). The regulatory sandbox is a governance achievement, but it has not yet "
        "produced published clinical or equity outcomes. The case illustrates the risk that "
        "telemedicine expands as a private market while the rural, low-income population remains "
        "dependent on an under-resourced public channel.", "body"))
    story.append(PageBreak())
