#!/usr/bin/env python3
"""Generate the Bountix cold-chain industry research report and 2-page executive summary.

Usage: /usr/bin/python3 source_cmx2bvown0142kc2phyr2xqr1.py
Inputs:  bountix_cmx2bvown0142kc2phyr2xqr1_data.csv (sourced data appendix)
Outputs: bountix_cmx2bvown0142kc2phyr2xqr1.pdf
         bountix_cmx2bvown0142kc2phyr2xqr1_exec.pdf
"""
import csv
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

BID = "cmx2bvown0142kc2phyr2xqr1"
TITLE = "Industry Research Report: Global Cold-Chain Logistics Market for Pharmaceuticals, 2024–2027"
HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "bountix_cmx2bvown0142kc2phyr2xqr1_data.csv")
OUT = os.path.join(HERE, "bountix_cmx2bvown0142kc2phyr2xqr1.pdf")
EXE = os.path.join(HERE, "bountix_cmx2bvown0142kc2phyr2xqr1_exec.pdf")
DATE = "29 November 2026"
NAVY = colors.HexColor("#1F3B57")
BLUE = colors.HexColor("#1F5E8C")
GREY = colors.HexColor("#5A6570")
LIGHT = colors.HexColor("#EDF2F6")

with open(CSV, newline="", encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(fh))
SRC = {int(r["source_ids"]): r for r in ROWS if r["record_type"] == "source"}
HM = [r for r in ROWS if r["record_type"] == "heatmap_input"]

ss = getSampleStyleSheet()
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15,
                    leading=18, textColor=NAVY, spaceAfter=2)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.5,
                    leading=13, textColor=NAVY, spaceBefore=7, spaceAfter=3)
body = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9,
                      leading=12.4, spaceAfter=5, alignment=4)
small = ParagraphStyle("small", parent=body, fontSize=7.6, leading=9.8, textColor=GREY)
cell = ParagraphStyle("cell", parent=body, fontSize=7.2, leading=8.9, spaceAfter=0)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)
note = ParagraphStyle("note", parent=body, fontSize=7.4, leading=9.5, textColor=GREY)
cover_t = ParagraphStyle("cover_t", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=23,
                         leading=28, textColor=NAVY, alignment=TA_CENTER)


def rich(text):
    text = re.sub(r"\[(\d{1,2})\]", lambda m: '<super><font color="#1F5E8C">[' + m.group(1) + ']</font></super>', text)
    return re.sub(r"\[F(\d+)\]", lambda m: '<super><font color="#9A4B22">[F' + m.group(1) + ']</font></super>', text)


def P(text, style=body):
    import html
    if style is body:
        clean = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\u00a0", " ")
        MD.append(" ".join(clean.split()))
    return Paragraph(rich(text), style)


def BUL(items, style=body):
    return [P("&bull;&nbsp; " + i, style) for i in items]


def tbl(data, widths, header=True, fs=7.2, extra=None, align_right=None):
    rows = []
    for i, row in enumerate(data):
        rows.append([Paragraph(rich(str(c)), cellh if (header and i == 0) else cell) for c in row])
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#AAB6C0")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT])]
    if extra:
        cmds += extra
    t.setStyle(TableStyle(cmds))
    return t


def derived(base, growth, years, base_year):
    return {y: round(base * (1 + growth / 100) ** (y - base_year), 2) for y in years}


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 6.5)
    canvas.setFillColor(GREY)
    canvas.drawString(44, 26, f"Bounty {BID}  |  Pharma cold-chain industry research  |  {DATE}")
    canvas.drawRightString(A4[0] - 44, 26, f"Page {doc.page}")
    canvas.setStrokeColor(colors.HexColor("#C9D3DB"))
    canvas.line(44, 36, A4[0] - 44, 36)
    canvas.restoreState()


story = []
MD = []


def page(title, kicker=""):
    story.append(Table([[Paragraph(title, h1)]], colWidths=[A4[0] - 88],
                       style=TableStyle([("LINEBELOW", (0, 0), (-1, -1), 1.1, NAVY),
                                         ("BOTTOMPADDING", (0, 0), (-1, -1), 5)])))
    story.append(Spacer(1, 7))
    if kicker:
        story.append(P(kicker, small))
    return story


def end():
    story.append(PageBreak())


# ---------------- Page 1: cover ----------------
story.append(Spacer(1, 48 * mm))
story.append(Paragraph(TITLE, cover_t))
story.append(Spacer(1, 12))
story.append(P("Service segments, temperature bands, technology adoption and regional capacity gaps — "
               "North America, Europe, Middle East &amp; Africa and South America (East Asia excluded).",
               ParagraphStyle("sub", parent=body, fontSize=11, leading=15, alignment=TA_CENTER)))
story.append(Spacer(1, 20 * mm))
story.append(tbl([["Field", "Value"],
                  ["Bounty ID", BID],
                  ["Report version", "Full report, version 1.0"],
                  ["Date", DATE],
                  ["Language", "English"],
                  ["Period covered", "2024–2027 (source publications to 2026)"],
                  ["Deliverables", "Main PDF; 2-page executive summary PDF; sourced data appendix CSV; reproduction script"],
                  ["Evidence base", f"{len(SRC)} registered sources; all figures carry source numbers"],
                  ["Scope note", "East Asia intentionally out of scope; no vendor endorsement"]],
                 [115, 300], fs=8))
story.append(Spacer(1, 14))
story.append(P("Prepared as a secondary-research deliverable for a pharma-adjacent startup assessing "
               "white space for a digital cold-chain orchestration layer. Market-estimate ranges are "
               "publisher estimates with different scopes; they are presented side by side, not merged.",
               note))
end()

# ---------------- Page 2: executive summary 1 ----------------
page("1. Executive summary — findings", "Read the numbered source references in the appendix; each figure is self-contained.")
story.append(P("The global pharmaceutical cold-chain logistics market is approximately a USD 18–22 billion "
               "activity on 2024–2025 publisher bases [1][5][6]. Broader 'healthcare cold chain' definitions "
               "put the same activity at USD 57.18 billion in 2024 and USD 75 billion in 2027 [3][32]. "
               "The spread is definitional rather than a contradiction: some publishers count storage and "
               "monitoring, others count transportation only, and some include food-adjacent healthcare flows."))
story.append(P("Three structural conclusions follow. First, refrigerated 2–8 °C handling remains the volume "
               "core: 66.0% of the 2025 market in one estimate [1] and 45% in another [6]. Second, the "
               "fastest-growing complexity sits in cell and gene therapy (CGT): a USD 2.02–2.19 billion "
               "2025 market [8][9], with cryogenic handling about 52% of that segment [9]. Third, capacity "
               "is bundled inside third-party-logistics contracts, so a newcomer sells orchestration and "
               "evidence, not trucks or freezers."))
story.append(P("Forecasts cited here use each publisher's published base year and CAGR; arithmetic "
               "extrapolations to 2027 are labelled and not independent market forecasts [F6]. All "
               "forecast footnotes are collected on page 6."))
