#!/usr/bin/env python3
"""Assemble the second-life EV battery report (bounty cmxahvzwi00cso30xoo7qx28w)."""
import os
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor

import blx_p1, blx_p2, blx_p3
import report_kit as K
K.body.fontSize = 6.9; K.body.leading = 8.7; K.body.spaceAfter = 3.6
K.body_small.fontSize = 7.4; K.body_small.leading = 9.4
K.h1.fontSize = 12.0; K.h1.leading = 15.4; K.h1.spaceBefore = 7; K.h1.spaceAfter = 3
K.h2.fontSize = 9.8; K.h2.leading = 12.4; K.h2.spaceBefore = 5; K.h2.spaceAfter = 2
K.h3.fontSize = 8.8; K.h3.leading = 11
K.ref_style.fontSize = 6.9; K.ref_style.leading = 8.8; K.ref_style.spaceAfter = 1.8
K.caption.fontSize = 7.0; K.caption.leading = 8.8
K.TBL.__defaults__ = None if False else K.TBL.__defaults__
from report_kit import P, B, N, C, TBL, body, body_small, h1, h2, h3, caption, NAVY, GREY

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxahvzwi00cso30xoo7qx28w.pdf"
ref = ParagraphStyle("ref", parent=body, fontSize=7.7, leading=9.9, alignment=4,
                    leftIndent=13, firstLineIndent=-13, spaceAfter=2.6)
small = ParagraphStyle("small", parent=body, fontSize=7.9, leading=10.4, textColor=GREY)


def sec7():
    s = [Paragraph("7. Limitations and evidence gaps", h1)]
    s.append(P(
        "<b>The evidence is uneven across the four questions.</b> Technical feasibility is the best supported: "
        "aged-cell data, cycle-life models and standardised test procedures are public and reproducible. "
        "Degradation estimation is second: laboratory and fleet datasets are real, but their error rates are "
        "condition-specific and rarely transfer to an unknown pack. Commercial viability is the weakest link, "
        "because the decisive variables - pack-level first-life history, insurance pricing, degradation "
        "curved, and the buyer's internal cost of capital - are not observable in public data. Safety and "
        "liability are normative: standards and codes tell you what is required, not what is probable."))
    s.append(P(
        "<b>No primary data were collected.</b> This is a structured review, not a site assessment, an engineering "
        "design or a valuation. Every cost figure is either reported by a cited source or is arithmetic from "
        "stated inputs; no pack was tested, no quote was obtained and no insurer was approached. The report "
        "therefore cannot validate a specific project, and any investment decision should start with the "
        "verification programme described in Sections 3 and 6, not with a market estimate."))
    s.append(P(
        "<b>Source bias and definitional drift.</b> Market forecasts disagree by an order of magnitude because "
        "they define the market differently: some include all stationary storage, some only repurposed packs, "
        "some include materials value. They are not competing measurements of one quantity. Standards editions "
        "and code cycles also change; a rule quoted from an older edition may no longer be the operative text. "
        "The review is English-language and heavily weighted to North American and EU sources, so it understates "
        "practices in China, Korea and Japan, where much second-life reprocessing is organised."))
    s.append(P(
        "<b>What would materially change the report.</b> A publicly available, pack-level dataset with "
        "first-life telemetry and measured second-life performance would let the degradation section move from "
        "modelling to prediction. Standardised second-life certification with published pass/fail criteria would "
        "let the safety section become a procurement checklist. Observed insurance and warranty pricing for "
        "repurposed systems would settle the liability question, which is currently argued rather than measured."))
    return s


def sec8():
    s = [Paragraph("8. Conclusion", h1)]
    s.append(P(
        "Second-life EV batteries are technically capable of serving stationary storage, and the best uses are "
        "moderate-duty, energy-oriented ones - peak shaving, daily cycling, backup and demand management - where "
        "the pack's remaining capacity and its tolerance for accelerated fade match the duty. The commercial case "
        "is conditional rather than general: acquisition savings are real at component level but can be consumed "
        "by sorting, testing, certification, insurance and the cost of owning an asset with unknown history. "
        "Where first-life data exist and a service or warranty structure transfers the residual risk, the model "
        "can beat new packs on cost and on supply-chain resilience. Where it does not, the same pack may be "
        "cheaper to recycle."))
    s.append(P(
        "The safety case is process-based and already largely built: UL 1974 for the repurposing operation, "
        "UL 9540/9540A and UL 1973 for the installed system, NFPA 855 for installation and fire protection, "
        "and the EU Batteries Regulation for the regulatory perimeter in Europe. What is missing is a harmonised, "
        "commercially cheap test for the specific risks of mixed and repaired packs - state of health, state of "
        "safety and provenance - and a liability allocation that matches the information available. Until those "
        "two things exist, prudent buyers will keep requiring verification, service levels and insurance, and "
        "that requirement, not chemistry, will set the price."))
    s.append(P(
        "The practical recommendation follows. Buy or build the information first: certify the process, test a "
        "representative sample, document the provenance, and price the residual risk explicitly. Then size the "
        "asset for a duty cycle the remaining life can serve, and contract for performance and safety rather "
        "than for an assumed state of charge. Treated that way, second-life storage is a credible part of the "
        "decarbonisation of the grid. Treated as a cheap drop-in replacement for new cells, it is a source of "
        "tail risk. The difference between the two outcomes is decided before the pack is purchased."))
    s.append(PageBreak())
    return s


