# -*- coding: utf-8 -*-
"""Build the Bountix prebiotic/probiotic functional foods research report (PDF)."""

import os
import re
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, KeepTogether, NextPageTemplate,
)
from reportlab.pdfgen import canvas as rl_canvas

BASE = os.path.dirname(os.path.abspath(__file__))
PDF_PATH = os.path.join(BASE, "bountix_cmx8iw7ct04h2kc2pohszmklo.pdf")
FIGDIR = os.path.join(BASE, "fg_figs")
os.makedirs(FIGDIR, exist_ok=True)

PAGE_W, PAGE_H = A4
LM = RM = 44
TM = 56
BM = 50
CONTENT_W = PAGE_W - LM - RM

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#0f6b6b")
LIGHT = colors.HexColor("#e8eef2")
LIGHT2 = colors.HexColor("#f5f7f9")
GREY = colors.HexColor("#4d4d4d")
RULE = colors.HexColor("#b9c6cf")
BODYTXT = colors.HexColor("#1b2733")

# ----------------------------------------------------------------------------
# content
# ----------------------------------------------------------------------------

def parse_md(path):
    sections, cur = [], None
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            if line.startswith("@ "):
                body = line[2:].strip()
                if body.isdigit():
                    cur = {"id": body, "title": "", "blocks": []}
                    sections.append(cur)
                else:
                    cur["title"] = body
            elif line.startswith("- "):
                cur["blocks"].append(("b", line[2:]))
            elif line.startswith("> "):
                cur["blocks"].append(("n", line[2:]))
            elif line.startswith("!fig1"):
                cur["blocks"].append(("fig1", ""))
            elif line.startswith("!fig2"):
                cur["blocks"].append(("fig2", ""))
            elif line.startswith("!size"):
                cur["blocks"].append(("size", ""))
            elif line.startswith("!matrix"):
                cur["blocks"].append(("matrix", ""))
            elif line.startswith("!brands"):
                cur["blocks"].append(("brands", ""))
            elif line.startswith("!price"):
                cur["blocks"].append(("price", ""))
            else:
                txt = line[2:] if line.startswith("P ") else line
                cur["blocks"].append(("p", txt))
    return sections


SECTIONS = []
for _f in ("fg_c1.md", "fg_c2.md", "fg_c3.md"):
    _p = os.path.join(BASE, _f)
    if os.path.exists(_p):
        SECTIONS.extend(parse_md(_p))


def block_words(text):
    return len(text.split())


def section_words(sec):
    return sum(block_words(t) for k, t in sec["blocks"] if k in ("p", "b", "n"))


BODY_WORDS = sum(section_words(s) for s in SECTIONS)

# ----------------------------------------------------------------------------
# figures
# ----------------------------------------------------------------------------

def _style_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#b9c6cf")
    ax.spines["bottom"].set_color("#b9c6cf")
    ax.tick_params(colors="#4d4d4d", labelsize=7.5)
    ax.set_facecolor("white")


