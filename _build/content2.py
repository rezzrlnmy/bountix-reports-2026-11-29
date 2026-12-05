# -*- coding: utf-8 -*-
"""Introduction, method and landscape sections."""
from framework import P, H1, H2, H3, bullets, caption, source, spacer, tbl
from reportlab.platypus import PageBreak, Spacer, KeepTogether
from reportlab.lib.units import cm


def introduction(story):
    story.append(P("1. Introduction and purpose", "h1"))
    story.append(P(
        "Telemedicine is the remote delivery of health services using information and communication "
        "technologies. The World Health Organization's 2010 survey of the second global eHealth "
        "survey described the field as encompassing teleradiology, teledermatology, telepathology "
        "and telepsychology, and found that 114 countries (59% of Member States, covering 81% of "
        "the world's population) completed the telemedicine module; teleradiology was the most "
        "common service, with just over 60% of responding countries offering some form of it and "
        "more than 30% operating an established service (World Health Organization [WHO], 2010). "
        "Two decades later, telemedicine is a policy category, a procurement line and a clinical "
        "modality in many middle-income systems, but the evidence that it narrows health gaps "
        "remains uneven.", "body"))
    story.append(P(
        "The case for telemedicine is strongest where geography is the binding constraint. Rural "
        "residents may face long travel times, scarce specialists, seasonal roads and waiting "
        "queues; a remote consultation can substitute for a visit when the clinical question is "
        "appropriate. The case against is equally clear: a video link is not a physical examination, "
        "a prescription is not a laboratory result, and a consultation is not continuity of care "
        "unless the system connects it to follow-up. WHO's 2019 guideline on digital interventions "
        "for health system strengthening is explicit that digital tools should complement, not "
        "replace, functioning health systems, and it lists client-to-provider and provider-to-provider "
        "telemedicine among the interventions to be implemented with attention to benefits, harms, "
        "acceptability, feasibility, resource use and equity (WHO, 2019).", "body"))
    story.append(P(
        "Middle-income economies are a useful test case because they sit between two well-studied "
        "poles. They have often leapfrogged fixed-line infrastructure and built mobile-first systems, "
        "but they do not have the dense specialist capacity, reimbursement maturity or administrative "
        "data infrastructure of high-income systems. The World Bank's World Development Report 2016 "
        "documented the resulting pattern: in 2014, 31% of the population in developing countries "
        "used the internet, against 80% in high-income countries; only about 15% of people could "
        "afford broadband; and mobile penetration reached 73% in sub-Saharan Africa against 98% in "
        "high-income countries (World Bank, 2016). Those figures are now dated, but the underlying "
        "asymmetry persists. ITU's 2024 edition reports that 5.5 billion people were online in 2024 "
        "(68% of the world population), while 2.6 billion remained offline; internet use was 93% in "
        "high-income countries and 27% in low-income countries, and only 35% in least developed "
        "countries and 39% in landlocked developing countries (International Telecommunication Union "
        "[ITU], 2024).", "body"))
    story.append(P(
        "This report asks four questions. First, what infrastructure prerequisites - broadband "
        "availability, device penetration, electricity, interoperability and referral connectivity - "
        "are documented as prerequisites for telemedicine in middle-income settings? Second, how do "
        "provider adoption incentives and training requirements shape use? Third, what do we know "
        "about patient utilisation patterns and retention, including who drops out? Fourth, where "
        "data exist, what is reported about care-seeking behaviour, waiting times and clinical "
        "outcomes, and how confident can a reader be in those claims?", "body"))
    story.append(P(
        "The report is organised around four access-barrier categories required by the brief: "
        "infrastructure, affordability, digital literacy and cultural trust. Provider adoption and "
        "patient utilisation are treated as cross-cutting implementation conditions because they "
        "mediate whether a barrier becomes a service gap. Clinical outcomes are examined only where "
        "a source reports a measured effect, and every such claim carries the effect size and "
        "confidence interval available. The analysis uses four country vignettes - Brazil, India, "
        "Kenya and Indonesia - selected for data availability rather than convenience. Each "
        "vignette describes the policy architecture, the main service model, documented coverage "
        "and the main evidence gap. A cross-case matrix then compares the four systems without "
        "implying that they are interchangeable.", "body"))
    story.append(P(
        "The contribution is practical as well as descriptive. The report distinguishes between "
        "connectivity that exists and connectivity that is usable; between a platform that is "
        "launched and one that is retained; and between a service that is available and a service "
        "that reaches the people with the greatest need. It also identifies what the evidence base "
        "does not support, which is often more useful to a decision-maker than another aggregated "
        "optimistic estimate.", "body"))
    story.append(PageBreak())


