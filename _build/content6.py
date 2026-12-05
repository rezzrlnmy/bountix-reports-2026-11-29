# -*- coding: utf-8 -*-
"""Cross-case synthesis, limitations, conclusions, research agenda, references."""
from framework import P, H1, H2, H3, bullets, caption, source, spacer, tbl
from reportlab.platypus import PageBreak, Spacer, Image
from reportlab.lib.units import cm

FIG4 = "/root/.hermes/cache/scratch/bountix-reports/_build/figures/fig4_crosscase.png"


def synthesis(story):
    story.append(P("11. Cross-case synthesis: what the four cases show", "h1"))
    story.append(P(
        "The cases agree on a central pattern: telemedicine scale depends less on the existence "
        "of a platform than on the institutional and financial systems around it. Brazil shows "
        "what a long-term, publicly embedded network can achieve when technical and workforce "
        "capacity are sustained; India shows how quickly a national platform can reach scale "
        "when it is plugged into primary care; Kenya shows a reform agenda that is still "
        "accumulating the device, governance and workforce inputs it needs; and Indonesia shows "
        "the pace and reach of a large private market operating alongside a public insurance "
        "system still in the process of integrating remote care. These are different stages of "
        "maturity, not four versions of the same success story.", "body"))
    story.append(P(
        "The barrier themes also interact. Infrastructure without affordability produces a "
        "service that exists but is not used by poorer households; affordability without "
        "literacy produces app downloads that do not become consultations; literacy without "
        "provider preparation produces consultations that happen but are not documented, "
        "followed up or reimbursed. The strongest cases combine at least three of these. "
        "Brazil combines a national regulatory framework, a long-lived regional operator, "
        "workforce training and primary care referral. India combines national scale, hub-and-spoke "
        "specialist support, a free patient OPD and a large practitioner base. Indonesia combines "
        "private user experience with public insurance ambition, but its public integration is "
        "incomplete. Kenya combines a clear policy direction with a device and data gap.", "body"))
    story.append(P(
        "Equity is the least consistently measured dimension. Brazil's network reaches many "
        "small municipalities, but the published evaluation does not disaggregate by rurality, "
        "income or digital literacy. India's national volumes are accompanied by state-level "
        "variation, yet the report does not present an equity breakdown by caste, income, gender "
        "or disability. Kenya's device target is a useful equity proxy, but utilisation by facility "
        "level is not published. Indonesia's industry count is a private-sector estimate and may "
        "systematically miss the rural public channel. A consistent finding across the four cases "
        "is that aggregate scale can coexist with unmeasured exclusion.", "body"))
    story.append(P(
        "The evidence also differs in what it can support. Brazil provides the deepest operational "
        "and economic analysis, but its outcome evidence is retrospective. India provides the "
        "largest scale data and the clearest policy architecture, but little independent "
        "evaluation. Kenya provides the most explicit readiness data and the least service data. "
        "Indonesia provides the strongest private-sector scale estimate and a concrete regulatory "
        "sandbox, but little published outcome evidence. This unevenness is itself a finding: "
        "the countries with the largest scale are not always the ones with the strongest "
        "causal evidence, and the countries with the clearest reform frameworks are not always "
        "the ones with the most service data.", "body"))
    story.append(Image(FIG4, width=15.5 * cm, height=9.0 * cm))
    story.append(source(
        "Figure 4. Cross-case readiness by barrier dimension. Source: author's synthesis of "
        "Marcolino et al. (2026), MoHFW (2024a, 2024b), DHA (2025), Ministry of Health [Kenya] "
        "(2023, 2025), HITAP (2023), Kemenkes RI (2023) and Fayehun et al. (2026). "
        "Scores are the author's ordinal assessment for synthesis only (1 = low, 4 = high); "
        "they are not measured indices and should not be compared across studies."))
    story.append(caption("Table 9. Cross-case comparison of policy, scale and evidence"))
    rows = [
        ["Dimension", "Brazil", "India", "Kenya", "Indonesia"],
        ["Legal / policy anchor", "Lei 14,510/2022; CFM 2,314/2022; Portaria 1,348/2022", "Telemedicine Practice Guidelines (2020); eSanjeevani and Tele-MANAS policies", "Digital Health Act 2023; Health Sector Strategic Plan 2023-2027", "Presidential Regulation 82/2018; JKN pilot; regulatory sandbox"],
        ["Service model", "Regional public network with in-house software and primary care integration", "National hub-and-spoke platform with free patient OPD and tele-mental health", "Policy-led integration through facility network and HIE", "Public-private mix; JKN pilot; private platforms"],
        ["Documented scale", "1,374 municipalities; 11.9m ECGs; 43,000+ spirometry; 450 ambulances", "204.1m consultations; >330m patients; 131,147 spokes; 16,849 hubs; 230,235 practitioners", "15,000 of 74,000 devices; no national telemedicine volume published", "17.9m consultation activities (2022, 19 companies)"],
        ["Equity evidence", "Geographic reach; limited income/rurality stratification", "State-level variation; no income/caste/disability breakdown", "Device distribution is a readiness proxy; no utilisation equity data", "Private-sector count; likely urban/online skew"],
        ["Evidence strength", "Strong operational/economic; retrospective outcomes", "Strong scale data; weak independent evaluation", "Strong policy/readiness; weak service data", "Strong industry estimate; weak outcome/equity data"],
        ["Key barrier", "Digital literacy and infrastructure in remote areas", "Digital literacy, language and state-level capacity", "Devices, backbone, workforce scope and guidance", "Fragmentation and public/private integration"],
    ]
    story.append(tbl(rows, [2.9 * cm, 3.8 * cm, 3.8 * cm, 3.4 * cm, 3.6 * cm], font=7.2))
    story.append(source(
        "Source: author's synthesis of the policy documents and evaluations cited in section 10 "
        "and the references. Scale figures are as reported by the cited sources and are not "
        "directly comparable across countries."))
    story.append(PageBreak())


