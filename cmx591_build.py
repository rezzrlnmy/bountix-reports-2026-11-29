import re, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate, KeepTogether)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
ORDER = "cmx591eli02o2kc2pe60h098w"
BOUNTY = "cmx590h0i02mykc2p0nqaieom"
TITLE = "Research report on global cybersecurity insurance market growth drivers and small enterprise adoption gaps"
OUT = os.path.join(BASE, f"bountix_{ORDER}.pdf")

NAVY = colors.HexColor("#14263B")
TEAL = colors.HexColor("#0F6B6B")
GREY = colors.HexColor("#4A5568")
LIGHT = colors.HexColor("#EEF2F6")
RULE = colors.HexColor("#C9D2DC")

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
                     leading=13.6, alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1A202C"))
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17,
                   leading=21, textColor=NAVY, spaceBefore=14, spaceAfter=8)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12.4,
                   leading=16, textColor=TEAL, spaceBefore=11, spaceAfter=5)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=12, bulletIndent=3, spaceAfter=3.5)
ref = ParagraphStyle("ref", parent=body, fontSize=8.3, leading=11.2, spaceAfter=4.5, alignment=TA_LEFT)
caption = ParagraphStyle("caption", parent=body, fontSize=8.4, leading=11, textColor=GREY, spaceBefore=2, spaceAfter=8)

def P(t, s=body):
    return Paragraph(t, s)

def parse_md(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                ncol = max(len(r) for r in rows)
                rows = [r + [""] * (ncol - len(r)) for r in rows]
                data = [[Paragraph(c, ref if j == 0 else ParagraphStyle("tc", parent=ref, fontSize=8.0, leading=10.2)) for j, c in enumerate(r)] for r in rows]
                t = Table(data, colWidths=[None] * ncol, repeatRows=1)
                t.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                    ("LEFTPADDING", (0, 0), (-1, -1), 4),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                    ("TOPPADDING", (0, 0), (-1, -1), 3),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ]))
                blocks.append(("table", t))
            continue
        if ln.startswith("### "):
            blocks.append(("h2", ln[4:].strip())); i += 1; continue
        if ln.startswith("## "):
            blocks.append(("h2", ln[3:].strip())); i += 1; continue
        if ln.startswith("# "):
            blocks.append(("h1", ln[2:].strip())); i += 1; continue
        if ln.startswith("- "):
            blocks.append(("bullet", ln[2:].strip())); i += 1; continue
        if re.match(r"^\d+\.\s", ln):
            blocks.append(("bullet", re.sub(r"^\d+\.\s", "", ln))); i += 1; continue
        # paragraph
        buf = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||- )\s", lines[i]) and not re.match(r"^\d+\.\s", lines[i]):
            buf.append(lines[i].strip()); i += 1
        blocks.append(("p", " ".join(buf)))
    return blocks

