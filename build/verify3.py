import re
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lf05d0239kc2pf44oez4p.pdf"
r = PdfReader(p)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)
low = text.lower()
print("pages:", len(r.pages), "words:", len(text.split()))
frags = ["Bloom, N.", "Yang, L.", "Baym, N.", "Wang, R.", "Microsoft WorkLab", "Emanuel, N.",
         "Mang, C. F.", "Maity, R.", "Atlassian (2024)", "Gallup (2024)", "Gallup (2025)",
         "Eurofound (2026)", "Eurofound (2021)", "International Labour Organization",
         "GitLab (2020)", "Cucola", "Ishikura", "Rishani", "Sustainability (2025)",
         "Journal of General Internal Medicine", "PMC11916424"]
missing = [f for f in frags if f.lower() not in low]
print("source fragments found:", len(frags) - len(missing), "/", len(frags), "missing:", missing)
for k in ["framework 1", "framework 2", "decision matrix", "limitations", "conclusion",
          "evidence register", "sources.csv", "table 1", "table 2", "table 3"]:
    print(f"{k:22s}", k in low)
print("---- last page ----")
print(r.pages[-1].extract_text()[:600])
