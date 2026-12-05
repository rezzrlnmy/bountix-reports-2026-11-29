# -*- coding: utf-8 -*-
"""Build the Bountix report on vertical farming in arid regions."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, PageBreak

from vf_lib import make_cover, on_body
from vf_sec1 import front_matter, executive_summary, scope_method, arid_context
from vf_sec2 import section as energy_section
from vf_sec3 import section as cost_section
from vf_sec4 import section as benchmark_section
from vf_sec5 import section as deployment_section
from vf_sec6 import section as water_section
from vf_sec7 import section as barrier_section
from vf_sec8 import section as scenario_section
from vf_sec9 import recommendations, limitations, conclusion
from vf_refs import refs, appendix

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "bountix_cmxahvumn00cko30xg0c3tjpw.pdf")


def build():
    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=20 * mm, bottomMargin=20 * mm,
        title="Energy economics and scalability barriers of vertical farming systems in arid regions worldwide",
        author="Bountix research report",
        subject="Cited research report: vertical farming, energy economics and water-energy nexus in arid regions",
        creator="reportlab",
    )
    frame = Frame(18 * mm, 20 * mm, 174 * mm, 257 * mm, id="normal",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_body)])

    story = [make_cover(), PageBreak()]
    story += front_matter()
    story += executive_summary()
    story += scope_method()
    story += arid_context()
    story += energy_section()
    story += cost_section()
    story += benchmark_section()
    story += deployment_section()
    story += water_section()
    story += barrier_section()
    story += scenario_section()
    story += recommendations()
    story += limitations()
    story += conclusion()
    story += refs()
    story += appendix()

    doc.build(story)
    print("wrote", OUT)


if __name__ == "__main__":
    build()