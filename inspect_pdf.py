import sys
from pypdf import PdfReader

p = sys.argv[1] if len(sys.argv) > 1 else "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8867gj047fkc2p7xcoei2r.pdf"
r = PdfReader(p)
print("pages", len(r.pages))
for i, pg in enumerate(r.pages, 1):
    t = (pg.extract_text() or "").strip().split("\n")
    print(i, len((pg.extract_text() or "").split()), "|", " ".join(t[:2])[:95])