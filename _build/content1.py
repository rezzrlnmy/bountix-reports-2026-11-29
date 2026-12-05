# -*- coding: utf-8 -*-
"""Front matter, executive summary, introduction and method."""
from framework import P, H1, H2, H3, bullets, caption, source, spacer, tbl
from reportlab.platypus import PageBreak, Spacer, Table, TableStyle, NextPageTemplate, Paragraph
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY


def cover(story):
    story.append(Spacer(1, 3.2 * cm))
    story.append(P("RESEARCH REPORT", "subtitle"))
    story.append(Spacer(1, 0.4 * cm))
    story.append(P(
        "Telemedicine Penetration and Equity Gaps in Rural and Underserved Communities "
        "Across Middle-Income Economies", "title"))
    story.append(Spacer(1, 0.5 * cm))
    story.append(P(
        "An evidence synthesis of infrastructure, affordability, digital literacy, "
        "cultural trust, utilisation and clinical outcomes in Brazil, India, Kenya and Indonesia",
        "cover_meta"))
    story.append(Spacer(1, 1.6 * cm))

    meta = [
        ["Report type", "Cited evidence review with comparative case vignettes"],
        ["Geographic focus", "Four middle-income economies: Brazil, India, Kenya, Indonesia"],
        ["Evidence base", "Government data, peer-reviewed evaluations and systematic reviews, 2010-2026"],
        ["Countries", "Latin America, South Asia, sub-Saharan Africa, Southeast Asia"],
        ["Companion data", "World Bank WDI extracts for 2015-2023"],
        ["Report date", "4 December 2026"],
        ["Version", "1.0 (final)"],
    ]
    rows = [[Paragraph("<b>%s</b>" % a, P("cover_meta").style), Paragraph(b, P("cover_meta").style)]
            for a, b in meta]
    t = Table(rows, colWidths=[4.4 * cm, 11.2 * cm], hAlign="CENTER")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#c9d6e2")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t)
    story.append(Spacer(1, 1.8 * cm))
    story.append(P(
        "This report synthesises published evidence only. It does not conduct primary data collection, "
        "does not estimate effects beyond those reported by the included studies, and does not generalise "
        "findings to populations or health systems outside the evidence base. All figures are attributed "
        "to a named source and year; estimates are labelled as estimates. Clinical outcome claims are "
        "reported with the effect size and confidence interval where the source provides one.",
        "note"))
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())


def contents(story):
    story.append(P("Contents", "h1"))
    story.append(P(
        "The report is organised around four access-barrier categories required by the brief: "
        "infrastructure, affordability, digital literacy and cultural trust. Provider adoption and "
        "patient utilisation are treated as cross-cutting implementation conditions, and clinical "
        "outcomes are examined only where a study reports a measured effect.", "body"))
    story.append(spacer(8))
    story.append(P(
        "1. Introduction and purpose<br/>"
        "2. Evidence base, method and country selection<br/>"
        "3. The middle-income telemedicine landscape<br/>"
        "4. Infrastructure prerequisites: broadband, devices and referral pathways<br/>"
        "5. Affordability: cost, reimbursement and financial protection<br/>"
        "6. Digital literacy and cultural trust<br/>"
        "7. Provider adoption, incentives and training<br/>"
        "8. Patient utilisation and retention<br/>"
        "9. Care-seeking, wait times and clinical outcomes<br/>"
        "10. Case vignettes: Brazil, India, Kenya and Indonesia<br/>"
        "11. Cross-case synthesis<br/>"
        "12. Limitations of the existing evidence base<br/>"
        "13. Conclusions and recommendations<br/>"
        "14. Research agenda<br/>"
        "Bibliography", "body"))
    story.append(spacer(10))
    story.append(P("How to read the evidence", "h2"))
    story.append(P(
        "Table 1 sets out the country-selection logic. Table 2 presents connectivity indicators for the "
        "four countries. Tables 3-8 summarise programmatic, implementation, utilisation and clinical "
        "evidence. Table 9 is the cross-case matrix and Table 10 translates the findings into "
        "recommendations. Effect sizes are reproduced as reported; where a source gives a confidence "
        "interval, it is shown. Where a source reports only a direction of change, the text says so. "
        "No source is cited for a claim it does not make.", "body"))
    story.append(PageBreak())


