#!/usr/bin/python3
"""Reproduce the solid-state battery readiness report and companion files.

Reads the auditable dataset JSON in the same directory. Uses only stdlib +
reportlab, openpyxl and pypdf. No network calls, no credentials, no uploads.
"""
import csv
import json
import os
from collections import Counter

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.graphics.shapes import Drawing, Rect, String, Line, PolyLine
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
BID = "cmx29qul3012fkc2pzfb7ajt4"
TITLE = "Research report: global solid-state battery manufacturing readiness and commercialization timelines 2025-2030"
DATE = "2026-11-29"
PDF_PATH = os.path.join(HERE, f"bountix_{BID}.pdf")
XLSX_PATH = os.path.join(HERE, f"bountix_{BID}_companies.xlsx")
DIGEST_PATH = os.path.join(HERE, f"bountix_{BID}_digest.txt")
CSV_PATH = os.path.join(HERE, f"bountix_{BID}_timeline_dataset.csv")
DATA_PATH = os.path.join(HERE, f"bountix_{BID}_dataset.json")

D = json.load(open(DATA_PATH, encoding="utf-8"))
SOURCES = D["sources"]
COMPANIES = D["companies"]
PACKERS = D["pack_integrators"]
TIMELINE = D["timeline"]
SRC = {s["n"]: s for s in SOURCES}


def cite(nums):
    return "".join(f"[{n}]" for n in nums)


# ---------------------------------------------------------------- styles
ss = getSampleStyleSheet()
NAVY = colors.HexColor("#14283f")
BLUE = colors.HexColor("#1f5c8b")
LIGHT = colors.HexColor("#eef3f8")
GREY = colors.HexColor("#52606d")
body = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.1,
                      leading=12.9, alignment=TA_JUSTIFY, spaceAfter=5, textColor=colors.black)
small = ParagraphStyle("small", parent=body, fontSize=7.4, leading=9.6, alignment=TA_LEFT)
tinier = ParagraphStyle("tinier", parent=body, fontSize=6.3, leading=7.6, spaceAfter=0)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17,
                    leading=21, textColor=NAVY, spaceAfter=9)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                    leading=14, textColor=BLUE, spaceBefore=6, spaceAfter=5)
cover_title = ParagraphStyle("ct", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=23,
                             leading=29, textColor=NAVY, alignment=TA_LEFT)
cover_sub = ParagraphStyle("cs", parent=body, fontSize=12, leading=17, textColor=GREY)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(GREY)
    canvas.drawString(20 * mm, 287 * mm, "Solid-state battery manufacturing readiness 2025-2030")
    canvas.drawRightString(190 * mm, 287 * mm, f"{DATE}  |  {BID}")
    canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
    canvas.line(20 * mm, 285 * mm, 190 * mm, 285 * mm)
    canvas.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
    canvas.drawString(20 * mm, 10 * mm, "Analyst report - source-cited; estimates labelled")
    canvas.drawRightString(190 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def make_doc():
    doc = BaseDocTemplate(PDF_PATH, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                          topMargin=20 * mm, bottomMargin=18 * mm, title=TITLE,
                          author="Independent research", subject=BID)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=header_footer)])
    return doc


def table(data, widths, font=7.5, header_bg=NAVY, align_left_cols=(0,)):
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    st = [("BACKGROUND", (0, 0), (-1, 0), header_bg),
          ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
          ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
          ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
          ("FONTSIZE", (0, 0), (-1, -1), font),
          ("LEADING", (0, 0), (-1, -1), font + 1.8),
          ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b8c4d0")),
          ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
          ("LEFTPADDING", (0, 0), (-1, -1), 3),
          ("RIGHTPADDING", (0, 0), (-1, -1), 3),
          ("TOPPADDING", (0, 0), (-1, -1), 2.5),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]
    t.setStyle(TableStyle(st))
    return t


def P(txt, style=body):
    return Paragraph(txt, style)


