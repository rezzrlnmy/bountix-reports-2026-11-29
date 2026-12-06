"""Shared styles, tables and native reportlab figures for the Bountix BCI report."""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, Flowable)
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon

NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#0F6E6E")
AMBER = colors.HexColor("#B4690E")
LIGHT = colors.HexColor("#EEF2F5")
LIGHT2 = colors.HexColor("#DCE4EA")
GREY = colors.HexColor("#5B6770")
RED = colors.HexColor("#A32020")
GREEN = colors.HexColor("#1E6B3A")
PURPLE = colors.HexColor("#5B3B8C")

PAGE_W, PAGE_H = A4
LM = RM = 46
TM = 62
BM = 54
CONTENT_W = PAGE_W - LM - RM  # 503 pt


def base_styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(name="Body2", parent=ss["BodyText"], fontName="Helvetica",
                         fontSize=9.4, leading=13.2, alignment=TA_JUSTIFY, spaceAfter=6,
                         textColor=colors.HexColor("#1B242B")))
    ss.add(ParagraphStyle(name="BodySm", parent=ss["BodyText"], fontName="Helvetica",
                         fontSize=8.6, leading=11.8, alignment=TA_JUSTIFY, spaceAfter=4))
    ss.add(ParagraphStyle(name="H1x", parent=ss["Heading1"], fontName="Helvetica-Bold",
                         fontSize=16, leading=19, textColor=NAVY, spaceBefore=10, spaceAfter=7))
    ss.add(ParagraphStyle(name="H2x", parent=ss["Heading2"], fontName="Helvetica-Bold",
                         fontSize=11.8, leading=14.5, textColor=TEAL, spaceBefore=9, spaceAfter=4))
    ss.add(ParagraphStyle(name="H3x", parent=ss["Heading3"], fontName="Helvetica-Bold",
                         fontSize=9.9, leading=12.5, textColor=NAVY, spaceBefore=6, spaceAfter=3))
    ss.add(ParagraphStyle(name="Cap", parent=ss["BodyText"], fontName="Helvetica-Oblique",
                         fontSize=7.6, leading=9.8, textColor=GREY, spaceBefore=3, spaceAfter=9))
    ss.add(ParagraphStyle(name="Bullet2", parent=ss["Body2"], leftIndent=11, bulletIndent=2,
                         spaceAfter=3.5))
    ss.add(ParagraphStyle(name="Tbl", parent=ss["BodyText"], fontName="Helvetica",
                         fontSize=7.3, leading=9.2, alignment=TA_LEFT, spaceAfter=0))
    ss.add(ParagraphStyle(name="TblH", parent=ss["BodyText"], fontName="Helvetica-Bold",
                         fontSize=7.3, leading=9.2, textColor=colors.white, alignment=TA_LEFT, spaceAfter=0))
    ss.add(ParagraphStyle(name="Cell", parent=ss["BodyText"], fontName="Helvetica",
                         fontSize=7.1, leading=8.9, alignment=TA_LEFT, spaceAfter=0))
    ss.add(ParagraphStyle(name="CellB", parent=ss["BodyText"], fontName="Helvetica-Bold",
                         fontSize=7.1, leading=8.9, alignment=TA_LEFT, spaceAfter=0))
    ss.add(ParagraphStyle(name="Quote", parent=ss["Body2"], fontName="Helvetica-Oblique",
                         fontSize=9.2, leading=12.6, leftIndent=10, rightIndent=10,
                         textColor=colors.HexColor("#33404A"), spaceAfter=6))
    ss.add(ParagraphStyle(name="CoverT", parent=ss["Title"], fontName="Helvetica-Bold",
                         fontSize=25, leading=29, textColor=NAVY, alignment=TA_LEFT, spaceAfter=8))
    ss.add(ParagraphStyle(name="CoverS", parent=ss["Normal"], fontName="Helvetica",
                         fontSize=12.5, leading=16.5, textColor=colors.HexColor("#33404A"),
                         alignment=TA_LEFT, spaceAfter=6))
    ss.add(ParagraphStyle(name="Toc", parent=ss["BodyText"], fontName="Helvetica",
                         fontSize=9.2, leading=14.5, textColor=colors.HexColor("#1B242B")))
    return ss


