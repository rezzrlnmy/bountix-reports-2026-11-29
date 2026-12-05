"""Verify the built report: pages, words, extractable text, TOC, placeholders."""
import re, sys
from pypdf import PdfReader

path = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7km00403pzkc2plqx4vjxf.pdf"
r = PdfReader(path)
pages = [p.extract_text() or "" for p in r.pages]
full = "\n".join(pages)
words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-/%+\.]*", full)

print("pages:", len(pages))
print("words_total:", len(words))
print("chars:", len(full))

# word count excluding references section (body-only figure)
if "References" in full:
    body = full.split("References")[0]
    print("words_before_references:", len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-/%+\.]*", body)))

print("has_TOC:", "Contents" in pages[1])
toc_pages = [i + 1 for i, p in enumerate(pages) if "Executive summary" in p]
print("toc_page_numbers_present:", bool(re.search(r"\.\s{3,}\d+", pages[1])))
print("placeholder_hits:", [w for w in ["TODO", "TBD", "Lorem ipsum", "XXX", "FIXME"] if w.lower() in full.lower()])
print("ref_markers:", len(re.findall(r"\[\d+\]", full)))
print("has_matrix:", "Near-term benefits" in full and "Indicator to track next" in full)
print("has_conclusion:", "two-speed task frontier" in full)
print("page_sample_2:", pages[1][:300].replace("\n", " | "))