# ---------------------------------------------------------------- narrative
PROFILES = {
"QuantumScape": [
 "QuantumScape is a US cell developer using a ceramic separator with an anode-free lithium-metal design. It began low-volume B0 production of QSE-5 cells and shipped them for automotive testing in 2024, with 844 Wh/L cited in its SEC-filed shareholder letter [3].",
 "The Cobra separator heat-treatment process replaced the older Raptor baseline in June 2025, which the company describes as the enabling step for higher-rate separator output [1][2]. Cobra-based QSE-5 cells were shipped to Volkswagen Group in 2025 and the Eagle Line pilot line was installed that year [1].",
 "In 2026 the company inaugurated Eagle Line and announced a Muehlbauer partnership for a 100 MWh cell line, described as the first commercial-scale QS production line, with start-up targeted for 2028 [4]. Volume is still at sample/pilot level; no cells-per-month figure is disclosed in the reviewed filings.",
 "QS uses a licensing model with PowerCo: an initial non-exclusive right to 40 GWh/year with an option for 80 GWh, subsequently expanded by 5 GWh [5][6]. Equipment and materials partners named in company materials include Murata, Corning and Muehlbauer [4].",
 "Analyst estimate: the 100 MWh line is a bridge, not GWh mass production; the commercialization curve for QS therefore stays in pilot/pre-production through 2028, with GWh output dependent on licensee execution."
],
"Solid Power": [
 "Solid Power develops sulfide solid electrolyte and licenses cell technology. Its FY2025 Form 10-K states that electrolyte is produced on two batch pilot lines in Colorado and cells on pre-pilot and pilot lines; the electrolyte uses lithium sulfide and other inputs [7].",
 "The SK On line installation agreement reached factory acceptance testing in 2025 and site acceptance testing was completed by May 2026 [8][9]. A three-way joint evaluation agreement with Samsung SDI and BMW was announced in October 2025 [9].",
 "MOBIUS, a continuous electrolyte pilot line at Thornton, Colorado, began commissioning in 2026. The company says the line adds 45 tonnes/year and takes total pilot electrolyte capacity at SP2 to roughly 75 tonnes/year [10]. This is electrolyte tonnage, not cell GWh.",
 "BMW put large-format Solid Power ASSB cells into an i7 test vehicle in 2025, with cell expansion and operating pressure among the integration variables under study [12]. SK On is the lead Asian cell-line partner, with 2029 commercialization reported in Korean trade coverage [11][28].",
 "Analyst estimate: electrolyte pilot tonnage supports qualification and sample programs; it does not by itself demonstrate multi-GWh cell manufacturing."
],
"Factorial Energy": [
 "Factorial fields two distinct platforms. FEST is a solid-state/hybrid electrolyte system designed to reuse much of a conventional lithium-ion line; Solstice is a sulfide-based all-solid-state platform developed with Mercedes-Benz [35][37].",
 "Stellantis and Factorial validated 77 Ah automotive-size FEST cells at 375 Wh/kg, with 15-90% charging in 18 minutes and 600-plus cycles, and planned a demonstration fleet for 2026 [36].",
 "The Q3 2026 SEC-filed shareholder letter reports first commercial aerospace revenue, a Mitsui Kinzoku joint development agreement for Solstice, an SK On memorandum, FEST line expansion due by end-2027 and Solstice expansion by end-2028 [35].",
 "Manufacturing dependencies include US pilot lines, a prototype and line-validation site in Cheonan, South Korea, and equipment partners such as Philenergy [35][54]. The company reported >85% pilot-line yield as its own claim; this is not independently verified here [35].",
 "Analyst estimate: FEST vehicle programs were at demonstration-fleet stage in 2026; Solstice all-solid-state volume remains a later-decade program."
],
"SES AI": [
 "SES AI is included as a hybrid lithium-metal cell maker rather than a pure all-solid-state producer. Its FY2025 shareholder letters describe lithium-metal cells, electrolyte discovery and a B-sample line at Chungju, South Korea [38][39].",
 "Site acceptance testing of the B-sample line with an automotive OEM was completed in 2025, and the company expected to start commercial electrolyte supply in 2026 [39]. Hyundai and Kia had previously entered the next phase of a joint development agreement for B-samples [40].",
 "The company has said it will convert the Chungju EV B-sample line to NDAA-compliant drone cells and sought additional Southeast Asian capacity [38]. No ASSB mass-production date is stated in the reviewed materials.",
 "Analyst estimate: because the electrolyte system is hybrid, SES AI is scored separately from pure all-solid-state readiness; its relevance here is as a supply-chain and B-sample comparator."
],
"Toyota Motor": [
 "Toyota and Idemitsu agreed in 2023 to develop mass-production technology for sulfide solid electrolytes and to build a supply chain, targeting commercialization of ASSB-equipped BEVs in 2027-2028 [14].",
 "The collaboration has three phases: electrolyte development and large-pilot preparation, mass production using the pilot, then a study of full-scale production [14]. Independent trade coverage places the large electrolyte demonstration plant in fiscal 2027 or 2028 and notes that ultimate per-line electrolyte capacity could be a few thousand tonnes [18].",
 "Toyota has stated a 2027-2028 launch target through its own newsroom and through reporting of the January 2026 Idemitsu investment decision [14][17]. No cell GWh or cells/month figure for ASSB was found in the reviewed sources.",
 "Supply-chain dependency is concentrated in Idemitsu's sulfide electrolyte and lithium sulfide intermediate stream [14][15].",
 "Analyst estimate: the 2027-2028 window is best read as initial commercial introduction, not proof of broad GWh scale."
],
"Idemitsu Kosan": [
 "Idemitsu is an upstream enabler rather than a cell maker. It operates two small solid-electrolyte verification plants in Chiba Prefecture, one mainly serving Toyota, and in January 2026 took a final investment decision on a large pilot facility [15].",
 "The large pilot is designed for several hundred tonnes/year of sulfide electrolyte, with construction completed in 2027 and a lithium sulfide plant due in June 2027 [15][16]. A 2024 release had already set a several-hundred-tonne scale and a 2027 completion goal [16].",
 "The project receives NEDO Green Innovation Fund support, and Idemitsu derives sulfur from petroleum-refining by-products [15][16]. Reuters corroborated the investment decision and 2027 completion target [17].",
 "Analyst estimate: several hundred tonnes of electrolyte per year is a pilot quantity; it can support vehicle validation and early models, not mass-market GWh output."
],
"Samsung SDI": [
 "Samsung SDI launched a 6,500 square metre all-solid-state pilot line, the S-Line, at its Suwon R&D centre in 2022 and supplied samples from 2023 [19][21]. The company claims 900 Wh/L using a proprietary solid electrolyte and anode-free design [19].",
 "The company has repeatedly stated a 2027 mass-production goal [19][21]; its InterBattery 2026 release narrows this to the second half of 2027 [20]. Trade press identifies Ulsan as the production site and the S-Line as the validation platform [22][55].",
 "In October 2025 Samsung SDI joined Solid Power and BMW in a joint evaluation under which Samsung SDI makes prototype cells using Solid Power's sulfide electrolyte to BMW specifications [13].",
 "Analyst estimate: as of the report date the company is at pilot line, not mass production; H2 2027 is a stated target with execution risk."
],
"SK On": [
 "SK On completed a roughly 4,628 square metre ASSB pilot plant at its Future Technology Institute in Daejeon in September 2025 [28][29]. The line makes prototype cells and validates quality and performance before full-scale production [28].",
 "Development focuses on sulfide ASSB with some lithium-metal lines; one trade source notes a separate polymer-oxide composite path with 2028 commercialization and sulfide in 2029 [28]. The company moved its headline commercialization target from 2030 to 2029 [27][29].",
 "Solid Power completed site acceptance testing for the pilot cell line it installed at SK On in 2025 [8][11]. Korea Forward describes warm isostatic pressing as a proprietary process under evaluation [27].",
 "Analyst estimate: 2029 is a company-stated commercialization target; no public cell GWh figure was found for the ASSB pilot."
],
"LG Energy Solution": [
 "LG Energy Solution is developing ASSB with proprietary materials and a dry-electrode process. Its CTO stated in 2025 that mass production was targeted before 2030 [24]. Other roadmaps place ASSB at 2030 or sulfide ASSB at 2029 [26][27].",
 "Pilot infrastructure was being prepared in 2025, with dry-electrode pilot lines at Ochang and reporting of an ASSB dry-electrode pilot line in the second half of 2026 [25]. The company's 2025 results release says it is developing materials and manufacturing processes for commercial ASSB and sodium batteries [23].",
 "LGES also operates the HLI Green Power lithium-ion cell JV in Karawang, Indonesia, with Hyundai; that plant is conventional chemistry and is not an ASSB line [50].",
 "Analyst estimate: the precise electrolyte family is not published in the reviewed sources; the readiness stage is pilot/R&D and the 2029-2030 date is a target, not an achieved state."
],
"Honda Motor": [
 "Honda built a 27,400 square metre demonstration line at Honda R&D Sakura, with about 43 billion yen invested and production scheduled to start in January 2025 [33]. The line covers weighing and mixing, coating and roll pressing, cell formation and module assembly [33].",
 "Honda says the process adapts conventional liquid-cell equipment and adds roll-pressing to increase solid-electrolyte layer density and electrode contact [33]. A company briefing describes the line as demonstrating mass-production-scale processes and targeting application in electrified models in the second half of the 2020s [34].",
 "No chemistry family is specified in the release, and no cell output figure is disclosed [33].",
 "Analyst estimate: a demonstration line in 2025 maps to a 2026-2029 application window; Honda is not in mass production in this dataset."
]
}

