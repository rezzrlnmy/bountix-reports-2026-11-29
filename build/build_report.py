#!/usr/bin/env python3
"""Build the Bountix research report PDF with ReportLab platypus."""
import os, re, glob, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, Image, PageBreak, KeepTogether, NextPageTemplate)
from reportlab.pdfgen import canvas as rl_canvas
import pypdf

BASE = os.path.dirname(os.path.abspath(__file__))
MD_DIR = os.path.join(BASE, "md")
OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8612ci046kkc2pcu6e1acc.pdf"

NAVY = colors.HexColor("#12355b")
TEAL = colors.HexColor("#0e7c86")
INK = colors.HexColor("#1b2733")
GREY = colors.HexColor("#5b6770")
LIGHT = colors.HexColor("#eef2f6")
RULE = colors.HexColor("#c9d3dc")
PALE = colors.HexColor("#f7f9fb")

# ---------------------------------------------------------------- styles
def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.8, leading=14.2, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=6.5)
    base.update(kw)
    return ParagraphStyle(name, **base)

st = {
 "body": S("body"),
 "body_tight": S("body_tight", spaceAfter=3.5),
 "h1": S("h1", fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=NAVY,
         alignment=TA_LEFT, spaceBefore=16, spaceAfter=8),
 "h2": S("h2", fontName="Helvetica-Bold", fontSize=12.6, leading=16, textColor=TEAL,
         alignment=TA_LEFT, spaceBefore=11, spaceAfter=5),
 "h3": S("h3", fontName="Helvetica-BoldOblique", fontSize=10.6, leading=14, textColor=INK,
         alignment=TA_LEFT, spaceBefore=8, spaceAfter=3),
 "bullet": S("bullet", leftIndent=13, bulletIndent=4, spaceAfter=3.2),
 "num": S("num", leftIndent=16, bulletIndent=5, spaceAfter=3.6),
 "caption": S("caption", fontName="Helvetica-Bold", fontSize=9.1, leading=12,
              textColor=NAVY, alignment=TA_LEFT, spaceBefore=9, spaceAfter=3),
 "source": S("source", fontName="Helvetica-Oblique", fontSize=7.9, leading=10.4,
             textColor=GREY, alignment=TA_LEFT, spaceBefore=2, spaceAfter=10),
 "tablecell": S("tablecell", fontSize=7.9, leading=10.1, alignment=TA_LEFT, spaceAfter=0),
 "tablehead": S("tablehead", fontName="Helvetica-Bold", fontSize=7.9, leading=10.1,
                textColor=colors.white, alignment=TA_LEFT, spaceAfter=0),
 "callout": S("callout", fontSize=9.6, leading=13.6, textColor=NAVY,
              backColor=LIGHT, borderColor=TEAL, borderWidth=0.8, borderPadding=7,
              spaceBefore=6, spaceAfter=10),
 "figcaption": S("figcaption", fontName="Helvetica-Bold", fontSize=9.1, leading=12,
                 textColor=NAVY, alignment=TA_LEFT, spaceBefore=6, spaceAfter=2),
 "figsource": S("figsource", fontName="Helvetica-Oblique", fontSize=7.9, leading=10.4,
                textColor=GREY, alignment=TA_LEFT, spaceAfter=10),
}

def para(text, style="body"):
    return Paragraph(text, st[style])

def bullets(items, style="bullet"):
    return [Paragraph(f"<bullet>&bull;</bullet>{i}", st[style]) for i in items]

# ---------------------------------------------------------------- inline markup
def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # restore intended tags
    t = t.replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")
    t = t.replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>")
    return t

def rich(t):
    """Support **bold** and *italic* without escaping user ampersands prematurely."""
    t = t.replace("&", "&amp;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t, flags=re.S)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", t, flags=re.S)
    return t