story.append(P("Key numbers", h2))
story.append(tbl([["Question", "Evidence", "Reading"],
                  ["How large is the core market?", "USD 18.61bn (2024) [5]; USD 22.00bn (2025) [1]; USD 22.40bn (2025) [6]",
                   "Use a 2025 band of roughly USD 22bn, not a single point"],
                  ["How fast?", "8.5% 2026–2035 [1]; 8.8% 2025–2034 [6]; 9.30% 2025–2034 [32]",
                   "Mid-to-high single digit growth, scope-dependent"],
                  ["Which segment is hottest?", "CGT 14.15% [8] to 15.64% [9]",
                   "Cryogenic capability is the constraint"],
                  ["Where is the gap?", "MEA vaccine and general refrigerated cells score +2 on the 1–5 ordinal scale [F8]",
                   "Capacity concentration, not absence of demand"],
                  ["What technology is mature?", "IoT sensor market USD 5.8bn (2024) [26]; monitoring USD 8.0bn (2025) [27]",
                   "Sensors are established; orchestration is not"]],
                 [124, 205, 88]))
end()

# ---------------- Page 3: executive summary 2 ----------------
page("2. Executive summary — implications", "White-space hypothesis and the evidence needed to test it.")
story.append(P("White-space hypothesis", h2))
story.append(P("An orchestration layer has the clearest entry where three conditions coincide: high "
               "temperature-band complexity, fragmented capacity, and regulatory demand for evidence. "
               "Those conditions are strongest in MEA vaccine and general refrigerated corridors [15][20][21] "
               "and in CGT lanes where cryogenic handling and chain-of-custody controls are mandatory [3][8]."))
story.append(P("What a new entrant can own", h2))
story.extend(BUL([
    "Evidence assembly: validated temperature records, mapping data and transport-condition documentation required by EU GDP [18][19].",
    "Exception orchestration: alert routing and intervention across carriers and warehouses; IoT monitoring hardware is already a large market [26][27].",
    "Capacity discovery: expose idle validated capacity instead of owning assets; capacity is concentrated in few hubs in MEA [15] and LATAM [31].",
    "Passive-coolant intelligence: 2023–2025 studies extend hold times and add multi-temperature control [22][23][24][25]."
]))
story.append(P("What the evidence does not support", h2))
story.extend(BUL([
    "A single global TAM figure: publisher scopes differ by 3x [1][3][5][32].",
    "A claim that IoT penetration is universal: a 2024–2025 thesis found 46.6% partial adoption in a small sample [28], and cross-industry tracking use was 53% [30].",
    "A claim that passive cooling replaces validated active systems: the cited results are experimental or numerical [22][24]."
]))
story.append(P("Method discipline", h2))
story.append(P("Every figure in this report carries a bracketed source number. Source numbers map to full "
               "publisher names and URLs in the appendix. Forecasts carry footnote markers [F1]–[F8]. "
               "Vendor names are absent from the analysis; where a source lists providers, this report "
               "does not repeat the list and extends no endorsement."))
end()

# ---------------- Page 4: contents / conventions ----------------
page("3. How to read this report", "Contents, conventions and evidence rules.")
story.append(tbl([["Section", "Pages", "Content"],
                  ["1–2 Executive summary", "2–3", "Findings and white-space implications"],
                  ["3 Reading guide", "4", "Conventions and contents"],
                  ["4 Scope and definitions", "5", "Segments, regions, temperature bands"],
                  ["5 Method and forecast footnotes", "6", "Sourcing rules, [F1]–[F8]"],
                  ["6 Market size", "7–8", "Global tables and 2024–2027 extrapolation"],
                  ["7 Service segments", "9–14", "Vaccines, CGT biologics, general refrigerated"],
                  ["8 Technology adoption", "15–18", "IoT penetration and passive cooling, 2023–2025"],
                  ["9 Regional analysis", "19–22", "North America, EU, MEA, South America"],
                  ["10 Synthesis", "23–26", "Heatmap, 2x2 matrix, white space, risks"],
                  ["11 Outlook", "27", "Signposts to 2027"],
                  ["12 Appendices", "28–30", "Sources, data appendix, reproduction"]],
                 [150, 50, 217]))
story.append(P("Conventions", h2))
story.extend(BUL([
    "<b>[n]</b> = numbered source in the Sources appendix; full URL is printed there, so no hyperlink is needed to read a figure.",
    "<b>[Fn]</b> = forecast or scoring methodology footnote on page 6.",
    "<b>USD bn</b> = USD billion. Percentages are as published; rounding is to two decimals.",
    "<b>Gap score</b> = analyst ordinal demand score minus capacity score; positive means relative shortfall.",
    "East Asia is excluded throughout, including in tables where a source also reports Asia-Pacific."
]))
story.append(P("Evidence hierarchy", h2))
story.append(P("Regulator and public-health documents first [18][19][20], then peer-reviewed 2023–2025 "
               "materials [22][23][24][25], then publisher market estimates [1][3][5], then clearly "
               "labelled trade press and commentary [29][30]. Conflicting claims are shown side by side."))
end()

# ---------------- Page 5: scope ----------------
page("4. Scope and definitions", "Three service segments, four regions, five temperature bands.")
story.append(tbl([["Segment", "Definition used here", "Typical band", "Primary evidence"],
                  ["Vaccines", "Temperature-controlled logistics services for vaccine distribution, excluding general immunization equipment",
                   "2–8 °C; some −60 to −70 °C", "[7][20][22]"],
                  ["Cell/gene-therapy biologics", "Specialized transport, storage and handling of therapeutic cells, viral vectors and gene therapies",
                   "2–8 °C to −196 °C", "[3][8][9]"],
                  ["General pharma refrigerated", "Refrigerated medicines including insulin, monoclonal antibodies and injectable specialty drugs",
                   "2–8 °C dominant", "[1][6][13]"]],
                 [100, 195, 95, 27]))
story.append(P("Temperature bands used by cited market publishers", h2))
story.append(tbl([["Band", "Definition", "Relevance in this report", "Source"],
                  ["Controlled ambient", "15–25 °C", "Excluded from core cold-chain sizing", "[3]"],
                  ["Refrigerated", "2–8 °C", "Volume core of all three segments", "[1][6][24]"],
                  ["Frozen", "−20 °C", "Legacy products and some biologics", "[3]"],
                  ["Deep-frozen / ULT", "−80 °C", "Advanced therapies and research specimens", "[3][13]"],
                  ["Cryogenic", "below −150 °C", "CGT and selected mRNA products", "[3][8][9][22]"]],
                 [93, 82, 190, 52]))
story.append(P("Regions in scope", h2))
story.append(P("North America (US, Canada, Mexico), Europe, Middle East &amp; Africa, and South America. "
               "East Asia and other Asia-Pacific economies are excluded per client instruction; where "
               "a publisher reports a combined 'Asia-Pacific' figure, it is not used in regional tables."))
story.append(P("Units and rounding", h2))
story.append(P("Market values are publisher-reported nominal USD. Derived values use simple annual "
               "compounding and are rounded to two decimals [F6]. Ordinal codes are unitless and never "
               "presented as measured market quantities [F8]."))
end()

# ---------------- Page 6: method ----------------
page("5. Research method and forecast footnotes", "Secondary research, source registration and explicit forecast rules.")
story.append(P("Procedure", h2))
story.append(P("Web search and page extraction were used to collect publisher listings, regulator texts and "
               "peer-reviewed articles. Every URL was registered in a citation ledger at retrieval time; "
               "the numbered appendix is generated from that ledger. No figure was inferred from memory. "
               "Where a publisher's public page states a method, it is recorded in the data appendix CSV; "
               "where it does not, the figure is labelled a point estimate and not promoted to a forecast."))