PACK_TEXT = [
 ("PowerCo", "PowerCo is the Volkswagen Group battery company and QuantumScape's licensee. The 2024 agreement provides a non-exclusive right to produce up to 40 GWh/year of QS-technology cells, with an option to reach 80 GWh, subject to technical progress and royalties [5][53]. A 2025 expansion added rights to 5 GWh/year and earlier involvement in scale-up [6]. At that time, none of its Salzgitter, Valencia or St. Thomas cell plants was operational [6]. <b>No ASSB SOP has been stated.</b>"),
 ("BMW Group", "BMW operates an i7 test vehicle with large-format Solid Power ASSB cells on public roads in Munich and runs a solid-cell prototype line at its Parsdorf CMCC under an R&D licence [12]. In October 2025 Samsung SDI joined the three-party validation effort [13]. BMW states that further development is required before a competitive storage system is possible [12]. <b>No series SOP has been stated.</b>"),
 ("Mercedes-Benz", "Mercedes-Benz co-developed the Solstice all-solid-state platform with Factorial and is named as a key customer and development partner [37]. Factorial's Q3 2026 letter reports a 1,205 km single-charge journey in a lightly modified EQS using FEST cells and a concept vehicle programme [35]. <b>Company claims; no SOP published.</b>"),
 ("Stellantis", "Stellantis validated 77 Ah FEST cells at 375 Wh/kg and planned a demonstration fleet for 2026 [36]. Its 2026 shareholder-letter updates describe a Dodge Charger Daytona development vehicle and a Peugeot concept using Factorial cells [35]. <b>Demonstration fleet, not series production.</b>"),
 ("Hyundai Motor Group", "Hyundai and Kia signed a next-phase B-sample JDA with SES AI in 2024, including a dedicated Korean facility [40]. In Indonesia, Hyundai's JV with LGES, HLI Green Power, started a 10 GWh lithium-ion cell plant in 2024, with a phase-two move to 20 GWh reported [50][51]. <b>No ASSB SOP stated; Indonesia output is conventional lithium-ion.</b>"),
 ("Ford Motor", "Ford invested in Solid Power and created Ford Ion Park for cell R&D and future manufacturing [49]. Its conventional BlueOvalSK venture was planned at about 60 GWh/year from mid-decade [49]. Trade press lists Ford among Solid Power's evaluation partners [52]. <b>No solid-state SOP disclosed.</b>")
]


