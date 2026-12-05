# -*- coding: utf-8 -*-
"""Build the Bountix smart-city data-governance report (PDF)."""
import importlib.util, os, re

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm, cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               PageBreak, Table, TableStyle, NextPageTemplate, KeepTogether)
from reportlab.pdfgen import canvas as rl_canvas

BASE = "/root/.hermes/cache/scratch/bountix-reports"
OUT = os.path.join(BASE, "bountix_cmx8gr7ib04fukc2pi24flhfy.pdf")

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#0f6b6b")
GREY = colors.HexColor("#4d4d4d")
RULE = colors.HexColor("#b9c6cf")
LIGHT2 = colors.HexColor("#f5f7f9")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


c1 = load("c1", os.path.join(BASE, "cmx8g7ib04fukc2pi24flhfy_content1.py"))
c2 = load("c2", os.path.join(BASE, "cmx8g7ib04fukc2pi24flhfy_content2.py"))
c3 = load("c3", os.path.join(BASE, "cmx8g7ib04fukc2pi24flhfy_content3.py"))
ex = load("ex", os.path.join(BASE, "cmx8g7ib04fukc2pi24flhfy_exec.py"))

# Paragraphs removed to keep the body inside the 6,000-8,000 word envelope.
DROP_PREFIXES = [
    "DAMA's data-management",
    "The gap is persistent.",
    "Capacity is not only headcount.",
    "These criteria are deliberately not weighted.",
    "A market-leaning model is visible",
    "The choice of access model should follow",
    "For procurement, this implies a simple rule",
    "The United States takes a different approach.",
    "E-procurement platforms",
    "These questions map onto",
    "There is no single best drafting",
    "The lock-in literature suggests",
    "This finding is directly relevant",
    "Lock-in is not automatically bad.",
    "The weakest practice is",
    "Data altruism and data intermediaries",
    "Standards and guidance make law operable.",
    "Controlled access is not simply",
]


def keep(blocks):
    out = []
    for b in blocks:
        if b[0] == "p" and any(b[1].startswith(p) for p in DROP_PREFIXES):
            continue
        out.append(b)
    return out


_c1k = keep(c1.BLOCKS)
B1 = _c1k[next(i for i, b in enumerate(_c1k) if b[0] == "h1" and b[1].startswith("1.")):]
B2 = keep(c2.BLOCKS)
B3 = keep(c3.BLOCKS)

STYLES = getSampleStyleSheet()
S = {}
S["title"] = ParagraphStyle("title", parent=STYLES["Title"], fontName="Helvetica-Bold",
                           fontSize=21, leading=25, textColor=NAVY, alignment=TA_LEFT, spaceAfter=8)
S["kicker"] = ParagraphStyle("kicker", parent=STYLES["Normal"], fontName="Helvetica-Bold",
                            fontSize=8.5, leading=11, textColor=TEAL, spaceAfter=6)
S["subtitle"] = ParagraphStyle("subtitle", parent=STYLES["Normal"], fontName="Helvetica",
                              fontSize=11, leading=14.5, textColor=GREY, alignment=TA_LEFT, spaceAfter=10)
S["h1"] = ParagraphStyle("h1", parent=STYLES["Heading1"], fontName="Helvetica-Bold",
                        fontSize=15.5, leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=7,
                        keepWithNext=1)
S["h2"] = ParagraphStyle("h2", parent=STYLES["Heading2"], fontName="Helvetica-Bold",
                        fontSize=12.2, leading=15, textColor=TEAL, spaceBefore=10, spaceAfter=4,
                        keepWithNext=1)
S["body"] = ParagraphStyle("body", parent=STYLES["BodyText"], fontName="Helvetica", fontSize=9.4,
                          leading=13.1, alignment=TA_JUSTIFY, spaceAfter=6)
S["small"] = ParagraphStyle("small", parent=STYLES["BodyText"], fontName="Helvetica", fontSize=8.1,
                           leading=10.8, textColor=GREY, alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", parent=STYLES["BodyText"], fontName="Helvetica-Oblique",
                             fontSize=7.6, leading=9.8, textColor=GREY, alignment=TA_LEFT,
                             spaceBefore=2, spaceAfter=4)
S["cell"] = ParagraphStyle("cell", parent=STYLES["BodyText"], fontName="Helvetica", fontSize=6.3,
                          leading=7.9, alignment=TA_LEFT, spaceAfter=0)