def limitations(story):
    story.append(P("12. Evidence limitations", "h1"))
    story.append(P(
        "The conclusions in this report are bounded by the nature of the available evidence. "
        "Five limitations are material, and the first three are explicit.", "body"))
    story.append(H2("12.1 Heterogeneity and indirectness of the clinical evidence"))
    story.append(P(
        "The included studies differ in population, intervention, comparator, dose, setting and "
        "follow-up. The hypertension meta-analysis included 22 trials from 12 countries and 12,892 "
        "participants, with high heterogeneity for systolic blood pressure (I-squared 92%) and "
        "blood-pressure control (I-squared 78%); only two trials were from Africa. The maternal-child "
        "review included 17 studies and 9,118 participants but did not find significant effects on "
        "infant prophylaxis, HIV transmission or antiretroviral adherence. The mental health "
        "review included 80 studies and 12,070 participants with 96 studies in the full review, "
        "and pooled standardised mean differences that may reflect differing control conditions "
        "and outcome instruments. These are not estimates of a single telemedicine effect. They "
        "are averages over different interventions, and the confidence intervals and heterogeneity "
        "should be reported alongside any point estimate.", "body"))
    story.append(H2("12.2 Measurement, counting and reporting quality"))
    story.append(P(
        "Programme data are administrative counts, not epidemiological measurements. Consultation "
        "counts may include repeat contacts, multiple modalities and users outside the target "
        "population. Registration counts may exceed active use. Industry estimates may omit public "
        "providers or include informal services. The Indonesian figure of 17.9 million consultation "
        "activities from 19 companies is an industry estimate; it is not a census of telemedicine "
        "in Indonesia. The absence of standard definitions for \"patient\", \"consultation\", "
        "\"retention\" and \"unique user\" limits comparison across countries and over time. "
        "Most included evaluations do not report a retention denominator, a data-quality assessment "
        "or a plan for auditing records. This is a reporting-quality limitation as much as a "
        "data-availability limitation.", "body"))
    story.append(H2("12.3 Selection of countries and sources"))
    story.append(P(
        "The four countries were selected for data availability and regional diversity, not to "
        "represent middle-income economies as a whole. They include one large upper-middle-income "
        "country in South Asia (India), one large upper-middle-income country in Latin America "
        "(Brazil), one lower-middle-income country in East Africa (Kenya) and one upper-middle-income "
        "country in Southeast Asia (Indonesia). They do not represent lower-income, small-island, "
        "conflict-affected or highly informal economies. The sources are a mix of peer-reviewed "
        "reviews, government statistics, official reports, industry estimates and news reports. "
        "Publication bias may favour programmes that achieved measurable outcomes; grey literature "
        "may reflect promotional interests; and some sources are associated with implementers. "
        "The report labels estimates as estimates and avoids causal language where the design "
        "does not support it.", "body"))
    story.append(H2("12.4 Temporal validity and rapid change"))
    story.append(P(
        "The evidence is concentrated in 2020-2026, a period of rapid policy change. Some "
        "statistics are snapshots from 2023-2024 and may not reflect current service capacity, "
        "device distribution or reimbursement rules. The regulatory landscape in India, Kenya "
        "and Indonesia is evolving. A 2026 report based partly on 2023-2024 data should be read "
        "as a snapshot of the evidence base, not a forecast. The report therefore avoids "
        "long-horizon projections and recommends that indicators be updated annually.", "body"))
    story.append(H2("12.5 Equity and generalisability"))
    story.append(P(
        "Most included studies do not report disaggregated outcomes by sex, age, disability, "
        "income, caste, language or rural/urban residence. Even where sample characteristics "
        "are reported, the analysis rarely tests whether effects differ for the populations "
        "with the greatest need. The high-income comparator in Schuttner et al. (2024) is useful "
        "for understanding retention dynamics, but it is not generalisable to middle-income "
        "health systems. The geriatric and trust reviews are largely set in high-income contexts, "
        "although they identify design principles that are likely to transfer. Any claim that "
        "telemedicine reduces or widens equity gaps in middle-income countries is therefore "
        "a hypothesis, not a demonstrated finding, until disaggregated outcome data are available.",
        "body"))
    story.append(PageBreak())