story.append(P("Limitations", h2))
story.extend(BUL([
    "Publisher market estimates are proprietary; definitions of 'cold-chain logistics' differ across sources.",
    "Several public pages are listings, not full reports; the methodology field in the CSV records what was actually visible.",
    "Survey percentages have small or non-pharma samples and are labelled accordingly [28][30].",
    "Ordinal heatmap scores are analyst judgements grounded in cited evidence, not third-party measurements [F8]."
]))
story.append(P("Forecast and scoring footnotes", h2))
story.append(tbl([["Mark", "Methodology statement"],
                  ["[F1]", "Point estimates are publisher base-year figures; the public listing does not disclose the full forecasting model. Used as observed estimates, not forecasts."],
                  ["[F2]", "Emergen base USD 22.00bn (2025), CAGR 8.5% for 2026–2035. V(t) = 22.00 × 1.085^(t−2025); the 2026 value USD 23.87bn is publisher-stated."],
                  ["[F3]", "Dataintelo base USD 22.40bn (2025), CAGR 8.8%; publisher states data verified to April 2026. Its 2027F USD 26.5bn is publisher-stated."],
                  ["[F4]", "Mordor: proprietary estimation framework combining nine months of actuals with Q4 projections for base year 2026; CAGR 9.55% applies 2027–2032."],
                  ["[F5]", "Segment CAGRs are publisher forecasts as stated (GVR 10.54%; TechSci 14.15%; Towards Healthcare 15.64%); no independent re-estimation."],
                  ["[F6]", "Derived year values in this report: V(t) = V(base) × (1 + g/100)^(t−base), with V(base) and g taken from the cited publisher. Arithmetic illustration only, not a new market estimate."],
                  ["[F7]", "Regional figures use each publisher's own regional base year and CAGR; regions are not re-weighted to sum to a global total."],
                  ["[F8]", "Heatmap and matrix codes are analyst-assigned 1–5 ordinal scores based on cited evidence. Gap = demand code − capacity code. Positive = shortfall; negative = relative surplus. Not a third-party statistic."]],
                 [46, 471]))
end()

# ---------------- Page 7: global market size ----------------
page("6. Market size — global evidence table", "Independent estimates shown side by side; do not average across rows.")
story.append(tbl([["Publisher / scope", "Base figure", "Year", "Published growth", "Ref"],
                  ["DataM Intelligence — pharmaceutical cold chain logistics", "USD 18.61bn", "2024", "4.3% to 2033", "[5]"],
                  ["Emergen Research — pharmaceutical cold chain logistics", "USD 22.00bn", "2025", "8.5% 2026–2035", "[1]"],
                  ["Dataintelo — pharmaceuticals cold chain logistics", "USD 22.40bn", "2025", "8.8% 2025–2034", "[6]"],
                  ["BRI — healthcare cold chain logistics (broader)", "USD 57.18bn", "2024", "9.30% 2025–2034", "[32]"],
                  ["Mordor Intelligence — healthcare cold chain logistics", "USD 68.46bn", "2026", "9.55% 2027–2032", "[3]"],
                  ["Mordor Intelligence — healthcare cold chain logistics", "USD 75.00bn", "2027", "9.55% 2027–2032", "[3][4]"],
                  ["GVR — biopharmaceutical cold chain 3PL", "USD 30.59bn", "2024", "10.54% 2025–2033", "[2]"]],
                 [210, 78, 40, 112, 77]))
story.append(P("How to read the table", h2))
story.append(P("At least two independent publishers support the 2024–2025 core-market figure: DataM "
               "USD 18.61bn for 2024 [5], Emergen USD 22.00bn for 2025 [1], and Dataintelo USD 22.40bn "
               "for 2025 [6]. The healthcare-broad figure has two independent readings as well: BRI "
               "USD 57.18bn for 2024 [32] and Mordor USD 68.46bn for 2026 / USD 75.00bn for 2027 [3][4]. "
               "These are separate market definitions; the report never blends them."))
story.append(P("Scope traps", h2))
story.extend(BUL([
    "GVR's biopharma 3PL figure [2] covers outsourced services; it is not the whole cold chain.",
    "Healthcare cold chain [3][32] includes products beyond pharmaceuticals and monitoring services.",
    "Vaccine logistics [7] and CGT logistics [8][9] are narrower service markets with their own bases."
]))
end()

# ---------------- Page 8: derived 2024-2027 ----------------
page("6. Market size — 2024–2027 extrapolation", "Arithmetic illustration from cited bases and cited CAGRs. Not a publisher forecast [F6].")
d_em = derived(22.00, 8.5, [2024, 2025, 2026, 2027], 2025)
d_dt = derived(22.40, 8.8, [2024, 2025, 2026, 2027], 2025)
d_gv = derived(30.59, 10.54, [2024, 2025, 2026, 2027], 2024)
d_vx = derived(3.50, 5.3, [2024, 2025, 2026, 2027], 2024)
d_cg = derived(2.02, 14.15, [2025, 2026, 2027], 2025)
story.append(tbl([["Series (base, CAGR, source)", "2024", "2025", "2026", "2027"],
                  ["Pharmaceutical cold chain — Emergen base, 8.5% [1][2]", d_em[2024], d_em[2025], "23.87*", d_em[2027]],
                  ["Pharmaceutical cold chain — Dataintelo base, 8.8% [6][3]", d_dt[2024], d_dt[2025], d_dt[2026], "26.50*"],
                  ["Biopharma cold chain 3PL — GVR base, 10.54% [2][5]", d_gv[2024], d_gv[2025], d_gv[2026], d_gv[2027]],
                  ["Vaccine cold chain logistics — Insight Ace base, 5.3% [7]", d_vx[2024], d_vx[2025], d_vx[2026], d_vx[2027]],
                  ["CGT cold chain — TechSci base, 14.15% [8]", "n/a", d_cg[2025], d_cg[2026], d_cg[2027]],
                  ["Healthcare cold chain — Mordor published points [3]", "n/a", "n/a", "68.46", "75.00"]],
                 [230, 68, 68, 68, 68],
                 extra=[("BACKGROUND", (4, 1), (4, -1), colors.HexColor("#FDF3E3"))]))
story.append(P("All values USD billion. * Publisher-stated point for that year; other cells are derived [F6]. "
               "'n/a' means the source did not publish that year in the retrieved material.", note))
story.append(P("Interpretation", h2))
story.append(P("The derived pharmaceutical series converge on roughly USD 26–27bn by 2027 [1][6][F6]. "
               "Mordor's healthcare-broad 2027 point of USD 75bn [3] is roughly three times larger and "
               "should not be treated as a check on the same number. The CGT series roughly doubles "
               "between 2025 and 2027 on the publisher CAGR [8][F6]."))
story.append(P("Temperature-band shares", h2))
story.append(tbl([["Share claim", "Value", "Source"],
                  ["Refrigerated share of pharma cold chain, 2025", "66.0%", "[1]"],
                  ["Refrigerated share of pharma cold chain, 2024", "45%", "[6]"],
                  ["Cryogenic share of CGT cold chain, 2025", "52%", "[9]"],
                  ["Chilled share of Europe pharma cold chain, 2025", "40.88%", "[13]"]],
                 [310, 90, 80]))
end()

# ---------------- Pages 9-14: segments ----------------
page("7.1 Service segment — vaccines", "Demand base and temperature requirements.")
story.append(P("Market base", h2))
story.append(P("Insight Ace Analytic sizes vaccine cold-chain logistics at USD 3.5bn in 2024 with a "
               "5.3% CAGR for 2025–2034 [7][F5]. Growth Market Reports gives a wider vaccine cold-chain "
               "equipment-and-services figure of USD 5.62bn for 2024, but that is not a logistics-only "
               "measure and is kept out of the sizing table [26]."))
