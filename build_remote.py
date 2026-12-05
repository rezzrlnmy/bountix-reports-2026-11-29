# -*- coding: utf-8 -*-
"""Build the remote-work research report PDF (bounty cmx8867gj047fkc2p7xcoei2r)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, NextPageTemplate, Table,
    TableStyle,
)

import build_lib as L
from build_lib import NAVY, TEAL, RULE, PAGE_W, PAGE_H, LM, RM, TM, BM, S, P, Rule

import content_front as F
import content_mid1 as M1
import content_mid2 as M2
import content_mid3 as M3
import content_mid4 as M4
import content_late as LA
import content_end as E

OUT = L.OUT


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(LM, PAGE_H - TM + 9 * mm, PAGE_W - RM, PAGE_H - TM + 9 * mm)
    canvas.setFont("Helvetica", 7.0)
    canvas.setFillColor(colors.HexColor("#5b6770"))
    canvas.drawString(LM, PAGE_H - TM + 11.5 * mm,
                     "Remote-Work Adoption Patterns and Productivity Outcomes  |  Research report")
    canvas.drawRightString(PAGE_W - RM, PAGE_H - TM + 11.5 * mm, "4 December 2026")
    canvas.setStrokeColor(RULE)
    canvas.line(LM, BM - 7 * mm, PAGE_W - RM, BM - 7 * mm)
    canvas.setFont("Helvetica", 7.0)
    canvas.drawString(LM, BM - 11 * mm, "Bountix order cmx8867gj047fkc2p7xcoei2r")
    canvas.drawRightString(PAGE_W - RM, BM - 11 * mm, "Page %d" % doc.page)
    canvas.restoreState()


def on_cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H - 24 * mm, PAGE_W, 24 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.drawString(LM, PAGE_H - 15 * mm, "BOUNTIX RESEARCH SERIES")
    canvas.setFont("Helvetica", 8.5)
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 15 * mm, "Research report  |  2026")
    canvas.setStrokeColor(TEAL)
    canvas.setLineWidth(2)
    canvas.line(0, PAGE_H - 24 * mm, PAGE_W, PAGE_H - 24 * mm)
    canvas.restoreState()


class Doc(BaseDocTemplate):
    def __init__(self, *a, **kw):
        BaseDocTemplate.__init__(self, *a, **kw)
        self.h1_entries = []

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            text = flowable.getPlainText()
            if style == "h1" and text != "Contents":
                self.h1_entries.append((text, self.page))


TOC_ROWS = [
    "1. Introduction", "2. Method and evidence base", "3. Adoption patterns",
    "4. Productivity: what the evidence shows", "5. Findings matrix: region by work arrangement",
    "6. Satisfaction, engagement and wellbeing", "7. Operational cost and the economics of space",
    "8. Small and mid-market firms and voluntary remote-first models",
    "9. Methodological limitations and contradictions", "10. Conditional synthesis",
    "11. Conclusions and recommendations",
    "12. Scope notes, limits of this review and future research",
]


def toc_flowable(entries):
    rows = [[P("Section", S("th", fontName="Helvetica-Bold", fontSize=8.4, leading=11,
                           textColor=colors.white)),
             P("Page", S("th2", fontName="Helvetica-Bold", fontSize=8.4, leading=11,
                         textColor=colors.white, alignment=2))]]
    norm = {(str(k)).strip(): v for k, v in (entries or {}).items()}

    def page_for(name):
        key = name.strip()
        if key in norm:
            return norm[key]
        for k, v in norm.items():
            if k.startswith(key[:12]) or key.startswith(k[:12]):
                return v
        return ""

    for name in TOC_ROWS:
        rows.append([P(name, S("tc", fontSize=9.0, leading=14.2, textColor=colors.HexColor("#1b1b1b"))),
                     P(str(page_for(name)), S("tp", fontSize=9.0, leading=14.2, alignment=2))])
    t = Table(rows, colWidths=[150 * mm, 25 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef2f4")]),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def compact_page_breaks(story):
    """Keep the first three page breaks (title, contents, executive summary) plus
    the one immediately before the References heading."""
    kept, pb_count, n = [], 0, len(story)
    for i, f in enumerate(story):
        if f.__class__.__name__ == "PageBreak":
            pb_count += 1
            nxt = next((x for x in story[i + 1:] if x.__class__.__name__ != "Spacer"), None)
            is_refs = nxt is not None and nxt.__class__.__name__ == "Paragraph" and nxt.getPlainText().startswith("References")
            if not (pb_count <= 3 or is_refs):
                continue
        kept.append(f)
    return kept


def build_story(entries):
    story = []
    story += F.title_page()
    story.append(NextPageTemplate("body"))
    story.append(P("Contents", S("h1x", fontName="Helvetica-Bold", fontSize=14.5, leading=17.5,
                                textColor=NAVY, spaceBefore=2, spaceAfter=7, keepWithNext=1)))
    story.append(Rule(175 * mm, color=TEAL, thickness=1.2, space=4))
    story.append(Spacer(1, 4 * mm))
    story.append(toc_flowable(entries))
    story.append(Spacer(1, 10 * mm))
    story.append(P("Tables and figures", S("h2x", fontName="Helvetica-Bold", fontSize=10.8,
                                          leading=13.4, textColor=TEAL, spaceBefore=8, spaceAfter=3,
                                          keepWithNext=1)))
    story.append(P("Eight original tables and three original figures are included. Tables 1-8 are "
                   "summarisations of published data and are accompanied by source lines identifying "
                   "the underlying study, agency or survey. Figures 1-3 are drawn by the author from "
                   "the same published values and are original visualisations; they add no data beyond "
                   "those values.", L.small))
    story.append(Spacer(1, 6 * mm))
    story.append(P("How to read this report", S("h2y", fontName="Helvetica-Bold", fontSize=10.8,
                                              leading=13.4, textColor=TEAL, spaceBefore=8, spaceAfter=3,
                                              keepWithNext=1)))
    story.append(P("Section 3 documents adoption intensity by region. Section 4 separates the four "
                   "distinct outcomes that are routinely conflated in public debate: individual output "
                   "per hour, firm-level productivity, innovation quality, and long-run human capital. "
                   "Section 5 presents the required findings matrix, which classifies each region-by-model "
                   "cell as increased, unchanged, decreased or conditional, and states the confidence level "
                   "behind each classification. Section 9 sets out the methodological limits that constrain "
                   "any causal reading of the evidence, including the contradiction between short-run "
                   "output measures and long-run learning effects.", L.body))
    story.append(PageBreak())
    story += F.executive_summary()
    story += F.section1()
    story += M1.section2()
    story += M1.section3()
    story += M2.section4()
    story += M3.section5()
    story += M3.section6()
    story += M4.section7()
    story += M4.section8()
    story += LA.section9()
    story += LA.section10()
    story += E.section11()
    story += E.section12()
    story += E.references_section()
    story += E.appendix()
    return compact_page_breaks(story)


def new_doc():
    doc = Doc(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
              title="Remote-Work Adoption Patterns and Productivity Outcomes Among Knowledge-Worker Companies",
              author="Research report",
              subject="Literature review and data synthesis, 2020-2026")
    frame = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="normal",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=on_cover),
        PageTemplate(id="body", frames=[frame], onPage=on_page),
    ])
    return doc


def build():
    entries = None
    for _ in range(6):
        doc = new_doc()
        doc.multiBuild(build_story(entries))
        got = {t.strip(): p for t, p in doc.h1_entries}
        if got == entries:
            entries = got
            doc = new_doc()
            doc.multiBuild(build_story(entries))
            break
        entries = got
    return OUT


if __name__ == "__main__":
    p = build()
    print("built", p, os.path.getsize(p))