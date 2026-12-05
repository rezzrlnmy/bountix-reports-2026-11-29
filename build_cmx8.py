# -*- coding: utf-8 -*-
"""Assemble, trim, verify and render the Bountix research report."""

import importlib.util
import os
import re
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle,
)
from reportlab.lib import colors

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "bountix_cmx8iwcbw04hakc2pyypvbik4.pdf")


def load(name, attr):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, attr)


S1 = load("b_content1", "SECTIONS_1")
S2 = load("b_content2", "SECTIONS_2")
S3 = load("b_content3", "SECTIONS_3")
S4 = load("b_content4", "SECTIONS_4")

DROP = {0: {3, 4, 5, 7}, 1: {3, 5}, 2: {6}, 3: {3, 4, 7}, 4: {6}, 5: {6}, 6: {4, 6}, 7: {2}, 8: {11, 12}}

merged = []
for i, p in enumerate(S1[0]["blocks"]):
    if i not in DROP[0]:
        merged.append(p)
for i, p in enumerate(S1[1]["blocks"]):
    if i not in DROP[1]:
        merged.append(p)


def keep(sec, drop):
    return {"title": sec["title"], "blocks": [b for i, b in enumerate(sec["blocks"]) if i not in drop]}


SECTIONS = [{"title": "1. Introduction, context and scope", "blocks": merged}]
for i, sec in enumerate(S1[2:], start=2):
    SECTIONS.append(keep(sec, DROP[i]))
for i, sec in enumerate(S2, start=3):
    SECTIONS.append(keep(sec, DROP[i]))
for i, sec in enumerate(S3, start=6):
    SECTIONS.append(keep(sec, DROP[i]))
for i, sec in enumerate(S4, start=8):
    SECTIONS.append(keep(sec, DROP[i]))

for i, sec in enumerate(SECTIONS, 1):
    sec["title"] = re.sub(r"^\d+\.\s*", "", sec["title"])
    sec["title"] = f"{i}. {sec['title']}"

final = SECTIONS[-1]["blocks"]
newblocks, skipping = [], False
for kind, val in final:
    if kind == "h2" and val.startswith("9.3"):
        skipping = True
        continue
    if skipping and kind == "h2" and val.startswith("9.4"):
        skipping = False
    if skipping:
        continue
    newblocks.append((kind, val))
SECTIONS[-1]["blocks"] = newblocks


def wc(s):
    return len(s.split())


SECTION_WORDS = [sum(wc(v) for k, v in sec["blocks"] if k == "p") for sec in SECTIONS]
TOTAL = sum(SECTION_WORDS)

EXEC = [
    "Arid and semi-arid regions face a structural gap between irrigation demand and reliable freshwater supply, and municipal wastewater is increasingly treated as a resource rather than a disposal problem. This report synthesises the evidence on treated wastewater reuse for agriculture, covering treatment trains, standards, agronomic and health risks, costs, governance and eight case settings across the Middle East, North Africa, South Asia, the Mediterranean, Central Asia and the Americas. It distinguishes reclaimed municipal wastewater from greywater and from raw sewage, and it treats technology choice as inseparable from the crop, irrigation method and institutional regime that give the water its purpose.",
    "The technical range is wide. Conventional activated sludge is the low-cost baseline but usually needs filtration and disinfection for strict uses; membrane bioreactors produce reliable high-quality effluent in a small footprint at higher cost; constructed wetlands are attractive where land is cheap and energy is expensive; and advanced oxidation or UV is a polishing step rather than a substitute for biological treatment. Standards increasingly link water quality to crop category and irrigation method. Regulation (EU) 2020/741 defines quality classes tied to unrestricted and restricted irrigation, while US frameworks classify reclaimed water by intended use and treatment level, as Arizona's Class A to Class C system illustrates. Israel, Jordan and India show how national coordination and donor-financed infrastructure can create large volumes of treated water, while Oman and Central Asia show that distribution, drainage and salinity management often determine whether the water is used at all.",
    "Agronomically, reuse can support yields and displace part of the fertiliser requirement, but salinity and sodium accumulation are the dominant constraints, especially where drainage is limited. Health risks are managed through treatment, crop and application restrictions, worker protection and monitoring rather than assumed away. Treated effluent can still carry antimicrobial resistance and trace pharmaceuticals, and treatment should be described as risk reduction, not elimination. Economics vary widely with scale, energy prices, sludge management and the avoided alternative; reported unit costs for treatment technologies span roughly 0.08 to 0.13 US dollars per cubic metre in one Egyptian assessment, while desalination for irrigation ranges from about 0.50 to 2.00 US dollars per cubic metre depending on energy and capital costs.",
    "The central conclusion is conditional. Reuse is most likely to be durable where treatment is adequate, monitoring is enforced, crops and application methods match the water quality, and responsibility for water and compliance is clearly allocated. Where those conditions are absent, the technology can still fail through salinisation, contamination or loss of public trust. The report recommends conservative limits for poorly characterized contaminants, whole-system cost accounting that includes monitoring and residual management, and investment in the institutional and extension services that turn a treatment plant into a reliable agricultural supply.",
]

