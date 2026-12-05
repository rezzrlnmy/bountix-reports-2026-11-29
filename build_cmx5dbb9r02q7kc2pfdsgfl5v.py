# -*- coding: utf-8 -*-
"""Build the Bounty research report PDF (reportlab)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                               Spacer, Table, TableStyle, KeepTogether, HRFlowable)
from reportlab.pdfgen import canvas as rl_canvas

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx5dbb9r02q7kc2pfdsgfl5v.pdf"
NAVY = colors.HexColor("#1F3A5F")
ACCENT = colors.HexColor("#9A3412")
LIGHT = colors.HexColor("#EEF2F6")
GREY = colors.HexColor("#5B6570")
RULE = colors.HexColor("#C9D1D9")

BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9.3, leading=12.6,
                     alignment=TA_JUSTIFY, spaceAfter=5.5)
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=11, bulletIndent=3, spaceAfter=3)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.2, leading=17.5,
                   textColor=NAVY, spaceBefore=12, spaceAfter=5)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.0, leading=14,
                   textColor=ACCENT, spaceBefore=8, spaceAfter=3.5)
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=24.5,
                      textColor=NAVY, spaceAfter=3)
SUBTITLE = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=11.2, leading=14.5,
                         textColor=GREY, spaceAfter=6)
META = ParagraphStyle("meta", fontName="Helvetica", fontSize=7.9, leading=10.6,
                     textColor=GREY)
SMALL = ParagraphStyle("small", fontName="Helvetica", fontSize=7.6, leading=9.6,
                      textColor=GREY, alignment=TA_LEFT)
TINY = ParagraphStyle("tiny", fontName="Helvetica", fontSize=6.9, leading=8.6,
                     textColor=colors.HexColor("#333333"), alignment=TA_LEFT)
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=6.9, leading=8.5,
                     textColor=colors.HexColor("#1A1A1A"), alignment=TA_LEFT)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")
CELLH = ParagraphStyle("cellh", parent=CELL, fontName="Helvetica-Bold",
                      textColor=colors.white, fontSize=7.0)


class NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        rl_canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        n = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.setFont("Helvetica", 7.2)
            self.setFillColor(GREY)
            self.drawString(18 * mm, 12 * mm,
                           "Lithium-ion battery recycling infrastructure  |  Bounty cmx5dbb9r02q7kc2pfdsgfl5v")
            self.drawRightString(A4[0] - 18 * mm, 12 * mm, "Page %d of %d" % (self._pageNumber, n))
            rl_canvas.Canvas.showPage(self)
        rl_canvas.Canvas.save(self)


def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, A4[1] - 15 * mm, A4[0] - 18 * mm, A4[1] - 15 * mm)
    canv.setFont("Helvetica", 7.0)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, A4[1] - 13.2 * mm, "RESEARCH REPORT  |  LITHIUM-ION BATTERY RECYCLING AND SECOND LIFE")
    canv.drawRightString(A4[0] - 18 * mm, A4[1] - 13.2 * mm, "December 2026")
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=20 * mm, bottomMargin=18 * mm,
    title="Lithium-ion battery recycling infrastructure and second-life applications",
    author="Research report", subject="Bounty cmx5dbb9r02q7kc2pfdsgfl5v")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])

S = []
def h1(t): S.append(Paragraph(t, H1))
def h2(t): S.append(Paragraph(t, H2))
def p(t, style=BODY): S.append(Paragraph(t, style))
def psm(t): S.append(Paragraph(t, SMALL))
def b(t): S.append(Paragraph(t, BULLET, bulletText="\u2022"))
def sp(h=4): S.append(Spacer(1, h))

# ---------------------------------------------------------------- front matter
S.append(Paragraph("Lithium-ion battery recycling infrastructure and second-life applications in North America, Europe and Oceania", TITLE))
S.append(Paragraph("A mapping and feasibility assessment of operational, announced and planned recovery facilities, with a separate second-life energy-storage brief", SUBTITLE))
S.append(HRFlowable(width="100%", thickness=1.1, color=ACCENT, spaceBefore=1, spaceAfter=5))
S.append(Paragraph(
    "<b>Prepared for:</b> Bountix order cmx5dbq4o02qvkc2pjw1etsfg &nbsp;&nbsp; <b>Bounty:</b> cmx5dbb9r02q7kc2pfdsgfl5v<br/>"
    "<b>Date:</b> 5 December 2026 &nbsp;&nbsp; <b>Classification:</b> Junior research report &nbsp;&nbsp; <b>Evidence base:</b> 22 public named sources, all published 2019-2026, accessed December 2026<br/>"
    "<b>Method:</b> structured desk review of company announcements, regulatory texts, parliamentary and agency assessments, and peer-reviewed studies. No primary interviews or site visits were undertaken. Every figure is attributed to its source; figures that are derived or assumed are marked as estimates.", META))
S.append(Spacer(1, 7))

# ---------------------------------------------------------------- executive summary
h1("Executive summary")
p("This report maps 13 lithium-ion battery recycling and second-life facilities across seven countries: the United States, Sweden, Norway, Finland, Belgium, France and Australia. It separates operational from announced and planned capacity, because the two are often presented as one pipeline. Nine are operating or ramping, two are halted, and two are not yet built - one planned, one approved. Stated capacity ranges from 3,000 to 60,000 tonnes a year, but the figures are not additive: some are pack throughput, some black-mass throughput, and two are outputs of critical minerals rather than inputs.")
p("Three findings matter. First, capacity is concentrated in a few North American plants that recover critical minerals at the back end, while most European plants process black mass and depend on third-party feedstock. Second, EU law sets dated floors - 65 per cent lithium-based recycling efficiency by end-2025, 70 per cent by 2030, and lithium recovery of 50 per cent by 2027 rising to 80 per cent by 2031 - but enforcement data are thin and several plants are still commissioning. Third, second-life storage is technically proven but economically contested: packs typically retain 70-80 per cent of capacity, yet new battery prices keep falling and independent studies find low annual utilisation.")
p("The infrastructure picture is one of stalled ambition ahead of demonstrated demand. The former Li-Cycle Rochester hub, designed for 35,000 tonnes a year of black mass, stopped construction in 2023; Glencore bought the assets in 2025 and has announced no restart. Former Northvolt's Revolt Ett site, with 8,500 tonnes a year installed, was agreed to Lyten in March 2026 and is not operating. In Australia, a planned 30,000-tonne-per-year shredding line is not due until the fourth quarter of 2027, against a 2,000-tonne commercial prototype now operating in Western Australia.")
p("Four recommendations follow. Use capacity by basis, never as a single total. Contract second-life batteries on verified state of health, residual life and fire history. Prefer long-duration, low-utilization applications such as backup and peak shaving. Require chain-of-custody and test-protocol transparency before any feedstock or offtake contract.")

# ---------------------------------------------------------------- 1 scope
h1("1. Scope, method and how readiness is classified")
p("The scope covers operational, announced and planned lithium-ion battery recycling facilities in North America, Europe and Oceania, plus second-life deployment for grid-scale energy storage and commercial backup. It excludes lead-acid, nickel-metal hydride and non-battery electronic-waste streams. The review date is 5 December 2026. Sources were selected because they are named, public and specific: company disclosures, the EU legal text, U.S. statutory and agency material, Australian agency and state records, parliamentary briefings, and peer-reviewed or preprinted studies. Market-research summaries were used only where they reproduced a primary figure.")
p("The principal limitation is that almost all capacity data are self-reported or reported by parties with an interest in the number. No plant was audited, no throughput was independently meter-verified, and no cost data were audited. Where a company gives a nameplate figure, the report says so. Where a figure is an estimate - for example, a facility's total throughput inferred from an EV-equivalent - the report labels it an estimate and gives the assumption. Where two sources disagree, the disagreement is shown rather than averaged.")
p("Readiness is classified in five states, defined so that a facility can move only when evidence changes:", )
S.append(Table([
    [Paragraph("Status", CELLB), Paragraph("Definition used in this report", CELLB)],
    [Paragraph("Operational", CELL), Paragraph("Commercial feed throughput is reported and the site is running at or near nameplate; no construction or commissioning activity is outstanding.", CELL)],
    [Paragraph("Operating / ramping", CELL), Paragraph("The site is in commercial operation but has stated or reported that it is below nameplate, with no public ramp schedule.", CELL)],
    [Paragraph("Commercial prototype", CELL), Paragraph("A dedicated near-commercial line is operating to generate performance data; scale-up is the next step, not a finished plant.", CELL)],
    [Paragraph("Announced / planned", CELL), Paragraph("Final investment decision, permit or approval exists, but the facility is not operating. Construction status may be unknown or stalled.", CELL)],
    [Paragraph("Halted", CELL), Paragraph("Construction stopped, operations ceased, or the project was sold without a confirmed restart.", CELL)],
], colWidths=[32 * mm, 142 * mm], style=TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
])))
S.append(Spacer(1, 5))


# ---------------------------------------------------------------- 2 yields and cost
h1("2. Recovery yields, process routes and cost structure")
p("Lithium-ion recycling is a sequence, not a single technology. End-of-life packs are discharged, dismantled and shredded mechanically to produce black mass, a concentrated mixture of cathode and anode materials. Black mass is then treated hydrometallurgically, usually by acid leaching and solvent extraction, or pyrometallurgically in a smelter. Mechanical routes recover aluminium, copper, steel and plastics; the economic value of the rest depends on the refining step. Hydrometallurgy generally achieves higher recovery of nickel, cobalt and copper and can recover lithium, whereas pyrometallurgy is simpler and more tolerant of mixed feed but typically loses lithium to slag.")
p("Published recovery figures cluster in a consistent range. Umicore reports more than 95 per cent nickel recovery from its Hoboken process and describes the same route as recovering over 95 per cent of valuable and critical metals from black mass at Fortum's Harjavalta plant. Fortum states that 95 per cent of valuable and critical metals from black mass can be recovered and returned to the cycle. European law then sets the performance floor: recycling efficiency of at least 65 per cent by average weight for lithium-based batteries by the end of 2025, rising to 70 per cent by 2030; recovery of at least 90 per cent of cobalt, copper, lead and nickel by 2027, rising to 95 per cent by 2031; and lithium recovery of 50 per cent by 2027, rising to 80 per cent by 2031. The gap between the 2025 and 2030 recycling-efficiency targets is five percentage points; the gap between lithium recovery targets is 30 points. That is the policy pressure point, because lithium is the hardest major element to recover and the one whose value per tonne is most volatile.")
p("Two cautions apply. First, recovery efficiency and recycling efficiency are different metrics: the former measures metal recovered relative to metal in the feed, the latter measures material recovered by weight relative to feed. A plant can meet a metal-recovery target while its overall weight-based efficiency is lower. Second, chemistry matters. Nickel- and cobalt-rich NMC and NCA packs have a much higher recovered value per tonne than lithium iron phosphate packs, which contain little cobalt or nickel. As LFP's share of EV sales and new storage rose sharply - the IEA recorded LFP at 40 per cent of EV sales and 80 per cent of new battery storage in 2023 - the average value per tonne of black mass falls, even where recovery rates are similar. Any business case that assumes a constant NMC-like value per tonne across a shifting chemistry mix is optimistic.")
p("Cost structures are the weakest part of the public evidence. There is no audited, comparable cost curve for battery recycling. Published numbers differ by feed basis, scale, region and whether capital or operating costs are included. The defensible structure has six buckets. Collection and transport is usually the largest and most dispersed cost, because feedstock arrives mixed, regional and intermittent; it is also the step most sensitive to competition from new-cell scrap and to the rising cost of logistics. Dismantling and discharge require trained labour and fire-safe storage. Mechanical shredding and separation are capital-intensive and produce relatively low-value residues. Hydrometallurgical refining carries reagent, energy, effluent and permits costs, and its economics depend on metal prices and on having a large enough feed to run continuously. Compliance, insurance and thermal-runaway safety are real recurring costs that are often omitted from early-stage business cases. Working capital matters because feedstock is paid before metal is sold and because black-mass markets can price sharply.")


# ---------------------------------------------------------------- 3 table
h1("3. Infrastructure map")
p("Table 1 lists 13 facilities in seven countries. Status is as reported in the cited source and reflects the position in December 2026; where a source gives a date, it is used. Throughput bases are stated explicitly. Rows are ordered by status, then by country and capacity, not by size of impact.", SMALL)

hdr = [Paragraph(x, CELLH) for x in ["Facility, location and country", "Owner", "Annual throughput (stated basis)", "Status", "Src"]]
rows = [
    ["Redwood Materials, Sparks, Nevada, United States", "Redwood Materials (JB Straubel)", "60,000 t critical minerals recovered in 2025 (output); campus receives over 20 GWh of batteries per year for recycling (feed)", "Operating", "1, 2"],
    ["Redwood Materials, Berkeley County, South Carolina, United States", "Redwood Materials", "20,000 t/yr critical minerals nameplate (output); not at full capacity at opening", "Operating, ramping", "2"],
    ["Cirba Solutions, Wixom, Michigan, United States", "Cirba Solutions", "23,000 t/yr listed recycling capacity", "Operating", "3"],
    ["Cirba Solutions, Lancaster, Ohio, United States", "Cirba Solutions", "15,000 t/yr black mass (expansion); total site throughput not public", "Operating; expansion capacity", "4, 5"],
    ["Glencore Battery Recycling (ex-Li-Cycle), Rochester (Greece), New York, United States", "Glencore", "35,000 t/yr black mass design; never operated", "Halted 2023; assets sold 2025, no restart", "6, 7"],
    ["Revolt Ett (former Northvolt), Skellefteå, Sweden", "Lyten (acquisition agreement March 2026)", "8,500 t/yr installed; 125,000 t/yr was a planned ultimate figure", "Halted; sale agreed, restart pending", "8, 9"],
    ["Hydrovolt, Fredrikstad, Norway", "Hydrovolt (Norsk Hydro - Northvolt JV)", "12,000 t/yr battery packs, about 25,000-30,000 EVs", "Operating since May 2022", "10, 11"],
    ["Fortum Battery Recycling, Harjavalta, Finland", "Fortum", "3,000 t/yr black mass; possible expansion to 28,000 t/yr", "Operating since 2023", "12, 13"],
    ["Umicore, Hoboken, Belgium", "Umicore", "7,000 t/yr batteries and production scrap (industrial pilot)", "Operating since 2011 (pilot)", "14"],
    ["Veolia, Amnéville, Grand Est, France", "Veolia", "7,000 t/yr black mass at full operation, about 20,000 t batteries; about 500 t processed in 2026", "Operating, commissioning", "15, 16"],
    ["EcoBatt, Hemmant, Brisbane, Australia", "EcoBatt", "30,000 t/yr lithium battery shredding (planned)", "Planned; commissioning Q4 2027", "17"],
    ["Renewable Metals, Kewdale, Western Australia", "Renewable Metals", "960 t/yr module shredder ramping to 2,000 t/yr pack shredder", "Commercial prototype, 2026-2028", "18"],
    ["Calibre Metals, Wagga Wagga, New South Wales, Australia", "Calibre Metals", "3,000 t/yr lithium-ion batteries (approved)", "Approved; construction pending", "19"],
]
data = [hdr] + [[Paragraph(c, CELL) for c in r] for r in rows]
t = Table(data, colWidths=[63 * mm, 33 * mm, 52 * mm, 32 * mm, 10 * mm], repeatRows=1)
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
]))
S.append(t)
S.append(Spacer(1, 3))
S.append(Paragraph("Table 1. Stated lithium-ion battery recycling capacity, selected facilities, December 2026. Throughput bases differ and are not additive. Sources: [1]-[19].", TINY))

p("Four patterns emerge. First, scale is clustered. Redwood Materials reports 60,000 tonnes of critical minerals output in 2025 from Nevada and a further 20,000 tonnes of nameplate capacity in South Carolina. Cirba Solutions lists 23,000 tonnes per year at Wixom and a 15,000-tonne-per-year black-mass expansion at Lancaster. Those three North American sites account for the largest single numbers in the table, but they are not comparable: Redwood reports product, Cirba reports processing capacity, and only one Cirba figure is black-mass input. Second, Europe's largest operating plant by pack throughput is Hydrovolt at 12,000 tonnes per year, while Europe's largest hydrometallurgical black-mass plants are Fortum at 3,000 tonnes and Veolia at 7,000 tonnes at full operation. A pack-throughput figure and a black-mass figure can differ by a factor of three or more, so ranking countries by a single number is misleading.")
p("Third, the announced and planned tier is much larger than the operating tier in Oceania and in specific European segments. EcoBatt's 30,000-tonne-per-year lithium shredding line is more than fifteen times the throughput of the operating Renewable Metals prototype in Western Australia, and it is not due until late 2027. Calibre Metals' 3,000-tonne Wagga Wagga plant is approved but not built. In Europe, the contrast is less extreme but still present: Fortum's 3,000-tonne operating plant sits against a possible expansion to 28,000 tonnes, and Umicore's 7,000 tonnes is explicitly an industrial pilot rather than a commercial-scale line. Fourth, two of the largest announced designs have not operated at all. Rochester was designed for 35,000 tonnes a year and stopped in 2023; Revolt Ett's 125,000-tonne figure was a planned ultimate capacity, against 8,500 tonnes actually installed. Treating either as current supply would be a material overstatement.")

# ---------------------------------------------------------------- 4 regions
h1("4. Regional assessment")
h2("4.1 North America: large back-end capacity, constrained feedstock")
p("North America has the most visible back-end capacity. Redwood Materials operates in Sparks, Nevada, and Berkeley County, South Carolina. The Nevada campus produced 60,000 tonnes of critical minerals in 2025 and receives more than 20 GWh of batteries a year for recycling; the South Carolina plant, opened in November 2025 at a reported $3.5 billion, is designed for 20,000 tonnes a year of critical minerals but was not at full capacity at opening, and the company did not provide a ramp-up timeline. Cirba Solutions operates a 23,000-tonne-per-year facility at Wixom, Michigan, and has an operating lithium-ion site at Lancaster, Ohio, where a DOE-supported expansion is designed to process 15,000 tonnes of black mass a year and produce LFP powder; the total site throughput is not public. Glencore's Rochester hub, originally Li-Cycle's, was designed for 35,000 tonnes a year of black mass, stopped construction in 2023 after equity could not be raised against a $475 million DOE loan, and passed to Glencore in a $40 million bankruptcy asset purchase that closed in August 2025. Glencore cleared $44 million in contractor liens in late 2025 but had announced no restart by the report date.")
p("The policy environment supports upstream and midstream production. Section 45X of the U.S. Internal Revenue Code provides a production credit of $35 per kilowatt-hour for battery cells, $10 per kilowatt-hour for modules using cells, and 10 per cent of production costs for electrode active materials and applicable critical minerals, with a phase-down for minerals produced after 2030. That is an output-based incentive for cells and modules and a cost-based incentive for materials, which matters for recyclers that produce cathode active material or refined salts rather than cells. It does not directly pay for collection or dismantling, so a recycler that stops at black mass captures less of the credit stack than one that integrates upward. The 2026 U.S. policy environment has also shifted attention to supply-chain security and permitting, but the binding constraint for most projects remains feedstock and offtake, not tax credits.")


h2("4.2 Europe: fragmented capacity, strict regulation, black-mass dependence")
p("Europe's operating fleet is smaller in tonnage than North America's but more regulated. Hydrovolt's Fredrikstad plant has run since May 2022 with a capacity of 12,000 tonnes of battery packs a year, equivalent to 25,000-30,000 vehicles; it is the largest facility in the Nordic region. Hydrovolt ended a planned French dismantling project in early 2026 and is refocusing on the Nordics, a reminder that announced European capacity is also subject to strategic reversal. Fortum's Harjavalta plant began commercial operations in 2023 with 3,000 tonnes a year of black-mass processing and can recover about 95 per cent of valuable and critical metals; a possible expansion to 28,000 tonnes is supported by a EUR 84.6 million Business Finland grant but is not built. Umicore's Hoboken smelter, commissioned in 2011, has 7,000 tonnes a year of capacity for batteries and production scrap and is described as an industrial pilot. Veolia opened its Amnéville plant in Grand Est on 12 November 2026, with a full-operation design of 7,000 tonnes a year of black mass, equivalent to about 20,000 tonnes of batteries, and more than 90 per cent recovery of cobalt, nickel and copper; it had processed only about 500 tonnes of black mass in 2026. That ramp is the norm: commissioning is slow, and a November opening should not be read as a 7,000-tonne business today.")
p("The regulatory framework is the most demanding in the world. Regulation (EU) 2023/1542 has applied since 18 February 2024 and sets recycling-efficiency and material-recovery targets in Annex XII. The Commission's 2026 review concluded the targets remained fit for purpose. The practical effect is to make lithium recovery the binding compliance constraint: 50 per cent by 2027 and 80 per cent by 2031, against 90-95 per cent for cobalt, copper and nickel. The regulation also sets minimum recycled content from 18 August 2031 - 16 per cent cobalt, 6 per cent lithium and 6 per cent nickel for industrial, SLI and EV batteries, with 12 per cent lithium in the 2031 tranche for certain batteries - and introduces battery passport and QR-code labelling. Those requirements create a compliance market for testing, documentation and traceability, but they also raise the cost of small-scale operations and favour integrated players.")


h2("4.3 Oceania: prototype now, plant later")
p("Oceania's operating base is the smallest and least proven. Renewable Metals operates a hydrometallurgical prototype at Kewdale, Western Australia, with a 960-tonne-per-year module shredder and a pack shredder ramping to 2,000 tonnes a year; the ARENA-funded project runs from 2026 to early 2028 and is intended to support feasibility and final investment decision for a proposed commercial plant in New South Wales's Hunter region. ARENA states that domestic recycling and refining can reduce cell-level emissions by 40-50 per cent and cell manufacturing costs by 30-50 per cent compared with virgin materials; those are project targets and claims, not measured plant performance. EcoBatt is developing a AUD 60 million all-chemistries facility at Hemmant, Brisbane, with a lithium battery shredding line designed for more than 30,000 tonnes a year and commissioning planned for the fourth quarter of 2027; Queensland has committed AUD 11.4 million (about USD 7.5 million) toward it. Calibre Metals' 3,000-tonne-per-year Wagga Wagga plant was approved by the NSW Independent Planning Commission in late November 2026, subject to conditions on fire, air and water, but construction has not started.")



# ---------------------------------------------------------------- 5 policy
h1("5. Regulatory and economic incentives")
p("The European Battery Regulation is the only regime in this review that sets both performance and product requirements. Its recycling-efficiency and material-recovery targets are dated and measurable, and the Commission has confirmed they are to remain. The recycled-content rules create a demand signal for recycled cobalt, lithium and nickel from 2031, later than most recycling projects need to justify capital. The battery passport and labelling requirements support traceability and second-life assessment, but they are compliance costs that fall hardest on smaller operators. The 2026 confirmation removes near-term legal uncertainty; it does not by itself create feedstock.")
p("In the United States, section 45X is the main production incentive: $35 per kilowatt-hour for battery cells, $10 per kilowatt-hour for modules using cells ($45 for modules without cells), and 10 per cent of production costs for electrode active materials and applicable critical minerals, with a phase-down for minerals produced after 2030. The design rewards domestic production of valuable outputs, favoring integrated recyclers that can produce cathode active material or refined salts. It is less useful to a pure black-mass trader and does not address collection logistics. State programs, including procurement and deposit-return proposals, matter more for feedstock than federal tax credits, but they are heterogeneous and often slow.")
p("Australia uses grants and agency funding rather than a broad production credit. Queensland's AUD 11.4 million contribution to EcoBatt and ARENA's AUD 4.15 million contribution to Renewable Metals are project-specific investment supports, tied to a planned 30,000-tonne shredding line and a commercial prototype respectively. ARENA frames domestic recycling as a way to capture value lost through black-mass export. The incentive is staged, not a market-wide price support. Across all three regions the common gap is not a lack of recycling targets but a lack of reliable, affordable collection and a standardized method for verifying the state of health of used batteries and packs.")

# ---------------------------------------------------------------- 6 second-life brief
h1("6. Second-life feasibility brief (800-1000 words)")
psm("<b>Purpose and scope.</b> This brief assesses whether retired EV and industrial lithium-ion batteries are a viable input to grid-scale storage and commercial backup in the regions covered above. It excludes stationary batteries made for second use from new cells, and excludes vehicle-to-grid, which keeps the battery in the vehicle.")

h2("6.1 Technical case: real, but heterogeneous")
p("Retired EV batteries are widely reported to retain about 70-80 per cent of original energy capacity and power capability. A 2024 experimental dataset found that second-life packs cycled under grid-like profiles showed potential for more than a decade of service, with a health-estimation model achieving mean absolute percentage error below 2.3 per cent. A 2024 modelling study concluded that equipping about 50 per cent of EVs with vehicle-to-grid, or reusing 40 per cent of EV batteries for second life, could fully cover the European Union's stationary storage need by 2040. An earlier 2023 study estimated 32-62 TWh of global technical second-use capacity by 2050, with 2.1-4.8 TWh becoming available annually that year, using a 70 per cent state-of-health threshold. These are technical ceilings, not deployment forecasts: they assume feedstock, screening, transport, safety and grid connections can be assembled at scale, and they exclude the cost of packs and balance of plant.")
p("Heterogeneity is the main engineering risk. Packs differ in chemistry, form factor, thermal design, state of health and prior use, so screening and sorting are necessary and consume energy and labour. A 2024 Batteries review found that retired-battery procurement is the largest single cost in a second-life system, at 56 per cent of total second-life expenses, and that used batteries trade at roughly USD 60-300 per kilowatt-hour depending on market and history. It also noted that second-life packs are often discharged to only 50-60 per cent depth of discharge, against about 80 per cent for new batteries, raising cost per available kilowatt-hour even when the purchase price is lower. Standardised testing and battery-management-system integration remain immature.")

h2("6.2 Economic case: conditional and price-sensitive")
p("The economics depend on the ratio of second-life cost to new-battery cost. The IEA's 2024 assessment concluded that second-life batteries currently offer limited cost savings compared with new batteries, making them less appealing outside second-hand EV markets; falling new-battery prices are the main threat. That does not make second life unviable, but it makes it segment-specific. For long-duration, low-utilization applications - backup, peak shaving, remote microgrids - the relevant comparison is the cost of assured capacity over a long service life, not daily-cycled energy cost. A pack that costs less per installed kilowatt-hour can win even if its levelized cost of storage is higher than a new lithium system, because the application cycles rarely.")
p("Utilization evidence is a warning. A 2025 techno-economic study of containerized second-life batteries in a grid-connected hybrid system reported a levelized cost of storage of USD 0.072 per kilowatt-hour in its best configuration, but found that some configurations had annual energy output of no more than 527 kWh, annual throughput of no more than 538 kWh and equivalent full-cycle factors of 0.4-0.6 cycles per year. Those are small, partly experimental systems, not a utility fleet, but they show the failure mode: a cheap asset that is expensive to keep running because it is underused or poorly matched to the load. Well-matched packs in grid services can still earn from frequency response, peak shaving and backup. The difference is contract design, not chemistry.")


h2("6.3 Use cases and siting")
p("Grid-scale storage is the flagship use case but not the best first application for every pack. The strongest near-term fits are commercial backup and uninterruptible power, where availability and ride-through matter more than cycle life; peak shaving and demand-charge management for commercial buildings, where the asset runs a few hundred hours a year; remote and off-grid microgrids, where fuel logistics make long-lived local storage valuable; and ancillary services such as frequency response, where fast response and moderate energy throughput matter more than energy capacity. Utility-scale daily cycling is the hardest fit, because it maximises wear and exposes pack heterogeneity to high-power operation.")


h2("6.4 Verification, standards and verdict")
p("The most important operational discipline is verification. Buyers should require documented state-of-health testing, a remainder-life estimate, a thermal-history review, a cell-balancing plan and a warranty based on actual performance, not nominal nameplate. Chain of custody matters because a pack's history affects both safety and value. Without those inputs, a second-life offer is a commodity with hidden variance. Screening models are useful for triage but are not certification, and standards for testing, transport and installation are still developing and differ across the three regions.")
p("The conclusion is not that second life is a novelty or a silver bullet. It is that second life is a viable complement to new batteries for specific low-utilization, long-duration uses and a poor substitute for new cells in high-cycle or high-power applications. Deployments should be staged, measured and reversible, with clear acceptance criteria and a documented end-of-life path back to recycling. For grid-scale storage, second life is attractive only where utilization is low, service life is long and new-battery prices are high relative to pack prices; for commercial backup the case is stronger and less sensitive to cycling; for high-cycle grid services, new cells are likely to remain competitive. The binding constraints are feedstock quality, verification cost, safety and offtake, in that order.")
psm("<b>Sources for this brief:</b> [20] Nature Communications (2024), vehicle-to-grid and second-life batteries; [21] Cell Reports Physical Science (2024), second-life health estimation; [22] Nature Communications (2023), EV battery second-use capacity; [23] Batteries (2024), second-life applications and challenges; [24] IEA, Batteries and Secure Energy Transitions (2024); [25] 2025 techno-economic study of containerized second-life batteries, doi:10.1002/gch2.70150. All six were published between 2019 and 2026.")

# ---------------------------------------------------------------- 7 risks
h1("7. Risks, limitations and recommendations")
p("The main risks are feedstock competition and volume uncertainty; falling new-battery prices compressing second-life margins; chemistry shift toward LFP, which lowers metal value per tonne; regulatory change, including possible EU revisions despite the 2026 review; permitting and site constraints for fire-safe storage; financing risk for long construction periods; and difficulty verifying state of health at scale. There is also a strategic risk: overbuilding announced capacity could create a black-mass glut and depress midstream margins, while underbuilding leaves producers exporting black mass and losing value and jobs onshore.")
p("Recommendations for different audiences follow. For investors and lenders: treat nameplate capacity as a ceiling, require verified feed contracts and utilization history, and model metal prices, new-cell prices and utilization separately. For developers: sequence collection, dismantling, mechanical processing and refining, and do not assume one plant can capture the full value chain without scale. For offtakers: contract for verified state of health, residual life and safety performance, with test methods in the specification. For policymakers: harmonize second-life test protocols, fund independent verification, and pair recycling targets with collection and reporting obligations. For second-life deployers: start with backup and low-cycling applications, publish performance data, and keep a recycling path for packs that fail.")


# ---------------------------------------------------------------- references
h1("References")
refs = [
 "[1] Redwood Materials, Tahoe Campus, company website, accessed December 2026. Over 20 GWh of batteries received per year.",
 "[2] M. Ma, \"Tesla Co-Founder's Critical Minerals Plant Starts Production,\" Bloomberg, 6 November 2025. Nevada 60,000 t in 2025; South Carolina 20,000 t/yr nameplate; $3.5 billion.",
 "[3] Montana Legislature Interim Committee on Transportation, EV battery recycling plants in the United States, September 2024. Cirba Solutions, Wixom, Michigan: 23,000 t/yr.",
 "[4] U.S. DOE, National Energy Technology Laboratory, Cirba Solutions Comprehensive Final Environmental Assessment, 2023. Lancaster, Ohio: 15,000 t/yr black mass.",
 "[5] Cirba Solutions, U.S. House Natural Resources Committee testimony, 13 June 2024; cited in [4]. Lancaster expansion; DOE grants.",
 "[6] HydroMetInsight, Rochester Hub (ex Li-Cycle) - Glencore Battery Recycling, accessed 27 November 2026. 35,000 t/yr design; construction stopped 2023; no restart.",
 "[7] Westside Construction Group, Glencore Pays $44 Million in Construction Liens on Stalled Rochester Battery Hub, 14 May 2026. Halted 2023; bankruptcy 2025; $40 million purchase closed August 2025.",
 "[8] Electrive, Lyten acquires another Northvolt unit, 14 March 2026. Revolt Ett: 8,500 t/yr installed; binding agreement; restart pending.",
 "[9] ABB, ABB expands partnership with Northvolt to electrify the world's largest battery recycling facility, 2023. Revolt Ett planned ultimate capacity 125,000 t/yr.",
 "[10] Hydrovolt, Plant, company website, accessed December 2026; Electrive, Hydrovolt to recycle Iceland's EV batteries in Future, 20 October 2026. Fredrikstad: 12,000 t/yr packs; 25,000-30,000 EVs; operating since May 2022.",
 "[11] Hydrovolt, Hydrovolt invests in battery recycling capacity in France, 2 July 2024, updated February 2026. French project ended; Nordics focus.",
 "[12] Fortum, Fortum Battery Recycling opens Europe's largest closed-loop hydrometallurgical battery recycling facility in Finland, April 2023. Harjavalta: 3,000 t/yr black mass; about 95 per cent recovery.",
 "[13] Fortum, Fortum Battery Recycling to receive a grant of EUR 84.6 million from Business Finland. Possible expansion to up to 28,000 t/yr.",
 "[14] Umicore, Pyro-hydro technology and Recycling & Refining, company website, accessed December 2026. Hoboken: 7,000 t/yr; about 20,000 EV batteries; over 95 per cent nickel recovery.",
 "[15] AFP reporting via Connaissance des Energies, summarized by Win Solutions, Veolia opens EV battery metal recovery plant in Amnéville, France, 4 December 2026. Full operation 5,000-7,000 t/yr black mass; over 90 per cent Co/Ni/Cu; about 500 t processed in 2026.",
 "[16] electrive, Veolia opens battery black mass recycling plant in France, 16 November 2026. Nearly 7,000 t/yr black mass; about 20,000 t batteries; no closed-loop timeline.",
 "[17] ESS News, Australian state grant $10 million for all-chemistries battery recycling plant expansion, 30 November 2026. EcoBatt, Hemmant: over 30,000 t/yr, commissioning Q4 2027; AUD 60 million.",
 "[18] Australian Renewable Energy Agency, Commercial Prototype for Recycling Critical Minerals from Batteries, project page updated 31 August 2026. Renewable Metals, Kewdale: 960 t/yr module shredder, 2,000 t/yr pack shredder, 2026-2028.",
 "[19] Region Riverina, Wagga battery recycling plant approved despite community opposition, 26 November 2026. Calibre Metals: 3,000 t/yr.",
 "[20] On the potential of vehicle-to-grid and second-life batteries to provide energy and material security, Nature Communications, 16 May 2024, doi:10.1038/s41467-024-48554-0. 50 per cent V2G or 40 per cent second life could cover EU stationary storage by 2040.",
 "[21] Taking second-life batteries from exhausted to empowered using experiments, data analysis, and health estimation, Cell Reports Physical Science 5(5), 101941, 15 May 2024. 70-80 per cent residual capacity; over a decade of potential service; model error below 2.3 per cent.",
 "[22] Electric Vehicle Batteries Alone Could Satisfy Short-Term Grid Storage Demand by as Early as 2030, Nature Communications 14, 119 (2023). 32-62 TWh technical capacity by 2050; 2.1-4.8 TWh annual second-use capacity; 70 per cent state-of-health threshold.",
 "[23] Empowering Electric Vehicles Batteries: A Comprehensive Look at the Application and Challenges of Second-Life Batteries, Batteries 10(7), 161 (2024). Procurement 56 per cent of second-life cost; used batteries USD 60-300/kWh; depth of discharge 50-60 per cent.",
 "[24] International Energy Agency, Batteries and Secure Energy Transitions, April 2024. Limited second-life cost savings versus new batteries; up to 80 per cent retained capacity.",
 "[25] 2025 techno-economic study of containerized second-life lithium-ion batteries for grid-connected hybrid renewable systems, doi:10.1002/gch2.70150. LCOS USD 0.072/kWh in best configuration; utilization 0.4-0.6 cycles per year.",
 "[26] Regulation (EU) 2023/1542, Annex XII; European Commission, Waste Batteries: Commission finds recycling targets remain fit for purpose, 11 September 2026. Efficiency 65 per cent (2025) and 70 per cent (2030); cobalt, copper, lead and nickel recovery 90 per cent (2027) and 95 per cent (2031); lithium 50 per cent (2027) and 80 per cent (2031); recycled content from 18 August 2031.",
 "[27] 26 U.S.C. s.45X and Congressional Research Service, The Section 45X Advanced Manufacturing Production Credit. Cell credit $35/kWh; module credit $10/kWh ($45 without cells); 10 per cent of production costs for electrode active materials and critical minerals; phase-down after 2030.",
 "[28] International Energy Agency, Batteries and Secure Energy Transitions, executive summary and grid-scale storage page, 2024. LFP at 40 per cent of EV sales and 80 per cent of new battery storage in 2023.",
]
for r in refs:
    S.append(Paragraph(r, ParagraphStyle("ref", parent=SMALL, fontSize=7.1, leading=9.0, spaceAfter=2.2)))

S.append(Spacer(1, 6))
S.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=2, spaceAfter=4))
S.append(Paragraph("<b>Data note.</b> All figures are as reported by the cited source at the date of access. Capacity figures are not audited and are not additive. \"t\" means metric tonnes unless stated. \"GWh\" means gigawatt-hours. The report contains no forward-looking guarantee; dates and statuses reflect public reporting as of 5 December 2026 and may have changed.", SMALL))

doc.build(S, canvasmaker=NumberedCanvas)
print("built", OUT)
