#!/usr/bin/python3
from pypdf import PdfReader
import os, re

BID = "cmx2t1tmu01p9kc2pevp3636m"
BASE = "/root/.hermes/cache/scratch/bountix-reports"
MAIN = os.path.join(BASE, "bountix_%s.pdf" % BID)
SUMM = os.path.join(BASE, "bountix_%s_summary.pdf" % BID)

req_heads = ["Executive Summary", "Market-Size Estimate", "Retention-Driver Taxonomy",
             "Churn-Trigger Analysis", "Comparative Unit Economics", "Operating Brand Case Studies",
             "Forward Outlook to 2026", "References"]
req_tables = ["Table 1.", "Table 2.", "Table 3.", "Table 4.", "Table 5.", "Table 6."]
req_sources = ["APPA", "Euromonitor", "BARK", "Chewy", " tails.com", "Butternut Box",
               "The Farmer", "Lyka", "Buddy Bites", "Insightios", "McKinsey"]
req_terms = ["analyst estimate", "CAC", "LTV/CAC", "gross profit", "paywalled",
             "2026", "Bounty ID"]

r1 = PdfReader(MAIN)
t1 = "\n".join(p.extract_text() or "" for p in r1.pages)
print("MAIN pages", len(r1.pages), "bytes", os.path.getsize(MAIN))
print("MAIN chars", len(t1))
missing_h = [h for h in req_heads if h not in t1]
missing_t = [t for t in req_tables if t not in t1]
missing_s = [s for s in req_sources if s not in t1]
missing_x = [x for x in req_terms if x not in t1]
print("MAIN missing headings", missing_h)
print("MAIN missing tables", missing_t)
print("MAIN missing sources", missing_s)
print("MAIN missing terms", missing_x)
print("MAIN brand case sections", len(re.findall(r"6\.\d ", t1)))
print("MAIN ref IDs", sorted(set(re.findall(r"\[S\d+\]", t1))))
print("MAIN 'n/d' count", t1.count("n/d"))

r2 = PdfReader(SUMM)
t2 = "\n".join(p.extract_text() or "" for p in r2.pages)
print("SUMMARY pages", len(r2.pages), "bytes", os.path.getsize(SUMM))
print("SUMMARY chars", len(t2))
print("SUMMARY takeaways", len(re.findall(r"KEY TAKEAWAY \d", t2)))
print("SUMMARY has paywall note", "paywalled" in t2)
print("SUMMARY has sources", all(s in t2 for s in ["BARK", "Chewy", "S7", "S29"]))

assert 8 <= len(r1.pages) <= 12, "main page count out of range"
assert not missing_h and not missing_t and not missing_s and not missing_x
assert len(r2.pages) == 1
assert t2.count("KEY TAKEAWAY") == 3
print("ALL CHECKS PASS")
