#!/usr/bin/bin/env python3
import re
from pypdf import PdfReader

PDF = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4rv4vl02b8kc2p3v03vtkj.pdf"
r = PdfReader(PDF)
txt = "\n".join((p.extract_text() or "") for p in r.pages)
tokens = [t for t in txt.split() if re.search(r"[A-Za-z]", t)]
print("whitespace tokens with letters:", len(tokens))
alph = re.findall(r"[A-Za-z][A-Za-z'-]+", txt)
print("alphabetic tokens:", len(alph))
# drop footer boilerplate for a body-only estimate
body = txt.replace("Bountix — Order cmx4rv4vl02b8kc2p3v03vtkj — Offshore Wind Financing Research Report", "")
body_tokens = [t for t in body.split() if re.search(r"[A-Za-z]", t)]
print("body whitespace tokens:", len(body_tokens))
