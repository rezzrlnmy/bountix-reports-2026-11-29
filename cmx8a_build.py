"""Build the Bountix research report PDF."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.platypus import Spacer, PageBreak, NextPageTemplate
from kit import Builder, build_pdf
import cmx8a_front as F
import cmx8a_mid as M
import cmx8a_back as B

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8abufj049lkc2pb345hthp.pdf"

story = []
F.cover(story)
story.append(NextPageTemplate("portrait"))
story.append(PageBreak())

bu = Builder(story)
F.contents(bu)
story.append(PageBreak())
F.exec_summary(bu)
story.append(PageBreak())
F.ch1(bu)
F.ch2(bu)
M.ch3(bu)
M.ch4(bu)
B.ch5(bu)
B.ch6(bu)
B.ch7(bu)
B.ch8(bu)
B.ch9(bu)
B.ch10(bu)
story.append(PageBreak())
B.bibliography(bu)
B.appendix_a(bu)
B.appendix_b(bu)

build_pdf(OUT, story, "The Global Agentic AI Toolset: a cited review for small and mid-sized businesses")
print("wrote", OUT, os.path.getsize(OUT), "bytes")
