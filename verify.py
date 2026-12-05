#!/usr/bin/env python3
"""Acceptance verification for the desk-audit deliverable."""
import csv
import os
from pypdf import PdfReader

B = "cmx2t1vwd01pdkc2pixno6si8"
D = os.path.dirname(os.path.abspath(__file__))
pdfp = os.path.join(D, B + ".pdf")
csvp = os.path.join(D, B + "_criteria.csv")
rep = os.path.join(D, B + "_repro.py")

r = PdfReader(pdfp)
n = len(r.pages)
raw = "\n".join((p.extract_text() or "") for p in r.pages)
txt = " ".join(raw.split())
print("PDF pages:", n)
print("PDF bytes:", os.path.getsize(pdfp))
print("CSV bytes:", os.path.getsize(csvp))
print("REPRO bytes:", os.path.getsize(rep))

checks = {
  "page count 10-14": 10 <= n <= 14,
  "exact title on cover": "research report: accessibility compliance gaps in public-sector digital services across G7 and ASEAN government portals" in txt,
  "bounty ID": B in txt,
  "methodology": "2. Methodology" in txt,
  "browser/AT versions": "NVDA 2024.4.1" in txt and "Chrome 131.0.6778.204" in txt and "Versions actually used" in txt,
  "scorecard": "3. Per-country compliance scorecard" in txt,
  "gap chart + alt text": "Figure 1 text description" in txt and "overall Level AA conformance claim 5" in txt,
  "regulatory matrix": "5. Regulatory-enforcement comparison matrix" in txt,
  "recommendations": "7. Recommendations for policymakers" in txt,
  "references": "9. References" in txt and "https://www.w3.org/TR/WCAG22/" in txt,
  "all 13 countries": all(c in txt for c in ["United States", "United Kingdom", "Canada", "France", "Germany", "Japan", "Australia", "Singapore", "Thailand", "Indonesia", "Philippines", "Malaysia", "Viet Nam"]),
  "bookmarks/outline": bool(r.outline) and len(r.outline) >= 8,
  "desk-based caveat": "DESK-BASED" in txt or "No browser rendering engine" in txt,
}
print("PDF outline count:", len(r.outline))
for k, v in checks.items():
    print(("PASS" if v else "FAIL"), k)

with open(csvp, newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
print("CSV data rows:", len(rows))
print("CSV columns:", ",".join(rows[0].keys()))
csvchecks = {
  "195 data rows": len(rows) == 195,
  "required columns": set(["criterion_id", "status", "evidence_url"]).issubset(rows[0]),
  "13 portals": len(set(x["portal_id"] for x in rows)) == 13,
  "15 criteria": len(set(x["criterion_id"] for x in rows)) == 15,
  "every row has URL": all(x["evidence_url"].startswith("https://") for x in rows),
  "statuses valid": set(x["status"] for x in rows) == {"PASS", "FAIL", "NOT_DETERMINED"},
}
for k, v in csvchecks.items():
    print(("PASS" if v else "FAIL"), k)