T1_HEADER = ["Technology", "Best use", "Relative cost", "Energy demand", "Footprint", "Performance and limitations"]
T1_ROWS = [
    ["Conventional activated sludge",
     "Secondary baseline for municipal effluent; restricted irrigation after polishing",
     "Low (reference)",
     "Moderate (aeration)",
     "Moderate; needs aeration tankage",
     "Reliable organic removal; poor virus and trace-organism removal; filtration and disinfection usually needed for strict irrigation"],
    ["Trickling filter / sequencing batch reactor",
     "Small to medium plants; restricted irrigation",
     "Low to moderate",
     "Moderate",
     "Moderate to high",
     "Good pathogen reduction in some designs; sensitive to loading and cold weather; variable effluent quality"],
    ["Stabilisation ponds",
     "Warm climates; land available; restricted irrigation and non-food crops",
     "Low capital, moderate land cost",
     "Very low (passive)",
     "Very high",
     "Strong solar and settling pathogen reduction; large area; sensitive to cold, shocks and operational neglect"],
    ["Membrane bioreactor",
     "Unrestricted irrigation, dense urban sites, stringent standards",
     "Moderate to high",
     "High (membranes and aeration)",
     "Low",
     "Low turbidity, high log pathogen removal, compact; fouling, membrane replacement, skilled operation, higher OPEX"],
    ["Constructed wetlands",
     "Polishing after secondary treatment; rural and peri-urban sites",
     "Moderate capital, low operating",
     "Very low",
     "Very high",
     "Good pollutant removal, habitat benefits; large land demand, seasonal variability, pretreatment and maintenance required"],
    ["Advanced oxidation / UV disinfection",
     "Final polishing for pathogens, colour and trace organics",
     "Moderate to high (energy and chemicals)",
     "High",
     "Small",
     "Effective against many viruses and trace compounds; no residual protection with UV; transformation products and energy cost"],
]

