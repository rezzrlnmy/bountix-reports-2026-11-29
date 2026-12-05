# -*- coding: utf-8 -*-
"""Builds the Bountix research report: cybersecurity skills gap and digital transformation."""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                               Spacer, Table, TableStyle, PageBreak, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PDF = os.path.join(OUT, "bountix_cmx4h6bi70224kc2pvqd17y84.pdf")

NAVY = colors.HexColor("#14263B")
INK = colors.HexColor("#1D2733")
GREY = colors.HexColor("#5B6773")
LIGHT = colors.HexColor("#EEF2F6")
RULE = colors.HexColor("#C3CCD5")
AMBER = colors.HexColor("#8A4B08")
PALE_AMBER = colors.HexColor("#FBF1E3")

try:
    pdfmetrics.registerFont(TTFont("Inter", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("Inter-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("Inter-It", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"))
    pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-It")
    BODY = "Inter"
except Exception:
    BODY = "Helvetica"

ss = getSampleStyleSheet()

def st(name, **kw):
    base = dict(fontName=BODY, fontSize=9.2, leading=12.2, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "title": st("title", fontName=BODY + "-Bold", fontSize=19.0, leading=22.0,
                alignment=TA_LEFT, spaceAfter=4),
    "kicker": st("kicker", fontSize=7.6, leading=9.2, textColor=AMBER,
                 fontName=BODY + "-Bold", alignment=TA_LEFT, spaceAfter=5),
    "sub": st("sub", fontSize=10.4, leading=13.4, textColor=colors.HexColor("#33414F"),
              alignment=TA_LEFT, spaceAfter=7),
    "meta": st("meta", fontSize=7.7, leading=10.0, alignment=TA_LEFT,
               textColor=colors.HexColor("#3C4854")),
    "h1": st("h1", fontName=BODY + "-Bold", fontSize=13.0, leading=15.8, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=10, spaceAfter=4),
    "h2": st("h2", fontName=BODY + "-Bold", fontSize=10.1, leading=12.8, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=7, spaceAfter=2),
    "b": st("b", spaceAfter=4.4),
    "bul": st("bul", leftIndent=11, bulletIndent=2, spaceAfter=2.6),
    "small": st("small", fontSize=7.6, leading=9.8, textColor=GREY, alignment=TA_LEFT, spaceAfter=3),
    "cell": st("cell", fontSize=7.0, leading=8.6, alignment=TA_LEFT, spaceAfter=0),
    "cellb": st("cellb", fontName=BODY + "-Bold", fontSize=7.0, leading=8.6,
                alignment=TA_LEFT, spaceAfter=0),
    "cellh": st("cellh", fontName=BODY + "-Bold", fontSize=7.0, leading=8.6,
                textColor=colors.white, alignment=TA_LEFT, spaceAfter=0),
    "callout": st("callout", fontSize=8.6, leading=11.2, alignment=TA_LEFT,
                  textColor=colors.HexColor("#3A2A12"), spaceAfter=0),
    "bib": st("bib", fontSize=8.0, leading=10.4, alignment=TA_LEFT, spaceAfter=4.4),
}

def P(t, s="b"):
    return Paragraph(t, S[s])

def B(t):
    return Paragraph(t, S["bul"], bulletText="\u2022")

def table(header, rows, widths):
    data = [[Paragraph(h, S["cellh"]) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), S["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    cmds = [("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("GRID", (0, 0), (-1, -1), 0.35, RULE),
            ("LEFTPADDING", (0, 0), (-1, -1), 3.4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3.4),
            ("TOPPADDING", (0, 0), (-1, -1), 2.6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F6F8FA")))
    t.setStyle(TableStyle(cmds))
    return t

def callout(title, body, kind="amber"):
    bg, bar = (PALE_AMBER, AMBER) if kind == "amber" else (LIGHT, NAVY)
    t = Table([[Paragraph(f"<b>{title}</b><br/>{body}", S["callout"])]], colWidths=[7.06 * inch])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg),
                          ("LINEBEFORE", (0, 0), (0, -1), 2.4, bar),
                          ("LEFTPADDING", (0, 0), (-1, -1), 7),
                          ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                          ("TOPPADDING", (0, 0), (-1, -1), 5),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t

class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        BaseDocTemplate.__init__(self, fn, pagesize=letter,
            leftMargin=0.72 * inch, rightMargin=0.72 * inch,
            topMargin=0.80 * inch, bottomMargin=0.72 * inch, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="n")
        self.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=self.deco)])

    def deco(self, c, d):
        c.saveState()
        c.setStrokeColor(RULE); c.setLineWidth(0.5)
        y = letter[1] - 0.64 * inch
        c.line(0.72 * inch, y, letter[0] - 0.72 * inch, y)
        c.setFont(BODY, 6.9); c.setFillColor(GREY)
        c.drawString(0.72 * inch, letter[1] - 0.57 * inch,
                     "Bountix research  |  Cybersecurity skills gap and digital transformation")
        c.drawRightString(letter[0] - 0.72 * inch, letter[1] - 0.57 * inch,
                         "Order cmx4h6bi70224kc2pvqd17y84")
        c.line(0.72 * inch, 0.60 * inch, letter[0] - 0.72 * inch, 0.60 * inch)
        c.drawString(0.72 * inch, 0.46 * inch,
                     "Public sources only. All estimates labelled. Not legal or investment advice.")
        c.drawRightString(letter[0] - 0.72 * inch, 0.46 * inch, f"Page {c.getPageNumber()}")
        c.restoreState()

# ---------------------------------------------------------------- content

B = []