# ---------------------------------------------------------------- figures
def make_figures():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    d = os.path.join(BASE, "fig")
    os.makedirs(d, exist_ok=True)

    # Figure 1: connectivity by income group + learning poverty
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.35), dpi=220)
    ax = axes[0]
    labels = ["High-income", "Upper-middle", "Lower-middle", "Low-income"]
    vals = [93, 79, 56, 27]
    bars = ax.bar(labels, vals, color=["#12355b", "#2b6a9b", "#4d9fbf", "#9fc7d6"], width=0.68)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width()/2, v + 2, f"{v}%", ha="center", fontsize=8, color="#1b2733")
    ax.set_ylim(0, 108)
    ax.set_ylabel("Population using the internet (%)", fontsize=8)
    ax.set_title("Internet use by income group, 2022", fontsize=9, color="#12355b", fontweight="bold")
    ax.tick_params(axis="x", labelsize=7.2, rotation=12)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dde3e8", linewidth=0.7)
    ax.set_axisbelow(True)

    ax = axes[1]
    labs = ["LMIC\n2019", "LMIC\n2022", "Sub-Saharan\nAfrica 2019"]
    vv = [57, 70, 86]
    bars = ax.bar(labs, vv, color=["#0e7c86", "#12355b", "#b4573f"], width=0.6)
    for b, v in zip(bars, vv):
        ax.text(b.get_x() + b.get_width()/2, v + 1.5, f"{v}%", ha="center", fontsize=8, color="#1b2733")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Children unable to read a simple text by age 10 (%)", fontsize=8)
    ax.set_title("Learning poverty, selected estimates", fontsize=9, color="#12355b", fontweight="bold")
    ax.tick_params(axis="x", labelsize=7.2)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dde3e8", linewidth=0.7)
    ax.set_axisbelow(True)

    fig.text(0.5, -0.02, "Sources: World Bank (2024), Digital Progress and Trends Report 2023; "
             "World Bank et al. (2022), The State of Global Learning Poverty: 2022 Update.",
             ha="center", fontsize=6.8, color="#5b6770")
    fig.tight_layout()
    p1 = os.path.join(d, "fig1_access_learning.png")
    fig.savefig(p1, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    # Figure 2: effect sizes
    fig, ax = plt.subplots(figsize=(9.2, 3.9), dpi=220)
    rows = [
        ("M-Shule SMS, Kenya (2025)", 0.46, 0.46),
        ("Harvard AI tutor, physics (2025)", 0.63, 0.63),
        ("ITS meta-analysis median (50 studies)", 0.66, 0.66),
        ("Mindspark, Delhi (2019), math", 0.37, 0.37),
        ("Mindspark, Delhi (2019), Hindi", 0.23, 0.23),
        ("Mindspark, Rajasthan (2024), math", 0.22, 0.22),
        ("Mindspark, Rajasthan (2024), Hindi", 0.20, 0.20),
    ]
    labels = [r[0] for r in rows][::-1]
    vals = [r[1] for r in rows][::-1]
    colors_bar = ["#9fc7d6" if "meta" not in l else "#12355b" for l in labels]
    bars = ax.barh(labels, vals, color=colors_bar, height=0.62)
    for b, v in zip(bars, vals):
        ax.text(v + 0.012, b.get_y() + b.get_height()/2, f"{v:.2f}", va="center", fontsize=7.6, color="#1b2733")
    ax.set_xlim(0, 0.82)
    ax.set_xlabel("Standard-deviation effect on learning outcomes", fontsize=8)
    ax.set_title("Selected effect sizes from technology-supported tutoring studies", fontsize=9.4,
                 color="#12355b", fontweight="bold")
    ax.tick_params(axis="y", labelsize=7.1)
    ax.tick_params(axis="x", labelsize=7.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", color="#dde3e8", linewidth=0.7)
    ax.set_axisbelow(True)
    fig.text(0.5, -0.04, "Sources: Jordan et al. (2025); Kestin et al. (2025); Kulik and Fletcher (2016); "
             "Muralidharan, Singh and Ganimian (2019); J-PAL (n.d.). Values are not directly comparable: "
             "samples, curricula and outcome measures differ. The Harvard linear estimate is 0.63; "
             "quantile estimates range from 0.73 to 1.30.",
             ha="center", fontsize=6.4, color="#5b6770")
    fig.tight_layout()
    p2 = os.path.join(d, "fig2_effects.png")
    fig.savefig(p2, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    # Figure 3: enabler matrix (author assessment)
    fig, ax = plt.subplots(figsize=(9.2, 3.9), dpi=220)
    items = [
        ("Device and connectivity\nfinance", 2.1, 4.2, 900, "#0e7c86"),
        ("Teacher professional\ndevelopment", 4.3, 4.6, 760, "#12355b"),
        ("Curriculum alignment\nand local content", 3.0, 3.4, 620, "#2b6a9b"),
        ("Data governance and\nprivacy assurance", 4.6, 2.8, 540, "#b4573f"),
        ("Sustained public\nfunding", 1.6, 3.9, 680, "#4d9fbf"),
        ("Parent and community\nengagement", 2.7, 2.3, 430, "#7d9db5"),
    ]
    for lab, x, y, size, c in items:
        ax.scatter(x, y, s=size, color=c, alpha=0.55, edgecolor="white", linewidth=1.4, zorder=3)
        ax.text(x, y - 0.62, lab, ha="center", va="top", fontsize=6.9, color="#1b2733", zorder=4)
    ax.axvline(3.1, color="#9aa7b0", linewidth=0.8, linestyle="--")
    ax.axhline(3.5, color="#9aa7b0", linewidth=0.8, linestyle="--")
    ax.set_xlim(1, 5.5); ax.set_ylim(1.4, 5.3)
    ax.set_xlabel("Strength of implementation enabler (author's ordinal assessment)", fontsize=8)
    ax.set_ylabel("Strength of evidence that the enabler supports\nsustained use (author's ordinal assessment)", fontsize=8)
    ax.set_title("Enabler matrix: six levers for sustained adoption", fontsize=9.4, color="#12355b", fontweight="bold")
    ax.tick_params(labelsize=7.2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color="#e6eaed", linewidth=0.6)
    ax.set_axisbelow(True)
    fig.text(0.5, -0.05, "Author's synthesis from UNESCO (2023), World Bank (2024) and the evaluations cited in "
             "this report. Bubble size is indicative only. Positions are judgements, not measurements.",
             ha="center", fontsize=6.5, color="#5b6770")
    fig.tight_layout()
    p3 = os.path.join(d, "fig3_enablers.png")
    fig.savefig(p3, bbox_inches="tight", facecolor="white")
    plt.close(fig)

# ---------------------------------------------------------------- doc
class NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *a, **kw):
        rl_canvas.Canvas.__init__(self, *a, **kw)
        self._saved = []
    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()
    def save(self):
        n = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.setFont("Helvetica", 7.6)
            self.setFillColor(GREY)
            self.drawString(2.0*cm, 1.35*cm, "Bountix cmx8612ci046kkc2pcu6e1acc")
            self.drawRightString(19.0*cm, 1.35*cm, f"Page {self._pageNumber} of {n}")
            self.setStrokeColor(RULE); self.setLineWidth(0.5)
            self.line(2.0*cm, 1.75*cm, 19.0*cm, 1.75*cm)
            rl_canvas.Canvas.showPage(self)
        rl_canvas.Canvas.save(self)

def cover(c, doc):
    c.setFillColor(NAVY)
    c.rect(0, 0, 21.0*cm, 29.7*cm, stroke=0, fill=1)
    c.setFillColor(TEAL)
    c.rect(2.0*cm, 24.2*cm, 4.2*cm, 0.18*cm, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9.2)
    c.drawString(2.0*cm, 25.15*cm, "RESEARCH REPORT  |  EVIDENCE REVIEW")
    c.setFillColor(colors.white)
    t = c.beginText(2.0*cm, 20.4*cm)
    t.setFont("Helvetica-Bold", 25)
    t.textLine("Adoption Barriers and")
    t.textLine("Scaling Strategies of AI-Powered")
    t.textLine("K-12 Tutoring Platforms")
    t.textLine("in Middle-Income Markets")
    c.drawText(t)
    c.setFillColor(colors.HexColor("#c9d9e5"))
    t2 = c.beginText(2.0*cm, 16.7*cm)
    t2.setFont("Helvetica", 11.4)
    t2.textLine("Why uptake is uneven across Southeast Asia, Latin America and")
    t2.textLine("Sub-Saharan Africa, and what edtech operators, school districts and")
    t2.textLine("policymakers can do about it.")
    c.drawText(t2)
    c.setStrokeColor(colors.HexColor("#3d6283")); c.setLineWidth(0.8)
    c.line(2.0*cm, 15.6*cm, 19.0*cm, 15.6*cm)
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.white)
    lines = [
        ("Prepared for", "Bountix client"),
        ("Prepared by", "Independent Research Desk"),
        ("Date", "4 December 2026"),
        ("Version", "1.0 (final)"),
        ("Evidence base", "24 public sources; government statistics, peer-reviewed research and company disclosures"),
    ]
    y = 14.6*cm
    for k, v in lines:
        c.setFont("Helvetica-Bold", 8.2)
        c.setFillColor(colors.HexColor("#9fc7d6"))
        c.drawString(2.0*cm, y, k.upper())
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.white)
        c.drawString(5.0*cm, y, v)
        y -= 0.78*cm
    c.setFont("Helvetica-Oblique", 7.6)
    c.setFillColor(colors.HexColor("#9fb6c6"))
    c.drawString(2.0*cm, 3.05*cm, "This report is a desk review of publicly available evidence. It contains no primary survey data.")
    c.drawString(2.0*cm, 2.35*cm, "Estimates are labelled as such. All figures are attributed in the text, tables and bibliography.")

