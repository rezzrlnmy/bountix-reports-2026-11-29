"""Scaffolding for bounty cmxb16n3v00moo30xdqqgyiie (3D-printed construction materials)."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, Flowable, NextPageTemplate,
)

FONT = "DejaVu"
FONT_B = "DejaVu-B"
NAVY = colors.HexColor("#14263B")
AMBER = colors.HexColor("#8A4B08")
INK = colors.HexColor("#1D2733")
MUTED = colors.HexColor("#5B6673")
RULE = colors.HexColor("#C9CED5")
LIGHT = colors.HexColor("#EEF1F4")
LIGHT2 = colors.HexColor("#F7F8F9")
PALE_AMBER = colors.HexColor("#F6EEE3")
PALE_BLUE = colors.HexColor("#E8EDF2")
WHITE = colors.white

pdfmetrics.registerFont(TTFont(FONT, "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont(FONT_B, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily(FONT, normal=FONT, bold=FONT_B, italic=FONT, boldItalic=FONT_B)


def st(name, **kw):
    base = dict(fontName=FONT, fontSize=7.9, leading=10.5, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=4.0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "body": st("body"),
    "lead": st("lead", fontSize=9.6, leading=13.2, textColor=colors.HexColor("#26313D")),
    "h1": st("h1", fontName=FONT_B, fontSize=16, leading=19.5, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=2, spaceAfter=2),
    "h1num": st("h1num", fontName=FONT_B, fontSize=8.4, leading=10, textColor=AMBER,
                alignment=TA_LEFT, spaceBefore=0, spaceAfter=1),
    "h2": st("h2", fontName=FONT_B, fontSize=10.8, leading=13.8, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=9, spaceAfter=3),
    "h3": st("h3", fontName=FONT_B, fontSize=9.4, leading=12, textColor=AMBER,
             alignment=TA_LEFT, spaceBefore=6, spaceAfter=2),
    "bullet": st("bullet", leftIndent=12, bulletIndent=3, spaceAfter=2.8, alignment=TA_LEFT),
    "caption": st("caption", fontSize=7.1, leading=9.2, textColor=MUTED,
                  alignment=TA_LEFT, spaceBefore=2, spaceAfter=8),
    "tcell": st("tcell", fontSize=7.0, leading=8.9, alignment=TA_LEFT, spaceAfter=0),
    "tcellc": st("tcellc", fontSize=7.0, leading=8.9, alignment=TA_CENTER, spaceAfter=0),
    "thead": st("thead", fontName=FONT_B, fontSize=7.0, leading=8.9, textColor=WHITE,
                alignment=TA_LEFT, spaceAfter=0),
    "theadc": st("theadc", fontName=FONT_B, fontSize=7.0, leading=8.9, textColor=WHITE,
                 alignment=TA_CENTER, spaceAfter=0),
    "source": st("source", fontSize=7.4, leading=9.6, textColor=MUTED, alignment=TA_LEFT, spaceAfter=7),
    "kpi_n": st("kpi_n", fontName=FONT_B, fontSize=16, leading=18, textColor=NAVY, alignment=TA_CENTER, spaceAfter=0),
    "kpi_l": st("kpi_l", fontSize=7.2, leading=9.4, textColor=MUTED, alignment=TA_CENTER, spaceAfter=0),
    "toc0": st("toc0", fontName=FONT_B, fontSize=9.4, leading=14, textColor=NAVY,
               alignment=TA_LEFT, spaceAfter=1),
    "toc1": st("toc1", fontSize=8.4, leading=12, textColor=INK, alignment=TA_LEFT,
               leftIndent=14, spaceAfter=0.5),
    "cover": st("cover", fontName=FONT_B, fontSize=27, leading=33, textColor=WHITE,
                alignment=TA_LEFT, spaceAfter=0),
    "coversub": st("coversub", fontSize=11.5, leading=15, textColor=colors.HexColor("#DCE4EB"),
                   alignment=TA_LEFT, spaceAfter=0),
    "covermeta": st("covermeta", fontSize=7.8, leading=11, textColor=colors.HexColor("#9FB0C2"),
                    alignment=TA_LEFT, spaceAfter=0),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


def B(items, style="bullet"):
    return [Paragraph(f"<bullet>&bull;</bullet>{t}", S[style]) for t in items]


def src(text):
    return Paragraph(f"<b>Source.</b> {text}", S["source"])


def data_table(header, rows, widths, align=None, header_bg=NAVY, repeat=1):
    tot = float(sum(widths))
    if tot > 5.45:
        k = 5.45 / tot
        widths = [w * k for w in widths]
    align = align or ["L"] + ["C"] * (len(header) - 1)
    amap = {"L": "left", "C": "center", "R": "right"}
    hdr = [Paragraph(h, S["thead"] if i == 0 else S["theadc"]) for i, h in enumerate(header)]
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            sty = S["tcell"] if align[i] == "L" else S["tcellc"]
            cells.append(Paragraph(str(c), sty))
        body.append(cells)
    t = Table([hdr] + body, colWidths=[w * inch for w in widths], repeatRows=repeat, hAlign="CENTER")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, RULE),
        ("GRID", (0, 0), (-1, -1), 0.25, RULE),
    ]
    for i in range(1, len(body) + 1):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def table_caption(text):
    return Paragraph(f"<b>{text}</b>", S["caption"])


def story_header(title, subtitle=None):
    out = [Spacer(1, 2), Paragraph(title, S["h1"]), HRule(), Spacer(1, 4)]
    if subtitle:
        out.append(Paragraph(subtitle, S["lead"]))
        out.append(Spacer(1, 3))
    return out


class HRule(Flowable):
    def __init__(self, width=100 * mm, thickness=0.9, color=AMBER, space=3):
        Flowable.__init__(self)
        self.width, self.thickness, self.color, self.space = width, thickness, color, space

    def wrap(self, aw, ah):
        return (self.width, self.thickness + self.space * 2)

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.space, self.width, self.space)


class Band(Flowable):
    def __init__(self, text, width=100 * mm, bg=PALE_AMBER, bar=AMBER, style="body", pad=8):
        Flowable.__init__(self)
        self.text, self.width, self.bg, self.bar, self.style, self.pad = text, width, bg, bar, style, pad

    def wrap(self, aw, ah):
        p = Paragraph(self.text, S[self.style])
        w, h = p.wrap(self.width - 2 * self.pad, 1000)
        self._p = p
        return (self.width, h + 2 * self.pad + 3)

    def draw(self):
        self.canv.setFillColor(self.bg)
        self.canv.rect(0, 0, self.width, self.height, stroke=0, fill=1)
        self.canv.setFillColor(self.bar)
        self.canv.rect(0, 0, 2.2, self.height, stroke=0, fill=1)
        self._p.drawOn(self.canv, self.pad, self.pad + 1.5)


def callout(text, width=140 * mm):
    return Band(text, width=width, bg=PALE_AMBER, bar=AMBER, style="body", pad=8)


def note_box(text, width=140 * mm, bg=PALE_BLUE):
    return Band(text, width=width, bg=bg, bar=NAVY, style="body", pad=8)


class Doc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        kw.setdefault("title", "Commercial viability and scalability of 3D-printed construction materials in affordable housing")
        kw.setdefault("author", "Bountix research desk")
        BaseDocTemplate.__init__(self, filename, pagesize=letter,
                                leftMargin=38 * mm, rightMargin=38 * mm,
                                topMargin=30 * mm, bottomMargin=28 * mm, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="main", showBoundary=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="main", frames=[frame], onPage=self.main_page),
        ])

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == "h1" and self.page > 1:
                text = flowable.getPlainText()
                if text.strip() != "Contents":
                    self.notify("TOCEntry", (0, text, self.page))

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 132 * mm, letter[0], 132 * mm, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, letter[1] - 135 * mm, letter[0], 3 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#C9D3DE"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 30 * mm, "BOUNTIX  |  RESEARCH REPORT")
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 25)
        canv.drawString(44 * mm, letter[1] - 48 * mm, "Commercial viability and")
        canv.drawString(44 * mm, letter[1] - 60 * mm, "scalability challenges of")
        canv.drawString(44 * mm, letter[1] - 72 * mm, "3D-printed construction")
        canv.drawString(44 * mm, letter[1] - 84 * mm, "materials in affordable housing")
        canv.setFillColor(colors.HexColor("#E8C9A0"))
        canv.setFont(FONT, 12)
        canv.drawString(44 * mm, letter[1] - 98 * mm, "Cost structures, material performance, regulation and")
        canv.drawString(44 * mm, letter[1] - 108 * mm, "market readiness across global housing initiatives")
        canv.setFillColor(colors.HexColor("#9FB0C2"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 124 * mm, "Order cmxb16yyh00nao30xgq3xs2nk   |   Bounty cmxb16n3v00moo30xdqqgyiie")
        canv.drawString(44 * mm, letter[1] - 131 * mm, "December 2026   |   v1.0   |   Research report")
        canv.restoreState()

        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 42 * mm, letter[0] - 44 * mm, 42 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.6)
        canv.drawString(44 * mm, 40 * mm, "Prepared for internal decision support. Every figure is attributed in-text and in")
        canv.drawString(44 * mm, 35 * mm, "Annex A. Estimates are labelled. This is not legal advice or an investment")
        canv.drawString(44 * mm, 30 * mm, "recommendation. Vendor and developer costs are claims until verified.")
        canv.drawRightString(letter[0] - 44 * mm, 35 * mm, "Page 1")
        canv.drawRightString(letter[0] - 44 * mm, 30 * mm, "Confidential draft")
        canv.restoreState()

    def main_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 20 * mm, letter[0], 20 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.2)
        canv.drawString(44 * mm, letter[1] - 12.6 * mm, "3D-PRINTED CONSTRUCTION  |  AFFORDABLE HOUSING MARKET VIABILITY")
        canv.setFont(FONT, 7.2)
        canv.drawRightString(letter[0] - 44 * mm, letter[1] - 12.6 * mm, "December 2026  |  v1.0")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 32 * mm, letter[0] - 44 * mm, 32 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.0)
        canv.drawString(44 * mm, 24 * mm, "Attributed figures; estimates labelled. Not legal advice.")
        canv.drawRightString(letter[0] - 44 * mm, 24 * mm, f"Page {doc.page}")
        canv.restoreState()