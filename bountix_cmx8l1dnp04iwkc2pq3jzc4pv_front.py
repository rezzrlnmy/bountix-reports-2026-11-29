# -*- coding: utf-8 -*-
"""Front sections: executive summary, method, context, typology."""

from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, NextPageTemplate, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib import colors


def P(st, text, style="body"):
    return Paragraph(text, st[style])


def front(S):
    st = S
    story = []

    # ---------------- Contents page ----------------
    story.append(NextPageTemplate("Body"))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("Contents", st["h1"].clone("contentsTitle")))
    import json, os
    toc = TableOfContents()
    toc.levelStyles = [st["toc1"], st["toc2"]]
    toc.dotsMinLevel = 0
    if os.path.exists("/tmp/toc_pages.json"):
        pages = json.load(open("/tmp/toc_pages.json"))
        rows = []
        for title, pg in pages:
            rows.append([Paragraph(title, st["toc1"]), Paragraph(str(pg), st["toc1"])])
        t = Table(rows, colWidths=[6.1 * inch, 0.6 * inch])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#DDE3E8")),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        story.append(t)
    else:
        story.append(toc)
    story.append(Spacer(1, 0.25 * inch))
    story.append(PageBreak())

    # ---------------- 1. Executive summary ----------------
    story.append(Paragraph("1. Executive summary", st["h1"]))

    story.append(P(st, "Remote and gig work remove the informal supervision, routines and colleague relationships "
                       "that buffer distress. WHO estimates that 16% of working-age adults had a mental disorder in "
                       "2023; depression and anxiety cost about US$1 trillion a year and 12 billion working days "
                       "(WHO, 15 September 2026). More than half the workforce is informal, with little "
                       "health-and-safety regulation (WHO, 2026)."))

    story.append(P(st, "Isolation is real but conditional. Gallup's 2024 survey found 20% of employees lonely a lot "
                       "the previous day: 25% fully remote, 21% hybrid, 16% never remote. A 2024 Household Pulse "
                       "analysis of 87,317 respondents representing 33,233,325 employed adults found adjusted odds "
                       "ratios of 1.16 (3-4 remote days) and 1.09 (5 or more) for greater loneliness, and no "
                       "significant association at 1-2 days (He et al., 2025). These are cross-sectional "
                       "associations, not causal effects."))

    story.append(P(st, "Seven implemented models were catalogued: Japan's statutory stress checks; employer EAPs; a "
                       "union-brokered EAP for 220 Qingdao delivery riders; guided digital CBT for UK workers; "
                       "self-guided MoodGYM; work-focused digital CBT-I; and a Singapore gig-driver resilience "
                       "course. Four patterns matter. Reach, participation and completion are separate bottlenecks: "
                       "US EAP uptake is about 5.5% (SHRM 2019, cited in Long 2024), while 97.4% of Unmind trial "
                       "participants started and 66.3% finished (Taylor et al., 2023). Goal-specific programmes "
                       "show the strongest signals: guided iCBT g = -0.53 to -0.74, work-focused iCBT d = 1.00 "
                       "and 0.83 post and 0.74 at six months, CBT-I d = 0.97 and 0.86 (Asplund Persson et al., "
                       "2023; Behrendt et al., 2020; Taylor et al., 2023), whereas self-guided general content "
                       "did not beat information in 637 workers (Phillips et al., 2013). Eligibility binds gig "
                       "workers: 52 of 220 riders received counselling (23.6%, an estimate) (Sun, 2023). No model "
                       "shows durable population-level prevention; Japan's distress benefit was small (d = -0.14) "
                       "and required environment change (Kawakami et al., 2018). Support complements, and does not "
                       "replace, changes to scheduling, pay, algorithmic management and isolation."))

    # ---------------- 2. Scope and method ----------------
    story.append(Paragraph("2. Scope, method and evidence grading", st["h1"]))

    story.append(Paragraph("2.1 Scope and inclusion", st["h2"]))
    story.append(P(st, "The review covers implemented models for remote workers, hybrid workers with high remote "
                       "intensity, and gig or platform workers. Inclusion required a describable design, an "
                       "identified population and at least one public source on design, reach, engagement or "
                       "outcomes. Proposals, vendor marketing without data and generic awareness campaigns were "
                       "excluded. This is a structured review, not a systematic review: retrieval was purposive "
                       "and there was no dual independent screening."))

    story.append(Paragraph("2.2 Sources and evidence grading", st["h2"]))
    story.append(P(st, "Public sources were used: official statistics, peer-reviewed studies, government "
                       "evaluations and named programme reports, retrieved between November and December 2026. "
                       "Trade press or vendor material is identified as such and its limits stated. No paywalled "
                       "dataset, internal platform metric or credential was accessed. Figures are as published; "
                       "arithmetic I performed is labelled an estimate. Table 1 sets out the grading."))
    grad = Table(
        [[Paragraph("<b>Grade</b>", st["tch"]), Paragraph("<b>Design</b>", st["tch"]),
          Paragraph("<b>What it can support</b>", st["tch"])],
         [Paragraph("A", st["tc"]), Paragraph("Systematic review or meta-analysis of at least three controlled studies", st["tc"]),
          Paragraph("Average effect across studies, vulnerable to primary-study quality and heterogeneity", st["tc"])],
         [Paragraph("B", st["tc"]), Paragraph("Randomised controlled trial with a credible control", st["tc"]),
          Paragraph("Short- to medium-term causal signal in that sample and delivery mode", st["tc"])],
         [Paragraph("C", st["tc"]), Paragraph("Cohort, pre-post or pilot trial with weak control", st["tc"]),
          Paragraph("Plausible association or feasibility; cautious causal language", st["tc"])],
         [Paragraph("D", st["tc"]), Paragraph("Cross-sectional, administrative or programme-description data", st["tc"]),
          Paragraph("Reach, design or description only; no causal or comparative claim", st["tc"])]],
        colWidths=[0.5 * inch, 2.55 * inch, 4.01 * inch])
    grad.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#14213D")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F7F9")]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C9D2D9")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(grad)
    story.append(Paragraph("Grades are an appraisal aid, not a formal risk-of-bias tool such as Cochrane RoB 2, and "
                          "no second reviewer was used. A model can be strong for one outcome and weak for another.",
                          st["caption"]))

    story.append(Paragraph("2.3 Limitations of the method", st["h2"]))
    story.append(P(st, "This is a single-researcher, purposive, English-language review of grey literature from "
                       "2022 to 2026. Publication bias is likely and one trial has commercial authors. Selection "
                       "bias cannot be excluded."))

    # ---------------- 3. The problem ----------------
    story.append(Paragraph("3. The problem: three work arrangements, three access logics", st["h1"]))

    story.append(Paragraph("3.1 Prevalence, cost and the informal economy", st["h2"]))
    story.append(P(st, "WHO's 2026 fact sheet estimates that 16% of working-age adults had a mental disorder in 2023 "
                       "and that depression and anxiety cost about US$1 trillion a year in lost productivity, equal "
                       "to 12 billion working days lost annually (WHO, 2026); WHO and the International Labour "
                       "Organization made the same estimate in 2022 (WHO/ILO, 2022). Because more than half of "
                       "workers are in the informal economy and often lack health-and-safety regulation, those with "
                       "the least formal protection may carry a disproportionate share of risk (WHO, 2026)."))

    story.append(Paragraph("3.2 Remote work and loneliness: real but conditional", st["h2"]))
    story.append(P(st, "Gallup's 2024 survey found 20% of employees lonely a lot the previous day, with a gradient "
                       "by work location: 25% fully remote, 21% hybrid and 16% never remote (Gallup, 2024). The US "
                       "Household Pulse analysis is more nuanced. Among 87,317 respondents representing 33,233,325 "
                       "employed adults, 3-4 remote days carried adjusted odds ratios of 1.16 for greater loneliness "
                       "and 5 or more days 1.09; 1-2 days was not significant (He et al., 2025). The measure was a "
                       "single item adapted from the UCLA Loneliness Scale, the design was cross-sectional, and the "
                       "analysis cannot separate remote work from the kinds of people who choose it. High remote "
                       "intensity is a risk marker, not a deterministic cause."))

    story.append(Paragraph("3.3 Gig work: autonomy on paper, pressure in practice", st["h2"]))
    story.append(P(st, "Sun (2023) reviews online labour platforms and reports that 20-30% of the working-age "
                       "population in Europe and the US performs temporary, flexible platform work, with about 84 "
                       "million platform workers in China in 2020. Fieldwork with 220 Qingdao riders found that "
                       "algorithmic management, compensation and belonging were linked to psychological tension. "
                       "A survey of 267 Gojek drivers in Jakarta found that social support and work-life balance "
                       "were positively associated with psychological wellbeing, workload negatively, and time "
                       "pressure significantly mediated the workload pathway (Pongsapan et al., 2026). These "
                       "observational studies identify mechanisms, not the effect of a support programme."))

    story.append(Paragraph("3.4 Why the standard workplace model does not transfer", st["h2"]))
    story.append(P(st, "EAPs and occupational health are financed through an employment relationship; gig workers "
                       "may be contractors with no referral, leave or stable income. Sun's (2023) platform used "
                       "the union and station as the access point, yet only 52 of 220 riders (23.6%, an estimate) "
                       "received counselling. Grab's Singapore programme offered education, not clinical care. "
                       "These designs widen access in principle but show no population-level change."))

    # ---------------- 4. Typology ----------------
    story.append(Paragraph("4. A design typology", st["h1"]))
    story.append(P(st, "The seven models fall into five design families. The useful distinctions are not brand or "
                       "modality but six operational features: who can enter (eligibility), who initiates (self-"
                       "referral, manager referral, union or platform outreach), how much human contact is included "
                       "(none, peer, coach, clinician), what is targeted (general distress, insomnia, work stress), "
                       "how long the course runs, and what is measured (symptoms, functioning, absence, turnover, "
                       "or nothing)."))
    story.append(P(st, "Family 1, statutory surveillance and environment, uses a legal mandate to collect data and "
                       "impose action; it reaches nearly everyone but treats few. Family 2, employer-funded clinical "
                       "navigation, offers short-term care and referral; it reaches those who disclose and navigate. "
                       "Family 3, platform-embedded care, puts access at the point of work through a union, station "
                       "or app; it can reach people outside HR but is usually small-scale and unevaluated. Family 4, "
                       "digital programmes, scales cheaply but depends on motivation, digital literacy and a specific "
                       "target. Family 5, community and education, builds knowledge and belonging; it is least likely "
                       "to change clinical status and most likely to change help-seeking."))
    story.append(P(st, "Evaluations often compare modalities rather than design features. A guided course and a "
                       "self-help course can both be called 'digital CBT' while differing in support dose, target "
                       "and follow-up. The catalog therefore records operational features first and outcome evidence "
                       "second."))
    return story