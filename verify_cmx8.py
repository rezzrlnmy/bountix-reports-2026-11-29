import re, sys
from pypdf import PdfReader

path = sys.argv[1] if len(sys.argv) > 1 else "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8gr7ib04fukc2pi24flhfy.pdf"
r = PdfReader(path)
pages = [p.extract_text() or "" for p in r.pages]
full = "\n".join(pages)
words = re.findall(r"\S+", full)

print("pages:", len(pages))
print("total words (all pages):", len(words))

# locate section headings
heads = ["Executive summary", "1. Introduction", "2. Data-governance models", "3. Open data and controlled access",
         "4. Procurement law", "5. Vendor lock-in", "6. Privacy, data protection", "7. City profiles",
         "8. Failure modes", "9. Conclusions", "References"]
pos = []
for h in heads:
    i = full.find(h)
    pos.append((h, i))
print("\nheadings found:", all(i >= 0 for _, i in pos), pos[0][1], pos[-1][1])

# per-section word counts from PDF (h1 -> next h1)
order = ["Executive summary", "1. Introduction, scope and method", "2. Data-governance models",
         "3. Open data and controlled access", "4. Procurement law and tender design",
         "5. Vendor lock-in, exit and interoperability standards", "6. Privacy, data protection and civic trust",
         "7. City profiles and the comparative matrix", "8. Failure modes, cost-benefit and evidence gaps",
         "9. Conclusions and recommendations", "References"]
idx = []
for h in order:
    i = full.find(h)
    idx.append((h, i))
print("\nper-section words:")
body_total = 0
for n, (h, i) in enumerate(idx):
    j = idx[n + 1][1] if n + 1 < len(idx) else len(full)
    if i < 0:
        print(f"  MISSING {h}")
        continue
    seg = full[i:j]
    c = len(re.findall(r"\S+", seg))
    if n < 9:
        body_total += c
    print(f"  {c:5d}  {h[:60]}")
print("sections 1-9 words:", body_total)

# sources: count entries in references block
ref_start = full.find("References")
refs = full[ref_start:] if ref_start >= 0 else ""
entries = [x for x in re.split(r"\n(?=(?:Amsterdam|Auckland|Association|Attorney|Barcelona|Bonina|City of|Director|EPA|Estonian|European|Federal|Hollands|ISO|Kitchin|Lei|Lundell|Monge|NIST|OECD|Personal|Prefeitura|Public|Sjoerdstra|Stuermer|Taituara|United States)[ )]", refs) if len(x.strip()) > 40]
print("reference entries (approx):", len(entries))

# table check
cities = ["Amsterdam / Europe", "Barcelona / Europe", "Vancouver / North America", "Austin / North America",
          "Auckland / Oceania", "Melbourne / Oceania", "Sao Paulo / Latin America", "Mexico City / Latin America"]
found = [c for c in cities if c in full]
print("table city rows found:", len(found), found)

# exec summary word count
es_start = full.find("Executive summary")
es_end = full.find("1. Introduction, scope and method", es_start)
print("exec summary words:", len(re.findall(r"\S+", full[es_start:es_end]))) if es_start >= 0 and es_end > es_start else print("exec summary words: n/a")