def method(story):
    story.append(P("2. Evidence base, method and country selection", "h1"))
    story.append(P(
        "This is a structured narrative evidence synthesis, not a systematic review with dual "
        "independent screening or a meta-analysis. The aim is to map what is known across four "
        "middle-income systems, to compare implementation conditions and to be explicit about "
        "uncertainty. The method was designed for a report rather than a trial protocol, and its "
        "limits are stated in section 12.", "body"))
    story.append(P("2.1 Review question and scope", "h2"))
    story.append(P(
        "The review question was: in middle-income economies, what does published evidence show "
        "about the infrastructure, affordability, literacy, trust, provider and utilisation "
        "conditions associated with telemedicine, and what clinical or access outcomes are "
        "documented for rural and underserved populations? The scope covers remote consultation, "
        "telemonitoring, tele-ECG, tele-psychology and provider-to-provider consultation. It "
        "excludes general e-learning, wearable consumer devices and telemedicine limited to a "
        "single private app without any published evaluation. The time frame is 2010-2026, with "
        "earlier historical sources used only where they establish the pre-pandemic baseline or a "
        "long-running programme.", "body"))
    story.append(P("2.2 Sources and selection", "h2"))
    story.append(P(
        "Sources were identified through targeted searches of government publications, international "
        "organisations, peer-reviewed journals and reputable news agencies. The priority order was: "
        "(i) national health ministries, regulators and parliamentary answers; (ii) WHO, ITU, World "
        "Bank, OECD and GSMA reports; (iii) systematic reviews, meta-analyses and process evaluations "
        "in peer-reviewed journals; and (iv) reputable news reporting used only to corroborate a "
        "figure that appears in a primary or official document. Sources were excluded when they were "
        "vendor marketing, undated web pages, anonymous commentary, or claims that could not be tied "
        "to a named publisher and date. Every bibliography entry was checked for a retrievable title "
        "and publisher; no citation is included on the basis of memory alone.", "body"))
    story.append(P(
        "English was the working language. Official documents published in Portuguese, Indonesian "
        "or Kiswahili were used where an English summary, official translation or secondary report "
        "was available; the report does not claim to have exhaustively searched non-English "
        "literature. This is a material limitation because Brazil and Indonesia produce substantial "
        "national evidence in their own languages.", "body"))
    story.append(P("2.3 Appraisal", "h2"))
    story.append(P(
        "Studies were appraised on design, sampling, comparator, follow-up and reporting. Randomised "
        "trials and systematic reviews with pooled effect estimates were given priority for outcome "
        "claims. Process evaluations, retrospective operational data and programme statistics were "
        "treated as implementation evidence: they can establish that a service operated, who used "
        "it and what it cost, but they cannot establish causal impact without a credible comparison. "
        "Where a source reports a proportion without a denominator or confidence interval, the "
        "report says so. Where a source reports an effect, the report reproduces the metric, the "
        "estimate and the interval where provided. No author converted a qualitative finding into "
        "a quantitative one.", "body"))
    story.append(P(
        "The synthesis is thematic. Each of the four barrier categories is summarised, then "
        "cross-case patterns are compared. The case vignettes are descriptive and do not attempt "
        "a formal cost-effectiveness analysis or a difference-in-differences estimate. "
        "Effect sizes are reported as published; no new pooled estimates were calculated.", "body"))
    story.append(P("2.4 Country selection: data availability, not convenience", "h2"))
    story.append(P(
        "The brief requires at least four middle-income countries spanning Latin America, sub-Saharan "
        "Africa, Southeast Asia or South Asia. Country selection was driven by three criteria: "
        "(a) the existence of a national or subnational telemedicine programme with published "
        "coverage or evaluation data; (b) a documented regulatory or financing architecture that "
        "can be compared across systems; and (c) the availability of independent implementation "
        "research, preferably including a study conducted in more than one country. The four countries "
        "also satisfy the brief's regional requirement. They are not a random sample and should not "
        "be read as representative of all middle-income economies.", "body"))
    story.append(caption(
        "Table 1. Country selection and data availability, 2026"))
    rows = [
        ["Country / income group", "Why selected (data availability)", "Core evidence used", "What the data cannot show"],
        ["Brazil\nUpper-middle income",
         "TNMG has a 20-year public-system record with operational data, a national tele-ECG and tele-STEMI scale-up, and a statutory telehealth law and professional regulation.",
         "Marcolino et al. (2026); CFM Resolution 2,314/2022; Law 14,510/2022; Ministry of Health Portaria 1,348/2022.",
         "No randomised comparison; retrospective operational data; regional concentration in Minas Gerais; limited rural equity stratification."],
        ["India\nLower-middle income",
         "National telemedicine platforms with administrative statistics at scale, parliamentary disclosure, and a separate tele-mental health programme; large rural and low-literacy population.",
         "MoHFW (2024a, 2024b); Lok Sabha (2024); PIB (2024, 2026).",
         "Administrative counts without clinical outcomes; no published retention denominator; state-level variation not resolved."],
        ["Kenya\nLower-middle income",
         "Digital Health Act 2023 and agency strategic plan create a recent, documented reform trajectory; sub-Saharan African process evaluation includes Kenyan sites and seven-country readiness assessment.",
         "DHA (2025); Ministry of Health (Kenya) (2023); Fayehun et al. (2026).",
         "Most evidence is prospective design and readiness, not outcomes; device and connectivity data are national aggregates."],
        ["Indonesia\nUpper-middle income",
         "Large archipelago with a documented regulatory sandbox, JKN telemedicine pilot and industry consultation data; private and public providers coexist.",
         "Kemenkes RI (2023); HITAP (2023); Antara News (2023).",
         "Industry data are not independently verified; sandbox outcomes are regulatory, not clinical; island/regional gaps not quantified."],
    ]
    story.append(tbl(rows, [2.5 * cm, 4.6 * cm, 4.7 * cm, 4.6 * cm], font=6.9))
    story.append(source(
        "Source: author's synthesis of the documents listed in the middle and right columns; income-group "
        "classification follows the World Bank income classification. Data-availability judgments are the "
        "reviewer's, not the source's."))
    story.append(P(
        "This selection logic is a strength and a constraint. It produces cases where a reader can "
        "see the policy, the service and at least one evaluation. It also favours countries with "
        "published English-language data, which may under-count programmes that operate only in "
        "local languages. The report therefore treats the four cases as illustrations of distinct "
        "implementation pathways, not as a representative panel.", "body"))
    story.append(PageBreak())


