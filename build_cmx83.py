# -*- coding: utf-8 -*-
"""Build the digital detox research report PDF."""

import os

from cmx83_lib import ReportDoc, title_page, contents_page, OUT
from cmx83_a import part_a
from cmx83_b import part_b
from cmx83_c import part_c


def main():
    doc = ReportDoc(OUT)
    story = title_page() + contents_page() + part_a() + part_b() + part_c()
    doc.build(story)
    print("built", OUT, os.path.getsize(OUT), "bytes", len(story), "flowables")


if __name__ == "__main__":
    main()