# -*- coding: utf-8 -*-
"""6. Recommendations/one-page brief, 7. Limitations, 8. Sources, 9. Deliverables."""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors


def P(text, style):
    return Paragraph(text, style)


def build(styles):
    body = styles["body"]
    small = styles["small"]
    story = []

    # ------------------------------------------------------- 6 recommendations
    story.append(Paragraph("6. Policy and strategy recommendations", styles["h1"]))
    story.append(Paragraph(
        "<b>1. Treat the four-day week as a work-design change, not a scheduling change.</b> Define the "
        "output, service standard and coverage model before announcing a schedule. Process redesign was "
        "universal: 65% of German organisations reduced distractions, 63% optimised processes and 52% "
        "changed meeting structures, and the multinational trial included a reorganisation phase before "
        "the trial began (Backmann et al., 2024; Fan et al., 2025). <i>Metric:</i> output per paid hour, "
        "service-level attainment, documented redesign plan. <i>Horizon:</i> before launch.",
        body))
    story.append(Paragraph(
        "<b>2. Run a controlled pilot with a credible comparison group and pre-registered metrics.</b> "
        "The strongest evidence uses non-equivalent comparison groups: 285 employees at 12 US companies in "
        "the multinational trial, and within-organisation controls in Germany "
        "(Fan et al., 2025; Backmann et al., 2024). Pre-specify burnout or fatigue, voluntary turnover, "
        "absence, output or service level, and labour cost per unit; do not rely on one satisfaction item. "
        "<i>Metric:</i> pre-registered primary and secondary outcomes with a 12-month follow-up. "
        "<i>Horizon:</i> 6-12 months.",
        body))
    story.append(Paragraph(
        "<b>3. Sequence the model by work type, not company identity.</b> Apply a full income-preserving "
        "reduction where output is divisible and service standards definable; use compressed hours, "
        "staggered schedules or flexible output where coverage is continuous. The German pilot used 60% "
        "organisation-wide and 40% selected-team implementation, and only about one third of remaining "
        "firms removed a full day (Backmann et al., 2024). A single firm-wide mandate risks coverage gaps "
        "in manufacturing, healthcare and public services. <i>Metric:</i> service level and safety incidents "
        "by unit. <i>Horizon:</i> at design stage.",
        body))
    story.append(Paragraph(
        "<b>4. Track cost per unit and fixed overhead, not just headcount.</b> Revenue and profit stability "
        "with lower hours is the strongest financial signal, but it is not a productivity dividend "
        "(Backmann et al., 2024). Track labour cost per unit, coverage and scheduling cost, absence cost "
        "and recruitment cost, and do not assume payroll savings when pay is held constant. "
        "<i>Metric:</i> cost per unit or service contact, overtime share of hours. <i>Horizon:</i> quarterly.",
        body))
    story.append(Paragraph(
        "<b>5. Use a legal or collective framework that closes the refusal gap.</b> Belgium&rsquo;s right to "
        "request includes an employer refusal right and six-month renewable agreements, protecting the "
        "employer but limiting uptake (Deloitte Legal, 2022). Iceland&rsquo;s durability came from "
        "union-negotiated permanent reductions and public-sector precedent (Haraldsson & Kellam, 2021). Pair "
        "a right to request with sectoral bargaining, defaults for coverage-critical roles and funded "
        "evaluation. <i>Metric:</i> uptake rate, refusal rate, time to formalisation. <i>Horizon:</i> one "
        "policy cycle.",
        body))
    story.append(Paragraph(
        "<b>6. Publish results, including null and negative ones.</b> The record is dense with positive "
        "announcements and thin on controlled failures; both reviews find productivity inconclusive despite "
        "favourable morale findings (Campbell, 2024; Jahal et al., 2024). Independent pre-registered publication "
        "would improve the evidence more than another announcement. <i>Metric:</i> number of independent "
        "evaluations with pre-specified protocols. <i>Horizon:</i> ongoing.",
        body))
    story.append(Spacer(1, 4))
    story.append(P(
        "<b>Decision rule for adopters.</b> Adopt only where (a) output is measurable per unit or service "
        "standard, (b) a coverage plan exists for peak and absence periods, (c) a comparison group or credible "
        "historical baseline exists, and (d) a 12-month review is built in. Do not adopt on a 40% single-month "
        "figure or a 57% uncontrolled turnover reduction.", small))
    story.append(PageBreak())

    # ------------------------------------------------------------ limitations
    story.append(Paragraph("7. Limitations", styles["h1"]))
    story.append(Paragraph(
        "<b>Self-selection.</b> Organisations and employees volunteer, and participants are more likely to be "
        "management-committed, financially comfortable and organised around divisible work. The largest study&rsquo;s "
        "authors state that findings likely overestimate the true effect and call for a government-sponsored "
        "randomised study (Fan et al., 2025). This review inherits that limitation and does not correct for it.",
        body))
    story.append(Paragraph(
        "<b>Self-reported outcomes and attrition.</b> The multinational trial collected no biomarker, "
        "productivity, revenue or service-level measure; all outcomes, including hours, were self-reported, "
        "with baseline completion of 80% in trial companies and 58% in controls, and 73% and 59% at endpoint "
        "(Fan et al., 2025). Differential attrition can bias results. The German study added smartwatch and "
        "hair-sample physiology and financial data, strengthening health and cost findings, but its wellbeing "
        "measures remain partly subjective and its financial window one year (Backmann et al., 2024).",
        body))
    story.append(Paragraph(
        "<b>Measurement heterogeneity and dose.</b> Instruments and productivity definitions differ. The "
        "multinational reduction of 5.20 hours is about 13% of a 39.21-hour baseline, not 20%; only 82% of "
        "organisations offered a standard four-day week, 12% combined arrangements and 6% used a different "
        "form of reduction (Fan et al., 2025). Germany delivered 3.95 hours, about 10%, across mixed 20% and "
        "11&ndash;19% cuts (Backmann et al., 2024). Treating these as one intervention obscures dose and design.",
        body))
    story.append(Paragraph(
        "<b>Coverage and generalisability.</b> The sample is disproportionately high-income and Anglophone, 65% "
        "women, 73% college-educated, 46% in professional services and 34% in civil, social and other services, "
        "with many small firms and high remote or hybrid rates (Fan et al., 2025). Shift-based manufacturing, "
        "healthcare coverage, public safety and highly regulated operations are under-represented, and neither "
        "pilot is nationally representative (Backmann et al., 2024). Office-based findings should not be "
        "extrapolated to frontline operations without local testing.",
        body))
    story.append(Paragraph(
        "<b>Cost, publication bias and source access.</b> The evidence does not establish general employer cost "
        "savings: pay is usually constant, fixed overheads do not fall immediately, and implementation costs "
        "include systems, coverage planning and management time. Germany found no significant revenue or profit "
        "change, no significant absenteeism improvement and no environmental benefit (Backmann et al., 2024). "
        "Positive results also come from organisations and campaigns with a stated position on shorter weeks, "
        "and null results are less likely to be published; the multinational trial received partial National "
        "Science Foundation support with advocacy organisations acknowledged (Fan et al., 2025). Two company "
        "results are reported through press coverage because the underlying reports were not available in full "
        "(Bloomberg, 2019; Hindustan Times, 2025).",
        body))

    # ----------------------------------------------------------------- sources
    story.append(Paragraph("8. Source list", styles["h1"]))
    story.append(Paragraph(
        "Twelve named sources were used, all accessed through public web search and extraction. Two report "
        "company results through press coverage because the company reports were not available in full. All are "
        "2018 or later except the two foundational programme analyses, consistent with the brief.",
        body))
    sources = [
        "1. Fan, W., Schor, J. B., Kelly, O., & Gu, G. (2025). Work time reduction via a 4-day workweek finds "
        "improvements in workers&rsquo; well-being. <i>Nature Human Behaviour</i>, 9(10), 2153&ndash;2168. "
        "https://doi.org/10.1038/s41562-025-02259-6 (2,896 employees at 141 organisations; 285 comparison employees at 12 companies).",
        "2. Backmann, J., et al. (2024). <i>Four-day week pilot: results from the German trial (45 organisations)</i>. "
        "Executive summary, University of M&uuml;nster, 4 Day Week Global and Intrapren&ouml;r, 18 October 2024. "
        "Surveys, interviews, smartwatch and hair-sample physiology, organisational financial data.",
        "3. Haraldsson, G. D., & Kellam, J. (2021). <i>Going Public: Iceland&rsquo;s Journey to a Shorter Working "
        "Week</i>. Autonomy and the Association for Sustainable Democracy (Alda), June 2021. Mixed-methods "
        "evaluation of the 2015-2019 Reykjav&iacute;k and national government trials (2,500+ staff).",
        "4. 4 Day Week Global, Autonomy, and the 4 Day Week Campaign (2023). <i>A Global Overview of the 4 Day "
        "Week: Incorporating new evidence from the UK</i>. February 2023. Evaluation of 61 UK organisations and ~2,900 workers.",
        "5. Autonomy (2024). <i>Making It Stick: The UK Four-Day Week Pilot One Year On</i>. February 2024. "
        "Twelve-month follow-up of the same 61 organisations (28 in deeper follow-up).",
        "6. Campbell, T. T. (2024). The four-day work week: A chronological, systematic review of the academic "
        "literature. <i>Management Review Quarterly</i>, 74(3), 1791&ndash;1807. Review of 31 articles.",
        "7. Jahal, T., Bardoel, E. A., & Hopkins, J. (2024). Could the 4-day week work? A scoping review. "
        "<i>Asia Pacific Journal of Human Resources</i>, 62, e12395. Review of 1,769 records over 52 years.",
        "8. Eurofound (2026). <i>Comparative analysis of the reduction in working time and the four-day work week "
        "in the EU</i>. Working paper WPEF26001, 51 pp., 23 June 2026. EU agency review of EU Member State and "
        "Norwegian initiatives, 2020 to February 2024.",
        "9. Eurofound (2025). <i>Four days a week? Europe debates shorter working times</i>. 6 October 2025. "
        "Policy update on Spain, Italy, Copenhagen, Poland, Malta and related developments.",
        "10. Deloitte Legal (2022). <i>Most recent employment changes: Belgium Labour Deal 2022</i>. 21 December 2022. "
        "Legal analysis of the Act of 7 October 2022, in force 20 November 2022, including the right to request "
        "a compressed four-day week.",
        "11. Bloomberg (2019, 4 November). &ldquo;Microsoft Japan says four-day work week boosted productivity 40%&rdquo;. "
        "Press report of Microsoft Japan&rsquo;s 2019 Work-Life Choice Challenge results (2,300 office workers, five Fridays).",
        "12. Hindustan Times (2025). &ldquo;Tokyo government launches 4-day work-week to aid families amid low fertility&rdquo;. "
        "Press report of the Tokyo Metropolitan Government&rsquo;s four-on/three-off option for about 160,000 employees from April 2025.",
    ]
    for s in sources:
        story.append(Paragraph(s, styles["source"]))
    story.append(Spacer(1, 4))

    # -------------------------------------------------------------- deliverables
    story.append(Paragraph("9. Deliverables", styles["h1"]))
    story.append(Paragraph(
        "The brief requires a 4,000-6,000-word report, a one-page executive summary, sector and regional data "
        "tables, and a one-page policy or strategy brief. This package supplies all four plus machine-readable "
        "data and a source register.",
        body))
    deliverables = [
        ["Deliverable", "File", "Contents"],
        ["Main report (PDF)", "bountix_cmx4j9y6y0226kc2p02iiiysn.pdf",
         "Title page, executive summary, methodology, findings, comparative synthesis, discussion, recommendations, limitations, sources"],
        ["Report source (Markdown)", "bountix_cmx4j9y6y0226kc2p02iiiysn_report.md",
         "Full report text in Markdown, matching the PDF"],
        ["Data tables (CSV / Markdown)", "bountix_cmx4j9y6y0226kc2p02iiiysn_data_tables.csv",
         "Machine-readable sector, regional and comparative tables behind Tables 1-3"],
        ["Data tables (Markdown)", "bountix_cmx4j9y6y0226kc2p02iiiysn_data_tables.md",
         "Same tables in readable form with source notes"],
        ["Policy/strategy brief (one page)", "bountix_cmx4j9y6y0226kc2p02iiiysn_policy_brief.md",
         "Standalone one-page brief summarising Section 6"],
        ["Source register", "bountix_cmx4j9y6y0226kc2p02iiiysn_sources.csv",
         "Source, year, type, design, sample and use in the report"],
    ]
    t = Table(deliverables, colWidths=[112, 214, 182])
    t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 7.8),
        ("FONT", (0, 1), (-1, -1), "Helvetica", 7.2),
        ("LEADING", (0, 0), (-1, -1), 9.2),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f6f9")]),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b9c2cc")),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]))
    story.append(t)
    story.append(Spacer(1, 6))
    return story