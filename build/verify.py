import re, sys
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lf05d0239kc2pf44oez4p.pdf"
r = PdfReader(p)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)
words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’%/-]*", text)
low = text.lower()
print("pages:", len(r.pages))
print("words:", len(words))
print("chars:", len(text))
print("has Sources:", "sources" in low and "source list" in low)
print("has limitations:", "limitations" in low)
print("has framework 1:", "framework 1" in low)
print("has framework 2:", "framework 2" in low)
print("has decision matrix:", "decision matrix" in low)
print("source entries (lines starting with author-ish):", len(re.findall(r"\n\s*(?:Bloom|Yang|Baym|Wang|Microsoft|Emanuel|Mang|Maity|Atlassian|Gallup|Eurofound|International|Cucolaş|Ishikura|Rishani|Sustainability|Journal of General)", text)))
print("first 300:", text[:300].replace("\n", " "))
