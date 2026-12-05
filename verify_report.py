import re, os, sys
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4j9y6y0226kc2p02iiiysn.pdf"
r = PdfReader(p)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)
words = text.split()
print("pages:", len(r.pages))
print("chars:", len(text))
print("words:", len(words))
print("size KB:", round(os.path.getsize(p) / 1024, 1))
needles = ["Executive summary", "Methodology", "3.5 Sector-level", "4. Comparative synthesis",
           "6. Policy and strategy", "7. Limitations", "8. Source list", "9. Deliverables",
           "Fan, W.", "Backmann", "Haraldsson", "Eurofound", "Bloomberg", "Hindustan Times",
           "Table 2", "Table 3", "Table 4"]
for n in needles:
    print(f"  {n!r}:", n.lower() in text.lower())
print("numbered source lines:", len(re.findall(r"(?m)^\s*(1[0-2]|[1-9])\.\s+[A-Z][a-z]+,", text)))