"""Shared kit: fonts, palette, page furniture, charts, blocks for the Bountix report."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
                               Table, TableStyle, HRFlowable, KeepTogether, PageBreak,
                               Image, NextPageTemplate)

BASE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
OUT = "/root/.hermes/cache/scratch/bountix-reports"
FIGDIR = os.path.join(BASE, "figs_stream")
os.makedirs(FIGDIR, exist_ok=True)

NAVY = colors.HexColor("#14263B")
AMBER = colors.HexColor("#8A4B08")
SAND = colors.HexColor("#F6EFE4")
LIGHT = colors.HexColor("#EEF2F5")
GREY = colors.HexColor("#4A5560")
RULE = colors.HexColor("#C9D4DC")
INK = colors.HexColor("#1B2430")
PALE = colors.HexColor("#FAF7F2")
RED = colors.HexColor("#8C2F2F")

pdfmetrics.registerFont(TTFont("DJS", os.path.join(FONT_DIR, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DJS-B", os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DJS-I", os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DJS-BI", os.path.join(FONT_DIR, "DejaVuSans-BoldOblique.ttf")))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DJS", normal="DJS", bold="DJS-B", italic="DJS-I", boldItalic="DJS-BI")

PW, PH = letter
LM = RM = 17 * mm
TM = 21 * mm
BM = 18 * mm
CW = PW - LM - RM

_ss = getSampleStyleSheet()

body = ParagraphStyle("body", parent=_ss["BodyText"], fontName="DJS", fontSize=8.9, leading=12.6,
                     alignment=TA_JUSTIFY, spaceAfter=5.0, textColor=INK)
body_l = ParagraphStyle("body_l", parent=body, alignment=TA_LEFT)
small = ParagraphStyle("small", parent=body, fontSize=7.9, leading=10.6, textColor=GREY)
tiny = ParagraphStyle("tiny", parent=body, fontSize=7.1, leading=9.6, textColor=GREY)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3.2,
                       alignment=TA_LEFT)
num = ParagraphStyle("num", parent=body, leftIndent=14, firstLineIndent=-14, spaceAfter=3.6,
                    alignment=TA_LEFT)
h1 = ParagraphStyle("h1", fontName="DJS-B", fontSize=17, leading=20.5, textColor=NAVY,
                   spaceBefore=2, spaceAfter=2, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="DJS-B", fontSize=11.6, leading=14.6, textColor=AMBER,
                   spaceBefore=10, spaceAfter=4, keepWithNext=1)
h3 = ParagraphStyle("h3", fontName="DJS-B", fontSize=9.5, leading=12.4, textColor=NAVY,
                   spaceBefore=7, spaceAfter=3, keepWithNext=1)
cap = ParagraphStyle("cap", parent=small, fontSize=7.4, leading=9.8, textColor=GREY,
                    spaceBefore=2, spaceAfter=9, alignment=TA_LEFT)
src = ParagraphStyle("src", parent=tiny, fontSize=6.9, leading=9.0, textColor=GREY,
                    spaceBefore=1, spaceAfter=7, alignment=TA_LEFT)
quote = ParagraphStyle("quote", parent=body, fontSize=9.4, leading=13.2, leftIndent=10,
                      rightIndent=10, textColor=NAVY, spaceBefore=3, spaceAfter=6)
ref = ParagraphStyle("ref", parent=body, fontSize=7.7, leading=10.5, alignment=TA_LEFT,
                    spaceAfter=3.0, leftIndent=11, firstLineIndent=-11)
cover_t = ParagraphStyle("cover_t", fontName="DJS-B", fontSize=27, leading=31.5, textColor=colors.white)
cover_s = ParagraphStyle("cover_s", fontName="DJS", fontSize=12.2, leading=16.4,
                        textColor=colors.HexColor("#DCE5EC"))
cover_k = ParagraphStyle("cover_k", fontName="DJS-B", fontSize=8.2, leading=11,
                        textColor=colors.HexColor("#E8B874"))
meta = ParagraphStyle("meta", fontName="DJS", fontSize=8.4, leading=12.2, textColor=INK,
                     alignment=TA_LEFT)
th = ParagraphStyle("th", fontName="DJS-B", fontSize=7.6, leading=9.9, textColor=colors.white,
                   alignment=TA_LEFT, spaceAfter=0)
td = ParagraphStyle("td", fontName="DJS", fontSize=7.5, leading=9.9, textColor=INK,
                   alignment=TA_LEFT, spaceAfter=0)
tdb = ParagraphStyle("tdb", parent=td, fontName="DJS-B")


def P(t, s=body):
    return Paragraph(t, s)


def B(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def N(i, t):
    return Paragraph(f"<b>{i}.</b>&nbsp;&nbsp;{t}", num)


def C(title, text, width=None):
    inner = [Paragraph(title, ParagraphStyle("ct", fontName="DJS-B", fontSize=9.2, leading=12.2,
                                            textColor=AMBER, spaceAfter=2)),
             Paragraph(text, ParagraphStyle("cb", fontName="DJS", fontSize=8.5, leading=12.0,
                                           textColor=INK, alignment=TA_LEFT))]
    w = width or CW
    t = Table([[inner]], colWidths=[w])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("LINEBEFORE", (0, 0), (0, -1), 3.2, AMBER),
        ("BOX", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([Spacer(1, 5), t, Spacer(1, 8)])


def TBL(caption_text, header, rows, widths, font=7.5, note=None, first_col_bold=False):
    data = [[Paragraph(h, th) for h in header]]
    for r in rows:
        line = []
        for j, c in enumerate(r):
            st = tdb if (first_col_bold and j == 0) else td
            line.append(Paragraph(str(c), st))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), NAVY),
          ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("GRID", (0, 0), (-1, -1), 0.35, RULE),
          ("LEFTPADDING", (0, 0), (-1, -1), 4),
          ("RIGHTPADDING", (0, 0), (-1, -1), 4),
          ("TOPPADDING", (0, 0), (-1, -1), 3.2),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            st.append(("BACKGROUND", (0, i), (-1, i), PALE))
    t.setStyle(TableStyle(st))
    out = [Spacer(1, 4), Paragraph(caption_text, cap), t]
    if note:
        out.append(Paragraph(note, src))
    return out + [Spacer(1, 7)]


def fig(path, caption, width=168 * mm):
    return [Spacer(1, 3), Image(path, width=width, height=width * 0.52),
            Paragraph(caption, cap)]


# ---------------------------------------------------------------- charts
def _style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#9AA7B0")
    ax.spines["bottom"].set_color("#9AA7B0")
    ax.tick_params(colors="#33404C", labelsize=7.2)
    ax.grid(axis="y", color="#DCE2E7", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.yaxis.label.set_color("#33404C")
    ax.xaxis.label.set_color("#33404C")


def _finish(fig, path, title, source, ylab=None, xlab=None):
    if ylab:
        fig.ylabel = ylab
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_flows(path):
    """Figure 1: US SVOD gross additions and cancellations, 2023 (Antenna)."""
    fig, ax = plt.subplots(figsize=(6.9, 3.05))
    labels = ["Gross additions", "Cancellations", "Net additions"]
    vals = [164.7, 140.5, 24.2]
    cols = ["#14263B", "#8A4B08", "#5C7A94"]
    b = ax.bar(labels, vals, color=cols, width=0.55)
    for rect, v in zip(b, vals):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 4, f"{v:,.1f}M", ha="center",
                fontsize=8, fontweight="bold", color="#1B2430")
    ax.set_ylabel("Subscriptions (millions)", fontsize=8)
    ax.set_xlabel("Flow during calendar year 2023", fontsize=8)
    ax.set_ylim(0, 195)
    _style(ax)
    _finish(fig, path, "US SVOD gross flows, 2023", "Source: Antenna Group, as reported by Media Play News (2024); net is an arithmetic difference.")


def fig_tenure(path):
    """Figure 2: churn by tenure and return rates (Antenna)."""
    fig, axes = plt.subplots(1, 2, figsize=(6.9, 2.75))
    ax = axes[0]
    ax.bar(["First 12 months", "Year 2"], [9, 4], color=["#8A4B08", "#5C7A94"], width=0.5)
    for i, v in enumerate([9, 4]):
        ax.text(i, v + 0.25, f"{v}%", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylabel("Probability of cancelling", fontsize=8)
    ax.set_xlabel("Subscription tenure", fontsize=8)
    ax.set_ylim(0, 11)
    _style(ax)
    ax = axes[1]
    ax.bar(["Within 3 months", "Within 12 months"], [25, 40], color=["#5C7A94", "#14263B"], width=0.5)
    for i, v in enumerate([25, 40]):
        ax.text(i, v + 1.2, f"{v}%", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylabel("Share of cancelled accounts", fontsize=8)
    ax.set_xlabel("Time to return", fontsize=8)
    ax.set_ylim(0, 48)
    _style(ax)
    fig.tight_layout()
    _finish(fig, path, "Churn hazard by tenure and return behaviour",
            "Source: Antenna Group via Media Play News and TVTechnology (2024). Estimates, not causal effects.")


def fig_bundle(path):
    """Figure 3: 6-month churn standalone vs bundle."""
    fig, ax = plt.subplots(figsize=(6.6, 2.75))
    labs = ["Standalone Disney+\n(sign-ups H1 2024)", "Disney+/Hulu/ESPN+\nbundle (same sign-ups)"]
    vals = [43, 19]
    b = ax.bar(labs, vals, color=["#8A4B08", "#14263B"], width=0.45)
    for r, v in zip(b, vals):
        ax.text(r.get_x() + r.get_width() / 2, v + 1.4, f"{v}%", ha="center", fontsize=10,
                fontweight="bold")
    ax.set_ylabel("Six-month churn rate", fontsize=8)
    ax.set_xlabel("Subscription configuration at sign-up", fontsize=8)
    ax.set_ylim(0, 52)
    _style(ax)
    _finish(fig, path, "Bundling and six-month churn, US",
            "Source: Ampere Analysis, reported in The Media Leader (2024). Sign-ups H1 2024; observational, not randomised.")


def fig_content(path):
    """Figure 4: demand share of removed titles vs a hit."""
    fig, ax = plt.subplots(figsize=(6.6, 2.65))
    labs = ["Titles removed\nfrom Disney+\n(Q1 2023)", "Titles removed\nfrom Hulu\n(Q1 2023)", "The Mandalorian\n(same quarter)"]
    vals = [1.9, 0.4, 1.3]
    b = ax.bar(labs, vals, color=["#8A4B08", "#B98A5E", "#14263B"], width=0.55)
    for r, v in zip(b, vals):
        ax.text(r.get_x() + r.get_width() / 2, v + 0.07, f"{v}%", ha="center", fontsize=8.5,
                fontweight="bold")
    ax.set_ylabel("Share of platform demand", fontsize=8)
    ax.set_xlabel("Titles / title (Parrot Analytics index)", fontsize=8)
    ax.set_ylim(0, 2.5)
    _style(ax)
    _finish(fig, path, "Demand share of removed titles, Q1 2023",
            "Source: Parrot Analytics via CNBC (2023). Demand index, not hours watched or revenue.")


def fig_stack(path):
    """Figure 5: subscription stacking and returners."""
    fig, ax = plt.subplots(figsize=(6.6, 2.65))
    yrs = ["2022", "2023", "2024", "2025"]
    stack = [4.3, 4.4, 4.5, 4.5]
    ax.plot(yrs, stack, marker="o", color="#14263B", linewidth=2.2, markersize=5)
    for x, y in zip(yrs, stack):
        ax.text(x, y + 0.045, f"{y:.1f}", ha="center", fontsize=8, fontweight="bold")
    ax.set_ylabel("Services per heavy user (index)", fontsize=8)
    ax.set_xlabel("Year", fontsize=8)
    ax.set_ylim(4.0, 4.7)
    _style(ax)
    _finish(fig, path, "Subscription stacking, US and UK",
            "Source: Ampere Analysis, reported in The Media Leader (2025). Heavy-user average, not market mean.")


def fig_scen(path):
    """Figure 6: illustrative retention index by scenario."""
    fig, ax = plt.subplots(figsize=(6.9, 2.95))
    labs = ["Status quo\n(price-led)", "Value-led\n(bundle + content)", "Price-led\n(ad tier + promo)", "Cost-led\n(retrench)"]
    vals = [100, 118, 108, 92]
    b = ax.barh(labs, vals, color=["#8A4B08", "#14263B", "#5C7A94", "#9AA7B0"], height=0.55)
    for r, v in zip(b, vals):
        ax.text(v + 1.2, r.get_y() + r.get_height() / 2, f"{v}", va="center", fontsize=8.5,
                fontweight="bold")
    ax.set_xlabel("Index: retained active subscribers, 2025 = 100", fontsize=8)
    ax.set_xlim(0, 140)
    _style(ax)
    ax.grid(axis="x", color="#DCE2E7", linewidth=0.7)
    ax.grid(axis="y", visible=False)
    _finish(fig, path, "Illustrative retention index by scenario",
            "Analyst model output from assumptions in Section 8. Not a forecast; point estimates only, no CI.")


def build_figs():
    fig_flows(os.path.join(FIGDIR, "fig1_flows.png"))
    fig_tenure(os.path.join(FIGDIR, "fig2_tenure.png"))
    fig_bundle(os.path.join(FIGDIR, "fig3_bundle.png"))
    fig_content(os.path.join(FIGDIR, "fig4_content.png"))
    fig_stack(os.path.join(FIGDIR, "fig5_stack.png"))
    fig_scen(os.path.join(FIGDIR, "fig6_scen.png"))


# ---------------------------------------------------------------- document
def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(LM, PH - 15 * mm, PW - RM, PH - 15 * mm)
    canv.setFont("DJS", 6.9)
    canv.setFillColor(GREY)
    canv.drawString(LM, PH - 13 * mm, "Consumer subscription churn in streaming services")
    canv.drawRightString(PW - RM, PH - 13 * mm, "Bountix research report \u00b7 6 December 2026")
    canv.line(LM, 14 * mm, PW - RM, 14 * mm)
    canv.drawString(LM, 10.5 * mm, "bountix_cmxbbw3r700smo30xdt50pplc")
    canv.drawRightString(PW - RM, 10.5 * mm, f"Page {doc.page}")
    canv.restoreState()


class Doc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, pagesize=letter, leftMargin=LM, rightMargin=RM,
                         topMargin=TM, bottomMargin=BM, title="Churn Drivers in Streaming Services",
                         author="Bountix research desk", subject="Consumer subscription churn, developed economies",
                         **kw)
        frame = Frame(LM, BM, CW, PH - TM - BM, id="n", leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])


def cover_story():
    el = []
    el.append(Spacer(1, 34 * mm))
    band = Table([[Paragraph("BOUNTIX RESEARCH DESK \u00b7 DATA INSIGHT REPORT", cover_k)],
                  [Paragraph("Why subscribers leave", cover_t)],
                  [Paragraph("Consumer subscription churn drivers in streaming services across developed and OECD economies, 2022\u20132026", cover_s)]],
                 colWidths=[CW])
    band.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (0, 0), 14),
        ("BOTTOMPADDING", (0, -1), (0, -1), 16),
        ("TOPPADDING", (0, 1), (0, 1), 8),
        ("TOPPADDING", (0, 2), (0, 2), 4),
    ]))
    el.append(band)
    el.append(Spacer(1, 9 * mm))
    el.append(Table([[Paragraph("<b>Question</b><br/>What actually drives cancellations in post-2022 streaming: price, content, bundling, friction \u2014 and how much of each is measurable?", meta)]],
                   colWidths=[CW]))
    el.append(Spacer(1, 6 * mm))

    kpi = [["243M", "US SVOD subscriptions at end-2023", "Antenna"],
           ["140.5M", "Cancellations in 2023, against 164.7M additions", "Antenna"],
           ["5.5%", "Weighted-average monthly churn at end-2023, +0.8pp y/y", "Antenna"],
           ["23%", "Serial churners: 3+ cancellations in two years", "Antenna"],
           ["48%", "Would cancel if price rose by US$5/month", "Deloitte 2024"]]
    data = [[Paragraph(f"<font color='#14263B' size='15'><b>{a}</b></font><br/><font size='7.2'>{b}</font><br/><font color='#8A4B08' size='6.6'>{c}</font>",
                       ParagraphStyle("k", fontName="DJS", leading=9.2, alignment=TA_LEFT, spaceAfter=0))]
            for a, b, c in kpi]
    t = Table([data], colWidths=[CW / 5.0] * 5)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                          ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                          ("INNERGRID", (0, 0), (-1, -1), 0.5, RULE),
                          ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
                          ("LEFTPADDING", (0, 0), (-1, -1), 5),
                          ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                          ("TOPPADDING", (0, 0), (-1, -1), 7),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    el.append(t)
    el.append(Spacer(1, 8 * mm))
    el.append(Paragraph(
        "This report synthesises 36 named public sources \u2014 platform filings, regulator surveys, "
        "industry panels and peer-reviewed estimates \u2014 into a quantified view of churn. It is a "
        "document-analysis study: no subscriber-level data were obtained, and every modelled figure is "
        "labelled as an estimate. Figures are drawn from sources available to the public at the time of writing; "
        "where sources disagree, both are reported.", small))
    el.append(Spacer(1, 5 * mm))
    el.append(HRFlowable(width="100%", thickness=1.1, color=AMBER))
    el.append(Spacer(1, 4 * mm))
    el.append(Paragraph("Prepared 6 December 2026 \u00b7 Order cmxbbwsv800t2o30xjwinxeje \u00b7 "
                       "Companion data files and bibliography available with this report", tiny))
    el.append(PageBreak())
    return el