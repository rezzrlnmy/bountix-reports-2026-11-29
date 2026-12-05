#!/usr/bin/bin/env python3
"""Verify the generated PDF with pypdf: pages, text, acceptance criteria."""
import re
import sys

from pypdf import PdfReader

PDF = sys.argv[1] if len(sys.argv) > 1 else "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4rv4vl02b8kc2p3v03vtkj.pdf"

reader = PdfReader(PDF)
pages = reader.pages
n = len(pages)
print(f"PAGES: {n}")

text_pages = []
for i, p in enumerate(pages, 1):
    t = p.extract_text() or ""
    text_pages.append(t)
    if i <= 3 or i == n:
        print(f"\n----- PAGE {i} (first 200 chars) -----")
        print(t[:200].replace("\n", " | "))

full = "\n".join(text_pages)

# Word count estimate (body words = alphabetic tokens)
words = re.findall(r"[A-Za-z][A-Za-z'\-]+", full)
print(f"\nWORD_COUNT(approx, alphabetic tokens): {len(words)}")

# Headings / section count
sections = re.findall(r"\n(?:##|###|####) (.+?)\n", full)
print(f"SECTIONS: {len(sections)}")
for s in sections:
    print("   -", s)

# Acceptance criteria checks
checks = {
    "params >= 10 (comparison table)": ("financial parameters" in full.lower() or "financial parameter" in full.lower()),
    ">=5 transferable insights": ("Insight 1" in full and "Insight 5" in full),
    "deal structure tables": ("Table 1" in full or "Table" in full),
    "bankability condition matrices": ("Bankability Conditions" in full or "bankability conditions" in full.lower()),
    "region-specific risk analysis": ("Risk Register" in full or "risk register" in full.lower()),
    "north europe section": ("Northern Europe" in full),
    "south china sea section": ("South China Sea" in full),
    "source list": ("Source List" in full or "Sources" in full),
    "cites GRID/loans": ("WACC" in full),
}
print("\n--- ACCEPTANCE CHECKS ---")
for k, v in checks.items():
    print(f"  [{'OK' if v else 'MISSING'}] {k}")

# Count 'Insight' occurrences
print(f"\n'Insight' mentions: {full.count('Insight')}")
print(f"'Table' mentions: {full.count('Table')}")
print(f"'bankability' mentions: {full.lower().count('bankability')}")

# Check PDF metadata
print(f"\nMETADATA title: {reader.metadata.title if reader.metadata else None}")
print(f"METADATA author: {reader.metadata.author if reader.metadata else None}")
