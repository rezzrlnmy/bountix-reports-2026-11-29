# -*- coding: utf-8 -*-
"""Shared helpers for the Bountix UBI macroeconomic effects report."""

from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate, PageTemplate, Frame, BaseDocTemplate

from rpt_base import (
    S, P, B, src, data_table, HRule, Band,
    FONT, FONT_B, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2,
    PALE_AMBER, WHITE,
)


def h1(num, title, sub=None):
    out = [Paragraph(num, S["h1num"]), Paragraph(title, S["h1"]), HRule(), Spacer(1, 4)]
    if sub:
        out += [Paragraph(sub, S["lead"]), Spacer(1, 3)]
    return out


def h2(text):
    return Paragraph(text, S["h2"])


def h3(text):
    return Paragraph(text, S["h3"])


def para(text, style="body"):
    return Paragraph(text, S[style])


def bullets(items):
    return [Paragraph(f"<bullet>&bull;</bullet>{t}", S["bullet"]) for t in items]


def callout(text, width=170 * 2.83465, bg=PALE_AMBER, bar=AMBER, style="body"):
    return Band(text, width=width, bg=bg, bar=bar, style=style)


def kpi_strip(items, width=370):
    """items: list of (number, label)."""
    n = len(items)
    col = width / n
    data = [[
        Paragraph(items[i][0], S["kpi_n"]) for i in range(n)
    ], [
        Paragraph(items[i][1], S["kpi_l"]) for i in range(n)
    ]]
    t = Table(data, colWidths=[col] * n, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT2),
        ("BOX", (0, 0), (-1, -1), 0.4, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def table(title, header, rows, widths, note=None, caption=None):
    out = []
    if title:
        out.append(Paragraph(title, S["h3"]))
    out.append(data_table(header, rows, widths))
    if caption:
        out.append(Paragraph(caption, S["caption"]))
    if note:
        out.append(Paragraph(note, S["caption"]))
    return out


def spacer(h=6):
    return Spacer(1, h)


def pagebreak():
    return PageBreak()
