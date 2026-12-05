#!/usr/bin/env python3
"""Generate the Bountix research report: global cybersecurity workforce shortage."""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether,
)
from reportlab.platypus.flowables import HRFlowable

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4h6bi70224kc2pvqd17y84.pdf"

NAVY = colors.HexColor("#16324F")
ACCENT = colors.HexColor("#2E6E9E")
LIGHT = colors.HexColor("#EAF0F6")
RULE = colors.HexColor("#B9C6D2")
GREY = colors.HexColor("#4A4A4A")

ss = getSampleStyleSheet()

body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.5, leading=13.2,
    alignment=TA_JUSTIFY, spaceAfter=6, textColor=colors.HexColor("#1A1A1A"),
)
body_tight = ParagraphStyle("body_tight", parent=body, spaceAfter=3)
lead = ParagraphStyle(
    "lead", parent=body, fontSize=10.5, leading=14.5, textColor=colors.HexColor("#243447"),
    spaceAfter=8,
)
h1 = ParagraphStyle(
    "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14.5, leading=18,
    textColor=NAVY, spaceBefore=14, spaceAfter=4,
)
h2 = ParagraphStyle(
    "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14,
    textColor=ACCENT, spaceBefore=9, spaceAfter=3,
)
h3 = ParagraphStyle(
    "h3", parent=ss["Heading3"], fontName="Helvetica-BoldOblique", fontSize=9.8, leading=12.5,
    textColor=NAVY, spaceBefore=6, spaceAfter=2,
)
bullet = ParagraphStyle(
    "bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3, alignment=TA_LEFT,
)
small = ParagraphStyle(
    "small", parent=body, fontSize=7.8, leading=10, alignment=TA_LEFT, textColor=GREY,
)
cap = ParagraphStyle(
    "cap", parent=body, fontSize=8, leading=10.5, alignment=TA_LEFT, textColor=GREY,
    spaceBefore=2, spaceAfter=8,
)
th = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.7, leading=9.6,
                   textColor=colors.white)
td = ParagraphStyle("td", fontName="Helvetica", fontSize=7.7, leading=9.6, alignment=TA_LEFT)
tdb = ParagraphStyle("tdb", parent=td, fontName="Helvetica-Bold")


def P(t, s=body):
    return Paragraph(t, s)


