# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate
import cs_a, cs_b, cs_c, cs_d
from common import page_decor

OUT = os.environ.get("OUT", "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx81r17s0442kc2pdo5ah8gi.pdf")

STORY_BUILDERS = [
    ("title", cs_a.title_page),
    ("exec", cs_a.executive_summary),
    ("scope", cs_a.scope_method),
    ("inv", cs_a.landscape),
    ("3.1", cs_b.regulatory),
    ("3.2", cs_b.subscription),
    ("3.3", cs_c.tariff),
    ("3.4", cs_c.financing),
    ("4", cs_d.barriers),
    ("5", cs_d.cases),
    ("6", cs_d.matrix),
    ("7", cs_d.levers),
    ("8", cs_d.conclusions),
    ("refs", cs_d.references),
    ("app", cs_d.appendix),
]

DROP = {
    "exec": {4, 5, 7},
    "scope": {6},
    "inv": {2, 6},
    "3.1": {4, 5, 7, 8, 9},
    "3.2": {2, 3, 5, 7, 8, 11, 13},
    "3.3": {2, 4, 5, 6, 8, 9, 11, 13},
    "3.4": {2, 3, 4, 6, 7, 9, 11},
    "4": {14},
    "5": {1, 9},
    "8": {2},
}

DROP_PREFIX = {
    "The barriers are complementary",
    "4.5 How the barriers interact",
    "Where a legal right to share exists",
    "A phase-down of export credits",
    "In markets where the cost of capital",
    "Infrastructural barriers include",
    "Social and governance barriers include",
    "The most useful next step",
    "This report was prepared as a desk synthesis",
    "The report's findings matrix distinguish",
    "It does not conduct primary interviews",
    "The cross-region lesson is that a tariff",
    "Table 3.1 compares the archetypes",
    "4.3 Infrastructural barriers",
    "4.4 Social and governance barriers",
    "7.1 Standardise the shared-generation",
    "7.2 Keep a revenue floor",
    "7.3 Use blended finance",
    "5.4 What the three cases show",
    "Table 3.1. Four subscription-adjacent archetypes",
    "Table 3.2. Tariff-design comparison",
    "Table 3.3. Financing instruments",
    "1.3 What the report does not do",
}

def build(fn, name):
    fs = fn()
    drop = DROP.get(name, set())
    out = []
    for i, x in enumerate(fs):
        if i in drop:
            continue
        if hasattr(x, "getPlainText") and any(x.getPlainText().startswith(p) for p in DROP_PREFIX):
            continue
        out.append(x)
    return out

def main():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm,
        topMargin=1.7 * cm, bottomMargin=1.9 * cm,
        title="Community solar outside the North Atlantic",
        author="Research report",
    )
    story = []
    for name, fn in STORY_BUILDERS:
        story.extend(build(fn, name))
    doc.build(story, onFirstPage=page_decor, onLaterPages=page_decor)
    print(OUT, os.path.getsize(OUT))

if __name__ == "__main__":
    main()