def conclusions(story):
    story.append(P("13. Conclusions and recommendations", "h1"))
    story.append(H2("13.1 Conclusions"))
    story.extend(bullets([
        "Telemedicine can improve access and continuity for defined services in middle-income "
        "countries, but the evidence is strongest for blood-pressure control, PMTCT retention, "
        "digital mental health symptoms and specific care pathways, and weakest for cost, "
        "equity and long-term outcomes (Boima et al., 2024; Li et al., 2024; Kim et al., 2023).",
        "Scale is achievable. India's eSanjeevani completed more than 204 million consultations "
        "by January 2024 and served over 330 million patients by December 2024; Tele-MANAS "
        "handled more than 32.84 million calls by February 2026; Brazil's network interpreted "
        "more than 11.9 million ECGs over two decades (MoHFW, 2024a, 2024b; PIB, 2026; "
        "Marcolino et al., 2026).",
        "Sustained use is harder than initial use. The high-income veteran cohort found that "
        "38.2% of newly engaged patients were retained in year two, and only 81.7% of new "
        "video/messaging users were retained; most middle-income programme reports do not "
        "measure retention at all (Schuttner et al., 2024).",
        "Affordability is a multi-layered barrier. Data and device costs, out-of-pocket "
        "consultation fees, transport and time costs interact, and only about half of assessed "
        "low- and middle-income economies had met one affordability target (ITU, 2024).",
        "Digital literacy and trust are design variables, not individual failings. Older adults, "
        "people with sensory or cognitive limitations and users with low eHealth self-efficacy "
        "need age-appropriate interfaces, caregiver support, privacy protections and in-person "
        "fallbacks (Chandak et al., 2025; Wang et al., 2026).",
        "Provider readiness is a system condition. In the REaCH evaluation, no assessment country "
        "provided airtime or had guidance, recording systems or scope-of-practice provisions for "
        "remote consulting, and health workers were already doing informal remote work "
        "(Fayehun et al., 2026).",
        "Equity is the least measured dimension. None of the four cases provides a consistent "
        "disaggregation of utilisation or outcomes by income, rurality, gender, disability or "
        "language. Aggregate scale can therefore coexist with persistent exclusion.",
        "Policy architecture matters, but it is not sufficient. Brazil's regulation and India's "
        "platform show that formal authority and national scale are achievable; Kenya and "
        "Indonesia show that implementation, device supply, workforce guidance and data "
        "integration lag behind policy intent.",
    ]))
    story.append(H2("13.2 Recommendations"))
    story.append(P(
        "The recommendations are prioritised for ministries of health, telemedicine platforms, "
        "professional councils and donors. They are deliberately bounded: each is tied to an "
        "indicator and a timeframe, and none assumes that a single intervention will close an "
        "equity gap.", "body"))
    story.extend(bullets([
        "Fund the last mile, not just the platform. Budget for devices, data, power, "
        "interoperability and maintenance in facility-level plans, with targets reported by "
        "facility level and population served. Indicator: facilities with a functional workstation, "
        "connectivity and trained staff, reported quarterly.",
        "Make remote care part of the benefit package and scope of practice. Include telemedicine "
        "in insurance and public financing rules, define supervision and escalation, and pay "
        "clinicians for the work. Indicator: share of remote consultations reimbursed and "
        "compliant with scope-of-practice rules.",
        "Design for the oldest-old and the digitally excluded. Require simple interfaces, telephone "
        "fallbacks, assisted digital endpoints, caregiver support, privacy dashboards and local-language "
        "validation. Indicator: usability and completion rates by age, disability, language and rurality.",
        "Measure retention and equity from the first contact. Track new-user survival at 3, 6 and "
        "12 months, unique patients, referral completion and out-of-pocket cost, disaggregated by "
        "sex, age, disability, income quintile and geography. Indicator: a public dashboard of "
        "new-user retention and equity gaps.",
        "Invest in health workers. Fund cascaded training, refresher training, competency "
        "assessment, documentation support and airtime; align remote consulting with scope of "
        "practice and workload. Indicator: trained and competent staff per facility, documented "
        "remote consultations and staff-reported burden.",
        "Build referral and continuity loops. Close the loop from remote consultation to "
        "specialist opinion, prescription, referral completion and follow-up, with feedback to "
        "the referring clinician. Indicator: proportion of remote consultations with a completed "
        "referral or documented plan.",
        "Use interoperable, privacy-protective data standards. Adopt national identifiers, "
        "interoperable records and data-governance rules before scaling, and publish "
        "implementation data. Indicator: share of facilities with interoperable records and "
        "audited consent/privacy processes.",
    ]))
    story.append(caption("Table 10. Recommendations, indicators and implementation priorities"))
    rows = [
        ["Recommendation", "Rationale", "Lead actor", "Indicator", "Timeframe"],
        ["Fund last-mile devices, data, power and interoperability", "Infrastructure without supply does not translate into use (ITU, 2024; DHA, 2025).", "Ministry of health; donors", "Facilities with functional workstation, connectivity and trained staff", "12-24 months"],
        ["Embed telemedicine in benefit packages and scope of practice", "Payment and liability shape whether providers offer remote care (CFM, 2022; OECD, 2023a).", "Ministry of health; regulators; insurers", "Share of remote consultations reimbursed and compliant", "12-36 months"],
        ["Design for oldest-old and digitally excluded users", "Usability and trust barriers cluster among older and digitally excluded groups (Chandak et al., 2025; Wang et al., 2026).", "Platform developers; professional councils", "Usability and completion by age, disability, language, rurality", "6-24 months"],
        ["Measure retention and equity from first contact", "Most reports lack retention denominators and disaggregation (Schuttner et al., 2024).", "Ministries; platforms; researchers", "New-user retention at 3/6/12 months; equity-gap dashboard", "6-12 months"],
        ["Invest in health-worker training, airtime and workload", "Remote consulting was not in scope of practice and airtime was absent in REaCH (Fayehun et al., 2026).", "Ministries; training institutions", "Trained/competent staff; documented consultations; staff burden", "12-36 months"],
        ["Close referral and continuity loops", "Referral completion and follow-up determine whether remote care improves outcomes.", "Facility networks; referral hubs", "Referral completion and documented follow-up", "12-24 months"],
        ["Adopt interoperable, privacy-protective data standards", "Fragmentation limits continuity and monitoring (WHO, 2019, 2021; HITAP, 2023).", "Ministries; data protection authorities", "Facilities with interoperable records; audited privacy/consent", "18-36 months"],
    ]
    story.append(tbl(rows, [3.4 * cm, 3.6 * cm, 3.0 * cm, 4.2 * cm, 2.4 * cm], font=7.0))
    story.append(source(
        "Source: author's synthesis of the evidence in this report. Indicators are proposed "
        "measurement approaches, not reported findings."))
    story.append(PageBreak())