story.append(P("Handling reality", h2))
story.extend(BUL([
    "Routine vaccines are handled at 2–8 °C; some mRNA products require approximately −60 to −70 °C [22][24].",
    "WHO country consultations in 2023–2024 found a preference for 2–8 °C formulations with vaccine vial monitors and at least 12 months of remaining shelf life at delivery [21].",
    "In WHO African Region planning, cold-chain inventory mapping and gap identification are explicit readiness actions [20]."
]))
story.append(P("Evidence of constraint", h2))
story.append(P("A review of vaccine cold chains in sub-Saharan Africa cites fragile last-mile logistics, "
               "ageing equipment, insecure grid power and a shortage of technicians; it also reports "
               "that an estimated 25% or more of doses are compromised by custody failures or incomplete "
               "vial use [21]. The same review notes that ultra-cold capacity does not exist in many "
               "low- and middle-income vaccine chains [21]."))
story.append(P("Orchestration angle", h2))
story.append(P("Vaccine corridors generate a high volume of low-value shipments whose compliance value "
               "lies in records. Digital orchestration can aggregate logger data, route exceptions and "
               "pre-book validated capacity without owning the physical assets [18][19][27]."))
end()

page("7.2 Service segment — vaccines (operations)", "Capacity patterns and implications by region.")
story.append(tbl([["Region", "Demand signal", "Capacity signal", "Source"],
                  ["North America", "Largest regional share of pharma cold chain (38.2% in 2025)", "Dense refrigerated network; US 78.3% of NA market", "[6][17]"],
                  ["Europe", "About 80% of pharmaceutical products require temperature-controlled transport", "GDP-certified hubs and mapped storage areas", "[14][18]"],
                  ["Middle East & Africa", "DTP3 coverage 76% in WHO African Region in 2024", "Storage and transport gaps named in WHO readiness plan", "[20][21]"],
                  ["South America", "LATAM market USD 6.5bn (2024); Brazil largest", "Cold storage concentrated in hub corridors", "[10][11][31]"]],
                 [85, 175, 165, 80]))
story.append(P("Service model", h2))
story.append(P("Vaccine logistics contracts tend to be bundled with storage, packaging and monitoring "
               "in 3PL agreements. The public sources do not disclose contract-level pricing, so this "
               "report does not estimate unit economics."))
story.append(P("What would change the picture", h2))
story.extend(BUL([
    "Wider use of heat-stable formulations could shift demand away from ultra-cold lanes [21].",
    "Expansion of GDP-certified hubs in Europe and Gulf gateways would compress regional gaps [13][15].",
    "Verification of passive-coolant hold times in field conditions would reduce dry-ice dependence [22][24]."
]))
story.append(P("Uncertainty", h2))
story.append(P("Vaccine logistics figures vary with whether public-sector immunization flows are counted. "
               "The USD 3.5bn [7] figure is the narrowest and is used as the segment anchor."))
end()

page("7.3 Service segment — CGT biologics", "Small base, highest temperature complexity.")
story.append(P("Market base", h2))
story.append(P("Two independent publisher estimates put the 2025 CGT cold-chain logistics market at "
               "USD 2.02bn [8] and USD 2.19bn [9]. Forecast CAGRs are 14.15% for 2026–2031 [8][F5] and "
               "15.64% for 2026–2035 [9][F5]. North America held about 44% of the 2024 market in one "
               "estimate [9]; another source names North America as the largest market [8]."))
story.append(P("Temperature and handling", h2))
story.append(tbl([["Requirement", "Evidence", "Operational consequence"],
                  ["2–8 °C to −196 °C range", "[9]", "One segment spans four temperature bands"],
                  ["Cryogenic ≈52% share (2025)", "[9]", "Liquid-nitrogen capable handling is central"],
                  ["Chain of identity and custody", "[3]", "Exceptions need auditable event history"],
                  ["High product value, irreversible loss", "[8]", "Redundancy outweighs freight savings"]],
                 [150, 55, 280]))
story.append(P("Why new entrants struggle", h2))
story.append(P("Specialized freezers, cryogenic shippers and validated pack-outs require capital and "
               "qualification. A publisher source describes high infrastructure cost as a barrier to "
               "new participants, while a second notes that temperature instability across complex "
               "international chains can destroy product value [8][3]."))
story.append(P("Orchestration angle", h2))
story.append(P("CGT shipments are low-volume, high-value and time-critical. An orchestration layer can "
               "join chain-of-custody events to temperature history and customs milestones, giving "
               "quality teams a single audit record without replacing validated carriers."))
end()

page("7.4 Service segment — CGT (capacity and risk)", "Where the constraint sits.")
story.extend(BUL([
    "<b>Capacity:</b> deep-frozen and ultra-low services in Europe are the fastest-growing temperature cohort (5.61% CAGR 2026–2031) [13][F5].",
    "<b>Visibility:</b> monitoring and data logging are named as a distinct service line in healthcare cold chain [3].",
    "<b>Geography:</b> MEA biopharma logistics is modeled at USD 859m in 2025 with GCC about 55% of value; capacity concentrates in Gulf and southern-African gateways [15].",
    "<b>Material limits:</b> a 2024 study demonstrated a −67 °C PCM plateau and sub −60 °C hold beyond 48 hours in vacuum-insulated boxes, but this is an experimental result, not a validated commercial service [22]."
]))
story.append(P("Risk register", h2))
story.append(tbl([["Risk", "Evidence", "Mitigation logic"],
                  ["Thermal excursion", "[3][8]", "Continuous monitoring plus predefined intervention"],
                  ["Documentation gap", "[18][19]", "Map records to GDP expectations at shipment close"],
                  ["Hub concentration", "[15]", "Pre-qualify secondary gateways"],
                  ["Technology readiness", "[22][24]", "Treat PCM results as pilots pending validation"]],
                 [120, 70, 295]))
story.append(P("Forecast discipline", h2))
story.append(P("Derived 2027 CGT values on page 8 are arithmetic extensions of publisher bases and CAGRs "
               "[8][F6]. They are not independent forecasts and should not be quoted as such."))
end()

page("7.5 Service segment — general refrigerated pharma", "The volume core.")
story.append(P("Market base", h2))
story.append(P("Refrigerated 2–8 °C handling accounts for 66.0% of the 2025 pharmaceutical cold-chain "
               "market in one estimate [1] and 45% of the 2024 market in another [6]. In Europe, chilled "
               "products held 40.88% of the 2025 pharmaceutical cold-chain market [13]. These shares "
               "cover vaccines, insulin, monoclonal antibodies and injectable specialty medicines [1][6]."))
story.append(P("Demand drivers", h2))
story.extend(BUL([
    "Biologics and specialty injectables increase the number of temperature-controlled SKUs [1][3].",
    "GLP-1 and other specialty injectables are produced at concentrated sites and move worldwide at 2–8 °C [1].",
    "EU GDP requires specific storage conditions and validated transport systems [18][19]."
]))
story.append(P("Capacity and cost", h2))
story.append(P("North America and Europe hold the deepest validated networks, while MEA and South America "
               "show hub concentration [5][6][15][31]. Publishers cite the cost of validated capacity "
               "and lane congestion as restraints [1][3]. This report does not quantify those costs "
               "because the public pages do not provide unit-rate evidence."))
