#!/usr/bin/env python3
import json
import os
import re
import sys

sys.path.insert(0, "/root/.hermes/cache/scratch/bountix-reports")

from pypdf import PdfReader
from reportlab.platypus import NextPageTemplate, PageBreak
from bountix_cmx8l1dnp04iwkc2pq3jzc4pv_core import build, styles
from bountix_cmx8l1dnp04iwkc2pq3jzc4pv_front import front
from bountix_cmx8l1dnp04iwkc2pq3jzc4pv_models import models
from bountix_cmx8l1dnp04iwkc2pq3jzc4pv_back import back

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8l1dnp04iwkc2pq3jzc4pv.pdf"
TOC_FILE = "/tmp/toc_pages.json"
HEADINGS = [
    "1. Executive summary",
    "2. Scope, method and evidence grading",
    "3. The problem: three work arrangements, three access logics",
    "4. A design typology",
    "5. Annotated catalog of seven implemented models",
    "6. Cross-model comparison and patterns",
    "7. Evidence quality and methodological gaps",
    "8. Cross-market implications",
    "References",
]


def pages_of(path):
    r = PdfReader(path)
    return [re.sub(r"\s+", " ", p.extract_text() or "") for p in r.pages]


def resolve(path):
    pts = pages_of(path)
    res = []
    for h in HEADINGS:
        found = None
        for i, t in enumerate(pts, 1):
            if i <= 2:
                continue
            if h in t:
                found = i
                break
        res.append((h, found or 0))
    return res


def make_story():
    S = styles()
    story = [NextPageTemplate("Body"), PageBreak()]
    story += front(S)
    story += models(S)
    story += back(S)
    return story


if os.path.exists(TOC_FILE):
    os.remove(TOC_FILE)

build(make_story(), "/tmp/pass1.pdf")
res = resolve("/tmp/pass1.pdf")
json.dump(res, open(TOC_FILE, "w"))
build(make_story(), OUT)
os.remove(TOC_FILE)
print("built", OUT)
for h, p in res:
    print(p, h)