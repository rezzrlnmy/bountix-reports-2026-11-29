"""Calibrate word count of the sections built so far."""

import sys
sys.path.insert(0, "/root/.hermes/cache/scratch/bountix-reports")
import sec_front, sec_mid
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph
from rep_lib import STYLES

story = sec_front.story + sec_mid.story
doc = SimpleDocTemplate("/tmp/partial.pdf", pagesize=A4)
doc.build(story)
from pypdf import PdfReader
text = "\n".join(p.extract_text() or "" for p in PdfReader("/tmp/partial.pdf").pages)
print("pages", len(PdfReader("/tmp/partial.pdf").pages))
print("words", len(text.split()))