def body_page(c, doc):
    c.setStrokeColor(RULE); c.setLineWidth(0.5)
    c.line(2.0*cm, 28.0*cm, 19.0*cm, 28.0*cm)

def build():
    make_figures()
    story = [NextPageTemplate("body"), PageBreak()]
    # title page is drawn by the cover canvas
    story.append(Spacer(1, 1))

    md_files = sorted(glob.glob(os.path.join(MD_DIR, "*.md")))
    raw = []
    for f in md_files:
        with open(f, encoding="utf-8") as fh:
            raw.append(fh.read())
    text = "\n\n".join(raw)

    lines = text.split("\n")
    i = 0
    first_h1_done = False
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1; continue
        if line.startswith("[[FIG:"):
            path = line.split(":", 1)[1].split("]]")[0].strip()
            cap = lines[i+1].strip()
            src = lines[i+2].strip()
            from PIL import Image as PILImage
            w, h = PILImage.open(path).size
            maxw = 16.6*cm
            scale = maxw / (w*mm/25.4)
            img = Image(path, width=maxw, height=(h*mm/25.4)*scale)
            story.append(img)
            story.append(para(cap, "figcaption"))
            story.append(para(src, "figsource"))
            i += 3; continue
        if line.startswith("!["):
            path = line.split("](", 1)[1].rsplit(")", 1)[0].strip()
            cap = lines[i+1].strip()
            src = lines[i+2].strip()
            from PIL import Image as PILImage
            w, h = PILImage.open(path).size
            maxw = 16.6*cm
            scale = maxw / (w*mm/25.4)
            img = Image(path, width=maxw, height=(h*mm/25.4)*scale)
            story.append(img)
            story.append(para(cap, "figcaption"))
            story.append(para(src, "figsource"))
            i += 3; continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rawrow = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in rawrow if c):
                    rows.append(rawrow)
                i += 1
            # caption/source handled by adjacent paragraphs
            ncol = max(len(r) for r in rows)
            rows = [r + [""]*(ncol-len(r)) for r in rows]
            data = []
            for ridx, r in enumerate(rows):
                data.append([Paragraph(rich(c), st["tablehead"] if ridx == 0 else st["tablecell"]) for c in r])
            t = Table(data, colWidths=[(17.0*cm)/ncol]*ncol, repeatRows=1)
            cmds = [("BACKGROUND", (0,0), (-1,0), NAVY),
                    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                    ("GRID", (0,0), (-1,-1), 0.4, RULE),
                    ("VALIGN", (0,0), (-1,-1), "TOP"),
                    ("LEFTPADDING", (0,0), (-1,-1), 4),
                    ("RIGHTPADDING", (0,0), (-1,-1), 4),
                    ("TOPPADDING", (0,0), (-1,-1), 3.5),
                    ("BOTTOMPADDING", (0,0), (-1,-1), 3.5)]
            for r in range(1, len(data)):
                if r % 2 == 0:
                    cmds.append(("BACKGROUND", (0,r), (-1,r), PALE))
            t.setStyle(TableStyle(cmds))
            story.append(Spacer(1, 4))
            story.append(t)
            story.append(Spacer(1, 2))
            continue
        if line.startswith("#### "):
            story.append(para(rich(line[5:]), "h3")); i += 1; continue
        if line.startswith("### "):
            story.append(para(rich(line[4:]), "h2")); i += 1; continue
        if line.startswith("## "):
            story.append(para(rich(line[3:]), "h1")); i += 1; continue
        if line.startswith("# "):
            story.append(para(rich(line[2:]), "h1")); i += 1; continue
        if line.startswith("> "):
            story.append(para(rich(line[2:]), "callout")); i += 1; continue
        m = re.match(r"^(\d+)\.\s+(.*)", line)
        if m:
            story.append(para(f"<bullet>{m.group(1)}.</bullet>{rich(m.group(2))}", "num")); i += 1; continue
        if line.startswith("- "):
            story.append(para(f"<bullet>&bull;</bullet>{rich(line[2:])}", "bullet")); i += 1; continue
        if line.strip() == "[[PAGEBREAK]]":
            story.append(PageBreak()); i += 1; continue
        if line.strip() == "---":
            story.append(Spacer(1, 4)); i += 1; continue
        if line.startswith("Caption:"):
            story.append(para(rich(line[8:]), "caption")); i += 1; continue
        if line.startswith("Source:"):
            story.append(para(rich(line[7:]), "source")); i += 1; continue
        story.append(para(rich(line), "body")); i += 1

    doc = BaseDocTemplate(OUT, pagesize=A4,
                         leftMargin=2.0*cm, rightMargin=2.0*cm,
                         topMargin=2.1*cm, bottomMargin=2.2*cm,
                         title="Adoption Barriers and Scaling Strategies of AI-Powered K-12 Tutoring Platforms in Middle-Income Markets",
                         author="Independent Research Desk", subject="Research report")
    frame = Frame(2.0*cm, 2.2*cm, 17.0*cm, 25.2*cm, id="body")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[Frame(2*cm, 2*cm, 17*cm, 25*cm)], onPage=cover),
        PageTemplate(id="body", frames=[frame], onPage=body_page),
    ])
    doc.build(story, canvasmaker=NumberedCanvas)

    # verification
    rd = pypdf.PdfReader(OUT)
    txt = "\n".join(p.extract_text() or "" for p in rd.pages)
    words = len(re.findall(r"\b[\w’'-]+\b", txt))
    print(f"PAGES={len(rd.pages)} WORDS={words} CHARS={len(txt)}")

if __name__ == "__main__":
    build()
