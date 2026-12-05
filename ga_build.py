# -*- coding: utf-8 -*-
"""Assemble the creative-agency AI research report (Bountix cmx5ffogf02rlkc2p4kqaremc)."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph

import ga_part1, ga_part2, ga_part3
from rpt_lib import NAVY, ACCENT, GREY, RULE, LM, RM, TM, BM, PW, PH, CW, S

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx5ffogf02rlkc2p4kqaremc.pdf"
TOC_JSON = os.path.join(os.path.dirname(OUT), "ga_toc_pages.json")
TITLE = "Generative AI in Creative Agencies: Adoption, Talent Shifts and the Augmented / Replaced Role Boundary"


def density():
    S["body"].fontSize = 8.3
    S["body"].leading = 11.2
    S["body"].spaceAfter = 4.5
    S["small"].fontSize = 7.3
    S["small"].leading = 9.7
    S["caption"].fontSize = 7.3
    S["caption"].leading = 9.4
    S["h1"].fontSize = 16.0
    S["h1"].leading = 19.0
    S["h2"].fontSize = 11.8
    S["h2"].leading = 14.0
    S["h3"].fontSize = 10.6
    S["h3"].leading = 13.5
    S["callout"].fontSize = 9.0
    S["callout"].leading = 12.4


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename):
        BaseDocTemplate.__init__(
            self, filename, pagesize=A4,
            leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
            title=TITLE, author="Research desk",
            subject="Research report on generative AI adoption in creative agencies, 2022-2026",
            creator="ReportLab")
        ML = 17 * mm
        MT = 22 * mm
        MB = 18 * mm
        CW2 = PW - 2 * ML
        frame = Frame(ML, MB, CW2, PH - MT - MB, id="normal", leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="body", frames=[frame], onPage=self.body_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, 0, PW, 6 * mm, stroke=0, fill=1)
        canv.setFillColor(ACCENT)
        canv.rect(0, 6 * mm, PW, 1.6 * mm, stroke=0, fill=1)
        canv.restoreState()

    def body_page(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(ML, PH - 15 * mm, PW - ML, PH - 15 * mm)
        canv.setFont("Helvetica", 7.4)
        canv.setFillColor(GREY)
        canv.drawString(ML, PH - 12.2 * mm, "Generative AI in Creative Agencies  |  Adoption, Talent and the Role Boundary")
        canv.drawRightString(PW - ML, PH - 12.2 * mm, "2022-2026 evidence review")
        canv.line(ML, 14 * mm, PW - ML, 14 * mm)
        canv.setFont("Helvetica", 7.4)
        canv.drawString(ML, 10 * mm, "Bountix order cmx5fgvrv02sjkc2p0y0j33qx  |  5 December 2026")
        canv.drawRightString(PW - ML, 10 * mm, "Page %d" % doc.page)
        canv.restoreState()


def build(pages):
    ga_part1.TOC_PAGES = pages
    story = list(ga_part1.part1()) + list(ga_part2.part2()) + list(ga_part3.part3())
    doc = ReportDoc(OUT)
    doc.build(story)
    return OUT


def find_pages(path, titles):
    """Locate H1 headings (16.5pt+) by page, ignoring the contents page."""
    from pypdf import PdfReader
    found = {}
    r = PdfReader(path)
    for i, pg in enumerate(r.pages, 1):
        if i <= 2:
            continue
        big = []

        def visitor(text, cm, tm, font_dict, font_size):
            if font_size and font_size > 14:
                big.append(text)

        pg.extract_text(visitor_text=visitor)
        hay = re.sub(r"\s+", "", "".join(big))
        for title in titles:
            if title in found:
                continue
            key = re.sub(r"\s+", "", title)
            if key and key in hay:
                found[title] = i
    return found


def main():
    density()
    if os.path.exists(TOC_JSON):
        os.remove(TOC_JSON)
    build({})
    for _ in range(3):
        pages = find_pages(OUT, ga_part1.SECTIONS)
        if pages == getattr(main, "_last", None):
            break
        main._last = pages
        build(pages)
    print("pages found:", pages)
    print("built", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()