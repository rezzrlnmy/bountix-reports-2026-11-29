# -*- coding: utf-8 -*-
"""Build the Bountix research report (bounty cmxb16n3v00moo30xdqqgyiie)."""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from cmxb16n3_lib import Doc
from cmxb16n3_p1 import part1
from cmxb16n3_p2 import part2
from cmxb16n3_p3 import part3

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx16n3v00moo30xdqqgyiie.pdf"

doc = Doc(OUT)
story = []
story += part1()
story += part2()
story += part3()
doc.multiBuild(story)
print("built", OUT, os.path.getsize(OUT))