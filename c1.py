# -*- coding: utf-8 -*-
"""Title page, executive summary, introduction, methodology, findings 3.1-3.4 (condensed)."""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors


def P(text, style):
    return Paragraph(text, style)


def build(styles):
    body = styles["body"]
    story = []

    # ---------------------------------------------------------------- title
    story.append(Spacer(1, 55))
    story.append(Paragraph("The Four-Day Week in 2026", styles["title"]))
    story.append(Paragraph(
        "Adoption trends and productivity outcomes across multinational corporations, "
        "2020&ndash;2026", styles["subtitle"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "A research report on formal four-day-week trials and permanent transitions, "
        "with an evidence appraisal, sector and regional comparison, and a one-page "
        "policy and strategy brief.", styles["lead"]))
    story.append(Spacer(1, 18))

    meta = [
        ["Prepared for", "Bountix publisher (commissioned research)"],
        ["Report type", "Research report with companion data files and one-page brief"],
        ["Publication date", "3 December 2026"],
        ["Scope window", "Trials and transitions documented 2020&ndash;2026; pre-2020 "
                          "programmes included only as foundational comparators"],
        ["Evidence base", "12 named sources: peer-reviewed studies, an academic national "
                          "evaluation, an industry trial summary, an EU agency review, "
                          "legal analysis and company results reported in the press"],
        ["Main limitation", "Self-reported outcomes dominate; no random assignment; "
                            "coverage skews toward white-collar, English-speaking, "
                            "high-income workplaces"],
    ]
    t = Table(meta, colWidths=[112, 440])
    t.setStyle(TableStyle([
        ("FONT", (0, 0), (0, -1), "Helvetica-Bold", 8.4),
        ("FONT", (1, 0), (1, -1), "Helvetica", 8.4),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#444444")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f2f2f2")),
    ]))
    story.append(t)
    story.append(Spacer(1, 18))
    story.append(PageBreak())

    # ------------------------------------------------ executive summary
    story.append(Paragraph("Executive summary", styles["h1"]))
    story.append(Paragraph(
        "Between 2022 and 2024, six cohorts of organisations in Australia, Canada, "
        "Ireland, New Zealand, the United Kingdom and the United States ran six-month "
        "trials delivering roughly 20% fewer hours at 100% of pay. The largest "
        "peer-reviewed evaluation covers 2,896 employees at 141 organisations and "
        "285 employees at 12 comparison companies (Fan et al., 2025). A national "
        "German evaluation covers 45 organisations (Backmann et al., 2024). These are "
        "the closest available benchmarks for the period.",
        body))
    story.append(Paragraph(
        "<b>Wellbeing effects are the most consistent finding.</b> In the multinational "
        "trial, burnout fell from 2.83 to 2.38 on a 1&ndash;5 scale (&minus;0.44; 95% CI "
        "&minus;0.47 to &minus;0.42; effect size 0.55). Job satisfaction rose from 7.07 "
        "to 7.59 on a 0&ndash;10 scale (+0.52), mental health from 2.93 to 3.32 (+0.39) "
        "and physical health from 3.01 to 3.29 (+0.28). Comparison employees showed no "
        "comparable movement. At 12 months hours remained below baseline and wellbeing "
        "outcomes remained significantly improved, with slight hedonic adaptation only "
        "for job satisfaction (Fan et al., 2025).",
        body))
    story.append(Paragraph(
        "<b>Productivity evidence is positive but indirect.</b> The multinational trial "
        "collected no revenue, output or service-level measure; its productivity "
        "statements are managerial self-reports. The German evaluation found revenue and "
        "profit statistically unchanged while hours fell by 3.95, which the authors read "
        "as evidence of at least some gain. The UK pilot reported average revenue up 1.4% "
        "and staff turnover down 57% against the prior year, but only 23 organisations "
        "supplied revenue data and the design was uncontrolled (4 Day Week Global et al., 2023). "
        "Output was therefore maintained in most trials, with some gains, while "
        "productivity benefits are weaker and less repeatable than wellbeing benefits.",
        body))
    story.append(Paragraph(
        "<b>Adoption is real but uneven.</b> In the UK pilot, 56 of 61 organisations "
        "intended to continue; one year later at least 54 (89%) still operated the policy "
        "and 31 (51%) had made it permanent (4 Day Week Global et al., 2023; Autonomy, 2024). "
        "In Germany, 73% of remaining organisations planned to continue or extend, 20% "
        "discontinued and 7% were undecided, while 83% of employees wanted to continue "
        "(Backmann et al., 2024). Professional services and knowledge-intensive roles "
        "dominate the evidence; manufacturing, healthcare and public-sector coverage is thinner.",
        body))
    story.append(Paragraph(
        "<b>Regulation varies sharply.</b> Belgium created a right to request a compressed "
        "four-day week in October 2022: a 38-hour week becomes four 9.5-hour days, a "
        "40-hour week requires a collective agreement, and the employer may refuse in "
        "writing within a month; agreements last up to six months and are renewable "
        "(Deloitte Legal, 2022). The Eurofound review finds that most EU and Norwegian "
        "initiatives from 2020 to early 2024 were pilots, agreements or company models, "
        "with sectoral limits and employer resistance as the main obstacles "
        "(Eurofound, 2026). Spain&rsquo;s proposed 40-to-37.5-hour reduction was blocked "
        "in September 2025; Italy&rsquo;s November 2024 public-sector agreement compressed "
        "hours without reducing them and was not joined by the two largest unions "
        "(Eurofound, 2025).",
        body))
    story.append(Paragraph(
        "<b>Implication.</b> The evidence supports sequenced, measured adoption: define the "
        "service model first, run a pilot with a credible comparison group, measure output "
        "and cost per unit, and treat wellbeing gains as a retention and absence strategy "
        "rather than a substitute for workload management. The strongest wellbeing estimates "
        "come from volunteering organisations, so true effects are likely smaller. Section 6 "
        "supplies the one-page brief.",
        body))
    story.append(PageBreak())

    # -------------------------------------------------------- introduction
    story.append(Paragraph("1. Introduction and scope", styles["h1"]))
    story.append(Paragraph(
        "The question has narrowed from whether a four-day week is desirable to what has "
        "been learned from trials since 2020 and how far results generalise. Early "
        "high-profile cases were announcements with weak measurement; the most recent wave "
        "includes country cohorts, a non-equivalent comparison group, 12-month follow-up, "
        "and a national academic evaluation with physiological and financial data.",
        body))
    story.append(Paragraph(
        "The report covers formal trials and permanent transitions documented "
        "2020&ndash;2026, analysing productivity, wellbeing, retention and cost metrics, "
        "sector differences in technology and IT, professional services, manufacturing, "
        "healthcare and the public sector, and regulatory and cultural enablers and "
        "obstacles across Europe, North America, Oceania and Asia. It excludes informal "
        "compressed-hours arrangements that were never evaluated.",
        body))
    story.append(Paragraph(
        "Two distinctions structure the analysis: between <i>reduced-hours</i> models "
        "(100% of pay for 80% of hours), <i>compressed-hours</i> models (the same hours "
        "over four days) and <i>flexible-output</i> models; and between <i>adoption</i> "
        "and <i>sustainability</i>, since a trial that ends is a data point, not an "
        "outcome. Section 6 is the one-page policy and strategy brief; Section 7 states "
        "the limits of inference.",
        body))

    # ---------------------------------------------------------- methodology
    story.append(Paragraph("2. Methodology", styles["h1"]))
    story.append(Paragraph(
        "<b>Design and inclusion.</b> This is a structured narrative review with a "
        "quantitative evidence table, not a systematic review or meta-analysis; the aim is "
        "synthesis and interpretation, not effect-size pooling. A source qualified if it "
        "reported outcomes for a four-day-week trial, permanent transition or national policy "
        "design; was published in 2018 or later unless foundational; and was a named, verifiable "
        "publication &mdash; a peer-reviewed article, academic or institutional evaluation, "
        "agency report, statute or legal analysis, or a company&rsquo;s published results "
        "reported in the press. Anecdotal and promotional-without-data sources were excluded.",
        body))
    story.append(Paragraph(
        "<b>Hierarchy and extraction.</b> Design outranked assertion: controlled or randomised "
        "designs with pre-specified outcomes beat single-company cases; systematic reviews beat "
        "commentary on the same literature; legal sources were used only for the legal fact they "
        "document. For each source the review recorded design, sample, model, duration, pay "
        "treatment, measures, direction of effect, stated limitations and funding or advocacy "
        "relationships. Extraction was manual and cross-checked. No outcome was converted to a "
        "common scale, because instruments were not comparable; each source&rsquo;s own metric is "
        "quoted, and any transposition is labelled an estimate.",
        body))

    # -------------------------------------------------------------- findings
    story.append(Paragraph("3. Findings", styles["h1"]))

    story.append(Paragraph("3.1 The evidence base and scale of adoption", styles["h2"]))
    story.append(Paragraph(
        "The international cohort study is the anchor: six cohorts recruited through 4 Day Week "
        "Global between February 2022 and June 2024, each a six-month trial of 100% pay for 80% "
        "hours preceded by a work-reorganisation phase. The sample was 2,896 employees at 141 "
        "organisations in six countries, compared with 285 employees at 12 US companies that "
        "expressed interest but did not take part (Fan et al., 2025). The comparison group is the "
        "most important design improvement over earlier work.",
        body))
    story.append(Paragraph(
        "The German pilot added a different design: 45 organisations in professional services, "
        "manufacturing, construction, healthcare and social services, IT and utilities, with "
        "surveys, interviews, smartwatch and hair-sample physiology and organisational financial "
        "data. Two large firms dropped out, leaving 41. The sample was weighted to smaller firms: "
        "13% had fewer than nine employees, 73% were small or medium (10&ndash;249), and 14% had "
        "more than 250 (Backmann et al., 2024). Smaller organisations face different coordination "
        "costs and may absorb a hours cut more easily in some roles than others.",
        body))
    story.append(Paragraph(
        "The UK pilot remains the largest single national cohort: 61 organisations and about 2,900 "
        "workers, June to December 2022, under the 100&ndash;80&ndash;100 model; with earlier cohorts, "
        "91 companies and about 3,500 workers had completed the pilot in the prior 12 months "
        "(4 Day Week Global et al., 2023). At one year, at least 54 of 61 (89%) still operated the "
        "policy, 31 (51%) had made it permanent, five had discontinued and two did not respond "
        "(Autonomy, 2024). Keeping an arrangement and formalising it are different steps.",
        body))

    story.append(Paragraph("3.2 Productivity: what is and is not measured", styles["h2"]))
    story.append(Paragraph(
        "Productivity carries the business case, but the evidence is more mixed than advocacy "
        "suggests. The multinational trial collected no revenue, output, service-level or biomarker "
        "measure; all productivity statements are managerial or employee self-reports, and the authors "
        "describe the study as measuring wellbeing, not output (Fan et al., 2025). A claim that the "
        "trial showed a 40% productivity gain would misdescribe the source; that figure belongs to a "
        "separate 2019 Microsoft Japan experiment, where sales per employee rose 39.9% year on year "
        "(Bloomberg, 2019).",
        body))
    story.append(Paragraph(
        "The German evaluation is more informative because it holds financial data alongside hours. "
        "Revenue and profit showed no significant difference from the prior year while weekly hours fell "
        "3.95 and monthly overtime fell 1.58 hours; the authors read unchanged financial metrics "
        "alongside lower hours as suggesting some productivity gain, supported by management and employee "
        "self-reports (Backmann et al., 2024). This is a modest inference: stable revenue over six months "
        "can reflect demand, pricing or accounting as well as productivity.",
        body))
    story.append(Paragraph(
        "The academic literature is sceptical. Campbell&rsquo;s review of 31 articles found favourable results "
        "for morale, job satisfaction, cost reduction and turnover in most studies, but inconclusive "
        "productivity effects, intensified performance monitoring and scheduling problems as negatives, and "
        "possible fading of benefits over time (Campbell, 2024). Jahal, Bardoel and Hopkins, reviewing 1,769 "
        "records over 52 years, found the eight studies that measured productivity inconclusive, including an "
        "early controlled comparison with no change over 10 weeks (Jahal et al., 2024).",
        body))
    story.append(Paragraph(
        "<b>What the evidence supports</b> is that output and service levels were maintained in most measured "
        "trials, with some organisations reporting gains tied to process redesign, meeting reduction and "
        "clearer priorities. <b>What it does not support</b> is a universal productivity premium, a specific "
        "percentage, or the assumption that the same effect appears in shift-based, coverage-constrained or "
        "heavily regulated work.",
        body))

    story.append(Paragraph("3.3 Wellbeing, fatigue and health", styles["h2"]))
    story.append(Paragraph(
        "Wellbeing is the most replicated finding. Burnout, measured with seven items adapted from the "
        "Copenhagen Burnout Inventory, fell from 2.83 to 2.38 on a 1&ndash;5 scale, a reported paired change "
        "of &minus;0.44 (95% CI &minus;0.47 to &minus;0.42), effect size 0.55. Job satisfaction rose from "
        "7.07 to 7.59 on a 0&ndash;10 scale (+0.52, effect size 0.27); self-rated mental health from 2.93 to "
        "3.32 (+0.39, effect size 0.39); self-rated physical health from 3.01 to 3.29 (+0.28, effect size 0.29). "
        "Controls showed no comparable movement: burnout 2.90 to 2.94, satisfaction 6.66 to 6.47, mental "
        "health 2.90 to 2.93, physical health 3.06 to 3.09, none significant (Fan et al., 2025).",
        body))
    story.append(Paragraph(
        "The German evaluation found convergent, differently scaled results: significant mental and physical "
        "health improvements confirmed by smartwatch data, with 89 fewer stress minutes per week than controls, "
        "1,848 more steps, 24.45 more minutes of physical activity and 38 minutes more sleep per week. Life "
        "satisfaction rose significantly, mainly attributable to additional free time. Yet there was little "
        "evidence of increased job satisfaction or reduced turnover intention, and no solid evidence of improved "
        "objective turnover (Backmann et al., 2024). Wellbeing improved without uniform behavioural change.",
        body))

    story.append(Paragraph("3.4 Retention, recruitment and cost", styles["h2"]))
    return story