def title_block():
    meta = Table(
        [[Paragraph("<b>Prepared for</b><br/>IT, security and transformation leaders", S["meta"]),
          Paragraph("<b>Order / bounty</b><br/>cmx4h6bi70224kc2pvqd17y84<br/>cmx4h4o8d021ckc2pyh7wa43y", S["meta"]),
          Paragraph("<b>Date</b><br/>3 December 2026", S["meta"]),
          Paragraph("<b>Evidence base</b><br/>14 public sources, 2024-2026", S["meta"])],
         [Paragraph("<b>Scope</b><br/>Global, with named coverage of the United States, the United Kingdom, the European Union, Latin America, the Middle East and Africa, and Asia-Pacific", S["meta"]),
          Paragraph("<b>Evidence rule</b><br/>Every figure carries a named source and date; estimates are labelled", S["meta"]),
          Paragraph("<b>Structure</b><br/>Executive summary, method, findings, recommendations, bibliography", S["meta"]),
          Paragraph("<b>Companion files</b><br/>None required; one PDF", S["meta"])]],
        colWidths=[1.72 * inch] * 4, hAlign="LEFT")
    meta.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("TOPPADDING", (0, 0), (-1, -1), 3),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("LINEBELOW", (0, 0), (-1, 0), 0.4, colors.HexColor("#D5DCE3"))]))
    return [
        Paragraph("BOUNTIX RESEARCH  /  CYBERSECURITY WORKFORCE AND DIGITAL TRANSFORMATION", S["kicker"]),
        Paragraph("The cybersecurity skills gap and its impact on enterprise digital-transformation roadmaps", S["title"]),
        Paragraph("Global evidence, regional variation and mitigation for leaders planning multi-year programmes", S["sub"]),
        meta,
        Spacer(1, 6),
        callout("Bottom line",
                "The shortage is better described as a capability gap than a pure headcount gap. The last global headcount "
                "estimate, roughly 4.8 million unfilled roles published by ISC2 in 2024, was not repeated in its 2025 study, "
                "which instead found that 95% of more than 16,000 respondents reported at least one skills need and 59% "
                "described their needs as critical or significant. For transformation leaders the practical consequence is "
                "narrower: programmes should be planned around demonstrable skills, absorbed vendor and managed-service "
                "capacity, and explicit contingency for the people who will not be available when the schedule slips. "
                "That is an assessment of the evidence, not a forecast.", "amber"),
    ]

B += title_block()
B.append(PageBreak())

# 1. Executive summary
B.append(P("1. Executive summary", "h1"))

B.append(P(
    "Organisations are funding digital transformation at the same time as they struggle to recruit the people who can "
    "secure, integrate and operate what they build. The evidence gathered for this report shows a workforce problem that "
    "is real, widely distributed and increasingly measured in capability rather than headcount. It does not support a "
    "single global figure that can be dropped into a business case. It supports a set of regional and sectoral findings "
    "that are specific enough to change how a programme is resourced, scheduled and contracted."))

B.append(P(
    "The clearest recent measurement is ISC2's 2025 Cybersecurity Workforce Study, based on 16,029 respondents across "
    "North America, Latin America, Asia-Pacific and Europe, the Middle East and Africa (ISC2, 2025). ISC2 deliberately "
    "withdrew its global workforce-gap estimate that year, arguing that skills needs now matter more than raw staffing "
    "levels. The supporting numbers are nonetheless striking: 95% of respondents reported at least one skills need, up "
    "5 percentage points on 2024, while 59% described critical or significant skills needs, a 15-point increase. AI "
    "(41%) and cloud security (36%) were the most cited needs. Earlier, ISC2's 2024 study had estimated a global gap of "
    "about 4.8 million people, and the World Economic Forum's 2025 survey of organisations cited a shortfall range of "
    "2.8 million to 4.8 million (WEF, 2025a). The range, not the midpoint, is the honest summary."))

B.append(P(
    "The consequences for transformation roadmaps are indirect but measurable. ISACA's 2025 survey of more than 3,800 "
    "professionals found that 55% of cybersecurity teams were understaffed and 65% had unfilled positions, while only "
    "29% of enterprises had trained non-security staff to move into security roles, down from 41% a year earlier (ISACA, "
    "2025). Half of respondents reported difficulty retaining cyber talent, and 66% said their role was more stressful "
    "than five years ago, with high stress the top reason for attrition cited by 47%. The UK government's 2025 labour "
    "market analysis found a workforce of about 143,000, a net gap of about 3,800, and 49% of businesses reporting a "
    "basic technical skills gap, with 32,370 core cyber postings, down 33% year on year (DSIT, 2025). Fewer vacancies "
    "did not mean less pressure; they partly reflect hiring difficulty and screening thresholds."))

B.append(P(
    "The financial case for treating skills as a programme risk is anchored in breach-cost evidence. IBM's 2025 Cost of a "
    "Data Breach Report put the global average at USD 4.44 million, down 9% from USD 4.88 million in 2024, while the "
    "United States reached a record USD 10.22 million (IBM, 2025). The 2026 edition recorded a rebound to USD 4.99 "
    "million, up 12% (IBM, 2026). Skills shortage was the named challenge for 86% of organisations in Cisco's 2025 "
    "Cybersecurity Readiness Index, and only 4% of respondents achieved a mature readiness level (Cisco, 2025). "
    "Those figures do not prove that every delayed programme was delayed by hiring, but they justify treating skills "
    "shortage as a budget line with a price, not as an HR nuisance."))

B.append(callout("What this report concludes",
                "First, the global headcount gap is unstable as a metric: publishers revised it, widened its range, and in "
                "one case withdrew it. Second, the persistent signal is skills: nearly every team reports some need, and "
                "the most acute needs are in AI, cloud security, risk assessment and application security. Third, the "
                "modest but consistent UK and US data show demand growing faster than entry supply. Fourth, mitigation "
                "works only when it is tied to role design and retention; training alone has not kept pace. Fifth, "
                "managed services and automation are legitimate mitigations but introduce their own dependency risks that "
                "procurement must govern.", ""))

