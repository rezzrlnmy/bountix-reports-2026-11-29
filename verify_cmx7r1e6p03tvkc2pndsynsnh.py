#!/usr/bin/env python3
"""Verify the generated report against the brief's acceptance criteria."""
import re, sys
from pypdf import PdfReader

PDF = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7r1e6p03tvkc2pndsynsnh.pdf"
r = PdfReader(PDF)
pages = [(p.extract_text() or "") for p in r.pages]
full = "\n".join(pages)
words = re.findall(r"[A-Za-z0-9\u00a3\u00a3\u20ac$%][^\s]*", full)
# simpler: whitespace tokens with at least one alphanumeric
tokens = [w for w in full.split() if re.search(r"[A-Za-z0-9]", w)]

print("pages:", len(pages))
print("word_count (whitespace tokens w/ alnum):", len(tokens))
print("word_count (regex word tokens):", len(words))

# source count: numbered reference entries at start of line
refs = re.findall(r"\[(\d+)\]\s", full)
print("reference markers found:", len(set(int(x) for x in refs)))
ref_block = full.split("References")[-1]
entries = re.findall(r"\[(\d+)\]\s", ref_block)
print("bibliography entries parsed:", len(set(int(x) for x in entries)))

# exec summary on one page?
p1 = pages[0]
print("exec summary on page 1:", "Executive summary" in p1)
print("section 1 on page 1:", "1. Introduction, scope and method" in p1)
print("section 1 starts on page:", next((i + 1 for i, p in enumerate(pages) if "1. Introduction, scope and method" in p), None))

# tables present
for label in ["Table 1.", "Table 2."]:
    print(label, "present:", label in full)

norm = re.sub(r"\s+", " ", full)
print("matrix rows (intervention names):", all(k in norm for k in [
    "Fit information and sizing technology", "Pre-purchase consultation and advice",
    "Take-back, resale and trade-in", "Subscription rental",
    "Return-policy and order design", "Reverse-logistics consolidation and in-store returns"]))

# evidence grades distinguished
low = norm.lower()
for k in ["peer reviewed", "industry or agency data", "vendor or platform data", "case study", "anecdotal or trade press"]:
    print("grade present:", repr(k), k in low)

print("placeholder check:", any(x in full.lower() for x in ["lorem ipsum", "tbd", "todo", "[insert", "placeholder"]))
print("chars:", len(full))
print("pages:", len(pages))
