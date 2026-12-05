from pypdf import PdfReader
import os, re
p = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2mobzp01j7kc2p8ob5tglb.pdf"
r = PdfReader(p)
n = len(r.pages)
texts = [pg.extract_text() or "" for pg in r.pages]
t = "\n".join(texts)

assert 30 <= n <= 35, "page count out of range: %d" % n
assert "cmx2mobzp01j7kc2p8ob5tglb" in texts[0], "bounty ID missing from cover"
assert "9. Glossary" in t or "Glossary of freight-logistics terms" in t, "glossary missing"
assert "10. References" in t, "references section missing"
assert "1. Executive summary" in t, "exec summary missing"

# three TCO comparison tables
for label in ["Table 5. Analyst model estimate", "Table 6. Analyst model estimate",
              "Table 7. Analyst model estimate"]:
    assert label in t, "missing TCO table: " + label

# decision matrix + reproducibility
for label in ["6. Pathway-selection decision matrix", "Table 8. Decision-matrix criteria",
              "Worked example", "Table 11a", "bountix_cmx2mobzp01j7kc2p8ob5tglb_assumptions.csv"]:
    assert label in t, "missing matrix element: " + label

# assumptions explicitly present
for label in ["Discount rate (real)", "Utilisation (annual km)", "Electricity, optimistic",
              "Hydrogen, optimistic", "Annuity factor", "4% and 8%"]:
    assert label in t, "missing assumption: " + label

# pathway limitations and case studies
for label in ["BEV — limitations", "FCEV — limitations", "HVO — limitations",
              "Write-up A", "Write-up B", "8.1 Municipal levers", "Curb-side charging"]:
    assert label in t, "missing required content: " + label

# reference count
# reference count (reference table prints IDs in their own column, so count URLs)
refsec = t.split("10. References", 1)[1].split("11. Cross-cutting", 1)[0]
urls = refsec.count("https://")
print("reference URLs in section 10:", urls)
assert urls >= 40, "fewer than 40 references detected"

# no non-English stray text
assert "成熟" not in t
print("VERIFY OK: pages=%d bytes=%d refs=%d" % (n, os.path.getsize(p), urls))
print("cover_id=True glossary=True references=True tco_tables=3 matrix=True limitations=3")