B.append(P(
    "The remainder of the report sets out the evidence base and method (section 2), the size and shape of the gap "
    "(section 3), regional variation with Table 1 (section 4), implications for digital-transformation roadmaps "
    "(section 5), the sectors most exposed (section 6), mitigation options (section 7), recommendations "
    "(section 8) and the limits of the evidence (section 9)."))

# 2. Purpose, scope and evidence base
B.append(P("2. Purpose, scope and evidence base", "h1"))

B.append(P(
    "The purpose of this report is to give decision-makers an evidence-based account of how the cybersecurity skills "
    "gap affects the planning, delivery and risk profile of enterprise digital-transformation programmes. It addresses "
    "three questions. How large is the gap, and how should the large published estimates be read? Which sectors and "
    "regions are most exposed, and on what evidence? What mitigation strategies are supported by the literature, and "
    "where does the evidence run out?"))

B.append(P(
    "The scope is global. Named coverage is provided for the United States, the United Kingdom, the European Union, "
    "Latin America, the Middle East and Africa, and Asia-Pacific, together with a global aggregate. That is seven "
    "geographies in total. The report covers workforce supply and demand, skills demand, staffing and retention "
    "measures, breach-cost outcomes, and mitigation approaches including upskilling, automation and managed security "
    "services. It does not cover product pricing, vendor sales pitches, or individual career advice. It is a desk "
    "review of published research and official statistics; no primary survey was fielded, and no client data were used."))

B.append(P(
    "The evidence base comprises 14 public sources published between 2024 and 2026, drawn from professional bodies, "
    "government departments, international agencies, statistical offices and industry research. Sources were selected "
    "for named authorship or institutional responsibility, a stated methodology or a citable publication date, and "
    "quantitative or policy content directly relevant to the questions above. Where a source is an industry survey of "
    "self-reported practice, that limitation is recorded in the text rather than smoothed away. The bibliography gives "
    "full attribution and dates."))

# 3. Methodology
B.append(P("3. Methodology and the limits of the evidence", "h1"))

B.append(P("3.1 Review approach", "h2"))
B.append(P(
    "The review used a structured desk-research method. Sources were identified through targeted searches of publisher "
    "and agency publications, institutional reports and official statistical releases, then screened against three "
    "criteria: the source must name its publisher and publication date; it must report a figure, survey result or "
    "policy position that bears on workforce supply, demand or organisational impact; and it should be published within "
    "the last five years. Where two sources reported the same construct differently, both were retained and the "
    "disagreement was reported rather than averaged."))

B.append(P(
    "Data were extracted into a common frame: geography, year, population or sample, measure, value, and source. "
    "Measures were then compared only where their definitions were compatible. Workforce-gap estimates were treated as "
    "distinct from skills-need prevalence, from staffing ratios and from job-posting volumes, because each answers a "
    "different question. A gap is the distance between demand and supply; a skills need is a self-reported capability "
    "shortfall; a vacancy count is an employer's stated requirement. Mixing them is the most common error in this "
    "field and is avoided here."))

B.append(P(
    "Every quantitative statement in this report is attributed to a named source with a year. Figures described by "
    "their publisher as estimates, or that rest on projection or extrapolation, are labelled as estimates. Where a "
    "figure is an analyst or vendor estimate, that is stated. The report contains no statistical modelling, no primary "
    "data collection and no attempt to forecast beyond the projection periods stated by the source."))

B.append(P("3.2 Limitations", "h2"))
B.append(P(
    "Four limits matter. First, most sources are surveys of self-reported practice, often conducted by the bodies that "
    "also sell training or services. Response rates, sampling frames and question wording are not always disclosed in "
    "summary form, and self-reported skills needs are not the same as measured competency. Second, definitions differ: "
    "a workforce gap may count net entrants, all unfilled roles, or the difference between required and active staff. "
    "The 2024 and 2025 ISC2 figures are therefore not a time series. Third, the evidence is heavily weighted towards "
    "high-income economies and towards organisations large enough to run surveys. Middle Eastern, African and smaller "
    "market data are thinner, and their absence should not be read as an absence of risk. Fourth, the literature "
    "largely documents correlation between skills shortages and stated operational strain; it rarely isolates "
    "causation, and this report does not claim that a specific delay was caused by a specific vacancy."))

B.append(P(
    "A fifth limit is temporal. Several 2025 and 2026 sources describe conditions in 2024 or 2025. They remain the "
    "best available evidence at the time of writing, but labour markets move, and a figure from 2024 should not be "
    "presented as a 2026 fact. Where that distinction matters, it is flagged."))

# 4. The size and shape of the gap
B.append(P("4. The size and shape of the gap", "h1"))

B.append(P("4.1 The headline number is unstable, and that is the finding", "h2"))
B.append(P(
    "The most quoted statistic in the field is a global workforce gap. ISC2's 2024 study reported approximately 4.76 "
    "million people, an increase of about 19% on the previous year, against an estimated active workforce of about "
    "5.47 million (ISC2, 2024, as reported in secondary summaries). The figure was not a count of advertised jobs; "
    "it was the difference between the number of professionals respondents said their organisations required and the "
    "number of active professionals. That definition makes it a survey-derived need estimate, not a vacancy register."))

B.append(P(
    "ISC2's 2025 study, published on 4 December 2025, did not publish a gap estimate at all. The publisher explained "
    "that respondents had prioritised critical skills over more people, and that previous gap measures no longer "
    "described the market (ISC2, 2025). The World Economic Forum's Global Cybersecurity Outlook 2025, which drew on a "
    "separate organisational survey, presented a range instead: estimates of the shortfall ranged from 2.8 million to "
    "4.8 million professionals (WEF, 2025a). A range is more defensible than a point estimate, but it also shows how "
    "much depends on definition and sample. The practical conclusion is that a global headcount figure should be "
    "quoted only with its year, its definition and its uncertainty range."))

