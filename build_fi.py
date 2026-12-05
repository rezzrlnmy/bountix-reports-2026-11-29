#!/usr/bin/env python3
"""Build the cited research-report PDF for order cmx4yblqu02ghkc2p8qytdr1l."""
import json
import os
import re

from reportlab.platypus import PageBreak, Paragraph, NextPageTemplate
from reportlab.lib.pagesizes import A4

import fi_lib
from fi_lib import P, H1, H2, H3, B, SP, caption, table, box, CW, NumberedCanvas, build_doc

import fi_content1 as c1
import fi_content2 as c2
import fi_content3 as c3
import fi_content4 as c4

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "bountix_cmx4yanyu02fjkc2pb69la3vg.pdf")
TOC_JSON = os.path.join(BASE, "_toc.json")

TOC_ENTRIES = [
    ("Executive summary", "Executive summary"),
    ("1. Scope, research questions and method", "1. Scope, research questions and method"),
    ("2. Measurement, evidence classification and the reported-versus-verified problem",
     "2. Measurement, evidence classification and the reported-versus-verified problem"),
    ("3. Regional and macro context, 2019-2026", "3. Regional and macro context, 2019-2026"),
    ("4. Kenya: mobile-money rails, over-lending and a new licensing regime",
     "4. Kenya: mobile-money rails, over-lending and a new licensing regime"),
    ("5. Nigeria: market scale, agency networks and a fragmented credit frame",
     "5. Nigeria: market scale, agency networks and a fragmented credit frame"),
    ("6. Bangladesh: agent-dependent inclusion and the limits of account ownership",
     "6. Bangladesh: agent-dependent inclusion and the limits of account ownership"),
    ("7. Indonesia: price caps, settlement rates and the 2024-2026 tightening",
     "7. Indonesia: price caps, settlement rates and the 2024-2026 tightening"),
    ("8. The Philippines: e-money scale and thin credit underwriting",
     "8. The Philippines: e-money scale and thin credit underwriting"),
    ("9. Cross-regional comparison: structure, cost, repayment and welfare",
     "9. Cross-regional comparison: structure, cost, repayment and welfare"),
    ("10. Borrower welfare and household outcomes", "10. Borrower welfare and household outcomes"),
    ("11. Platform-viability risk framework", "11. Platform-viability risk framework"),
    ("12. Policy conclusions and recommendations", "12. Policy conclusions and recommendations"),
    ("13. Limitations, evidence gaps and research agenda", "13. Limitations, evidence gaps and research agenda"),
    ("14. Source register and evidence classifications", "14. Source register and evidence classifications"),
    ("Appendix A. Indicator definitions and calculation notes", "Appendix A. Indicator definitions and calculation notes"),
    ("Appendix B. Platform-viability scoring worksheet", "Appendix B. Platform-viability scoring worksheet"),
]


def toc_story():
    import fi_lib
    rows = [["Section", "Page"]]
    nums = {}
    if os.path.exists(TOC_JSON):
        try:
            nums = json.load(open(TOC_JSON))
        except Exception:
            nums = {}
    for label, key in TOC_ENTRIES:
        rows.append([label, str(nums.get(key, "-"))])
    return [H1("Contents"), SP(6),
            table(rows, [CW - 50, 50], pad=4),
            SP(10),
            P("Page numbers refer to the printed PDF. "
              "Sections 4-8 are country chapters; Section 9 contains the side-by-side cross-regional comparisons; "
              "Section 11 contains the viability risk framework; Section 14 is the source register.", "small")]


def story():
    s = []
    s += c1.cover()
    s.append(NextPageTemplate("body"))
    s.append(PageBreak())
    s += toc_story()
    s.append(PageBreak())
    s += c1.executive_summary()
    s += c1.method()
    s += c1.measurement()
    s += c1.context()
    s += c2.kenya()
    s += c2.nigeria()
    s += c2.bangladesh()
    s += c2.indonesia()
    s += c2.philippines()
    s += c3.comparison()
    s += c3.welfare()
    s += c3.risk_framework()
    s += c4.policy()
    s += c4.limitations()
    s += c4.sources()
    s += c4.appendix_a()
    s += c4.appendix_b()
    return s


def insert_breaks(flow):
    out = []
    for el in flow:
        if (isinstance(el, Paragraph) and el.style.name == "h1" and out
                and not (isinstance(out[-1], PageBreak))):
            out.append(PageBreak())
        out.append(el)
    return out


def build():
    flow = insert_breaks(story())
    fi_lib.build_doc(OUT, flow, "Financial Inclusion Outcomes of Digital Microfinance Lending Platforms",
                     "Cross-regional evidence review, 2019-2026")
    return OUT


if __name__ == "__main__":
    p = build()
    print("built", p, os.path.getsize(p))