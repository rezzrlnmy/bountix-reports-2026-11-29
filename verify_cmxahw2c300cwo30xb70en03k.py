import re, os, sys
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxahw2c300cwo30xb70en03k.pdf"
r = PdfReader(p)
txt = "\n".join((pg.extract_text() or "") for pg in r.pages)
print("pages:", len(r.pages))
print("words:", len(txt.split()))
print("bytes:", os.path.getsize(p))
print("chars:", len(txt))
for i, pg in enumerate(r.pages, 1):
    lines = [l for l in (pg.extract_text() or "").split("\n") if l.strip()]
    print("p%d: %s" % (i, lines[0][:95] if lines else ""))
cited = sorted(set(int(x) for x in re.findall(r"\[(\d{1,2})\]", txt)))
print("cited refs:", cited)
print("max cited:", max(cited))
print("table captions:", re.findall(r"Table \d\.", txt))
print("bottom line:", "Bottom line" in txt)