def fig_market(path):
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.0), dpi=220)
    ax = axes[0]
    labels = ["2025", "2026", "2033"]
    vals = [114.0, 130.0, 301.2]
    bars = ax.bar(labels, vals, color=["#12324f", "#2b6a8f", "#0f6b6b"], width=0.62)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 6, f"{v:,.1f}", ha="center",
                fontsize=7.5, color="#1b2733")
    ax.set_ylabel("USD billion", fontsize=7.5, color="#4d4d4d")
    ax.set_title("Probiotics market, all segments", fontsize=8.6, color="#12324f", loc="left")
    ax.set_ylim(0, 340)
    _style_ax(ax)

    ax = axes[1]
    labels = ["2024", "2030"]
    vals = [9.0821, 15.4543]
    bars = ax.bar(labels, vals, color=["#12324f", "#0f6b6b"], width=0.45)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.45, f"{v:,.2f}", ha="center",
                fontsize=7.5, color="#1b2733")
    ax.set_ylabel("USD billion", fontsize=7.5, color="#4d4d4d")
    ax.set_title("Probiotic dietary supplements only", fontsize=8.6, color="#12324f", loc="left")
    ax.set_ylim(0, 19)
    _style_ax(ax)

    fig.tight_layout(pad=1.0)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_segmentation(path):
    rows = ["Probiotic food", "Prebiotic food", "Synbiotic", "Postbiotic"]
    cols = ["Fermented\nbeverage", "Fermented\ndairy", "Bar / snack",
            "Powder /\nsachet", "Capsule /\nchewable", "Ambient /\npostbiotic format"]
    data = [
        [2, 2, 1, 1, 1, 0],
        [1, 1, 2, 2, 0, 1],
        [1, 1, 1, 2, 2, 1],
        [1, 1, 2, 2, 2, 2],
    ]
    labels = {0: "limited", 1: "emerging", 2: "core"}
    colors_map = {0: "#e6eaed", 1: "#9fc6c6", 2: "#0f6b6b"}
    text_map = {0: "limited", 1: "emerging", 2: "core"}

    fig, ax = plt.subplots(figsize=(9.4, 2.9), dpi=220)
    for i in range(len(rows)):
        for j in range(len(cols)):
            v = data[i][j]
            ax.add_patch(plt.Rectangle((j, len(rows) - 1 - i), 1, 1,
                                      facecolor=colors_map[v], edgecolor="white", lw=1.4))
            ax.text(j + 0.5, len(rows) - 1 - i + 0.52, labels[v], ha="center", va="center",
                    fontsize=6.6, color="white" if v == 2 else "#1b2733")
    ax.set_xlim(0, len(cols))
    ax.set_ylim(0, len(rows))
    ax.set_xticks([j + 0.5 for j in range(len(cols))])
    ax.set_xticklabels(cols, fontsize=6.6, color="#1b2733")
    ax.set_yticks([i + 0.5 for i in range(len(rows))])
    ax.set_yticklabels(list(reversed(rows)), fontsize=7.4, color="#1b2733")
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.tight_layout(pad=0.6)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)


FIG1 = os.path.join(FIGDIR, "fig1_market.png")
FIG2 = os.path.join(FIGDIR, "fig2_segmentation.png")
if not os.path.exists(FIG1):
    fig_market(FIG1)
if not os.path.exists(FIG2):
    fig_segmentation(FIG2)

# ----------------------------------------------------------------------------
# styles
# ----------------------------------------------------------------------------

