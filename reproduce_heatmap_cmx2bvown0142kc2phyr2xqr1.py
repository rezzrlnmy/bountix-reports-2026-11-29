#!/usr/bin/env python3
"""Reproduce the regional capacity-gap heatmap from the published data appendix.

Usage:
  /usr/bin/python3 reproduce_heatmap_cmx2bvown0142kc2phyr2xqr1.py [output.pdf]

Reads bountix_cmx2bvown0142kc2phyr2xqr1_data.csv next to this file.
No external data, no network, no vendor libraries other than reportlab (PDF only).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "bountix_cmx2bvown0142kc2phyr2xqr1_data.csv")
REGIONS = ["North America", "Europe", "Middle East & Africa", "South America"]
SEGMENTS = ["Vaccines", "Cell/gene therapy", "General refrigerated"]
SYMBOL = {2: "++", 1: "+", 0: "=", -1: "-"}


def load():
    with open(CSV, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    heat = [r for r in rows if r["record_type"] == "heatmap_input"]
    assert len(heat) == 12, f"expected 12 heatmap rows, found {len(heat)}"
    grid = {}
    for r in heat:
        d, c, g = int(r["demand_code"]), int(r["capacity_code"]), int(r["gap_score"])
        assert g == d - c, f"{r['record_id']}: gap != demand - capacity"
        assert 1 <= d <= 5 and 1 <= c <= 5, r["record_id"]
        key = (r["region"], r["segment"])
        assert key not in grid, f"duplicate cell {key}"
        grid[key] = (d, c, g, r["source_ids"])
    assert len(grid) == 12
    return grid


def ascii_heatmap(grid):
    w = max(len(r) for r in REGIONS)
    print("Capacity gap = demand score - capacity score (positive = shortfall)")
    print("Legend: ++ high (2)  + moderate (1)  = balanced (0)  - relative surplus (-1)")
    print()
    print(" " * w + "  " + " | ".join(s[:18].ljust(18) for s in SEGMENTS))
    for region in REGIONS:
        cells = []
        for seg in SEGMENTS:
            d, c, g, _ = grid[(region, seg)]
            cells.append(f"{SYMBOL[g]} d{d}/c{c}".ljust(18))
        print(region.ljust(w) + "  " + " | ".join(cells))


def pdf_heatmap(grid, out):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

    styles = getSampleStyleSheet()
    small = ParagraphStyle("small", parent=styles["BodyText"], fontSize=7.5, leading=9.5)
    head = ParagraphStyle("head", parent=styles["BodyText"], fontSize=8, leading=10, textColor=colors.white)
    fills = {-1: colors.HexColor("#DCEAD9"), 0: colors.HexColor("#F2F2F2"),
             1: colors.HexColor("#FCE4B6"), 2: colors.HexColor("#F4C0B8")}
    data = [[Paragraph("Region", head)] + [Paragraph(s, head) for s in SEGMENTS]]
    cmds = [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3B57")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#8899A6")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]
    for i, region in enumerate(REGIONS, 1):
        row = [Paragraph(region, small)]
        for j, seg in enumerate(SEGMENTS, 1):
            d, c, g, src = grid[(region, seg)]
            row.append(Paragraph(f"<b>{SYMBOL[g]}</b> gap {g:+d}<br/>demand {d} / capacity {c}<br/>src [{src}]", small))
            cmds.append(("BACKGROUND", (j, i), (j, i), fills[g]))
        data.append(row)
    t = Table(data, colWidths=[38 * mm, 42 * mm, 42 * mm, 42 * mm])
    t.setStyle(TableStyle(cmds))
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=18 * mm, bottomMargin=18 * mm,
                            title="Capacity-gap heatmap reproduction")
    doc.build([Paragraph("Regional capacity-gap heatmap (reproduced from data appendix)", styles["Title"]),
               Paragraph("Bounty cmx2bvown0142kc2phyr2xqr1. Gap = demand code minus capacity code; "
                         "codes are analyst-assigned ordinal scores (1 low, 5 high) grounded in the cited sources listed in each cell.", small),
               Spacer(1, 8), t, Spacer(1, 8),
               Paragraph("Legend: ++ high shortfall (+2); + moderate (+1); = balanced (0); - relative surplus (-1). "
                         "Source numbers map to the Sources appendix of the main report and to SRC records in the CSV.", small)])


if __name__ == "__main__":
    grid = load()
    ascii_heatmap(grid)
    if len(sys.argv) > 1:
        pdf_heatmap(grid, sys.argv[1])
        print(f"\nPDF written: {sys.argv[1]}")
