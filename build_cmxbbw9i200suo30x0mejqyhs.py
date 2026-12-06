"""Build the Bountix modular-furniture feasibility PDF."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rpt_base import ReportDoc
import rpt_front
import rpt_s1
import rpt_s2
import rpt_s3
import rpt_s4
import rpt_s5
import rpt_s6
import rpt_s7
import rpt_s8
import rpt_s9

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "bountix_cmxbbw9i200suo30x0mejqyhs.pdf")

story = []
story += rpt_front.cover()
story += rpt_front.contents()
story += rpt_front.exec_summary()
story += rpt_s1.build()
story += rpt_s2.build()
story += rpt_s3.build()
story += rpt_s4.build()
story += rpt_s5.build()
story += rpt_s6.build()
story += rpt_s7.build()
story += rpt_s8.build()
story += rpt_s9.build_risks()
story += rpt_s9.build_sources()

doc = ReportDoc(OUT)
doc.multiBuild(story)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "\n".join((p.extract_text() or "") for p in r.pages)
words = len(text.split())
print("pages:", len(r.pages))
print("words:", words)
print("chars:", len(text))
print("path:", OUT)