def B(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def make_table(rows, widths, fs=7.7, first_col_bold=True):
    data = []
    for i, row in enumerate(rows):
        line = []
        for j, cell in enumerate(row):
            if i == 0:
                line.append(Paragraph(cell, th))
            else:
                style = tdb if (j == 0 and first_col_bold) else td
                line.append(Paragraph(cell, style))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.75 * cm, 19 * cm, 1.75 * cm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(2 * cm, 1.25 * cm,
                     "Global cybersecurity workforce shortage and digital-transformation roadmaps")
    canvas.drawRightString(19 * cm, 1.25 * cm, "Page %d" % doc.page)
    canvas.restoreState()


story = []

# ---------------------------------------------------------------- title block
title_tbl = Table(
    [[P("RESEARCH REPORT", ParagraphStyle("kick", parent=body, fontSize=8.5, leading=11,
        textColor=ACCENT, fontName="Helvetica-Bold", spaceAfter=2))],
     [P("The global cybersecurity workforce shortage and its impact on "
        "enterprise digital-transformation roadmaps",
        ParagraphStyle("t", parent=body, fontSize=20, leading=24, fontName="Helvetica-Bold",
                       textColor=NAVY, alignment=TA_LEFT, spaceAfter=4))],
     [P("Scale, regional variation and business consequences for IT leaders planning "
        "digital transformation",
        ParagraphStyle("st", parent=body, fontSize=11, leading=14.5, textColor=GREY,
                       alignment=TA_LEFT, spaceAfter=8))]],
    colWidths=[17 * cm],
)
title_tbl.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                              ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                              ("TOPPADDING", (0, 0), (-1, -1), 0),
                              ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
story.append(title_tbl)
story.append(Spacer(1, 6))
story.append(HRFlowable(width="100%", thickness=1.6, color=NAVY, spaceBefore=2, spaceAfter=6))

meta = make_table(
    [
        ["Field", "Detail"],
        ["Prepared for", "IT, security and transformation leaders planning multi-year digital programmes"],
        ["Prepared by", "Independent research report (junior-research commission)"],
        ["Date", "3 December 2026"],
        ["Evidence base", "Sixteen sources: peer-reviewed articles, official agency and government reports, "
                          "and recognised industry research, published 2024-2026"],
        ["Scope", "Global, with dedicated subsections for the United Kingdom, the European Union, the "
                  "wider European region and North America, and qualitative treatment of Latin America "
                  "and the Middle East and Africa"],
        ["Estimate policy", "Figures are attributed to their publisher. Where a figure is an analyst "
                            "estimate, it is labelled as such and its method is described."],
    ],
    [3.2 * cm, 13.8 * cm],
)
story.append(meta)
story.append(Spacer(1, 8))
story.append(P(
    "This report is a synthesis of publicly available research. It does not contain primary survey "
    "data, and it does not submit to or endorse any commercial platform. All figures are cited to "
    "the publisher and year; where sources disagree, the disagreement is reported rather than "
    "resolved by assumption.", small))

# ---------------------------------------------------------------- executive summary
story.append(P("Executive summary", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))

story.append(P(
    "Organisations are funding digital transformation at the same time as they struggle to hire the "
    "people who can secure what they build. The evidence gathered for this report points to a "
    "consistent conclusion: the constraint is now less about the raw number of cybersecurity "
    "headcount and more about the distribution of specific skills, the pace of hiring, and the "
    "cost of operating with gaps. That distinction matters for roadmaps, because a headcount gap "
    "can be closed with money in a few quarters, whereas a skills gap changes what a team can "
    "deliver, how long a project takes, and where risk sits when a migration or cloud "
    "programme goes live."))

story.append(P("Key findings", h2))
story.append(B(
    "<b>The scale is large but the estimates are not interchangeable.</b> The World Economic "
    "Forum puts the global cybersecurity skills gap at up to 4.8 million professionals and "
    "records an 8 per cent widening since 2024 [3]. ENISA estimates a European Union shortfall "
    "of 299,000 in 2024, up 9 per cent on 2023, and 424,000 across the wider European region "
    "[7]. The United Kingdom reports a gap of about 3,800, down from 11,100 in the 2023 "
    "publication [9]. These numbers describe different populations and methods and should not "
    "be added together."))
story.append(B(
    "<b>Skills, not only headcount, are now the binding constraint.</b> The (ISC)² 2025 study, "
    "based on 16,029 respondents, deliberately declined to republish a headcount gap. Instead "
    "it found that 95 per cent of respondents had at least one skills need, 59 per cent "
    "reported critical or significant needs (up from 44 per cent), and 88 per cent had "
    "experienced at least one significant cybersecurity consequence in the previous 12 months "
    "because of a skills shortage [1]."))
story.append(B(
    "<b>Shortages show up in breach cost and in project delivery.</b> IBM's 2025 study found an "
    "average breach cost of USD 4.44 million, with organisations reporting a high level of "
    "security skills shortage facing USD 5.22 million against USD 3.65 million for those with "
    "low or no shortage [5]. The SANS 2026 workforce report found that 57 per cent of "
    "organisations said skills shortages delayed projects, and 27 per cent attributed breaches "
    "directly to capability gaps [12]."))
story.append(B(
    "<b>Hiring takes months, and investment in internal pipelines is falling.</b> ISACA's 2025 "
    "survey found 55 per cent of cybersecurity teams understaffed, 65 per cent with unfilled "
    "positions, and 38 per cent reporting three to six months to hire even at entry level. "
    "Only 29 per cent of enterprises trained non-security staff into security roles, down from "
    "41 per cent a year earlier [2]."))
story.append(B(
    "<b>Exposure is uneven by sector and by market.</b> Public-sector organisations are the "
    "most cited group lacking adequate workforce (49 per cent, up 33 per cent on 2024) [3], "
    "while UK charities report a basic technical skills gap at 59 per cent against 14 per cent "
    "in the public sector [9]. Operational technology and industrial control systems appear "
    "among the most in-demand domains in Europe [7]."))
story.append(B(
    "<b>Mitigation works only when it addresses both capacity and capability.</b> Automation, "
    "managed security services and AI-assisted operations can extend coverage, but providers "
    "draw on the same analyst pool. The managed security services market was valued at "
    "USD 35.68 billion in 2025 and is projected to reach USD 52.27 billion by 2028, a 13.6 per "
    "cent compound annual rate [16], while the same scarcity constrains provider growth."))

story.append(P(
    "The practical implication is that transformation roadmaps should treat cybersecurity "
    "capacity as a dependency with its own delivery date, not as an after-sales fix. "
    "Organisations that sequence migration, identity and monitoring work against a verified "
    "skills plan are better placed to avoid the delays and cost premiums documented in the "
    "sources reviewed here.", lead))

# ---------------------------------------------------------------- 1. introduction
story.append(P("1. Introduction and scope", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "Digital transformation has moved from a discretionary programme to an operating model. "
    "Cloud migration, real-time data, API-based integration and artificial intelligence all "
    "increase the value of the systems an organisation runs, and they increase the number of "
    "people and third parties who can reach them. Security is no longer a separate workstream "
    "that follows the build; it is a constraint on whether the build can be released at all."))
story.append(P(
    "That constraint is labour-intensive in a way that software tooling is not. A data "
    "catalogue can be generated automatically; judgement about whether an anomaly is "
    "malicious, whether a design is acceptable, or whether a regulator will accept a control "
    "still depends on people with experience. When those people are scarce or expensive, "
    "programmes either slow down, extend beyond their approved risk appetite, or rely on "
    "external providers whose own capacity is also limited."))
story.append(P(
    "This report addresses three questions. First, how large is the cybersecurity skills gap, "
    "and how does the picture differ across regions and sectors? Second, how does the gap "
    "translate into delays, risk exposure and dependency on outsourcing? Third, what "
    "mitigation strategies have evidence behind them, and what are their limits? The scope is "
    "global, with particular attention to the United Kingdom, the European Union, the wider "
    "European region and North America. Latin America and the Middle East and Africa are "
    "discussed qualitatively because the sources reviewed did not provide comparable "
    "quantified gap estimates for those markets in the same reporting cycle."))
story.append(P(
    "The report is intended for readers who need to make resourcing and sequencing decisions. "
    "It is deliberately selective: it prioritises surveys with documented methodology and "
    "publicly reported sample sizes, and it flags where a figure is an estimate rather than a "
    "measurement. Recommendations are offered at the end, together with the limitations of the "
    "evidence base."))

# ---------------------------------------------------------------- 2. methodology
story.append(P("2. Methodology and evidence base", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "The review used a structured search of public sources between October and December 2026, "
    "restricted to material published in the previous five years and to organisations with "
    "established authority in the field. Sources were eligible if they were peer-reviewed, "
    "produced by a government or intergovernmental agency, or published by a recognised "
    "industry research body with a documented method. The final bibliography contains sixteen "
    "sources, of which two are peer-reviewed articles, several are official agency or "
    "government publications, and the remainder are reports from recognised industry and "
    "professional bodies."))
story.append(P(
    "The evidence was synthesised in four steps. First, each source was read for its headline "
    "measure, its sample, its reference period and its stated method. Second, measures were "
    "grouped by construct: workforce size, perceived gap, skills-need severity, hiring duration, "
    "cost impact, and mitigation activity. Third, where sources reported the same construct in "
    "different ways, both figures were retained and the difference was explained rather than "
    "averaged. Fourth, findings were mapped to the three questions in the introduction and to "
    "the business consequences of delay, risk and dependency."))
story.append(P(
    "The principal limitations of method are material and are stated where they arise. Survey "
    "responses are perceptions: an organisation that reports a skills gap is telling us how it "
    "assesses its own capability, not necessarily how many unfilled posts exist. Gap estimates "
    "typically combine employer reports with labour-market modelling, and the modelling choices "
    "change the result. Job-posting counts measure demand, not difficulty, and can fall when "
    "hiring freezes even if need remains. Market-size figures for managed services reflect "
    "vendor and analyst forecasts, which should be read as directional."))
story.append(P(
    "No primary data were collected, no organisations were contacted, and no commercial platform "
    "was used. Where a figure is an analyst estimate rather than a direct measurement, the text "
    "says so. The report distinguishes between three evidence grades: official statistics and "
    "agency research, peer-reviewed research, and industry survey or market analysis. The "
    "strongest causal claims are therefore avoided; the report describes associations and "
    "mechanisms, not proof of cause."))

# ---------------------------------------------------------------- 3. scale
story.append(P("3. The scale of the cybersecurity skills gap", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "Three different quantities are often conflated in public discussion: the size of the "
    "cybersecurity workforce, the number of roles employers say they need, and the number of "
    "people with the specific skills required for the work they actually do. The first is a "
    "stock, the second is a demand statement, and the third is a skills statement. A shortage "
    "can exist in all three, or only in the third. The sources reviewed are strongest on the "
    "third and weakest on the first."))
story.append(P(
    "The most widely cited global figure is the estimate that the sector is short of up to "
    "4.8 million professionals, with the gap widening by 8 per cent between 2024 and 2025 "
    "[3]. That figure is presented by the World Economic Forum as a skills-gap measure and is "
    "consistent with the headcount-gap approach used by (ISC)² in previous years. Importantly, "
    "(ISC)²'s 2025 study did not republish a headcount gap. After surveying 16,029 "
    "practitioners and decision-makers across North America, Latin America, Asia-Pacific and "
    "Europe, the Middle East and Africa, the organisation concluded that respondents had "
    "prioritised critical skills over headcount, and that a single gap number would obscure "
    "the more useful finding [1]. That methodological choice is itself a finding: the market "
    "has moved from asking how many people are missing to asking which capabilities are "
    "missing."))
story.append(P(
    "The skills measure is stark. In the 2025 study, 95 per cent of respondents reported at "
    "least one skills need, an increase of 5 percentage points on 2024. Of those, 23 per cent "
    "described at least one critical skills need and a further 36 per cent described "
    "significant needs, producing the 59 per cent critical-or-significant figure, up from 44 "
    "per cent. Almost two-thirds of respondents therefore report a gap that their own "
    "assessment classifies as material rather than marginal [1]. The same study found that 88 "
    "per cent of organisations had experienced at least one significant cybersecurity "
    "consequence in the previous 12 months because of a skills shortage, and 69 per cent had "
    "experienced more than one."))
story.append(P(
    "The composition of the gap has also shifted. Artificial intelligence was the most often "
    "cited needed skill at 41 per cent, followed by cloud security at 36 per cent, risk "
    "assessment at 29 per cent, application security at 28 per cent, and security engineering "
    "and governance, risk and compliance at 27 per cent each [1]. These are not entry-level "
    "capabilities. They sit at the intersection of architecture, operations and regulation, "
    "which is precisely where external bench strength is thinnest and where training cycles "
    "are longest."))
story.append(P(
    "Regional and national estimates tell a consistent story of shortage with very different "
    "magnitudes. ENISA's NIS Investments 2025 study estimated an EU shortage of 299,000 in "
    "2024, a 9 per cent increase on 2023, and a gap of 424,000 across the wider European "
    "region, against a global figure of 4.8 million [7]. The UK study reports a much smaller "
    "gap of about 3,800 professionals in 2024, similar to the 3,500 in the preceding report "
    " and substantially below the 11,100 recorded in the 2023 edition [9]. The fall in the UK "
    "figure is best read as a change in the balance of hiring, competition and measurement "
    "rather than as evidence that the underlying capability need disappeared, particularly "
    "since the same research found that basic technical skills gaps among UK businesses rose "
    "in the following year [10]."))
story.append(P(
    "The reasons for the divergence are partly definitional and partly structural. UK research "
    "measures skills gaps and shortages across a defined national labour market and uses job "
    "posting analysis; ENISA's figures model demand and supply across member states; and the "
    "global estimate aggregates survey perceptions across many labour markets. A national gap "
    "can look small while individual employers in specific niches, such as forensic accounting, "
    "industrial control or AI assurance, remain severely constrained. Regional aggregates "
    "should therefore be treated as context for resourcing policy, not as a headcount "
    "inventory for any single hiring team."))

story.append(P("Table 1. Data visualisation: regional workforce-gap estimates where published", h2))
story.append(make_table(
    [
        ["Market", "Published gap estimate", "Reference period", "Source and method note"],
        ["Global", "Up to 4.8 million professionals; gap widened 8% since 2024",
         "2024-2025",
         "World Economic Forum, Global Cybersecurity Outlook 2025 [3], drawing on (ISC)² data. "
         "An analyst estimate combining survey perceptions and labour-market data."],
        ["Europe (wider region)", "424,000",
         "2024",
         "ENISA, NIS Investments 2025 [7]. Modeled supply-demand estimate for the wider "
         "European region."],
        ["European Union", "299,000, up 9% on 2023",
         "2024",
         "ENISA, NIS Investments 2025 [7]. Member-state demand and supply modelling."],
        ["United Kingdom", "About 3,800 (3,500 in prior year; 11,100 in 2023 edition)",
         "2024",
         "DSIT, Cyber security skills in the UK labour market 2025 [9]. Survey of employers "
         "plus job-posting analysis; a different construct from the EU figure."],
    ],
    [2.9 * cm, 4.4 * cm, 2.4 * cm, 9.3 * cm],
))
story.append(P(
    "Note: the four rows use different populations, methods and reference periods. They are "
    "shown to demonstrate order of magnitude and regional variation, not to support arithmetic "
    "across rows. The (ISC)² 2025 study declined to republish a global headcount gap [1].", cap))

# ---------------------------------------------------------------- 4. regional
story.append(P("4. Regional variation and the shape of the evidence", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "The global headline is useful for framing, but it hides the differences that determine "
    "what a local hiring or training plan should do. This section separates the evidence that "
    "supports quantified regional estimates from the evidence that supports qualitative "
    "regional conclusions, because the two are often presented as if they were the same kind "
    "of claim."))
story.append(P(
    "The United Kingdom offers the clearest national picture. The DSIT study, conducted by "
    "Ipsos and Perspective Economics, estimated about 143,000 people employed in cybersecurity "
    "roles in 2024, a 5 per cent increase on the previous year, alongside a gap of roughly "
    "3,800 professionals [9]. That gap is small in global terms but the composition of the "
    "skills deficit is not: 49 per cent of UK businesses reported a basic technical skills gap, "
    "30 per cent reported gaps in advanced areas such as forensic analysis, malware analysis "
    "and penetration testing, and 28 per cent reported a lack of technical skills among their "
    "existing employees. The most commonly reported gaps were in audit and assurance, digital "
    "forensics and cryptography. Charities were more likely than average to report a basic gap "
    "at 59 per cent, while public-sector organisations reported one at 14 per cent [9]."))
story.append(P(
    "The following year's publication recorded an increase in the basic skills gap to 57 per "
    "cent, from 49 per cent, while the workforce gap estimate was not presented as having "
    "expanded at the same rate [10]. The divergence is instructive: the number of people in "
    "cybersecurity roles can stabilise or fall slowly while the capability required to use "
    "them increases, because the technology they operate changes faster than the workforce can "
    "be reskilled. For transformation planning, the second measure is usually the binding one."))
story.append(P(
    "The European Union picture is larger but less granular. ENISA's 2025 NIS Investments "
    "study, based on a survey of organisations across the EU, estimated a shortage of 299,000 "
    "in 2024, up 9 per cent on 2023, and 424,000 across the wider European region [7]. The "
    "same study found that organisations struggle more to attract (76 per cent) than to retain "
    "(71 per cent) cybersecurity professionals, and that the main hiring barrier is difficulty "
    "finding candidates with the required skills (45 per cent) rather than salary or "
    "unattractiveness. The most in-demand domains were incident detection and response (38 per "
    "cent), cloud security (37 per cent), security architecture and engineering (35 per cent), "
    "identity and access management (34 per cent), operational technology and industrial "
    "control systems (33 per cent) and network security (31 per cent) [7]."))
story.append(P(
    "North America is represented most heavily in the global sample. In the (ISC)² 2025 study, "
    "respondents were 34 per cent from the United States, 8 per cent from Japan and 6 per cent "
    "from the United Kingdom, meaning the global averages are weighted towards large, "
    "well-surveyed markets [1]. US demand signals are strong: CompTIA recorded nearly 470,000 "
    "US job openings with cybersecurity-related skills between May 2023 and April 2024, "
    "across many job titles rather than a single security role [12]. That figure measures "
    "vacancies, and it will fall when hiring freezes, so it should be read as evidence of "
    "broad-based demand rather than as a current measure of unmet need. The same CompTIA data "
    "show that 59 per cent of organisations cite cybersecurity as a high priority and 56 per "
    "cent report a severe or moderate impact from cybersecurity incidents in the previous "
    "year [12]."))
story.append(P(
    "Asia-Pacific, Latin America and the Middle East and Africa are included in the (ISC)² and "
    "ISACA samples but do not, in the material reviewed, produce a comparable published gap "
    "estimate on the same basis as the UK or EU figures. The honest conclusion is that the "
    "global picture is well evidenced at the aggregate level, moderately evidenced for Europe "
    "and the UK, and thinly evidenced for several large markets at the level of a single "
    "defensible number. That asymmetry is itself relevant to multinational planning: a group "
    "with operations in four regions may have four different evidence bases and should not "
    "assume that a global index predicts local hiring difficulty."))

story.append(P("Table 2. Comparative skills-gap indicators across major 2024-2026 surveys", h2))
story.append(make_table(
    [
        ["Indicator", "Value", "Survey and year"],
        ["At least one critical or significant skills need", "59% (44% in 2024)",
         "(ISC)² Workforce Study, 2025 [1]"],
        ["At least one skills need of any severity", "95%",
         "(ISC)² Workforce Study, 2025 [1]"],
        ["Moderate-to-critical skills gap", "Two-thirds of organisations",
         "WEF Global Cybersecurity Outlook, 2025 [3]"],
        ["High level of security skills shortage", "48% (53% in 2024)",
         "IBM Cost of a Data Breach, 2025 [5]"],
        ["Cybersecurity teams described as understaffed", "55% (57% in 2024)",
         "ISACA State of Cybersecurity, 2025 [2]"],
        ["Enterprises with unfilled cybersecurity positions", "65%",
         "ISACA State of Cybersecurity, 2025 [2]"],
        ["Public-sector organisations lacking the workforce to meet objectives",
         "49% (up 33% on 2024)", "WEF Global Cybersecurity Outlook, 2025 [3]"],
        ["UK businesses with a basic technical skills gap", "49% (57% in 2026)",
         "DSIT UK labour market reports, 2025 and 2026 [9][10]"],
        ["Breaches attributed to capability gaps", "27%",
         "SANS | GIAC Cybersecurity Workforce Report, 2026 [12]"],
    ],
    [8.4 * cm, 4.2 * cm, 6.4 * cm],
))
story.append(P(
    "Note: the surveys use different populations, question wording and reference periods. The "
    "values are presented side by side to show convergent direction, not to be averaged or "
    "summed. Several measure perceptions of a gap; IBM's figure measures the share of "
    "organisations reporting a high shortage in breach research; SANS measures self-reported "
    "attribution of breaches to capability gaps.", cap))

# ---------------------------------------------------------------- 5. impact
story.append(P("5. Impact on digital-transformation roadmaps", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "The business case for cybersecurity investment is usually made in terms of breach cost. "
    "The case for treating skills as a delivery risk is different: it concerns whether a "
    "programme can be designed, operated and retired safely. The sources reviewed support both "
    "claims, but they support them through different mechanisms."))
story.append(P(
    "<b>Time.</b> ISACA found that 38 per cent of respondents said it takes three to six months "
    "to hire for entry-level cybersecurity roles and 39 per cent said the same for non-entry "
    "level roles [2]. These are not rare edge cases; they are the modal experience of a large "
    "share of respondents. When a transformation programme depends on a security architect or "
    "an incident-response lead, a five-month vacancy is not a line item, it is a phase gate "
    "that moves. The SANS 2026 report found that 57 per cent of organisations said skills "
    "shortages delayed projects, and 42 per cent said they limited the ability to adopt new "
    "technologies [12]. The Enterprise Strategy Group's 2024 study found that 65 per cent of "
    "organisations had been impacted by the cybersecurity skills shortage, down from 71 per "
    "cent in 2023 but within a stable range, and that 84 found it difficult to some extent to "
    "recruit and hire cybersecurity professionals [13]."))
story.append(P(
    "<b>Risk.</b> IBM's 2025 research, covering 600 organisations that experienced breaches "
    "between March 2024 and February 2025, put the global average breach cost at USD 4.44 "
    "million, down 9 per cent from USD 4.88 million in 2024, the first decline in five years "
    "and attributed to faster containment supported by AI-powered defences [5]. The same study "
    "found that 48 per cent of organisations had a high level of security skills shortage, "
    "down from 53 per cent, and that those organisations faced an average breach cost of "
    "USD 5.22 million against USD 3.65 million for organisations with low or no shortage. The "
    "difference is roughly USD 1.57 million per organisation, which is the relevant number "
    "for a business case: it is the cost of operating with the gap, not the cost of the gap "
    "itself."))
story.append(P(
    "AI introduces a second, asymmetric risk. IBM found that 20 per cent of organisations "
    "studied suffered a breach involving shadow AI, adding USD 200,321 to the average breach "
    "cost; 97 per cent of organisations that experienced an AI-related incident said they "
    "lacked proper AI access controls; and 63 per cent had no AI governance policies [5]. "
    "These findings matter for transformation roadmaps because they shift part of the risk "
    "from the perimeter to the usage layer. A team that can move fast on generative AI "
    "features but cannot govern who connects which data to which model has not reduced its "
    "exposure; it has relocated it."))
story.append(P(
    "<b>Dependency.</b> When internal capacity is short, organisations buy capability. The "
    "managed security services market was valued at USD 35.68 billion in 2025 and is projected "
    "to reach USD 52.27 billion by 2028 at a 13.6 per cent compound annual rate, driven by "
    "threat complexity, regulatory pressure and persistent skills shortages [16]. ENISA "
    "noted that investment across the EU is shifting from people to technology, while talent "
    "shortages deepen and compliance obligations such as NIS2 drive action [8]. Outsourcing can "
    "compress time-to-coverage, but it transfers authority as well as work. The provider must "
    "be able to see the estate, decide what counts as an incident, and act within the "
    "organisation's risk tolerance. Those are governance choices that cannot be delegated "
    "entirely, and they are difficult to audit once the contract is signed."))
story.append(P(
    "There is also a retention dimension that is easily overlooked in workforce planning. "
    "ISACA found that 66 per cent of cybersecurity professionals said their role was more "
    "stressful than five years ago, that 63 per cent cited the complex threat landscape as "
    "their top stressor, and that 47 per cent named high stress as the top reason for "
    "attrition [2]. The SANS report found that 47 per cent said shortages increased team "
    "burnout [12]. A hiring strategy that only addresses vacancies will fail if the people who "
    "fill the new roles leave within a year. Workload, on-call rotation, escalation paths and "
    "the quality of the business relationship between security and transformation teams are "
    "therefore part of the security skills gap, not a separate human-resources issue."))
story.append(P(
    "<b>Budget.</b> ISACA found that 53 per cent of respondents considered their cybersecurity "
    "budget underfunded, down from 59 per cent, while only 41 per cent expected an increase, "
    "down from 47 per cent [2]. The direction is a modest improvement in perceived funding "
    "pressure, but the expectation of further increases fell. In practice, this means "
    "transformation roadmaps should assume that security funding will be contested rather than "
    "growing automatically, and should build the security case into each phase with measurable "
    "risk reduction rather than as a fixed line that is renewed by inertia."))

# ---------------------------------------------------------------- 6. sectors
story.append(P("6. Sectors most affected", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "The sources do not support a single league table of sectors, and any report that produces "
    "one should be treated cautiously. What they do show is that exposure is concentrated in "
    "organisations where either the regulatory obligation is high, the estate is fragmented, "
    "or the workforce is small relative to the risk it carries."))
story.append(P(
    "<b>Public sector.</b> This is the most consistently flagged group. The World Economic "
    "Forum found that 49 per cent of public-sector organisations indicated they did not have "
    "the workforce to meet their cybersecurity objectives, a 33 per cent increase on 2024, and "
    "that the widening gap affected the public sector disproportionately [3]. Public services "
    "combine legacy estates, statutory availability obligations and procurement cycles that "
    "slow the adoption of modern operating models. The result is a sector where the need is "
    "structural rather than cyclical."))
story.append(P(
    "<b>Charities and small service organisations.</b> The UK data show a striking inversion: "
    "59 per cent of charities reported a basic technical skills gap, against 14 per cent in "
    "the public sector and a 49 per cent business average [9]. Charities often carry personal "
    "data, grant-funded estates and limited specialist payroll. The public-sector figure should "
    "not be read as a general finding that government is better resourced; it reflects the "
    "specific sample and the definitions used in that study."))
story.append(P(
    "<b>Operational technology and industrial environments.</b> ENISA found that 33 per cent "
    "of organisations listed operational technology and security of industrial control systems "
    "among their most in-demand skills, alongside 38 per cent for incident detection and "
    "response and 37 per cent for cloud security [7]. OT/ICS environments combine safety "
    "consequences with security consequences, which raises the cost of a slow hire and the "
    "value of specialist outsourcing. Organisations in these environments should expect "
    "longer procurement and integration lead times than IT-only transformations."))
story.append(P(
    "<b>Small and medium-sized enterprises.</b> The evidence is indirect but consistent. "
    "CompTIA found that 53 per cent of companies were considering new cybersecurity hiring "
    "and 56 per cent planned to pursue training for their cybersecurity workforce, with 42 "
    "per cent planning to offer certifications [12]. SMEs typically cannot sustain a "
    "specialist team across every domain, which makes shared services and managed providers "
    "more attractive, but also makes them dependent on a market whose providers face the same "
    "recruitment constraints."))
story.append(P(
    "Financial services and healthcare were not separately quantified in the sources reviewed, "
    "even though both are frequently described as high-exposure. The absence of a comparable "
    "figure is a gap in the public evidence base, not evidence of low risk. A responsible "
    "report should say that rather than importing a sector ranking from commentary."))

# ---------------------------------------------------------------- 9. recommendations
story.append(P("9. Recommendations for IT leaders", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "The recommendations below follow from the evidence rather than from generic practice. Each "
    "is stated with an owner and a measurable indicator so that it can be tracked in a "
    "portfolio review.", lead))
story.append(P(
    "<b>1. Treat cybersecurity capacity as a programme dependency with a delivery date.</b> "
    "For each major transformation, name the security roles required, the time to fill them "
    "using the organisation's own hiring data, and the mitigation for a delay. ISACA's finding "
    "that 38 per cent of respondents take three to six months to hire even at entry level "
    "should be used as a planning assumption, not a worst case [2]. Owner: transformation "
    "portfolio office, with the security lead. Indicator: share of phases with a validated "
    "security staffing plan before build starts."))
story.append(P(
    "<b>2. Separate headcount gaps from skills gaps in resourcing decisions.</b> Because "
    "95 per cent of respondents reported at least one skills need and 59 per cent reported "
    "critical or significant needs, a plan that only counts vacancies will under-invest in "
    "the capabilities that actually constrain delivery [1]. Owner: security operations and "
    "workforce planning. Indicator: skills-need heat map by role, reviewed quarterly."))
story.append(P(
    "<b>3. Fund internal pipelines before external hiring surge.</b> The decline in training "
    "non-security staff into security roles, from 41 per cent to 29 per cent, is a reversible "
    "decision and a likely source of future shortage [2]. A credible target is a defined "
    "number of internal candidates per senior vacancy, with paid training time and a "
    "retention commitment. Owner: HR and security leadership. Indicator: internal fill rate "
    "for critical roles and time to productivity for internal transitions."))
story.append(P(
    "<b>4. Govern AI use before scaling it.</b> With 97 per cent of organisations that "
    "experienced an AI-related incident lacking proper access controls, and 63 per cent "
    "without AI governance policies, the governance gap is larger than the technical gap in "
    "many cases [5]. Require an inventory of AI use cases, data classification, access "
    "controls and an incident path before production deployment. Owner: CISO with the AI "
    "product owner. Indicator: share of production AI systems with an approved governance "
    "record."))
story.append(P(
    "<b>5. Use managed services for coverage, not for accountability.</b> Outsourcing can "
    "compress time-to-coverage, but incident authority, data residency and liability must be "
    "contracted explicitly and tested through tabletop exercises. Owner: CISO and procurement. "
    "Indicator: mean time to detect and respond against agreed service levels, reviewed "
    "quarterly with the provider."))
story.append(P(
    "<b>6. Design for retention, not just recruitment.</b> With 66 per cent of professionals "
    "reporting more stressful roles and 47 per cent naming stress as the top attrition reason, "
    "workload and on-call design are workforce measures [2]. Track overtime, on-call rotations "
    "and exit reasons by team. Owner: security operations management. Indicator: voluntary "
    "attrition in specialist roles and burnout indicators."))
story.append(P(
    "<b>7. Align training to the skills that are actually missing.</b> The priority list is "
    "specific: AI, cloud security, risk assessment, application security and engineering/GRC "
    "[1]. Generic awareness training will not close these gaps. Owner: learning and "
    "development with security architecture. Indicator: certification and demonstrated "
    "competence in the top five priority skills."))
story.append(P(
    "<b>8. Re-base the roadmap annually against local evidence.</b> Regional estimates differ "
    "in method and magnitude, and the UK gap stabilised while skills gaps rose [9][10]. Use "
    "the most recent official labour-market data for each market, and avoid applying a global "
    "index to a local hiring decision. Owner: workforce planning with national security leads. "
    "Indicator: annual refresh of the regional skills-gap assessment and the resulting "
    "resourcing changes."))

# ---------------------------------------------------------------- 10. limitations
story.append(P("10. Limitations", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "This is a synthesis of published research, not a primary study. Survey responses are "
    "perceptions, samples are self-selected to varying degrees, and question wording differs "
    "across publishers. Gap estimates combine modelling assumptions that are not fully "
    "comparable across reports, and the absence of a global headcount figure in the (ISC)² "
    "2025 study limits direct trend analysis [1]. Market-size figures are forecasts and should "
    "be treated as directional. The evidence base also over-represents large, well-surveyed "
    "markets: the largest respondent group in the flagship study was American, and several "
    "large regions lack a comparable published estimate [1]. The report does not evaluate "
    "individual vendors or products, and it does not provide legal or regulatory advice. Where "
    "a figure could not be verified to a primary source, it has been omitted rather than "
    "inferred."))

# ---------------------------------------------------------------- bibliography
story.append(P("Bibliography", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))

bib = ParagraphStyle("bib", parent=body, fontSize=8, leading=10.2, alignment=TA_LEFT,
                    leftIndent=1.1 * cm, firstLineIndent=-1.1 * cm, spaceAfter=4)
story.append(P(
    "[1] (ISC)² (2025) 2025 Cybersecurity Workforce Study. Alexandria, VA: (ISC)². "
    "https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study", bib))
story.append(P(
    "[2] ISACA (2025) State of Cybersecurity 2025: Global update on workforce efforts, "
    "resources, and cybersecurity operations. Schaumburg, IL: ISACA. "
    "https://www.isaca.org/about-us/newsroom/press-releases/2025/state-of-cybersecurity-2025-global-press-release", bib))
story.append(P(
    "[3] World Economic Forum (2025) Global Cybersecurity Outlook 2025. Geneva: World Economic "
    "Forum. https://www.weforum.org/publications/global-cybersecurity-outlook-2025", bib))
story.append(P(
    "[4] World Economic Forum (2025) Future of Jobs Report 2025. Geneva: World Economic Forum. "
    "https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf", bib))
story.append(P(
    "[5] IBM (2025) Cost of a Data Breach Report 2025. Somers, NY: IBM. "
    "https://www.ibm.com/reports/data-breach", bib))
story.append(P(
    "[6] ENISA (2025) ENISA Threat Landscape 2025. Athens: European Union Agency for "
    "Cybersecurity. "
    "https://www.enisa.europa.eu/sites/default/files/2025-11/ENISA%20Threat%20Landscape%202025.pdf", bib))
story.append(P(
    "[7] ENISA (2025) NIS Investments 2025: Main report. Athens: European Union Agency for "
    "Cybersecurity. "
    "https://www.enisa.europa.eu/sites/default/files/2025-12/NIS%20Investments%202025%20-%20Main%20report.pdf", bib))
story.append(P(
    "[8] ENISA (2026) ENISA reveals the State of Cybersecurity in the Union. Athens: European "
    "Union Agency for Cybersecurity. "
    "https://www.enisa.europa.eu/news/enisa-reveals-the-state-of-cybersecurity-in-the-union", bib))
story.append(P(
    "[9] Department for Science, Innovation and Technology (2025) Cyber security skills in the "
    "UK labour market 2025. London: DSIT. "
    "https://www.gov.uk/government/publications/cyber-security-skills-in-the-uk-labour-market-2025", bib))
story.append(P(
    "[10] Department for Science, Innovation and Technology (2026) Cyber security skills in "
    "the UK labour market 2026. London: DSIT. "
    "https://www.gov.uk/government/publications/cyber-security-skills-in-the-uk-labour-market-2026", bib))
story.append(P(
    "[11] CompTIA (2025) State of the Tech Workforce 2025. Downers Grove, IL: CompTIA. "
    "https://www.comptia.org/en-us/resources/research/state-of-the-tech-workforce-2025/", bib))
story.append(P(
    "[12] SANS Institute (2026) SANS | GIAC Cybersecurity Workforce Research Report 2026 "
    "(press announcement). San Antonio, TX: SANS Institute. "
    "https://www.sans.org/press/announcements/sans-research-cybersecurity-talent-shortage-narrative-wrong-real-crisis-what-your-team-doesnt-know-starting-ai", bib))
story.append(P(
    "[13] Oltsik, J. (2024) The Life and Times of Cybersecurity Professionals, Volume VII. "
    "Somerset, NJ: Enterprise Strategy Group. "
    "https://issa.org/wp-content/uploads/2024/11/eBook-The-Life-and-Times-of-Cybersecurity-Professionals-Volume-VII-2024.pdf", bib))
story.append(P(
    "[14] Spanou, D. (2024) The EU Cybersecurity Skills Academy: A silver bullet to address "
    "the cyber security skills gap in the European Union? Cyber Security: A Peer-Reviewed "
    "Journal, 7(3), 229-236. "
    "https://econpapers.repec.org/article/azacsj000/y_3a2024_3av_3a7_3ai_3a3_3ap_3a229-236.htm", bib))
story.append(P(
    "[15] Dillon, R. and Tan, K.-L. (2024) Cybersecurity workforce landscape, education, and "
    "industry growth prospects in Southeast Asia. Journal of Tropical Futures. "
    "https://journals.sagepub.com/doi/full/10.1177/27538931231176903", bib))
story.append(P(
    "[16] Frost & Sullivan (2025) Managed Security Services Sector, Global, 2023-2028. "
    "Frost & Sullivan. "
    "https://store.frost.com/managed-security-services-sector-global-2023-2028.html", bib))

story.append(Spacer(1, 10))
story.append(P(
    "End of report. All figures are attributed to the publisher and year cited. Estimates are "
    "identified as estimates in the text and in Table 1.", small))

doc = SimpleDocTemplate(
    OUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm,
    bottomMargin=2.2 * cm, title="Global cybersecurity workforce shortage and digital transformation",
    author="Independent research report", subject="Research report",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader
_r = PdfReader(OUT)
_txt = "".join((p.extract_text() or "") for p in _r.pages)
print("PAGES", len(_r.pages), "WORDS", len(_txt.split()))

# ---------------------------------------------------------------- 7. skills
story.append(P("7. What skills are missing, and why the mix matters", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "The shortage is often described as a shortage of cyber professionals. The evidence "
    "suggests a more precise problem: a shortage of people who can combine technical depth "
    "with judgement, communication and operational discipline. ISACA's 2025 survey found that "
    "adaptability was the top qualification factor at 61 per cent, followed closely by prior "
    "cybersecurity experience at 60 per cent. When respondents identified skills gaps, soft "
    "skills were the most commonly cited category at 59 per cent, led by critical thinking "
    "(57 per cent), communication (56 per cent) and problem-solving (47 per cent) [2]."))
story.append(P(
    "There is a perception gap between employers and candidates. The (ISC)² study found that "
    "strong communication was the most in-demand skill at 59 per cent, while hiring managers "
    "ranked it third at 48 per cent [1]. Technical priorities were more convergent: AI at 41 "
    "per cent and cloud security at 36 per cent appeared near the top of both lists. The "
    "pattern is consistent with a labour market that over-invests in tool-specific training "
    "and under-invests in the communication and judgement skills that determine whether a "
    "technical recommendation is understood and adopted by the business."))
story.append(P(
    "The UK data show the same dynamic from the inside. The share of cybersecurity businesses "
    "reporting a lack of technical skills among existing employees rose from 18 per cent in "
    "the 2021 report to 28 per cent in 2025, even as headcount grew by 5 per cent [9]. "
    "CompTIA's State of the Tech Workforce 2025 puts US net technology employment at "
    "9,607,925, up 1.2 per cent (about 72,500) in 2024, with a median technology salary of "
    "USD 112,667 and 2.53 million employer job postings [11]. Growth is real but slow, which "
    "means the sector cannot rely on volume hiring alone to close capability gaps."))
story.append(P(
    "Artificial intelligence is now the single most cited skill need at 41 per cent, ahead of "
    "cloud security [1]. Adoption is broad but governance is thin: 53 per cent of UK businesses "
    "reported using AI in day-to-day operations, 65 per cent expected demand for AI skills to "
    "grow over the following 12 months, and only 42 per cent had provided any AI training [9]. "
    "ISACA found that 47 per cent of respondents had helped develop AI governance, up from 35 "
    "per cent, and 40 per cent had been involved in AI implementation, up from 29 per cent; "
    "the most common security-operations uses were threat detection (32 per cent), endpoint "
    "security (30 per cent) and routine task automation (28 per cent) [2]. ENISA's Threat "
    "Landscape 2025, covering 4,875 incidents between July 2024 and June 2025, found phishing "
    "remained the dominant initial intrusion vector at 60 per cent [6]. The implication is "
    "that AI changes the demand for skills faster than it changes the underlying threat "
    "profile, and that governance capability is now a security skill rather than a "
    "compliance afterthought."))
story.append(P(
    "The peer-reviewed literature reaches a compatible conclusion. Spanou (2024) argues that "
    "the EU Cybersecurity Skills Academy, launched under the European Year of Skills, can "
    "address the mismatch between available training and market demand by acting as a single "
    "point of access to funded cyber training, but only if provision is aligned to employer "
    "needs rather than to existing course catalogues [14]. Dillon and Tan (2024) find a similar "
    "pattern in Southeast Asia, where interest in cybersecurity is rising but educational "
    "offerings do not yet match the competencies the industry requires, leaving a transition "
    "gap for employers [15]. Both studies point to the same policy lever: demand-side "
    "alignment of training, not simply more training."))

# ---------------------------------------------------------------- 8. mitigation
story.append(P("8. Mitigation strategies and their limits", h1))
story.append(HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=0, spaceAfter=6))
story.append(P(
    "Mitigation in this literature falls into four routes: build internal capability, automate "
    "and augment operations, buy capability through managed services, and change the "
    "incentives through regulation and education. Each has evidence, and each has a failure "
    "mode that is visible in the same sources."))
story.append(P(
    "<b>Upskilling and internal pipelines.</b> This is the most direct response and the least "
    "funded. ISACA found that only 29 per cent of enterprises provided training that moved "
    "non-security staff into security roles, down from 41 per cent the previous year, even "
    "though 46 per cent said more than half of their current cyber staff had transitioned "
    "from outside the field [2]. CompTIA found stronger intent: 78 per cent planned to pursue "
    "training for their cybersecurity workforce, 56 per cent planned to offer certifications "
    "and 53 per cent were considering new hiring [12]. The gap between intent and delivery is "
    "the central workforce problem. Training also takes time: the UK data show that although "
    "65 per cent of businesses expected AI-skill demand to grow, only 42 per cent had "
    "provided AI training, and the share of employers reporting existing-employee skill gaps "
    "was still rising [9]."))
story.append(P(
    "<b>Automation, AI and augmented operations.</b> Automation can absorb routine work and "
    "free specialists for judgement-heavy tasks, but it does not remove the need for people "
    "who can design, monitor and override the automation. ISACA's finding that 28 per cent of "
    "security-operations use of AI was routine task automation is modest, which suggests most "
    "organisations are still early in the shift [2]. The risk is uneven: IBM found that "
    "organisations without AI access controls or governance were more likely to suffer AI-"
    "related breaches, and that shadow AI added cost to the average incident [5]. Automation "
    "should therefore be framed as capability extension with a named owner, not as headcount "
    "reduction in security teams."))
story.append(P(
    "<b>Managed security services.</b> Outsourcing addresses time-to-coverage because it "
    "transfers recruiting, onboarding and 24/7 operational burden. The market was valued at "
    "USD 35.68 billion in 2025 and is projected to reach USD 52.27 billion by 2028, growing "
    "at 13.6 per cent annually [16]. The constraint is on the provider side: the same analyst "
    "shortage that drives customers outward also limits how quickly a provider can add "
    "capacity, and providers compete for the same scarce individuals. Outsourcing also moves "
    "authority. Questions of data residency, incident authority and liability must be settled "
    "before contract, and the arrangement should be reviewed against actual detection and "
    "response performance rather than invoice volume."))
story.append(P(
    "<b>Regulation, education and workforce policy.</b> Regulation can create demand for "
    "controls and therefore for skills, but it can also create compliance work that competes "
    "with transformation. ENISA's NIS Investments 2025 report found that talent shortages "
    "deepened while compliance obligations such as NIS2 drove action, and that investment was "
    "shifting from people to technology [7][8]. Peer-reviewed work suggests that funded, "
    "employer-aligned training platforms can widen access, but that their effect depends on "
    "curriculum relevance and on employers recognising the credentials [14][15]. Education "
    "policy is a ten-year instrument; it cannot fix a vacancy this quarter, but it determines "
    "the supply curve for the next transformation cycle."))

story.append(P("Table 3. Comparative assessment of mitigation routes", h2))
story.append(make_table(
    [
        ["Route", "Evidence", "Main limit", "Best suited to"],
        ["Upskilling and internal pipelines",
         "78% plan workforce training; 29% train non-security staff, down from 41% [2][12]",
         "Slow; competes with delivery deadlines; training intent exceeds delivery",
         "Retention-critical roles; succession for architecture and IR"],
        ["Automation and AI augmentation",
         "28% use AI for routine automation; shadow AI added USD 200,321 to breach cost [2][5]",
         "Requires governance and skilled operators; can relocate risk rather than remove it",
         "Triage, monitoring and repetitive investigation at scale"],
        ["Managed security services",
         "Market USD 35.68bn in 2025, 13.6% CAGR to 2028 [16]",
         "Provider faces the same analyst shortage; authority and data-residency risk",
         "24/7 coverage, SMEs, specialist IR and OT/ICS surge capacity"],
        ["Regulation and education",
         "EU Skills Academy; SEA education mismatch [14][15]",
         "Ten-year horizon; compliance work can crowd out transformation",
         "Long-run supply; sector curricula; credential recognition"],
    ],
    [3.1 * cm, 4.5 * cm, 4.6 * cm, 4.8 * cm],
))
story.append(P(
    "The routes are complementary rather than alternative. A roadmap that relies only on "
    "hiring will slow down; one that relies only on outsourcing will create dependency and "
    "may still lack the internal knowledge to govern the provider. The strongest combination "
    "visible in the evidence is a managed service for coverage, a funded internal pipeline "
    "for judgement and ownership, and automation that is governed rather than assumed.", cap))