def cover():
    f = []
    f.append(Spacer(1, 42 * mm))
    f.append(Paragraph("BOUNTIX RESEARCH REPORT", ParagraphStyle("k", fontName="Helvetica-Bold", fontSize=9.5,
                   leading=12, textColor=TEAL, spaceAfter=10)))
    f.append(Paragraph(TITLE, ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=24, leading=29,
                   textColor=NAVY, spaceAfter=14)))
    f.append(Table([[""]], colWidths=[52 * mm], rowHeights=[2.2],
                  style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
    f.append(Spacer(1, 10 * mm))
    f.append(Paragraph("Order reference: " + ORDER, ParagraphStyle("o", fontName="Helvetica-Bold", fontSize=13,
                   leading=17, textColor=colors.black, spaceAfter=6)))
    f.append(Paragraph("Bounty: " + BOUNTY, ParagraphStyle("b", fontName="Helvetica", fontSize=10.5,
                   leading=15, textColor=GREY, spaceAfter=4)))
    f.append(Paragraph("Domain: research report &nbsp;|&nbsp; Experience level: junior &nbsp;|&nbsp; Language: English",
                   ParagraphStyle("d", fontName="Helvetica", fontSize=9, leading=13, textColor=GREY, spaceAfter=24)))
    meta = [[Paragraph("<b>Prepared for</b>", ref), Paragraph("Bountix Admin Publisher", ref)],
            [Paragraph("<b>Subject</b>", ref), Paragraph("Global cybersecurity insurance market growth drivers and SME adoption gaps", ref)],
            [Paragraph("<b>Evidence base</b>", ref), Paragraph("Public sources 2019-2026: regulators, rating agencies, reinsurers, brokers, surveys and statutory rules", ref)],
            [Paragraph("<b>Date</b>", ref), Paragraph("4 December 2026", ref)]]
    mt = Table(meta, colWidths=[38 * mm, 118 * mm])
    mt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.4, RULE),
                           ("BACKGROUND", (0, 0), (0, -1), LIGHT), ("LEFTPADDING", (0, 0), (-1, -1), 6),
                           ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    f.append(mt)
    f.append(Spacer(1, 16 * mm))
    f.append(Paragraph("This report contains no original survey data or actuarial projections. Every figure is attributed to a named public source; estimates and forecasts are labelled as such. It is prepared for research and discussion purposes and is not investment, legal or insurance advice.",
                   ParagraphStyle("n", parent=body, fontSize=8.2, leading=11.4, textColor=GREY, alignment=TA_LEFT)))
    return f

def on_cover(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, A4[1] - 22 * mm, A4[0], 22 * mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 9)
    canv.drawString(20 * mm, A4[1] - 13.5 * mm, "BOUNTIX  |  RESEARCH REPORT")
    canv.setFont("Helvetica", 8)
    canv.drawRightString(A4[0] - 20 * mm, A4[1] - 13.5 * mm, ORDER)
    canv.setStrokeColor(RULE); canv.setLineWidth(0.6)
    canv.line(20 * mm, 18 * mm, A4[0] - 20 * mm, 18 * mm)
    canv.setFillColor(GREY); canv.setFont("Helvetica", 7.6)
    canv.drawString(20 * mm, 12 * mm, "Confidential research deliverable. Not for distribution without permission.")
    canv.drawRightString(A4[0] - 20 * mm, 12 * mm, "Page 1")
    canv.restoreState()

def on_body(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE); canv.setLineWidth(0.5)
    canv.line(20 * mm, 25 * mm, A4[0] - 20 * mm, 25 * mm)
    canv.setFont("Helvetica", 7.4); canv.setFillColor(GREY)
    canv.drawString(20 * mm, 19 * mm, f"Order reference: {ORDER}")
    canv.drawCentredString(A4[0] / 2, 19 * mm, "Cybersecurity insurance: growth drivers and SME adoption gaps")
    canv.drawRightString(A4[0] - 20 * mm, 19 * mm, f"Page {doc.page}")
    canv.restoreState()

def build():
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                         topMargin=22 * mm, bottomMargin=30 * mm,
                         title="Cybersecurity insurance market growth drivers and small enterprise adoption gaps",
                         author="Bountix research report", subject=f"Order {ORDER}")
    frame = Frame(20 * mm, 30 * mm, A4[0] - 40 * mm, A4[1] - 52 * mm, id="f")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=on_cover),
        PageTemplate(id="body", frames=[frame], onPage=on_body),
    ])
    story = cover()
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())

    # Executive summary as its own opening section, unnumbered
    story.append(P("Executive summary", h1))
    for b in parse_md(os.path.join(BASE, "cmx591_exec.md")):
        if b[0] == "h1":
            continue
        if b[0] == "p":
            story.append(P(b[1]))
        elif b[0] == "bullet":
            story.append(Paragraph(b[1], bullet, bulletText="\u2022"))

    blocks = []
    for part in ("cmx591_p1.md", "cmx591_p2.md"):
        blocks += parse_md(os.path.join(BASE, part))

    first_h1 = True
    for kind, val in blocks:
        if kind == "h1":
            if first_h1:
                story.append(PageBreak())
                first_h1 = False
            else:
                story.append(PageBreak())
            story.append(P(val, h1))
        elif kind == "h2":
            story.append(P(val, h2))
        elif kind == "p":
            story.append(P(val))
        elif kind == "bullet":
            story.append(Paragraph(val, bullet, bulletText="\u2022"))
        elif kind == "table":
            story.append(Spacer(1, 3))
            story.append(val)
            story.append(P("Table 1. Principal SME adoption estimates cited in Section 6.1. Studies are not directly comparable; definitions, samples and question wording differ.", caption))
    doc.build(story)
    print("built", OUT, os.path.getsize(OUT))

if __name__ == "__main__":
    build()
