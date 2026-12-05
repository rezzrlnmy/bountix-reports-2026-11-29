import re, sys
from pypdf import PdfReader

path = sys.argv[1] if len(sys.argv) > 1 else "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8gr7ib04fukc2pi24flhfy.pdf"
r = PdfReader(path)
print("pages:", len(r.pages))
for i, p in enumerate(r.pages, 1):
    t = p.extract_text() or ""
    w = len(re.findall(r"\S+", t))
    size = p.mediabox
    orient = "L" if float(size.width) > float(size.height) else "P"
    print(f"p{i:02d} {orient} words={w:4d} | {t[:70]!r}")
