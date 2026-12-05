"""Assemble the smart-city research report PDF (unique output name)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate

from common import page_decor
import front, mid, back

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4h6bg0021ykc2p8zmek1pu.pdf"

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=1.8 * cm, rightMargin=1.8 * cm,
    topMargin=1.7 * cm, bottomMargin=1.9 * cm,
    title="Smart-city infrastructure deployment in mid-sized cities",
    author="Research report",
    subject="Comparative study of eight European municipalities",
)

story = front.F + mid.F + back.F
doc.build(story, onFirstPage=page_decor, onLaterPages=page_decor)
print("built", OUT, os.path.getsize(OUT), "bytes")