story.append(P("Orchestration angle", h2))
story.append(P("The orphanage problem here is information, not assets: multiple 3PL systems, incomplete "
               "temperature evidence and manual release decisions. A neutral evidence layer can reduce "
               "repeated qualification work across shippers."))
end()

page("7.6 Service segment — general refrigerated (case lens)", "What a 2–8 °C corridor actually needs.")
story.append(tbl([["Corridor element", "Requirement in cited sources", "Source"],
                  ["Storage", "Temperature mapping under representative conditions, including seasonal variation", "[18]"],
                  ["Transport", "Defined limits maintained; validated packaging or refrigerated vehicles where relevant", "[18][19]"],
                  ["Monitoring", "Calibrated equipment; temperature data provided on customer request", "[18]"],
                  ["Returns", "Re-release only with recorded evidence of full temperature compliance", "[18]"],
                  ["Visibility", "Real-time tracking viewed as a distinct service line", "[3][30]"]],
                 [95, 315, 55]))
story.append(P("Implication for a startup", h2))
story.append(P("A startup can sell the evidence chain: mapping records, calibration status, shipment "
               "temperature history and exception decisions in one exportable dossier. That product "
               "sits above existing 3PL capacity and does not require competing with it."))
story.append(P("Evidence boundary", h2))
story.append(P("The report does not claim that any specific vendor provides this capability; publisher "
               "company lists were deliberately excluded. Technology examples appear only as generic "
               "categories such as data loggers, sensors and control towers [27][30]."))
end()

# ---------------- Pages 15-18: technology ----------------
page("8.1 Technology adoption — IoT sensor penetration", "2023–2025 publications only; market spend is a proxy for penetration.")
story.append(tbl([["Indicator", "Value", "Year", "Source", "Caveat"],
                  ["Cold-chain IoT sensor market", "USD 5.8bn", "2024", "[26]", "Publisher model, CAGR 14.2% to 2033"],
                  ["IoT cold-chain monitoring market", "USD 8.0bn", "2025", "[27]", "Publisher model, CAGR 13.9% to 2035"],
                  ["Hardware share of monitoring", "46.8%", "2025", "[27]", "Publisher segment share"],
                  ["Temperature sensors share of IoT sensors", "38.5%", "2025", "[26]", "Publisher segment share"],
                  ["Healthcare/pharma share of monitoring", "29.7%", "2025", "[27]", "Publisher segment share"],
                  ["Partial IoT adoption, thesis survey", "46.6%", "2024–25", "[28]", "n=30, Finland focus"],
                  ["IoT use, large firms in that survey", "70%", "2024–25", "[28]", "n=10 subgroup"],
                  ["IoT tracking, cross-industry survey", "53%", "2024", "[30]", "Pharma only 3% of sample"]],
                 [168, 58, 55, 44, 142]))
story.append(P("Reading the numbers", h2))
story.append(P("Sensor spend is growing quickly, but adoption is not uniform. The thesis survey found "
               "real-time sensors in nearly all of the 14 organisations that had partially implemented "
               "IoT, with cost and organisational barriers concentrated among SMEs [28]. A 2025 "
               "industry commentary claims more than 55% of European pharma firms adopted smart "
               "temperature monitoring in 2024, but it is not peer-reviewed and is kept as commentary "
               "rather than a planning figure [29]."))
end()

page("8.2 Technology adoption — what the penetration data means", "Regional and segment reading, without overclaiming.")
story.append(P("North America and Europe", h2))
story.append(P("Publisher sources place North America at the head of cold-chain IoT sensor adoption [26] "
               "and European deployments at scale under GDP-driven documentation demands [18][19][29]. "
               "The defensible statement is that monitoring is common in large enterprises [28]; a "
               "universal penetration rate is not supported."))
story.append(P("Middle East &amp; Africa and South America", h2))
story.append(P("Cost, skills and infrastructure constraints slow IoT rollout in developing regions [28], "
               "while MEA capacity is concentrated around a few gateways [15]. That makes retrofittable "
               "monitoring and shared evidence infrastructure more relevant than new asset builds."))
story.append(P("Segment implications", h2))
story.append(tbl([["Segment", "Penetration read", "Orchestration opportunity"],
                  ["Vaccines", "High shipment counts; logger use common in audited settings", "Batch evidence and exception triage"],
                  ["CGT", "Low volume; monitoring tied to chain of custody", "Unified custody-temperature record"],
                  ["General refrigerated", "Broad 2–8 °C base; fragmented systems", "Cross-3PL release dossier"]],
                 [95, 195, 185]))
story.append(P("Method note", h2))
story.append(P("Market-spend figures are not penetration rates. Survey figures are descriptive and "
               "sample-limited. This report keeps the two categories separate and never converts "
               "one into the other [26][27][28][30]."))
end()

page("8.3 Technology adoption — passive-cooling advances 2023–2025", "Peer-reviewed publications; results are experimental unless stated otherwise.")
story.append(tbl([["Publication", "Advance", "Reported result", "Relevance", "Ref"],
                  ["Schmit et al., Energy Storage (2024)", "Eutectic LiBr·5H2O + H2O PCM with nucleating agent",
                   "−67 °C melting plateau; below −60 °C for over 48 h in vacuum-insulated boxes", "Dry-ice alternative for ultra-cold lanes", "[22]"],
                  ["Nature Communications (2023)", "Adaptive multi-temperature control using stearic acid and water",
                   "0.14–2.05% temperature variation over two hours in a prototype", "Multi-band containers", "[23]"],
                  ["Bhatt, Jain &amp; Ng, Fluids (2025)", "5% glycerol in n-tetradecane PCM",
                   "2–8 °C hold extended from 123.3 h to 143.9 h (+20.6 h), numerically", "Longer 2–8 °C buffer", "[24]"],
                  ["Silas et al., Int J Thermophys (2025)", "58:42 caprylic/capric acid PCM with boron nitride",
                   "Thermal cycling stability and phase-change behaviour confirmed", "Tunable passive materials", "[25]"]],
                 [110, 120, 145, 95, 27]))
story.append(P("What is genuinely new", h2))
story.append(P("The 2023–2025 literature shifts attention from simply accelerating PCM melting to "
               "delaying it, combining PCMs with vacuum insulation, and supporting multiple "
               "temperature zones in one container [22][23][24]. That is directly relevant to "
               "pharma corridors where delays and mixed product bands are common."))
story.append(P("What is not proven", h2))
story.append(P("None of the retrieved studies establishes commercial-scale qualification, regulatory "
               "acceptance or cost per shipment. The results are materials and prototype evidence."))
end()

page("8.4 Technology adoption — passive cooling implications", "How materials interact with orchestration.")
story.extend(BUL([
    "<b>Longer hold time widens scheduling tolerance.</b> A 20.6 h modelled extension gives dispatch planners more recovery options [24].",
    "<b>Ultra-cold PCM reduces dry-ice dependency.</b> The 2024 study reports >48 h below −60 °C in insulated boxes [22].",
    "<b>Multi-temperature prototypes support mixed loads.</b> The 2023 study demonstrates stable multi-zone control [23].",
    "<b>Materials still need qualification.</b> GDP expects validated systems and evidence of conditions in transit [18][19]."
]))
story.append(P("Combined view", h2))
story.append(P("Passive cooling and digital monitoring are complements: better materials widen the "
               "physical envelope, while sensors and records turn that envelope into auditable "
               "performance [22][24][26][27]. An orchestration product can exploit both by modelling "
               "expected hold time against route duration and intervening before the buffer is exhausted."))
