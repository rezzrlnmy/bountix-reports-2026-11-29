#!/usr/bin/python3
import os
from pypdf import PdfReader
OUT="/root/.hermes/cache/scratch/bountix-reports"
BID="cmx2t22b101ppkc2pkzdbxb9o"
for fn in ["bountix_%s.pdf"%BID, "bountix_%s_exec_summary.pdf"%BID]:
    p=os.path.join(OUT,fn); r=PdfReader(p)
    pages=[pg.extract_text() or "" for pg in r.pages]
    txt="\n".join(pages)
    print("="*70)
    print(fn, "pages", len(r.pages), "bytes", os.path.getsize(p))
    print("chars", len(txt))
    for key in ["1. Executive summary","2. Methodology note","3. City-by-city dashboard",
                "4. Repurposing pipeline","5. Employer policy disclosures","6. City notes",
                "7. Thematic analysis","8. Forward view","9. Policy recommendations",
                "10. References","Table 1.","Table 2.","Table 3.","Table 4.","Table 5.","Table 6.",
                "cmx2t22b101ppkc2pkzdbxb9o","analyst estimate","Analyst estimate",
                "https://","Q4 2024","Q4 2025","2022–2026"]:
        print("  %-38s %s" % (key, key in txt))
    for i,t in enumerate(pages,1):
        print("  page",i,"chars",len(t),"first:",t[:85].replace("\n"," | "))
