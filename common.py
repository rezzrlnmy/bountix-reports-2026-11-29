"""Shared styles and flowable helpers for the smart-city report."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak

BODY_FONT = "Helvetica"

_ss = getSampleStyleSheet()

def _s(name, **kw):
    base = dict(fontName=BODY_FONT, fontSize=9.4, leading=12.6, spaceAfter=5,
                textColor=colors.HexColor("#1a1a1a"))
    base.update(kw)
    return ParagraphStyle(name, **base)

Title = _s("TitleX", fontName="Helvetica-Bold", fontSize=21, leading=25, spaceAfter=4,
           textColor=colors.HexColor("#0f2b46"))
Subtitle = _s("SubtitleX", fontSize=12, leading=15, textColor=colors.HexColor("#33475b"),
              spaceAfter=10)
H1 = _s("H1X", fontName="Helvetica-Bold", fontSize=14.5, leading=18, spaceBefore=12,
        spaceAfter=6, textColor=colors.HexColor("#0f2b46"))
H2 = _s("H2X", fontName="Helvetica-Bold", fontSize=11.2, leading=14, spaceBefore=8,
        spaceAfter=4, textColor=colors.HexColor("#1d4e6b"))
H3 = _s("H3X", fontName="Helvetica-BoldOblique", fontSize=9.8, leading=12.5,
        spaceBefore=6, spaceAfter=3, textColor=colors.HexColor("#33475b"))
Body = _s("BodyX")
Small = _s("SmallX", fontSize=8.2, leading=10.6, textColor=colors.HexColor("#333333"))
Bullet = _s("BulletX", leftIndent=11, bulletIndent=2, spaceAfter=3)
Caption = _s("CaptionX", fontSize=8.2, leading=10.4, textColor=colors.HexColor("#444444"),
             spaceBefore=2, spaceAfter=8)
TableCell = _s("TableCellX", fontSize=7.7, leading=9.6, spaceAfter=0)
TableHead = _s("TableHeadX", fontName="Helvetica-Bold", fontSize=7.8, leading=9.8,
               spaceAfter=0, textColor=colors.white)
ProfileHead = _s("ProfileHeadX", fontName="Helvetica-Bold", fontSize=12.5, leading=15,
                 spaceBefore=0, spaceAfter=2, textColor=colors.HexColor("#0f2b46"))
ProfileMeta = _s("ProfileMetaX", fontSize=8.4, leading=10.8, textColor=colors.HexColor("#444444"),
                 spaceAfter=6)

def P(text, style=Body):
    return Paragraph(text, style)

def B(text):
    return Paragraph(text, Bullet, bulletText="\u2022")

def caption(text):
    return Paragraph(text, Caption)

def data_table(rows, widths, header=True, font=7.7):
    """rows: list of lists of strings (first row = header)."""
    body = []
    for i, r in enumerate(rows):
        if i == 0 and header:
            body.append([Paragraph(c, TableHead) for c in r])
        else:
            body.append([Paragraph(c, TableCell) for c in r])
    t = Table(body, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9fb3c0")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1d4e6b")))
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#eef3f7")))
    t.setStyle(TableStyle(cmds))
    return t

def page_decor(canvas, doc):
    canvas.saveState()
    canvas.setFont(BODY_FONT, 7.5)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawRightString(19.2 * cm, 1.15 * cm, "Page %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#b9c6cf"))
    canvas.setLineWidth(0.5)
    canvas.line(1.8 * cm, 1.5 * cm, 19.2 * cm, 1.5 * cm)
    canvas.restoreState()
