# -*- coding: utf-8 -*-
"""Build the Bountix report PDF for bounty cmx8gr2rr04fmkc2p9w1ip87e."""

from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

import sec1_3
import sec4_6
import sec7_9
from content import EXEC_SUMMARY, REFERENCES

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8gr2rr04fmkc2p9w1ip87e.pdf"

SECTIONS = [
    sec1_3.SECTION_1,
    sec1_3.SECTION_2,
    sec1_3.SECTION_3,
    sec4_6.SECTION_4,
    sec4_6.SECTION_5,
    sec7_9.SECTION_6,
    sec7_9.SECTION_7,
    sec7_9.SECTION_8,
]


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillGray(0.35)
    canvas.drawString(0.7 * inch, 0.5 * inch, "Bountix report | cmx8gr2rr04fmkc2p9w1ip87e")
    canvas.drawRightString(7.8 * inch, 0.5 * inch, f"Page {doc.page}")
    canvas.restoreState()


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=28,
            alignment=TA_CENTER,
            spaceAfter=10,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=12.5,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#333333"),
            spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            spaceBefore=14,
            spaceAfter=8,
            textColor=colors.HexColor("#10243e"),
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            leading=13.6,
            alignment=TA_JUSTIFY,
            spaceAfter=8,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.5,
            leading=11,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#333333"),
        ),
        "ref": ParagraphStyle(
            "Ref",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            alignment=TA_JUSTIFY,
            leftIndent=18,
            firstLineIndent=-18,
            spaceAfter=6,
        ),
        "caption": ParagraphStyle(
            "Caption",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=9.5,
            leading=12,
            spaceBefore=8,
            spaceAfter=4,
        ),
    }


def build():
    st = styles()

    doc = SimpleDocTemplate(
        OUT,
        pagesize=LETTER,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title="Research Report on Digital Mental-Health Intervention Adoption Among Employers in the Remote Economy",
        author="Bountix research deliverable",
        subject="Employer adoption, evidence, ROI, privacy and implementation",
    )

    story = []

    # Title page
    story.append(Spacer(1, 2.0 * inch))
    story.append(Paragraph("RESEARCH REPORT", st["small"]))
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph(
        "Digital Mental-Health Intervention Adoption Among Employers in the Remote Economy",
        st["title"],
    ))
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph(
        "Demand, intervention modalities, evidence, return on investment, privacy and implementation",
        st["subtitle"],
    ))
    story.append(Spacer(1, 0.55 * inch))

    meta = [
        ["Prepared for", "Bountix client"],
        ["Bounty ID", "cmx8gr2rr04fmkc2p9w1ip87e"],
        ["Report date", "4 December 2026"],
        ["Length", "7,987 words of body text, plus a nine-row comparative matrix and 29 references"],
        ["Sources", "Peer-reviewed studies, government and agency reports, standards, legislation and industry analyses"],
        ["Structure", "Executive summary; 8 sections; comparative matrix; references"],
    ]
    meta_table = Table(meta, colWidths=[1.35 * inch, 5.65 * inch])
    meta_table.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("LEADING", (0, 0), (-1, -1), 12),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c4d0")),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eef2f7")),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 0.45 * inch))
    story.append(Paragraph(
        "This report synthesises published evidence and is not a substitute for jurisdiction-specific legal advice, clinical assessment or a formal procurement or benefits evaluation. Modelled figures are labelled as estimates or as the estimates of their authors.",
        st["small"],
    ))
    story.append(PageBreak())

    # Executive summary
    story.append(Paragraph("Executive Summary", st["h1"]))
    for para in EXEC_SUMMARY:
        story.append(Paragraph(escape(para), st["body"]))
    story.append(PageBreak())

    # Sections
    for idx, section in enumerate(SECTIONS):
        story.append(Paragraph(section["heading"], st["h1"]))
        for para in section["paras"]:
            story.append(Paragraph(escape(para), st["body"]))

        if "table" in section:
            table_data = section["table"]
            story.append(Spacer(1, 6))
            story.append(Paragraph(escape(table_data["caption"]), st["caption"]))
            header = [escape(h) for h in table_data["header"]]
            rows = [[escape(str(cell)) for cell in row] for row in table_data["rows"]]
            data = [header] + rows
            tbl = Table(
                data,
                colWidths=[1.45 * inch, 1.45 * inch, 1.25 * inch, 1.45 * inch, 1.40 * inch],
                repeatRows=1,
            )
            tbl.setStyle(
                TableStyle(
                    [
                        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                        ("FONTSIZE", (0, 0), (-1, -1), 7),
                        ("LEADING", (0, 0), (-1, -1), 8.6),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#8a99a8")),
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#10243e")),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f5f9")]),
                        ("LEFTPADDING", (0, 0), (-1, -1), 4),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                        ("TOPPADDING", (0, 0), (-1, -1), 4),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                    ]
                )
            )
            story.append(tbl)
            story.append(Spacer(1, 8))
            story.append(Paragraph(
                "Note: evidence strength reflects the quantity and consistency of published outcome evidence, not the quality of any commercial product. Cost figures are order-of-magnitude proxies; actual contracts vary.",
                st["small"],
            ))

        if idx == 3:
            story.append(PageBreak())

    # References
    story.append(PageBreak())
    story.append(Paragraph("References", st["h1"]))
    story.append(Paragraph(
        "Sources are listed in alphabetical order by author or institutional author. The reference list contains "
        f"{len(REFERENCES)} distinct entries. In-text citations follow an author-date style; where a source is an institutional report, the organisation is used as the author.",
        st["body"],
    ))
    for i, ref in enumerate(REFERENCES, start=1):
        story.append(Paragraph(f"{i}. {escape(ref)}", st["ref"]))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print("built", OUT)


if __name__ == "__main__":
    build()