def timeline_chart():
    """Bars = event counts by year from dataset; line = cumulative analyst estimate."""
    w, h = 530, 215
    d = Drawing(w, h)
    x0, y0, plot_w, plot_h = 38, 32, 465, 145
    years = list(range(2025, 2031))
    stated = [sum(1 for t in TIMELINE if t["year"] == y and t["basis"] == "stated") for y in years]
    est = [sum(1 for t in TIMELINE if t["year"] == y and t["basis"] == "analyst estimate") for y in years]
    mx = max(stated) + 1
    d.add(Rect(x0, y0, plot_w, plot_h, fillColor=colors.HexColor("#f8fafc"),
               strokeColor=colors.HexColor("#94a3b8"), strokeWidth=0.5))
    for i, y in enumerate(years):
        bx = x0 + 16 + i * (plot_w - 30) / 6
        bw = 31
        hs = plot_h * stated[i] / mx
        he = plot_h * est[i] / mx
        d.add(Rect(bx, y0, bw, hs, fillColor=BLUE, strokeColor=None))
        if he > 0:
            d.add(Rect(bx, y0 + hs, bw, he, fillColor=colors.HexColor("#e0a33e"), strokeColor=None))
        d.add(String(bx + bw / 2 - 8, y0 - 12, str(y), fontName="Helvetica", fontSize=7.5))
        d.add(String(bx + bw / 2 - 3, y0 + hs + he + 3, str(stated[i] + est[i]),
                     fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY))
    cum, pts = 0, []
    for i, y in enumerate(years):
        cum += stated[i] + est[i]
        pts.extend([x0 + 31 + i * (plot_w - 30) / 6, y0 + plot_h * (cum / 21) * 0.92])
    d.add(PolyLine(pts, strokeColor=colors.HexColor("#b42318"), strokeWidth=1.2))
    d.add(String(8, y0 + plot_h + 18, "Events / yr", fontName="Helvetica-Bold", fontSize=7,
                 fillColor=NAVY))
    d.add(String(x0, y0 - 24,
                 "Blue = company-stated milestone  |  Amber = analyst estimate  |  red line = cumulative analyst estimate (right scale, not a volume forecast)",
                 fontName="Helvetica", fontSize=6.6, fillColor=GREY))
    d.add(Rect(390, 194, 8, 8, fillColor=BLUE, strokeColor=None))
    d.add(String(402, 195, "Stated", fontName="Helvetica", fontSize=7))
    d.add(Rect(450, 194, 8, 8, fillColor=colors.HexColor("#e0a33e"), strokeColor=None))
    d.add(String(462, 195, "Estimate", fontName="Helvetica", fontSize=7))
    return d


# ---------------------------------------------------------------- document
story = []

# 1 cover
story += [Spacer(1, 45 * mm),
          P(TITLE, cover_title),
          Spacer(1, 9 * mm),
          P("Global solid-state battery manufacturing readiness and commercialization timelines 2025-2030", cover_sub),
          Spacer(1, 14 * mm)]
cover_meta = [["BOUNTY_ID", BID], ["ORDER_ID", "cmx29styf0138kc2pv1et63nc"],
              ["Report date", DATE], ["Scope", "10 cell makers / enablers + 6 pack integrators; China excluded"],
              ["Evidence base", f"{len(SOURCES)} numbered public sources: SEC filings, company releases, trade press, peer-reviewed abstracts"],
              ["Status", "Headless research deliverable; no submissions or external actions performed"]]
exact_line = ParagraphStyle("exact_line", parent=small, fontName="Helvetica-Bold", fontSize=5.6,
                            leading=7.5, textColor=NAVY)
story += [table(cover_meta, [45 * mm, 125 * mm], font=8.4), Spacer(1, 6 * mm),
          P(TITLE, exact_line), Spacer(1, 6 * mm),
          P("All quantitative capacity figures are either cited to a named public source or explicitly labelled an analyst estimate. Company claims are identified as such and are not treated as independent verification.", small),
          PageBreak()]