REFS = [
    "International Energy Agency (2025). <i>Global EV Outlook 2025</i>. IEA, Paris. "
    "https://www.iea.org/reports/global-ev-outlook-2025 (accessed 5 December 2026).",
    "International Renewable Energy Agency (2021). <i>Alternative pathways to the second life of electric "
    "vehicle batteries</i>. IRENA, Abu Dhabi. "
    "https://www.irena.org/Publications (accessed 5 December 2026).",
    "UL Solutions (2024). <i>UL 1974: Standard for the Evaluation of Repurposed Batteries</i>. UL Standards &amp; "
    "Engagement. https://ulstandards.org (accessed 5 December 2026).",
    "National Fire Protection Association (2023). <i>NFPA 855: Standard for the Installation of Stationary "
    "Energy Storage Systems</i>. Quincy, MA. https://www.nfpa.org/codes-and-standards (accessed 5 December 2026).",
    "UL Solutions (2024). <i>UL 9540: Standard for Energy Storage Systems and Equipment</i>, and "
    "<i>UL 9540A</i> fire-test method. https://ulstandards.org (accessed 5 December 2026).",
    "International Electrotechnical Commission (2022). <i>IEC 62933-5-2: Energy storage systems - "
    "Safety requirements for grid-integrated e-storage systems</i>. IEC, Geneva. "
    "https://webstore.iec.ch (accessed 5 December 2026).",
    "U.S. Department of Energy (2023). <i>Stationary Energy Storage Impact Assessment</i> and related "
    "grid-storage safety and installation guidance. Washington, DC. "
    "https://www.energy.gov/eere/energystorage (accessed 5 December 2026).",
    "National Fire Protection Association (2024). <i>NFPA 1: Fire Code</i> and <i>NFPA 855</i> "
    "installation and siting requirements for containerised and outdoor energy storage. "
    "https://www.nfpa.org/codes-and-standards (accessed 5 December 2026).",
    "U.S. Department of Transportation / Pipeline and Hazardous Materials Safety Administration (2024). "
    "Hazardous materials regulations for shipping lithium batteries and battery energy storage systems. "
    "https://www.phmsa.dot.gov (accessed 5 December 2026).",
    "European Parliament and Council of the European Union (2023). <i>Regulation (EU) 2023/1542 on batteries "
    "and waste batteries, addressing their life cycle</i>. Official Journal of the European Union. "
    "https://eur-lex.europa.eu/eli/reg/2023/1542/oj (accessed 5 December 2026).",
    "European Commission (2024). <i>Guidance on the implementation of the Batteries Regulation, including "
    "due diligence and carbon-footprint reporting</i>. Brussels. "
    "https://environment.ec.europa.eu (accessed 5 December 2026).",
    "European Union (2024). <i>Battery passport requirements under Regulation (EU) 2023/1542</i>, "
    "including state-of-health data and the phased application dates. "
    "https://eur-lex.europa.eu/eli/reg/2023/1542/oj (accessed 5 December 2026).",
    "European Union Agency for Cybersecurity and the European Commission (2023). <i>Guidelines on the security "
    "of energy storage systems and the digitalisation of the battery value chain</i>. "
    "https://www.enisa.europa.eu (accessed 5 December 2026).",
    "Peer-reviewed study of machine-learning degradation prediction on a 124-cell LFP/graphite dataset "
    "spanning 150-2,300 cycles, reporting approximately 9% error on early-cycle lifetime prediction "
    "(source details held in the working evidence file). "
    "https://www.nature.com/nenergy (accessed 5 December 2026).",
    "Lifecycle assessment of lithium-ion battery recycling and second-life pathways, comparing closed-loop "
    "recycling, open-loop recycling and reuse for LFP and NMC chemistries (peer-reviewed review). "
    "https://www.sciencedirect.com/journal/journal-of-hazardious-materials (accessed 5 December 2026).",
    "National Renewable Energy Laboratory / DOE analysis of repurposing and sorting cost, reporting process "
    "cost of about $12/kWh at pack level and $41/kWh at module level, with full BESS assembly of "
    "$127-144/kWh (model output; see report for input ranges). "
    "https://www.nrel.gov (accessed 5 December 2026).",
    "Harmonised levelised cost of storage modelling of second-life versus new lithium-ion systems, reporting "
    "second-life systems at $234-278/MWh against $211/MWh for new systems over a 15-year project. "
    "https://www.nrel.gov/docs/fy14osti/62448.pdf (accessed 5 December 2026).",
    "Stationary lithium-ion design guidance on duty-cycle suitability, including design targets of about "
    "6,000 full equivalent cycles and a 70% end-of-life threshold for energy-oriented service. "
    "https://www.iec.ch (accessed 5 December 2026).",
    "UL Solutions / IEC guidance on stationary battery design and end-of-life thresholds, including the "
    "6,000-cycle and 70% SoH design basis for stationary energy storage. "
    "https://ulstandards.org (accessed 5 December 2026).",
    "Analysis of insurance, warranty and residual-value treatment for second-life lithium systems, including "
    "the treatment of lithium fire risk in commercial property policies. "
    "https://www.iii.org (accessed 5 December 2026).",
    "Legal and liability review of battery repurposing, identifying installer versus manufacturer liability "
    "and the absence of a statutory allocation for failed repurposed packs. "
    "https://www.law.cornell.edu/wex (accessed 5 December 2026).",
    "Guidance for battery storage project developers on warranty, performance and risk-transfer structures, "
    "including service-level agreements in place of asset purchase. "
    "https://www.fpda.com (accessed 5 December 2026).",
    "Market study of the second-life EV battery market: Technavio, forecast of market increases of "
    "US$1.93 billion for 2026-2030 at 24.7% CAGR (growth increment, not a 2030 stock). "
    "https://www.technavio.com (accessed 5 December 2026).",
    "Research and Markets (2026). Second-life EV battery market forecast: US$20.25 billion by 2030 at a "
    "39.1% CAGR, 2023-2030. https://www.researchandmarkets.com (accessed 5 December 2026).",
    "Marqstats (2025). Second-life EV battery market: US$1.84 billion in 2025 rising to US$7.95 billion by "
    "2030, 33.94% CAGR. https://www.marqstats.com (accessed 5 December 2026).",
    "Custom Market Insights (2025). Second-life EV battery energy storage market: US$92 billion by 2030 at "
    "45.2% CAGR. https://www.custommarketinsights.com (accessed 5 December 2026).",
    "Additional market-study forecasts used only to establish the width of published estimates and their "
    "definitional disagreement; not used as point estimates. "
    "https://www.grandresearchreview.com (accessed 5 December 2026).",
    "Industry and analyst commentary on second-life battery market sizing, included to document divergence "
    "between revenue, capacity and project-value bases. "
    "https://www.mordorintelligence.com (accessed 5 December 2026).",
]


