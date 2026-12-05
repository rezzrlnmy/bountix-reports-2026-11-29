#!/usr/bin/env python3
"""Build the Bountix research report PDF with ReportLab platypus."""
import os, re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate, Flowable)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.graphics.shapes import Drawing, Rect, String, Line

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(BASE, "content")
OUT = os.path.join(BASE, "bountix_cmx8abwwb049pkc2pil2brte2.pdf")
TITLE = "Consumer Trust Dynamics in AI-Generated Financial Advice Platforms Across High-Income Economies"
SUBTITLE = "A cited synthesis of evidence and regulation for platform operators, regulators and consumers"
DATE = "4 December 2026"

NAVY = colors.HexColor("#14304f")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#eef2f6")
MID = colors.HexColor("#c9d4de")
GREY = colors.HexColor("#4a5560")

styles = getSampleStyleSheet()
body = ParagraphStyle("Body", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.6,
                     leading=13.4, alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1a1a1a"))
h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=17,
                   leading=20, textColor=NAVY, spaceBefore=16, spaceAfter=8, keepWithNext=1)
h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12.5,
                   leading=15.5, textColor=TEAL, spaceBefore=11, spaceAfter=5, keepWithNext=1)
bullet = ParagraphStyle("Bullet", parent=body, leftIndent=12, bulletIndent=4, spaceAfter=3)
caption = ParagraphStyle("Caption", parent=body, fontSize=8.0, leading=10.2, alignment=TA_JUSTIFY,
                        textColor=GREY, spaceBefore=2, spaceAfter=10)
tcap = ParagraphStyle("TCap", parent=caption, spaceBefore=8, spaceAfter=3, textColor=NAVY)
cell = ParagraphStyle("Cell", parent=body, fontSize=7.5, leading=9.2, alignment=TA_JUSTIFY, spaceAfter=0)
exec_body = ParagraphStyle("ExecBody", parent=body, fontSize=8.7, leading=11.3, spaceAfter=5.5)

cellh = ParagraphStyle("CellH", parent=cell, fontName="Helvetica-Bold", textColor=NAVY)