def _styles():
    base = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=base["Title"], fontName="Helvetica-Bold",
                               fontSize=22, leading=26, textColor=NAVY, alignment=TA_LEFT,
                               spaceAfter=8)
    s["kicker"] = ParagraphStyle("kicker", parent=base["Normal"], fontName="Helvetica-Bold",
                                fontSize=8.2, leading=10, textColor=TEAL, alignment=TA_LEFT,
                                spaceAfter=4)
    s["subtitle"] = ParagraphStyle("subtitle", parent=base["Normal"], fontName="Helvetica",
                                  fontSize=11.5, leading=15, textColor=GREY, alignment=TA_LEFT,
                                  spaceAfter=12)
    s["h1"] = ParagraphStyle("h1", parent=base["Heading1"], fontName="Helvetica-Bold",
                            fontSize=15.5, leading=19, textColor=NAVY, spaceBefore=14,
                            spaceAfter=7, keepWithNext=1)
    s["h2"] = ParagraphStyle("h2", parent=base["Heading2"], fontName="Helvetica-Bold",
                            fontSize=12, leading=15, textColor=TEAL, spaceBefore=10,
                            spaceAfter=4, keepWithNext=1)
    s["body"] = ParagraphStyle("body", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=9.3, leading=12.9, alignment=TA_JUSTIFY,
                              textColor=BODYTXT, spaceAfter=5.5)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=12, bulletIndent=3,
                                alignment=TA_LEFT, spaceAfter=2.5)
    s["caption"] = ParagraphStyle("caption", parent=base["BodyText"], fontName="Helvetica-Oblique",
                                 fontSize=7.9, leading=10.2, textColor=GREY, alignment=TA_LEFT,
                                 spaceBefore=3, spaceAfter=10)
    s["cell"] = ParagraphStyle("cell", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=6.4, leading=8.0, alignment=TA_LEFT, textColor=BODYTXT,
                              spaceAfter=0)
    s["cellb"] = ParagraphStyle("cellb", parent=s["cell"], fontName="Helvetica-Bold")
    s["cellw"] = ParagraphStyle("cellw", parent=s["cell"], fontName="Helvetica-Bold",
                               textColor=colors.white)
    s["cellsmall"] = ParagraphStyle("cellsmall", parent=s["cell"], fontSize=5.9, leading=7.4)
    s["cellsmallb"] = ParagraphStyle("cellsmallb", parent=s["cellsmall"], fontName="Helvetica-Bold")
    s["ref"] = ParagraphStyle("ref", parent=base["BodyText"], fontName="Helvetica",
                             fontSize=8.0, leading=10.6, alignment=TA_LEFT,
                             leftIndent=14, firstLineIndent=-14, spaceAfter=5,
                             textColor=BODYTXT)
    s["note"] = ParagraphStyle("note", parent=base["BodyText"], fontName="Helvetica-Oblique",
                              fontSize=8.1, leading=10.6, alignment=TA_LEFT,
                              textColor=colors.HexColor("#22303c"))
    s["exec"] = ParagraphStyle("exec", parent=s["body"], fontSize=9.6, leading=13.6,
                              spaceAfter=7)
    s["meta"] = ParagraphStyle("meta", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=8.6, leading=11.6, alignment=TA_LEFT,
                              textColor=BODYTXT, spaceAfter=0)
    s["metab"] = ParagraphStyle("metab", parent=s["meta"], fontName="Helvetica-Bold",
                               textColor=NAVY)
    return s


STYLES = _styles()


def P(text, style="body"):
    return Paragraph(escape(text), STYLES[style])


def H1(text):
    return Paragraph(escape(text), STYLES["h1"])


