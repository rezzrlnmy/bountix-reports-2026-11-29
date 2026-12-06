"""Build scaffolding for bounty cmxb16s9h00mwo30x8jlxx50r.

Reuses the shared house styles/scaffold in rpt_base.py (read-only) and
overrides the masthead for this order.
"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle
from rpt_base import (FONT, FONT_B, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2,
                     PALE_AMBER, WHITE, S, P, B, src, data_table, HRule, Band, ReportDoc)


class Doc(ReportDoc):
    def __init__(self, filename, **kw):
        kw.setdefault("title", "Economic incentives and liability frameworks for private-sector space-debris removal")
        kw.setdefault("author", "Bountix research desk")
        super().__init__(filename, **kw)

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 150 * mm, letter[0], 150 * mm, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, letter[1] - 153.5 * mm, letter[0], 3.5 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#C9D3DE"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 42 * mm, "BOUNTIX  |  RESEARCH REPORT")
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 25)
        canv.drawString(44 * mm, letter[1] - 58 * mm, "Economic incentives and liability")
        canv.drawString(44 * mm, letter[1] - 68 * mm, "frameworks for private-sector")
        canv.drawString(44 * mm, letter[1] - 78 * mm, "space-debris removal")
        canv.setFillColor(colors.HexColor("#E8C9A0"))
        canv.setFont(FONT, 11.5)
        canv.drawString(44 * mm, letter[1] - 92 * mm, "Legal architecture, insurance markets and public procurement")
        canv.drawString(44 * mm, letter[1] - 102 * mm, "for active debris removal worldwide")
        canv.setFillColor(colors.HexColor("#9FB0C2"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 128 * mm, "Order cmxb16yx000n6o30xx793y39c   |   Bounty cmxb16s9h00mwo30x8jlxx50r")
        canv.drawString(44 * mm, letter[1] - 136 * mm, "December 2026   |   v1.0   |   Research report")
        canv.restoreState()

        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 40 * mm, letter[0] - 44 * mm, 40 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.4)
        canv.drawString(44 * mm, 32 * mm, "Prepared for internal decision support. Every figure is attributed in-text and in Annex A;")
        canv.drawString(44 * mm, 27 * mm, "estimates are labelled. This is not legal advice or an investment recommendation.")
        canv.drawRightString(letter[0] - 44 * mm, 32 * mm, "Page 1")
        canv.drawRightString(letter[0] - 44 * mm, 27 * mm, "Confidential draft for client review")
        canv.restoreState()

    def main_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 20 * mm, letter[0], 20 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.2)
        canv.drawString(44 * mm, letter[1] - 12.6 * mm, "SPACE DEBRIS REMOVAL  |  ECONOMIC INCENTIVES AND LIABILITY")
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


def story_header(title, subtitle=None):
    out = [Spacer(1, 2), Paragraph(title, S["h1"]), HRule(), Spacer(1, 4)]
    if subtitle:
        out.append(Paragraph(subtitle, S["lead"]))
        out.append(Spacer(1, 3))
    return out


def table_caption(text):
    return Paragraph(f"<b>{text}</b>", S["caption"])


def callout(text, width=140 * mm):
    return Band(text, width=width, bg=PALE_AMBER, bar=AMBER, style="body", pad=8)