# 2 executive summary
story += [P("1. Executive summary", h1)]
story += [P("Industrial readiness in solid-state batteries is uneven and generally earlier than public target dates imply. Among the ten named cell makers and enablers reviewed, none was in confirmed mass production at the report date. The closest stated volume commitments are Samsung SDI's second-half 2027 Ulsan target [20][22], Toyota's 2027-2028 BEV window with Idemitsu electrolyte [14][15], and QuantumScape's 100 MWh line targeted for 2028 [4]. SK On and LG Energy Solution place broader commercialization in 2029-2030 [27][29].", body)]
story += [P("Three manufacturing archetypes are visible. Sulfide-electrolyte programs (Toyota/Idemitsu, Solid Power, Samsung SDI, SK On) benefit from high ionic conductivity but depend on dry rooms, lithium sulfide feedstock and interface control [43][44][45]. Ceramic-separator lithium-metal designs (QuantumScape) shift the bottleneck to separator throughput and licensee adoption [1][5]. Hybrid or polymer-based approaches (Factorial FEST, SES AI, Honda's unspecified system) trade some all-solid-state purity for compatibility with existing equipment [35][38][33].", body)]
story += [P("The most credible near-term signals are physical assets and OEM validation, not slogans: Eagle Line installation [1], MOBIUS electrolyte commissioning [10], Daejeon and Sakura pilot/demo lines [28][33], BMW's i7 road test [12], and Stellantis' 77 Ah cell validation [36]. Electrolyte tonnage is not cell GWh: Solid Power's roughly 75 t/year pilot capacity is a materials figure [10].", body)]
story += [P("Analyst estimate: the 2025-2030 curve is back-loaded. 2025-2026 is pilot and validation, 2027-2028 is first limited commercial output from a minority of programs, and 2029-2030 is when a broader set of targets clusters. This curve is an analyst construct derived from the dated company milestones in the dataset appendix, not a production-volume forecast.", body)]
story += [P("Key findings", h2)]
for t in ["No reviewed company is simultaneously listed at pilot-line and mass-production stage; announced future SOPs appear only in target-date fields.",
          "Supply-chain control is the differentiator: lithium sulfide, sulfide powder handling and dry-room infrastructure recur across Japanese, Korean and US programs [15][44][48].",
          "Southeast Asia's demonstrated cell capacity is conventional lithium-ion, not ASSB: HLI Green Power in Karawang reported 10 GWh with expansion to 20 GWh [50][51].",
          "Peer-reviewed literature still frames scale-up as an open problem: large-area films, moisture sensitivity, interfacial resistance and manufacturing protocols remain unresolved [43][45][46][47]."]:
    story += [P("&bull; " + t, body)]
story.append(PageBreak())

# 3 methodology
story += [P("2. Methodology, scope and limitations", h1)]
story += [P("Company selection was purposive: ten cell makers or direct enablers headquartered in the United States, Japan and South Korea, plus six North American and European pack/vehicle integrators. Chinese manufacturers and Chinese-only supply chains are excluded from analysis. One Southeast Asian production footprint is covered only as a regional anchor for a Korean JV [50][51]. SES AI and Idemitsu are flagged as hybrid and upstream cases respectively so they cannot be mistaken for pure all-solid-state cell makers [38][15].", body)]
story += [P("Evidence hierarchy: (1) SEC/EDGAR filings and shareholder letters; (2) company press releases and briefing decks; (3) independent news and trade press; (4) peer-reviewed abstracts. Every factual sentence carries a numbered citation. Where a figure is inferred, modelled or classified by the analyst, the words 'analyst estimate' appear explicitly. Vendor performance claims (for example 900 Wh/L or 375 Wh/kg) are reported as company claims and are not independently tested here [19][36].", body)]
story += [P("Capacity disclosure is inconsistent. Most firms publish floor area, tonnage of electrolyte or sample counts rather than cells/month. The companion spreadsheet records exactly what was disclosed; blank or qualitative entries are not converted into GWh. Readiness uses a single stage per company - R&D/prototype, demonstration line, pilot line, materials pilot, B-sample line, or pre-pilot cells - so a company cannot be both 'pilot-line' and 'mass-production' in the matrix. Target dates are kept in a separate field.", body)]
story += [P("Verification limits: several primary sources (notably Reuters and Business Wire pages) could be located and cited by title and URL but returned access-denied responses to automated extraction; their figures are corroborated where possible by company releases [15][17][10]. The report is a point-in-time snapshot dated 29 November 2026.", body)]
story += [P("Sources by type", h2)]
types = Counter(s["type"] for s in SOURCES)
story += [table([["Source class", "Count"]] + [[k, v] for k, v in sorted(types.items())], [110 * mm, 25 * mm], font=8),
          Spacer(1, 5 * mm),
          P(f"Total numbered sources: {len(SOURCES)}. Full list with URLs appears at the end of this report and in the spreadsheet's Sources sheet.", small)]
story.append(PageBreak())

# 4 primer
story += [P("3. Technology and manufacturing bottleneck primer", h1)]
story += [P("A solid-state cell replaces the flammable liquid electrolyte of a lithium-ion cell with a solid lithium-ion conductor. Review literature groups these conductors into sulfides, oxides, polymers and halides; sulfides offer room-temperature conductivity comparable to liquids and low-temperature processability, while oxides bring air stability but brittleness and high sintering temperatures [43]. Polymer electrolytes process easily but conduct poorly at room temperature [43].", body)]
story += [P("For sulfides, the manufacturing obstacles are concrete rather than theoretical: large-area thin electrolyte films are hard to press uniformly [43]; moisture exposure generates hydrogen sulfide and destroys conductivity, driving dry-room requirements stricter than ordinary lithium-ion production [44]; and slurry solvent/binder choices, interfacial resistance and cell assembly limit scalability [45]. Peer-reviewed work on surface modification has extended humid-air exposure tolerance, but this is a laboratory result rather than a production qualification [44].", body)]
story += [P("Feedstock is another constraint. Lithium sulfide is a key sulfide-electrolyte input, and peer-reviewed work identifies its cost as a barrier and tests lower-cost synthesis routes [48]. Idemitsu's integrated plan - sulfur from refining, lithium sulfide plant, solid-electrolyte pilot - is a direct industrial response to that dependency [15][16].", body)]
story += [P("A 2025 Journal of Power Sources perspective stresses that polymer systems have reached niche markets but industrial-scale adoption still requires interface engineering, standard protocols and long-term validation under realistic conditions [46]. A separate eTransportation review lists scale-up of electrolyte and electrode production and continuous manufacturing equipment as central industrialization challenges [47]. The 2022 Accounts of Chemical Research account concluded that no established manufacturing scheme then existed for sulfide ASSBs; subsequent company pilots are attempts to close exactly that gap [45].", body)]
story += [P("Analyst estimate: read company 'mass production' language as start of a qualified line, not automatic gigawatt-scale output. The evidence in this dataset supports pilot-to-early-commercial transition, with cost parity unproven.", body)]
story.append(PageBreak())

