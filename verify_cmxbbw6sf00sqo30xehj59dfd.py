import re
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxbbw6sf00sqo30xehj59dfd.pdf"
r = PdfReader(p)
pages = [pg.extract_text() or "" for pg in r.pages]
all_text = "\n".join(pages)
words = len(all_text.split())
print("PDF path | pages | words | sources | verification")
print("PATH:", p)
print("PAGES:", len(pages))
print("WORDS:", words)
print("SOURCES:", len(re.findall(r"^(\d{1,2})\. ", "\n".join(l for l in all_text.splitlines() if l.strip()), re.M)) if False else "see source list")
print("bad TODO/PLACEHOLDER/lorem:", any(x in all_text for x in ["TODO", "PLACEHOLDER", "lorem", "Lorem", "TBD", "XXX"]))
checks = {
    "exec summary p1": "Executive summary" in pages[0],
    "section 2 starts p2": "Why open-source procurement is different" in pages[1] if len(pages) > 1 else False,
    "sec3": "Legal and licensing considerations" in all_text,
    "sec4": "Security and maintenance" in all_text,
    "sec5": "Support models and contract terms" in all_text,
    "sec6 checklist": "Risk assessment checklist" in all_text,
    "sec7 clauses": "Recommended contract clauses" in all_text,
    "sec8 roadmap": "Twelve-month implementation roadmap" in all_text,
    "sec9 frameworks": "maps to recognised frameworks" in all_text,
    "sec10 limits": "Limitations" in all_text,
    "sec11 sources": "11. Sources" in all_text,
    "risk rows 1-20": all(("\n%d " % i) in all_text for i in range(1, 21)),
    "clauses 1-12": all(("%d. " % i) in all_text for i in range(1, 13)),
    "roadmap Q1-Q4": all(("Q%d" % i) in all_text for i in range(1, 5)),
    "FSFE": "FSFE" in all_text,
    "CISA": "CISA" in all_text,
    "ISO 5230": "5230" in all_text,
    "ISO 5962": "5962" in all_text,
    "NTIA": "NTIA" in all_text,
    "NCSC": "NCSC" in all_text,
    "EU 2024/903": "2024/903" in all_text,
    "Directive 2014/24": "2014/24" in all_text,
}
for k, v in checks.items():
    print(("PASS " if v else "FAIL "), k)
print("OVERALL:", "PASS" if all(checks.values()) and len(pages) > 1 and words < 4500 else "REVIEW")
print("WORDS UNDER CAP:", words < 4500, words - 4500 if words >= 4500 else "")