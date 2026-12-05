# -*- coding: utf-8 -*-
"""Verify the Bountix report PDF with pypdf.

Body prose is counted from the section data (tables and headings excluded) and
cross-checked against the PDF. The comparative matrix is reported separately.
"""

import re
import sys
from pypdf import PdfReader

import sec1_3
import sec4_6
import sec7_9

PDF = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8gr2rr04fmkc2p9w1ip87e.pdf"

SECTIONS = [
    (sec1_3.SECTION_1, "1. Introduction, scope and method"),
    (sec1_3.SECTION_2, "2. The remote economy, employer demand and the size of the problem"),
    (sec1_3.SECTION_3, "3. Budget, procurement and the vendor landscape"),
    (sec4_6.SECTION_4, "4. Intervention modalities and the comparative matrix"),
    (sec4_6.SECTION_5, "5. Evidence on effectiveness"),
    (sec7_9.SECTION_6, "6. Measurement, return on investment and evaluation design"),
    (sec7_9.SECTION_7, "7. Privacy, works-council and legal constraints"),
    (sec7_9.SECTION_8, "8. Implementation, adoption, demographic differences, limitations and conclusions"),
]

MODALITIES = [
    "Self-guided app",
    "Guided iCBT programme",
    "Coaching (behavioural",
    "Digital EAP",
    "Therapy-matching / stepped care",
    "Peer-support network",
    "AI triage or conversational agent",
    "Blended care",
    "Manager training and organisational intervention",
]


def prose_words(section):
    return sum(len(p.split()) for p in section["paras"])


def main(path=PDF):
    reader = PdfReader(path)
    pages = [p.extract_text() or "" for p in reader.pages]
    full = re.sub(r"\s+", " ", "\n".join(pages)).strip()

    print("FILE:", path)
    print("pages:", len(pages))
    print("total words (all pages, including title, table and references):", len(re.findall(r"\S+", full)))

    print("\nper-section prose words (source section data):")
    body_total = 0
    for section, heading in SECTIONS:
        n = prose_words(section)
        body_total += n
        print(f"  {n:5d}  {heading[:75]}")
    print("BODY PROSE TOTAL:", body_total)

    print("\nPDF section spans (include headings, table and references boundaries):")
    for heading in [s[1] for s in SECTIONS] + ["References"]:
        print(f"  {'OK ' if full.find(heading) >= 0 else 'MISS'} {heading[:70]}")

    # Executive summary words from PDF.
    es_start = full.find("Executive Summary")
    s1 = full.find("1. Introduction, scope and method")
    es_words = len(re.findall(r"\S+", full[es_start:s1])) if es_start >= 0 and s1 > es_start else 0
    print("\nexecutive summary words (PDF):", es_words)

    # Reference entries: each numbered entry's opening phrase must appear in the PDF.
    from content import REFERENCES

    missing_refs = []
    for ref in REFERENCES:
        probe = " ".join(ref.split()[:7])
        if probe.lower() not in full.lower():
            missing_refs.append(probe)
    entries = len(REFERENCES) - len(missing_refs)
    print("reference entries detected:", entries, "of", len(REFERENCES))
    if missing_refs:
        print("  references not found verbatim:", missing_refs)

    # Table rows: distinctive first-column modality labels.
    found = [m for m in MODALITIES if re.search(re.escape(m), full, flags=re.I)]
    print("table modality labels found:", len(found))
    for m in MODALITIES:
        print(f"  {'OK ' if re.search(re.escape(m), full, flags=re.I) else 'MISS'} {m}")

    # Page-level sanity: every page should have extractable text.
    empty = [i + 1 for i, t in enumerate(pages) if len(t.strip()) < 20]
    print("pages with negligible text:", empty if empty else "none")

    print("\nchecks:")
    print("  pages >= 1:", len(pages) >= 1)
    print("  body prose 6000-8000:", 6000 <= body_total <= 8000)
    print("  all sections >= 800:", all(prose_words(s) >= 800 for s, _ in SECTIONS),
          [prose_words(s) for s, _ in SECTIONS])
    print("  refs >= 25:", entries >= 25)
    print("  table rows >= 6:", len(found) >= 6)
    print("  exec summary 400-600:", 400 <= es_words <= 600)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else PDF)