# 5 matrix
story += [P("4. Comparative readiness matrix", h1)]
mat = [["Company", "HQ", "Technology type", "Disclosed current scale", "Single readiness stage", "Next stated milestone / target"]]
for c in COMPANIES:
    mat.append([c["name"], c["hq_country"].replace("United States", "USA").replace("South Korea", "Korea"),
                c["technology_type"], c["current_capacity"], c["scale_stage"],
                (c["next_milestone"] + " (" + c["target_date"] + ")")])
story += [table(mat, [23 * mm, 14 * mm, 27 * mm, 40 * mm, 27 * mm, 39 * mm], font=6.2)]
story += [Spacer(1, 4 * mm),
          P("Stages are mutually exclusive. 'Mass production' is not used as a stage for any company: announced mass-production dates appear only in the final column. Capacity text is reported as disclosed (m2, tonnes, sample counts); no undisclosed cells/month value has been invented. Hybrid and upstream cases are identified in the technology column.", small)]
story += [Spacer(1, 4 * mm), P("Stage definitions", h2)]
defs = [["Stage", "Meaning used here"],
        ["R&D / prototype", "Lab or development cells; no repetitive production line claimed"],
        ["Demonstration line", "Integrated process line built to validate mass-production steps"],
        ["Pilot line", "Repeat sample production on a dedicated line; customer validation"],
        ["B-sample line", "Automotive-qualified sample line with OEM acceptance testing"],
        ["Materials pilot", "Electrolyte or precursor tonnes/year, not cell output"],
        ["Pre-pilot cells", "Small cell lines alongside a materials pilot"]]
story += [table(defs, [38 * mm, 132 * mm], font=7.5)]
story.append(PageBreak())

# 6 timeline
story += [P("5. Commercialization timeline, 2025-2030", h1)]
story += [P("The chart counts dated milestones from the auditable dataset appendix. Blue columns are company-stated events; amber columns are analyst estimates; the red line is a cumulative analyst estimate. Counts are events, not GWh. Full row-level data, including source numbers, is in the appendix table and in the companion CSV.", small)]
story += [Spacer(1, 3 * mm), timeline_chart(), Spacer(1, 2 * mm)]
short = [["Year", "Company", "Event", "Basis", "Refs"]]
for t in TIMELINE[:14]:
    short.append([str(t["year"]), t["company"], t["event"], t["basis"], cite(t["sources"])])
story += [table(short, [13 * mm, 27 * mm, 103 * mm, 20 * mm, 17 * mm], font=6.4)]
story += [P("Remaining rows appear in Appendix A. Analyst estimate entries are not attributed to named sources for the estimate itself; their underlying dated statements are cited.", small)]
story.append(PageBreak())

# 7-16 company profiles
for idx, c in enumerate(COMPANIES):
    story += [P(f"6.{idx+1} {c['name']}", h1)]
    rows = [["Attribute", "Reported value"],
            ["HQ / region", f"{c['hq_country']} / {c['region']}"],
            ["Category", c["category"]],
            ["Technology", c["technology"]],
            ["Material system", c["material_system"]],
            ["Current scale", c["current_capacity"]],
            ["Readiness stage", c["scale_stage"]],
            ["Next milestone", c["next_milestone"]],
            ["Target date", c["target_date"]],
            ["Sources", cite(c["source_urls"])]]
    story += [table(rows, [33 * mm, 137 * mm], font=7.2)]
    story += [Spacer(1, 3 * mm)]
    for para in PROFILES[c["name"]]:
        story += [P(para, body)]
    story.append(PageBreak())

# 17-18 pack integrators
story += [P("7. Pack integrators and vehicle programmes", h1)]
story += [P("Six integrators were reviewed. None has published a solid-state series-production start date in the reviewed sources; the visible activities are licensing, prototype lines, road tests and demonstration fleets. Capacities quoted for these firms refer to conventional lithium-ion assets unless stated otherwise.", body)]
for name, txt in PACK_TEXT[:3]:
    story += [P(name, h2), P(txt, body)]
story.append(PageBreak())
story += [P("7. Pack integrators and vehicle programmes (continued)", h1)]
for name, txt in PACK_TEXT[3:]:
    story += [P(name, h2), P(txt, body)]
story.append(PageBreak())

