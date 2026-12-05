# -*- coding: utf-8 -*-
"""Infrastructure and affordability sections."""
from framework import P, H1, H2, H3, bullets, caption, source, spacer, tbl
from reportlab.platypus import PageBreak, Spacer, Image
from reportlab.lib.units import cm


def infrastructure(story):
    story.append(P("4. Infrastructure prerequisites: broadband, devices and referral pathways", "h1"))
    story.append(P(
        "Infrastructure is usually described as a single number: the percentage of households with "
        "internet or the share of the population covered by a mobile network. That framing is useful "
        "for advocacy and misleading for programme design. A telemedicine service needs a chain of "
        "conditions: a usable device, sufficient data, electricity that does not interrupt the "
        "consultation, a network path that can carry video or images without unacceptable latency, "
        "a workstation or private room at the facility, interoperable records, and a clinician who "
        "is trained and compensated for the encounter. Failure at any link can make the service "
        "unusable even when national coverage statistics look adequate.", "body"))
    story.append(P(
        "ITU's 2024 figures show the difference between coverage and use. Mobile broadband network "
        "coverage was reported at 96% of the global population, yet 2.6 billion people remained "
        "offline and only 27% of people in low-income countries used the internet (ITU, 2024). "
        "Coverage can coexist with exclusion where devices are shared, data are unaffordable, "
        "electricity is intermittent, or the available device cannot support the application. The "
        "same report found that 65 of about 131 low- and middle-income economies had met the Broadband "
        "Commission's affordability target for at least one of the two data baskets examined; the "
        "remainder were projected to miss the 2025 objective for entry-level broadband. This is "
        "not a marginal technical gap: it determines whether a telemedicine platform is a public "
        "service or a paid subscription.", "body"))
    story.append(P(
        "The four-country contrast in Table 2 shows three different infrastructure profiles. Brazil "
        "has the largest fixed-broadband base and 84.15% internet use in 2023, but it also has a "
        "vast territory, uneven last-mile quality and a large low-income population. India has the "
        "largest absolute fixed-broadband base (39.48 million subscriptions) but only 2.7 per 100 "
        "people, with 60.25% internet use; mobile subscriptions are 80.56 per 100. Kenya has the "
        "lowest internet use (32.07%) but mobile subscriptions of 120.61 per 100, indicating that "
        "mobile is the primary access route. Indonesia combines 69.21% internet use with 125.24 "
        "mobile subscriptions per 100 and 4.8 fixed-broadband subscriptions per 100 (World Bank, "
        "2024). Mobile-first access is the dominant pattern across the region (GSMA, 2024a, 2024b). A single \"readiness index\" would obscure these differences.", "body"))
    story.append(caption("Table 3. Infrastructure prerequisites, what the evidence shows, and country illustrations"))
    rows = [
        ["Prerequisite", "What the evidence indicates", "Country illustration", "Evidence quality / gap"],
        ["Network coverage and capacity", "Coverage is near-universal for mobile broadband in some reports, but use remains low; 2.6bn people were offline in 2024.", "Kenya: 120.61 mobile subscriptions per 100 but 32.07% internet use; India: 80.56 mobile but 2.7 fixed per 100.", "National statistics; little rural last-mile disaggregation."],
        ["Fixed broadband and video capacity", "Fixed subscriptions are a weak proxy for household access; 47.34m in Brazil, 39.48m in India, 13.54m in Indonesia, 1.32m in Kenya (2023).", "Brazil's base supports more imaging transfer; Kenya's fixed base is very small.", "Subscription counts, not household usage; no latency or data-capability data."],
        ["Devices and shared use", "Mobile phone ownership is high in some populations, but device sharing, screen size and input limitations affect video and text work.", "Indonesia and Kenya show mobile-first access; Brazil shows a mix of fixed and mobile.", "Ownership statistics rarely capture device capability or sharing."],
        ["Electricity and uptime", "Intermittent power interrupts synchronous consultations; intermittent connectivity favours store-and-forward models.", "All four settings have rural power and connectivity gaps; not quantified in the sources used here.", "Few programme evaluations report uptime or outage rates."],
        ["Interoperability and records", "WHO (2019) and WHO (2021) identify interoperability, standards and data governance as prerequisites; fragmentation limits continuity.", "Kenya's plan links facilities through a national backbone and health information exchange; Indonesia reports more than 400 health apps and fragmented data.", "Policy documents describe intent; independent audits of interoperability are scarce."],
        ["Referral and specialty connectivity", "Remote consultation is only useful if the result can trigger a referral, prescription or follow-up.", "India's hub-and-spoke model uses 16,849 hubs and 131,147 spoke facilities; Kenya links level 4/5 to level 6 facilities.", "Referral completion and loop closure are rarely reported."],
        ["Human support and language", "Clinician time, training, local-language interfaces and community assistance determine use more than bandwidth alone.", "TNMG uses in-house software and workforce training; eSanjeevani operates in 13 languages; Tele-MANAS in 20 languages.", "Training hours and language coverage are inconsistently reported."],
        ["Data cost and device cost", "Affordability is the binding constraint for many low- and middle-income households; only about half of assessed economies met one affordability target.", "Brazil's mandatory insurance coverage; India's free OPD module; Kenya's device distribution; Indonesia's JKN reimbursement.", "Household cost of data and devices is rarely measured in programme evaluations."],
    ]
    story.append(tbl(rows, [2.9 * cm, 5.0 * cm, 4.7 * cm, 3.9 * cm], font=6.9))
    story.append(source(
        "Source: author's synthesis of ITU (2024), World Bank (2016, 2024), WHO (2019, 2021), "
        "Marcolino et al. (2026), MoHFW (2024a), DHA (2025) and HITAP (2023). "
        "Country illustrations are drawn from the cited sources; they are not a full infrastructure audit."))
    story.append(P(
        "The Brazilian case illustrates how infrastructure and organisational design interact. "
        "TNMG developed in-house software, trained workforces, ran pilots and integrated the service "
        "into routine care rather than relying on a single vendor platform. Over two decades, its "
        "tele-ECG service reached 1,374 municipalities in 14 states and interpreted more than 11.9 "
        "million ECGs between June 2006 and October 2025, with average response times of one minute "
        "for emergencies and 41 minutes for routine examinations (Marcolino et al., 2026). Those "
        "times are operational metrics, not clinical outcomes, but they show what is possible when "
        "connectivity, equipment, workflow and accountability are designed together. The same report "
        "notes persistent infrastructure limitations, digital-literacy gaps and regulatory barriers "
        "as challenges, which is a useful corrective to a purely technological narrative.", "body"))
    story.append(P(
        "India's model is a hub-and-spoke public system. eSanjeevani uses specialist hubs to support "
        "Ayushman Aarogya Mandirs and other spoke facilities, with a separate patient-to-provider OPD "
        "module. By 31 December 2024 the platform had served more than 330 million patients through "
        "131,147 spoke facilities, 16,849 hubs and 681 online OPDs, with 230,235 practitioners "
        "on board (MoHFW, 2024b). The scale implies a substantial infrastructure and coordination "
        "burden: scheduling, identity, licensing, clinical escalation, records and language support. "
        "The published statistics do not report how many encounters failed to connect, how long "
        "patients waited for a callback, or what share of referrals completed. Those are the "
        "infrastructure-quality questions that matter most for equity.", "body"))
    story.append(P(
        "Kenya's 2023-2027 health sector plan links level 4 and 5 facilities to referral hospitals "
        "through the National Optic Fibre Backbone Infrastructure and promotes telemedicine, a health "
        "information exchange and electronic records (Ministry of Health [Kenya], 2023). The Digital "
        "Health Agency's 2025-2028 plan adds device distribution, a biometric identification system "
        "and a national digital health platform; by August 2025, 15,000 digital devices had been "
        "distributed to public facilities against a target of 74,000 (DHA, 2025). The device gap is "
        "the clearest infrastructure constraint in the Kenyan case: a telemedicine strategy that "
        "depends on facility workstations cannot reach its target until the remaining 59,000 devices "
        "are deployed, maintained and powered.", "body"))
    story.append(P(
        "Indonesia's landscape is more fragmented. A 2023 landscape review identified more than 400 "
        "health applications developed by central and local governments, plus a large private sector; "
        "telemedicine was selected in 2018 under Presidential Regulation 82/2018, and JKN piloted "
        "telemedicine in Yogyakarta and Central Java from 1 April 2022 for a planned 20 months "
        "(HITAP, 2023). The regulatory sandbox has since assessed 14 digital health platforms, with "
        "six conditionally recommended and six required corrections (Kemenkes RI, 2023). Fragmentation "
        "is not a technical detail: when patient records, schedules and payments sit in separate "
        "systems, remote consultation can become a repeat interview rather than continuous care.", "body"))
    story.append(P(
        "The evidence base under-measures infrastructure. Most programme evaluations report use "
        "and outcomes, not the network, device, power or interoperability conditions that enabled "
        "or prevented them. Few studies report latency, data volume per encounter, device "
        "capability, uptime, or the cost of data per consultation. This is a significant gap "
        "because infrastructure is the variable most amenable to public investment and the one "
        "most often assumed rather than measured. A credible evaluation of telemedicine equity "
        "should therefore report a connectivity and device profile for the catchment population, "
        "not only the number of successful consultations.", "body"))
    story.append(PageBreak())