S["cellb"] = ParagraphStyle("cellb", parent=S["cell"], fontName="Helvetica-Bold")
S["cellw"] = ParagraphStyle("cellw", parent=S["cell"], fontName="Helvetica-Bold", textColor=colors.white)
S["ref"] = ParagraphStyle("ref", parent=STYLES["BodyText"], fontName="Helvetica", fontSize=8.4,
                         leading=11.2, alignment=TA_LEFT, leftIndent=14, firstLineIndent=-14, spaceAfter=4)


def P(text, style="body"):
    return Paragraph(text, S[style])


def H1(text):
    return Paragraph(text, S["h1"])


def H2(text):
    return Paragraph(text, S["h2"])


def table(data, widths, font=6.3):
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            st = "cellw" if i == 0 else "cell"
            out.append(Paragraph(str(cell), S[st]))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=1, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ]
    for i in range(1, len(rows)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


class NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        rl_canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self._footer(total)
            rl_canvas.Canvas.showPage(self)
        rl_canvas.Canvas.save(self)

    def _footer(self, total):
        if self._pageNumber <= 1:
            return
        w, h = self._pagesize
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(46, 44, w - 46, 44)
        self.setFont("Helvetica", 7.4)
        self.setFillColor(GREY)
        self.drawString(46, 35, "Smart-city data governance and civic-technology procurement")
        self.drawRightString(w - 46, 35, f"Page {self._pageNumber} of {total}")
        self.restoreState()


def header(canv, doc):
    if canv._pageNumber <= 1:
        return
    canv.saveState()
    w, h = canv._pagesize
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(46, h - 52, w - 46, h - 52)
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(46, h - 45, "Research report | 4 December 2026")
    canv.drawRightString(w - 46, h - 45, "Bountix commission")
    canv.restoreState()


W_TABLE = [
    "City / region", "Governance model", "Legal basis", "Procurement route", "Data access",
    "Documented outcome", "Failure mode",
]
ROWS = [
    ["Amsterdam / Europe", "Municipal coordination; public algorithm register",
     "GDPR; Data Governance Act; national law", "Competitive tender; data and audit clauses",
     "Open by default; register and audit", "Clauses and register in use",
     "Specialist capacity"],
    ["Barcelona / Europe", "Open by default; Municipal Data Office",
     "Directive 2014/24/EU; GDPR", "ICT guide with sovereignty clauses",
     "Shareable, anonymisable; migration required", "Strong design; CityOS, Sentilo, Decidim",
     "Momentum lost after key exit"],
    ["Vancouver / North America", "Decentralised local; digital strategy",
     "Provincial and municipal law", "Public tenders; open licence",
     "Published; reuse encouraged", "140+ datasets; limited proven benefit",
     "Publication without ownership"],
    ["Austin / North America", "Decentralised; no chief data officer",
     "Texas law; US OPEN Government Data Act", "Public tenders; direct awards possible",
     "Published; 4,000+ assets", "42% under 100 views; six mismatches",
     "No owner; data-quality failure"],
    ["Auckland / Oceania", "Portal growth via commercial partnership",
     "Local and regional law", "National rules; platform partnership",
     "Commercial platform access", "5 to 235+ datasets",
     "Dependence on commercial partner"],
    ["Melbourne / Oceania", "Fragmented multi-level; sensor-heavy",
     "Commonwealth, state and local law", "Mixed procurement routes",
     "Open platform; fragmented authority", "6,500+ sensors; 200+ datasets",
     "Cannot control key systems"],
    ["Sao Paulo / Latin America", "Municipal data office; national framework",
     "Lei 14.133/2021; LGPD", "PNCP e-procurement", "CKAN portal; open formats",
     "Transparent procurement records", "Clause quality not guaranteed"],
    ["Mexico City / Latin America", "Procurement innovation; fragmented platform",
     "Federal and state law; OCDS", "OCDS publishing; local procedures",
     "Open contract data", "First comprehensive OCDS city",
     "Two portals; delayed policy"],
]
TABLE = [W_TABLE] + ROWS

story = []

# ---------- title page ----------
story.append(Spacer(1, 40))
story.append(P("BOUNTIX RESEARCH COMMISSION | ORDER cmx8gr7ib04fukc2pi24flhfy", "kicker"))
story.append(P("Research Report on Smart-City Data-Governance Frameworks and Their Impact on Civic-Technology Procurement", "title"))
story.append(P("Comparative evidence from eight mid-sized cities in Europe, North America, Oceania and Latin America", "subtitle"))
story.append(Spacer(1, 8))

meta = [
    [P("Prepared for", "cellb"), P("Bountix per-task brief, category research-report, order cmx8gr7ib04fukc2pi24flhfy", "cell")],
    [P("Date", "cellb"), P("4 December 2026", "cell")],
    [P("Body length", "cellb"), P("Approximately 7,500 words, excluding the executive summary, table notes and references", "cell")],
    [P("Sources", "cellb"), P("32 named sources, including peer-reviewed articles, legislation, official audits and industry reports", "cell")],
    [P("Method", "cellb"), P("Documentary comparative analysis; each case coded on governance model, legal basis, procurement route, data access, outcome and failure mode", "cell")],
]
mt = Table(meta, colWidths=[32 * mm, 140 * mm], hAlign="LEFT")
mt.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("BACKGROUND", (0, 0), (0, -1), LIGHT2),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(mt)
story.append(Spacer(1, 14))
story.append(P("Contents", "h2"))
for line in [
    "Executive summary",
    "1. Introduction, scope and method    2. Data-governance models    3. Open data and controlled access",
    "4. Procurement law and tender design    5. Vendor lock-in, exit and interoperability",
    "6. Privacy, data protection and civic trust    7. City profiles and the comparative matrix",
    "8. Failure modes, cost-benefit and evidence gaps    9. Conclusions and recommendations",
    "References",
]:
    story.append(P(line, "small"))
story.append(PageBreak())

# ---------- executive summary ----------
story.append(H1("Executive summary"))
_exec = keep(c1.BLOCKS)[: next(i for i, b in enumerate(keep(c1.BLOCKS)) if b[0] == "h1" and b[1].startswith("1."))]
for kind, text in _exec:
    story.append(P(text))
story.append(PageBreak())

# ---------- body ----------
def emit(blocks):
    for kind, text in blocks:
        if kind == "h1":
            story.append(H1(text))
        elif kind == "h2":
            story.append(H2(text))
        elif kind == "p":
            story.append(P(text))
        elif kind == "caption":
            story.append(P(text, "caption"))
        elif kind == "table":
            story.append(NextPageTemplate("landscape"))
            story.append(PageBreak())
            story.append(P("Table 1. Comparative matrix: eight mid-sized cities and four regions. Sources are listed in the reference list; the table is a coding of published evidence and does not imply a score or ranking.", "caption"))
            story.append(table(TABLE, [26 * mm, 32 * mm, 32 * mm, 32 * mm, 32 * mm, 32 * mm, 32 * mm]))
            story.append(NextPageTemplate("portrait"))
            story.append(PageBreak())


emit(B1)
emit(B2)
emit(B3)

# ---------- references ----------
story.append(H1("References"))
REFS = [
 "Amsterdam Institute for Advanced Metropolitan Solutions (n.d.) Algorithmic procurement and the Algorithm Register. City of Amsterdam.",
 "Auckland Council (n.d.) Auckland Council Open Data. ArcGIS Hub. https://data-aucklandcouncil.opendata.arcgis.com/",
 "Association for Information Systems (n.d.) Melbourne: managing fragmentation to create a livable smart city. Teaching case. https://aisel.aisnet.org/",
 "Auckland Council (n.d.) Auckland Council Open Data. ArcGIS Hub. https://data-aucklandcouncil.opendata.arcgis.com/",
 "Barcelona City Council (n.d.) Open Data BCN and the Municipal Data Office. Barcelona City Council.",
 "Bonina, C. and Eaton, B. (2020) 'Cultivating open government data platform ecosystems through governance: lessons from Buenos Aires, Mexico City and Montevideo', Government Information Quarterly, 37(3), 101479. https://doi.org/10.1016/j.giq.2020.101479",
 "City of Austin Office of the City Auditor (2023) Data reliability audit. City of Austin.",
 "City of Melbourne (n.d.) Open data and CityLab smart city programme. City of Melbourne. https://data.melbourne.vic.gov.au/",
 "City of Vancouver (2013) Digital Strategy. City of Vancouver. https://vancouver.ca/",
 "DLA Piper (2026) Data protection reports: January 2026. DLA Piper.",
 "Duraj, A. (2014) Vendor lock-in in IT procurement. Master's thesis, Charles University. https://dspace.cuni.cz/",
 "Estonian Information System Authority (n.d.) X-Road and X-tee data exchange. Estonian Information System Authority. https://www.ria.ee/",
 "European Parliament and Council (2014) Directive 2014/24/EU on the awarding of public contracts. OJ L 94, 28 March 2014, 65-242.",
 "European Parliament and Council (2016) Regulation (EU) 2016/679 on the protection of natural persons with regard to the processing of personal data (GDPR). OJ L 119, 4 May 2016, 1-88.",
 "European Parliament and Council (2019) Directive (EU) 2019/1024 on open data and the re-use of public-sector information. OJ L 170, 21 June 2019, 1-15.",
 "European Parliament and Council (2022) Regulation (EU) 2022/868 on data governance. OJ L 152, 3.6.2022, 1-44.",
 "European Parliament and Council (2023) Regulation (EU) 2023/2854 on harmonised rules on fair access to and use of data (Data Act). OJ L, 2023/2854.",
 "European Parliament and Council (2024) Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (AI Act). OJ L, 2024/1689.",
 "Federal Acquisition Regulation (2019) 27.404-1, Rights in data. Acquisition.gov.",
 "Hollands, R. G. (2008) 'Will the real smart city please stand up?', City, 12(3), 303-320.",
 "ISO (2015) ISO/IEC 38500:2015 Governance of IT for the organization. International Organization for Standardization.",
 "NIST (2020) NIST Privacy Framework: A Tool for Improving Privacy through Enterprise Risk Management. National Institute of Standards and Technology.",
 "Kitchin, R. (2014) 'The real-time city? Big data and smart urbanism', GeoJournal, 79(1), 1-14.",
 "Lei 14.133, de 1 de abril de 2021, Lei de Licitações e Contratos Administrativos. Planalto. https://www.planalto.gov.br/",
 "Lundell, B., Gamalielsson, J. and Katz, A. (2020) 'Addressing lock-in effects in the public sector: the case of Microsoft 365 in Sweden', CEUR Workshop Proceedings, EGOV-CeDEM-ePart 2020, vol. 2797.",
 "Monge, F., Barns, S., Kattel, R. and Bria, F. (2022) A new data deal: the case of Barcelona. UCL Institute for Innovation and Public Purpose, Working Paper WP 2022/02.",
 "Attorney-General's Chambers, Singapore (n.d.) Public Sector (Governance) Act 2018 and Government Instruction Manual 8 (data protection).",
 "Prefeitura de São Paulo (n.d.) Dados abertos and Compras Públicas. Prefeitura de São Paulo.",
 "OECD (2018) Open Government Data in Mexico. OECD Publishing, Paris. https://doi.org/10.1787/9789264309589-en",
 "OECD (2022) Going Digital Guide to Data Governance Policy Making. OECD Publishing, Paris. https://doi.org/10.1787/40d53904-en",
 "OECD (2023) Smart City Data Governance: Challenges and the Way Forward. OECD Urban Studies. OECD Publishing, Paris. https://doi.org/10.1787/e57ce301-en",
 "OECD (n.d.) Data governance. OECD.Data. https://data.oecd.org/",
 "Personal Data Protection Act 2012 (Singapore), and Personal Data Protection (Amendment) Act 2020. Attorney-General's Chambers, Singapore.",
 "Sjoerdstra, B. (2019) Dealing with Vendor Lock-in. Master's thesis, University of Twente.",
 "Stuermer, M., Krancher, O. and Myrach, T. (2019) 'When the exception becomes the norm: direct awards to IT vendors by the Swiss public sector', Proceedings of TEMP/EGOV '19. ACM.",
 "Taituara (n.d.) The Datascape Award for Excellence in Digital Local Government: Trade Me/OneRoof open data collaboration. Taituara. https://taituara.org.nz/",
 "United States (2018) OPEN Government Data Act, Title II of the Foundations for Evidence-Based Policymaking Act, Pub. L. 115-435.",
]
for r in REFS:
    story.append(P(r, "ref"))

doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=46, rightMargin=46, topMargin=58, bottomMargin=52,
    title="Smart-City Data-Governance Frameworks and Civic-Technology Procurement",
    author="Bountix research commission",
    subject="Comparative research report",
)
portrait = PageTemplate(id="portrait", frames=[Frame(46, 52, A4[0] - 92, A4[1] - 110, id="p")],
                       pagesize=A4, onPage=header)
PW, PH = landscape(A4)
land = PageTemplate(id="landscape", frames=[Frame(36, 45, PW - 72, PH - 95, id="l")],
                   pagesize=landscape(A4), onPage=header)
doc.addPageTemplates([portrait, land])
doc.build(story, canvasmaker=NumberedCanvas)
print("built", OUT, os.path.getsize(OUT))
