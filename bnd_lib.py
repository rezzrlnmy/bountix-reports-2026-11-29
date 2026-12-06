# -*- coding: utf-8 -*-
"""Document template, TOC and the two trade-flow diagrams."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, NextPageTemplate, Flowable, KeepTogether,
)
from reportlab.platypus.tableofcontents import TableOfContents

from rpt_base import (S, P, B, src, data_table, HRule, Band,
                     FONT, FONT_B, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2,
                     PALE_AMBER, WHITE)


class Doc(BaseDocTemplate):
    def __init__(self, filename, title, **kw):
        BaseDocTemplate.__init__(
            self, filename, pagesize=letter,
            leftMargin=38 * mm, rightMargin=38 * mm,
            topMargin=30 * mm, bottomMargin=28 * mm,
            title=title, author="Bountix research desk",
            subject="Industry research report", **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="main")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="main", frames=[frame], onPage=self.main_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 190 * mm, letter[0], 190 * mm, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, letter[1] - 193.5 * mm, letter[0], 3.5 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#C9D3DE"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 38 * mm, "BOUNTIX  |  INDUSTRY RESEARCH REPORT")
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 25)
        canv.drawString(44 * mm, letter[1] - 58 * mm, "Green ammonia value chains:")
        canv.drawString(44 * mm, letter[1] - 71 * mm, "production cost trajectories and")
        canv.drawString(44 * mm, letter[1] - 84 * mm, "trade route feasibility for")
        canv.drawString(44 * mm, letter[1] - 97 * mm, "industrial decarbonization")
        canv.setFillColor(colors.HexColor("#E8C9A0"))
        canv.setFont(FONT, 12)
        canv.drawString(44 * mm, letter[1] - 116 * mm, "Levelised cost of ammonia, electrolyser and renewable power costs,")
        canv.drawString(44 * mm, letter[1] - 126 * mm, "storage and shipping options, and ranked export corridors")
        canv.setFillColor(colors.HexColor("#9FB0C2"))
        canv.setFont(FONT, 8.2)
        canv.drawString(44 * mm, letter[1] - 152 * mm, "Order cmxaurhuv00kco30xu7mdbn7h   |   Bounty cmxauqouv00jwo30xp8gwzrli")
        canv.drawString(44 * mm, letter[1] - 160 * mm, "December 2026   |   v1.0   |   Research report   |   Junior level")
        canv.restoreState()

        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 46 * mm, letter[0] - 44 * mm, 46 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.2)
        canv.drawString(44 * mm, 38 * mm,
                        "Prepared for internal decision support. Every figure is attributed in-text and in Annex A;")
        canv.drawString(44 * mm, 32 * mm,
                        "modelled results are labelled estimates. This is not legal, investment or safety advice.")
        canv.drawRightString(letter[0] - 44 * mm, 38 * mm, "Page 1")
        canv.drawRightString(letter[0] - 44 * mm, 32 * mm, "Confidential draft for client review")
        canv.restoreState()

    def main_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 20 * mm, letter[0], 20 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.0)
        canv.drawString(44 * mm, letter[1] - 12.4 * mm,
                        "GREEN AMMONIA  |  VALUE CHAINS AND TRADE ROUTES")
        canv.setFont(FONT, 7.0)
        canv.drawRightString(letter[0] - 44 * mm, letter[1] - 12.4 * mm, "December 2026  |  v1.0")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 32 * mm, letter[0] - 44 * mm, 32 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 6.9)
        canv.drawString(44 * mm, 23 * mm,
                        "Attributed figures; modelled results labelled as estimates. Not investment advice.")
        canv.drawRightString(letter[0] - 44 * mm, 23 * mm, f"Page {doc.page}")
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == "h1" and self.page > 1:
                text = flowable.getPlainText()
                if text.strip() not in ("Contents", "Executive summary"):
                    self.notify("TOCEntry", (0, text, self.page))


class TOC(TableOfContents):
    def __init__(self):
        TableOfContents.__init__(self)
        self.levelStyles = [
            S["toc0"], S["toc1"],
        ]


class ValueChainFlow(Flowable):
    """Two-row value-chain schematic with loss annotations."""
    def __init__(self, width=170 * mm, height=62 * mm):
        Flowable.__init__(self)
        self.width, self.height = width, height

    def wrap(self, aw, ah):
        return (self.width, self.height)

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        c.setStrokeColor(RULE)
        c.setLineWidth(0.5)
        c.line(0, 8 * mm, w, 8 * mm)
        nodes = [
            (0.02, "Renewable power\nwind / solar / hybrid\nUSD 15-35/MWh", 0.20),
            (0.24, "Electrolyser\n50-55 kWh/kg H2\nCAPEX USD 1,900-2,500/kW", 0.20),
            (0.46, "Ammonia synthesis\n0.55-0.75 MWh/t\nUSD 40-120/t", 0.20),
            (0.68, "Liquefaction / loading\n0.4-1.0 MWh/t\nUSD 40-120/t", 0.20),
        ]
        bw, bh = 118, 21
        for x, text, hgt in nodes:
            x0 = x * w - bw / 2
            y = h - 34
            c.setFillColor(LIGHT2)
            c.setStrokeColor(NAVY)
            c.setLineWidth(0.7)
            c.roundRect(x0, y, bw, bh, 2, stroke=1, fill=1)
            c.setFillColor(NAVY)
            c.setFont(FONT_B, 6.3)
            c.drawCentredString(x0 + bw / 2, y + bh - 8, text.split("\n")[0])
            c.setFont(FONT, 5.8)
            c.setFillColor(INK)
            c.drawCentredString(x0 + bw / 2, y + bh - 16, text.split("\n")[1])
            c.drawCentredString(x0 + bw / 2, y + bh - 22, text.split("\n")[2])
            c.drawCentredString(x0 + bw / 2, y + 5, hgt)
        # arrows
        c.setStrokeColor(AMBER)
        c.setLineWidth(1.1)
        for x0 in (0.24, 0.46, 0.68):
            xa = x0 * w - bw / 2 + bw
            xb = (x0 + 0.22) * w - bw / 2
            c.line(xa + 1, y + bh / 2, xb - 1, y + bh / 2)
            c.setFillColor(AMBER)
            c.line(xb - 6, y + bh / 2 + 3, xb - 1, y + bh / 2)
            c.line(xb - 6, y + bh / 2 - 3, xb - 1, y + bh / 2)
        # ocean leg
        c.setStrokeColor(AMBER)
        c.setLineWidth(1.1)
        c.line(0.95 * w, y + bh / 2, 0.95 * w, 18)
        c.setFillColor(AMBER)
        c.line(0.95 * w, 23, 0.95 * w, 18)
        c.line(0.95 * w - 3, 23.5, 0.95 * w, 18)
        c.line(0.95 * w + 3, 23.5, 0.95 * w, 18)
        c.setFont(FONT, 6.2)
        c.setFillColor(MUTED)
        c.drawCentredString(0.95 * w - 2, 12, "shipping, 5-30 days, USD 5-120/t")
        c.drawCentredString(0.95 * w + 2, 12, "to consumer")

        # bottom row: consumer nodes
        consumers = [
            (0.16, "Fertilizer\nurea / ammonium nitrate\n~80% of global NH3"),
            (0.40, "Marine fuel\ndual-fuel engines; 2.17 t NH3\nper t VLSFO energy"),
            (0.64, "Industry\nhydrogen / steel / chemicals\nafter cracking or use"),
        ]
        for x, text in consumers:
            x0 = x * w - 92
            y0 = 14
            c.setFillColor(colors.HexColor("#F6EEE3"))
            c.setStrokeColor(AMBER)
            c.setLineWidth(0.6)
            c.roundRect(x0, y0, 184, 22, 2, stroke=1, fill=1)
            c.setFillColor(INK)
            c.setFont(FONT, 6.2)
            c.drawCentredString(x0 + 92, y0 + 12, text.split("\n")[0])
            c.setFont(FONT, 5.8)
            c.drawCentredString(x0 + 92, y0 + 5, text.split("\n")[1])
        c.setFont(FONT, 6.2)
        c.setFillColor(MUTED)
        c.drawCentredString(w / 2, 4, "Losses modelled: 25-40% conversion loss between renewable electricity and delivered ammonia energy; "
                                     "shipping and cracking losses are additional.")


class RouteFlow(Flowable):
    """Schematic of the four trade corridors examined in the ranking."""
    def __init__(self, width=170 * mm, height=70 * mm):
        Flowable.__init__(self)
        self.width, self.height = width, height

    def wrap(self, aw, ah):
        return (self.width, self.height)

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        c.setStrokeColor(RULE)
        c.setLineWidth(0.5)
        c.line(0, 6 * mm, w, 6 * mm)
        c.setFont(FONT_B, 7.2)
        c.setFillColor(NAVY)
        c.drawString(0, h - 8 * mm, "Production clusters (left) to demand centres (right); labels show route ID and delivered cost")
        c.setFont(FONT, 6.0)
        c.setFillColor(MUTED)

        def box(x, y, text, bg=LIGHT2, col=NAVY, wdt=44, hgt=16):
            c.setFillColor(bg)
            c.setStrokeColor(col)
            c.setLineWidth(0.6)
            c.roundRect(x, y, wdt, hgt, 2, stroke=1, fill=1)
            c.setFillColor(INK)
            c.setFont(FONT, 5.8)
            c.drawCentredString(x + wdt / 2, y + hgt / 2 - 2, text)

        def arrow(x1, y1, x2, y2, label, col=AMBER):
            c.setStrokeColor(col)
            c.setLineWidth(1.0)
            c.line(x1, y1, x2, y2)
            c.setFillColor(col)
            c.line(x2, y2, x2 - 4, y2 + 2.2)
            c.line(x2, y2, x2 - 4, y2 - 2.2)
            c.setFont(FONT, 5.6)
            c.setFillColor(MUTED)
            c.drawCentredString((x1 + x2) / 2, (y1 + y2) / 2 + 2.2, label)

        box(10, h - 30, "Duqm, Oman\nUSD 678/t FOB")
        box(10, h - 58, "Yanbu, KSA\nUSD 728/t FOB")
        box(10, h - 86, "Mejillones, Chile\nUSD 890/t FOB")
        box(10, h - 114, "Dampier, Australia\nUSD 894/t FOB")
        box(w - 120, h - 30, "Singapore\nSE Asian ammonia and fertilizer", AMBER)
        box(w - 120, h - 58, "Rotterdam\nEU fertilizer and fuel", AMBER)
        box(w - 120, h - 86, "Long Beach\nUS Gulf Coast ammonia", AMBER)
        box(w - 120, h - 114, "Tokyo / Japan\nfertilizer and power", AMBER)

        arrow(56, h - 22, w - 120, h - 24, "R04  USD 718/t  (best rank)")
        arrow(56, h - 50, w - 120, h - 60, "R03  USD 750/t")
        arrow(56, h - 78, w - 120, h - 90, "R17  USD 934/t")
        arrow(56, h - 106, w - 120, h - 120, "R14  USD 933/t")
        c.setFont(FONT, 5.8)
        c.setFillColor(MUTED)
        c.drawString(0, 9, "Illustrative topology, not a navigational chart. Costs are modelled FOB plus freight plus 3% "
                           "insurance and brokerage; the ranking is on delivered cost to the demand centre.")


def h1(num, title, sub=None):
    out = [Paragraph(num, S["h1num"]), Paragraph(title, S["h1"]), HRule(), Spacer(1, 4)]
    if sub:
        out += [Paragraph(sub, S["lead"]), Spacer(1, 3)]
    return out


def h2(text):
    return Paragraph(text, S["h2"])


def h3(text):
    return Paragraph(text, S["h3"])


def bullets(items, style="bullet"):
    return B(items, style=style)


def table(header, rows, widths, align=None, font=7.2):
    return data_table(header, rows, widths, align=align, font=font)


def source(text):
    return src(text)


def note(text):
    return Paragraph(f"<b>Note.</b> {text}", S["source"])


def callout(text, width=170 * mm):
    return Band(text, width=width, bg=PALE_AMBER, bar=AMBER, style="body", pad=8)


def kpi_row(items):
    n = len(items)
    colw = 170.0 * mm / n
    value_cells = [Paragraph(v, S["kpi_n"]) for v, _ in items]
    label_cells = [Paragraph(l, S["kpi_l"]) for _, l in items]
    t = Table([value_cells, label_cells], colWidths=[colw] * n)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT2),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t
