# -*- coding: utf-8 -*-
"""Build the Bountix research report PDF."""

import os
import sys

from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    NextPageTemplate, PageBreak, Spacer, Paragraph, Table, TableStyle, KeepTogether,
)

import report_part1 as p1
import report_part2 as p2
import report_part3 as p3
import report_part4 as p4
from rpt_lib import (
    ReportDoc, OUT_PDF, S, CW, NAVY, ACCENT, TEAL, LIGHT, LIGHT2, GREY, RULE,
)

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)


def cover():
    out = []
    out.append(Spacer(1, 52 * mm))
    out.append(Paragraph("RESEARCH REPORT", ParagraphStyle(
        "kick", parent=S["body"], fontName="Helvetica-Bold", fontSize=9, leading=12,
        textColor=ACCENT, spaceAfter=10)))
    out.append(Paragraph(
        "Skill Demand Shifts From Generative AI Assistants Among Junior Software Developers Worldwide",
        S["title"]))
    out.append(Spacer(1, 6))
    out.append(Paragraph(
        "Job-market, employer and curriculum evidence across North America, Europe, Latin America and Oceania, 2022-2026",
        S["subtitle"]))
    from reportlab.platypus import HRFlowable
    out.append(HRFlowable(width="100%", thickness=2, color=ACCENT, spaceBefore=4, spaceAfter=14))
    out.append(Paragraph(
        "A cited synthesis of 17 sources, with an original skills-demand heatmap, an original skills-evolution "
        "timeline, an employer hiring-intention synthesis and career-pathway recommendations for early-career engineers.",
        ParagraphStyle("coverbody", parent=S["body"], fontSize=11, leading=16, textColor=colors.HexColor("#2B3445"))))
    out.append(Spacer(1, 10))
    meta = [
        ["Prepared for", "Bountix order cmx4yblp902gdkc2pwj87gkpk"],
        ["Bounty", "cmx4yasei02frkc2pvhrr1f8l"],
        ["Scope", "2022-2026; North America, Europe, Latin America, Oceania"],
        ["Population", "Junior and early-career software developers"],
        ["Sources", "17, spanning academic work, official statistics, industry surveys and job-market intelligence"],
        ["Status", "Final research report; December 2026"],
    ]
    t = Table(meta, colWidths=[42 * mm, CW - 42 * mm])
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("LEADING", (0, 0), (-1, -1), 12.5),
        ("TEXTCOLOR", (0, 0), (0, -1), NAVY),
        ("TEXTCOLOR", (1, 0), (1, -1), colors.HexColor("#2B3445")),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    out.append(t)
    out.append(Spacer(1, 12))
    out.append(Paragraph(
        "This report is a research document. It is not legal, financial, visa or career advice. Estimates are "
        "attributed to their sources; author-assigned indices are labelled as such.",
        ParagraphStyle("disc", parent=S["small"], fontSize=8, leading=11)))
    return out


def main():
    story = []
    story += cover()
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())
    story += p1.front_matter()
    story += p1.exec_summary()

    def flow(seq, first=False):
        out = []
        for i, f in enumerate(seq):
            if isinstance(f, PageBreak) and not (first and i == 0):
                continue
            out.append(f)
        if not first:
            out.insert(0, Spacer(1, 16))
        return out

    story += flow(p2.na_section(), False)
    for fn in (p2.europe_section, p2.latam_section, p2.oceania_section, p2.synthesis_section,
               p3.heatmap_section, p3.timeline_section, p3.hiring_section, p3.curriculum_section,
               p4.careers_section, p4.limitations_section, p4.references_section, p4.appendix_section):
        story += flow(fn())

    doc = ReportDoc(OUT_PDF)
    doc.multiBuild(story)
    print("built", OUT_PDF, os.path.getsize(OUT_PDF))


if __name__ == "__main__":
    main()