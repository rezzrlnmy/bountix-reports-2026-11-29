import re
from pypdf import PdfReader

p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lf05d0239kc2pf44oez4p.pdf"
r = PdfReader(p)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)

print("whitespace words:", len(text.split()))
print("regex words:", len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’%/-]*", text)))

checks = {
    "Bloom": "Bloom, N., Liang",
    "Yang": "Yang, L., Holtz",
    "Baym": "Baym, N.",
    "Wang 2024": "Wang, R., Qiu",
    "Microsoft": "Microsoft WorkLab (2022)",
    "Emanuel": "Emanuel, N.",
    "Mang": "Mang, C. F.",
    "Maity": "Maity, R.",
    "Atlassian": "Atlassian (2024)",
    "Gallup24": "Gallup (2024)",
    "Gallup25": "Gallup (2025)",
    "Eurofound26": "Eurofound (2026)",
    "Eurofound21": "Eurofound (2021)",
    "ILO": "International Labour Organization (2021)",
    "GitLab": "GitLab (2020)",
    "Cucolas": "Cucolaş, A.-A.",
    "Ishikura": "Ishikura, H.",
    "Rishani": "Rishani, M.",
    "Sustainability": "Sustainability (2025)",
    "JGIM": "Journal of General Internal Medicine (2025)",
    "PMC": "PMC11916424",
}
missing = [k for k, v in checks.items() if v not in text]
print("sources found:", len(checks) - len(missing), "/", len(checks))
print("missing:", missing)

print("has evidence_register:", "evidence_register.csv" in text)
print("has sources.csv:", "sources.csv" in text)
print("last 400:", text[-400:].replace("\n", " "))
print("pages:", len(r.pages))
