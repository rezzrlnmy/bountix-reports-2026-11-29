"""Build the land-registry research report PDF."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate
import lr_a, cr_b, cr_c, cr_d
from report_lib import NumberedCanvas, on_page

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx83w4qz045akc2pp13ff3qa.pdf"


def main():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        rightMargin=18 * 72 / 25.4, leftMargin=18 * 72 / 25.4,
        topMargin=20 * 72 / 25.4, bottomMargin=18 * 72 / 25.4,
        title="Blockchain-Based Land Registry Adoption Barriers and Enablers in Developing Economies",
        author="Research report",
        subject="Cited review of land-registry pilots and deployments, 2018-2026",
    )
    story = []
    story += lr_a.title_page()
    story += lr_a.executive_summary()
    story += lr_a.introduction()
    story += lr_a.context_section()
    story += lr_a.methodology()
    story += cr_b.themes()
    story += cr_b.case_inventory()
    story += cr_c.cases()
    story += cr_d.synthesis()
    story += cr_d.framework_section()
    story += cr_d.limitations()
    story += cr_d.conclusions()
    story += cr_d.references()
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page, canvasmaker=NumberedCanvas)
    print("built", OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    main()