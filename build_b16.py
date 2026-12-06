# -*- coding: utf-8 -*-
"""Build the Bountix policy brief PDF."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.platypus import PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from kit_b16 import make_doc, PROSE
import b16_a
import b16_b
import b16_c

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx16kor00mko30xmesjdbbr.pdf"
CSV_MATRIX = "/root/.hermes/cache/scratch/bountix-reports/bounty_cmx16kor00mko30xmesjdbbr_matrix.csv"
CSV_COST = "/root/.hermes/cache/scratch/bountix-reports/bounty_cmx16kor00mko30xmesjdbbr_cost_model.csv"

FONT_DIR = "/usr/share/fonts/truetype/liberation"
pdfmetrics.registerFont(TTFont("LibSerif", f"{FONT_DIR}/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LibSerif-Bold", f"{FONT_DIR}/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("LibSerif-Italic", f"{FONT_DIR}/LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("LibSerif-BoldItalic", f"{FONT_DIR}/LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("LibSans", f"{FONT_DIR}/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LibSans-Bold", f"{FONT_DIR}/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("LibSans-Italic", f"{FONT_DIR}/LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("LibSans-BoldOblique", f"{FONT_DIR}/LiberationSans-BoldItalic.ttf"))
from reportlab.lib.styles import ParagraphStyle  # noqa: E402
from reportlab.pdfbase.pdfmetrics import registerFontFamily  # noqa: E402

registerFontFamily("LibSerif", normal="LibSerif", bold="LibSerif-Bold",
                  italic="LibSerif-Italic", boldItalic="LibSerif-BoldItalic")
registerFontFamily("LibSans", normal="LibSans", bold="LibSans-Bold",
                  italic="LibSans-Italic", boldItalic="LibSans-BoldOblique")


def words():
    return sum(len(x.split()) for x in PROSE)


def main():
    story = []
    b16_a.contents(story)
    story.extend(b16_a.s1())
    story.extend(b16_a.s2())
    story.extend(b16_a.s3())
    story.extend(b16_b.s4(csv_path=CSV_MATRIX))
    story.extend(b16_b.s5())
    story.extend(b16_c.s6(csv_path=CSV_COST))
    story.extend(b16_c.s7())
    story.extend(b16_c.s8())
    story.extend(b16_c.s9())
    story.extend(b16_c.s10())
    story.extend(b16_c.bibliography())

    body_words = words()
    cover = []
    b16_a.cover(cover, body_words)
    front = [PageBreak()]

    doc = make_doc(OUT, "Synthetic media and deepfake detection mandates in electoral processes",
                   "Bounty cmxb16kor00mko30xmesjdbbr")
    doc.build(cover + [PageBreak()] + story)
    print(f"pages target built, body words {body_words}")


if __name__ == "__main__":
    main()