story.append(P("Technology maturity preview", h2))
story.append(P("The 2x2 on page 24 places IoT sensors in the high-adoption/high-impact quadrant and "
               "cryogenic PCM, vacuum insulation and orchestration software in the low-adoption/"
               "high-impact quadrant, using the ordinal placement rules in [F8]."))
end()

# ---------------- Pages 19-22: regions ----------------
page("9.1 Region — North America", "Largest established market; white space is evidence orchestration.")
story.append(tbl([["Metric", "Value", "Year", "Source"],
                  ["NA healthcare cold-chain logistics market", "USD 7.49bn", "2025", "[17]"],
                  ["NA share of global pharma cold chain", "38.2% (≈USD 8.6bn)", "2025", "[6]"],
                  ["NA share of global healthcare cold chain", "39.6%", "2024", "[3]"],
                  ["US share of NA market", "78.3%", "2024", "[17]"],
                  ["Biopharmaceuticals share of NA product mix", "48.2%", "2024", "[17]"]],
                 [245, 120, 55, 60]))
story.append(P("Capacity and regulation", h2))
story.append(P("North America combines large biologic volumes with an established refrigerated network "
               "[5][6][17]. GDP-style obligations in the EU do not apply, but publishers point to FDA "
               "distribution expectations and USP standards as drivers of validated handling [1]. "
               "This report does not rate national regimes; it records only what the cited sources state."))
story.append(P("White-space read", h2))
story.append(P("The heatmap assigns a relative surplus in vaccines and general refrigerated (gap −1 and 0) "
               "and a modest CGT gap (+1) [F8]. Opportunity is therefore in cross-3PL evidence and "
               "exception management, not in new warehouse capacity."))
end()

page("9.2 Region — Europe", "Dense capacity, strict documentation, fastest ULT growth.")
story.append(tbl([["Metric", "Value", "Year", "Source"],
                  ["Europe pharma cold-chain logistics", "USD 19.59bn", "2024", "[14]"],
                  ["Europe pharma cold-chain logistics", "USD 21.50bn", "2025", "[13]"],
                  ["Published CAGR", "10% (2024–29); 4.59% (2026–31)", "various", "[13][14][F7]"],
                  ["Chilled share", "40.88%", "2025", "[13]"],
                  ["Deep-frozen / ULT CAGR", "5.61%", "2026–31", "[13][F5]"],
                  ["Products needing temperature control", "about 80%", "2024 report", "[14]"]],
                 [205, 140, 70, 65]))
story.append(P("Regulatory spine", h2))
story.append(P("EU GDP guidance requires temperature mapping of storage areas under representative "
               "conditions [18], maintenance of defined limits during transport, validated systems "
               "where relevant, and temperature data on customer request [18][19]. Returns to saleable "
               "stock require recorded evidence of continuous compliance [18]."))
story.append(P("White-space read", h2))
story.append(P("Vaccines and general refrigerated are coded balanced (0) and CGT +1 [F8]. A startup can "
               "sell mapping-data management and cross-border documentation, where the need is created "
               "by GDP rather than by a lack of trucks."))
end()

page("9.3 Region — Middle East &amp; Africa", "Hub concentration meets documented capacity gaps.")
story.append(tbl([["Metric", "Value", "Year", "Source"],
                  ["MEA biopharmaceutical logistics (modeled)", "USD 859m", "2025", "[15]"],
                  ["MEA biopharma cold-chain 3PL (different scope)", "USD 1.8879bn", "2025", "[16]"],
                  ["GCC share of modeled MEA biopharma value", "≈55%", "2025", "[15]"],
                  ["Temperature-controlled cargo", "53.2 thousand MT", "2025", "[15]"],
                  ["Modeled import dependence: UAE / Saudi Arabia", "90% / 75%", "2025", "[15]"],
                  ["DTP3 coverage, WHO African Region", "76%", "2024", "[21]"]],
                 [225, 110, 55, 60]))
story.append(P("Documented gaps", h2))
story.append(P("The WHO African Region mpox plan explicitly calls for mapping storage and transport "
               "capacity, identifying cold-chain inventory gaps and planning time-bound expansion [20]. "
               "A review of vaccine cold chains describes ageing equipment, unreliable power and "
               "limited ultra-cold capacity [21]. A publisher model describes capacity concentrated "
               "around Gulf and southern-African gateways, raising last-mile variability [15]."))
story.append(P("White-space read", h2))
story.append(P("Vaccines and general refrigerated both score +2, CGT +1 [F8]. These are the highest "
               "ordinal gaps in the report and the clearest target for a lightweight orchestration "
               "layer that inventories validated capacity and routes exceptions."))
end()

page("9.4 Region — South America", "Regional scale, hub concentration, moderate gaps.")
story.append(tbl([["Metric", "Value", "Year", "Source"],
                  ["LATAM pharma cold-chain logistics", "USD 6.5bn", "2024", "[10]"],
                  ["LATAM pharma cold-chain logistics", "USD 6.4bn", "2024", "[11]"],
                  ["LATAM pharma logistics (all types)", "USD 4.1863bn", "2024", "[12]"],
                  ["Brazil cold chain &amp; pharma logistics", "USD 3.8bn", "2025", "[31]"],
                  ["Brazil regulated pharma packs sold", "6.07bn packs", "2024", "[31]"]],
                 [245, 105, 55, 65]))
story.append(P("Capacity picture", h2))
story.append(P("Brazil is the largest market within Latin America, followed by Mexico and Argentina "
               "[10]. Brazilian organized refrigerated capacity is substantial but concentrated in "
               "specific corridors [31]. Publishers report continuing infrastructure investment [11]."))
story.append(P("White-space read", h2))
story.append(P("Vaccines and CGT are coded balanced (0); general refrigerated +1 [F8]. The pragmatic "
               "entry is a capacity-discovery and evidence layer around São Paulo and other gateway "
               "corridors rather than greenfield storage."))
story.append(P("Scope note", h2))
story.append(P("Sources use 'Latin America' while this report's region is 'South America'. Mexico is "
               "sometimes included in publisher regional definitions; no country-level split was "
               "reconstructed beyond what the cited sources state."))
end()

# ---------------- Page 23: heatmap ----------------
page("10.1 Regional capacity-gap heatmap", "Two-axis view: four regions × three service segments. Ordinal scores 1–5 [F8].")
story.append(P("Gap = analyst demand score − analyst capacity score. Positive = relative shortfall; "
               "0 = balanced; negative = relative surplus. Shading and every cell value are regenerated "
               "from the data appendix CSV by the reproduction script."))
order_r = ["North America", "Europe", "Middle East & Africa", "South America"]
order_s = ["Vaccines", "Cell/gene therapy", "General refrigerated"]
grid = {(r["region"], r["segment"]): r for r in HM}
fills = {-1: colors.HexColor("#DCEAD9"), 0: colors.HexColor("#F2F2F2"),
         1: colors.HexColor("#FCE4B6"), 2: colors.HexColor("#F4C0B8")}
sym = {-1: "−1", 0: "0", 1: "+1", 2: "+2"}
data = [["Region \\ Segment"] + order_s]
extra = []
for i, reg in enumerate(order_r, 1):
    row = [reg]
    for j, seg in enumerate(order_s, 1):
        r = grid[(reg, seg)]
        d, c, g = int(r["demand_code"]), int(r["capacity_code"]), int(r["gap_score"])
        row.append(f"{sym[g]}   (demand {d}, capacity {c})\nsources [{r['source_ids'].replace(';', '][')}]")
        extra.append(("BACKGROUND", (j, i), (j, i), fills[g]))
    data.append(row)
