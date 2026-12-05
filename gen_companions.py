# -*- coding: utf-8 -*-
"""Generate companion files (report.md, data_tables.csv/md, policy_brief.md, sources.csv)."""

import csv, os, re, sys

sys.path.insert(0, "/root/.hermes/cache/scratch/bountix-reports")
import make_report as mr
import c1, c2, c3
from reportlab.platypus import Paragraph, Table, PageBreak

OUTDIR = "/root/.hermes/cache/scratch/bountix-reports"
STEM = "bountix_cmx4j9y6y0226kc2p02iiiysn"
styles = mr.make_styles()
story = c1.build(styles) + c2.build(styles) + c3.build(styles)

HEADS = ("Executive summary", "1. Introduction", "2. Methodology", "3. Findings",
         "3.1 ", "3.2 ", "3.3 ", "3.4 ", "3.5 ", "3.6 ", "4. Comparative",
         "5. Discussion", "6. Policy", "7. Limitations", "8. Source list", "9. Deliverables")

sections = []
tables = []
cur = {"head": "Front matter", "paras": []}

def is_head(t):
    if not t:
        return False
    if t in ("Executive summary", "Methodology", "3. Findings", "4. Comparative synthesis",
             "5. Discussion", "6. Policy and strategy recommendations", "7. Limitations",
             "8. Source list", "9. Deliverables"):
        return True
    return bool(re.match(r"^(1|2|3|4|5|6|7|8|9)\.\s+\S", t)) or bool(
        re.match(r"^3\.\d+\s+\S", t))

for f in story:
    if isinstance(f, PageBreak):
        continue
    if isinstance(f, Paragraph):
        t = f.getPlainText()
        if is_head(t) and len(t) < 140:
            sections.append(cur)
            cur = {"head": t, "paras": []}
        else:
            cur["paras"].append(t)
    elif isinstance(f, Table):
        tables.append((cur["head"], f))
sections.append(cur)

# report.md
lines = ["# The Four-Day Week in 2026", "",
         "Adoption trends and productivity outcomes across multinational corporations, 2020-2026.", "",
         "*Companion Markdown version of the PDF report. Tables are also supplied separately in "
         "`%s_data_tables.csv` and `%s_data_tables.md`.*" % (STEM, STEM), ""]
for s in sections:
    if s["head"] in ("Executive summary",) or re.match(r"^\d\.\s", s["head"]):
        lines.append("## " + s["head"])
    else:
        lines.append("### " + s["head"])
    for p in s["paras"]:
        if p.strip():
            lines.append("")
            lines.append(p.strip())
    lines.append("")
open(os.path.join(OUTDIR, STEM + "_report.md"), "w", encoding="utf-8").write("\n".join(lines))

# data tables
data_tables = []
for title, t in tables:
    cap = str(t._cellvalues[0][0])
    if any(k in cap for k in ("Sector", "Jurisdiction", "Study")):
        data_tables.append((cap, t))

with open(os.path.join(OUTDIR, STEM + "_data_tables.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["table", "table_title", "section", "row", "cell"])
    for ti, (cap, t) in enumerate(data_tables, 1):
        for r, row in enumerate(t._cellvalues, 1):
            for c, cell in enumerate(row, 1):
                w.writerow(["table_%d" % ti, cap, "Section 3", "row%d_col%d" % (r, c), cell])

with open(os.path.join(OUTDIR, STEM + "_data_tables.md"), "w", encoding="utf-8") as fh:
    fh.write("# Data tables\n\n")
    for ti, (cap, t) in enumerate(data_tables, 1):
        fh.write("## Table %d. %s\n\n" % (ti, cap))
        data = t._cellvalues
        for row in data:
            fh.write("| " + " | ".join(str(c).replace("|", "/") for c in row) + " |\n")
        fh.write("\n")

# sources
src_paras = [p for x in sections if x["head"] == "8. Source list" for p in x["paras"]]
src_paras = [p for p in src_paras if re.match(r"^\d{1,2}\.\s", p)]
rows = []
for i, p in enumerate(src_paras, 1):
    rows.append([i, re.sub(r"\s+", " ", p.strip()), "public web source (peer-reviewed / institutional / press)"])
with open(os.path.join(OUTDIR, STEM + "_sources.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["no", "citation", "type"])
    w.writerows(rows)

print("sections:", len(sections))
print("tables:", len(data_tables))
print("source entries:", len(src_paras))
print("report.md words:", len(" ".join(lines).split()))