B.append(P(
    "The absence of a 2025 ISC2 gap estimate has a further implication. Leaders who cite 4.8 million as a current "
    "fact are out of date. A more defensible statement is that the demand for cyber skills continues to outpace supply "
    "in most surveyed markets, while the magnitude of the shortfall is uncertain and may be smaller or larger than "
    "earlier estimates implied. That is less quotable and more useful for planning."))

B.append(P("4.2 Skills needs are near-universal and increasingly specific", "h2"))
B.append(P(
    "The 2025 ISC2 study found that 95% of respondents reported at least one skills need, up 5 percentage points on "
    "2024, and that 59% described critical or significant needs, up 15 points. Of those, 23% reported one or more "
    "critical skills needs and a further 36% reported significant shortages. Only 5% said their teams had no current "
    "skills needs (ISC2, 2025). The most cited need was AI at 41%, followed by cloud security at 36%, risk assessment "
    "at 29%, application security at 28%, and security engineering and governance, risk and compliance at 27% each. "
    "The ranking matters as much as the total: the bottleneck is shifting towards AI-related and cloud-related "
    "capability, not towards general network administration."))

B.append(P(
    "ISACA's 2025 survey, conducted in the second quarter with more than 3,800 professionals, pointed in the same "
    "direction. It found that 55% of respondents believed their cybersecurity team was understaffed, down slightly "
    "from 57% the previous year, and that 65% had unfilled cybersecurity positions. Soft skills were the largest "
    "reported gap at 59%, up from 51%, with cloud computing second at 37% (ISACA, 2025). The combination is notable: "
    "even as headcount pressure appears to stabilise, the capability mix required is changing faster than teams can "
    "absorb it. Adaptability was the top qualification factor at 61%, with prior cybersecurity experience close behind "
    "at 60%, which suggests employers are weighting judgement and applied experience over formal certification alone."))

B.append(P("4.3 Demand is growing faster than entry supply in several markets", "h2"))
B.append(P(
    "The United States illustrates the demand side with the clearest official projection. The Bureau of Labor "
    "Statistics projects information security analyst employment to rise from 192,900 in 2025 to 233,400 in 2035, a "
    "21% increase and about 40,600 additional jobs, with roughly 14,100 openings each year on average (BLS, 2025). "
    "That is much faster than the 3.1% projected growth across all occupations. Growth in demand does not by itself "
    "prove a shortage, but it raises the required annual intake and makes the consequences of a weak pipeline more "
    "visible."))

B.append(P(
    "The UK data show the same dynamic in a smaller, better-measured market. The Department for Science, Innovation and "
    "Technology estimated about 143,000 people employed in UK cyber security roles in 2024, up 5% on the previous "
    "year, and a net workforce gap of about 3,800, stable after 3,500 in 2024 and 11,100 in 2023 (DSIT, 2025). The "
    "market required at least 12,900 additional individuals in 2025, but only about 9,100 new entrants were expected. "
    "The same analysis found 49% of UK businesses reporting a basic technical skills gap and 30% reporting gaps in more "
    "advanced technical areas. Core cyber job postings fell 33% to 32,370, which is often misread as relief. A lower "
    "posting count alongside a stable gap is more consistent with fewer openings, longer time-to-fill and greater "
    "employer caution than with an easing shortage."))

B.append(P("4.4 The cost side makes the gap a board issue", "h2"))
B.append(P(
    "IBM's Cost of a Data Breach Report 2025, based on 600 organisations, put the global average breach cost at "
    "USD 4.44 million, down 9% from USD 4.88 million in 2024, while the United States averaged USD 10.22 million, up "
    "9% and the highest regional figure (IBM, 2025). The 2026 edition, covering 602 organisations from March 2025 to "
    "February 2026, recorded a global average of USD 4.99 million, up 12% and a new record (IBM, 2026). The swing is "
    "consistent with improved containment in one period and a rebound in the next; it is not evidence that risk has "
    "fallen. For a transformation programme, the relevant point is that the cost of a breach is large enough to "
    "dwarf the management cost of under-resourcing the security team that would detect and contain it."))

B.append(P(
    "The human cost is also measurable in survey terms. ISACA found that 43% of cybersecurity professionals believed "
    "an attack on their organisation was likely or very likely in the next year, while only 41% were confident in "
    "their team's incident response capabilities; 35% reported increased attacks, down from 38%. Sixty-six per cent "
    "said their role was more stressful than five years ago, and 47% named high stress as the top reason for "
    "attrition (ISACA, 2025). Attrition is a project risk because it destroys institutional knowledge exactly when "
    "programmes depend on continuity."))

# Table
B.append(Spacer(1, 2))
B.append(P("Table 1. Regional skill-gap metrics and evidence coverage, 2024-2026", "h2"))
B.append(table(
    ["Geography / region", "Published metric", "Source and year"],
    [
        ["Global", "Estimated shortfall range 2.8m-4.8m professionals; skills gap up 8% since 2024; two of three organisations report moderate-to-critical gaps", "WEF, 2025a"],
        ["Global", "95% report at least one skills need; 59% critical or significant; AI 41%, cloud security 36%", "ISC2, 2025"],
        ["Global", "55% of teams understaffed; 65% have unfilled positions; 29% trained non-security staff (down from 41%)", "ISACA, 2025"],
        ["United States", "192,900 employed in 2025 rising to 233,400 by 2035 (+21%; about 14,100 openings a year)", "BLS, 2025"],
        ["United States", "Average breach cost USD 10.22m in 2025, up 9%, the highest regional figure", "IBM, 2025"],
        ["United Kingdom", "About 143,000 employed; net gap about 3,800; 49% report a basic technical gap; 32,370 core postings, down 33%", "DSIT, 2025"],
        ["European Union", "No EU-wide gap estimate in the sources reviewed; 4,875 incidents analysed for July 2024-June 2025; phishing 60% and vulnerability exploitation 21.3% of initial access", "ENISA, 2025; ENISA, 2024"],
        ["Latin America", "Estimated shortfall of 1.3 million professionals; cybersecurity enrollments up 106% year on year", "Coursera, 2025"],
        ["Middle East and Africa", "No separate gap estimate in the sources reviewed; the ISC2 2025 sample includes the region", "ISC2, 2025"],
        ["Asia-Pacific", "No separate gap estimate in the sources reviewed; cybersecurity enrollments up 14% year on year", "Coursera, 2025"],
    ],
    [1.15 * inch, 4.55 * inch, 1.36 * inch]))