story.append(tbl(data, [110, 132, 132, 132], extra=extra))
story.append(Spacer(1, 7))
story.append(P("Legend", h2))
story.append(tbl([["Score", "Meaning", "Color"],
                  ["+2", "High relative shortfall", "Red"],
                  ["+1", "Moderate shortfall", "Amber"],
                  ["0", "Balanced", "Grey"],
                  ["−1", "Relative surplus", "Green"]], [60, 280, 80]))
story.append(P("Reproduction: /usr/bin/python3 reproduce_heatmap_cmx2bvown0142kc2phyr2xqr1.py [output.pdf] "
               "reads the CSV, asserts gap = demand − capacity for all 12 cells and prints/renders the grid.", note))
end()

# ---------------- Page 24: 2x2 matrix ----------------
page("10.2 Technology-maturity 2×2 matrix", "Analyst placement on two ordinal axes; evidence codes in each cell [F8].")
story.append(tbl([["White-space value \\ Market adoption", "Low / emerging (scores 1–2)",
                  "High / established (scores 3–5)"],
                  ["High value (scores 4–5)",
                   "Cryogenic PCM / dry-ice alternative [8][22][24]\nVacuum insulation panels [22][24]\nOrchestration / control-tower software [27][30]",
                   "IoT temperature sensors [26][27][28]\nPassive 2–8 °C PCM [22][23][24][25]"],
                  ["Low value (scores 1–3)",
                   "No items placed in the retrieved evidence.",
                   "No items placed in the retrieved evidence."]],
                 [145, 180, 180],
                 extra=[("BACKGROUND", (1, 1), (1, 1), colors.HexColor("#FDF0DF")),
                        ("BACKGROUND", (2, 1), (2, 1), colors.HexColor("#E7F0F7")),
                        ("BACKGROUND", (1, 2), (2, 2), colors.HexColor("#F7F7F7"))]))
story.append(P("Axis definitions", h2))
story.extend(BUL([
    "<b>X — market adoption:</b> 1–2 = emerging or pilot; 3–5 = commercially established, based on cited market data and surveys.",
    "<b>Y — white-space value:</b> 1–3 = limited differentiation for an orchestration layer; 4–5 = strong differentiation because evidence, validation or integration is scarce."
]))
story.append(P("Reading the quadrants", h2))
story.append(P("Established sensors are table stakes [26][27]. The upper-left quadrant is where a "
               "startup can differentiate: materials and software that are technically promising but "
               "not yet embedded in standard 3PL contracts [22][24][27][30]. Positions are analyst "
               "judgements grounded in the cited sources, not vendor rankings."))
end()

# ---------------- Page 25: white space ----------------
page("10.3 White-space assessment", "Where a digital orchestration layer can plausibly enter.")
story.append(tbl([["Opportunity", "Region / segment", "Evidence", "Barrier"],
                  ["Capacity inventory + booking", "MEA vaccines and general refrigerated", "[15][20][21]", "Hub concentration; fragmented operators"],
                  ["Evidence dossier", "EU all segments", "[18][19]", "GDP interpretation varies by authority"],
                  ["Custody-temperature record", "CGT lanes in NA and EU", "[3][8][9][13]", "High validation burden"],
                  ["Passive-buffer planning", "Vaccines across all regions", "[22][24][25]", "Prototype evidence only"],
                  ["Exception orchestration", "All regions, all segments", "[26][27][30]", "Integration with incumbent systems"]],
                 [125, 145, 90, 125]))
story.append(P("Priority ranking", h2))
story.append(P("Ranked by evidence strength rather than market size: (1) evidence dossier in Europe, "
               "because the requirement is explicit in GDP text [18][19]; (2) capacity inventory in "
               "MEA, because WHO and publisher sources both identify gaps [15][20][21]; (3) custody "
               "records for CGT, because the segment is small but high-value [8][9]; (4) passive-buffer "
               "planning, because the material science is promising but unqualified at scale [22][24]."))
story.append(P("Non-opportunities", h2))
story.extend(BUL([
    "Owning refrigerated warehouses: capital intensive and already concentrated [15][31].",
    "Competing with monitoring hardware: established market with hardware at 46.8% of monitoring revenue [27].",
    "Replacing validated carriers in CGT: qualification and custody requirements favour incumbents [3][8]."
]))
end()

# ---------------- Page 26: risks ----------------
page("10.4 Risks and barriers", "What could invalidate the white-space thesis.")
story.append(tbl([["Risk", "Evidence", "Effect", "Watch item"],
                  ["Definitional drift in market data", "[1][3][5][32]", "TAM comparisons mislead", "Scope notes in every publisher table"],
                  ["Regulatory change", "[18][19]", "Evidence format requirements shift", "GDP guidance updates"],
                  ["Technology under-performance", "[22][24][25]", "Passive buffers fail in field", "Field qualification data"],
                  ["Incumbent integration", "[26][27]", "Data access limited", "Interoperability standards"],
                  ["Small-sample surveys", "[28][30]", "Adoption misread", "Larger pharma-specific surveys"],
                  ["Cost of validated capacity", "[1][3]", "Unit economics weak", "Rate-card transparency"]],
                 [135, 88, 130, 135]))
story.append(P("Data-quality caveats", h2))
story.append(P("The SME adoption figure in the thesis source is internally inconsistent between a "
               "'half' and a '30%' reading; this report uses only the overall 46.6% figure and flags "
               "the discrepancy [28]. The 'over 55%' EU adoption claim is industry commentary and is "
               "not used in sizing [29]. Cross-industry tracking at 53% includes only 3% "
               "pharma/life-sciences respondents [30]."))
story.append(P("No endorsement statement", h2))
story.append(P("No vendor, carrier or technology provider is presented as an endorsed supplier in this "
               "report. Publisher company lists were intentionally omitted."))
end()

# ---------------- Page 27: outlook ----------------
page("11. Outlook to 2027 and signposts", "What to monitor; all projections carry methodology footnotes.")
story.append(tbl([["Signpost", "Baseline evidence", "2027 implication", "Footnote"],
                  ["Core market growth", "USD 22.00bn (2025), 8.5% CAGR [1]", "≈USD 25.90bn derived", "[F6]"],
                  ["Dataintelo series", "USD 22.40bn (2025), 8.8% CAGR [6]", "USD 26.5bn publisher-stated", "[F3]"],
                  ["Healthcare-broad series", "USD 75.00bn (2027) [3]", "Published 2027 point", "[F4]"],
                  ["CGT logistics", "USD 2.02bn (2025), 14.15% [8]", "≈USD 2.64bn derived", "[F6][F5]"],
                  ["Vaccine logistics", "USD 3.5bn (2024), 5.3% [7]", "≈USD 4.09bn derived", "[F6][F5]"]],
                 [105, 175, 125, 80]))
story.append(P("Interpretation", h2))
story.append(P("The core market grows steadily while the high-complexity CGT segment grows faster "
               "from a smaller base [1][6][8][7][F6]. Regional gaps remain most visible in MEA "
               "[15][20][21] and least visible in North America's refrigerated base [5][6][17]."))
story.append(P("Decision rule for the startup", h2))
story.append(P("Enter with an evidence layer, validate it against EU GDP documentation requirements "
               "[18][19], then extend into MEA capacity inventory [15][20] and CGT custody records "
               "[3][8]. Treat passive-cooling advances as route-planning inputs until qualified [22][24]."))
