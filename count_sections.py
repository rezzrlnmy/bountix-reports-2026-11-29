import re
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4j9y6y0226kc2p02iiiysn.pdf"
r = PdfReader(p)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)
flat = re.sub(r"\s+", " ", text)
heads = ["Executive summary", "1. Introduction and scope", "2. Methodology",
         "3. Findings", "3.1 The evidence base", "3.2 Productivity", "3.3 Wellbeing",
         "3.4 Retention", "3.5 Sector-level", "3.6 Regional variation", "3.7 Three instructive",
         "4. Comparative synthesis", "5. Discussion", "6. Policy and strategy",
         "7. Limitations", "8. Source list", "9. Deliverables"]
pos = [(flat.find(h), h) for h in heads]
pos.sort()
print("total:", len(flat.split()))
for i, (p0, h) in enumerate(pos):
    p1 = pos[i + 1][0] if i + 1 < len(pos) else len(flat)
    print(f"{p1 - p0:5d}  {h}")