B.append(P("Note: values are as published by the named source and are not harmonised. Where a source reports a range, the range is shown. Absence of an estimate is a finding about evidence coverage, not evidence of no shortage.", "small"))

# 5. Regional variation
B.append(P("5. Regional and sectoral variation", "h1"))

B.append(P(
    "Aggregate global figures obscure large differences. The sources reviewed are strongest for the United States and "
    "the United Kingdom, moderate for the European Union and Latin America, and thin for the Middle East and Africa "
    "and parts of Asia-Pacific. That asymmetry is itself a management risk: organisations operating across regions "
    "may be planning to a single global assumption while local labour markets behave differently."))

B.append(P("5.1 North America and the United States", "h2"))
B.append(P(
    "The United States combines strong official supply data with very high breach costs. The BLS projection of "
    "14,100 annual openings for information security analysts is a floor on required hiring, not a forecast of actual "
    "demand, because it excludes adjacent roles such as security engineering, cloud operations and GRC. IBM's 2025 "
    "figure of USD 10.22 million for the United States is 2.3 times the global average of USD 4.44 million (IBM, "
    "2025). The combination implies that US programmes face both a larger required talent pool and a higher cost of "
    "failure. Cisco's 2025 index, global rather than US-specific, found that 86% of organisations identified the "
    "shortage of skilled cybersecurity professionals as a major challenge and that more than half reported more than "
    "ten positions to fill, with only 4% at a mature readiness level (Cisco, 2025). That global result is the best "
    "available proxy for the US posture in the sources reviewed, but it should not be presented as a US-only figure."))

B.append(P("5.2 United Kingdom", "h2"))
B.append(P(
    "The UK is the best-measured market in the set. DSIT's 2025 analysis estimated 143,000 people in cyber security "
    "roles, a net gap of about 3,800, and 49% of businesses reporting a basic technical skills gap, with 30% "
    "reporting advanced gaps (DSIT, 2025). The gap is small relative to the workforce but persistent: it has remained "
    "in the same range for two years after falling from 11,100 in 2023. The supply arithmetic is clearer than the "
    "headline: about 12,900 additional people were needed in 2025 against about 9,100 entrants. The 33% fall in core "
    "postings to 32,370 suggests that employers are not converting demand into advertised roles at the same rate, "
    "whether through screening, deferral or a narrower definition of the role. For a transformation programme, the "
    "UK lesson is that vacancy volume and skills scarcity can move in opposite directions."))

B.append(P("5.3 European Union", "h2"))
B.append(P(
    "The European Union is well covered on threat activity but thinly covered on workforce numbers. ENISA's 2025 Threat "
    "Landscape analysed 4,875 incidents from July 2024 to June 2025, with phishing responsible for about 60% of "
    "observed initial access and vulnerability exploitation for 21.3%; ransomware was identified as the most "
    "impactful threat and hacktivism accounted for almost 80% of incidents, mostly low-impact DDoS campaigns (ENISA, "
    "2025). ENISA's Foresight 2030 work ranked skill shortage second among the top ten emerging threats to 2030 "
    "(ENISA, 2024). No source in this review published an EU-wide workforce gap comparable to the UK or US figures. "
    "The absence is a gap in the evidence, not a finding that the EU has no gap. Programmes relying on a single EU "
    "average would also miss national variation in salary, regulation and certification."))

B.append(P("5.4 Latin America, the Middle East and Africa, and Asia-Pacific", "h2"))
B.append(P(
    "Coursera's Global Skills Report 2025 estimated a shortfall of nearly five million cybersecurity professionals "
    "globally and a Latin American shortfall of 1.3 million, while reporting a 106% year-on-year increase in "
    "cybersecurity enrollments in Latin America (Coursera, 2025). Enrollments are a leading indicator of pipeline "
    "effort, not a measure of employability, and a 106% increase from a small base still leaves a large absolute gap. "
    "For the Middle East and Africa, the ISC2 2025 sample included the region, but the report did not publish a "
    "separately attributable regional gap. Asia-Pacific showed a 14% year-on-year increase in cybersecurity "
    "enrollments, the smallest of the regions reported by Coursera. The practical implication is that a global "
    "mitigation programme can be strong on enrolment and weak on retention, particularly where local salaries and "
    "career paths differ from those assumed in a headquarters design."))

B.append(P(
    "The reporting pattern also matters. Three of the seven geographies in Table 1 lack a published gap estimate. "
    "Organisations in those regions should not infer comfort from silence. They should treat their own intake, "
    "time-to-fill and attrition data as the primary evidence, and use the published figures as context rather than "
    "as a substitute for local measurement."))

# 6. Impact on roadmaps
B.append(P("6. How the gap changes digital-transformation roadmaps", "h1"))

B.append(P(
    "A skills gap does not usually appear on a roadmap as a single delay. It appears as a sequence of smaller "
    "frictions: slower design decisions, longer integration windows, more vendor dependency, thinner redundancy in "
    "the operating model, and a higher probability that the programme's security assumptions are never stress-tested "
    "by experienced staff. The evidence supports treating each of these as a planning input."))

