import re, os
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8867gj047fkc2p7xcoei2r.pdf"
r = PdfReader(p)
pages = len(r.pages)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)
words = len(re.findall(r"\S+", text))
print("pages", pages, "words", words, "size_kb", round(os.path.getsize(p)/1024, 1))

ref_start = text.find("References")
ref_block = text[ref_start:] if ref_start > 0 else ""
refs = re.findall(r"(?m)^\s*(\d{1,2})\.\s+[A-Z][^\n]{50,}$", ref_block, flags=re.M)
print("ref entries (strict):", len(refs))
print("ref first/last:", refs[:3], refs[-2:])

checks = ["Executive summary", "1. Introduction", "4. Productivity", "5. Findings matrix",
          "6. Satisfaction", "7. Operational cost", "8. Small and mid-market", "9. Methodological",
          "10. Conditional synthesis", "11. Conclusions", "12. Scope notes", "References",
          "Appendix A", "Table 3", "Figure 3", "801", "18.3", "22 percent", "EUR 9,529",
          "Crescenzi", "Mang", "Emanuel", "Gibbs", "Choudhury", "Yang", "Brucks",
          "Gallup", "Eurostat", "Australian Bureau", "Statistics New Zealand",
          "Ministry of Manpower", "Statistics Canada", "Office for National Statistics",
          "Colliers", "De Smet"]
low = text.lower()
for c in checks:
    print(f"  {c!r:38} ->", low.count(c.lower()))