def affordability(story):
    story.append(P("5. Affordability: cost, reimbursement and financial protection", "h1"))
    story.append(P(
        "Affordability has several layers. The direct price of a consultation may be low or free, "
        "but the household also pays for data, a device or handset credit, transport to a pickup "
        "point, time away from work, and sometimes an informal agent or facility fee. For the "
        "health system, affordability means whether public or private insurance pays for the "
        "service and at what rate. For providers, it means whether remote consultations are "
        "reimbursed at a rate that covers the clinician's time and the platform's costs. A service "
        "can be affordable for the provider and unaffordable for the patient, or vice versa; "
        "programme design must account for both.", "body"))
    story.append(P(
        "ITU's affordability data are stark. Compared with the average mobile broadband subscriber "
        "in a high-income economy, subscribers in a lower-middle-income economy pay about six times "
        "as much of their income for a representative basket, while subscribers in a low-income "
        "economy pay about 19 times as much. Only about half of low- and middle-income economies "
        "had met the Broadband Commission's affordability target for at least one of the two baskets "
        "examined (ITU, 2024). The World Bank's earlier estimate that only around 15% of people "
        "could afford broadband, and that 31% of people in developing countries used the internet "
        "in 2014 against 80% in high-income countries, points in the same direction (World Bank, "
        "2016). These figures are not telemedicine-specific, but they define the market within "
        "which telemedicine prices must compete.", "body"))
    story.append(P(
        "Public financing arrangements differ across the four cases. Brazil's telehealth law and "
        "the Federal Council of Medicine regulation treat telemedicine as a valid form of "
        "consultation, and the National Supplementary Health Agency has taken the position that "
        "distance-mediated services are not new procedures but a form of non-face-to-face service, "
        "which supports mandatory coverage under private plans (Lei 14,510/2022; CFM Resolution "
        "2,314/2022; Ministério da Saúde, 2022). The Ministry of Health's 2022 portaria regulates "
        "Telessaúde within the unified health system and requires in-person follow-up for chronic "
        "conditions at least once every 180 days under the professional regulation. India's "
        "eSanjeevani OPD module was launched in April 2020 to provide free online consultation "
        "at home, and the national platform is available in 13 languages (MoHFW, 2024a). "
        "Tele-MANAS provides free 24/7 telephone counselling and referral (PIB, 2024).", "body"))
    story.append(P(
        "Kenya's approach is still being institutionalised. The Digital Health Act 2023 provides "
        "the legal basis, and the agency's strategic plan emphasises device deployment, digital "
        "IDs and mobile money to enrol vulnerable populations in social health insurance (DHA, "
        "2025). The link between telemedicine and financial protection is therefore prospective: "
        "if remote consultations are not embedded in a benefit package, they may become a private "
        "service for households that can afford data and a smartphone, while the intended rural "
        "beneficiary faces a new set of costs. Indonesia's JKN telemedicine pilot and reimbursement "
        "reform point in the same direction: integration into the benefit package is the test of "
        "whether telemedicine is a public good or a market segment (HITAP, 2023).", "body"))
    story.append(caption("Table 4. Affordability barriers, mechanisms and country illustrations"))
    rows = [
        ["Barrier", "Mechanism", "Country illustration", "Evidence and gap"],
        ["Data cost", "Pay-per-use or bundled data; video and image transfer increase consumption.", "ITU: lower-middle-income subscribers pay about 6x and low-income about 19x the income share of high-income subscribers for a representative basket.", "National price data; little household-level telemedicine cost data."],
        ["Device cost and sharing", "Smartphone or computer purchase; shared devices reduce privacy and continuity.", "Kenya device distribution: 15,000 of a 74,000 target by August 2025; Indonesia and India have large private device markets.", "Distribution numbers; no data on use per device or household sharing."],
        ["Consultation price", "Free public service versus co-payment or private rate.", "India: eSanjeevani OPD free at home; Tele-MANAS free; Brazil: telehealth covered under insurance frameworks; Indonesia: JKN reimbursement still being integrated.", "Coverage rules are documented; actual household out-of-pocket spending is not."],
        ["Transport and time", "Travel, waiting and lost earnings may exceed the direct consultation fee.", "Rural referral systems in all four countries; the evidence does not isolate telemedicine's transport savings.", "Time-use and travel-cost studies are sparse."],
        ["Reimbursement and provider incentives", "Fee-for-service, capitation or global budgets determine whether clinicians offer remote care.", "Brazil's insurance coverage position; India's public platform; Indonesia's JKN pilot; Kenya's benefit-package design is prospective.", "Reimbursement rates and provider take-up are rarely reported."],
        ["Catastrophic spending", "Out-of-pocket payments can push households into financial hardship.", "No included study reports telemedicine-specific catastrophic expenditure.", "A major evidence gap; financial protection should be a standard outcome."],
        ["Cost-effectiveness", "Programme-specific cost-savings and cost-benefit ratios.", "TNMG cost-benefit ratio 2.24:1 to 1.14:1; Okafor et al. (2025) found COVID-19 telemedicine cost-effective in LMICs but with limited cost data.", "Heterogeneous methods, short horizons and vendor involvement limit generalisation."],
    ]
    story.append(tbl(rows, [3.0 * cm, 4.3 * cm, 4.9 * cm, 4.3 * cm], font=7.0))
    story.append(source(
        "Source: author's synthesis of ITU (2024), World Bank (2016), Lei 14,510/2022, CFM Resolution "
        "2,314/2022, Ministério da Saúde (2022), MoHFW (2024a), DHA (2025), HITAP (2023), "
        "Marcolino et al. (2026) and Okafor et al. (2025)."))
    story.append(P(
        "Cost-effectiveness evidence should be read with care. The TNMG economic analysis reported "
        "a cost-benefit ratio ranging from 2.24 to 1.14, which is favourable but method-dependent "
        "and based on operational data from a mature regional programme (Marcolino et al., 2026). "
        "Okafor et al. (2025) reviewed telemedicine for COVID-19 in low- and middle-income countries "
        "using Proctor's implementation-outcome framework and found that the three included studies "
        "reported effects comparable to face-to-face consultation, particularly in post-COVID "
        "rehabilitation, and were cost-effective; however, cost-assessment data were limited. "
        "Neither result supports a national claim that telemedicine is automatically cost-saving. "
        "The more defensible conclusion is that telemedicine can be cost-effective for defined "
        "services and populations when it substitutes for low-value travel or avoidable admissions, "
        "and can be costly when it adds a parallel channel without substituting for existing care.",
        "body"))
    story.append(P(
        "Financial protection is the equity dimension most often missing. A consultation that is "
        "free at the point of use but requires a paid smartphone, monthly data and a private room "
        "may be unaffordable for the household with the least disposable income. Conversely, a "
        "service that is free but inaccessible to people without electricity or transport to a "
        "connected facility may widen gaps. The evidence base would be stronger if every telemedicine "
        "evaluation reported: the user's income quintile or rural/urban location; the out-of-pocket "
        "cost of the consultation, data and device; the time cost; and any catastrophic expenditure. "
        "Only a minority of studies do so, which is one of the limitations set out in section 12.",
        "body"))
    story.append(PageBreak())