B.append(P("6.1 Time, sequence and the cost of delay", "h2"))
B.append(P(
    "Security skills are most scarce at the points where programmes are most exposed: architecture review, threat "
    "modelling, identity and access design, secure build pipelines, and incident readiness. When those capabilities "
    "are scarce, they are often absorbed by the same small group that delivers the transformation, creating a queue "
    "that is invisible in a project plan. The ISACA finding that 38% of respondents needed three to six months to "
    "hire for entry-level roles, and 39% reported the same for non-entry-level roles, illustrates the hiring lag "
    "(ISACA, 2025). A six-month time-to-fill is not a delay at the end of a programme; it is a delay at the point where "
    "the design can be corrected most cheaply. Planning for it earlier is cheaper than absorbing it later."))

B.append(P(
    "The UK posting data add a cautionary note. Core postings fell 33% while the estimated gap stayed at about 3,800 "
    "(DSIT, 2025). A roadmap that assumes a falling applicant pool means a falling requirement is therefore unsafe. "
    "The more plausible reading is that competition is intense and that employers are selecting more narrowly, which "
    "raises the cost of filling critical roles even as advertised volume declines."))

B.append(P("6.2 Risk exposure and the incident window", "h2"))
B.append(P(
    "Transformation programmes increase the attack surface: new cloud services, APIs, data flows and third-party "
    "integrations all require security judgement during delivery. The relevant evidence is not a direct causal study "
    "but a consistent pattern. IBM's global average breach cost of USD 4.44 million, and the US figure of USD 10.22 "
    "million, set a scale against which under-resourced security assurance is a cheap line item to defend (IBM, "
    "2025). ISACA found that 43% of professionals expected a likely or very likely attack in the next year, while "
    "only 41% were confident in their team's response capabilities (ISACA, 2025). The gap between perceived likelihood "
    "and confidence in response is the operational signature of a skills constraint: the organisation knows it can be "
    "attacked and does not have enough people to practise response."))

B.append(P(
    "ENISA's 2025 analysis shows how quickly the threat environment can absorb a capability gap. Phishing accounted "
    "for about 60% of observed initial access and vulnerability exploitation for 21.3%, and the report notes that "
    "phishing-as-a-service lowers the skill required to run a campaign (ENISA, 2025). As the offence side industrialises, "
    "the defence side needs more automation and more skilled analysts, not fewer. A transformation programme that "
    "delays security assurance to protect the schedule is therefore trading a known, bounded cost for an unbounded "
    "one."))

B.append(P("6.3 Vendor, outsourcing and managed-service dependence", "h2"))
B.append(P(
    "When in-house skills are scarce, organisations buy capability. That is a rational response, but it converts a "
    "hiring problem into a governance problem. ISACA found that 46% of respondents said more than half of their current "
    "cyber staff had transitioned from roles outside the field, which indicates how much of the workforce is acquired "
    "through conversion and hiring rather than through a traditional pipeline (ISACA, 2025). Managed security services "
    "can fill short-term gaps and provide round-the-clock coverage, but they also introduce dependency on a small "
    "number of providers, contractual lock-in, and the risk that the client's own oversight skills atrophy. The "
    "sources reviewed do not provide a reliable cost comparison between managed services and insourcing; any such "
    "comparison should be treated as an estimate and tested against the specific service, jurisdiction and exit terms."))

B.append(P("6.4 Budget allocation and the opportunity cost of delay", "h2"))
B.append(P(
    "Budgets are the mechanism through which a skills gap becomes a roadmap decision. ISACA found that 53% of "
    "respondents considered their cybersecurity budget underfunded, down from 59%, while 41% expected increases, down "
    "from 47% (ISACA, 2025). The modest improvement in perceived underfunding should not be read as a surplus. It is "
    "more consistent with a market in which spending has shifted from headcount to services, automation and cloud "
    "security, which are more expensive per unit of capability but may be more efficient in the short run. The World "
    "Economic Forum's finding that 63% of employers identify skills gaps as the biggest barrier to business "
    "transformation (WEF, 2025b) reinforces the point: the barrier is located in the organisation's operating model, "
    "not only in the labour market."))

# 7. Sectors
B.append(P("7. Sectors most exposed", "h1"))
B.append(P(
    "Sector exposure is driven by the concentration of regulated data, the cost of downtime and the availability of "
    "transferable skills. The public sector stands out in the surveyed evidence: 49% of public-sector organisations "
    "in the World Economic Forum's 2025 survey said they did not have the workforce to meet their cybersecurity "
    "objectives, a 33% increase on 2024 (WEF, 2025a). That is a single survey item, but it aligns with the structural "
    "features of the sector: legacy estates, procurement cycles, pay constraints and a high concentration of "
    "essential services."))

B.append(P(
    "Financial services combines regulated data, high breach costs and a large pool of transferable technology skills. "
    "The US breach-cost figure of USD 10.22 million is a global-industry average, not a financial-services-specific "
    "figure, and should not be presented as one. Healthcare and critical infrastructure face different pressures: "
    "availability can be as consequential as confidentiality, and operational-technology environments often have longer "
    "asset lifecycles than the IT estates that security teams are hired to support. ENISA's ranking of supply-chain "
    "compromise of software dependencies as the top emerging threat to 2030 is directly relevant to organisations "
    "that assemble products from third-party components (ENISA, 2024). Manufacturing and other industrial sectors "
    "face a related problem: the skills that run the plant are not the skills that secure the network, and the two "
    "are often managed by different teams with different incentives."))

B.append(P(
    "The evidence does not support a precise sector ranking. It supports a qualitative hierarchy: public services and "
    "critical infrastructure first, then financial services and healthcare, then industrial and retail operations with "
    "large third-party estates. That hierarchy is an analyst assessment based on the structure of the risk and the "
    "survey evidence, not a measured index."))

# 8. Mitigation
B.append(P("8. Mitigation: upskilling, automation and managed services", "h1"))