# 19 regional + risks
story += [P("8. Southeast Asia footprint and cross-cutting risks", h1)]
story += [P("The strongest verified Southeast Asian cell-manufacturing fact in this dataset is HLI Green Power at Karawang, Indonesia: a 10 GWh lithium-ion cell plant started in 2024 under the Hyundai-LG Energy Solution JV, with a phase-two expansion to 20 GWh reported in 2025 [50][51]. LG Energy Solution exited the broader Indonesia 'Grand Package' while retaining the JV [51]. SES AI has said it wants additional NDAA-compliant Southeast Asian capacity, but no site or ASSB line is named [38]. No Southeast Asian-headquartered ASSB cell maker was identified in the reviewed sources.", body)]
story += [P("Analyst finding: ASEAN's current role in this dataset is conventional cell assembly for Korean-led programmes, not solid-state electrolytes. The absence of a named ASSB line is a gap in the evidence found, not proof that none exists.", body)]
story += [P("Watch items outside the ten core profiles", h2)]
story += [P("Nissan started an ASSB pilot line at Yokohama in January 2025 and targets an in-house ASSB EV in FY2028; its earlier Ambition 2030 materials set the same FY2028 milestone [30][31][32]. Panasonic Energy describes sample shipments within FY2026 but no mass-production date in its engineering note [41], while trade press reported a prototype ASSB production technology for 2026 [42]. Neither is scored in the readiness matrix.", body)]
story += [P("Risk register", h2)]
risks = [["Risk", "Evidence / implication"],
 ["Yield and scale-up", "Large-area sulfide film formation remains difficult; pilot yields do not guarantee automotive yield [43][45]."],
 ["Moisture and dry rooms", "Sulfide moisture sensitivity drives dry-room capital and process controls [44]."],
 ["Feedstock concentration", "Lithium sulfide cost and supply are recurring constraints; Idemitsu is building dedicated capacity [48][15]."],
 ["Interface and pressure", "Stack pressure, interphase stability and contact retention require engineering solutions [46][45]."],
 ["Schedule slippage", "Company targets for ASSB have historically moved; 2027-2030 dates are targets, not achieved states [20][29][24]."],
 ["Claim transparency", "Peer-reviewed perspectives note limited technical transparency in the field [46]."]]
story += [table(risks, [36 * mm, 134 * mm], font=7.3)]
story += [Spacer(1, 3 * mm)]
story += [P("Analyst estimate: the highest-probability 2030 outcome is a small number of qualified premium-vehicle and industrial lines, with broad mass-market adoption more likely post-2030. This view is inferred from the dated milestones and peer-reviewed scale-up constraints, not stated by any cited company.", body)]
story.append(PageBreak())

# 20-21 sources
story += [P("9. Numbered source list", h1)]
story += [P("Source type is shown in brackets. URLs are reproduced from retrieved public pages. Some publisher pages blocked automated full-text extraction; those entries rely on title, URL and search-result text and are corroborated where possible.", small)]
mid = (len(SOURCES) + 1) // 2
for part, chunk in enumerate([SOURCES[:mid], SOURCES[mid:]], start=1):
    if part == 2:
        story.append(PageBreak())
        story += [P("9. Numbered source list (continued)", h1)]
    src_rows = [["#", "Source and URL"]]
    for s in chunk:
        u = s["url"].replace("&", "&amp;")
        src_rows.append([str(s["n"]),
                         f"<b>{s['name']}</b> [{s['type']}]<br/><font size=5.6 color='#52606d'>{u}</font>"])
    story += [table(src_rows, [9 * mm, 161 * mm], font=6.4)]

doc = make_doc()
doc.build(story)

# ---------------------------------------------------------------- xlsx
wb = Workbook()
ws = wb.active
ws.title = "Companies"
head = ["Name", "HQ country", "Technology type", "Current capacity", "Next milestone",
        "Source URL", "Category", "Material system", "Readiness stage", "Target date", "Source numbers"]
ws.append(head)
for c in COMPANIES + [{
        "name": p["name"], "hq_country": p["hq_country"], "technology_type": p["role"],
        "current_capacity": p["evidence"], "next_milestone": p["target_date"],
        "source_urls": p["sources"], "category": "pack integrator",
        "material_system": "n/a", "scale_stage": "integrator / validation",
        "target_date": p["target_date"]} for p in PACKERS]:
    urls = " ; ".join(SRC[n]["url"] for n in c["source_urls"] if n in SRC)
    ws.append([c["name"], c["hq_country"], c["technology_type"], c["current_capacity"],
               c["next_milestone"], urls, c.get("category", ""), c.get("material_system", ""),
               c.get("scale_stage", ""), c.get("target_date", ""), cite(c["source_urls"])])
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.alignment = Alignment(wrap_text=True, vertical="top")
for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
widths = [24, 18, 34, 48, 45, 70, 22, 36, 24, 28, 20]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[chr(64 + i) if i < 12 else "K"].width = w

ms = wb.create_sheet("Readiness matrix")
ms.append(["Company", "Stage (single)", "Target date (not a stage)", "Source numbers"])
for c in COMPANIES:
    ms.append([c["name"], c["scale_stage"], c["target_date"], cite(c["source_urls"])])
for cell in ms[1]:
    cell.font = Font(bold=True, color="FFFFFF")
ms.column_dimensions["A"].width = 26
ms.column_dimensions["B"].width = 30
ms.column_dimensions["C"].width = 40
ms.column_dimensions["D"].width = 24

ts = wb.create_sheet("Timeline dataset")
ts.append(["Year", "Company", "Event", "Basis", "Source numbers", "Source URL(s)"])
for t in TIMELINE:
    ts.append([t["year"], t["company"], t["event"], t["basis"], cite(t["sources"]),
               " ; ".join(SRC[n]["url"] for n in t["sources"] if n in SRC)])
