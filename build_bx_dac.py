# -*- coding: utf-8 -*-
import re, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, HRFlowable)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
ORDER = "cmx591ekq02o0kc2p86x5v8sc"
BOUNTY = "Research report on direct-air-capture deployment economics and jurisdictional incentive landscapes"
OUT = os.path.join(BASE, f"bountix_{ORDER}.pdf")

NAVY = colors.HexColor("#14213D")
NAVY2 = colors.HexColor("#1F3A68")
ACCENT = colors.HexColor("#B23A2E")
TEAL = colors.HexColor("#0F6B6B")
LIGHT = colors.HexColor("#EEF2F7")
LIGHT2 = colors.HexColor("#F7F9FC")
GREY = colors.HexColor("#5B6472")
RULE = colors.HexColor("#C9D2DE")

PW, PH = A4
LM = RM = 19 * mm
TM = 24 * mm
BM = 20 * mm
CW = PW - LM - RM

ss = getSampleStyleSheet()
S = {
 "title": ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=25,
                        leading=29, textColor=NAVY, alignment=TA_LEFT, spaceAfter=8),
 "subtitle": ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica", fontSize=12.5,
                           leading=17, textColor=ACCENT, spaceAfter=10),
 "cover_meta": ParagraphStyle("cover_meta", parent=ss["Normal"], fontName="Helvetica", fontSize=9.5,
                             leading=14, textColor=colors.HexColor("#2B3445")),
 "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=18, leading=22,
                     textColor=NAVY, spaceBefore=2, spaceAfter=10),
 "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13, leading=16.5,
                     textColor=NAVY2, spaceBefore=11, spaceAfter=5, keepWithNext=1),
 "h3": ParagraphStyle("h3", parent=ss["Heading3"], fontName="Helvetica-BoldOblique", fontSize=10.5,
                     leading=13.5, textColor=TEAL, spaceBefore=8, spaceAfter=3, keepWithNext=1),
 "body": ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.4, leading=13.2,
                       alignment=TA_JUSTIFY, spaceAfter=5.5),
 "caption": ParagraphStyle("caption", parent=ss["BodyText"], fontName="Helvetica-Oblique", fontSize=7.9,
                          leading=10.4, textColor=GREY, alignment=TA_LEFT, spaceBefore=3, spaceAfter=11),
 "cell": ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.3, leading=9.4,
                       alignment=TA_LEFT, spaceAfter=0),
 "cellh": ParagraphStyle("cellh", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=7.4,
                        leading=9.4, textColor=colors.white, alignment=TA_LEFT, spaceAfter=0),
 "cellb": ParagraphStyle("cellb", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=7.3,
                        leading=9.4, alignment=TA_LEFT, spaceAfter=0),
 "small": ParagraphStyle("small", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.2, leading=11,
                        textColor=GREY, alignment=TA_LEFT, spaceAfter=4),
}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def para(txt, style="body"):
    return Paragraph(esc(txt), S[style])


def table(rows, widths):
    data = []
    for i, r in enumerate(rows):
        out = []
        for c in r:
            st = "cellh" if i == 0 else "cell"
            out.append(Paragraph(esc(c), S[st]))
        data.append(out)
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
            ("BACKGROUND", (0, 0), (-1, 0), NAVY)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def body_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE); canv.setLineWidth(0.5)
    canv.line(LM, PH - 15 * mm, PW - RM, PH - 15 * mm)
    canv.setFont("Helvetica", 7.2); canv.setFillColor(GREY)
    canv.drawString(LM, PH - 12 * mm, "Direct-air-capture deployment economics and jurisdictional incentive landscapes")
    canv.drawRightString(PW - RM, PH - 12 * mm, "Order " + ORDER)
    canv.line(LM, 15 * mm, PW - RM, 15 * mm)
    canv.drawRightString(PW - RM, 11 * mm, "Page %d" % doc.page)
    canv.restoreState()