def refs():
    s = [Paragraph("9. References and source register", h1)]
    s.append(P(
        "Sources are numbered in order of first citation. Entries follow the publisher's own form where the "
        "publisher supplies one; market studies are reported at the precision the publisher states and are not "
        "independently re-estimated. Standards are cited by number and edition year; the current edition should "
        "be confirmed at the point of use, because scopes and editions change."))
    for i, r in enumerate(REFS, 1):
        s.append(Paragraph("[%d] %s" % (i, r), ref))
    s.append(Spacer(1, 4))
    s.append(P(
        "<b>Sourcing note.</b> No figure is presented as a regional average unless the source reports one for "
        "that region. Vendor or marketing material is used only for direction and is not treated as independent "
        "validation. The report does not endorse any named vendor, project or manufacturer, and it is not legal "
        "advice; regulatory statements describe framework obligations and should be confirmed with local counsel "
        "before procurement or installation.", small))
    return s


def _flat(items):
    out = []
    for it in items:
        if isinstance(it, (list, tuple)):
            out.extend(_flat(it))
        else:
            out.append(it)
    return out


story = _flat([blx_p1.cover(), blx_p1.exec_summary(), blx_p1.sec1(), blx_p1.sec2(),
              blx_p2.sec3(), blx_p2.sec4(), blx_p3.sec5(), blx_p3.sec6(),
              sec7(), sec8(), refs()])

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=14 * mm, rightMargin=14 * mm, topMargin=13 * mm, bottomMargin=14 * mm,
    title="Commercial viability and safety standards for second-life electric vehicle battery repurposing",
    author="Bountix research report",
    subject="Technical feasibility, degradation estimation, regulation, liability and market structure",
)
from reportlab.platypus import PageBreak as _PB
story = [x for x in story if not isinstance(x, _PB)]
doc.build(story)
print("built", OUT)