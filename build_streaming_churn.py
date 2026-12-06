"""Build the streaming-churn insight report and verify it with pypdf."""
import json
import os
import re
import subprocess
import sys

from pypdf import PdfReader

import stream_sec_a as A
import stream_sec_b as B
from stream_lib import Report, OUTPDF, WORKSPACE

TMP = os.path.join(WORKSPACE, "_draft.pdf")
FINAL = OUTPDF

HEADINGS = {
    "1": "1. Executive summary",
    "2": "2. Scope, method and evidence base",
    "3": "3. Churn driver taxonomy",
    "4": "4. Price sensitivity and thresholds",
    "5": "5. Content library shifts",
    "6": "6. Bundling, ad-supported tiers and retention levers",
    "7": "7. Technical friction and service reliability",
    "8": "8. What the evidence shows: statistical summary",
    "9": "9. Scenario retention model (illustrative)",
    "10": "10. Implications and measurement plan",
    "11": "11. Limitations and confidence",
    "12": "12. Bibliography",
}


def build(page_map, out_path):
    story = []
    story += A.cover()
    story += A.contents(page_map)
    story += A.executive_summary()
    story += A.method()
    story += A.taxonomy()
    story += A.price()
    story += A.content()
    story += B.bundling()
    story += B.technical()
    story += B.statistics()
    story += B.model()
    story += B.implications()
    story += B.limitations()
    story += B.bibliography()
    Report(out_path).build(story)


def page_map_from(pdf):
    reader = PdfReader(pdf)
    pages = [(i + 1, (p.extract_text() or "")) for i, p in enumerate(reader.pages)]
    mapping = {}
    for key, heading in HEADINGS.items():
        found = None
        for num, text in pages:
            if num <= 2:
                continue
            if heading in text:
                found = num
                break
        mapping[key] = found if found else "\u2014"
    return mapping, len(pages)


def count_words(pdf):
    reader = PdfReader(pdf)
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    words = len(re.findall(r"\S+", text))
    plain = len(re.findall(r"[A-Za-z0-9\u2019'\-]+", text))
    return words, plain, text


def main():
    build({"1": "\u2014", "2": "\u2014", "3": "\u2014", "4": "\u2014", "5": "\u2014",
           "6": "\u2014", "7": "\u2014", "8": "\u2014", "9": "\u2014", "10": "\u2014",
           "11": "\u2014", "12": "\u2014"}, TMP)

    pm, n_pages = page_map_from(TMP)
    print("first pass pages:", n_pages, pm)

    build(pm, FINAL)

    pm2, n2 = page_map_from(FINAL)
    print("second pass pages:", n2, pm2)
    if pm2 != pm:
        build(pm2, FINAL)
        pm2, n2 = page_map_from(FINAL)
        print("third pass pages:", n2, pm2)

    words, plain, text = count_words(FINAL)
    refs = sorted(set(re.findall(r"\[S\d{2}\]", text)))
    bib = len(re.findall(r"\bS\d{2}\b", text))
    print("FINAL:", FINAL)
    print("pages:", n2)
    print("words (whitespace tokens):", words)
    print("words (alnum tokens):", plain)
    print("distinct [Snn] citations:", len(refs))
    print("Snn mentions:", bib)
    print("chars:", len(text))
    with open(os.path.join(WORKSPACE, "stream_verify.json"), "w") as f:
        json.dump({"pages": n2, "words": words, "words_alnum": plain,
                   "citations": refs, "page_map": pm2}, f, indent=1)


if __name__ == "__main__":
    main()