T2_HEADER = ["Source water / case", "Treatment train", "Standard", "Application", "Cost proxy", "Outcome and constraint"]
T2_ROWS = [
    ["Israel: municipal wastewater",
     "Secondary, with tertiary treatment for unrestricted irrigation",
     "Ministry of Health effluent quality standards (2010); zoning by crop and quality",
     "Agricultural irrigation, including unrestricted use",
     "No reliable public per-cubic-metre figure found in the sources reviewed",
     "High reuse rate and national coordination; constraints are energy, brine, distribution capital and reallocating water to agriculture"],
    ["Jordan: As-Samra plant",
     "Secondary/tertiary treatment with energy recovery",
     "Jordanian effluent and irrigation standards; donor performance requirements",
     "Jordan Valley irrigation",
     "MCC compact $93.03m; about $97.88m disbursed; 133 million m3/yr capacity",
     "Large asset delivered, 70% of national treated flow; agricultural area below target; delivery and crop management constrain outcome"],
    ["Oman: treated effluent, Barka/Al Amerat",
     "Tertiary treatment (sequencing batch reactor and upgraded plants)",
     "National reuse and discharge standards; PDO MD145/1993 referenced in technical studies",
     "Farm irrigation, green spaces, landscaping",
     "No reliable public per-cubic-metre figure found; Nama reports 50-53% utilisation and about 322.6 million m3 delivered",
     "Production exceeds productive use; about half of treated water not productively used; transmission pipelines and farm demand are binding"],
    ["India: urban/peri-urban effluent",
     "Secondary to tertiary depending on state and plant",
     "CPHEEO 2013 manual; CPCB 2019 guidelines; NMCG 2022 National Framework on Safe Reuse of Treated Water",
     "Urban and peri-urban horticulture and agriculture",
     "No reliable public per-cubic-metre figure found in the sources reviewed",
     "Policy framework assembled late; implementation varies by state; informal use and monitoring capacity are constraints"],
    ["Spain: Campo de Cartagena",
     "Secondary with tertiary treatment and disinfection",
     "Real Decreto 1620/2007 management plan; Regulation (EU) 2020/741 from 2023",
     "Intensive horticulture under localized drip and fertigation",
     "No reliable public per-cubic-metre figure found in the sources reviewed",
     "Mature, high-value reuse system; risks are salinity, sodium, nitrate and energy/chemical costs of tertiary treatment"],
    ["Chile: treated municipal effluent",
     "Secondary to tertiary, subject to project design",
     "NCh 3456/1-4 (2021) technical guidelines; Law 21.075 (2018, amended 2023) for greywater and some reuse",
     "Agriculture and gardens",
     "No reliable public per-cubic-metre figure found in the sources reviewed",
     "Technical guidance exists but enforceable agricultural standards remain fragmented; regulatory uncertainty constrains investment"],
    ["Central Asia: Karakalpakstan",
     "Johkasou small biological units (about 10 m3/day) plus RO about 1,000 m3/day for drainage-to-growth",
     "No national irrigation reuse standard identified in the sources reviewed",
     "Drip irrigation, orchards and vegetables",
     "US$4.6m programme; 16,400 m3 treated by three units in first four months",
     "Demonstration-scale; salinity, drainage and institutional coordination remain binding; small grants cannot deliver regional scale"],
    ["United States (Arizona): municipal effluent",
     "Class A: secondary plus filtration and disinfection; Class B: secondary plus disinfection; Class C: secondary with or without disinfection and long detention",
     "A.R.S. 49-221; Arizona Administrative Code Title 18, Chapter 1, Article 11; EPA 2012 Guidelines",
     "Food crops, orchards, non-food crops and pasture under approved uses",
     "No reliable public per-cubic-metre figure found in the sources reviewed",
     "Explicit use classes and long operating history; compliance cost, multi-state complexity and informal use are constraints"],
]

