#!/usr/bin/env python3
"""Build the offshore wind workforce readiness research report PDF."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from wind_kit import make_doc
import wf_a as A
import wf_b as B
import wf_c as C
import wf_d as D

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "bountix_cmxawvzr900kuo30xyyukcylx.pdf")


def main():
    doc = make_doc(
        OUT,
        "Global workforce readiness in offshore wind construction",
        "cmxawvzr900kuo30xyyukcylx",
    )
    story = (A.cover_story() + A.exec_summary_story() + A.section1_story() + A.section2_story()
             + B.section3_story() + B.section4_story() + C.section5_story() + C.section6_story()
             + C.section7_story() + D.section8_story() + D.section9_story() + D.section10_story()
             + D.annex_a_story() + D.annex_b_story())
    from reportlab.platypus import Flowable
    bad = [i for i, f in enumerate(story) if not isinstance(f, Flowable)]
    print("story items:", len(story), "bad:", bad[:10],
          [type(story[i]).__name__ for i in bad[:5]])
    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    main()