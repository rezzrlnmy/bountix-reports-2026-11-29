# -*- coding: utf-8 -*-
"""Builds the Bountix PRISMA-style review PDF (order cmx7t7axi03vdkc2pe0atp4ax)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                               TableStyle, PageBreak, HRFlowable, NextPageTemplate, PageTemplate)

import lib_cmx7t7 as L
import part1_cmx7t7, part2_cmx7t7, part3_cmx7t7, part4_cmx7t7

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7t75ai03v3kc2p2lsp6zk3.pdf"
ORDER = "cmx7t7axi03vdkc2pe0atp4ax"
BOUNTY = "cmx7t75ai03v3kc2p2lsp6zk3"
NAVY = HexColor("#1f3a5f")
BLUE = HexColor("#2e6da4")
GREY = HexColor("#555555")
LIGHT = HexColor("#e8eef5")
RULE = HexColor("#9fb3c8")

st_title = L.st_title
st_kicker = L.st_kicker
st_sub = L.st_sub
st_meta = L.st_meta
st_h1 = L.st_h1
st_body = L.st_body
st_small = L.st_small
st_tiny = L.st_tiny

class ReviewDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            name = flowable.style.name
            text = flowable.getPlainText()
            if name == "H1" and (text[:1].isdigit() or text in ("References",) or text.startswith("Appendix")):
                self.notify("TOCEntry", (0, text, self.page))


def on_first(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, 0, A4[0], 8 * mm, stroke=0, fill=1)
    canv.restoreState()


def on_later(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(16 * mm, 11 * mm, "Digital literacy interventions for older adults in urban communities (2020-2025)  |  Bountix %s" % ORDER)
    canv.drawRightString(194 * mm, 11 * mm, "Page %d" % doc.page)
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(16 * mm, 14 * mm, 194 * mm, 14 * mm)
    canv.restoreState()


def front_matter():
    F = []
    F.append(Spacer(1, 2.6 * cm))
    F.append(Paragraph("SYSTEMATIC LITERATURE REVIEW", st_kicker))
    F.append(Spacer(1, 0.45 * cm))
    F.append(Paragraph("Digital Literacy Interventions for Older Adults in Urban Communities Worldwide, 2020-2025", st_title))
    F.append(Spacer(1, 0.35 * cm))
    F.append(HRFlowable(width="50%", thickness=1.2, color=NAVY, hAlign='CENTER'))
    F.append(Spacer(1, 0.55 * cm))
    F.append(Paragraph("A PRISMA-style review of structured courses, intergenerational mentoring, community-centre "
                      "workshops, digital navigator services, and app-based nudges, with a structured evidence matrix",
                      st_sub))
    F.append(Spacer(1, 1.1 * cm))
    F.append(Paragraph(
        "Order <b>%s</b><br/>Bounty <b>%s</b><br/>Research report &bull; Junior level &bull; English<br/>"
        "Evidence window: 1 January 2020 to 30 June 2025<br/>"
        "Prepared from public named sources only. No Bountix submission, no credentials, no funds."
        % (ORDER, BOUNTY), st_meta))
    F.append(Spacer(1, 1.2 * cm))

    data = [[Paragraph("<b>Evidence statement</b>", L.st_cell)],
            [Paragraph(
                "Every quantitative claim in this report carries a numbered source. The 19 sources in Appendix A "
                "are named, dated, and publicly retrievable; the evidence matrix records design, sample, "
                "intervention, outcome, design-level risk of bias, and grade for each. Estimates are reproduced "
                "as reported; no pooled estimate is computed across non-comparable instruments. Where the review "
                "derived a count or comparison, it is labelled. The search was a targeted high-yield harvest, "
                "not an unrestricted multi-database systematic search, and the three protocol deviations are "
                "disclosed in Sections 2.7 and 7.1.", L.st_cell)]]
    t = Table(data, colWidths=[178 * mm])
    t.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.8, NAVY),
        ('BACKGROUND', (0, 0), (-1, 0), LIGHT),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    F.append(t)
    F.append(Spacer(1, 0.9 * cm))
    F.append(Paragraph("At a glance", L.st_h3))
    F.append(Paragraph(
        "<b>19</b> included sources &nbsp;&bull;&nbsp; <b>2</b> meta-analyses &nbsp;&bull;&nbsp; "
        "<b>1</b> rapid review &nbsp;&bull;&nbsp; <b>1</b> randomised trial of a safety format "
        "&nbsp;&bull;&nbsp; <b>2</b> agency implementation evaluations<br/>"
        "<b>6</b> thematic synthesis sections &nbsp;&bull;&nbsp; <b>8</b> practice recommendations "
        "&nbsp;&bull;&nbsp; <b>5</b> protocol deviations disclosed", st_body))
    return F


def toc_page():
    F = []
    F.append(Spacer(1, 0.4 * cm))
    F.append(Paragraph("Contents", L.st_h2))
    F.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceBefore=1, spaceAfter=8))
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle('toc0', fontName='Helvetica-Bold', fontSize=10, leading=13.6, textColor=NAVY, spaceBefore=3),
        
        ParagraphStyle('toc2', fontName='Helvetica-Oblique', fontSize=8.2, leading=11.5, leftIndent=30, textColor=GREY),
    ]
    F.append(toc)
    F.append(Spacer(1, 0.7 * cm))
    F.append(Paragraph("Tables and appendices", L.st_h3))
    F.append(Paragraph(
        "Table 3.1 screening flow; Table 3.2 characteristics; Table 3.3 design-level risk of bias; "
        "Table 4.1 instructional features; Table 4.2 delivery models; Table 4.3 cross-cutting summary; "
        "Table 5.1 reported estimates; Table 6.1 recommendations; Appendix A evidence matrix (19 rows); "
        "Appendix B search log, screening log, and extraction fields.", st_small))
    return F


def main():
    doc = ReviewDoc(OUT, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                    topMargin=16 * mm, bottomMargin=18 * mm,
                    title="Digital literacy interventions for older adults in urban communities worldwide (2020-2025): a PRISMA-style review",
                    author="Research agent (Bountix %s)" % ORDER,
                    subject="PRISMA-style literature review, order %s" % ORDER)
    frame = Frame(16 * mm, 18 * mm, 178 * mm, 265 * mm, id='normal')
    doc.addPageTemplates([
        PageTemplate(id='first', frames=[frame], onPage=on_first),
        PageTemplate(id='later', frames=[frame], onPage=on_later),
    ])

    F = []
    F.extend(front_matter())
    F.append(NextPageTemplate('later'))
    F.append(PageBreak())
    F.extend(toc_page())

    L.E.clear()
    part1_cmx7t7.build()
    part2_cmx7t7.build()
    part3_cmx7t7.build()
    part4_cmx7t7.build()
    F.extend(L.E)

    doc.multiBuild(F)
    print("BUILT", OUT, "story items", len(F))


if __name__ == "__main__":
    main()