def note_box(text, width=None):
    t = Table([[Paragraph(escape(text), STYLES["note"])]],
              colWidths=[width or CONTENT_W], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def bullet_list(items):
    return [Paragraph(escape(x), STYLES["bullet"], bulletText="\u2022") for x in items]


def make_table(data, widths, header=True, small=False, pad=2.6):
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
                continue
            if header and i == 0:
                st = "cellw"
            elif small:
                st = "cellsmallb" if j == 0 else "cellsmall"
            else:
                st = "cellb" if j == 0 else "cell"
            out.append(Paragraph(escape(str(cell)), STYLES[st]))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
        for i in range(1, len(rows)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def caption(text):
    return Paragraph(escape(text), STYLES["caption"])


# ----------------------------------------------------------------------------
# tables (data imported from fg_tables)
# ----------------------------------------------------------------------------

import fg_tables as T

W = CONTENT_W


def size_table():
    data = [[f"<b>{c}</b>" if i == 0 else c for c, _ in [(r[0], None)]] for i, r in enumerate(T.MARKET_SIZES)]
    data = T.MARKET_SIZES
    return make_table(data, [W * 0.30, W * 0.15, W * 0.20, W * 0.16, W * 0.19], small=True)


def matrix_table():
    data = T.REG_MATRIX
    widths = [W * 0.115, W * 0.215, W * 0.185, W * 0.235, W * 0.135, W * 0.115]
    return make_table(data, widths, small=True)


def brand_table():
    data = T.BRANDS
    widths = [W * 0.19, W * 0.14, W * 0.19, W * 0.30, W * 0.18]
    return make_table(data, widths, small=True)


def price_table():
    data = T.PRICING
    widths = [W * 0.19, W * 0.23, W * 0.26, W * 0.32]
    return make_table(data, widths, small=True)


# ----------------------------------------------------------------------------
# executive summary and references
# ----------------------------------------------------------------------------

EXEC = [
    "The global market for prebiotic and probiotic functional foods is large, fast-growing and definitionally unstable. Grand View Research estimates the probiotics market at USD 114.0 billion in 2025, rising to USD 301.2 billion by 2033 at a 12.8 percent compound annual growth rate, while its narrower estimate for probiotic dietary supplements alone is USD 9.08 billion in 2024 and USD 15.45 billion by 2030 (Grand View Research, 2026; n.d.). The gap is scope: the category is a claim space across fermented foods, supplements and synbiotic formats, not one product class.",
    "Demand is real but the language is unsettled. In the 2025 IFIC Food and Health Survey, 37 percent of Americans sought gut or digestive health benefits from foods and beverages, up seven percentage points since 2022, and 64 percent later rated gut health a high or extremely high priority (IFIC, 2025; 2026). Interest has outrun a shared definition: consumers describe gut health in personal and symptomatic terms, which creates room for education and for modest, specific communication, and risk where vague claims imply disease.",
    "The science has standardised its vocabulary but not its evidence. ISAPP consensus statements define probiotics by viability, adequate dose and demonstrated host benefit (Hill et al., 2014); prebiotics by selective utilisation and benefit (Gibson et al., 2017); postbiotics as inanimate microorganisms or components with a benefit (Salminen et al., 2021); and synbiotics as mixtures in which the substrate may be designed for the co-administered organism (Swanson et al., 2020). Strain, not species, is the operative unit, and expiry counts determine whether a live-culture claim is deliverable.",
    "Regulation is the main source of fragmentation. The EU and the UK operate closed claims lists with no probiotic-specific authorised claim beyond live yoghurt cultures and lactose digestion. The US permits structure and function claims with substantiation and a disclaimer but offers no pre-market approval. Japan runs a three-tier system of nutrient function claims, approved Foods for Specified Health Uses and operator-notified Foods with Function Claims. Australia and New Zealand restrict claims to listed relationships or notified systematic reviews. Brazil requires lineage-specific petitions; India lists approved organisms, sets a 10^8 CFU per serving floor and mandates strain and expiry-count labelling; China routes functional claims through product registration, with cross-border e-commerce as a claim-free alternative. One formulation may need several claim strategies. A claim-only regime rewards good wording; a strain-and-registration regime rewards a dossier, a deposit and time.",
    "Brand strategy clusters into five patterns: category-scale food firms such as Danone and Yakult; culture specialists such as BioGaia and Probi; mass supplement houses such as P&G's i-Health and Church and Dwight; condition-specific direct-to-consumer entrants such as Pendulum and Seed; and B2B strain suppliers such as ADM and Arla. No reliable public price series was found, so the report reasons from format economics: cold chain, viability at expiry, encapsulation, stability testing and registration are the cost drivers. The clearest gaps are shelf-stable postbiotic foods with human data, affordable synbiotics in fast-growing emerging markets, and evidence in populations beyond the clinical trials. A defensible entry narrows the claim, sequences jurisdictions, secures a strain licence early, invests in expiry data, and treats postbiotic or ambient formats as a logistics answer rather than a claim.",
]


REFS = [
    ("ANVISA (2018) RDC No. 241/2018, which provides for the requirements to confirm the safety of and the health benefits from probiotics for use in foods. Agencia Nacional de Vigilancia Sanitaria, Brasilia. https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-241_2018.pdf/@@download/file"),
    ("ANVISA (2018) RDC No. 243/2018, which provides for the health requirements for dietary supplements. Agencia Nacional de Vigilancia Sanitaria, Brasilia."),
    ("ANVISA (2024) RDC No. 843/2024, on the regularisation of foods with functional or health claims and food supplements containing probiotics or enzymes. Agencia Nacional de Vigilancia Sanitaria, Brasilia."),
    ("Consumer Affairs Agency, Japan (2026) For informed food choices: food labelling and foods with health claims. Government of Japan, Tokyo. https://www.caa.go.jp/en/about_us/booklet/assets/pamphlet_en_2026_0010.pdf"),
    ("European Union (2006) Regulation (EC) No 1924/2006 of the European Parliament and of the Council on nutrition and health claims made on foods. Official Journal of the European Union, L 404."),
    ("European Union (2011) Regulation (EU) No 1169/2011 on the provision of food information to consumers. Official Journal of the European Union, L 304."),
    ("European Commission (2012, consolidated 2024) Commission Regulation (EU) No 432/2012 establishing a list of permitted health claims made on foods. EUR-Lex, CELEX 32012R0432. https://eur-lex.europa.eu/eli/reg/2012/432/2024-08-19/eng"),
    ("FAO and WHO (2002) Guidelines for the Evaluation of Probiotics in Food. Food and Nutrition Paper 85. Joint FAO/WHO Working Group Report, London, Ontario."),
    ("Food Safety and Standards Authority of India (2022) Food Safety and Standards (Health Supplements, Nutraceuticals, Food for Special Dietary Use, Food for Special Medical Purpose, and Prebiotic and Probiotic Food) Regulations, 2022. FSSAI, Ghaziabad. https://fssai.gov.in/upload/advisories/2022/04/624ac1be799dbDirection_Nutra_30_03_2022.pdf"),
    ("Food Safety and Standards Authority of India (2020) Frequently asked questions on the Food Safety and Standards (Health Supplements, Nutraceuticals, Food for Special Dietary Use, Food for Special Medical Purpose, Functional Food and Novel Food) Regulations. FSSAI, Ghaziabad."),
    ("Food Standards Australia New Zealand (2025) Australia New Zealand Food Standards Code, Standard 1.2.7: Nutrition, health and related claims. Federal Register of Legislation, compilation 8, 13 August 2025. https://www.legislation.gov.au/F2015L00394/latest"),
    ("Grand View Research (2026) Probiotics market size, share and trends analysis report by product, end-use and region, 2026-2033. Grand View Research, San Francisco."),
    ("Grand View Research (n.d.) Probiotics: dietary supplements market outlook. Grand View Research, San Francisco. Accessed 4 December 2026."),
    ("International Food Information Council (2025) 2025 Food and Health Survey. IFIC, Washington, DC. https://ific.org/research/2025-food-health-survey"),
    ("International Food Information Council (2026) Spotlight survey: Americans' perceptions of gut health. IFIC, Washington, DC."),
    ("Hill, C., Guarner, F., Reid, G. et al. (2014) Expert consensus document: the International Scientific Association for Probiotics and Prebiotics consensus statement on the scope and appropriate use of the term probiotic. Nature Reviews Gastroenterology & Hepatology, 11(8), 506-514."),
    ("Gibson, G.R., Hutkins, R., Sanders, M.E. et al. (2017) Expert consensus document: the International Scientific Association for Probiotics and Prebiotics consensus statement on the definition and scope of prebiotics. Nature Reviews Gastroenterology & Hepatology, 14(8), 491-502."),
    ("Swanson, K.S., Gibson, G.R., Hutkins, R. et al. (2020) The International Scientific Association for Probiotics and Prebiotics consensus statement on the definition and scope of synbiotics. Nature Reviews Gastroenterology & Hepatology, 17(11), 687-701."),
    ("Marco, M.L., Sanders, M.E., Ganzle, M. et al. (2021) The International Scientific Association for Probiotics and Prebiotics consensus statement on fermented foods. Nature Reviews Gastroenterology & Hepatology, 18(3), 196-208."),
    ("Salminen, S., Collado, M.C., Endo, A. et al. (2021) The International Scientific Association of Probiotics and Prebiotics consensus statement on the definition and scope of postbiotics. Nature Reviews Gastroenterology & Hepatology, 18(9), 649-667."),
    ("Marco, M.L., Cunningham, M., Bischoff, S.C. et al. (2026) The International Scientific Association for Probiotics and Prebiotics consensus statement on the definition and scope of gut health. Nature Reviews Gastroenterology & Hepatology, 23(5), 432-448."),
    ("Markowiak, P. and Sliwinska, K. (2017) Effects of probiotics, prebiotics, and synbiotics on human health. Nutrients, 9(2), 102."),
    ("Slavin, J. (2013) Fiber and prebiotics: mechanisms and health benefits. Nutrients, 5(4), 1417-1435."),
    ("US Food and Drug Administration (2025) 21 CFR 101.93: certain types of statements for dietary supplements. Electronic Code of Federal Regulations. https://www.ecfr.gov/current/title-21/chapter-I/part-101/section-101.93"),
    ("United States Congress (1994) Dietary Supplement Health and Education Act, Pub. L. No. 103-417, 108 Stat. 4173."),
    ("United Kingdom (2014) The Food Information Regulations 2014, S.I. 2014/1352. London: The Stationery Office."),
    ("NutraIngredients (2019) Probiotics regulations under review in China as regulator SAMR plays catch-up. NutraIngredients, 3 April 2019."),
]

REF_TOKENS = [
    "ANVISA (2018) RDC No. 241/2018",
    "ANVISA (2018) RDC No. 243/2018",
    "ANVISA (2024) RDC No. 843/2024",
    "Consumer Affairs Agency, Japan (2026)",
    "European Union (2006) Regulation (EC) No 1924/2006",
    "European Union (2011) Regulation (EU) No 1169/2011",
    "European Commission (2012",
    "FAO and WHO (2002)",
    "Food Safety and Standards Authority of India (2022)",
    "Food Safety and Standards Authority of India (2020)",
    "Food Standards Australia New Zealand (2025)",
    "Grand View Research (2026)",
    "Grand View Research (n.d.)",
    "International Food Information Council (2025)",
    "International Food Information Council (2026)",
    "Hill, C., Guarner, F.",
    "Gibson, G.R.",
    "Swanson, K.S.",
    "Marco, M.L., Sanders, M.E.",
    "Salminen, S.",
    "Marco, M.L., Cunningham, M.",
    "Markowiak, P.",
    "Slavin, J.",
    "US Food and Drug Administration (2025)",
    "United States Congress (1994)",
    "United Kingdom (2014)",
    "NutraIngredients (2019)",
]

# ----------------------------------------------------------------------------
# canvas and document
# ----------------------------------------------------------------------------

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
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(LM, BM - 14, PAGE_W - RM, BM - 14)
        self.setFont("Helvetica", 7.2)
        self.setFillColor(GREY)
        self.drawString(LM, BM - 24, "Prebiotic and probiotic functional foods: a market research report")
        self.drawRightString(PAGE_W - RM, BM - 24, f"Page {self._pageNumber} of {total}")
        self.restoreState()


def header_footer(canv, doc):
    if canv._pageNumber <= 1:
        return
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(LM, PAGE_H - TM + 20, PAGE_W - RM, PAGE_H - TM + 20)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(LM, PAGE_H - TM + 13, "Research report | 4 December 2026")
    canv.drawRightString(PAGE_W - RM, PAGE_H - TM + 13, "Bountix commission")
    canv.restoreState()


def story():
    st = STYLES
    out = []

    # title page
    out.append(Spacer(1, 34 * mm))
    out.append(Paragraph("BOUNTIX RESEARCH REPORT", st["kicker"]))
    out.append(Spacer(1, 4))
    out.append(Table([[""]], colWidths=[CONTENT_W], rowHeights=[2.2],
                    style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
    out.append(Spacer(1, 16))
    out.append(Paragraph("The global market for prebiotic and probiotic functional foods", st["title"]))
    out.append(Paragraph("Consumer trends, regulatory fragmentation, and brand strategies", st["subtitle"]))
    out.append(Spacer(1, 8))
    out.append(Paragraph(
        "A secondary research report on ingredient science, consumer demand, market structure, "
        "jurisdictional regulation, competitive positioning, pricing logic and white space, "
        "with a comparative regulatory matrix for eight jurisdictions.", st["subtitle"]))
    out.append(Spacer(1, 16))

    meta_rows = [
        ["Prepared for", "Bountix commission (bounty cmx8iw7ct04h2kc2pohszmklo)"],
        ["Report type", "Secondary research report, market and regulatory analysis"],
        ["Date of publication", "4 December 2026"],
        ["Data cut-off", "4 December 2026"],
        ["Geographic scope", "Global, with detailed coverage of the EU, UK, US, Japan, Australia and New Zealand, Brazil, India and China"],
        ["Source base", "Peer-reviewed consensus and clinical literature, primary regulatory text, agency guidance and named market intelligence"],
        ["Citation style", "Author-date in text; numbered-free reference list at the end"],
        ["Status", "Draft for commission review; not for filing, submission or financial use without re-verification"],
    ]
    rows = [[Paragraph(f"<b>{a}</b>", st["metab"]), Paragraph(b, st["meta"])] for a, b in meta_rows]
    mt = Table(rows, colWidths=[42 * mm, CONTENT_W - 42 * mm], hAlign="LEFT")
    mt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.35, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    out.append(mt)
    out.append(Spacer(1, 14))
    out.append(note_box(
        "Note on figures: market sizes are estimates from named commercial research firms and are labelled as such. "
        "Where no reliable public figure was found, the report says so. No estimate in this report should be used for "
        "financial valuation without independent verification. The report contains no confidential or non-public data."))
    out.append(PageBreak())

    # executive summary
    out.append(H1("Executive summary"))
    for i, para in enumerate(EXEC):
        out.append(Paragraph(escape(para), st["exec"]))
    out.append(Spacer(1, 6))
    out.append(Paragraph("At a glance", st["h2"]))
    glance = [
        ["Question", "Short answer"],
        ["What is the market?", "A large but scope-dependent estimate: USD 114.0 bn in 2025 for all probiotic segments, versus USD 9.08 bn in 2024 for supplements only."],
        ["What drives demand?", "Symptom relief, prevention and healthy aging, social normalisation, and substitution within existing food occasions."],
        ["What is the main scientific constraint?", "Strain-level and population-specific evidence; end-of-shelf-life potency; weak interaction data for synergistic synbiotics."],
        ["What is the main commercial constraint?", "Regulatory divergence: claim lists, registration dossiers and labelling rules differ materially across eight jurisdictions."],
        ["Who competes?", "Category-scale food firms, culture specialists, mass supplement houses, condition-specific DTC brands and B2B strain suppliers."],
        ["What is the biggest gap?", "Shelf-stable postbiotic foods with human data, and affordable synbiotics in fast-growing emerging markets."],
    ]
    out.append(make_table(glance, [W * 0.24, W * 0.76]))
    out.append(Spacer(1, 10))
    out.append(Paragraph("Contents", st["h2"]))
    toc = []
    for s in SECTIONS:
        toc.append(f"{s['id']}. {s['title']}")
    toc.append("References")
    toc.append("Data notes and caveats")
    for i, line in enumerate(toc):
        out.append(Paragraph(escape(line), st["meta"]))
    out.append(PageBreak())

    # body
    for sec in SECTIONS:
        out.append(H1(f"{sec['id']}. {sec['title']}"))
        for kind, text in sec["blocks"]:
            if kind == "p":
                out.append(P(text))
            elif kind == "b":
                out.append(Paragraph(escape(text), st["bullet"], bulletText="\u2022"))
            elif kind == "n":
                out.append(note_box(text))
            elif kind == "fig1":
                out.append(Spacer(1, 4))
                out.append(Image(FIG1, width=CONTENT_W, height=CONTENT_W * 0.315))
                out.append(caption("Figure 1. Published probiotic market estimates, two scopes. "
                                  "Source: Grand View Research (2026) for the all-segment series and "
                                  "Grand View Research (n.d.) for the supplements-only series. "
                                  "Values are as published; the two series are not additive."))
            elif kind == "fig2":
                out.append(Spacer(1, 4))
                out.append(Image(FIG2, width=CONTENT_W, height=CONTENT_W * 0.30))
                out.append(caption("Figure 2. Author's segmentation framework: commercial prominence of "
                                  "ingredient mechanism by format. This is a qualitative classification "
                                  "based on the product and regulatory literature reviewed, not a measured "
                                  "market share. 'Core' denotes established commercial presence, 'emerging' "
                                  "a growing but limited presence, and 'limited' a niche or experimental use."))
            elif kind == "size":
                out.append(Spacer(1, 4))
                out.append(size_table())
                out.append(caption("Table 1. Published market-size estimates by scope. Both figures are "
                                  "industry estimates, not audited statistics. The supplements-only series is "
                                  "narrower and is not comparable with the all-segment series."))
            elif kind == "matrix":
                out.append(Spacer(1, 4))
                out.append(matrix_table())
                out.append(caption("Table 2. Regulatory comparison matrix, eight jurisdictions. "
                                  "Sources: the instruments and agency documents listed in the references. "
                                  "'No separate reliable public figure found' means that no public estimate "
                                  "with a defined scope was identified; it is not an assertion of zero market."))
            elif kind == "brands":
                out.append(Spacer(1, 4))
                out.append(brand_table())
                out.append(caption("Table 3. Brand and product profiles. Product examples are taken from "
                                  "public brand and label information; formulations and strain designations "
                                  "change, and current labels should be checked before use. The table is a "
                                  "selection, not a complete census of the category."))
            elif kind == "price":
                out.append(Spacer(1, 4))
                out.append(price_table())
                out.append(caption("Table 4. Price architecture by format, as a qualitative framework. "
                                  "No reliable public price series was found for this category, so the table "
                                  "describes logic and cost drivers rather than observed price levels."))
        out.append(Spacer(1, 8))
        out.append(PageBreak())

    # references
    out.append(H1("References"))
    out.append(Paragraph(
        "Sources are listed in the order in which they are first cited in the report. Each entry was consulted "
        "for the claims attributed to it. Where a source is a commercial estimate or a news report, that status is "
        "stated in the entry.", st["body"]))
    for i, ref in enumerate(REFS, start=1):
        out.append(Paragraph(f"{i}. " + escape(ref), st["ref"]))
    out.append(Spacer(1, 12))
    out.append(H1("Data notes and caveats"))
    out.append(P("The word counts reported to the commissioner for this report were computed from the source text "
                 "used to build the PDF. Body sections are numbered 1 to 9; the executive summary is excluded from "
                 "the body count and the reference list is excluded from both counts."))
    out.append(P("No confidential data, proprietary market databases or paid reports were accessed. Commercial market "
                 "figures are reproduced from public summary pages as published, including their own scope definitions, "
                 "and should be treated as industry estimates."))
    out.append(P("Regulatory statements reflect the instruments as accessed on 4 December 2026. Several jurisdictions "
                 "have consultation or transition processes open at that date, including the Japanese GMP and "
                 "health-damage information transition to 31 August 2026, the Brazilian regularisation window, and "
                 "the Chinese draft framework for probiotic health food. These should be re-checked before a filing."))
    out.append(P("Brand product examples are illustrative of positioning and are not an endorsement. Strain designations "
                 "and formulations are subject to change; current labels and technical files should be consulted."))

    return out


def main():
    doc = BaseDocTemplate(
        PDF_PATH, pagesize=A4,
        leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
        title="Prebiotic and probiotic functional foods: a market research report",
        author="Bountix research report", subject="Market and regulatory research",
    )
    frame = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="main",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])
    doc.build(story(), canvasmaker=NumberedCanvas)
    print("built", PDF_PATH)


if __name__ == "__main__":
    main()