from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                               PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4jbh88022skc2pcr7l1ss0.pdf"

ss = getSampleStyleSheet()
styles = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=22, leading=26, spaceAfter=6),
    "subtitle": ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica", fontSize=11.5, leading=15, textColor=colors.HexColor("#333333"), spaceAfter=12),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15, leading=18, spaceBefore=14, spaceAfter=6),
    "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=15, spaceBefore=10, spaceAfter=4),
    "h3": ParagraphStyle("h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=3),
    "body": ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6, leading=13.2, spaceAfter=5, alignment=4),
    "bullet": ParagraphStyle("bullet", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6, leading=13, leftIndent=12, bulletIndent=4, spaceAfter=3),
    "small": ParagraphStyle("small", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.2, leading=10.8, textColor=colors.HexColor("#222222")),
    "caption": ParagraphStyle("caption", parent=ss["BodyText"], fontName="Helvetica-Oblique", fontSize=8.4, leading=11, spaceBefore=3, spaceAfter=8),
    "cell": ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.4, leading=9.2),
    "cellb": ParagraphStyle("cellb", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=7.4, leading=9.2),
    "ref": ParagraphStyle("ref", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.6, leading=11.2, leftIndent=14, firstLineIndent=-14, spaceAfter=4),
}

def P(t, s="body"):
    return Paragraph(t, styles[s])

def B(items):
    return [Paragraph(t, styles["bullet"], bulletText="\u2022") for t in items]

def table(caption, header, rows, widths):
    data = [[Paragraph(h, styles["cellb"]) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), styles["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE6F1")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#888888")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return [P(caption, "caption"), t, Spacer(1, 4)]

def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(18 * mm, 12 * mm, "Satellite Internet and Remote Community Economic Development | Research report")
    canv.drawRightString(192 * mm, 12 * mm, "Page %d" % doc.page)
    canv.restoreState()

def build(blocks):
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                           topMargin=16 * mm, bottomMargin=18 * mm,
                           title="Satellite Internet Expansion and Remote Community Economic Development",
                           author="Research report")
    story = []
    for kind, payload in blocks:
        if kind == "h1":
            story.append(P(payload, "h1"))
        elif kind == "title":
            story.append(P(payload, "title"))
        elif kind == "subtitle":
            story.append(P(payload, "subtitle"))
        elif kind == "h2":
            story.append(P(payload, "h2"))
        elif kind == "h3":
            story.append(P(payload, "h3"))
        elif kind == "p":
            story.append(P(payload))
        elif kind == "b":
            story.extend(B(payload))
        elif kind == "note":
            story.append(P(payload, "small"))
        elif kind == "table":
            story.extend(table(payload["caption"], payload["header"], payload["rows"], payload["widths"]))
        elif kind == "pb":
            story.append(PageBreak())
        elif kind == "spacer":
            story.append(Spacer(1, payload))
        elif kind == "ref":
            story.append(P(payload, "ref"))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
