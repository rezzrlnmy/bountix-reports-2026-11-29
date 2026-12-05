#!/usr/bin/env python3
"""Build the offshore wind / marine conservation research report PDF."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from wind_kit import make_doc
import wind_content_a as A
import wind_content_b as B
import wind_content_c as C

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "bountix_cmxafqh4e00bqo30xrpfjuviy.pdf")


def main():
    doc = make_doc(
        OUT,
        "Offshore wind leases and marine conservation zones",
        "cmxafqh4e00bqo30xrpfjuviy",
    )
    story = (A.cover_story() + A.exec_summary_story() + A.section1_story()
             + A.section2_story() + B.section3_story() + B.section4_story()
             + B.section5_story() + B.section6_story() + C.section7_story()
             + C.section8_story() + C.section9_story() + C.section10_story()
             + C.annex_a_story() + C.annex_b_story() + C.annex_c_story())
    from reportlab.platypus import Flowable
    bad = [i for i, f in enumerate(story) if not isinstance(f, Flowable)]
    print("story items:", len(story), "bad:", bad[:10], [type(story[i]).__name__ for i in bad[:5]])
    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    main()