S = base_styles()


def P(t, st="Body2"):
    return Paragraph(t, S[st] if isinstance(st, str) else st)


def bullets(items, st="Bullet2"):
    return [Paragraph(i, S[st], bulletText="\u2022") for i in items]


def source_note(txt):
    return Paragraph(txt, S["Cap"])


def caption(num, title, src):
    return Paragraph(f"<b>Figure {num}.</b> {title} <i>Source: {src}</i>", S["Cap"])


def table(data, widths, header=True, size=7.1, pad=3.2, repeat=1, zebra=True,
          header_bg=NAVY, align_center_cols=()):
    rows = []
    for r_i, row in enumerate(data):
        out = []
        for c_i, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
            else:
                st = "TblH" if (header and r_i == 0) else "Cell"
                if r_i > 0 and c_i in align_center_cols:
                    st = "Cell"
                out.append(Paragraph(str(cell), S[st]))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=repeat if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B9C4CC")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), header_bg),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]
    if zebra:
        for i in range(1 if header else 0, len(rows)):
            if (i - (1 if header else 0)) % 2 == 1:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


def callout(title, body, bg=LIGHT, border=TEAL, title_color=NAVY):
    inner = [[Paragraph(f"<b>{title}</b>", ParagraphStyle(
        "ct", parent=S["Body2"], fontSize=9.0, leading=11.6, textColor=title_color, spaceAfter=2))],
             [Paragraph(body, S["Body2"])]]
    t = Table(inner, colWidths=[CONTENT_W - 12])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, border),
        ("LINEBEFORE", (0, 0), (0, -1), 3, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


class Fig(Flowable):
    """A flowable that delegates drawing to a canvas function."""

    def __init__(self, drawfn, w, h, key=""):
        Flowable.__init__(self)
        self.drawfn = drawfn
        self.width = w
        self.height = h
        self.key = key

    def wrap(self, aW, aH):
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        self.drawfn(c, self.width, self.height)
        c.restoreState()


# ---------------------------------------------------------------- chart helpers
def _axes(c, x0, y0, x1, y1, xmin, xmax, ymin, ymax, xlabel, ylabel, xticks, yticks,
          title=None, title_size=9.2, grid=True, xlabel_size=7.4, ylabel_size=7.4):
    c.setStrokeColor(colors.HexColor("#8A97A1"))
    c.setLineWidth(0.7)
    c.line(x0, y0, x1, y0)
    c.line(x0, y0, x0, y1)
    if grid:
        c.setStrokeColor(colors.HexColor("#DCE2E7"))
        c.setLineWidth(0.5)
        for yv, lab in yticks:
            yy = y0 + (yv - ymin) / (ymax - ymin) * (y1 - y0)
            c.line(x0, yy, x1, yy)
            c.setFont("Helvetica", 6.8)
            c.setFillColor(GREY)
            c.drawCentredString(x0 - 4, yy - 2.4, lab)
    for xv, lab in xticks:
        xx = x0 + (xv - xmin) / (xmax - xmin) * (x1 - x0)
        c.setFont("Helvetica", 6.8)
        c.setFillColor(GREY)
        c.drawCentredString(xx, y0 - 9, lab)
    c.setFont("Helvetica", xlabel_size)
    c.setFillColor(colors.HexColor("#2B3740"))
    c.drawCentredString((x0 + x1) / 2, y0 - 22, xlabel)
    c.saveState()
    c.translate(x0 - 34, (y0 + y1) / 2)
    c.rotate(90)
    c.drawCentredString(0, 0, ylabel)
    c.restoreState()
    if title:
        c.setFont("Helvetica-Bold", title_size)
        c.setFillColor(NAVY)
        c.drawString(x0, y1 + 12, title)


def _legend(c, x, y, items, size=7.0, dy=9.5):
    for label, color in items:
        c.setFillColor(color)
        c.rect(x, y - 2.6, 7, 7, stroke=0, fill=1)
        c.setFont("Helvetica", size)
        c.setFillColor(colors.HexColor("#2B3740"))
        c.drawString(x + 10, y - 1.6, label)
        y -= dy
    return y


# ---------------------------------------------------------------- Figure 1
def fig1(c, w, h):
    # Two estimates of the consumer / non-invasive BCI market, 2025 and 2027
    x0, y0, x1, y1 = 62, 62, w - 26, h - 62
    _axes(c, x0, y0, x1, y1, 0, 3, 0, 2.2, "USD billion", "Market size (USD bn)",
          [(2025, "2025"), (2027, "2027")], [(0, "0"), (0.5, "0.5"), (1.0, "1.0"),
           (1.5, "1.5"), (2.0, "2.0")],
          title="Non-invasive BCI market: two independent research-house estimates")
    bw, gap = 42, 34
    base = x0 + 78
    groups = [("2025", [1.30, 0.460]), ("2027", [1.87, 0.598])]
    for gi, (yr, vals) in enumerate(groups):
        gx = base + gi * (2 * bw + gap + 10)
        for vi, v in enumerate(vals):
            xx = gx + vi * (bw + 12)
            hh = v / 2.2 * (y1 - y0)
            col = TEAL if vi == 0 else AMBER
            c.setFillColor(col)
            c.setStrokeColor(colors.white)
            c.rect(xx, y0, bw, hh, stroke=1, fill=1)
            c.setFont("Helvetica-Bold", 7.2)
            c.setFillColor(colors.HexColor("#1B242B"))
            c.drawCentredString(xx + bw / 2, y0 + hh + 4, f"${v:,.2f}B")
    _legend(c, base, y1 + 30, [("MarketIntelo (2025)", TEAL), ("Dataintelo (2025)", AMBER)])
    c.setFont("Helvetica", 6.9)
    c.setFillColor(GREY)
    c.drawString(base, y0 - 34, "Bars are 2025 and 2027 values; the pair within each year is one research house.")


# ---------------------------------------------------------------- Figure 2
def fig2(c, w, h):
    x0, y0, x1, y1 = 66, 62, w - 26, h - 62
    _axes(c, x0, y0, x1, y1, 2018, 2029, 0, 2.2, "Year", "Market size (USD bn)",
          [(2019, "2019"), (2021, "2021"), (2023, "2023"), (2025, "2025"), (2027, "2027")],
          [(0, "0"), (0.5, "0.5"), (1.0, "1.0"), (1.5, "1.5"), (2.0, "2.0")],
          title="Reported consumer non-invasive BCI market, 2019-2027")
    prev_x = prev_y = 0
    pts = [(2019, 0.42), (2021, 0.61), (2023, 0.91), (2025, 1.30), (2027, 1.87)]
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.6)
    cx0 = x0 + (pts[0][0] - 2018) / 11 * (x1 - x0)
    cx1 = x0 + (pts[-1][0] - 2018) / 11 * (x1 - x0)
    c.setDash(2, 2)
    c.line(cx0, y0, cx1, y0)
    c.setDash()
    for i, (yr, v) in enumerate(pts):
        xx = x0 + (yr - 2018) / 11 * (x1 - x0)
        yy = y0 + v / 2.2 * (y1 - y0)
        if i:
            c.line(prev_x, prev_y, xx, yy)
        prev_x, prev_y = xx, yy
        c.setFillColor(colors.white)
        c.setStrokeColor(TEAL)
        c.setLineWidth(1.4)
        c.circle(xx, yy, 3.6, stroke=1, fill=1)
        c.setFont("Helvetica", 6.9)
        c.setFillColor(colors.HexColor("#1B242B"))
        c.drawCentredString(xx, yy + 8, f"{v:.2f}")
    c.setFont("Helvetica", 6.9)
    c.setFillColor(GREY)
    c.drawString(x0, y1 + 26, "Values reported only for 2019, 2021, 2023, 2025 and 2027; segments connect reported points.")


