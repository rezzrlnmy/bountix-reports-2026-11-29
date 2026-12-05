"""Build the carbon labelling research report PDF with reportlab platypus."""

import os
import sys

sys.path.insert(0, "/root/.hermes/cache/scratch/bountix-reports")

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate

import sec_front, sec_mid, sec_late, sec_end
from rep_lib import PAGE_W, PAGE_H, MARGIN

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx83vxgg044ykc2pj1wz4ed8.pdf"


def on_first(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#9fb6c0"))
    canvas.setLineWidth(0.5)
    canvas.line(MARGIN, PAGE_H - MARGIN + 4 * mm, PAGE_W - MARGIN, PAGE_H - MARGIN + 4 * mm)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(colors.HexColor("#5b6b72"))
    canvas.drawString(MARGIN, 12 * mm, "Carbon labelling and consumer purchasing behaviour")
    canvas.drawRightString(PAGE_W - MARGIN, 12 * mm, "Research report | December 2026")
    canvas.restoreState()


def on_later(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#c9d4d9"))
    canvas.setLineWidth(0.4)
    canvas.line(MARGIN, PAGE_H - MARGIN + 4 * mm, PAGE_W - MARGIN, PAGE_H - MARGIN + 4 * mm)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(colors.HexColor("#5b6b72"))
    canvas.drawString(MARGIN, PAGE_H - MARGIN + 5.5 * mm, "Carbon labelling and consumer purchasing behaviour")
    canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - MARGIN + 5.5 * mm, "Bountix order cmx83vxgg044ykc2pj1wz4ed8")
    canvas.line(MARGIN, 18 * mm, PAGE_W - MARGIN, 18 * mm)
    canvas.drawCentredString(PAGE_W / 2, 12 * mm, str(doc.page))
    canvas.restoreState()


def main():
    doc = SimpleDocTemplate(
        OUT,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=22 * mm,
        bottomMargin=22 * mm,
        title="Carbon Labelling and Consumer Purchasing Behaviour: A Global Synthesis",
        author="Research report",
        subject="Cited research report on carbon labelling and consumer purchasing behaviour",
    )
    story = sec_front.story + sec_mid.story + sec_late.story + sec_end.story
    doc.build(story, onFirstPage=on_first, onLaterPages=on_later)
    print("built", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