for cell in ts[1]:
    cell.font = Font(bold=True, color="FFFFFF")
for col, w in zip("ABCDEF", [10, 24, 70, 18, 20, 70]):
    ts.column_dimensions[col].width = w

ssheet = wb.create_sheet("Sources")
ssheet.append(["#", "Name", "Type", "URL"])
for s in SOURCES:
    ssheet.append([s["n"], s["name"], s["type"], s["url"]])
for cell in ssheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
for col, w in zip("ABCD", [6, 85, 24, 95]):
    ssheet.column_dimensions[col].width = w
wb.save(XLSX_PATH)

# ---------------------------------------------------------------- CSV appendix
with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["year", "company", "event", "basis", "source_numbers", "source_urls"])
    for t in TIMELINE:
        w.writerow([t["year"], t["company"], t["event"], t["basis"],
                    "|".join(str(n) for n in t["sources"]),
                    " | ".join(SRC[n]["url"] for n in t["sources"] if n in SRC)])

# ---------------------------------------------------------------- digest
digest = f"""PLAIN-LANGUAGE DIGEST - SOLID-STATE BATTERIES: WHERE THINGS STAND

Plain-language summary prepared {DATE}. All claims are from public sources listed in the full report; source numbers refer to that report's source list.

Solid-state batteries replace the flammable liquid inside today's lithium-ion cells with a solid material. The promise is better safety and more range in the same space. The catch is manufacturing: making thin, reliable solid layers at car-battery scale is still hard, and peer-reviewed reviews describe scale-up, moisture sensitivity and contact between layers as open problems [43][44][45][46].

Ten companies and enablers were reviewed in North America, Japan and South Korea. None was confirmed to be in mass production at the report date. The closest dates are Samsung SDI's plan to start output in the second half of 2027, Toyota's 2027-2028 window for cars using batteries with Idemitsu's electrolyte, and QuantumScape's plan for a 100 MWh line in 2028 [20][14][15][4]. SK On and LG Energy Solution talk about 2029 or 2030 [29][24]. These are company targets, not finished factories.

Different companies are solving different problems. Toyota, Solid Power, Samsung SDI and SK On use sulfide materials, which conduct electricity well but need very dry factories and a reliable supply of lithium sulfide [14][7][19][28][44]. QuantumScape uses a ceramic separator and lithium-metal anode and wants battery makers to license its design; Volkswagen's PowerCo can license up to 40 GWh a year, with room to expand [1][5]. Factorial and SES AI use hybrid designs that are easier to make with today's equipment, while Honda has built a demonstration line to practise mass-production steps [35][38][33].

Look for physical evidence rather than slogans. QuantumScape installed its Eagle pilot line; Solid Power commissioned a continuous electrolyte line; SK On finished a pilot plant; Honda started a demonstration line; BMW drove an i7 with solid-state cells; Stellantis validated large test cells [1][10][28][33][12][36]. Solid Power's roughly 75 tonnes a year is electrolyte material, not finished batteries [10].

Southeast Asia's largest verified cell plant in this review is a Korean joint venture in Indonesia making ordinary lithium-ion cells, not solid-state ones [50][51]. Chinese manufacturers and China-only supply chains were left out of scope by the brief, so this is not a global market-share ranking.

Why the timeline is slow: a solid layer that works in a small test cell can crack, lose contact or react with moisture when made into a large automotive sheet [43][44][45]. Humidity controls and lithium sulfide feedstock add cost and limit suppliers [44][48]. A pilot plant proves a process can run; it does not prove millions of cells can be made cheaply and consistently [46][47].

What to watch next: customer qualification, repeated yields and factory investment, rather than target dates. Check whether a "pilot" figure counts electrolyte powder or finished cells, and whether a range claim came from a modified demonstration car.

Analyst estimate: 2025-2026 is the pilot and testing phase; 2027-2028 may bring small commercial runs from a few programmes; 2029-2030 is when more target dates cluster. Broad use in everyday cars is more likely after 2030. This is an analyst reading of the dated milestones, not a company forecast."""
open(DIGEST_PATH, "w", encoding="utf-8").write(digest + "\n")

# ---------------------------------------------------------------- verify
reader = PdfReader(PDF_PATH)
pages = len(reader.pages)
cover_text = reader.pages[0].extract_text() or ""
size = os.path.getsize(PDF_PATH)
assert 18 <= pages <= 22, f"page count {pages} outside 18-22"
assert size > 20000, f"PDF too small: {size}"
assert BID in cover_text, "BOUNTY_ID missing from cover"
assert TITLE in cover_text, "TITLE missing from cover"
for p in (XLSX_PATH, DIGEST_PATH, CSV_PATH, DATA_PATH):
    assert os.path.exists(p) and os.path.getsize(p) > 0, f"missing/empty: {p}"
words = len(digest.split())
print(f"PDF pages={pages} size={size} sources={len(SOURCES)} digest_words={words}")
print(f"Verified: cover ID/title OK; companions exist and non-empty")
for p in (PDF_PATH, XLSX_PATH, DIGEST_PATH, CSV_PATH, DATA_PATH):
    print(p)