# ---------------------------------------------------------------- Figure 3
def fig3(c, w, h):
    x0, y0, x1, y1 = 66, 66, w - 26, h - 66
    _axes(c, x0, y0, x1, y1, 0, 4, 0, 5.6, "Source and period", "Disclosed capital (USD bn)",
          [], [(0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")],
          title="Reported venture capital: broad neurotech vs BCI-specific deals")
    # redraw custom x ticks because _axes got none
    for i, lab in enumerate(["All neurotech\n2024", "All neurotech\n2025", "BCI-specific\n2024", "BCI-specific\nH1 2025"]):
        xx = x0 + (i + 0.5) / 4 * (x1 - x0)
        c.setFont("Helvetica", 6.9)
        c.setFillColor(colors.HexColor("#2B3740"))
        c.drawCentredString(xx, y0 - 26, lab)
    vals = [2.3, 4.8, 0.562, 0.856]
    cols = [TEAL, TEAL, AMBER, AMBER]
    bw = 44
    for i, (v, col) in enumerate(zip(vals, cols)):
        xx = x0 + (i + 0.5) / 4 * (x1 - x0) - bw / 2
        hh = v / 5.6 * (y1 - y0)
        c.setFillColor(col)
        c.rect(xx, y0, bw, hh, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 7.2)
        c.setFillColor(colors.HexColor("#1B242B"))
        c.drawCentredString(xx + bw / 2, y0 + hh + 5, f"${v:.3f}B" if v < 1 else f"${v:.1f}B")
    c.setFont("Helvetica", 6.9)
    c.setFillColor(GREY)
    c.drawString(x0, y1 + 12, "BCI-specific 2024 is a full-year figure; 2025 is the first half only. Scopes are not directly comparable.")
    _legend(c, x0 + 4, y1 + 34, [("All neurotech (FT via New Market Pitch)", TEAL),
                                ("BCI-specific (Neurotech Futures; HSBC via TTP)", AMBER)])


# ---------------------------------------------------------------- Figure 4
def fig4(c, w, h):
    x0, y0, x1, y1 = 214, 78, 400, h - 92
    c.setStrokeColor(colors.HexColor("#8A97A1"))
    c.setLineWidth(0.7)
    c.line(x0, y0, x1, y0)
    c.line(x0, y0, x0, y1)
    c.setFont("Helvetica", 6.8)
    c.setFillColor(GREY)
    c.drawCentredString((x0 + x1) / 2, y0 - 16, "Standardized mean difference (SMD), 95% confidence interval")
    c.saveState()
    c.translate(24, (y0 + y1) / 2)
    c.rotate(90)
    c.drawCentredString(0, 0, "Effect size")
    c.restoreState()
    c.setFont("Helvetica-Bold", 8.4)
    c.setFillColor(NAVY)
    c.drawString(x0, y1 + 26, "ADHD neurofeedback: probably blinded outcomes (Westwood et al., 2025)")
    rows = [("ADHD total symptoms, all RCTs", 0.04, -0.10, 0.18, TEAL),
            ("ADHD total, standard protocols only", 0.21, 0.02, 0.40, TEAL),
            ("Processing speed, neuropsychological", 0.35, 0.01, 0.69, AMBER)]
    lo, hi = -0.15, 0.75
    def xx(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    c.setFont("Helvetica", 7.2)
    for i, (lab, est, l, u, col) in enumerate(rows):
        yy = y1 - 26 - i * 34
        c.setFillColor(colors.HexColor("#2B3740"))
        c.drawString(x0 - 8, yy + 3, lab)
        c.setStrokeColor(col)
        c.setLineWidth(2.2)
        c.line(xx(l), yy, xx(u), yy)
        c.setFillColor(col)
        c.circle(xx(est), yy, 3.4, stroke=0, fill=1)
        c.setFont("Helvetica", 6.9)
        c.drawRightString(x1 + 8, yy + 2.4, f"{est:+.2f} ({l:+.2f} to {u:+.2f})")
    c.setStrokeColor(colors.HexColor("#7A8791"))
    c.setLineWidth(0.8)
    c.line(xx(0), y0 + 4, xx(0), y1 - 6)
    c.setFont("Helvetica", 6.9)
    c.setFillColor(GREY)
    c.drawCentredString(xx(0), y0 - 28, "0 = no difference")


# ---------------------------------------------------------------- Figure 5
def fig5(c, w, h):
    x0, y0, x1, y1 = 70, 66, w - 30, h - 70
    c.setStrokeColor(colors.HexColor("#8A97A1"))
    c.setLineWidth(0.7)
    c.line(x0, y0, x1, y0)
    c.line(x0, y0, x0, y1)
    c.setFont("Helvetica", 7.0)
    c.setFillColor(colors.HexColor("#2B3740"))
    c.drawCentredString((x0 + x1) / 2, y0 - 20, "Likelihood (1 = rare, 5 = almost certain)")
    c.saveState()
    c.translate(26, (y0 + y1) / 2)
    c.rotate(90)
    c.drawCentredString(0, 0, "Impact (1 = minor, 5 = severe)")
    c.restoreState()
    c.setFont("Helvetica-Bold", 8.2)
    c.setFillColor(NAVY)
    c.drawString(x0, y1 + 18, "Ethical risk heat map (R1-R12; full register in Table 5)")
    # grid
    for i in range(1, 5):
        xx = x0 + i / 5 * (x1 - x0)
        yy = y0 + i / 5 * (y1 - y0)
        c.setStrokeColor(colors.HexColor("#D5DCE1"))
        c.setLineWidth(0.5)
        c.line(xx, y0, xx, y1)
        c.line(x0, yy, x1, yy)
    # background bands
    for i in range(5):
        for j in range(5):
            score = (i + 1) * (j + 1)
            col = colors.HexColor("#F6D9D9") if score >= 15 else colors.HexColor("#FBE9CF") if score >= 8 else colors.HexColor("#DDEBDF")
            c.setFillColor(col)
            c.rect(x0 + i / 5 * (x1 - x0), y0 + j / 5 * (y1 - y0),
                   (x1 - x0) / 5, (y1 - y0) / 5, stroke=0, fill=1)
    # redraw grid lines on top
    for i in range(1, 5):
        xx = x0 + i / 5 * (x1 - x0)
        yy = y0 + i / 5 * (y1 - y0)
        c.setStrokeColor(colors.HexColor("#AAB6BE"))
        c.setLineWidth(0.5)
        c.line(xx, y0, xx, y1)
        c.line(x0, yy, x1, yy)
    risks = {"R1": (2, 5), "R2": (4, 4), "R3": (3, 4), "R4": (2, 3), "R5": (4, 3),
             "R6": (3, 3), "R7": (2, 2), "R8": (3, 2), "R9": (4, 2), "R10": (2, 1),
             "R11": (3, 1), "R12": (1, 2)}
    for k, (lx, ly) in risks.items():
        xx = x0 + (lx - 0.5) / 5 * (x1 - x0)
        yy = y0 + (ly - 0.5) / 5 * (y1 - y0)
        c.setFillColor(colors.HexColor("#12263A"))
        c.setStrokeColor(colors.white)
        c.setLineWidth(0.8)
        c.circle(xx, yy, 8.2, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 6.4)
        c.setFillColor(colors.white)
        c.drawCentredString(xx, yy - 2.2, k)
    for i in range(5):
        c.setFont("Helvetica", 6.6)
        c.setFillColor(colors.HexColor("#2B3740"))
        c.drawCentredString(x0 + (i + 0.5) / 5 * (x1 - x0), y0 - 12, str(i + 1))
        c.drawRightString(x0 - 5, y0 + (i + 0.5) / 5 * (y1 - y0) - 2.5, str(i + 1))
    c.setFont("Helvetica", 6.9)
    c.setFillColor(GREY)
    c.drawString(x0, y1 + 30, "Bubble position = likelihood x impact; severity follows the 5x5 scale used in Table 5.")


# ---------------------------------------------------------------- document furniture
def _header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(LIGHT2)
    canv.setLineWidth(0.7)
    canv.line(LM, PAGE_H - 44, PAGE_W - RM, PAGE_H - 44)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(LM, PAGE_H - 38, "Bountix research report | Non-invasive consumer BCI, 2024-2027")
    canv.drawRightString(PAGE_W - RM, PAGE_H - 38, "Order cmxb16yxr00n8o30xrkgc71in")
    canv.line(LM, 42, PAGE_W - RM, 42)
    canv.setFont("Helvetica", 7.2)
    canv.drawString(LM, 32, "Prepared for Bountix. Public sources only; see References and Verification.")
    canv.drawRightString(PAGE_W - RM, 32, f"Page {canv.getPageNumber()}")
    canv.restoreState()


def make_doc(path, title, author):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=LM, rightMargin=RM,
                          topMargin=TM, bottomMargin=BM,
                          title=title, author=author, subject="Consumer BCI adoption and ethics")
    frame = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="main",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=_header_footer)])
    return doc