import os
import re
import sys

import fg_build as B
import fg_count as fc
from pypdf import PdfReader

BASE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(BASE, "bountix_cmx8iw7ct04h2kc2pohszmklo.pdf")

reader = PdfReader(PDF)
pages = [p.extract_text() or "" for p in reader.pages]
text = "\n".join(pages)
flat = re.sub(r"\s+", " ", text)

print("PAGES:", len(pages))
print("TOTAL WORDS (all pages, incl. refs/tables):", len(flat.split()))

m = re.search(r"Executive summary (.*?) At a glance ", flat, re.S)
exec_words = len(m.group(1).split()) if m else -1
print("EXEC SUMMARY WORDS:", exec_words, "OK" if 400 <= exec_words <= 600 else "OUT OF RANGE")
ok = 400 <= exec_words <= 600

secs = B.SECTIONS
print("\nPER-SECTION PROSE WORDS:")
positions = []
for s in secs:
    title = f"{s['id']}. {s['title']}"
    positions.append((s["id"], title, flat.rfind(title)))

ref_start = flat.rfind("References")

for i, (sid, title, idx) in enumerate(positions):
    end = len(flat)
    for sid2, t2, i2 in positions[i + 1:]:
        if i2 > idx and t2 in flat[idx:]:
            end = idx + flat[idx:].index(t2)
            break
    w = len(flat[idx:end].split())
    status = "OK" if w >= 800 else "LOW"
    if w < 800:
        ok = False
    print(f"  {sid:>2} {w:>5}  {status}  {title[:58]}")

body = sum(len(t.split()) for s in secs for k, t in s["blocks"] if k in ("p", "b", "n"))
print("\nPROSE BODY TOTAL (sections 1-9):", body)
print("IN RANGE 6000-8000:", 6000 <= body <= 8000)
if not (6000 <= body <= 8000):
    ok = False

ref_tail = flat[ref_start:]
found = 0
for ref in B.REFS:
    head = " ".join(ref.split()[:6])
    if head.lower() in ref_tail.lower():
        found += 1
print("REFERENCES FOUND IN PDF:", found, "OF", len(B.REFS))
if found < 25:
    ok = False

missing = [t for t in B.REF_TOKENS if t.lower() not in flat.lower()]
print("SOURCE TOKENS MISSING FROM PDF:", missing or "none")
if missing:
    ok = False

print("\nTABLE DATA ROWS (excl. header):")
print("  market size:", len(B.T.MARKET_SIZES) - 1)
print("  regulatory matrix:", len(B.T.REG_MATRIX) - 1)
print("  brands:", len(B.T.BRANDS) - 1)
print("  pricing:", len(B.T.PRICING) - 1)
if len(B.T.REG_MATRIX) - 1 < 6:
    ok = False

print("\nIMAGES:", sum(len(p.images) for p in reader.pages))
print("FIGURE CAPTIONS:", flat.count("Figure 1."), flat.count("Figure 2."))
print("TABLE CAPTIONS:", flat.count("Table 1."), flat.count("Table 2."), flat.count("Table 3."), flat.count("Table 4."))

print("\nVERIFICATION:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)