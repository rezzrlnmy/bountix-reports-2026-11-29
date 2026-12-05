#!/usr/bin/env python3
"""Build the Bountix research-report PDF from the markdown draft."""
import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.colors import HexColor, black
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                               Spacer, PageBreak, Table, TableStyle, NextPageTemplate,
                               KeepTogether)

SRC = "/root/.hermes/cache/scratch/bountix-reports/report_draft.md"
OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx591eie02nukc2p5bq8xfty.pdf"
ORDER = "cmx591eie02nukc2p5bq8xfty"
TITLE = ("Research report on open-source large-language-model licensing models and "
         "enterprise adoption thresholds in knowledge-intensive industries")

NAVY = HexColor("#16324f")
ACCENT = HexColor("#8a1c1c")
GREY = HexColor("#4a4a4a")
LIGHT = HexColor("#e8edf2")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", s)
    return s


body = ParagraphStyle("body", fontName="Times-Roman", fontSize=10.5, leading=14.6,
                     alignment=TA_JUSTIFY, spaceAfter=7, textColor=black)
body_cjk = ParagraphStyle("bodycjk", parent=body, wordWrap="CJK")
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=17, leading=21,
                   textColor=NAVY, spaceBefore=16, spaceAfter=8, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.2, leading=17,
                   textColor=NAVY, spaceBefore=13, spaceAfter=6, keepWithNext=1)
h3 = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=11.2, leading=14.5,
                   textColor=ACCENT, spaceBefore=10, spaceAfter=4, keepWithNext=1)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=6.9, leading=8.6,
                     alignment=TA_LEFT, textColor=black)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=HexColor("#ffffff"))
cite = ParagraphStyle("cite", parent=body, fontSize=9.2, leading=12.4, spaceAfter=6,
                     wordWrap="CJK", alignment=TA_LEFT)
cover_kicker = ParagraphStyle("kick", fontName="Helvetica-Bold", fontSize=9.5, leading=12,
                             textColor=ACCENT, alignment=TA_CENTER)
cover_title = ParagraphStyle("ctitle", fontName="Helvetica-Bold", fontSize=23, leading=28,
                            textColor=NAVY, alignment=TA_CENTER)
cover_sub = ParagraphStyle("csub", fontName="Times-Roman", fontSize=13, leading=17,
                          textColor=GREY, alignment=TA_CENTER)
cover_meta = ParagraphStyle("cmeta", fontName="Helvetica", fontSize=10, leading=15,
                           textColor=black, alignment=TA_CENTER)


def draw_cover(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, letter[1] - 0.55 * inch, letter[0], 0.55 * inch, stroke=0, fill=1)
    canv.setFillColor(ACCENT)
    canv.rect(0, 0.85 * inch, letter[0], 0.06 * inch, stroke=0, fill=1)
    canv.setFillColor(GREY)
    canv.setFont("Helvetica", 8)
    canv.drawCentredString(letter[0] / 2, 0.6 * inch,
                          "Bountix research report  |  Order " + ORDER)
    canv.restoreState()


def draw_body(canv, doc):
    canv.saveState()
    canv.setStrokeColor(LIGHT)
    canv.setLineWidth(0.7)
    canv.line(0.9 * inch, letter[1] - 0.72 * inch, letter[0] - 0.9 * inch, letter[1] - 0.72 * inch)
    canv.setFont("Helvetica", 7.8)
    canv.setFillColor(GREY)
    canv.drawString(0.9 * inch, letter[1] - 0.62 * inch, "Open-source LLM licensing")
    canv.drawRightString(letter[0] - 0.9 * inch, letter[1] - 0.62 * inch, "Order " + ORDER)
    canv.line(0.9 * inch, 0.72 * inch, letter[0] - 0.9 * inch, 0.72 * inch)
    canv.drawString(0.9 * inch, 0.55 * inch, "Bountix  |  4 December 2026")
    canv.drawRightString(letter[0] - 0.9 * inch, 0.55 * inch, "Page %d" % canv.getPageNumber())
    canv.restoreState()


def parse(md):
    lines = md.split("\n")
    story = []
    i = 0
    in_refs = False
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                raw = lines[i].strip().strip("|")
                cells = [c.strip() for c in raw.split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            if rows:
                ncols = max(len(r) for r in rows)
                rows = [r + [""] * (ncols - len(r)) for r in rows]
                data = [[Paragraph(inline(c), cellh if ri == 0 else cell) for c in r] for ri, r in enumerate(rows)]
                if ncols == 7:
                    widths = [1.25 * inch, 1.25 * inch, 0.62 * inch, 0.95 * inch, 1.0 * inch, 1.1 * inch, 1.93 * inch]
                else:
                    widths = [6.7 * inch / ncols] * ncols
                t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
                t.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                    ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#9aa7b1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#ffffff"), HexColor("#f2f5f8")]),
                    ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
                    ("TOPPADDING", (0, 0), (-1, -1), 3),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ]))
                story.append(Spacer(1, 4))
                story.append(t)
                story.append(Spacer(1, 8))
            continue
        if line.startswith("### "):
            story.append(Paragraph(inline(line[4:]), h3))
        elif line.startswith("## "):
            text = line[3:]
            if text.strip().lower() == "works cited":
                in_refs = True
            story.append(Paragraph(inline(text), h1 if text.strip().lower().startswith("works") else h2))
        elif line.startswith("# "):
            pass
        elif line.startswith("- "):
            story.append(Paragraph(inline(line[2:]), ParagraphStyle("b", parent=body, leftIndent=16, bulletIndent=6, spaceAfter=3)))
        else:
            st = cite if in_refs else body
            story.append(Paragraph(inline(line), st))
        i += 1
    return story


def main():
    md = open(SRC, encoding="utf-8").read()
    doc = BaseDocTemplate(OUT, pagesize=letter,
                          leftMargin=0.9 * inch, rightMargin=0.9 * inch,
                          topMargin=0.9 * inch, bottomMargin=0.9 * inch,
                          title="Open-source LLM licensing",
                          author="Bountix research desk")
    fw = letter[0] - 1.8 * inch
    cover_frame = Frame(0.9 * inch, 1.1 * inch, fw, letter[1] - 2.5 * inch, id="cover")
    body_frame = Frame(0.9 * inch, 0.9 * inch, fw, letter[1] - 1.8 * inch, id="body")
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[cover_frame], onPage=draw_cover),
        PageTemplate(id="Body", frames=[body_frame], onPage=draw_body),
    ])

    story = [NextPageTemplate("Body")]
    story += [
        Spacer(1, 1.55 * inch),
        Paragraph("BOUNTIX RESEARCH REPORT", cover_kicker),
        Spacer(1, 0.28 * inch),
        Paragraph(TITLE, cover_title),
        Spacer(1, 0.22 * inch),
        Paragraph("Open-source large language models: licence architectures, enterprise adoption thresholds and sector risk", cover_sub),
        Spacer(1, 0.65 * inch),
        Paragraph("Order reference: " + ORDER, cover_meta),
        Spacer(1, 0.08 * inch),
        Paragraph("Bounty: cmx590pzc02nekc2p8bdhvkjx", cover_meta),
        Spacer(1, 0.08 * inch),
        Paragraph("4 December 2026", cover_meta),
        Spacer(1, 0.5 * inch),
        Paragraph("Prepared for the Bountix publisher. This is a desk-based research synthesis, not legal advice.", cover_sub),
        PageBreak(),
    ]
    story += parse(md)
    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    main()