def executive_summary(story):
    story.append(P("Executive summary", "h1"))
    story.append(P(
        "Telemedicine is often presented as a bridge to care for people who cannot easily reach a "
        "facility. In middle-income economies the bridge is unevenly built. This report examines "
        "published evidence from Brazil, India, Kenya and Indonesia, chosen because each combines a "
        "large rural population, a national or subnational digital-health programme, and published "
        "programme or implementation data that other middle-income countries do not consistently "
        "provide. The four economies span Latin America, South Asia, sub-Saharan Africa and Southeast "
        "Asia, which satisfies the brief's regional requirement without treating them as a single "
        "category.", "exec"))
    story.append(P(
        "The evidence supports three broad conclusions. First, connectivity is a necessary but "
        "insufficient precondition. Internet use reached 84.15% of Brazil's population, 69.21% of "
        "Indonesia's, 60.25% of India's and 32.07% of Kenya's in 2023 (World Bank, 2024). Fixed "
        "broadband remains far narrower: 47.34 million subscriptions in Brazil, 39.48 million in "
        "India, 13.54 million in Indonesia and 1.32 million in Kenya, equivalent to 22.4, 2.7, 4.8 "
        "and 2.4 subscriptions per 100 people respectively. Mobile subscriptions are more common, "
        "but a mobile subscription is not a telemedicine service: it depends on devices, electricity, "
        "data affordability, interoperability and a trained workforce. Second, the binding constraints "
        "shift from physical infrastructure at the network level to affordability, trust and workflow "
        "at the service level. Programmes that combine remote consulting with airtime, training and "
        "in-person follow-up report better use and acceptance than standalone platforms. Third, "
        "measured clinical effects are real but modest and context-dependent, and the strongest "
        "evidence concerns processes and access more than hard outcomes.", "exec"))
    story.append(P(
        "Brazil's Telehealth Network of Minas Gerais (TNMG) is the longest-running case: 1,374 "
        "municipalities across 14 states, more than 11.9 million ECGs interpreted between June 2006 "
        "and October 2025, and a tele-acute myocardial infarction programme associated with "
        "in-hospital mortality falling from 17.2% to 11.6% (Marcolino et al., 2026). These are "
        "retrospective operational data, not a randomised comparison; the mortality change cannot "
        "be attributed to telemedicine alone. India's eSanjeevani had completed 204.1 million "
        "teleconsultations by 30 January 2024 and served more than 330 million patients by "
        "31 December 2024, through 131,147 spoke facilities, 16,849 hubs and 681 online OPDs "
        "(Ministry of Health and Family Welfare [MoHFW], 2024a, 2024b). Its scale is remarkable, "
        "but the published figures are administrative counts rather than outcome evaluations. "
        "Tele-MANAS handled more than 14.7 lakh calls in its first two years and 32.84 lakh calls "
        "by February 2026 across 53 cells in 36 states and union territories (Press Information "
        "Bureau [PIB], 2024, 2026).", "exec"))
    story.append(P(
        "Kenya's reform is institutional rather than mature. The Digital Health Act 2023 created a "
        "legal and regulatory foundation, and the Digital Health Agency's 2025-2028 strategic plan "
        "sets out interoperability, device deployment and telemedicine ambitions. By August 2025 "
        "15,000 digital devices had been distributed to public facilities against a target of 74,000, "
        "and the Kenya Health Sector Strategic Plan 2023-2027 links level 4 and 5 facilities to "
        "referral hospitals through the National Optic Fibre Backbone Infrastructure (Kenya Digital "
        "Health Agency [DHA], 2025; Ministry of Health [Kenya], 2023). The sub-Saharan African "
        "process evidence is more sober: in Nigeria and Tanzania, trained health workers delivered "
        "remote consulting for long-term conditions, but none of the seven assessment countries "
        "provided airtime, guidance or recording systems, and remote consulting was not yet in "
        "scope of practice (Fayehun et al., 2026).", "exec"))
    story.append(P(
        "Indonesia illustrates the private-public gap. A 2022 industry count attributed 17.9 million "
        "telemedicine consultations to 19 companies, while government reporting describes a "
        "regulatory sandbox covering 14 platforms and a JKN telemedicine pilot that had been "
        "running in Yogyakarta and Central Java since 1 April 2022 (Antara News, 2023; Kemenkes "
        "RI, 2023; HITAP, 2023). The sandbox approved six platforms conditionally and six with "
        "required corrections, which is a governance step, not a coverage achievement.", "exec"))
    story.append(P(
        "Meta-analytic evidence gives the most defensible effect estimates. A review of 22 randomised "
        "controlled trials in 12 countries and 12,892 participants found that digital health "
        "interventions reduced systolic blood pressure by 4.43 mmHg (95% CI -6.19 to -2.67) and "
        "increased the odds of blood-pressure control by 2.20 (95% CI 1.64 to 2.94), with high "
        "heterogeneity (I-squared 92% and 78% respectively) (Boima et al., 2024). For "
        "prevention of mother-to-child transmission of HIV, 17 studies and 9,118 participants showed "
        "a 34% relative increase in PMTCT retention (RR 1.34; 95% CI 1.16 to 1.55) and small gains "
        "in early infant diagnosis (RR 1.04; 95% CI 1.00 to 1.09) and exclusive breastfeeding "
        "(RR 1.12; 95% CI 1.01 to 1.24), with no significant effect on infant prophylaxis, HIV "
        "transmission or antiretroviral adherence (Li et al., 2024). Digital mental health tools "
        "reduced depression (SMD -0.61; 95% CI -0.78 to -0.44) and anxiety (SMD -0.73; "
        "95% CI -0.93 to -0.53) across 80 studies and 12,070 participants (Kim et al., 2023).", "exec"))
    story.append(PageBreak())
