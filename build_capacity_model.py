#!/usr/bin/env python3
"""Build the Excel capacity model for Bountix order cmx4cunqc01zzkc2pnepbci4x.
Projections of per-technology installed capacity 2025-2030 under two demand scenarios.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4cunq_capacity_model.xlsx"

# 2025 baseline capacity (named-source / report figures; units vary by family)
base = {
    "Reverse osmosis (RO)":         dict(unit="m3/day",  val=93_000_000,      source="~69-70% of desalination ~135M m3/day [13][15][16]"),
    "Ceramic microfiltration (MF)": dict(unit="m3/day",  val=5_000_000,       source="~5,000 MLD total installed [10]"),
    "Nanofiltration (NF)":          dict(unit="USD M",   val=1_350,           source="USD 1.35B market 2025 [7]"),
    "Forward osmosis (FO)":         dict(unit="USD M",   val=1_150,           source="USD 1.15B market 2025 [10]"),
    "Graphene-oxide (GO) composite":dict(unit="USD M",   val=424,             source="USD 424M market 2025 [14]"),
}
cagr = {"Reverse osmosis (RO)": 0.082, "Ceramic microfiltration (MF)": 0.093,
        "Nanofiltration (NF)": 0.043, "Forward osmosis (FO)": 0.130, "Graphene-oxide (GO) composite": 0.162}

years = list(range(2025, 2031))

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Capacity scenario model"

title_font = Font(bold=True, size=13, color="FFFFFF")
title_fill = PatternFill("solid", fgColor="1F4E78")
hdr_fill = PatternFill("solid", fgColor="D9E1F2")
bold = Font(bold=True)
note_font = Font(italic=True, size=9, color="555555")
thin = Side(style="thin", color="BBBBBB")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

# Title
ws.merge_cells("A1:K1")
c = ws["A1"]; c.value = "Bountix order cmx4cunqc01zzkc2pnepbci4x — Membrane capacity projection model (2025-2030)"
c.font = title_font; c.fill = title_fill; c.alignment = Alignment(horizontal="left", vertical="center")
ws.row_dimensions[1].height = 24

ws.merge_cells("A2:K2")
c = ws["A2"]
c.value = ("Scenario A 'current trajectory': base CAGR per family to 2030. Scenario B 'accelerated / policy-driven': "
            "base CAGR + 2.0pp uplift per year. Physical-capacity proxies are reported only where named sources state an "
            "installed-capacity series (RO m3/day; ceramic m3/day, and membrane area m2). NF/FO/GO are modelled on reported "
            "market value (USD M), which is the only comparable capacity proxy for those families; these rows are placeholders, not physical install counts.")
c.value += (" Scenario B 'accelerated / policy-driven': base CAGR + 2.0pp uplift per year. Physical-capacity proxies are reported "
            "only where named sources state an installed-capacity series (RO m3/day; ceramic m3/day, and membrane area m2). "
            "NF/FO/GO are modelled on reported market value (USD M), which is the only comparable capacity proxy for those "
            "families; these rows are placeholders, not physical install counts.")
c.font = note_font; c.alignment = Alignment(wrap_text=True, vertical="top")
ws.row_dimensions[2].height = 60

# Assumptions block
ws["A4"] = "Assumptions"; ws["A4"].font = bold
ws["A5"] = "Family"; ws["B5"] = "Unit"; ws["C5"] = "2025 baseline"; ws["D5"] = "Source"; ws["E5"] = "CAGR to 2030 (base)"
for col in "ABCDE":
    ws[f"{col}5"].fill = hdr_fill; ws[f"{col}5"].border = border
rr = 6
for fam, d in base.items():
    ws.cell(row=rr, column=1, value=fam).border = border
    ws.cell(row=rr, column=2, value=d["unit"]).border = border
    ws.cell(row=rr, column=3, value=d["val"]).border = border
    ws.cell(row=rr, column=4, value=d["source"]).border = border
    ws.cell(row=rr, column=5, value=d["unit"] == "USD M" and "n/a (value proxy)" or f"{d['unit'].replace('m3/day','m3/day')}").border = border
    ws.cell(row=rr, column=6, value=cagr[fam]).number_format = "0.0%"
    rr += 1

# Projection table
start = rr + 2
ws.cell(row=start, column=1, value="Projection: installed capacity 2025-2030").font = bold
ws.cell(row=start, column=2, value="Scenario A (current trajectory)").fill = hdr_fill
ws.cell(row=start, column=3, value="Scenario B (accelerated, +2pp/yr)").fill = hdr_fill
ws.cell(row=start, column=4, value="Unit").fill = hdr_fill
ws.cell(row=start, column=5, value="CAGR A").fill = hdr_fill
ws.cell(row=start, column=6, value="CAGR B").fill = hdr_fill
hdr_row = start
for j, y in enumerate(years):
    ws.cell(row=start, column=7 + j, value=y).fill = hdr_fill; ws.cell(row=start, column=7 + j).border = border

rr = start + 1
for fam, d in base.items():
    ws.cell(row=rr, column=1, value=fam).border = border
    ws.cell(row=rr, column=2, value="A").border = border
    ws.cell(row=rr, column=3, value="B").border = border
    ws.cell(row=rr, column=4, value=d["unit"]).border = border
    ws.cell(row=rr, column=5, value=cagr[fam]).number_format = "0.0%"
    ws.cell(row=rr, column=6, value=cagr[fam] + 0.02).number_format = "0.0%"
    for j, y in enumerate(years):
        a = d["val"] * (1 + cagr[fam]) ** (y - 2025)
        b = d["val"] * (1 + cagr[fam] + 0.02) ** (y - 2025)
        ca = ws.cell(row=rr, column=7 + j, value=round(a, 2))
        cb = ws.cell(row=rr, column=7 + j, value=round(b, 2))
        ca.number_format = "#,##0.0"; cb.number_format = "#,##0.0"
        ca.border = border; cb.border = border
        if d["unit"] == "USD M":
            ca.number_format = "#,##0"; cb.number_format = "#,##0"
        elif d["unit"] == "m3/day":
            ca.number_format = "#,##0"; cb.number_format = "#,##0"
    rr += 1

# Scenario narrative
rr += 1
ws.cell(row=rr, column=1, value="Scenario definitions").font = bold
rr += 1
defs = [
    "Scenario A (current trajectory): capacity grows at the family's stated CAGR to 2030, holding 2025 baseline constant.",
    "Scenario B (accelerated / policy-driven): same as A but with +2.0pp annual uplift (~30% higher capacity by 2030 vs A for most families).",
    "Units: RO and ceramic MF are physical (m3/day); NF, FO and GO composite are modelled on reported market value (USD M), because no single physical-install capacity index is published for those families.",
    "RO baseline ~93M m3/day = ~69-70% of global desalination (~135M m3/day) [13][15][16]. Ceramic baseline 5,000 MLD = 5,000,000 m3/day; membrane area 1,250,000 m2 [10][11].",
    "CAGR sources: RO 8.2% [14]; ceramic 9.3% [2]; NF 4.3% [7]; FO 13.0% [10]; GO 16.2% [14].",
]
for t in defs:
    ws.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=10)
    c = ws.cell(row=rr, column=1, value="• " + t); c.font = note_font; c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[rr].height = 28
    rr += 1

# Notes on limitations
rr += 1
ws.cell(row=rr, column=1, value="Limitations").font = bold
rr += 1
lims = [
    "No China-specific primary market data is used; China is mentioned only within global context.",
    "Market-value proxies for NF/FO/GO are not physical capacity and should not be compared 1:1 with RO/ceramic m3/day.",
    "2030 is the model horizon (2025-2030 request); the broader 2031/2034/2035 series used in sourcing are cited but not projected here.",
]
for t in lims:
    ws.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=10)
    c = ws.cell(row=rr, column=1, value="• " + t); c.font = note_font; c.alignment = Alignment(wrap_text=True, vertical="top")
    rr += 1

widths = [30, 10, 30, 40, 9] + [12]*6
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

wb.save(OUT)
print("saved", OUT)
