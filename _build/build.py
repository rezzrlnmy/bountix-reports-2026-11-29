# -*- coding: utf-8 -*-
"""Build the Bountix telemedicine equity research report."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from framework import ReportDoc, OUT_DIR
import content1, content2, content3, content4, content5, content6

OUT = os.path.join(OUT_DIR, "bountix_cmx886cf8047nkc2pp92t80gz.pdf")


def main():
    story = []
    content1.cover(story)
    content1.contents(story)
    content1.executive_summary(story)
    content2.introduction(story)
    content2.method(story)
    content2.landscape(story)
    content3.infrastructure(story)
    content3.affordability(story)
    content4.literacy_trust(story)
    content4.providers(story)
    content4.utilisation(story)
    content5.outcomes(story)
    content5.cases(story)
    content6.synthesis(story)
    content6.limitations(story)
    content6.conclusions(story)
    content6.agenda(story)
    content6.references(story)

    from reportlab.platypus import PageBreak
    pb = [i for i, f in enumerate(story) if isinstance(f, PageBreak)]
    keep = set(pb[:3]) | {pb[-1]}
    story = [f for i, f in enumerate(story) if not (isinstance(f, PageBreak) and i not in keep)]

    doc = ReportDoc(OUT)
    doc.build(story)
    print("built", OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    main()