B.append(P("8.1 Upskilling and internal mobility", "h2"))
B.append(P(
    "Upskilling is the most frequently proposed mitigation and the least consistently delivered. The World Economic "
    "Forum's 2025 survey found that 85% of employers planned to prioritise upskilling, with 70% expecting to hire "
    "staff with new skills, 40% planning to reduce staff whose skills became less relevant, and 50% planning to "
    "transition staff from declining to growing roles (WEF, 2025b). In a hypothetical workforce of 100 people, 59 "
    "would need training by 2030, of whom 29 could be upskilled in their current roles and 19 upskilled and redeployed "
    "elsewhere; 11 were unlikely to receive the reskilling they needed. Those proportions are projections based on "
    "employer intent, and they should be read as an illustration of scale rather than a forecast for any organisation."))

B.append(P(
    "Delivery is weaker than intent. ISACA found that only 29% of enterprises had trained non-security staff to move "
    "into security roles, down from 41% the previous year, even though 46% said more than half of their cyber staff "
    "had transitioned from outside the field (ISACA, 2025). In the UK, 53% of businesses used AI in day-to-day "
    "operations and 65% expected demand for AI skills to grow, but only 42% had provided any AI training (DSIT, 2025). "
    "The pattern is consistent: adoption outpaces institutional readiness. The 11-in-100 projection that 11 people "
    "would be unlikely to receive needed reskilling is a warning about who is left behind, and it falls disproportionately "
    "on older workers, lower-qualified staff and those without employer-funded development."))

B.append(P("8.2 Automation and AI-enabled operations", "h2"))
B.append(P(
    "Automation can raise output per scarce specialist, but it also raises the value of the skills required to "
    "supervise it. AI was the most cited skills need in the 2025 ISC2 study at 41%, ahead of cloud security at 36% "
    "(ISC2, 2025). IBM's 2025 report found that 13% of organisations had experienced a breach of an AI model or "
    "application, and 97% of those lacked proper AI access controls (IBM, 2025). Those figures are about risk "
    "governance, not about whether automation is worthwhile. The defensible conclusion is that automation of triage, "
    "monitoring and reporting can reduce the workload on junior staff, while the judgement required for architecture, "
    "threat modelling and response remains concentrated in a smaller group. Organisations that automate without "
    "upskilling the supervising team may shift risk rather than reduce it."))

B.append(P("8.3 Managed security services and shared capacity", "h2"))
B.append(P(
    "Managed security services are a credible short-term mitigation for organisations that cannot hire quickly. They "
    "can provide 24/7 monitoring, incident response and specialist expertise that would otherwise require a large "
    "permanent team. The evidence reviewed does not quantify their effectiveness or cost, and this report therefore "
    "treats them as a procurement and governance decision rather than a proven solution. Three conditions matter: "
    "contractual clarity on service levels and data handling; the client's retained ability to review, challenge and "
    "exit; and a deliberate plan to convert managed capacity into internal knowledge over time. Without those "
    "conditions, a managed service can mask a skills gap while making the organisation more dependent on the provider."))

B.append(P("8.4 Career architecture and retention", "h2"))
B.append(P(
    "Retention is a supply strategy. ISACA found that half of respondents said their organisations struggled to retain "
    "cyber talent, that 66% of professionals reported their role was more stressful than five years ago, and that "
    "47% named high stress as the top reason for attrition (ISACA, 2025). Adaptability and prior experience were the "
    "most important qualification factors at 61% and 60%, which argues for structured pathways for adjacent technologists "
    "rather than hiring only from a narrow cybersecurity pipeline. The UK report found women made up 17% of the cyber "
    "security workforce and 12% of senior positions, against 48% female representation in the wider UK workforce "
    "(DSIT, 2025). Broadening the pool is both a fairness issue and a capacity issue, and it is slower than hiring but "
    "more durable."))

# 9. Recommendations
B.append(P("9. Recommendations for leaders", "h1"))
B.append(P(
    "The following recommendations follow from the evidence and are framed as decisions, not generic advice. Each "
    "names an owner and a review point. They are intended for programmes with a remaining lifespan of at least twelve "
    "months; shorter bursts need a subset."))

B.append(P(
    "1. Replace the global headline with a local skills register. For each critical role in the programme, record the "
    "required capability, the current holder, the time-to-fill observed in the last twelve months and the single "
    "hardest skill to source. Use the published figures in Table 1 as context, not as a target. Owner: transformation "
    "programme office with the security lead; review quarterly.", "b"))
B.append(P(
    "2. Separate headcount risk from capability risk in the business case. If 95% of teams report some skills need and "
    "59% report critical needs, a plan that assumes a fixed number of hires is not a plan (ISC2, 2025). Budget for "
    "contract or service capacity as a contingency, with defined exit terms.", "b"))
B.append(P(
    "3. Protect the design and assurance gates. Schedule security architecture, threat modelling and response testing "
    "before build scale-up, not after. A six-month hiring lag is a design-window risk, not an end-state risk. Owner: "
    "delivery lead with the CISO; review at each phase gate.", "b"))
B.append(P(
    "4. Tie training to role transitions, not general awareness. The ISACA decline in training provision, from 41% to "
    "29%, and the UK figure of 42% providing AI training, show that intent is not converting into delivery (ISACA, "
    "2025; DSIT, 2025). Fund specific transitions and measure completion and time-to-competence.", "b"))
B.append(P(
    "5. Build a retention and workload plan. With 66% of professionals reporting greater stress and 47% naming stress "
    "as the top attrition reason, the cheapest supply is often retention (ISACA, 2025). Review on-call load, "
    "retirement exposure and pay positioning against local market data.", "b"))
B.append(P(
    "6. Govern managed services as a capability transfer, not a black box. Require service-level evidence, named "
    "technical accountability, data-handling terms and a documented exit or knowledge-transfer plan. Treat vendor "
    "dependency as a risk register item.", "b"))
B.append(P(
    "7. Sequence automation around the scarce judgement. Automate repetitive monitoring, triage and reporting, but "
    "invest in the supervision, exception-handling and response skills that automation does not remove. Where AI is "
    "in scope, require access controls and model-risk review; 97% of organisations reporting AI-related breaches in "
    "IBM's study lacked proper AI access controls (IBM, 2025).", "b"))