REFS = [
    "AbdelMoula, S., Sorour, M. T., & Aly, S. A. A. (2021). Cost analysis and health risk assessment of wastewater reuse from secondary and tertiary wastewater treatment plants. <i>Sustainability</i>, 13(23), 13125. https://doi.org/10.3390/su132313125",
    "Akhter, S., Bhat, M. A., Ahmed, S., & Siddiqui, W. A. (2024). Antibiotic residue contamination in the aquatic environment, sources and associated potential health risks. <i>Environmental Geochemistry and Health</i>, 46(10), 387. https://doi.org/10.1007/s10653-024-02146-5",
    "Alsa'di, A., Mahmoud, N., & Al-Khatib, I. A. (2024). Utilization of treated municipal effluent for irrigating agricultural land in Palestine: The driving factors and existing practices. <i>Environmental Research</i>, 242, 117578. https://doi.org/10.1016/j.envres.2023.117578",
    "Arizona Administrative Code. (2024). <i>Title 18, Chapter 1, Article 11: Reclaimed water</i>.",
    "Ayers, R. S., & Westcot, D. W. (1985). <i>Water quality for agriculture</i> (FAO Irrigation and Drainage Paper 29, Rev. 1). Food and Agriculture Organization of the United Nations.",
    "Deh-Haghi, Z., Bagheri, A., Fotourehchi, Z., & Damalas, C. A. (2020). Farmers' acceptance and willingness to pay for using treated wastewater in crop irrigation: A survey in western Iran. <i>Agricultural Water Management</i>, 239, 106262. https://doi.org/10.1016/j.agwat.2020.106262",
    "Drechsel, P., Marjani Zadeh, S., & Pedrero, F. (Eds.). (2023). <i>Water quality in agriculture: Risks and risk mitigation</i>. Food and Agriculture Organization of the United Nations and IWMI. https://doi.org/10.4060/cc7340en",
    "Foglia, A., Andreola, C., Cipolletta, G., Radini, S., Akyol, C., Eusebi, A. L., et al. (2021). Comparative life cycle environmental and economic assessment of anaerobic membrane bioreactor and disinfection for reclaimed water reuse in agricultural irrigation: A case study in Italy. <i>Journal of Clean Production</i>, 293, 126201.",
    "Gao, T., Jin, Y., & Xiao, K. (2026). Techno-economic and environmental impact assessment of membrane bioreactors for wastewater treatment: A review. <i>Engineering</i>, 59(4), 297-311. https://doi.org/10.1016/j.eng.2025.05.001",
    "Instituto Nacional de Normalización. (2021). <i>NCh 3456/1 to NCh 3456/4: Normas chilenas para la reutilización de aguas residuales tratadas en riego</i>. Instituto Nacional de Normalización.",
    "Millennium Challenge Corporation. (2018). <i>As-Samra wastewater treatment plant expansion project</i>. MCC.",
    "National Mission for Clean Ganga. (2022). <i>National framework on safe reuse of treated water</i>. NMCG, Ministry of Jal Shakti.",
    "NITI Aayog. (2023). <i>Reuse of treated wastewater in urban/peri-urban agriculture in India</i>. Government of India.",
    "Nama Water Services. (2023). <i>Annual report 2023</i>. Nama Water Services.",
    "Oman Observer. (2024). Turing wastewater into wealth. <i>Oman Observer</i>.",
    "Regulation (EU) 2020/741 of the European Parliament and of the Council of 25 May 2020 on the minimum requirements for water reuse. <i>Official Journal of the European Union</i>, L 167, 14-62.",
    "Savari, M., Shokati Amghani, M., & Malekian, A. (2025). Treated wastewater irrigation: A bridge between water scarcity, a healthy environment, and safe food production. <i>One Health</i>, 21, 101251. https://doi.org/10.1016/j.onehlt.2025.101251",
    "Slobodiuk, S., Niven, C., Arthur, G., Thakur, S., & Ercumen, A. (2021). Does irrigation with treated and untreated wastewater increase antimicrobial resistance in soil and water: A systematic review. <i>International Journal of Environmental Research and Public Health</i>, 18(21), 11046. https://doi.org/10.3390/ijerph182111046",
    "United Nations Development Programme. (2025). <i>Japanese support for wastewater treatment and reuse in the Aral Sea basin</i> [project briefing]. UNDP Uzbekistan.",
    "United Nations Economic Commission for Europe. (2019). <i>Summary report of Israel under the Protocol on Water and Health</i>. UNECE.",
    "US Environmental Protection Agency. (2012). <i>Guidelines for water reuse</i> (EPA/600/R-12/618). US EPA.",
    "US Environmental Protection Agency. (n.d.). <i>Summary of Arizona's water reuse guideline or regulation for agriculture</i>. REUSExplorer.",
    "Wang, M., Zhang, D., Dong, J., & Tan, S. K. (2018). Application of constructed wetlands for treating agricultural runoff and agro-industrial wastewater: A review. <i>Hydrobiologia</i>, 805(1), 1-31. https://doi.org/10.1007/s10750-017-3315-z",
    "World Bank. (2012). <i>MENA development report: Renewable energy and desalination</i>. World Bank.",
    "World Health Organization. (2006). <i>Guidelines for the safe use of wastewater, excreta and greywater in agriculture and aquaculture</i> (Vols. 1-4). WHO.",
    "Organisation for Economic Co-operation and Development. (2024). <i>OECD environmental performance reviews: Chile 2024</i>. OECD Publishing.",
]

ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.2,
                     leading=12.0, alignment=TA_JUSTIFY, spaceAfter=6)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15,
                   leading=18, spaceBefore=12, spaceAfter=7)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                   leading=14, spaceBefore=9, spaceAfter=5)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21,
                      leading=25, alignment=TA_CENTER, spaceAfter=4)