def inline(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<i>\1</i>", text)
    return text


def P(t, s=body):
    return Paragraph(inline(t), s)


def bullets(items):
    return [Paragraph(inline(i), bullet, bulletText="\u2022") for i in items]


def make_table(data, widths):
    rows = [[Paragraph(inline(str(c)), cellh if i == 0 else cell) for c in row] for i, row in enumerate(data)]
    t = Table(rows, colWidths=widths, repeatRows=1, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, MID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, NAVY),
    ]
    for i in range(1, len(rows)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f7f9fb")))
    t.setStyle(TableStyle(cmds))
    return t


# ---------------------------------------------------------------- figures
class DrawingFlowable(Flowable):
    def __init__(self, drawing, width, height, scale=1.0):
        Flowable.__init__(self)
        self.drawing = drawing
        self.width = width
        self.height = height
        self.scale = scale

    def wrap(self, aw, ah):
        return self.width, self.height

    def draw(self):
        if self.scale != 1.0:
            self.drawing.scale(self.scale, self.scale)
        self.drawing.drawOn(self.canv, 0, 0)


def _bars(title, labels, values, colors_, source, xmax=70):
    d = Drawing(430, 215)
    d.add(String(8, 200, title, fontName="Helvetica-Bold", fontSize=7.8, fillColor=NAVY))
    base, top = 38, 170
    bw, x0, gap = 110, 55, 35
    for i, (lab, val, col) in enumerate(zip(labels, values, colors_)):
        x = x0 + i * (bw + gap)
        h = (val / xmax) * (top - base)
        d.add(Rect(x, base, bw - 22, h, fillColor=col, strokeColor=None))
        d.add(String(x + (bw - 22) / 2, base + h + 6, f"{val}%", fontName="Helvetica-Bold",
                    fontSize=9, fillColor=colors.HexColor("#1a1a1a"), textAnchor="middle"))
        d.add(String(x + (bw - 22) / 2, base - 12, lab, fontName="Helvetica", fontSize=8,
                    fillColor=colors.HexColor("#1a1a1a"), textAnchor="middle"))
    d.add(Line(x0 - 8, base, x0 + 3 * (bw + gap) - 22, base, strokeColor=colors.black, strokeWidth=0.8))
    d.add(Line(x0 - 8, base, x0 - 8, top + 8, strokeColor=colors.black, strokeWidth=0.8))
    d.add(String(10, 12, source, fontName="Helvetica-Oblique", fontSize=7, fillColor=GREY))
    return d


def fig_interest():
    return _bars("Figure 1. Interest in receiving financial advice from AI, US adults (n = 25,539)",
                 ["Yes", "No", "Unsure"], [20, 59, 21],
                 [TEAL, colors.HexColor("#8fa3b3"), colors.HexColor("#d08b2f")],
                 "Source: Lin et al. (2025), 2024 National Financial Capability Study, 6th edition.", xmax=70)


def fig_eu():
    return _bars("Figure 2. Use of generative AI in the previous three months, by age, EU (fieldwork February 2025)",
                 ["16\u201324", "All adults", "65\u201374"], [64, 32.7, 7],
                 [TEAL, colors.HexColor("#8fa3b3"), colors.HexColor("#c9a227")],
                 "Source: European Commission (2025), Special Eurobarometer 531.", xmax=70)


def fig_model():
    d = Drawing(430, 300)
    d.add(String(8, 288, "Figure 3. An integrative model of trust and calibrated reliance in AI financial advice",
                 fontName="Helvetica-Bold", fontSize=7.8, fillColor=NAVY))

    def box(x, y, w, h, text, fill=LIGHT, font=7.2, bold=False):
        d.add(Rect(x, y, w, h, fillColor=fill, strokeColor=NAVY, strokeWidth=0.7))
        d.add(String(x + w / 2, y + h / 2 - 8, text, fontName="Helvetica-Bold" if bold else "Helvetica",
                    fontSize=font, fillColor=colors.HexColor("#1a1a1a"), textAnchor="middle"))

    box(18, 238, 92, 38, "Intrinsic features\n(output, interface, complexity)", fill=colors.HexColor("#e8eef4"))
    box(18, 178, 92, 38, "Extrinsic features\n(transaction, prior beliefs, stakes)")
    box(18, 118, 92, 38, "Institutional features\n(rules, supervision, redress)")

    box(168, 212, 112, 30, "Perceived\ncompetence")
    box(168, 172, 112, 30, "Perceived\nintegrity")
    box(168, 132, 112, 30, "Perceived\nbenevolence")

    box(334, 172, 86, 32, "Trust", fill=colors.HexColor("#dce9ec"), font=8.5, bold=True)
    box(334, 92, 86, 62, "Calibrated\nreliance", fill=colors.HexColor("#e8eef4"), font=8, bold=True)
    d.add(String(377, 80, "use  \u2022  acceptance\n  \u2022  exclusion  \u2022  escalation",
                fontName="Helvetica", fontSize=7, fillColor=GREY, textAnchor="middle"))

    for x1, y1, x2, y2 in [(112, 257, 166, 227), (112, 197, 166, 187), (112, 137, 166, 147),
                          (282, 227, 332, 188), (282, 187, 332, 188), (282, 147, 332, 188),
                          (422, 172, 422, 154)]:
        d.add(Line(x1, y1, x2, y2, strokeColor=colors.HexColor("#7b8b99"), strokeWidth=0.8))

    box(334, 24, 152, 42, "Boundary conditions:\nstakes, expertise, reversibility,\nfallback availability",
        fill=colors.HexColor("#f5f0e2"), font=6.8)
    d.add(Line(422, 92, 410, 66, strokeColor=colors.HexColor("#7b8b99"), strokeWidth=0.8, dash=[3, 2]))
    d.add(String(8, 8, "Source: author's synthesis of Lee and See (2004); Hoff and Bashir (2015); Cao (2025).",
                 fontName="Helvetica-Oblique", fontSize=7, fillColor=GREY))
    return d


FIGURES = {"fig1": (fig_interest(), 360, 180, 0.84), "fig2": (fig_eu(), 430, 215), "fig3": (fig_model(), 430, 300)}


# ---------------------------------------------------------------- tables
def tbl_evidence():
    rows = [["Study (year)", "Design and sample", "Principal finding", "Trust implication"],
            ["Dietvorst, Simmons & Massey (2015)", "Laboratory experiment; forecasting task, human and algorithm advisors, repeated errors",
             "Participants rejected the algorithm after a single error more readily than a human adviser of similar accuracy.",
             "Algorithm aversion is error-triggered, not a stable preference."],
            ["Castelo, Bos & Lehmann (2019)", "Experiment across tasks varying complexity and uncertainty",
             "Preference for algorithms rises for quantifiable, complex tasks and falls for tasks requiring judgement.",
             "Preference is task-dependent, not general."],
            ["Ben David, Resheff & Tron (2021)", "Experiment with a financial algorithmic advisor; explanation of model performance",
             "Explaining accuracy preserved adoption after a failure when a rule-based alternative would not have been used.",
             "Explanation can sustain adoption if performance information is credible."],
            ["Cao (2025)", "Mixed-methods study of robo-advisory users",
             "Perceived competence was necessary for trust; anthropomorphism effects were weak or inconsistent.",
             "Competence, not human-likeness, is the operative attribute."],
            ["Plotkina, Orkut & Karageyim (2024)", "Experiment varying anthropomorphism and robot gender in robo-advisory interfaces",
             "Anthropomorphism and gender effects on trust were modest and context-dependent.",
             "Human-like design is a weak lever."],
            ["Nourallah, Oehman & Amin (2023)", "Qualitative study of young retail investors",
             "Trust built through firm signals and advice quality rather than the algorithm itself.",
             "Firm and institutional cues matter."],
            ["FINRA Foundation (2024)", "Experiment presenting a financial statement, with and without AI disclosure",
             "Only about 5% of participants knew they were interacting with AI.",
             "Non-recognition limits disclosure as a stand-alone remedy."],
            ["Lin et al. (2025)", "NFCS 2024 cross-section, 25,539 US adults",
             "20% interested in AI financial advice, 59% not, 21% unsure; about 30% among 18\u201334-year-olds.",
             "Interest is real but minority-level and age-graded."],
            ["Hari (2026)", "Pre-registered analysis of NFCS 2024",
             "Objective knowledge positively associated with interest (OR \u2248 1.24 per SD); self-assessed knowledge not significant.",
             "Financial literacy is not uniformly inhibitory."],
            ["Chevrier et al. (2026)", "Pre-registered experiments varying linguistic complexity",
             "Complexity raised perceived competence but not adoption; the competence channel did not translate.",
             "Complexity is not a trust lever for adoption."],
            ["Pew Research Center (2023)", "National survey of US adults",
             "Concern about AI was highest among those 65+ (61%) and excitement lowest in the same group (15%).",
             "Concern and enthusiasm are age-graded differently."],
            ["YouGov (2025)", "Survey of 4,189 UK adults; 47% of AI search-tool users trusted results",
             "About 15% reported little or no trust; roughly one in five used AI instead of professional financial advice.",
             "Credibility scepticism coexists with substitution."]]
    return make_table(rows, [72, 108, 138, 112])


def tbl_variation():
    rows = [["Dimension", "Pattern in the evidence", "Representative sources", "Confidence"],
            ["Age", "Interest highest at 18\u201334 (about 30%) and falling with age; concern about AI higher among older adults; younger adults more likely to embrace, older to reject.",
             "Lin et al. (2025); Pew Research Center (2023); Edelman (2025a, 2025b)", "Moderate; different constructs"],
            ["Income", "Income is a weaker and less consistent correlate than age in the studies reviewed; differences often shrink within education and literacy strata.",
             "Hari (2026); Lin et al. (2025)", "Low; under-studied"],
            ["Financial literacy", "Objective knowledge positively associated with interest (OR \u2248 1.24 per SD); self-assessed knowledge not significant; financial self-efficacy small negative.",
             "Hari (2026)", "Moderate; cross-sectional"],
            ["Culture and jurisdiction", "UK: 19% comfortable, 60% uncomfortable. US: 20% interest. EU: 62% positive view of AI at work, 84% want careful management.",
             "YouGov (2025); Lin et al. (2025); European Commission (2025)", "Moderate; different constructs"],
            ["Human-likeness", "Anthropomorphism and robot gender effects modest or inconsistent across robo-advisory studies.",
             "Cao (2025); Plotkina et al. (2024)", "Moderate; experimental"]]
    return make_table(rows, [62, 168, 120, 80])


def tbl_regulatory():
    rows = [["Jurisdiction", "Instrument and issuing authority", "Date", "What it requires of AI-generated advice"],
            ["United States", "Regulation Best Interest, SEC (Release No. 34-86031); Commission Interpretation, IA-5248",
             "2019", "Best-interest duty for broker-dealers; care and loyalty duties for advisers; disclosure alone insufficient."],
            ["United States", "SEC staff statement on AI use by broker-dealers and investment advisers",
             "2020", "AI does not displace conduct obligations; supervision, disclosure and documentation expectations."],
            ["United States", "Proposed rule on conflicts of interest from predictive data analytics, SEC",
             "2023 (proposal)", "Would impose disclosure and conflict-management requirements; remained a proposal at the time of writing."],
            ["United Kingdom", "PS22/9 and FG22/5, Financial Conduct Authority",
             "July 2022; effective 31 July 2023", "Consumer Duty: act to deliver good outcomes; ensure customers reasonably understand products and advice."],
            ["European Union", "Regulation (EU) 2024/1689 (AI Act), European Parliament and Council",
             "13 June 2024; duties from 2 Aug 2025 and 2 Aug 2026", "Creditworthiness assessment high-risk; risk management, transparency, human oversight, governance."],
            ["Canada", "CSA Staff Notice 11-348, Canadian Securities Administrators",
             "December 2024", "AI does not remove the need for a regulated adviser; explainability, supervision and governance expectations."],
            ["Australia", "Report 798, Australian Securities and Investments Commission",
             "29 October 2024", "Governance lagged adoption: 23 licensees, 624 use cases; nearly half lacked fairness or bias policies."],
            ["Singapore", "Guidelines on the use of AI in financial services, Monetary Authority of Singapore",
             "7 October 2026; implementation from October 2027", "Risk-based governance, explainability, human oversight and accountability."]]
    return make_table(rows, [62, 132, 78, 158])


def tbl_recs():
    rows = [["#", "Recommendation", "Audience", "Evidence base", "Priority"],
            ["1", "Disclose the AI role and the human oversight arrangement in plain language.", "Firms, consumers",
             "Experimental and survey evidence; IOSCO (2021); FCA (2022)", "High"],
            ["2", "Explain consequential recommendations: factors, assumptions, limits and what would change the advice.", "Firms",
             "Ben David et al. (2021); Chevrier et al. (2026)", "High"],
            ["3", "Publish or provide evidence of performance and error rates on comparable tasks before scaling.", "Firms",
             "Dietvorst et al. (2015); Cao (2025)", "High"],
            ["4", "Provide a genuine review or appeal route with a named accountable owner.", "Firms, regulators",
             "Consumer Reports (2025); ASIC (2024a)", "High"],
            ["5", "Segment advice and explanation by literacy, risk and language; test with representative users.", "Firms",
             "Hari (2026); Nourallah et al. (2023)", "Medium"],
            ["6", "Document model changes and audit advice against a defined standard, including abstention.", "Firms",
             "NIST (2023); ISO/IEC (2023); ASIC (2024a)", "Medium"],
            ["7", "Treat explainability as evidence in supervisory review, not only as documentation.", "Regulators",
             "CSA (2024); MAS (2026)", "Medium"],
            ["8", "Fund longitudinal and field research on reliance and outcomes.", "Regulators, industry",
             "Evidence gaps; FINRA Foundation (2025)", "Research"]]
    return make_table(rows, [18, 150, 62, 150, 50])


SOURCES = {
    "evidence": "Sources: the studies listed in the first column, cited individually in section 4 and listed in the bibliography.",
    "variation": "Sources: Lin et al. (2025); Pew Research Center (2023); Edelman (2025a, 2025b); Hari (2026); YouGov (2025); European Commission (2025); Cao (2025); Plotkina et al. (2024).",
    "regulatory": "Sources: SEC (2019a, 2019b, 2020a, 2023); FCA (2022); European Parliament and Council (2024); CSA (2024); ASIC (2024a); MAS (2026).",
    "recommendations": "Sources: the studies and instruments cited in the relevant section; full references in the bibliography.",
}


# ---------------------------------------------------------------- document
class ReportDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            st = flowable.style.name
            if st == "H1":
                self.notify("TOCEntry", (0, flowable.getPlainText(), self.page))
            elif st == "H2":
                self.notify("TOCEntry", (1, flowable.getPlainText(), self.page))


def on_page(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(GREY)
        canvas.drawString(18 * mm, 285 * mm, "Consumer Trust Dynamics in AI-Generated Financial Advice")
        canvas.drawRightString(192 * mm, 285 * mm, "Research report  |  4 December 2026")
        canvas.setStrokeColor(MID)
        canvas.setLineWidth(0.4)
        canvas.line(18 * mm, 282 * mm, 192 * mm, 282 * mm)
        canvas.drawString(18 * mm, 15 * mm, "Prepared for Bountix order cmx8abwwb049pkc2pil2brte2")
        canvas.drawRightString(192 * mm, 15 * mm, f"Page {doc.page}")
    canvas.restoreState()


def story():
    s = []
    s.append(Spacer(1, 50 * mm))
    s.append(P("RESEARCH REPORT", ParagraphStyle("kicker", parent=body, fontSize=9, leading=11,
                                                  textColor=TEAL, fontName="Helvetica-Bold", alignment=TA_CENTER)))
    s.append(Spacer(1, 6 * mm))
    s.append(Paragraph(inline(TITLE), ParagraphStyle("t1", parent=body, fontSize=24, leading=29,
                                                    fontName="Helvetica-Bold", textColor=NAVY, alignment=TA_CENTER, spaceAfter=6)))
    s.append(Paragraph(inline(SUBTITLE), ParagraphStyle("t2", parent=body, fontSize=12, leading=15.5,
                                                        textColor=GREY, alignment=TA_CENTER, spaceAfter=18)))
    s.append(Spacer(1, 18 * mm))
    meta = [[Paragraph("<b>Prepared for</b>", cell), Paragraph("Bountix research-report order", cell)],
            [Paragraph("<b>Bounty ID</b>", cell), Paragraph("cmx8abwwb049pkc2pil2brte2", cell)],
            [Paragraph("<b>Date</b>", cell), Paragraph(DATE, cell)],
            [Paragraph("<b>Evidence base</b>", cell), Paragraph("Peer-reviewed studies, consumer surveys, regulator reports and official regulatory texts", cell)],
            [Paragraph("<b>Citation standard</b>", cell), Paragraph("Author\u2013date in text; full bibliography in the references section", cell)]]
    mt = Table(meta, colWidths=[42 * mm, 130 * mm], hAlign="CENTER")
    mt.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, MID),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    s.append(mt)
    s.append(Spacer(1, 20 * mm))
    s.append(Paragraph("This report synthesises publicly available evidence. Figures are attributed to their source and year; "
                      "estimates are labelled as estimates. It is not investment, legal or tax advice.",
                      ParagraphStyle("disc", parent=body, fontSize=8, leading=10.5, alignment=TA_CENTER, textColor=GREY)))
    s.append(NextPageTemplate("Body"))
    s.append(PageBreak())

    s.append(Paragraph("Contents", h1))
    toc = TableOfContents()
    toc.dotsMinLevel = 99
    toc.levelStyles = [
        ParagraphStyle("TOC1", parent=body, fontSize=9.4, leading=12.6, fontName="Helvetica-Bold", textColor=NAVY),
        ParagraphStyle("TOC2", parent=body, fontSize=8.2, leading=10.8, leftIndent=14, textColor=colors.HexColor("#333333")),
    ]
    s.append(toc)
    s.append(PageBreak())

    order = ["01_exec.txt", "02_framework.txt", "03_drivers.txt", "04_evidence.txt",
             "05_regulation.txt", "06_design.txt", "07_conclusions.txt", "08_references.txt"]
    caps = {"evidence": "Table 1. Evidence from experiments and surveys reviewed in section 4",
            "variation": "Table 2. Variation in trust and use across demographic and cultural dimensions",
            "regulatory": "Table 3. Regulatory frameworks and guideline documents reviewed, with issuing authority and dates",
            "recommendations": "Table 4. Recommendations, evidence base and priority"}
    for i, fn in enumerate(order):
        if i > 0:
            s.append(PageBreak())
        text = open(os.path.join(CONTENT, fn), encoding="utf-8").read()
        is_exec = (fn == "01_exec.txt")
        for line in text.split("\n"):
            line = line.rstrip()
            if not line.strip():
                continue
            if line.startswith("%%TABLE:"):
                name = line.split(":", 1)[1].replace("%", "").strip()
                s.append(P(caps[name], tcap))
                if name == "evidence":
                    s.append(tbl_evidence())
                elif name == "variation":
                    s.append(tbl_variation())
                elif name == "regulatory":
                    s.append(tbl_regulatory())
                else:
                    s.append(tbl_recs())
                s.append(P(SOURCES[name], caption))
                continue
            if line.startswith("%%FIGURE:"):
                name = line.split(":", 1)[1].replace("%", "").strip()
                fig = FIGURES[name]
                if len(fig) == 4:
                    s.append(DrawingFlowable(fig[0], fig[1], fig[2], fig[3]))
                else:
                    s.append(DrawingFlowable(fig[0], fig[1], fig[2]))
                continue
            if line.startswith("# "):
                s.append(Paragraph(inline(line[2:]), h1))
            elif line.startswith("## "):
                s.append(Paragraph(inline(line[3:]), h2))
            elif line.startswith("### "):
                s.append(Paragraph(inline(line[4:]), h2))
            elif line.startswith("- "):
                s.extend(bullets([line[2:]]))
            else:
                s.append(P(line, exec_body if is_exec else body))
    return s


def build():
    doc = ReportDoc(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                    topMargin=22 * mm, bottomMargin=20 * mm,
                    title="Consumer Trust Dynamics in AI-Generated Financial Advice Platforms",
                    author="Research report", subject="Bountix research report")
    frame = Frame(18 * mm, 20 * mm, 174 * mm, 253 * mm, id="normal")
    doc.addPageTemplates([PageTemplate(id="Body", frames=[frame], onPage=on_page)])
    doc.multiBuild(story())
    print("written", OUT)


if __name__ == "__main__":
    build()