B.append(P(
    "8. Measure what the roadmaps depend on. Track time-to-fill, offer acceptance, attrition, internal conversion, "
    "training completion and incident-response exercise quality. Publish them to the steering group at least "
    "quarterly. If the metrics are not in the governance pack, the skills risk will not be resourced.", "b"))

# 10. Limitations and conclusion
B.append(P("10. Limitations and conclusion", "h1"))
B.append(P(
    "This is a desk review of 14 public sources, not an original study. It does not field a survey, does not interview "
    "respondents and does not validate any organisation's claims. The sources are uneven in quality and geography, "
    "and several are commercial or professional-body publications with their own interests. The report therefore "
    "prioritises official statistics and peer-reviewed or institutional research, uses industry surveys only where no "
    "better source exists, and labels every estimate. It does not support a precise global headcount, a sector index "
    "or a cost-benefit calculation for a specific programme."))

B.append(P(
    "The central conclusion is that the cybersecurity skills gap is best managed as a portfolio of capability, "
    "retention and vendor risks rather than as a single hiring target. The headline headcount estimates have moved, "
    "been widened and in one case withdrawn, which makes any single number a liability in a board paper. The persistent "
    "evidence is that most security teams report some skills need, that AI and cloud security are the fastest-growing "
    "demands, that entry supply is growing more slowly than demand in the best-measured markets, and that stress and "
    "attrition are already constraining delivery. Programmes that plan around those facts will be more resilient than "
    "those that plan around a stale global figure."))

B.append(P(
    "The next six months are the point of action. The choices are whether to fund a local skills register and retention "
    "plan now, or to defer them until a vacancy becomes a programme delay. The evidence does not suggest that delay is "
    "the lower-risk option."))

# Bibliography
B.append(PageBreak())
B.append(P("Bibliography", "h1"))
B.append(P(
    "Sources are listed in alphabetical order by author or institution. All were publicly available at the time of "
    "writing. URLs are provided for verification; the reader should confirm the edition and publication date, as some "
    "publisher pages are updated.", "small"))

bib = [
    "[1] Bureau of Labor Statistics. (2025). Information Security Analysts: Occupational Outlook Handbook. U.S. Department of Labor. https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm (accessed 3 December 2026).",
    "[2] Cisco. (2025). 2025 Cybersecurity Readiness Index. Cisco Systems, Inc., 7 May 2025. https://investor.cisco.com/news/news-details/2025/Cisco-Study-Reveals-Alarming-Deficiencies-in-Security-Readiness/default.aspx (accessed 3 December 2026).",
    "[3] Coursera. (2025). Global Skills Report 2025. Coursera, Inc. https://www.coursera.org/skillsreport (accessed 3 December 2026).",
    "[4] Department for Science, Innovation and Technology. (2025). Cyber security skills in the UK labour market 2025. GOV.UK, 19 September 2025 (updated 2 February 2026). https://www.gov.uk/government/publications/cyber-security-skills-in-the-uk-labour-market-2025 (accessed 3 December 2026).",
    "[5] European Union Agency for Cybersecurity (ENISA). (2024). ENISA Foresight 2030: Emerging Cybersecurity Threats. ENISA, Athens. https://www.enisa.europa.eu/topics/foresight (accessed 3 December 2026).",
    "[6] European Union Agency for Cybersecurity (ENISA). (2025). ENISA Threat Landscape 2025. ENISA, October 2025. https://www.enisa.europa.eu/publications/enisa-threat-landscape-2025 (accessed 3 December 2026).",
    "[7] IBM Security and the Ponemon Institute. (2025). Cost of a Data Breach Report 2025. IBM, 30 July 2025. https://www.ibm.com/downloads/documents/us-en/131cf87b20b31c91 (accessed 3 December 2026).",
    "[8] IBM Security and the Ponemon Institute. (2026). Cost of a Data Breach Report 2026. IBM. https://www.ibm.com/downloads/documents/us-en/16dd90a741c46c2c (accessed 3 December 2026).",
    "[9] ISACA. (2025). State of Cybersecurity 2025: Global Update on Workforce Efforts, Resources, and Cybersecurity Operations. ISACA, Schaumburg, IL, 2025. https://www.isaca.org/state-of-cybersecurity (accessed 3 December 2026).",
    "[10] International Information System Security Certification Consortium (ISC2). (2024). 2024 Cybersecurity Workforce Study. ISC2, Alexandria, VA. https://www.isc2.org (accessed 3 December 2026).",
    "[11] International Information System Security Certification Consortium (ISC2). (2025). 2025 Cybersecurity Workforce Study. ISC2, 4 December 2025. https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study (accessed 3 December 2026).",
    "[12] World Economic Forum. (2025a). Global Cybersecurity Outlook 2025. World Economic Forum, Geneva. https://reports.weforum.org/docs/WEF_Global_Cybersecurity_Outlook_2025.pdf (accessed 3 December 2026).",
    "[13] World Economic Forum. (2025b). The Future of Jobs Report 2025. World Economic Forum, Geneva, 7 January 2025. https://www.weforum.org/publications/the-future-of-jobs-report-2025 (accessed 3 December 2026).",
]
for item in bib:
    B.append(P(item, "bib"))

B.append(P(
    "Note on the 2024 ISC2 gap figure: the value of approximately 4.76 million is cited from the 2024 Cybersecurity "
    "Workforce Study as reported in secondary summaries and vendor analyses, because the primary report is not "
    "reproduced in full in this review. It is used only to document the movement of the headline estimate, and the "
    "2025 study's withdrawal of the measure is treated as the more recent and authoritative statement.", "small"))

def make(path):
    doc = Doc(path, title="The cybersecurity skills gap and its impact on enterprise digital-transformation roadmaps")
    doc.build(B)

if __name__ == "__main__":
    make(PDF)
    print("built", PDF)