SUB = ParagraphStyle("sub", parent=ss["Normal"], fontName="Helvetica", fontSize=10.5,
                    leading=14, alignment=TA_CENTER, spaceAfter=2)
CENTER = ParagraphStyle("center", parent=BODY, alignment=TA_CENTER, fontSize=8.5, leading=11)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=6.4, leading=7.8, spaceAfter=0)
CELLH = ParagraphStyle("cellh", parent=CELL, fontName="Helvetica-Bold")
REF = ParagraphStyle("ref", parent=BODY, fontSize=7.8, leading=9.8, spaceAfter=3)


def P(text, style=BODY):
    return Paragraph(escape(text), style)


def make_table(header, rows, widths):
    data = [[Paragraph(escape(h), CELLH) for h in header]]
    for r in rows:
        data.append([Paragraph(escape(c), CELL) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    return t


def page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.grey)
    canvas.drawString(0.75 * inch, 0.5 * inch,
                     "Wastewater reuse and recycled water in agriculture, arid and semi-arid regions")
    canvas.drawRightString(7.75 * inch, 0.5 * inch, "Page %d" % doc.page)
    canvas.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=letter,
    leftMargin=0.75 * inch, rightMargin=0.75 * inch,
    topMargin=0.7 * inch, bottomMargin=0.7 * inch,
    title="Wastewater reuse and recycled water in agriculture",
    author="Research report",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=page)])

story = []
story.append(Spacer(1, 0.3 * inch))
story.append(P("Wastewater reuse and recycled water in agriculture", TITLE))
story.append(P("Treatment, standards, risks, economics and governance in arid and semi-arid regions", SUB))
story.append(Spacer(1, 0.1 * inch))
story.append(P("Research report prepared for the Bountix research-report assignment | December 2026", CENTER))
story.append(Spacer(1, 0.15 * inch))
story.append(P("Executive summary", H1))
for para in EXEC:
    story.append(P(para))
story.append(PageBreak())

story.append(P("Contents and tables", H1))
story.append(P("1. Introduction, context and scope. 2. Treatment trains and technology maturity. "
              "3. Standards, monitoring and risk-based regulation. 4. Agronomic performance, soil salinity and environmental fate. "
              "5. Health, microbial and pharmaceutical risks. 6. Economics, energy and financing. "
              "7. Farmer acceptance, governance and institutions. 8. Case studies and synthesis.", BODY))
story.append(Spacer(1, 0.1 * inch))
story.append(P("Table 1. Technology maturity comparison", H2))
story.append(make_table(T1_HEADER, T1_ROWS, [0.95 * inch, 1.15 * inch, 0.75 * inch, 0.8 * inch, 0.8 * inch, 2.55 * inch]))
story.append(PageBreak())

for sec in SECTIONS:
    story.append(P(sec["title"], H1))
    for kind, val in sec["blocks"]:
        if kind == "p":
            story.append(P(val))
        elif kind == "h2":
            story.append(P(val, H2))

story.append(PageBreak())
story.append(P("References", H1))
for i, r in enumerate(REFS, 1):
    story.append(P(f"{i}. " + r.replace("<i>", "").replace("</i>", ""), REF))

story.append(PageBreak())
story.append(P("Appendix A. Comparative assessment of regional cases", H1))
story.append(P("Table A1. Source water, treatment train, standard, application, cost proxy and outcome by case", H2))
story.append(make_table(T2_HEADER, T2_ROWS,
                       [1.05 * inch, 1.25 * inch, 1.35 * inch, 1.05 * inch, 1.25 * inch, 1.35 * inch]))
story.append(P("Note: cost proxies are project or programme figures, not unit costs, except where the source reports a unit range. "
              "Where the public record contains no reliable per-cubic-metre figure, the table says so.", CENTER))

doc.build(story)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "\n".join((pg.extract_text() or "") for pg in reader.pages)
print("PAGES", len(reader.pages))
print("SECTION_WORDS", SECTION_WORDS)
print("MIN_SECTION", min(SECTION_WORDS))
print("TOTAL_BODY", TOTAL)
print("SOURCES", len(REFS))
print("T1_ROWS", len(T1_ROWS), "T2_ROWS", len(T2_ROWS))
print("EXEC_WORDS", sum(wc(p) for p in EXEC))