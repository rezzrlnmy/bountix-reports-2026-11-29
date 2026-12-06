"""Build the Bountix UAM infrastructure research report (bounty cmxbg6e9x00uoo30xugb47hq0)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import PageBreak, Spacer, KeepTogether, Paragraph, NextPageTemplate
from reportlab.graphics.shapes import Drawing, Rect, String, Line

import report_kit as rk

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxbg6e9x00uoo30xugb47hq0.pdf"

W, H = A4
MARGIN_L = 17 * mm
MARGIN_R = 17 * mm
CONTENT_W = W - MARGIN_L - MARGIN_R

NAVY = rk.NAVY
TEAL = rk.TEAL
SAND = rk.SAND
GREY = rk.GREY


def h1(t):
    return Paragraph(t, rk.h1)


def h2(t):
    return Paragraph(t, rk.h2)


def h3(t):
    return Paragraph(t, rk.h3)


def p(t, s=None):
    return rk.P(t, s or rk.body)


def b(t):
    return rk.B(t)


def n(i, t):
    return rk.N(i, t)


def table(caption, header, rows, widths, font=7.6):
    return rk.TBL(caption, header, rows, widths, font=font)


def callout(title, text):
    return rk.C(title, text)


# ----------------------------------------------------------------------------
# Chart: FAA/MITRE unconstrained AAM departures, Year 1-6 (thousands)
# ----------------------------------------------------------------------------
def demand_chart():
    d = Drawing(480, 210)
    x0, x1, y0, y1 = 62, 452, 34, 168
    vmax = 3000
    labels = ["Y1", "Y2", "Y3", "Y4", "Y5", "Y6"]
    vals = [42.405, 323.038, 616.115, 1029.883, 1826.525, 2820.956]

    # gridlines and y labels
    for v in (0, 1000, 2000, 3000):
        y = y0 + (v / vmax) * (y1 - y0)
        d.add(Line(x0, y, x1, y, strokeColor=colors.HexColor("#c9d2d8"), strokeWidth=0.6))
        d.add(String(x0 - 8, y - 3, f"{v:,}", fontName="Helvetica", fontSize=7.2,
                     fillColor=GREY, textAnchor="end"))

    bw = 44
    gap = (x1 - x0 - 6 * bw) / 5
    for i, v in enumerate(vals):
        x = x0 + gap + i * (bw + gap)
        h = (v / vmax) * (y1 - y0)
        d.add(Rect(x, y0, bw, h, fillColor=colors.HexColor("#0f6f6c"), strokeColor=None))
        d.add(String(x + bw / 2, y0 + h + 6, f"{v:,.0f}", fontName="Helvetica",
                     fontSize=6.9, fillColor=NAVY, textAnchor="middle"))
        d.add(String(x + bw / 2, y0 - 12, labels[i], fontName="Helvetica", fontSize=7.4,
                     fillColor=GREY, textAnchor="middle"))

    d.add(Line(x0, y0, x1, y0, strokeColor=colors.HexColor("#12314f"), strokeWidth=1.0))
    d.add(String((x0 + x1) / 2, 12, "Annual AAM departures, unconstrained forecast (thousands)",
                fontName="Helvetica", fontSize=7.8, fillColor=GREY, textAnchor="middle"))
    return d


# ----------------------------------------------------------------------------
# Page furniture
# ----------------------------------------------------------------------------
def cover(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#0f2537"))
    canv.rect(0, 0, W, H, fill=1, stroke=0)
    canv.setFillColor(TEAL)
    canv.rect(0, H * 0.545, W, 3.2, fill=1, stroke=0)

    canv.setFillColor(colors.HexColor("#9fc7c4"))
    canv.setFont("Helvetica-Bold", 9)
    canv.drawString(MARGIN_L, H - 58 * mm, "BOUNTIX  |  RESEARCH REPORT  |  2019-2026 EVIDENCE WINDOW")

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 27)
    canv.drawString(MARGIN_L, H - 92 * mm, "Urban Air Mobility")
    canv.drawString(MARGIN_L, H - 103 * mm, "Infrastructure Economics")
    canv.setFont("Helvetica", 13.5)
    canv.setFillColor(colors.HexColor("#dfe8ee"))
    canv.drawString(MARGIN_L, H - 118 * mm,
                    "eVTOL charging networks, airspace integration hurdles, and")
    canv.drawString(MARGIN_L, H - 126 * mm,
                    "commuter adoption forecasts worldwide")

    canv.setStrokeColor(colors.HexColor("#2c4a63"))
    canv.setLineWidth(0.8)
    canv.line(MARGIN_L, H - 142 * mm, W - MARGIN_R, H - 142 * mm)

    canv.setFillColor(colors.HexColor("#dfe8ee"))
    canv.setFont("Helvetica", 9)
    lines = [
        "Prepared for Bountix order cmxbg73mo00vao30x6zeyso9q",
        "Bounty ID: cmxbg6e9x00uoo30xugb47hq0",
        "Category: research report  |  Experience level: junior",
        "6 December 2026",
        "14 public sources, all accessed 6 December 2026",
    ]
    y = H - 155 * mm
    for line in lines:
        canv.drawString(MARGIN_L, y, line)
        y -= 14

    canv.setFillColor(colors.HexColor("#8fa7b6"))
    canv.setFont("Helvetica", 8)
    canv.drawString(MARGIN_L, 42 * mm,
                    "Evidence base: engineering standards, aviation authority publications, peer-reviewed")
    canv.drawString(MARGIN_L, 34 * mm,
                    "survey research and official statistics. No manufacturer press releases are relied on")
    canv.drawString(MARGIN_L, 26 * mm,
                    "without independent corroboration. No Bountix account credentials or payment rail used.")
    canv.restoreState()


def later(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#12314f"))
    canv.setFont("Helvetica-Bold", 7.6)
    canv.drawString(MARGIN_L, H - 16 * mm, "BOUNTIX RESEARCH REPORT")
    canv.setFont("Helvetica", 7.6)
    canv.setFillColor(GREY)
    canv.drawRightString(W - MARGIN_R, H - 16 * mm,
                        "Urban air mobility infrastructure economics  |  6 December 2026")
    canv.setStrokeColor(colors.HexColor("#b9c4cc"))
    canv.setLineWidth(0.6)
    canv.line(MARGIN_L, H - 19 * mm, W - MARGIN_R, H - 19 * mm)

    canv.setStrokeColor(colors.HexColor("#b9c4cc"))
    canv.line(MARGIN_L, 16 * mm, W - MARGIN_R, 16 * mm)
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(MARGIN_L, 11 * mm, "Bounty cmxbg6e9x00uoo30xugb47hq0  |  Order cmxbg73mo00vao30x6zeyso9q")
    canv.drawRightString(W - MARGIN_R, 11 * mm, f"Page {doc.page}")
    canv.restoreState()


# ----------------------------------------------------------------------------
# Document
# ----------------------------------------------------------------------------
def build():
    from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame

    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=MARGIN_L, rightMargin=MARGIN_R,
        topMargin=24 * mm, bottomMargin=20 * mm,
        title="Urban Air Mobility Infrastructure Economics",
        author="Bountix research report",
        subject="eVTOL charging, airspace integration, commuter adoption forecasts",
    )
    frame = Frame(MARGIN_L, 20 * mm, CONTENT_W, H - 44 * mm, id="main",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    cover_frame = Frame(MARGIN_L, 20 * mm, CONTENT_W, H - 44 * mm, id="cover",
                       leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover_frame], onPage=cover),
        PageTemplate(id="later", frames=[frame], onPage=later),
    ])

    s = []
    A = s.append

    A(NextPageTemplate("later"))
    A(Spacer(1, 4))
    A(PageBreak())
    A(p("<b>Executive summary</b>", rk.h1))
    A(p("Urban air mobility (UAM) is an infrastructure business that is often described as an aircraft business. "
       "The aircraft may be certified before the pad, the transformer, the fire-suppression plan or the airspace procedure exists, "
       "and those ground elements set the cost, the schedule and the siting rules. This report assesses the foundational "
       "infrastructure requirements for passenger eVTOL services: vertiport design standards and land use, electrical grid "
       "interconnection and renewable integration, regulatory treatment of low-altitude airspace in the United States, the "
       "European Union and the United Kingdom, and commuter willingness to pay for aerial commute services. It is written for "
       "municipal planners and infrastructure developers who must commit capital and land before the operating model is proven."))

    A(p("The central finding is that the binding constraint is not the aircraft but the rate and cost of charging power. "
       "Six surveyed eVTOL original equipment manufacturers reported peak direct-current charging from 300 kW to 1 MW, "
       "with battery capacities of 130 kWh to more than 300 kWh (NREL 2023). NREL recommends planning for 1 MW and "
       "potentially higher per site to align with utility upgrade timelines. In its four modelled sites, charging increased "
       "site load demand by six to seven times, while the existing infrastructure was usually designed for only two to three "
       "times the present demand. One site had an 80 kW transformer about 200 feet away with insufficient capacity. "
       "The practical consequence is that a vertiport is, first, an electrical interconnection project that happens to have a "
       "landing pad, and only secondarily a passenger facility."))

    A(p("Capital costs are wide enough that a single number would be misleading. The U.S. Government Accountability Office "
       "collected stakeholder estimates of USD 500,000 to more than USD 10 million for individual AAM infrastructure projects, "
       "with a Booz Allen Hamilton estimate of about USD 30,000 per eVTOL landing spot when a parking garage is retrofitted, "
       "and an estimate above USD 10 million to retrofit an entire parking structure (GAO 2023). A small one-to-three-pad "
       "facility is modelled at about USD 200,000 in construction and USD 600,000 to USD 900,000 in annual operating cost, "
       "while a larger vertibase with three pads and six parking pads is modelled at about USD 500,000 (Perez, Zou and Farazi 2025, "
       "following Johnston et al. 2020). A Los Angeles stakeholder described a vertiport with terminal, landing area and "
       "charging at about USD 4 million, and a developer reported a contract minimum of USD 7 million for two pads plus "
       "terminal, charging and parking. Network projections for 38 U.S. metropolitan areas exceed USD 4.5 billion cumulatively "
       "by 2045 (GAO 2023). The spread is a feature of the evidence, not a defect in it: scope, land value, grid reinforcement "
       "and terminal quality move the number by two orders of magnitude."))

    A(p("Demand forecasts are equally sensitive to assumptions. The FAA, drawing on MITRE research sponsored by the agency, "
       "projects 42,405 unconstrained AAM departures in the first full year after entry into service and 2,820,956 by the "
       "end of year six, with a fleet growing from four to 283 aircraft (FAA 2025). Those figures exclude air traffic limits, "
       "vertiport capacity and location, and therefore represent potential rather than realized demand. For planning, "
       "the report converts them into three transparent cases: a slow case at half the unconstrained forecast, a base case "
       "at the forecast itself, and a fast case at one and a half times (author's arithmetic, not an official projection). "
       "At the network scale, the capital envelope implied by multiplying cited per-site ranges by cited vertiport counts "
       "spans roughly USD 0.5 billion to USD 35 billion, which is an envelope for sensitivity testing, not a budget."))

    A(p("Consumer evidence supports a premium for time, not for novelty. In a survey of 1,622 U.S. respondents, 71.9 percent "
       "were willing to pay more for an eVTOL trip that saved time, with acceptable premiums of USD 1.39 to USD 1.66 per minute "
       "of time saved and a mean of USD 5.31 per mile against ride-hailing costs of USD 1 to USD 2 per mile (Ison 2024). "
       "Median acceptable prices clustered between USD 150 and USD 200. Younger urban respondents were more willing to pay "
       "a premium. The implication for planners is that fare design should be tied to demonstrated trip-time savings and "
       "reliability, and that vertiport siting near origins and destinations is a pricing input, not an amenity."))

    A(p("Regulatory status is the area where commentary most often blurs proposed rules into law. The United States issued "
       "a final rule in November 2024 establishing pilot certification and powered-lift operating requirements; a draft "
       "vertical flight infrastructure advisory circular is open for comment until 11 January 2027, and the current "
       "engineering brief remains interim guidance (FAA 2023, 2026). The European Union issued the small-category VTOL "
       "Special Condition, Issue 2, in June 2024, covering aircraft with up to nine passengers and 5,700 kg, with a "
       "Category Enhanced requirement for operations over congested areas or commercial air transport (EASA 2024). "
       "Means of compliance are separate documents: the fifth publication of the VTOL means of compliance was issued on "
       "5 November 2026 and does not itself certify an aircraft (EASA 2026). The United Kingdom has adopted SC-VTOL Issue 2 "
       "as its intended certification basis and has set an ambition for initial commercial passenger operations by the end "
       "of 2028, but the enabling regulatory change is still under development after a consultation that closed on "
       "29 January 2026 (UK CAA 2026). Only the U.S. powered-lift rule and the EU special condition can be described as "
       "in force today; the U.K. framework, the U.S. draft advisory circular and the remaining operating rules are "
       "proposed, committed or interim."))

    A(p("The report closes with a roadmap and eight actions for planners and developers: coordinate grid work at master "
       "planning stage rather than after lease signing; size charging in modular blocks starting at 1 MW with a documented "
       "expansion path; design for battery fire suppression, thermal runaway containment and hazardous-materials storage; "
       "assemble land with airspace and obstruction constraints already mapped; integrate with surface transport; monitor noise "
       "against the published EASA effective perceived noise level limits; stage procurement against a certification gate; "
       "and publish operating data so that later investors can price the risk."))

    A(callout("Bottom line for a municipal capital plan",
              "Fund the electrical and safety envelope as a first-order capital item, not as an upgrade after the pad is built. "
              "Treat vertiport capacity as a sequence of modular grid-connected blocks, and make the operating agreement "
              "contingent on a utility load study, a fire-code review and a certified aircraft. The cost evidence supports a "
              "planning range of USD 0.2 million for a minimal pad cluster to more than USD 10 million for a complex site "
              "(GAO 2023), with annual operating costs of roughly USD 0.6 million to USD 0.9 million for a small facility "
              "(Perez et al. 2025)."))
    A(Spacer(1, 8))
    A(p("<b>Scope and method.</b> The evidence window is 2019 to 2026, with later institutional documents used where they "
       "describe earlier policy. Sources are engineering standards, aviation authority publications, a peer-reviewed "
       "cost study, a survey-based willingness-to-pay study, a NASA acceptance review, and official energy price statistics. "
       "Figures are attributed in text to a named publisher and year and numbered in the source list. Projections are labeled "
       "as such, with their basis. Calculations by the author are identified as such and use only inputs stated in the text. "
       "No manufacturer press release is used without independent corroboration. The report does not use Bountix account "
       "credentials, does not contact Bountix, and makes no purchases.", rk.body_small))

    A(p("1. The physical and economic floor: aircraft energy and charging", rk.h1))

    A(p("An eVTOL aircraft is a battery-electric aircraft with distributed electric propulsion. Its infrastructure problem is "
       "that it must absorb large amounts of energy in a short dwell time, at a point where the surrounding electrical "
       "service may have been designed for a building load two orders of magnitude smaller. The NREL study commissioned by "
       "the Federal Aviation Administration contacted six OEMs, several of which provided no performance data and the rest only "
        "partial data. Peak direct-current "
       "charging power ranged from 300 kW to 1 MW, battery energy capacities ranged from 130 kWh to more than 300 kWh, and "
       "the surveyed aircraft required at least 5 percent of onboard energy capacity for takeoffs (NREL 2023). All aircraft "
       "fit within roughly a 50 by 50 foot footprint. No OEM was considering battery swapping, and several were considering "
       "ground-based liquid cooling during charging, which adds thermal-load and facility requirements beyond the electrical "
       "connection itself."))

    A(p("Those numbers explain a design rule that recurs throughout the literature. NREL recommends that vertiports plan for "
       "1 MW and potentially higher charging capacity, rather than sizing to the slowest observed OEM, so that infrastructure "
       "deployment can keep pace with utility upgrade timelines (NREL 2023). The agency's own summary describes 1 MW as "
       "the amount that powers around 800 homes, a comparison that conveys scale better than a kilowatt figure. At the "
       "site level, the difference between a constrained and an unconstrained charging case is stark: three chargers at a "
       "900 kW site produced a constrained demand profile, while an unlimited number of chargers produced up to 13.3 MW "
       "at the same site (NREL 2023). Neither number is a forecast of any real airport; both show that the number of "
       "chargers, not merely their rating, determines the interconnection obligation."))

    A(h2("1.1 Energy cost and the arithmetic of a charge"))
    A(p("Energy is a small but real operating cost, and it is unusually easy to misstate because commercial tariffs include "
       "demand charges, time-of-use windows and network charges that a simple per-kilowatt-hour average conceals. For "
       "illustration only, the U.S. Energy Information Administration reports a 2025 national average commercial price of "
       "13.37 cents per kilowatt-hour, a residential average of 17.23 cents and an all-sector average of 13.56 cents "
       "(EIA 2026). A 200 kWh battery charged from 20 percent to 100 percent state of charge absorbs 160 kWh. At the "
       "commercial average that is about USD 21.40 of energy per full charge, or about USD 5.35 per seat on a four-seat "
       "aircraft. This is author's arithmetic using a national average; it excludes charging losses, demand charges, "
       "tariff structure, depreciation of the charger and the possibility of on-site generation. Its purpose is to show "
       "the order of magnitude, not to set a fare."))

    A(p("The more important economic point is that energy cost per trip is secondary to capital recovery and to dispatch. "
       "A charger rated at 1 MW that is used for a few hours per day carries a large fixed cost and a modest variable cost. "
       "The infrastructure business case therefore depends on utilization, which depends on the flight schedule, which "
       "depends on aircraft availability, which depends on battery thermal management and maintenance. Infrastructure "
       "planners should treat the charger as a shared asset whose utilization is set by the operator, not as a fixed "
       "communal utility. That framing matters for risk allocation in development agreements."))

    A(h2("1.2 Capital cost evidence and its limits"))
    A(p("The cost literature is unusually thin at the project level, and the GAO report is candid about it. Stakeholders "
       "interviewed said it is challenging to provide specific, accurate cost forecasts for AAM infrastructure either at "
       "the individual project level or in aggregate. The range they offered, USD 500,000 to more than USD 10 million "
       "per project, reflects differences in location, electrification needs, whether the work is new construction or "
       "retrofit, and whether a terminal is included (GAO 2023). One stakeholder estimated that its own vertiports, with "
       "a terminal building, landing area and charging station, would cost about USD 4 million in Los Angeles, roughly "
       "four times the cost of a similar facility in Ohio. Another reported that the company was contractually required "
       "to spend at least USD 7 million on a site with two takeoff and landing spots, a passenger terminal, charging "
       "facilities and parking."))

    A(p("A separate estimate from Booz Allen Hamilton suggested that retrofitting a parking garage for AAM could cost "
       "USD 30,000 per eVTOL landing spot, while another stakeholder estimated more than USD 10 million to retrofit an "
       "entire parking structure (GAO 2023). These figures are not directly comparable: one is per landing spot, the other "
       "is per structure. They do, however, bracket the design space from a single pad inside an existing building to a "
       "multi-pad vertical take-off and landing facility with a full vertical integration of building, power and safety "
       "systems. For planning purposes the useful conclusion is that the per-spot cost is small relative to the per-site "
       "cost, so the terminal, the grid connection and the safety provisions dominate the budget."))

    A(p("At network scale, GAO reported a projection by UAM Geomatics that the cumulative cost of vertiport construction "
       "and renovation in 38 large U.S. metropolitan areas could exceed USD 4.5 billion by 2045, with variation by location "
       "(GAO 2023). That figure should be read as a low-to-mid order of magnitude for a specific set of metros and a specific "
       "period, not as a national total. A peer-reviewed cost study used by Perez, Zou and Farazi (2025) adopts a "
       "USD 200,000 construction cost for a minimal vertiport of one takeoff and landing pad plus two pads for parking, "
       "charging and maintenance, with a footprint of about 100 by 60 feet, and a USD 500,000 cost for a vertibase of "
       "about 230 by 100 feet with three takeoff and landing pads and six parking pads. The same study applies annual "
       "operating costs of USD 600,000 to USD 900,000 to the minimal facility. These are modelling assumptions, not "
       "tendered prices, and they are useful precisely because they are explicit and reproducible."))

    s.extend(table("Table 1. Indicative capital costs reported or modelled for AAM ground infrastructure. Ranges reflect differing scope; they are not quotes.",
            ["Project or element", "Indicative cost", "Basis and status", "Source"],
            [
                ["Single eVTOL landing spot retrofit in an existing structure", "About USD 30,000 per landing spot",
                 "Booz Allen Hamilton estimate reported by GAO; stakeholder estimate, not a contract", "[1]"],
                ["Minimal vertiport: one takeoff/landing pad plus two pads for parking, charging and maintenance; about 100 x 60 ft", "About USD 200,000",
                 "Johnston et al. (2020) cost assumption used in Perez, Zou and Farazi (2025); modelling input", "[10]"],
                ["Vertibase: three takeoff/landing pads plus six parking pads; about 230 x 100 ft", "About USD 500,000",
                 "Same modelling input as above; new-build or converted site assumed", "[10]"],
                ["Vertiport with terminal, landing area and charging station; Los Angeles example", "About USD 4,000,000",
                 "Stakeholder estimate reported by GAO; site-specific, roughly four times an Ohio comparable", "[1]"],
                ["Contract minimum for a two-pad site with terminal, charging and parking", "At least USD 7,000,000",
                 "Developer contract reported by GAO", "[1]"],
                ["Retrofit of an entire parking structure to accommodate a vertiport", "More than USD 10,000,000",
                 "Stakeholder estimate reported by GAO; upper end of the individual-project range", "[1]"],
                ["Cumulative vertiport construction and renovation, 38 U.S. metros, by 2045", "More than USD 4.5 billion",
                 "UAM Geomatics projection cited by GAO; network-scale, not per site", "[1]"],
            ],
            [52 * mm, 32 * mm, 66 * mm, 20 * mm], font=7.2))

    A(p("The evidence supports a planning range rather than a point estimate. A municipal plan should assume that a minimal "
       "pad cluster can be funded from a seven-figure sum, that a terminal-bearing vertiport can require a four- to "
       "seven-figure sum, and that a complex retrofit can exceed ten million dollars. It should also assume that the "
       "grid connection can cost more than the pad, because utility work is often the longest-lead item and is frequently "
       "excluded from developer budgets. The GAO finding that stakeholders could not provide accurate aggregate forecasts "
       "is itself a planning input: scenarios should be built from ranges with explicit scope assumptions, not from a "
       "single blended unit cost.", rk.body_small))

    A(p("2. Vertiport typologies, siting and land-use requirements", rk.h1))

    A(p("A vertiport is defined by function, not by architecture. The FAA describes it as an area of land, water or a "
       "structure used or intended to be used to support landing, takeoff, taxiing, parking and storage of powered-lift "
       "aircraft, with design and performance standards that the Administrator can establish (FAA 2026). A vertistop is a "
       "compact version for a single or small number of aircraft; a vertibase is a larger facility with multiple pads, "
       "parking, maintenance and passenger handling; and a full vertiport may include a terminal, retail, charging and "
       "airside integration. The FAA's current design guidance, Engineering Brief 105A, is specific to onboard-pilot "
       "aircraft operating in visual meteorological conditions with a maximum takeoff weight of 12,500 pounds, and it "
       "supplements Advisory Circular 150/5390-2D on heliport design (FAA 2024). That limitation matters: most early "
       "commercial operations will be pilot-on-board and VMC, so the brief is the relevant interim standard, not a "
       "complete airworthiness or operations rule."))

    A(p("The brief defines the physical elements that drive cost and layout: touchdown and liftoff areas, final approach "
       "areas, safety areas, approach surfaces, load-bearing areas, downwash caution areas, and charging and power systems "
       "(FAA 2024, 2026). The draft advisory circular, which closes for comment on 11 January 2027, would combine previous "
       "heliport and vertiport guidance and add standards for power and charging systems and for elevated and rooftop "
       "facilities (FAA 2026). Until it is finalized, sponsors should design to EB 105A and treat the draft as a signal of "
       "likely future requirements, not as a permit standard. Converting an existing heliport to a vertiport is possible "
       "where the load-bearing area, downwash caution area and site safety elements meet the design aircraft's sizing "
       "requirements, but it still requires a new FAA notice of construction and an airspace review (FAA 2026)."))

    A(p("Layout requirements include separation from other traffic. VFR VTOL aircraft operating under the brief must be able "
       "to enter ingress and egress routes at least 500 feet above or below aircraft arriving or departing from a runway, "
       "and must maintain 1,000 feet of separation when following or passing beneath a heavy or super aircraft (FAA 2024). "
       "Those clearances, plus the physical size of the load-bearing area and the downwash caution area, determine how "
       "many pads can share a site. A compact vertistop may fit in an existing open area; a multi-pad facility consumes "
       "land, creates a noise and downwash footprint, and requires a fire-access route that is often the constraint in "
       "dense districts. The 50 by 50 foot aircraft footprint is small, but the operational envelope around each pad is not."))

    A(h2("2.1 Recommended typologies and minimum design responses"))
    A(p("The typology below is a planning aid. It maps the three common facility forms to the evidence in this report and to "
       "the minimum design responses that reduce the risk of a costly redesign. Costs are indicative and scope-dependent; "
       "they should be replaced by site-specific estimates before any purchase order.", rk.body_small))

    s.extend(table("Table 2. Recommended vertiport typologies, indicative cost evidence and minimum design responses.",
            ["Typology", "Best-fit role", "Indicative capital evidence", "Minimum design response"],
            [
                ["Vertistop: compact pad or small pad group",
                 "Kerbside or airport-adjacent feed to an existing transport node; low-to-moderate utilization",
                 "About USD 30,000 per landing spot for a parking-garage retrofit (Booz Allen via GAO 2023); a minimal facility is modelled at about USD 200,000 (Perez et al. 2025)",
                 "Confirm structural load capacity, electrical spare capacity, noise-sensitive land use, access and a fire-water or extinguishing plan; avoid a standalone build until the operator is committed"],
                ["Vertibase: three pads plus parking and maintenance",
                 "Multi-rotor or mixed-fleet base with turning, parking, charging and light maintenance",
                 "About USD 500,000 modelled for a 230 x 100 ft site with three pads and six parking pads (Perez et al. 2025)",
                 "Provide a defined maintenance bay, battery storage and fire separation, a weather station if remote from an airport, and a grid connection sized for the charging strategy"],
                ["Full vertiport: terminal plus multiple pads, charging and passenger handling",
                 "High-demand airport shuttle or commuter node with retail, security and queuing",
                 "Stakeholder examples of about USD 4 million with terminal, landing area and charging (GAO 2023); a contract minimum of at least USD 7 million for two pads plus terminal, charging and parking (GAO 2023)",
                 "Integrate with the airport layout plan, complete an airspace review, design for battery fire suppression and hazardous-materials storage, and phase charging so utility work follows demand evidence"],
            ],
            [32 * mm, 38 * mm, 55 * mm, 45 * mm], font=7.0))

    A(h2("2.2 Siting, land use and permitting"))
    A(p("Siting decisions are made before the aircraft are ordered, which is why they deserve the most attention. The FAA's "
       "urban air mobility concept of operations encourages state and local governments to plan for infrastructure to "
       "support transportation equity, market choice and community accommodation, and recommends siting vertiports and "
       "vertistops with room for growth based on evaluated forecasts and linking them to surface transportation where "
       "possible, especially for cargo (FAA 2023). Local governments are encouraged to adopt zoning protections for airspace "
       "in and around vertiports and vertistops. Those are policy recommendations, not binding rules, but they identify "
       "the two levers that municipalities actually control: land assembly and airspace protection."))

    A(p("Permitting is a separate chain. A new vertiport that is not on an existing airport or heliport requires an FAA "
       "notice of construction, an airspace review and a determination on impacts to the safe and efficient use of navigable "
       "airspace and on the safety of persons and property on the ground; the FAA generally expects that determination "
       "within 90 days, but the FAA cautions that vertiport cases are taking longer because they are novel facilities "
       "without certificated aircraft (FAA 2026). A vertiport on a federally obligated airport must be reflected in the "
       "approved airport layout plan before the airspace review can begin, and a National Environmental Policy Act review "
       "will also be necessary (FAA 2026). Charging stations require notice in the FAA's obstruction evaluation and airport "
       "airspace analysis system for federally obligated airports and public-use, non-federally obligated airports where "
       "they could affect Part 77 surfaces (FAA 2026). These timelines should be built into the developer's schedule, "
       "because they are regulatory, not commercial."))

    A(p("Land use is where the cost evidence becomes a political question. A vertiport needs ground access for maintenance "
       "vehicles and fire appliances, a place to store and charge batteries safely, and buffer zones for noise and downwash. "
       "In dense districts those requirements can consume more land than the pad itself, and they can make a superficially "
       "cheap retrofit more expensive than a small greenfield site on the edge of the airport. The report recommends that "
       "planners screen sites against five tests before cost estimation: structural capacity for the design aircraft and "
       "pax loading; available electrical capacity or a credible upgrade path; access for emergency vehicles; noise and "
       "downshaw exposure to sensitive land uses; and a viable surface-transport connection. A site that fails any of "
       "the first three should not advance to design."))

    A(p("3. Grid interconnection, storage and renewable integration", rk.h1))

    A(p("The NREL study is the most useful public source for the electrical problem because it combines OEM charging data "
       "with modelled distribution systems at four archetypes: a general aviation terminal, a hospital, a parking garage "
       "and a large heliport (NREL 2023). The research team requested utility usage, electrical drawings, historical loads, "
       "greenhouse-gas data, resilience information and cybersecurity information; in practice only utility bills were "
       "received and used to estimate current load and tariff. That limitation is important: the study's grid conclusions "
       "are model-based on realistic synthetic feeders, not measurements of a real vertiport. The findings should be read "
       "as a stress test of typical distribution constraints, not as a site-specific engineering study."))

    A(p("The headline finding is that eVTOL charging is a large incremental load on facilities whose electrical systems are "
       "sized for building operations. Across the modelled sites, charging increased site load demand by six to seven times "
       "in most cases, while the infrastructure was usually designed to withstand only two to three times the present demand. "
       "The result is undervoltage, overload of distribution lines and transformers, and a need to upgrade the grid or install "
       "energy storage. In one case, an 80 kW transformer about 200 feet from the proposed area served a parking garage and "
       "was insufficient. Separately, eVTOL charging at one site was less than 15 percent of present load and caused no major "
       "impact (NREL 2023). That outlier is a reminder that the answer is site-specific: "
       "a facility with a large base load and a small incremental charging load can be a better candidate than a lightly "
       "loaded building with a short, high-power demand."))

    A(p("The study's constrained and unconstrained charging cases are the most useful planning inputs because they separate "
       "charger count from charger rating. With three chargers at a site, the maximum charging rate was 900 kW; with an "
       "unlimited number of chargers, the site peak reached 13.3 MW (NREL 2023). The difference is not a difference in "
       "aircraft; it is a difference in how many aircraft can charge simultaneously. A developer that assumes a single "
       "1 MW connection will understate the interconnection queue, the transformer size and the fire and housekeeping "
       "requirements for a bus of charging equipment. A developer that assumes 13.3 MW will overbuild and delay the project. "
       "The defensible approach is to size the first phase for a defined fleet and schedule, then prove the utilization "
       "before committing to the unconstrained case."))

    A(h2("3.1 Renewable integration and the limits of solar-only charging"))
    A(p("NREL analysed on-site solar photovoltaic generation and battery energy storage as a way to reduce grid impact and "
       "greenhouse-gas emissions. The finding is conditional: avoiding grid-sourced electricity by offsetting charging with "
       "solar can reduce emissions, and charging paired with photovoltaic plus battery dispatch optimized for emissions "
       "can reduce or avoid grid consumption (NREL 2023). Solar alone cannot charge an aircraft at night or during a "
       "multi-day rain period without storage, and storage has its own cost, space and safety requirements. The study does "
       "not provide a turnkey renewable design or a levelized cost of storage; it demonstrates the dispatch logic and the "
       "need for a site-specific generation, storage and charging optimization. For planners, the practical implication "
       "is to require a coupled electrical study that includes charging load, building load, available generation, "
       "storage and the utility's hosting capacity, rather than treating renewable supply as a separate procurement item."))

    A(p("The report also notes that many facilities are sized for peak demand, which can leave infrastructure underutilized "
       "and capital costs higher than necessary when actual operations approach average consumption (NREL 2023). That is a "
       "direct challenge to a common procurement instinct to specify the largest credible connection. A phased approach, "
       "with a documented expansion trigger tied to measured charging demand, can lower early capital at the cost of some "
       "operational flexibility. The trigger should be defined in the development agreement so that the utility and the "
       "operator agree on what growth looks like before either is in a position to claim it."))

    A(h2("3.2 What the evidence supports for grid planning"))
    A(p("Five planning rules follow from the sources. First, engage the utility at concept design, not after site selection; "
       "NREL's recommendation is to include the local utility as a key stakeholder during planning and conceptual design "
       "to avoid avoidable costs and delays. Second, plan for 1 MW and potentially higher, with a modular expansion path, "
       "rather than sizing to the smallest OEM. Third, model the site with a utility-led load study that includes demand "
       "charges and hosting capacity, because a simple average load will hide the peak. Fourth, treat battery storage as "
       "a possible co-investment that can defer or reduce a network upgrade, subject to a techno-economic study. Fifth, "
       "design the charging location so that it does not limit operations: the FAA has no siting criteria for AAM charging "
       "stations yet, and sponsors should refer to EB 105A's suggested charging standards while final criteria are developed "
       "(FAA 2026).", rk.body_small))

    s.extend(table("Table 3. Charging scale and grid implications from the NREL/FAA study and official price statistics.",
            ["Charging or site condition", "Scale", "Grid or operating implication", "Source"],
            [
                ["OEM surveyed peak direct-current charging", "300 kW to 1 MW per aircraft",
                 "Defines the minimum charger rating; battery capacity 130 kWh to more than 300 kWh", "[2]"],
                ["Constrained site case: three chargers", "900 kW maximum site rate",
                 "Produces a manageable load profile but a hard cap on simultaneous charging", "[2]"],
                ["Unconstrained site case: unlimited chargers", "Up to 13.3 MW site peak",
                 "Requires major distribution upgrades or storage; not a base-case assumption", "[2]"],
                ["NREL planning recommendation", "1 MW and potentially higher per site",
                 "Aligns deployment with utility upgrade timelines; about the electricity used by 800 homes", "[2]"],
                ["General aviation site example", "80 kW transformer about 200 ft away",
                 "Insufficient for eVTOL charging; illustrates the need for a utility load study", "[2]"],
                ["2025 U.S. average commercial electricity price", "13.37 cents per kWh",
                 "Energy-cost illustration only; excludes demand charges and time-of-use structure", "[12]"],
            ],
            [48 * mm, 34 * mm, 68 * mm, 20 * mm], font=7.2))

    A(p("4. Regulatory frameworks and airspace integration", rk.h1))

    A(p("The regulatory question is not whether eVTOL aircraft can be certified; it is under what operating rules they may "
       "carry fare-paying passengers, where they may operate, and who must approve the pad. The three leading jurisdictions "
       "take different paths. The United States has moved through a final rule and a new powered-lift category. The European "
       "Union has built a special condition and a maturing means-of-compliance package for small-category aircraft. The "
       "United Kingdom has adopted the European special condition as its intended certification basis and has set a "
       "commercial-operations ambition for the end of 2028, while its enabling legislation remains under development. "
       "A planner comparing jurisdictions should distinguish in-force rules, final rules, published standards, consultations "
       "and political commitments. Only the first two can be treated as fixed constraints today."))

    A(p("In the United States, the Federal Aviation Administration issued a final rule in November 2024 establishing "
       "requirements for pilot certification and powered-lift operations, and it published an updated engineering brief "
       "for vertiport design standards in December 2024 (FAA 2025). The agency's urban air mobility concept of operations, "
       "Version 2.0, provides the operational framework for corridors, vertiports and vertistops, and the AAM Implementation "
       "Plan describes the near-term work on infrastructure, standards and stakeholder coordination (FAA 2023, 2025). "
       "The current infrastructure page describes a draft advisory circular, AC 150/5390-4, on vertical flight aircraft "
       "infrastructure design, with comments due on 11 January 2027; once finalized it would cancel the existing heliport "
       "circular and Engineering Brief 105A (FAA 2026). That is a proposed standard, not an enacted one. The practical "
       "consequence is that sponsors should design to EB 105A, document compliance with the draft's likely elements, and "
       "hold a change order for anything that the final circular alters."))

    A(p("In the European Union, EASA issued the Special Condition for small-category VTOL-capable aircraft, Issue 2, in "
       "June 2024. It applies to aircraft with a passenger seating configuration of nine or fewer and a maximum certified "
       "take-off mass of 5,700 kg or less, and it requires certification in either Category Enhanced or Category Basic; "
       "aircraft intended for operations over congested areas or for commercial air transport must be certified in "
       "Category Enhanced (EASA 2024). That is an airworthiness standard, not an operating authorization. Means of compliance "
       "are how applicants demonstrate conformity, and they are published separately: the fifth publication of the VTOL "
       "means of compliance, MOC-5 SC-VTOL Issue 2, was issued on 5 November 2026 (EASA 2026). Confusing the two is a "
       "common error: a means of compliance does not make an aircraft airworthy, and a special condition does not grant "
       "an operating permit."))

    A(p("The United Kingdom has published a policy framework for new types of VTOL aircraft and a consultation that closed "
       "on 29 January 2026, followed by a reply in October 2026. The Civil Aviation Authority has adopted UK SC-VTOL "
       "Issue 2 and the associated means of compliance as its intended certification basis, and its eVTOL Delivery Model "
       "sets an ambition to have the regulatory framework and operational systems in place for initial commercial passenger "
       "eVTOL flights by the end of 2028 (UK CAA 2026). The framework is explicit that regulatory change is required "
       "across airworthiness, aerodromes, flight operations and pilot licensing, and that the frameworks needed for "
       "commercial operations at scale are not yet in place. A vertiport stakeholder working group is addressing design, "
       "obstacle limitation surfaces and volume, visual aids, rescue and firefighting services, licensing, safety management "
       "and emergency planning. Those are proposals and workstreams, not final rules."))

    A(h2("4.1 Comparison matrix: in force, proposed and committed"))
    s.extend(table("Table 4. Regulatory comparison matrix. Status distinguishes in-force rules from final rules, published standards, consultations and commitments.",
            ["Jurisdiction", "Certification and operating basis", "Status", "Commercial passenger target", "Vertiport and infrastructure position"],
            [
                ["United States (FAA)",
                 "Powered-lift definition and pilot certification/operating final rule (November 2024); EB 105A interim design guidance; UAM ConOps 2.0",
                 "Final rule in force; engineering brief interim guidance; advisory circular AC 150/5390-4 in draft, comments to 11 January 2027",
                 "Entry into service expected in the 2025-2027 planning window, with airport shuttles first",
                 "Part 157 notice, Part 77 obstruction study, layout-plan update and NEPA review; 90-day airspace determination target; charging stations require notice; no siting criteria yet"],
                ["European Union (EASA)",
                 "SC-VTOL-02 Issue 2 (June 2024): up to 9 passengers and 5,700 kg; Category Enhanced required for congested areas or commercial air transport",
                 "Special condition published and used as a certification basis; MOC-5 Issue 2 issued 5 November 2026 as means of compliance",
                 "Dependent on type certification and operating authorization; no single EU-wide entry date",
                 "Vertiport design remains governed by existing aerodrome rules and national implementation; EASA's work focuses on aircraft certification and means of compliance"],
                ["United Kingdom (CAA)",
                 "UK SC-VTOL Issue 2 and associated means of compliance as intended certification basis; CAP 3169 delivery model",
                 "Policy framework published; consultation 6 November 2025 to 29 January 2026; reply October 2026; enabling regulatory change still required",
                 "Ambition for initial commercial passenger operations by the end of 2028",
                 "Vertiport working group covers design, obstacle limitation surfaces and volume, visual aids, rescue and firefighting services, licensing, safety management and emergency planning"],
            ],
            [24 * mm, 42 * mm, 40 * mm, 32 * mm, 52 * mm], font=6.7))

    A(h2("4.2 Airspace integration hurdles"))
    A(p("Airspace integration is the constraint that least shows up in a capital budget and most affects operations. The "
       "concept of operations treats corridors, cooperative operating practices and demand-capacity balancing as the "
       "mechanism for keeping low-altitude flows predictable (FAA 2023). In practice, a vertiport must be integrated with "
       "the traffic flow around it: approach and departure paths must avoid conflicting with runway operations, and the "
       "facility must be able to enter and leave the airspace at defined altitudes. The 500-foot and 1,000-foot separation "
       "criteria in EB 105A are examples of the physical margins that such integration requires (FAA 2024). Where a site is "
       "near a busy airport, the obstacle-evaluation and airspace analysis is the gate, and the 90-day target is a "
       "performance goal rather than a guarantee (FAA 2026)."))

    A(p("Three hurdles recur in the public record. First, standards are interim: the engineering brief covers pilot-on-board "
       "VMC aircraft to 12,500 pounds, and the draft advisory circular is not final (FAA 2024, 2026). Second, the operating "
       "rules for unmanned and remotely piloted elements, urban air mobility corridors and low-altitude traffic management "
       "are still being developed, so a facility may be built before its operating concept is fixed. Third, community acceptance "
       "is a safety and scheduling issue, not a public-relations afterthought: noise, visual impact and the number and placement "
       "of vertiports affect whether residents tolerate the operations (NASA 2020). A developer that assumes a single airspace "
       "approval will discover that the approval does not equal an operating right."))

    A(p("5. Consumer behavior: perceived safety, noise tolerance and price sensitivity", rk.h1))

    A(p("Passenger acceptance is a separate evidence base from engineering performance. NASA's review of the literature and "
       "expert interviews found that prospective air taxi passengers care about their own experience and about the impact "
       "of operations on the general population; the number and placement of vertiports, the noise footprint and the "
       "environmental impact all figure into willingness to accept eVTOL aircraft (NASA 2020). The report also notes that "
       "the viability of both air taxi and personal-air-vehicle markets depends on large demand combined with willingness "
       "to pay a premium for time savings and reliability. That framing is useful because it separates two questions that "
       "are often merged: will people use the service, and will they pay enough to cover the infrastructure?"))

    A(p("The most directly relevant U.S. survey is Ison's (2024) study of 1,622 completed responses from an online panel, "
       "with a reported response rate of 85.8 percent. Respondents were willing to pay an average 71.9 percent more for "
       "time-saving eVTOL flights, with acceptable premiums of USD 1.39 to USD 1.66 per minute of time saved. The mean "
       "price per mile deemed reasonable was USD 5.31 with a standard deviation of 2.99, compared with average ride-hailing "
       "costs of USD 1 to USD 2 per mile. Median acceptable prices for a relatively short flight clustered between USD 150 "
       "and USD 200. Younger urban consumers were more willing to pay a premium; income did not significantly affect "
       "willingness to pay more, and age and marital status had some influence at lower price points (Ison 2024). The "
       "large standard deviation is a warning against treating the mean as a market price: the distribution is positively "
       "skewed, which indicates substantial price sensitivity even among respondents who express willingness to pay."))

    A(p("The survey has limits that a planner should state explicitly. It is a stated-preference study, not an observed "
       "purchase; it was fielded before broad commercial service; and it uses an online panel whose respondents are not "
       "representative of all commuters. It does, however, provide a rare quantitative link between time savings and price, "
       "which is the variable that infrastructure siting influences most directly. A vertiport placed where it saves "
       "commuters ten minutes is worth more in willingness to pay than a larger terminal that saves two minutes, even if "
       "the larger terminal has more retail and parking."))

    A(h2("5.1 Noise and the regulatory tolerance"))
    A(p("EASA's environmental protection technical specifications for VTOL-capable aircraft set maximum allowable noise levels "
       "for take-off, overflight and approach reference procedures using effective perceived noise level. The limits are "
       "floor values: 86 EPNdB for take-off, 84 for overflight and 89 for approach for aircraft with a maximum take-off "
       "mass of 80,000 kg or more, decreasing by 3 EPNdB for each halving of mass down to those floors (EASA 2024). "
       "For a 5,700 kg small-category aircraft, applying the published linear formula gives approximately 94.6 EPNdB at "
       "take-off, 92.6 at overflight and 97.6 at approach; these are author's calculations from the EASA formula, not "
       "published limits for a specific aircraft. The values illustrate why certification and community noise are linked: "
       "a lighter aircraft has a higher absolute allowance under the formula, but the same procedural and community "
       "constraints apply."))

    A(p("Noise tolerance is also a function of exposure, not just of the aircraft. A take-off over a quiet residential "
       "area may be more objectionable than a louder overflight over a corridor, and vertiport siting determines how "
       "often each occurs. The NASA review's emphasis on the number and placement of vertiports is consistent with that "
       "mechanism (NASA 2020). Planners should require noise monitoring at the property line and at representative "
       "sensitive receivers, with thresholds and a mitigation trigger, before operations begin. A single compliance test "
       "during certification does not describe a years-long operating pattern."))

    A(h2("5.2 What the evidence says about adoption"))
    A(p("The adoption evidence supports three conclusions. First, demand is plausible where the alternative is slow, unreliable "
       "or expensive, and weakest where the ground alternative is already competitive. Second, the premium that respondents "
       "describe is a time premium, so service design should optimize block time and reliability rather than adding amenities. "
       "Third, infrastructure quality is part of the product: a vertiport that is hard to find, hard to enter or slow to "
       "process passengers can erase the time savings that justify the fare (Ison 2024; NASA 2020)."))

    A(p("For forecasting, the appropriate use of consumer data is scenario weighting, not point prediction. A planner can "
       "use the survey's time-value relationship to set a fare-sensitivity assumption, then test whether the projected "
       "demand survives a 20 percent fare increase or a 20 percent reduction in promised travel time. If the base case "
       "collapses under either stress, the infrastructure is overbuilt relative to the demand it is meant to serve. "
       "That discipline is more valuable than a single adoption curve."))

    A(p("6. Adoption forecasting, scenarios and recommendations", rk.h1))

    A(p("The FAA's aerospace forecast for fiscal years 2025 through 2045 presents a national advanced air mobility demand "
       "forecast drawn from MITRE research sponsored by the agency. It covers airport shuttles, commuter air taxis, cargo "
       "feeders and medical interfacility transport. Annual departures are projected at 42,405 in the first full year, "
       "323,038 in year two, 616,115 in year three, 1,029,883 in year four, 1,826,525 in year five and 2,820,956 in year "
       "six. Daily departures rise from 116 to 7,729. The fleet is projected to grow from four aircraft to 283 (FAA 2025). "
       "The forecast is explicitly unconstrained: it does not account for air traffic requirements, airspace limitations, "
       "vertiport capacities and locations, aircraft performance, fleet size, regulations or similar constraints. Year one "
       "is defined as the entry-into-service year for the first expected use case, and no calendar year is assigned, so the "
       "figures should not be mapped to a specific year without a separate regulatory assumption."))

    A(p("Two independent supply-side estimates are also relevant. The FAA's compendium cites ASSURE's estimate that 75 to 300 "
       "vertiports will be required for each metropolitan area and 2,500 to 3,500 nationwide for a mature passenger network, "
       "while GAO (2022) estimates six vertiports for smaller metropolitan areas of 1.5 to 2.5 million people and as many "
       "as 77 for larger areas of 7 to 10 million (FAA 2025). The spread across these estimates is itself a finding: "
       "vertiport demand depends on aircraft seat capacity, average trip length, station spacing and the share of trips "
       "that are time-critical. A single metro-area count should not be used for a city-scale business case without "
       "stating those assumptions."))

    A(h2("6.1 Scenario construction"))
    A(p("The report uses three planning cases. The base case is the FAA/MITRE unconstrained forecast. The slow case applies "
       "a multiplier of 0.5 to that forecast, and the fast case applies 1.5. These are the author's planning variants, "
       "not official forecasts and not a prediction of regulatory outcomes. They are intended to test whether infrastructure "
       "decisions are robust to plausible adoption differences. The multipliers are applied to the published annual departure "
       "figures; no other inputs are changed.", rk.body_small))

    s.extend(table("Table 5. Adoption scenarios built from the FAA/MITRE unconstrained forecast. Slow and fast cases are author's arithmetic multipliers, not official projections.",
            ["Scenario", "Year 3 annual departures", "Year 6 annual departures", "Planning implication"],
            [
                ["Slow (0.5x)", "308,058", "1,410,478",
                 "Supports a phased vertiport program with modular charging and a terminal only at the highest-demand nodes"],
                ["Base (FAA/MITRE unconstrained)", "616,115", "2,820,956",
                 "Supports a network of multi-pad vertiports, grid upgrades and a terminal-bearing facility at major airports"],
                ["Fast (1.5x)", "924,173", "4,231,434",
                 "Requires earlier utility coordination, larger charging fleets and a siting strategy that can absorb growth"],
            ],
            [38 * mm, 34 * mm, 34 * mm, 64 * mm], font=7.4))

    A(p("At the network level, the report also computes an order-of-magnitude capital envelope by multiplying the cited "
       "vertiport counts by the cited per-site cost range. Two thousand five hundred sites at USD 200,000 each gives "
       "USD 500 million; three thousand five hundred sites at more than USD 10 million each gives more than USD 35 billion. "
       "That range is deliberately wide because the low and high ends come from different facility types and different "
       "years. It is a sensitivity envelope, not a budget, and it should not be presented to a council as a cost estimate. "
       "Its value is to show that the difference between a minimal-pad strategy and a terminal-bearing strategy is larger "
       "than the difference between many plausible demand forecasts. Infrastructure strategy matters more than demand "
       "precision in the early years."))

    A(demand_chart())
    A(p("Figure 1. Unconstrained FAA/MITRE AAM departure forecast, Year 1 to Year 6. The forecast is potential demand, not a "
       "service commitment, and it excludes air traffic, vertiport capacity and regulatory constraints (FAA 2025).",
       rk.caption))

    A(h2("6.2 Roadmap and recommendations"))
    A(p("The roadmap below is sequenced by decision gate rather than by calendar date, because entry-into-service dates remain "
       "uncertain. The first gate is design and permitting: the site must pass the five screening tests in Section 2.2 and "
       "the utility must complete a load study. The second gate is certification and operating authorization: the aircraft "
       "must be type certified and the operator must hold the required operating certificate. The third gate is commercial "
       "launch: a defined fleet and schedule must be committed. The fourth gate is expansion: measured utilization must "
       "justify additional pads, chargers and grid capacity. Each gate should have a written go/no-go criterion and a "
       "pre-agreed expansion trigger.", rk.body_small))

    A(n(1, "Coordinate grid work at master planning stage. Require a utility load study and a hosting-capacity assessment before land is assembled, and make the utility agreement a condition of the development agreement."))
    A(n(2, "Size charging in modular blocks beginning at 1 MW, with a documented expansion path and a cap on unconstrained charger counts until utilization is proven."))
    A(n(3, "Design the electrical and safety envelope first: battery fire suppression, thermal-runaway containment, hazardous-materials storage, emergency access and weather monitoring."))
    A(n(4, "Assemble land with airspace, obstruction and noise constraints already mapped; use the 90-day airspace determination as a schedule input, not a promise."))
    A(n(5, "Integrate with surface transport and land-use planning, including transit connections, parking and a maintenance access route."))
    A(n(6, "Monitor noise and community exposure at property-line and sensitive-receiver locations, with published thresholds and mitigation triggers."))
    A(n(7, "Stage procurement against a certification and operating-authorization gate; avoid committing to a fleet size before the operating rules are final."))
    A(n(8, "Publish operating data on utilization, energy use, downtime and complaints so that later investors and operators can price the risk."))

    A(p("For infrastructure developers, the commercial implication is to separate the capital stack into a grid and safety "
       "component that is needed in all scenarios and a passenger-terminal component that can be phased. The first component "
       "has a longer lead time and should be financed early; the second can be deferred if demand disappoints. For municipal "
       "planners, the implication is to use zoning and land-assembly authority to secure the grid and safety envelope, "
       "while treating the terminal as a private or joint-venture decision that should not block the public infrastructure "
       "works. That separation is the single most useful structural recommendation in this report.", rk.body_small))

    A(h2("6.3 Limitations"))
    A(p("The evidence has four material limitations. Cost data are stakeholder estimates and modelling assumptions, not "
       "tendered prices, and they vary with site, scope and year. The NREL grid study uses synthetic feeders and partial "
       "OEM data, so its findings are directional. The willingness-to-pay evidence is stated preference from online panels, "
       "not observed purchases. The demand forecast is explicitly unconstrained and has no calendar year. None of these "
       "limitations invalidates the planning ranges, but each one argues for scenario testing and staged investment rather "
       "than a single point estimate. The report also does not analyze currency effects, tax treatment, financing costs or "
       "insurance, which can materially change project economics.", rk.body_small))

    A(p("Appendix. Method, definitions and calculation notes", rk.h1))
    A(p("<b>Method.</b> This is a structured research synthesis. Sources were selected for authority and relevance: engineering "
       "standards and advisory circulars, aviation authority publications, a peer-reviewed cost study, a peer-reviewed "
       "willingness-to-pay study, a NASA acceptance review, and official energy price statistics. Figures were extracted "
       "from the published text or tables and are attributed to the publisher and year. Where a figure is derived, the "
       "derivation is shown in the text or in a calculation note. No proprietary data, Bountix account credentials or "
       "payment credentials were used. The report was prepared without purchasing goods or services and without submitting "
       "anything to Bountix.", rk.body_small))

    A(p("<b>Definitions.</b> A vertiport is a facility for landing, takeoff, taxiing, parking and storage of powered-lift "
       "aircraft. A vertistop is a compact version for a small number of aircraft. A vertibase is a larger facility with "
       "multiple pads, parking, maintenance and passenger handling. A vertihub is a larger, terminal-inclusive form. "
       "Peak direct-current charging power is the maximum rate at which an aircraft can accept energy at the charger. "
       "Site load increase is the incremental demand expressed as a multiple of the facility's present demand. "
       "Entry into service (EIS) is the start of commercial operations for the first use case. An unconstrained demand "
       "forecast is one that does not model air traffic, vertiport capacity, location or regulatory constraints.", rk.body_small))

    A(p("<b>Calculation notes.</b> (1) Energy per charge: 200 kWh x 80 percent = 160 kWh; 160 kWh x USD 0.1337 per kWh "
       "= USD 21.39; divided by four seats = USD 5.35 per seat. This uses the 2025 U.S. average commercial price of "
       "13.37 cents per kWh (EIA 2026) and assumes no losses, demand charges or time-of-use differential. "
       "(2) Noise allowance: EASA's take-off formula is 86 EPNdB for aircraft of 80,000 kg or more, decreasing by 3 EPNdB "
       "per halving of mass down to 86 EPNdB. For 5.7 units of 1,000 kg, the formula gives 87.0314 + 9.9673 x log10(5.7) "
       "= 94.57 EPNdB; overflight and approach use the corresponding formulas with 85.0314 and 90.0314 as constants, "
       "giving 92.57 and 97.57 EPNdB. These are author's calculations from the published EASA formula. "
       "(3) Scenario multipliers: 0.5 x and 1.5 x applied to the FAA/MITRE annual departure figures (FAA 2025). "
       "(4) Capital envelope: 2,500 sites x USD 200,000 = USD 500 million; 3,500 sites x USD 10,000,000 = USD 35 billion. "
       "The inputs are cited vertiport counts and cited per-site cost bounds; the product is an author's sensitivity envelope.",
       rk.body_small))

    A(p("<b>Source and access note.</b> All sources were accessed on 6 December 2026. Where a publication is dated after "
       "the events it describes, the publication date is given. URLs are provided in full so that each figure can be "
       "traced independently. The report contains no forecasts presented as facts and no manufacturer claims presented "
       "without independent corroboration.", rk.body_small))

    A(PageBreak())
    A(p("Sources", rk.h1))
    A(p("In-text citations give the publisher and year. Bracketed numbers in Tables 1 and 3 refer to the numbered list below. All URLs were checked on 6 December 2026.", rk.body_small))
    refs = [
        "U.S. Government Accountability Office (2023). <i>Congress Should Clarify Certain Tax Exemptions for Advanced Air Mobility</i> (GAO-23-105188). https://www.gao.gov/assets/gao-23-105188.pdf. Accessed 2026-12-06.",
        "National Renewable Energy Laboratory (2023). <i>Federal Aviation Administration Vertiport Electrical Infrastructure Study</i>, NREL/TP-5R00-86245. https://www.nrel.gov/docs/fy24osti/86245.pdf. Accessed 2026-12-06.",
        "Federal Aviation Administration (2026). <i>Advanced Air Mobility Infrastructure</i>, page last updated 4 December 2026. https://www.faa.gov/airports/new_entrants/aam_infrastructure. Accessed 2026-12-06.",
        "Federal Aviation Administration (2024). <i>Engineering Brief No. 105A, Vertiport Design, Supplemental Guidance to Advisory Circular 150/5390-2D, Heliport Design</i>. https://www.faa.gov/airports/engineering/engineering_briefs/eb_105a_vertiports. Accessed 2026-12-06.",
        "Federal Aviation Administration (2025). <i>FAA Aerospace Forecast Fiscal Years 2025-2045: Emerging Aviation Entrants, Unmanned Aircraft System and Advanced Air Mobility</i>. https://www.faa.gov/data_research/aviation/aerospace_forecasts/2025-uas-and-aam-summary.pdf. Accessed 2026-12-06.",
        "European Union Aviation Safety Agency (2024). <i>Special Condition for small-category VTOL-capable aircraft, SC-VTOL-02, Issue 2</i>, 10 June 2024. https://www.easa.europa.eu/en/downloads/139945/en. Accessed 2026-12-06.",
        "European Union Aviation Safety Agency (2026). <i>Fifth Publication of Means of Compliance with the Special Condition VTOL, MOC-5 SC-VTOL, Issue 2</i>, 5 November 2026. https://www.easa.europa.eu/en/downloads/144425/en. Accessed 2026-12-06.",
        "United Kingdom Civil Aviation Authority (2026). <i>Policy framework for new types of Vertical Take-Off and Landing (VTOL) aircraft</i>, consultation reply. https://www.caa.co.uk/publication/download/27626. Accessed 2026-12-06.",
        "Ison, D. C. (2024). Taking flight or taking a pass? Exploring factors influencing consumer willingness to pay for eVTOL travel. <i>International Journal of Aviation, Aeronautics, and Aerospace, 11</i>(1). https://commons.erau.edu/ijaaa/vol11/iss1/5/. Accessed 2026-12-06.",
        "Perez, D., Zou, B., and Farazi, N. P. (2025). Package delivery by electric vertical takeoff and landing aircraft? An attractiveness assessment. <i>Journal of Air Transport Management</i>. https://www.utrgv.edu/mecis/_files/documents/jatm-2025-package-delivery-by-evtol_attractiveness-assessment.pdf. Accessed 2026-12-06.",
        "National Aeronautics and Space Administration (2020). <i>eVTOL Passenger Acceptance</i>, NASA/CR-2020-220460. https://ntrs.nasa.gov/api/citations/20200000532/downloads/20200000532.pdf. Accessed 2026-12-06.",
        "U.S. Energy Information Administration (2026). <i>Electric Power Monthly, Table 5.3, Average Price of Electricity to Ultimate Customers by End-Use Sector</i>. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3. Accessed 2026-12-06.",
        "Federal Aviation Administration (2023). <i>Urban Air Mobility (UAM) Version 2.0 Concept of Operations</i>, 26 April 2023. https://www.faa.gov/sites/faa.gov/files/Urban%20Air%20Mobility%20(UAM)%20Concept%20of%20Operations%202.0_1.pdf. Accessed 2026-12-06.",
        "European Union Aviation Safety Agency (2024). <i>Environmental Protection Technical Specifications applicable to VTOL-capable aircraft powered by tilting rotors</i>. https://www.easa.europa.eu/en/downloads/139023/en. Accessed 2026-12-06.",
    ]
    for i, r in enumerate(refs, 1):
        A(n(i, r))

    doc.build(s)
    print("built", OUT)


if __name__ == "__main__":
    build()