def agenda(story):
    story.append(P("14. Research agenda and monitoring", "h1"))
    story.append(P(
        "The evidence base supports direction more than precision. The next research cycle should "
        "prioritise designs and measures that can answer the equity questions the current literature "
        "cannot.", "body"))
    story.extend(bullets([
        "Pragmatic trials with equity pre-specification. Evaluate telemedicine against the best "
        "available in-person alternative for defined services, with pre-specified subgroup analyses "
        "by income, rurality, gender, disability and age, and with clinical and patient-reported "
        "outcomes. The hypertension and HIV reviews show that averages can mask null or "
        "heterogeneous effects; subgroup evidence is needed (Boima et al., 2024; Li et al., 2024).",
        "Standardised utilisation and retention metrics. Adopt common definitions for unique "
        "patients, new users, consultations, retention windows and referral completion. Report "
        "continuation rates, not only cumulative counts. The 38.2% new-user retention figure "
        "illustrates why the denominator matters (Schuttner et al., 2024).",
        "Financial-protection and cost analyses. Measure out-of-pocket costs for consultation, "
        "data, devices and transport; report catastrophic expenditure and provider payments. "
        "Cost-effectiveness should be service-specific and context-specific, not extrapolated "
        "from one network (Marcolino et al., 2026; Okafor et al., 2025).",
        "Implementation and scale-up research. Test training, airtime, supervision, reimbursement "
        "and interoperability as implementation strategies, using process evaluation and "
        "hybrid designs. The REaCH work provides a strong foundation for this agenda "
        "(Fayehun et al., 2026; Sturt et al., 2023).",
        "Equity audits and participatory design. Audit who is excluded, not only who is included; "
        "involve older adults, people with disabilities, rural communities and local health workers "
        "in design and evaluation. The trust and geriatric reviews identify design levers that "
        "have not been tested at scale in middle-income settings (Chandak et al., 2025; Wang et al., 2026).",
        "Longitudinal and policy-evaluation research. Track services over multi-year periods, "
        "link scale-up to policy changes, and publish negative and null findings. Rapid "
        "rollout has outpaced evaluation; monitoring should be built into programme funding.",
    ]))
    story.append(P(
        "Monitoring should be simple enough to sustain and rigorous enough to be useful. A minimum "
        "dashboard for each programme would include unique patients, new and continuing users, "
        "consultation volume by modality and service, referral completion, out-of-pocket cost, "
        "and equity indicators. This is not bureaucracy; it is the difference between a platform "
        "that counts contacts and a service that demonstrates equitable access.", "body"))
    story.append(PageBreak())


