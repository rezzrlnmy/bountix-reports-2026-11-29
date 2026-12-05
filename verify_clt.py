#!/usr/bin/env python3
"""Verify the CLT Bountix report: pages, words, per-section counts, sources, table rows."""
import re
import sys
from pypdf import PdfReader

PDF = sys.argv[1] if len(sys.argv) > 1 else "bountix_cmx8iw4y804gykc2pu799fjwd.pdf"

def norm(t):
    return re.sub(r"[ \t\u00a0]+", " ", t).replace("\n", " ")

reader = PdfReader(PDF)
pages = [norm(p.extract_text() or "") for p in reader.pages]
full = " ".join(pages)
words = full.split()

# locate reference section
ref_idx = full.find("References")
start = full.find("1. Introduction")
body = full[start:ref_idx] if start > 0 and ref_idx > start else full[:ref_idx]
body_words = body.split()

# section headings
heads = ["1. Introduction, scope and method", "2. Historical development and governance structure",
         "3. Land, finance and the economics of permanent affordability",
         "4. Case studies in high-cost markets", "5. Outcomes: affordability, retention and asset performance",
         "6. Comparison with inclusionary zoning, vouchers and other community ownership",
         "7. Policy, barriers and scalability", "8. Risks, limitations and conclusions"]
pos = []
for h in heads:
    i = body.find(h)
    pos.append((h, i))
print("== pages ==", len(pages))
print("== total words (all pages) ==", len(words))
print("== body words (intro to end of section 8) ==", len(body_words))

# per-section counts from body
sections = {}
for n, (h, i) in enumerate(pos):
    start = i + len(h)
    end = pos[n + 1][1] if n + 1 < len(pos) and pos[n + 1][1] > start else len(body)
    sections[h[:2]] = len(body[start:end].split())
print("== per-section words ==")
for k, v in sections.items():
    print(" ", k, v, "OK" if v >= 800 else "FAIL")
print("all >=800:", all(v >= 800 for v in sections.values()), "| sections found:", len(sections))

# references
import content_clt_b as _cb
refs_text = full[full.find("References"):] if ref_idx > 0 else ""
surnames = []
for r in _cb.REFERENCES:
    head = r.split("(")[0]
    surnames.append(head.strip().rstrip(".").split(",")[0])
present = [s for s in surnames if s.split()[-1].lower() in refs_text.lower()]
print("== references ==", "source-list entries:", len(_cb.REFERENCES), "| surnames found in PDF:", len(present))

# table rows: count known case labels in the comparative table text
labels = ["Champlain Housing Trust", "Dudley Neighbors", "Parkdale Neighbourhood", "Sawmill Crescent",
          "London CLT and Forest CLT", "Proud Ground"]
found = [l for l in labels if l.lower() in full.lower()]
print("== table cases found ==", len(found), found)

print("== metadata ==", reader.metadata.title if reader.metadata else None)