class Doc(BaseDocTemplate):
    def __init__(self, fn):
        BaseDocTemplate.__init__(self, fn, pagesize=A4, leftMargin=LM, rightMargin=RM,
                                topMargin=TM, bottomMargin=BM,
                                title=BOUNTY, author="Research desk",
                                subject="DAC deployment economics and jurisdictional incentives")
        fr = Frame(LM, BM, CW, PH - TM - BM, id="n", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="cover", frames=[fr], onPage=self.cover_page),
                              PageTemplate(id="body", frames=[fr], onPage=body_page)])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY); canv.rect(0, PH - 112 * mm, PW, 112 * mm, stroke=0, fill=1)
        canv.setFillColor(ACCENT); canv.rect(0, PH - 117 * mm, PW, 5 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.white); canv.setFont("Helvetica-Bold", 9)
        canv.drawString(LM, PH - 30 * mm, "RESEARCH REPORT  |  CLIMATE TECHNOLOGY AND POLICY")
        canv.setFont("Helvetica", 9.5)
        canv.drawString(LM, PH - 40 * mm, "Evidence review, 2018-2026  |  Prepared December 2026")
        canv.setFillColor(NAVY); canv.setFont("Helvetica-Bold", 21)
        canv.drawString(LM, PH - 72 * mm, "Direct-air-capture deployment economics")
        canv.setFont("Helvetica", 21)
        canv.drawString(LM, PH - 84 * mm, "and jurisdictional incentive landscapes")
        canv.setFillColor(ACCENT); canv.setFont("Helvetica-Bold", 11)
        canv.drawString(LM, PH - 96 * mm, "A cited research report")
        canv.setFillColor(NAVY); canv.setFont("Helvetica", 10)
        canv.drawString(LM, 118 * mm, "Order reference: " + ORDER)
        canv.setFont("Helvetica", 9.4)
        canv.drawString(LM, 108 * mm, "Bounty: " + BOUNTY)
        canv.drawString(LM, 101 * mm, "European Union  |  United States  |  Canada  |  Australia  |  Gulf Cooperation Council")
        canv.setStrokeColor(RULE); canv.setLineWidth(0.6)
        canv.line(LM, 92 * mm, PW - RM, 92 * mm)
        canv.setFont("Helvetica", 8.4)
        canv.setFillColor(GREY)
        canv.drawString(LM, 84 * mm, "7,000-9,000-word research report  |  22 sources  |  cost data in tables  |  jurisdiction policy mapping")
        canv.drawString(LM, 76 * mm, "Cost ranges are attributed to named sources; estimates are labelled; projections are limited to source scenarios.")
        canv.setStrokeColor(RULE); canv.setLineWidth(0.6)
        canv.line(LM, 22 * mm, PW - RM, 22 * mm)
        canv.setFont("Helvetica", 8.4); canv.setFillColor(GREY)
        canv.drawString(LM, 14 * mm, "Prepared for the Bountix order. Research document; not legal, financial or investment advice.")
        canv.restoreState()


def parse(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    story = []
    i = 0
    first_h1 = True
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1; continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c or "---") for c in cells):
                    rows.append(cells)
                i += 1
            widths = [CW / len(rows[0])] * len(rows[0])
            # proportional widths for readability
            if len(rows[0]) == 5:
                widths = [CW * f for f in (0.16, 0.22, 0.22, 0.24, 0.16)]
            elif len(rows[0]) == 4:
                widths = [CW * f for f in (0.18, 0.27, 0.27, 0.28)]
            elif len(rows[0]) == 3:
                widths = [CW * f for f in (0.22, 0.38, 0.40)]
            else:
                widths = [CW / len(rows[0])] * len(rows[0])
            story.append(table(rows, widths))
            story.append(Spacer(1, 4))
            continue
        if line.startswith("### "):
            story.append(para(line[4:], "h3"))
        elif line.startswith("## "):
            story.append(para(line[3:], "h2"))
        elif line.startswith("# "):
            txt = line[2:]
            if not first_h1:
                story.append(PageBreak())
            first_h1 = False
            story.append(para(txt, "h1"))
        elif line.startswith("- "):
            story.append(para("\u2022  " + line[2:], "body"))
        else:
            story.append(para(line, "body"))
        i += 1
    return story


def main():
    doc = Doc(OUT)
    from reportlab.platypus import NextPageTemplate
    story = [NextPageTemplate("body"), PageBreak()]
    story.extend(parse(os.path.join(BASE, "bx_dac.md")))
    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    main()