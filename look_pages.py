import sys
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8867gj047fkc2p7xcoei2r.pdf"
r = PdfReader(p)
for a, b in [(5, 7), (12, 14), (22, 25), (26, 27)]:
    for i in range(a, b + 1):
        print(f"===== PAGE {i} =====")
        print((r.pages[i - 1].extract_text() or "")[:1200])
        print()