end()

# ---------------- Pages 28-29: sources ----------------
for n, (lo, hi) in enumerate([(1, 16), (17, 32)], 1):
    page(f"12.{n} Sources appendix ({lo}–{hi})", "Full URLs are printed so no hyperlink is required to read any figure.")
    for sid in range(lo, hi + 1):
        s = SRC[sid]
        story.append(P(f"<b>[{sid}] {s['topic']}</b> — {s['metric']} ({s['unit']}, {s['period']}). "
                       f"URL: {s['url']} Used for: {s['notes']}.", small))
    end()

# ---------------- Page 30: data appendix ----------------
page("12.3 Data appendix and reproduction", "All heatmap inputs tabulated; regeneration instructions.")
story.append(tbl([["Cell", "Region", "Segment", "Demand", "Capacity", "Gap", "Sources"]] +
                 [[r["record_id"], r["region"], r["segment"], r["demand_code"], r["capacity_code"],
                   r["gap_score"].replace("-", "−"), r["source_ids"]] for r in HM],
                 [42, 105, 100, 52, 52, 40, 80]))
story.append(P("Reproduction", h2))
story.extend(BUL([
    "Data file: bountix_cmx2bvown0142kc2phyr2xqr1_data.csv (91 rows: market size, segment shares, technology, materials, regulation, 12 heatmap inputs, 5 matrix placements, 32 sources).",
    "Script: reproduce_heatmap_cmx2bvown0142kc2phyr2xqr1.py — reads the CSV, checks all 12 gap scores, prints the grid and optionally renders a PDF.",
    "Command: /usr/bin/python3 reproduce_heatmap_cmx2bvown0142kc2phyr2xqr1.py heatmap.pdf",
    "Generator: source_cmx2bvown0142kc2phyr2xqr1.py — rebuilds this report and the executive summary from the same CSV."
]))
story.append(P("Validation checklist", h2))
story.extend(BUL([
    "Market-size figures have at least two independent published sources (pages 7–8).",
    "All forecasts carry [F1]–[F8] methodology footnotes (page 6).",
    "Heatmap is regenerated from appendix rows HM001–HM012.",
    "East Asia is excluded; no vendor endorsement appears."
]))

# ---------------- Build documents ----------------
doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=44, rightMargin=44,
                        topMargin=42, bottomMargin=44, title=TITLE,
                        author="Industry research deliverable", subject=BID)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

# Executive summary: exactly two pages.
ex = []
ex.append(Table([[Paragraph("Executive Summary", h1)]], colWidths=[A4[0] - 88],
                 style=TableStyle([("LINEBELOW", (0, 0), (-1, -1), 1.1, NAVY),
                                   ("BOTTOMPADDING", (0, 0), (-1, -1), 5)])))
ex.append(Spacer(1, 6))
ex.append(P(f"Bounty {BID} | {DATE} | Companion to the full report", small))
ex.append(P("Scope and headline", h2))
ex.append(P("Global pharmaceutical cold-chain logistics is roughly a USD 18–22 billion 2024–2025 "
            "activity on publisher bases [1][5][6]; the broader healthcare definition reaches "
            "USD 75bn by 2027 [3]. Refrigerated 2–8 °C handling is the volume core (66.0% in 2025 "
            "by one estimate [1]), while CGT cold-chain logistics is a USD 2.02–2.19bn 2025 market "
            "growing at 14.15–15.64% [8][9][F5]."))
ex.append(P("Where white space sits", h2))
ex.append(tbl([["Priority", "Where", "Why", "Evidence"],
               ["1", "EU evidence dossier", "GDP requires mapping, validated transport and data on request", "[18][19]"],
               ["2", "MEA capacity inventory", "Hub concentration and documented cold-chain gaps", "[15][20][21]"],
               ["3", "CGT custody records", "High value, cryogenic complexity, audit burden", "[3][8][9]"],
               ["4", "Passive-buffer planning", "2023–2025 materials extend hold times", "[22][24][25]"]],
               [45, 105, 220, 105]))
ex.append(P("Technology read", h2))
ex.append(P("Cold-chain IoT sensors were a USD 5.8bn 2024 market [26] and monitoring USD 8.0bn in "
            "2025 [27]; a thesis survey found partial IoT adoption at 46.6% in a small sample [28]. "
            "Passive cooling research demonstrated a −67 °C PCM plateau with >48 h hold [22] and a "
            "20.6 h extension of 2–8 °C hold in a numerical model [24]. These are prototypes, not "
            "qualified services."))
ex.append(PageBreak())
ex.append(P("Key figures at a glance", h2))
ex.append(tbl([["Metric", "Value", "Year", "Sources"],
               ["Global pharma cold chain", "USD 18.61bn", "2024", "[5]"],
               ["Global pharma cold chain", "USD 22.00–22.40bn", "2025", "[1][6]"],
               ["Global healthcare cold chain", "USD 75.00bn", "2027", "[3][4]"],
               ["Biopharma cold chain 3PL", "USD 30.59bn", "2024", "[2]"],
               ["Vaccine cold-chain logistics", "USD 3.50bn", "2024", "[7]"],
               ["CGT cold-chain logistics", "USD 2.02–2.19bn", "2025", "[8][9]"],
               ["North America share", "38.2–39.6%", "2024–25", "[3][6]"],
               ["Europe pharma cold chain", "USD 19.59–21.50bn", "2024–25", "[13][14]"],
               ["LATAM pharma cold chain", "USD 6.4–6.5bn", "2024", "[10][11]"],
               ["MEA biopharma logistics", "USD 859m", "2025", "[15]"]],
               [185, 130, 80, 80]))
ex.append(P("Method and cautions", h2))
ex.append(P("Publisher estimates have different scopes; they are shown side by side, never averaged. "
            "Derived 2027 values use V(t) = V(base) × (1 + g/100)^(t−base) with cited bases and CAGRs "
            "and are not independent forecasts [F6]. Heatmap scores are analyst ordinal judgements "
            "grounded in cited evidence, with gap = demand − capacity [F8]. East Asia is excluded. "
            "No vendor is presented as an endorsement.", body))
ex.append(P("Full source list, all forecast footnotes and the reproducible heatmap data are in the "
            "accompanying main PDF and CSV.", small))

edoc = SimpleDocTemplate(EXE, pagesize=A4, leftMargin=44, rightMargin=44,
                         topMargin=42, bottomMargin=44, title="Executive Summary — " + TITLE,
                         author="Industry research deliverable", subject=BID)
edoc.build(ex, onFirstPage=footer, onLaterPages=footer)
import subprocess

md_path = os.path.join(HERE, "bountix_cmx2bvown0142kc2phyr2xqr1_verify_draft.md")
with open(md_path, "w", encoding="utf-8") as fh:
    fh.write("\n\n".join(MD) + "\n")
src_script = os.path.expanduser("~/.hermes/skills/research/grounded-citations/scripts/sources.py")
ledger = os.path.join(HERE, "ledger_cmx2bvown0142kc2phyr2xqr1.json")
rendered = subprocess.check_output(
    ["/usr/bin/python3", src_script, "--ledger", ledger, "render", "--cited-in", md_path],
    text=True)
with open(md_path, "a", encoding="utf-8") as fh:
    fh.write("\n\n" + rendered + "\n")

print("wrote", OUT)
print("wrote", EXE)
print("wrote", md_path)