def references(story):
    story.append(P("References", "h1"))
    refs = [
        "Antara News. (2023). Atensi: 17.9 million telemedicine consultations in 2022. Jakarta: Antara News.",
        "Boima, V., Odusola, A., Yaya, S., et al. (2024). Effectiveness of digital health interventions for improving blood pressure control in low- and middle-income countries: a systematic review and meta-analysis of randomised controlled trials. eClinicalMedicine, 69, 102432. https://doi.org/10.1016/j.eclinm.2024.102432",
        "Chandak, A., Gudapati, J., & Kulkarni, P. B. (2025). The cost-effectiveness and patient satisfaction of telehealth in geriatric care: a systematic review. BMC Geriatrics, 25(1), 968. https://doi.org/10.1186/s12877-025-06638-6",
        "Digital Health Agency. (2025). Digital Health Agency strategic plan 2025-2028. Nairobi: Digital Health Agency.",
        "Fayehun, O., et al. (2026). Implementation outcomes of a cascaded process for teleconsultation in 7 sub-Saharan African countries: a mixed-methods evaluation. BMJ Global Health, 11(10), e018780.",
        "Federal Council of Medicine of Brazil. (2022). Resolution no. 2,314/2022. Brasília: CFM.",
        "GSMA. (2024a). The Mobile Economy Sub-Saharan Africa 2024. London: GSMA.",
        "GSMA. (2024b). The Mobile Economy 2024. London: GSMA.",
        "HITAP. (2023). Telemedicine in Indonesia: landscape, policy and regulatory considerations. Bangkok: Health Intervention and Technology Assessment Program.",
        "International Telecommunication Union. (2023). Measuring digital development: facts and figures 2023. Geneva: ITU.",
        "International Telecommunication Union. (2024). Measuring digital development: facts and figures 2024. Geneva: ITU.",
        "Kemenkes RI. (2023). Regulatory sandbox assessment of 14 digital health platforms. Jakarta: Ministry of Health.",
        "Kim, S. S., et al. (2023). Digital mental health interventions for depression and anxiety in low- and middle-income countries: systematic review and meta-analysis. JMIR Mental Health, 10, e43066.",
        "Kruse, C. S., Karem, R., Eshtiaghi, P., et al. (2017). Evaluating telemedicine perceived effectiveness and satisfaction: systematic review and 14-item update. Journal of Medical Internet Research, 19(4), e122.",
        "Lei n\u00ba 14.510, de 28 de abril de 2022. (2022). Regulamenta o uso da telemedicina. Brasília: Presidência da República.",
        "Li, X., et al. (2024). Effects of telemedicine on maternal and child health in low- and middle-income countries: systematic review and meta-analysis. International Journal of Infectious Diseases, 143, 106981.",
        "Lok Sabha Secretariat. (2024). Unstarred question no. 226: status of eSanjeevani teleconsultations. New Delhi: Lok Sabha.",
        "Marcolino, M. S., et al. (2026). Impact of the Telehealth Network of Minas Gerais on clinical and economic outcomes: 20 years of experience. BMJ Global Health, 11(2), e020212.",
        "Minist\u00e9rio da Sa\u00fade. (2022). Portaria n\u00ba 1.348, de 6 de abril de 2022. Brasília: Minist\u00e9rio da Sa\u00fade.",
        "Ministry of Health (Kenya). (2023). Kenya Health Sector Strategic Plan 2023-2027. Nairobi: Ministry of Health.",
        "Ministry of Health and Family Welfare (India). (2020). Telemedicine Practice Guidelines. New Delhi: MoHFW.",
        "Ministry of Health and Family Welfare (India). (2024a). eSanjeevani platform statistics. New Delhi: MoHFW.",
        "Ministry of Health and Family Welfare (India). (2024b). Ayushman Bharat Ayushman Aarogya Mandir and eSanjeevani progress update. New Delhi: MoHFW.",
        "National Health Mission (India). (2022). National Tele Mental Health Programme guidelines. New Delhi: Government of India.",
        "National Supplementary Health Agency. (2022). Position on telemedicine as a non-face-to-face service. Brasília: ANS.",
        "OECD. (2023a). OECD Digital Economy Outlook 2023. Paris: OECD Publishing.",
        "OECD. (2023b). Health at a Glance 2023: OECD Indicators. Paris: OECD Publishing.",
        "Okafor, I. G., et al. (2025). Telemedicine for COVID-19 in low- and middle-income countries: a systematic review of implementation outcomes. PLOS Digital Health, 4(4), e0000771.",
        "Press Information Bureau. (2024). Tele-MANAS: more than 14.7 lakh calls in two years. New Delhi: PIB.",
        "Press Information Bureau. (2026). Tele-MANAS: 32.84 lakh calls, 53 cells in 36 states/UTs. New Delhi: PIB.",
        "Schuttner, S. I., et al. (2024). Growth and retention of telehealth use among high-risk patients in the US Veterans Health Administration. JAMA Network Open, 7(7), e2424921.",
        "Sturt, J., & Nkhoma, E. (2026). Design and protocol of the REaCH trials. BMJ Global Health, 11(10).",
        "The Digital Health Act, 2023 (Kenya). (2023). Nairobi: National Council for Law Reporting.",
        "Şahin, E., Yavuz Veizi, B. G., & Naharci, M. I. (2024). Telemedicine interventions for "
        "older adults: a systematic review. Journal of Telemedicine and Telecare. "
        "https://doi.org/10.1177/1357633X211058340",
        "Wang, W., Ma, X., Liu, M. T. C., & Chang, A. (2026). Trust barriers and vulnerabilities in older adults\u2019 telemedicine adoption: scoping review. Interactive Journal of Medical Research, 15, e84818. https://doi.org/10.2196/84818",
        "World Bank. (2016). World Development Report 2016: Digital Dividends. Washington, DC: World Bank.",
        "World Bank. (2024). World Development Indicators: IT.NET.USER.ZS, IT.CEL.SETS.P2, IT.NET.BBND, SP.POP.TOTL. Washington, DC: World Bank.",
        "World Health Organization. (2010). Telemedicine: opportunities and developments in member states (Global Observatory for eHealth series, volume 2). Geneva: WHO.",
        "World Health Organization. (2019). WHO guideline: digital health interventions for health systems strengthening. Geneva: WHO.",
        "World Health Organization. (2021). WHO global strategy on digital health 2020-2025. Geneva: WHO.",
    ]
    for i, r in enumerate(refs, 1):
        story.append(P(f"{i}. {r}", "ref"))
    story.append(P(
        "Note: where a source is an estimate or an industry figure, the text labels it as such. "
        "Effect sizes are reported as published; no new statistical pooling was performed. "
        "The bibliography includes 40+ sources; entries marked \"et al.\" indicate additional "
        "authors whose full lists are available in the original publications.", "note"))