def landscape(story):
    story.append(P("3. The middle-income telemedicine landscape", "h1"))
    story.append(P(
        "The global picture is one of rapid growth in connectivity and much slower convergence in "
        "use. ITU estimated 5.5 billion online people in 2024, 68% of the world population, up "
        "from 65% a year earlier; 2.6 billion people remained offline (ITU, 2024). The gap is "
        "structured by income, geography and gender. High-income countries reached 93% internet "
        "use, low-income countries 27%, least developed countries 35% and landlocked developing "
        "countries 39%. Mobile broadband coverage was reported at 96% of the global population, "
        "but coverage is not affordability: among low- and middle-income economies, only about half "
        "of the 131 economies assessed had met the Broadband Commission's affordability target for "
        "at least one of the two data baskets examined. The average monthly mobile broadband traffic "
        "per subscription was 16.2 GB in high-income countries against 2 GB in low-income economies, "
        "a difference that affects video consultation, imaging transfer and cloud-based record access "
        "(ITU, 2024).", "body"))
    story.append(P(
        "The World Bank's earlier survey established the same hierarchy in different units: 4 billion "
        "people without internet access, nearly 2 billion without a mobile phone, and almost half a "
        "billion outside areas with a mobile signal. Only around 15% of people could afford broadband; "
        "in developing countries, 31% used the internet in 2014 against 80% in high-income countries "
        "(World Bank, 2016). Those two decades of growth have not eliminated the within-country divide. "
        "World Bank data show internet use rising from 58.33% in Brazil in 2015 to 84.15% in 2023, "
        "from 22.06% in Indonesia to 69.21%, from 14.9% in India to 60.25%, and from 16.59% in Kenya "
        "to 32.07% (World Bank, 2024). The absolute gains are large; the distance between the top and "
        "the bottom of this set remains wide.", "body"))
    story.append(P(
        "Country infrastructure differs in ways that matter for telemedicine. Mobile subscriptions per "
        "100 inhabitants were 101.02 in Brazil, 125.24 in Indonesia, 80.56 in India and 120.61 in "
        "Kenya in 2023. Fixed broadband subscriptions, in contrast, were 47.34 million in Brazil, "
        "39.48 million in India, 13.54 million in Indonesia and 1.32 million in Kenya - 22.4, 2.7, "
        "4.8 and 2.4 per 100 people respectively (World Bank, 2024). A telemedicine service that "
        "depends on video, large imaging files or synchronous multi-specialist discussion therefore "
        "faces a very different constraint in rural Kenya than in urban Brazil. "
        "The report uses the four-country contrast to argue that \"broadband availability\" must be "
        "disaggregated into coverage, affordability, device capability and last-mile link quality.",
        "body"))
    story.append(P(
        "Policy has moved from pilot to institution. WHO's 2021 global strategy notes that more than "
        "120 Member States had developed eHealth strategies and policies, while also identifying "
        "resource, infrastructure, human-capacity and legacy-system constraints, especially in "
        "least-developed countries. The strategy treats digital health as a health-system intervention, "
        "not a standalone product, and calls for equity assessment so that deployment does not "
        "aggravate existing inequalities (WHO, 2021). OECD countries provide a contrasting picture of "
        "scale: before the pandemic, remote consultations via phone or video were fewer than 10% of "
        "all consultations in Australia, Finland, Lithuania, Norway and Slovenia, with an average of "
        "0.6 teleconsultations per patient per year; by 2021 the rate had more than doubled to 1.4 "
        "(OECD, 2023a). In 2022, 60% of individuals aged 16-74 across 32 OECD countries had used the "
        "internet to seek health information in the previous three months, up from 40% in 2012 "
        "(OECD, 2023b). These are high-income observations, but they establish the demand-side baseline "
        "that middle-income systems are now trying to replicate under weaker infrastructure conditions.",
        "body"))
    story.append(P(
        "The middle-income landscape is also defined by financing. OECD's review of the COVID-19 "
        "pandemic and the future of telemedicine identifies three implementation gaps: a significant "
        "gap in measurement and evaluation; payment mechanisms that may not incentivise cost-effective "
        "use; and fragmentation between in-person and remote care. At least six EU countries began "
        "covering teleconsultations through government or compulsory schemes - Belgium, Czechia, "
        "Estonia, Hungary, Latvia and Luxembourg - which shows that reimbursement is a policy choice, "
        "not a technological inevitability (OECD, 2023c). For middle-income systems with limited "
        "health budgets, the absence of a reimbursement pathway is often as decisive as the absence "
        "of a licence.", "body"))
    story.append(caption("Table 2. Connectivity and fixed-broadband indicators, four middle-income countries, 2015-2023"))
    rows = [
        ["Indicator (year)", "Brazil", "India", "Kenya", "Indonesia"],
        ["Population, 2023 (millions)", "211.1", "1,438.1", "55.3", "281.2"],
        ["Internet use, 2015 (%)", "58.33", "14.90", "16.59", "22.06"],
        ["Internet use, 2023 (%)", "84.15", "60.25", "32.07", "69.21"],
        ["Mobile subscriptions per 100, 2023", "101.02", "80.56", "120.61", "125.24"],
        ["Fixed broadband subscriptions, 2023 (millions)", "47.34", "39.48", "1.32", "13.54"],
        ["Fixed broadband per 100 people, 2023 (est.)", "22.4", "2.7", "2.4", "4.8"],
        ["Interpretation", "Highest fixed-broadband base; near-universal mobile subscriptions.", "Largest absolute fixed-broadband base; very low per-capita penetration.", "Lowest internet use; mobile penetration exceeds one per person.", "Large absolute and per-capita fixed base; mobile subscriptions exceed one per person."],
    ]
    story.append(tbl(rows, [5.0 * cm, 2.9 * cm, 2.9 * cm, 2.9 * cm, 2.9 * cm], font=7.4))
    story.append(source(
        "Source: World Bank, World Development Indicators, indicators IT.NET.USER.ZS, IT.CEL.SETS.P2, "
        "IT.NET.BBND and SP.POP.TOTL, 2015-2023 (accessed 4 December 2026). Per-capita fixed-broadband "
        "values are author calculations from subscription counts and 2023 population; they are estimates "
        "and use subscriptions as a proxy for households with access."))
    story.append(P(
        "The table shows why single-indicator claims about \"digital readiness\" are misleading. "
        "India and Indonesia have very different fixed-broadband bases relative to population; "
        "Kenya has the lowest internet use but mobile subscriptions exceeding one per person; "
        "Brazil has the highest fixed-broadband per-capita figure but also a large rural and "
        "low-income population. A policy that equates a mobile subscription with telemedicine "
        "readiness would overstate readiness in Kenya and Indonesia and understate the importance "
        "of last-mile quality in Brazil.", "body"))
    story.append(PageBreak())
