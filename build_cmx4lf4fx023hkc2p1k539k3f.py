#!/usr/bin/env python3
"""Build the Bountix research report on mobile-money agent networks in SSA."""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate, CondPageBreak,
)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
OUT = os.path.join(BASE, "bountix_cmx4lf4fx023hkc2p1k539k3f.pdf")

pdfmetrics.registerFont(TTFont("DJV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJV-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJV-I", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DJV-BI", "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFontFamily("DJV", normal="DJV", bold="DJV-B", italic="DJV-I", boldItalic="DJV-BI")

GREEN = colors.HexColor("#14532d")
LIGHT = colors.HexColor("#e8f0e9")
PALE = colors.HexColor("#f4f7f4")
GREY = colors.HexColor("#4b5563")
RULE = colors.HexColor("#c9d6c9")

S = {}
S["title"] = ParagraphStyle("title", fontName="DJV-B", fontSize=25, leading=30, textColor=GREEN, alignment=TA_LEFT, spaceAfter=10)
S["subtitle"] = ParagraphStyle("subtitle", fontName="DJV", fontSize=13.5, leading=18, textColor=colors.HexColor("#1f2937"), alignment=TA_LEFT, spaceAfter=8)
S["meta"] = ParagraphStyle("meta", fontName="DJV", fontSize=9.2, leading=13.5, textColor=colors.HexColor("#111827"))
S["h1"] = ParagraphStyle("h1", fontName="DJV-B", fontSize=16.5, leading=21, textColor=GREEN, spaceBefore=16, spaceAfter=8)
S["h2"] = ParagraphStyle("h2", fontName="DJV-B", fontSize=12.6, leading=17, textColor=colors.HexColor("#1f3d2b"), spaceBefore=12, spaceAfter=5)
S["h3"] = ParagraphStyle("h3", fontName="DJV-B", fontSize=10.8, leading=15, textColor=colors.HexColor("#374151"), spaceBefore=9, spaceAfter=4)
S["body"] = ParagraphStyle("body", fontName="DJV", fontSize=9.6, leading=13.9, alignment=TA_JUSTIFY, spaceAfter=6)
S["bullet"] = ParagraphStyle("bullet", parent=S["body"], leftIndent=13, bulletIndent=4, spaceAfter=3.5)
S["small"] = ParagraphStyle("small", fontName="DJV", fontSize=8.4, leading=12, textColor=GREY, alignment=TA_JUSTIFY, spaceAfter=4)
S["caption"] = ParagraphStyle("caption", fontName="DJV-B", fontSize=8.8, leading=12.4, textColor=colors.HexColor("#111827"), spaceBefore=8, spaceAfter=4)
S["cell"] = ParagraphStyle("cell", fontName="DJV", fontSize=7.6, leading=10.2, alignment=TA_LEFT)
S["cellb"] = ParagraphStyle("cellb", fontName="DJV-B", fontSize=7.6, leading=10.2, textColor=colors.white)
S["cellb"] = ParagraphStyle("cellb", fontName="DJV-B", fontSize=7.9, leading=10.6, textColor=colors.white)
S["quote"] = ParagraphStyle("quote", parent=S["body"], fontSize=9.2, leading=13.2, leftIndent=12, rightIndent=8, textColor=colors.HexColor("#1f2937"))


def P(t, style="body"):
    return Paragraph(t, S[style])


def B(t):
    return Paragraph(t, S["bullet"], bulletText="\u2022")


def CAP(t):
    return Paragraph(t, S["caption"])


def rule(width="100%", color=GREEN, thickness=2, space=6):
    t = Table([[""]], colWidths=[None], rowHeights=[thickness])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), color),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LINEBELOW", (0, 0), (-1, -1), 0, color),
    ]))
    return t


def callout(title, body, bg=PALE, border=GREEN):
    inner = [[Paragraph(f"<b>{title}</b>", ParagraphStyle("ct", fontName="DJV-B", fontSize=10, leading=13.5, textColor=GREEN, spaceAfter=3))],
             [Paragraph(body, ParagraphStyle("cb", fontName="DJV", fontSize=9.1, leading=13.1, alignment=TA_JUSTIFY))]]
    t = Table(inner, colWidths=[17.0 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, border),
        ("LINEBEFORE", (0, 0), (0, -1), 3.2, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


class NumberedCanvas:
    pass


from reportlab.pdfgen import canvas as rl_canvas


class DocCanvas(rl_canvas.Canvas):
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
        if self._pageNumber == 1:
            return
        w, h = A4
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(2 * cm, 1.45 * cm, w - 2 * cm, 1.45 * cm)
        self.setFont("DJV", 7.6)
        self.setFillColor(GREY)
        self.drawString(2 * cm, 1.05 * cm, "Financial inclusion through mobile-money agent networks | December 2026")
        self.drawRightString(w - 2 * cm, 1.05 * cm, f"Page {self._pageNumber} of {total}")


def make_doc():
    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=2.0 * cm, rightMargin=2.0 * cm, topMargin=1.9 * cm, bottomMargin=2.0 * cm,
        title="Financial inclusion through mobile-money agent networks in sub-Saharan Africa",
        author="Research Desk", subject="Research report", creator="Research Desk",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])
    return doc


story = []

# ---------------------------------------------------------------- title page
story.append(Spacer(1, 1.6 * cm))
story.append(Table([[Paragraph("RESEARCH REPORT", ParagraphStyle("k", fontName="DJV-B", fontSize=9, leading=12, textColor=colors.white))]],
                  colWidths=[4.6 * cm], rowHeights=[0.75 * cm],
                  style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), GREEN),
                                    ("LEFTPADDING", (0, 0), (-1, -1), 10), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")])))
story.append(Spacer(1, 1.1 * cm))
story.append(P("Financial inclusion through mobile-money agent networks in sub-Saharan African emerging markets", "title"))
story.append(P("How last-mile agent networks expand or constrain access for unbanked adults in Kenya, Nigeria, Ghana, South Africa and Tanzania, and what policymakers and operators should change next", "subtitle"))
story.append(Spacer(1, 0.35 * cm))
story.append(rule())
story.append(Spacer(1, 0.55 * cm))

meta_rows = [
    [P("<b>Report type</b>", "meta"), P("Long-form research report with original comparative analysis", "meta")],
    [P("<b>Focus countries</b>", "meta"), P("Kenya, Nigeria, Ghana, South Africa and Tanzania", "meta")],
    [P("<b>Evidence base</b>", "meta"), P("Peer-reviewed studies, central-bank and regulator publications, national demand-side surveys, GSMA industry data and company filings, 2018-2026", "meta")],
    [P("<b>Sources</b>", "meta"), P("24 named public sources, including 11 primary-policy or central-bank documents (full list in Section 10)", "meta")],
    [P("<b>Date</b>", "meta"), P("December 2026", "meta")],
    [P("<b>Brief reference</b>", "meta"), P("cmx4lf4fx023hkc2p1k539k3f", "meta")],
]
mt = Table(meta_rows, colWidths=[4.1 * cm, 12.9 * cm])
mt.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("LINEBELOW", (0, 0), (-1, -1), 0.35, RULE),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
]))
story.append(mt)
story.append(Spacer(1, 0.9 * cm))
story.append(callout(
    "How to read this report",
    "Every figure is attributed to a named source and year. Figures drawn from survey estimates are labelled as estimates. "
    "Where this report combines sources or calculates a ratio, the calculation is labelled as an author calculation. "
    "The report separates observed inclusion gains (measured account or usage uptake) from remaining access gaps (exclusion, "
    "agent density, cost and gender gaps). It does not claim that agent networks alone caused observed gains; the evidence is "
    "associative and, in most cases, non-experimental.",
    bg=colors.HexColor("#eef4ee"),
))
story.append(Spacer(1, 0.5 * cm))
story.append(P("This report is an independent synthesis of public sources. It is not investment advice, and it does not rely on non-public data, "
              "account credentials or social media.", "small"))
story.append(PageBreak())

# ---------------------------------------------------------------- executive summary
story.append(P("Executive summary", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.25 * cm))

story.append(P(
    "Mobile-money agent networks are the last-mile delivery mechanism for digital financial services across most of sub-Saharan Africa, "
    "and they are the reason inclusion has risen fastest where bank branches are scarce. In 2024, Sub-Saharan Africa held 28 million registered "
    "mobile-money agents, 10 million of them active on a monthly basis, and 1.1 billion registered mobile-money accounts (GSMA 2025). "
    "The region also recorded the world's highest mobile-money account ownership: 40 per cent of adults in 2024, up from 27 per cent in 2021 "
    "(World Bank 2025). Yet the same period shows that account ownership overstates usable access. Nigeria remains 26 per cent excluded "
    "among adults (EFInA 2023), Tanzania still has 24 per cent excluded on the 2023 FinScope measure (BOT 2023), and women in the region "
    "hold accounts at a 12 per cent lower rate than men (World Bank 2025)."))
story.append(P(
    "This report synthesises 24 public sources to answer four questions: how dense are agent networks relative to excluded populations; "
    "how do fee structures and regulation shape who can use them; how do telco-led, bank-led and fintech-led models differ; and what "
    "would widen inclusive access without weakening the agent businesses that deliver it. The central finding is a density gradient. "
    "Where exclusion is low, as in South Africa, agent density is low but access is high because branches, agency banking and fintech "
    "interfaces substitute for agents. Where exclusion is high, agent density is high in absolute terms but still thin relative to the "
    "unbanked: Nigeria's 1.95 million agents equate to only 5.6 agents per 100 excluded adults, and Tanzania's 1.24 million agents "
    "to 10.3 per 100. Kenya's 310,000 agents equate to about 9.5 per 100 excluded adults, and Ghana's 699,592 registered agents "
    "to 11.3 per 100. These are author calculations on different years' data and are indicative, not causal."))

story.append(P("What the evidence shows", "h2"))
story.append(B(
    "<b>Scale is real, and concentrated.</b> Sub-Saharan Africa accounted for 77 per cent of the global increase in registered agents in 2024, "
    "and West Africa alone held 9.1 million registered agents, although only 45 per cent of those were active on a monthly basis (GSMA 2025)."))
story.append(B(
    "<b>Agent income is narrow and fragile.</b> More than 5.2 million agents and their households depend partly or wholly on cash-in/cash-out "
    "commissions (GSMA 2022). Rural agents take an average of 42 minutes to replenish float, compared with 26 minutes in urban areas, and only "
    "39 per cent use formal financial institutions for replenishment (GSMA/MicroSave 2022)."))
story.append(B(
    "<b>Liquidity, not simply distance, constrains use.</b> In rural Uganda, agent liquidity strengthened the mobile-money-to-inclusion "
    "relationship by 27 percentage points (Bongomin et al. 2023). A meta-analysis of 54 studies finds a pooled 19.0 percentage-point "
    "association between mobile money and digital financial inclusion, but with very high heterogeneity (I-squared 72.7 per cent), "
    "so the pooled figure should be treated as an indicative average, not a universal effect (Beyene et al. 2026)."))
story.append(B(
    "<b>Regulation sets the price of access.</b> Nigeria's 2026 charge guide permits an on-us agent cash-out surcharge of NGN 100 per "
    "NGN 20,000 (0.5 per cent) and no charge for on-us cash-in, while prohibiting agents from charging outside the regulated regime "
    "(CBN 2026a, 2023). Kenya's 2022-2025 National Payments Strategy instead relies on Pricing Principles, transparency and gradual "
    "tariff reform rather than a single statutory cap (CBK 2022)."))
story.append(B(
    "<b>Gender gaps persist even where agent networks expand.</b> Women were 39 per cent of customers and 23 per cent of agents at one "
    "Congolese microfinance institution; female customers were 7.5 percentage points more likely to transact with a female agent "
    "(World Bank/IFC 2024). Across the region, the account-ownership gender gap was 12 percentage points in 2024, and 22 points in Nigeria "
    "(World Bank 2025)."))
story.append(B(
    "<b>The binding constraints differ by market.</b> In Kenya and Tanzania, the constraint is the final mile and affordability. In Nigeria, "
    "it is the coexistence of dense agent networks with low mobile-money use (12 per cent of adults in 2023) and high exclusion "
    "(26 per cent). In Ghana, mobile money is already the main account type, so the constraint is depth: credit, savings and "
    "usage quality. In South Africa, the constraint is not agent access at all but the banked/unbanked divide inside a 96 per cent "
    "included population."))

story.append(callout(
    "Bottom line for policymakers",
    "Agent density matters most where exclusion is high, but density alone does not produce inclusion. The highest-return interventions "
    "are liquidity support for rural agents, transparent and affordable fee schedules, and agent-gender policies that address ownership as "
    "well as presence. In markets already near universal inclusion, the policy priority shifts to usage depth, dormant accounts and "
    "the banked/unbanked divide.",
    bg=colors.HexColor("#eef4ee"),
))
story.append(PageBreak())

# ---------------------------------------------------------------- 1. introduction
story.append(P("1. Introduction and scope", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "Financial inclusion is usually measured by account ownership. That measure is useful but incomplete. An account that cannot be "
    "accessed, funded or used in time is not inclusion. In rural and peri-urban sub-Saharan Africa, the practical test of inclusion is "
    "whether a person can reach a nearby agent who holds enough cash and e-money, charges a fee the customer accepts, and can verify "
    "identity and resolve problems. Mobile-money agent networks are the physical layer of that test. They are small shops, kiosks, "
    "chemist shops and corner stores that act as authorised intermediaries for cash-in, cash-out, bill payment and, in some markets, "
    "account opening and customer education."))
story.append(P(
    "The sector has changed rapidly. GSMA reports 28 million registered mobile-money agents globally in 2024, up 20 per cent on 2023, "
    "with 10 million active on a monthly basis, up 17 per cent; 77 per cent of the growth came from Sub-Saharan Africa (GSMA 2025). "
    "At the same time, agent networks are maturing. In several markets the number of active agents is growing faster than the value "
    "of cash-in and cash-out transactions on which agent commissions depend, which puts pressure on agent profitability and service quality "
    "(GSMA 2022). The result is a policy tension: expansion is necessary to reach the unbanked, but uncompetitive expansion can produce "
    "ghost agents, poor liquidity and weak customer protection."))
story.append(P(
    "This report focuses on five economies that span the region's regulatory and commercial models: Kenya, Nigeria, Ghana, South Africa "
    "and Tanzania. Kenya and Tanzania are telco-led mobile-money markets with large agent networks and near-universal mobile coverage. "
    "Nigeria has the region's largest absolute agent network and the largest excluded population, but a comparatively low mobile-money "
    "usage rate. Ghana is a telco-led market where mobile money has become the dominant account type. South Africa is the outlier: "
    "high inclusion, a developed banking sector, and a very different, branch-and-agency-banking model with relatively few mobile-money "
    "agents. Comparing them makes clear that there is no single agent-network model that fits every market."))

story.append(P("Scope and definitions", "h2"))
story.append(P(
    "The report covers adults, not the whole population. \"Inclusion\" refers to access to at least one formal financial service, "
    "including a mobile-money account, bank account, savings and credit cooperative or other formal provider. \"Excluded\" means an adult "
    "who reports no formal financial service. \"Underbanked\" or \"informally included\" refers to adults who use only informal services. "
    "Where a survey uses a different definition, the report says so. Agent density is expressed as the number of active or registered "
    "agents per 100 excluded adults, a deliberately coarse proxy for proximity and competition. It is not a measure of travel time, "
    "agent quality or actual usage, and the report uses the phrase \"author calculation\" wherever the ratio is derived rather than published."))
story.append(P(
    "The evidence review covers 2018-2026, with older foundational studies used where they remain the best available source on agent "
    "economics or gender. It prioritises peer-reviewed research, central-bank and regulator publications, national demand-side surveys, "
    "multilateral data and company filings. Industry reports from GSMA and MicroSave are treated as secondary but authoritative industry "
    "evidence, and their underlying surveys are named. The report does not use social media, non-public data or account credentials. "
    "Where a figure could not be verified to a named source, it is omitted rather than estimated silently."))

story.append(callout(
    "Key terms",
    "<b>Agent:</b> an authorised independent business providing cash-in/cash-out or related services on behalf of a mobile-money operator, "
    "bank or payment service provider. <b>Active agent:</b> an agent with at least one transaction in the reference period; definitions "
    "vary, usually 30 days. <b>Float:</b> the cash and e-money an agent holds to meet customer demand. <b>CICO:</b> cash-in and cash-out, "
    "the commission-generating core of the agent business. <b>Telco-led:</b> a mobile network operator owns or controls the wallet and "
    "the primary agent channel. <b>Bank-led:</b> a bank or payment service bank owns or controls the relationship. "
    "<b>Fintech-led:</b> a technology company owns the customer interface and regulatory licence or partners with one.",
    bg=colors.HexColor("#f7f9f7"),
))
story.append(PageBreak())

# ---------------------------------------------------------------- 2. methodology
story.append(P("2. Methodology and evidence base", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "This is a structured literature and policy review, not a primary data collection. The method has six steps: define the outcome and "
    "the comparison; assemble a source pool across academic, official and industry categories; extract every figure with its year and "
    "population; separate observed measurements from estimates and author calculations; organise the evidence by country and by theme; "
    "and test the synthesis against alternative explanations. The aim is a transparent chain from source to claim, not an exhaustive "
    "systematic review. The report does not pool survey estimates into a single regional figure, because the surveys use different "
    "definitions, reference periods and sampling frames."))
story.append(P("Source hierarchy", "h2"))
story.append(P(
    "Sources are grouped in four tiers. Tier 1 comprises central-bank, regulator and government policy documents, including supervisory "
    "reports, strategies and charge guides. These are authoritative for regulation, market structure and operational statistics, but they "
    "may reflect institutional self-reporting. Tier 2 comprises national demand-side surveys and multilateral research, such as FinScope "
    "and the Global Findex Database. These are the best available measures of exclusion, account ownership and usage, but they are "
    "cross-sectional and rely on self-reporting. Tier 3 comprises peer-reviewed empirical studies and systematic reviews, which provide "
    "causal or comparative evidence but are often country-specific and subject to publication bias. Tier 4 comprises industry data from "
    "GSMA, MicroSave and company filings, which provide market scale and operational detail that official statistics may not capture."))
story.append(P(
    "The source pool contains 24 named sources. Eleven are primary-policy or central-bank documents: the Kenya National Payments Strategy "
    "2022-2025, the 2024 FinAccess Household Survey, the CBN Regulatory Framework for Agent Banking (2023), the CBN Guide to Charges "
    "(April 2026), two CBN financial-stability reports, the Bank of Ghana 2022 Annual Report and Payment Systems Oversight Annual Report, "
    "the Bank of Tanzania National Payment System Annual Report 2023 and Annual Financial Inclusion Report 2024, and the South African "
    "Reserve Bank Digital Payments Roadmap and National Payment System Regulatory and Oversight Report 2024. The remaining sources are "
    "peer-reviewed studies, multilateral research and industry reports. All are listed in Section 10 with the claim each supports."))
story.append(P("Measuring inclusion and access gaps", "h2"))
story.append(P(
    "The report uses three measures. The first is formal financial inclusion, usually the share of adults with an account at a formal "
    "provider or a mobile-money account. The second is exclusion, the share of adults with no formal account. The third is access depth, "
    "which includes usage frequency, fee burden, agent proximity and gender. No single source reports all three for all five countries, "
    "so the report combines them and flags where a measure is missing. For example, FinScope 2022 reports that 96 per cent of South African "
    "adults were formally included and 82 per cent were banked; the difference shows that inclusion and banking are not the same thing. "
    "That gap is itself a finding."))
story.append(P("Original comparative analysis", "h2"))
story.append(P(
    "The report's original contribution is a five-country comparative matrix that aligns inclusion rates, exclusion estimates, agent counts, "
    "agent density per 100 excluded adults, model type and regulatory constraint in one view. Because the underlying data come from different "
    "years and definitions, the matrix is presented as a structured comparison, not a league table. Two companion tables show the arithmetic "
    "behind the density figures and the fee/regulatory comparison. The density calculations use a consistent method: published agent counts "
    "divided by the author's estimate of the excluded adult population, multiplied by 100. Adult populations are stated in the table notes "
    "and are themselves author estimates where no single survey figure is used."))
story.append(P("Estimating excluded populations", "h2"))
story.append(P(
    "Where a survey reports inclusion but not an adult population, the report estimates the excluded population as the adult base multiplied "
    "by the exclusion rate. The adult bases are: 33 million for Kenya (16+), 133 million for Nigeria (15+), 19.5 million for Ghana (15+), "
    "40 million for South Africa (16+) and 50 million for Tanzania (16+). These are working estimates used only to express density and "
    "are labelled as such. The calculations are sensitive to the adult base: a 10 per cent change in the base changes the density ratio "
    "by about 10 per cent. The report therefore presents density as an order-of-magnitude comparison, not a precise ranking."))
story.append(P("Limits of the method", "h2"))
story.append(P(
    "Four limits matter. First, source years differ: agent counts may predate or postdate inclusion surveys by two years or more. Second, "
    "agent definitions differ; a registered agent is not the same as an active agent, and some networks have high registration-to-activity "
    "ratios. Third, inclusion surveys measure self-reported access, not usage quality. Fourth, the literature is dominated by observational "
    "studies, so causal claims about agent density and inclusion are weaker than associations. The report labels estimates, calculations "
    "and causal language accordingly. A sensitivity note at the end of Section 5 shows how the density ranking changes if active rather "
    "than registered agents are used, or if the adult base is varied."))
story.append(PageBreak())

# ---------------------------------------------------------------- 3. landscape
story.append(P("3. The agent-network landscape: scale, economics and constraints", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "Agent networks are often described as a distribution channel. They are better understood as a market with its own economics: "
    "agents pay for licensing, technology and rent; they hold cash and e-money; they earn commissions on transactions and, in some "
    "markets, earn from other services; and they bear the risk of liquidity shortfalls, fraud and competition from nearby agents. "
    "Understanding that economics is necessary because inclusion policy that ignores it either over-constrains the network or under-"
    "funds it."))

story.append(P("3.1 Scale and regional concentration", "h2"))
story.append(P(
    "Globally, mobile-money agent networks grew from a relatively small base in the early 2010s to 28 million registered agents and "
    "10 million active agents in 2024, according to GSMA's State of the Industry Report. The growth was overwhelmingly regional: "
    "Sub-Saharan Africa accounted for 77 per cent of the increase in registered agents worldwide, and 17 million of the region's "
    "registered agents were active on a monthly basis, or 38 per cent. West Africa led on registered agents with 9.1 million, while "
    "East Africa led on active agents with 5.4 million (GSMA 2025). These are two different rankings, and the difference "
    "matters: registration is a supply-side administrative count, while activity reflects whether agents are actually serving customers."))
story.append(P(
    "In Sub-Saharan Africa, agents digitised USD 356 billion of funds in 2024, up 26 per cent, and the region recorded 80 billion "
    "transactions worth USD 1.1 trillion. Globally, mobile-money transactions reached 108 billion worth USD 1.68 trillion. The regional "
    "share is therefore not just about account numbers; it is about the volume of low-value, high-frequency payments that agents process "
    "(GSMA 2025). Agent networks also remain the dominant cash-movement interface: more than half of the funds entering the global "
    "mobile-money ecosystem in 2024 were cashed in or out through agents (GSMA 2025)."))
story.append(P(
    "The concentration has a distributional implication. When a small number of sub-regions and a small number of operators account for "
    "most growth, the agent network is not evenly spread across the population. GSMA's regional cuts show that West Africa has many "
    "registered agents but a lower share that is active, whereas East Africa has fewer registered agents but a higher active share. "
    "A policy that targets registration will therefore produce a different map from a policy that targets active, well-capitalised agents."))

story.append(P("3.2 Agent economics: commissions, float and liquidity", "h2"))
story.append(P(
    "Most agents earn commissions on cash-in and cash-out transactions. The commission rate is set by the mobile-money operator or bank "
    "and varies by market, transaction size and channel. In Kenya, the National Payments Strategy notes that the value of agent-mediated "
    "mobile-money transactions rose from 23 per cent of GDP in 2010 to 60 per cent in 2021, with over 2.2 billion transactions worth "
    "over Ksh 6.9 trillion in 2021 (CBK 2022). That scale makes the agent channel central to the economy, but it also means agent "
    "income depends on a small number of high-volume customers and on fees that regulators are increasingly scrutinising."))
story.append(P(
    "GSMA and MicroSave's 2022 agent-sustainability research surveyed agents in Côte d'Ivoire, Kenya and Mozambique. It found that "
    "over 5.2 million agents and their households depend partly or wholly on cash-in/cash-out commissions. Most agents have multiple "
    "revenue sources, but mobile money remains an important income stream, especially in rural areas. The same research found that "
    "active agents are growing faster than the combined value of cash-in and cash-out transactions in Sub-Saharan Africa, which compresses "
    "revenue per agent (GSMA/MicroSave 2022)."))
story.append(P(
    "Float is the operational core. An agent must hold enough cash for withdrawals and enough e-money for deposits, and must replenish "
    "both without running out at the wrong moment. Rural agents face longer replenishment times and fewer formal options. In the Kenya "
    "sample, rural respondents took an average of 42 minutes to replenish float, compared with 26 minutes in urban areas; only 39 per "
    "cent used formal financial institutions for replenishment, while 42 per cent relied on super-agents, 19 per cent on agent-to-agent "
    "loans and 19 per cent on digital credit apps (GSMA/MicroSave 2022). These are not marginal operational details. A 42-minute "
    "replenishment cycle is incompatible with a small shop that cannot close for an hour during peak trading, and reliance on digital "
    "credit apps introduces a second debt relationship into the agent's business."))
story.append(P(
    "Liquidity also affects customers. The World Bank/IFC study of a Congolese microfinance institution found that agent liquidity "
    "strengthened the relationship between mobile money and financial inclusion among unbanked rural poor households by 27 percentage "
    "points (Bongomin et al. 2023). The mechanism is straightforward: when an agent cannot provide cash or e-money, the customer's "
    "account is technically active but practically useless. This is why agent density without liquidity is a weak inclusion metric."))

story.append(P("3.3 What the evidence says about effects", "h2"))
story.append(P(
    "The research literature is large and generally positive, but it is not uniform. A systematic review and meta-analysis by Beyene "
    "et al. (2026) synthesised 54 studies published between 2010 and 2026 on East and Sub-Saharan Africa. The random-effects pooled "
    "estimate was 19.0 percentage points (95 per cent CI 13.1 to 24.9), but heterogeneity was very high (I-squared 72.7 per cent) and "
    "the prediction interval ranged from -6.8 to 44.8 percentage points. The authors describe the pooled estimate as exploratory. "
    "The practical reading is that mobile money is associated with materially higher digital financial inclusion on average, but the "
    "effect varies enough across contexts that a single policy target derived from the pooled figure would be inappropriate."))
story.append(P(
    "The evidence is strongest for risk sharing and consumption smoothing. Households with access to mobile money are better able to "
    "absorb shocks, smooth consumption and receive remittances. The evidence on savings is mixed, and the evidence on credit is "
    "thinner. Beyene et al. also find that perceived ease of use, phone ownership, education, income and distance to agents are "
    "consistent adoption determinants, while fraud, fees and thin networks are dominant barriers. This matters for policy: interventions "
    "that only open accounts will address a minority of the barriers that keep adults out of active use."))
story.append(P(
    "A second body of work focuses on agent networks specifically. Grzybowski et al. (2023) examine mobile money and financial inclusion "
    "across Sub-Saharan Africa and find that network availability and digital infrastructure are central conditions for inclusion, "
    "not merely background factors. The Atlantis Press study of 45 emerging markets concludes that mobile-money agents are the main "
    "contributor to digital financial inclusion in developing countries, followed by digital connectivity. Both are consistent with "
    "the density findings in Section 5, but both are cross-country associations and should not be read as proof that adding agents "
    "always raises inclusion."))

story.append(P("3.4 The economics of the last mile", "h2"))
story.append(P(
    "Agent networks are a hybrid of retail and financial services. Agents often have other businesses, and mobile money may be a partial "
    "income source rather than the main one. This diversification is economically sensible but creates a strategic risk: when mobile money "
    "commissions fall, agents may reduce service quality or exit, and the network may thin exactly where it is most needed. The GSMA "
    "research finds that most urban agents replenish float through financial institutions (68 per cent) or super-agents (60 per cent), "
    "whereas rural agents rely more on informal and self-generated methods. That asymmetry suggests that liquidity support and "
    "super-agent networks are more important in rural areas than blanket subsidies."))
story.append(P(
    "Fees are the other side of the ledger. Agents need enough commission to cover costs, but customers need low enough fees to use "
    "the service for small transactions. Regulators have responded with price floors, caps, disclosure rules and prohibitions on "
    "charging outside the regulated regime. The result is a trade-off that no single fee level can resolve: a cap that is too low "
    "can push agents out of rural areas; a cap that is too high can make small transactions uneconomic for poor customers. The "
    "country cases in Section 4 show how different regulatory choices produce different agent behaviours."))
story.append(PageBreak())

# ---------------------------------------------------------------- 4. countries
story.append(P("4. Country-level analysis", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "The five cases differ in more than exclusion rates. They differ in who owns the customer relationship, how agents are licensed, "
    "how fees are set and how quickly the market can substitute one channel for another. The summaries below follow that logic: "
    "scale first, then model, then the binding constraint."))

story.append(P("4.1 Kenya", "h2"))
story.append(P(
    "Kenya is the region's reference case for telco-led mobile money. Safaricom's M-Pesa, launched in 2007, turned a telecommunications "
    "product into a mass-payment system and created a dense network of small-shop agents. The 2024 FinAccess Household Survey, "
    "fielded by the Central Bank of Kenya with the Kenya National Bureau of Statistics and FSD Kenya, found that 84.8 per cent of adults "
    "had formal financial access in 2024, up from 83.7 per cent in 2021, while exclusion fell from 11.6 per cent to 9.9 per cent and "
    "informal reliance rose from 4.7 per cent to 5.2 per cent (CBK 2024). Mobile money was the main channel: 82.3 per cent of adults "
    "used mobile money, corresponding to 23.2 million users, compared with 14.8 million bank users. Daily mobile-money use more than "
    "doubled to 52.6 per cent from 23.6 per cent in 2021 (CBK 2024). The gender gap in formal access narrowed to 1.6 percentage points, "
    "which the survey describes as near parity."))
story.append(P(
    "The remaining exclusion is concentrated. Rural youth made up 45.6 per cent of the excluded population, and the leading barriers "
    "were lack of a mobile phone (64.1 per cent) and lack of an identity card (51.5 per cent) (CBK 2024). Those are not agent-network "
    "problems in the first instance: they are identity, connectivity and affordability problems that determine whether a person can "
    "use an agent at all. Agent supply is also substantial. CBK reported about 310,000 mobile-money agents in July 2022, and agent-"
    "mediated transactions reached 60 per cent of GDP in 2021, with 2.2 billion transactions worth over Ksh 6.9 trillion (CBK 2022). "
    "The network is therefore not the binding constraint in urban areas; it is the binding constraint where agents are absent, "
    "undercapitalized or unaffordable."))
story.append(P(
    "Kenya's regulatory approach is principle-based rather than a single price cap. The National Payments Strategy 2022-2025 set out "
    "five principles, including customer centricity, transparency, fairness and equity, choice and competition, and integrity of trust "
    "funds, and announced a gradual rollout of Pricing Principles for mobile money (CBK 2022). Full interoperability among participating "
    "mobile-money providers was achieved in July 2022 for person-to-person, merchant and bill-payment transactions (CBK 2022). "
    "The strategy also identified limited merchant acceptance, limited interoperability and weak APIs as constraints on competition. "
    "The policy logic is to lower the cost of switching and increase transparency rather than to dictate a uniform tariff."))
story.append(P(
    "The assessment is that Kenya has converted account access into frequent use more successfully than most peers, but the marginal "
    "gain is slowing: mobile-money uptake rose only 0.9 percentage points between 2021 and 2024 (CBK 2024). The next gains are likely "
    "to come from usage depth, agent liquidity and the identity/connectivity barrier, not from opening more accounts. A policy that "
    "prioritises new agent registrations in already-served areas would have low marginal returns; a policy that targets rural youth "
    "with identity support, phone access and liquidity would have higher returns."))

story.append(P("4.2 Nigeria", "h2"))
story.append(P(
    "Nigeria has the region's largest absolute agent network and its largest excluded population, but the relationship between the two "
    "is less direct than the raw counts suggest. The EFInA Access to Financial Services in Nigeria 2023 survey found that 52.4 per cent "
    "of adults were banked (58.3 million), 12.0 per cent used other formal financial services (13.3 million), 9.7 per cent relied on "
    "informal services (10.7 million) and 26.0 per cent were excluded (28.9 million) (EFInA 2023). Women were disproportionately "
    "excluded: 36.6 per cent of women were in the excluded category, compared with the national average."))
story.append(P(
    "Agent penetration has grown faster than mobile-money use. Financial service agents were used by 54 per cent of adults in 2023, "
    "up from 24 per cent in 2020 and 4.4 per cent in 2018 (EFInA 2023). Mobile-money usage reached about 12 per cent of adults "
    "(12.8 million) in 2023, up from 5 per cent (5.2 million) in 2020, and at least nine in ten mobile-money users also used banking "
    "services. Financial service agents extended access to about 11 million adults who did not use banks or mobile money. The survey "
    "also found that 17 per cent of adults (12.2 million) were formally included without a transactional account, and 88 per cent of "
    "those used formal financial service agents (EFInA 2023). In other words, the agent network is doing real inclusion work, but much "
    "of it is agency banking or agent-mediated access rather than mobile-money wallets."))
story.append(P(
    "The Central Bank of Nigeria's financial-stability data show 1,952,242 agents at end-December 2024, up from 1,892,516 in June 2024, "
    "or 1,758 agents per 100,000 adults; the number of POS terminals reached 5,560,422 (CBN 2024a, 2024b). These figures cover "
    "agent-banking and payment terminals broadly, not mobile-money agents alone. They should therefore be read as an upper bound on "
    "mobile-money agent density. Mobile-money transactions rose to 10,156.56 billion naira in the second half of 2024, up 62.6 per cent "
    "on the first half (CBN 2024b). The market is large and growing, but the split between agent-mediated bank transactions and "
    "mobile-money transactions matters for inclusion: a POS agent that only processes bank card payments is not a mobile-money agent."))
story.append(P(
    "Regulation is detailed and increasingly fee-specific. The 2023 Regulatory Framework for Agent Banking requires agents to operate "
    "under a licensed financial institution and prohibits charging customers fees outside the regulated regime (CBN 2023). The 2026 "
    "Guide to Charges sets an on-us agent cash-out surcharge of NGN 100 per NGN 20,000 (0.5 per cent), with no charge for on-us "
    "cash-in; not-on-us cash-out carries the same NGN 100 per NGN 20,000 base plus a principal-set surcharge, and not-on-us cash-in "
    "carries the applicable electronic funds transfer fee plus NGN 100 (CBN 2026a). The framework distinguishes on-us from not-on-us "
    "agents, which is analytically useful because the second type competes across networks and has more pricing discretion."))
story.append(P(
    "The assessment is a case of density without proportional usage. With 26 per cent excluded and only 12 per cent using mobile money, "
    "Nigeria has a large agent network but a large share of agents whose main activity is bank or POS transaction processing. Closing "
    "the gap requires converting agent relationships into active wallets for the 12.2 million formally included without a transactional "
    "account and the 28.9 million excluded adults, with particular attention to women, rural residents and low-income households. "
    "A policy that simply counts agents will overstate progress; a policy that counts active mobile-money accounts per excluded adult "
    "account will be more informative."))
story.append(PageBreak())

story.append(P("4.3 Ghana", "h2"))
story.append(P(
    "Ghana is a telco-led market in which mobile money has become the default account for many adults. The Bank of Ghana's 2022 "
    "Annual Report recorded 699,592 registered mobile-money agents, up 20.69 per cent, and 505,122 active agents, up 14.16 per cent. "
    "Registered mobile-money accounts reached 55,288,500, up 14.45 per cent, while active accounts reached 20,380,716, up 13.55 per cent. "
    "The system processed 5,067,513,712 transactions, up 19.33 per cent, with a total value of GH¢1,072,157 million, up 9.59 per cent "
    "(BoG 2022). The gap between registered and active accounts (about 35 million) is a reminder that registration is not use; "
    "the gap between active accounts and active agents is smaller, which suggests that a large share of active accounts are placed "
    "with a relatively small set of active agents."))
story.append(P(
    "Demand-side data show a different trajectory. The FinScope 2021 survey reported that 68.23 per cent of adults had an account at "
    "a formal provider or mobile-money provider, and 59.69 per cent had a mobile-money account. Account ownership rose from 41.51 per "
    "cent in 2014 and 57.72 per cent in 2017. Mobile-money ownership rose from 13.01 per cent in 2014 and 38.95 per cent in 2017 "
    "to 59.69 per cent in 2021. The gender gap was 9.62 percentage points in 2021: 55.00 per cent of women and 64.62 per cent of men "
    "had a mobile-money account (FinDev Gateway 2025, drawing on FinScope 2021). Ghana's inclusion is therefore high by regional "
    "standards, but the remaining gap is concentrated among poorer, rural and less-educated adults, and the account is often used for "
    "payments rather than savings or credit."))
story.append(P(
    "The supply-side picture shows rapid formalization but also multi-account inflation. The 2023 Financial Inclusion Report reported "
    "registered mobile-money accounts at 323.83 per cent of the adult population and active accounts at 112.55 per cent, figures that "
    "exceed 100 per cent because many adults hold multiple accounts. It also recorded 12,491 POS terminals, a decrease from the "
    "previous period. The report uses these indicators to show provider uptake, not individual inclusion, and should be read that way "
    "(MoFEP 2023). The regulatory framework has focused on mobile-money limits, operator licensing and oversight; the Bank revised "
    "wallet limits in 2022 and continues to monitor the system (BoG 2022)."))
story.append(P(
    "The assessment is that Ghana has largely solved first-order access: mobile money is the main account, and the remaining challenge "
    "is depth. The binding constraints are savings and credit behaviour, dormant balances, fee sensitivity for small transactions, "
    "and the quality of agent service in low-density areas. A policy response focused only on agent registration would be misaligned "
    "with the evidence; the higher-return levers are usage incentives, savings products, credit scoring that does not exclude thin-file "
    "customers, and liquidity support for agents in rural areas."))

story.append(P("4.4 Tanzania", "h2"))
story.append(P(
    "Tanzania combines a large, fast-growing agent network with a regulatory system that has invested heavily in interoperability and "
    "identity. The FinScope 2023 survey reported that 76 per cent of adults had access to formal financial services, up 11 percentage "
    "points from 65 per cent in the period up to 2022, and that 72 per cent used mobile money, up 12 percentage points (BOT 2023). "
    "That leaves roughly a quarter of adults outside formal inclusion. Mobile money is not a niche product in Tanzania; it is the "
    "primary channel for a majority of adults."))
story.append(P(
    "The Bank of Tanzania's National Payment System Annual Report 2023 records 1.24 million mobile-money agents, up 19.37 per cent "
    "from 1.04 million in 2022, and 51.72 million active mobile-money accounts, up 34.89 per cent from 38.34 million. Transaction "
    "volume reached 5.06 billion and value TZS 154,705.77 billion, up 35.33 per cent (BOT 2023a). The 2024 report shows continued "
    "expansion: 1.48 million agents, up 19.0 per cent, and 60.75 million active accounts, up 17.5 per cent (BOT 2023b). The 2025 "
    "report reports 1.98 million agents, up 33.8 per cent, 75.78 million active accounts, up 24.7 per cent, and 6.31 billion "
    "transactions in 2025; the Financial Inclusion Index (TanFiX) rose to 0.83 from 0.81 (BOT 2025). The acceleration in agent growth "
    "in 2025 is notable: agent growth outpaced account growth, which is consistent with both network expansion and per-agent revenue pressure."))
story.append(P(
    "Tanzania's regulatory model is comparatively enabling. The Bank has supported interoperability, including the Tanzania Interbank "
    "Payment System and connections for multiple financial service providers, and has promoted e-KYC and national-ID integration. "
    "The 2025 report notes 47 financial service providers connected to the interoperability system and 630,000 monthly self-care "
    "reversals. These measures reduce the cost of switching and make it easier for customers to move money across providers, which "
    "in theory disciplines pricing and improves service quality. The same report emphasizes rural electrification, ID distribution "
    "and financial-literacy outreach as complements to agent expansion (BOT 2025)."))
story.append(P(
    "The assessment is that Tanzania is the clearest example of agent-led inclusion at scale, but also the clearest example of the "
    "limits of counting agents. With 24 per cent excluded, a network of about two million agents still leaves a large rural population "
    "without convenient access. Cost, distance and liquidity remain barriers, and the growth of agent counts faster than accounts "
    "warrants monitoring of agent profitability. The policy priority is to convert growth into usage by improving rural liquidity, "
    "keeping fees predictable and using the interoperability infrastructure to connect new providers, not only to add more agents."))

story.append(P("4.5 South Africa", "h2"))
story.append(P(
    "South Africa is the outlier in the five-country set: high inclusion, a deep banking system and a much smaller agent footprint. "
    "FinScope South Africa 2022, cited by the South African Reserve Bank, found that 96 per cent of adults were formally included, up "
    "from 91 per cent in 2021, while 82 per cent had a bank account, up from 81 per cent (SARB 2024). The difference between the two "
    "figures is analytically important: about 14 per cent of adults use a non-bank formal channel or another form of inclusion, while "
    "only about 4 per cent are excluded. On an estimated adult base of 40 million, that implies roughly 1.6 million excluded adults and "
    "about 5.6 million adults without a bank account. Market commentary that cites roughly five million unbanked South Africans is "
    "therefore consistent with the banked/unbanked gap, not with the exclusion rate; the two measures answer different questions."))
story.append(P(
    "Agent supply is small relative to the other four countries. The IMF Financial Access Survey, as compiled by the Federal Reserve "
    "Bank of St. Louis, records 27,768 active mobile-banking agent outlets in 2024, up from 14,838 in 2021 and 15,434 in 2022 "
    "(IMF FAS 2024, via ALFRED). That is an average of about 69 outlets per 100,000 adults on a 40-million adult base, an author "
    "calculation, and it is two orders of magnitude below the density of agent-led markets. The reason is structural: South Africans "
    "can rely on bank branches, agency banking, digital banking and retailer interfaces. Mobile-money agents add convenience but are "
    "not the only route to cash or to a wallet."))
story.append(P(
    "The Reserve Bank's Digital Payments Roadmap describes a high-inclusion, low-agent system with persistent shallow usage. It notes "
    "that most township businesses are informal, unbanked and cash-based, with only 35 per cent of township enterprises formally "
    "registered in 2020, and that about 9.5 million South Africans earn income through the informal economy (SARB 2024; FinMark Trust 2024/2025). "
    "The Roadmap also describes a three-year Inclusive Payments Digitalisation Programme, funded by Switzerland's SECO, aimed at the "
    "informal sector (SARB 2024). The National Payment System Regulatory and Oversight Report 2024 emphasizes the Payments Ecosystem "
    "Modernisation programme, the end of the Vision 2025 strategy and the design of a successor framework (SARB 2025)."))
story.append(P(
    "The assessment is that South Africa's problem is not last-mile agent scarcity but the banked/unbanked divide and the quality of "
    "inclusion among the informal and low-income population. A policy that adds mobile-money agents to areas with high branch and "
    "agency-banking density would have low marginal returns. The higher-return interventions are formalization of informal enterprises, "
    "digital payments for cash-based incomes, affordable account and transaction costs, and use-case development for savings, credit "
    "and insurance. Agent networks still matter for cash-out and for rural areas, but they are a complement to, not the core of, "
    "the South African inclusion strategy."))
story.append(PageBreak())

# ---------------------------------------------------------------- 5. comparative
story.append(P("5. Comparative regulatory and density analysis", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "This section presents the report's original comparison. Table 1 aligns five countries on inclusion, exclusion, agent counts, "
    "density, model type and the binding constraint. The table is deliberately compact: it is a structured comparison of published "
    "figures and author calculations, not a harmonised statistical dataset. The notes state the year and the definition used for each "
    "column."))

story.append(CAP("Table 1. Five-country comparison of agent networks, inclusion and the binding constraint"))
rows = [
    [Paragraph("Country", S["cellb"]), Paragraph("Formal inclusion (year)", S["cellb"]), Paragraph("Excluded adults, millions (est.)", S["cellb"]),
     Paragraph("Active / registered agents (year)", S["cellb"]), Paragraph("Agents per 100 excluded (est.)", S["cellb"]),
     Paragraph("Model and binding constraint", S["cellb"])],
    [P("Kenya"), P("84.8% (2024)"), P("3.3"), P("310,000 (2022)"), P("9.5"),
     P("Telco-led. Identity and connectivity barriers; use depth, not new accounts.")],
    [P("Nigeria"), P("64.4% (2023)"), P("34.6"), P("1,952,242 (2024, all agent-banking agents; upper bound)"), P("5.6"),
     P("Bank-led with telco and fintech competition. Density without proportional mobile-money use.")],
    [P("Ghana"), P("68.2% (2021)"), P("6.2"), P("505,122 active / 699,592 registered (2022)"), P("8.1 active / 11.3 registered"),
     P("Telco-led. Depth: savings, credit and usage quality.")],
    [P("Tanzania"), P("76.0% (2023)"), P("12.0"), P("1.24 million (2023)"), P("10.3"),
     P("Telco-led with interoperability. Cost, distance and rural liquidity.")],
    [P("South Africa"), P("96.0% included; 82% banked (2022)"), P("1.6"), P("27,768 mobile-banking agent outlets (2024)"), P("1.7"),
     P("Bank/fintech-led. Banked/unbanked divide, not last-mile scarcity.")],
]
t1 = Table(rows, colWidths=[2.05 * cm, 2.55 * cm, 2.15 * cm, 3.35 * cm, 2.45 * cm, 6.9 * cm], repeatRows=1)
t1.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), GREEN),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(t1)
story.append(P(
    "Notes: inclusion is formal account access unless stated. Nigeria's 64.4% is banked plus other formal, excluding informal only; "
    "its excluded share is 26.0%. Ghana uses FinScope 2021; its 2023 supply-side report shows multi-account inflation. Tanzania uses "
    "FinScope 2023. South Africa uses FinScope 2022 as cited by the SARB; excluded is an author estimate of 4%. Adult bases are "
    "author estimates: 33m (Kenya, 16+), 133m (Nigeria, 15+), 19.5m (Ghana, 15+), 50m (Tanzania, 16+) and 40m (South Africa, 16+). "
    "Agent counts are not all mobile-money agents; Nigeria's figure is an upper bound. Density is an author calculation, not a published "
    "statistic.", "small"))

story.append(P("5.1 The density gradient", "h2"))
story.append(P(
    "Table 1 shows a clear inverse relationship between inclusion and agent density per excluded adult. South Africa, the most inclusive "
    "market, has the lowest density: 1.7 agent outlets per 100 excluded adults. Kenya and Tanzania sit in the middle at 9.5 and 10.3. "
    "Ghana is higher on a registered-agent basis (11.3) but lower on an active basis (8.1). Nigeria is the outlier: despite having the "
    "largest absolute agent network, it has the lowest density at 5.6 per 100 excluded adults, because its excluded population is "
    "enormous and because many of its agents are bank or POS agents rather than mobile-money agents."))
story.append(P(
    "The gradient supports three claims. First, agent density is not a leading indicator of inclusion: South Africa demonstrates that "
    "high inclusion can coexist with low agent density. Second, in high-exclusion markets, the absolute number of agents matters less "
    "than the ratio to the excluded population; a million agents can still be sparse. Third, the comparison is sensitive to what counts "
    "as an agent. If only mobile-money agents are counted, Nigeria's density would be lower, not higher; if registered agents are used "
    "instead of active agents, Ghana's density rises and Kenya's and Tanzania's densities are roughly unchanged."))
story.append(P(
    "The gradient does not establish causation. It is consistent with the view that agent networks expand where exclusion and cash "
    "use are high, and that mature markets substitute other channels. It is also consistent with selection: agents may locate where "
    "transaction volume supports them, which correlates with inclusion. The policy implication is not to chase a density target but to "
    "diagnose whether low density reflects absent demand, absent supply, high costs or liquidity failures."))

story.append(P("5.2 Regulatory models and fee structures", "h2"))
story.append(P(
    "The five countries occupy a spectrum from principle-based regulation to detailed fee schedules. Kenya relies on Pricing Principles, "
    "transparency, interoperability and gradual tariff reform (CBK 2022). Nigeria combines a detailed agent-banking framework with a "
    "charge guide that specifies on-us and not-on-us fees, including a 0.5 per cent on-us cash-out surcharge and no on-us cash-in charge "
    "(CBN 2023, 2026a). Ghana regulates mobile-money operators and wallet limits, with fees set by operators and disclosed "
    "(BoG 2022). Tanzania has built interoperability and e-KYC infrastructure and relies on supervisory oversight and consumer protection "
    "(BOT 2025). South Africa regulates banks and payment providers through the twin-peaks framework and the National Payment System Act, "
    "with the SARB overseeing conduct and interoperability (SARB 2024, 2025)."))
story.append(P(
    "The fee structures differ in ways that matter for small transactions. Nigeria's on-us cash-in is free and its on-us cash-out costs "
    "0.5 per cent, which makes low-value deposits cheap and withdrawals modest; not-on-us agents add a principal surcharge, so the "
    "effective price depends on the agent's incentives. Kenya's principle-based approach leaves more discretion but imposes disclosure "
    "and fairness obligations. Ghana's operator-set fees are transparent in principle but vary by product and channel. Tanzania's "
    "interoperability reduces the cost of switching but does not by itself cap fees. South Africa's bank fees are generally higher for "
    "small transactions, which is one reason cash remains prevalent in low-income and informal segments."))
story.append(P(
    "A regulator's fee choice is also a supply-side choice. A cap that is too low can make rural agents unviable; a cap that is too high "
    "can deter small transactions. The evidence from the agent-sustainability literature suggests that liquidity and commission levels, "
    "not the headline cap alone, determine whether agents stay open. The best-designed regimes therefore combine a transparent fee "
    "schedule with liquidity support, super-agent networks and a prohibition on hidden charges, rather than relying on a single price rule."))

story.append(P("5.3 Telco-led, bank-led and fintech-led models", "h2"))
story.append(P(
    "Telco-led models, represented by Kenya and Tanzania, build on mobile coverage, customer identity and a large dealer network. They "
    "achieve rapid scale and high usage, but they can create platform lock-in and may face regulatory pressure on interoperability and "
    "pricing. Bank-led models, represented by Nigeria and South Africa, draw on existing branches, compliance systems and credit "
    "underwriting. They are strong in depth and weak in last-mile reach unless they invest in agents. Fintech-led models use a digital "
    "interface and a partner licence; they can be cheap and flexible but depend on partner liquidity and regulatory trust."))
story.append(P(
    "The comparison suggests a hybrid logic. Telcos are efficient at acquisition and cash-in/cash-out; banks are efficient at credit, "
    "compliance and large-ticket payments; fintechs are efficient at user experience and data. The strongest inclusion outcomes in the "
    "five cases come from ecosystems that combine at least two of these capabilities. Kenya's telco-led network has been complemented by "
    "banks and fintechs; Tanzania's telcos are increasingly interoperable with banks and other providers; Nigeria's PSB model deliberately "
    "blends bank and non-bank balance sheets; South Africa's banks and fintechs compete on digital interfaces. A pure telco or pure bank "
    "model is unlikely to sustain both reach and depth."))

story.append(P("5.4 Gender and agent ownership", "h2"))
story.append(P(
    "Gender gaps appear at three points: account ownership, agent ownership and transaction behaviour. At the account level, the Global "
    "Findex 2025 finds a 12 percentage-point gap in Sub-Saharan Africa, with 52 per cent of women and 64 per cent of men holding an "
    "account; Nigeria's gap is 22 points (World Bank 2025). The gap is not explained by mobile money alone: in several economies, "
    "mobile money accounts for women at a similar or higher rate than bank accounts, but the overall gap persists because women are "
    "more likely to be poorer, less likely to own a phone and more likely to be in informal employment."))
story.append(P(
    "At the agent level, the World Bank/IFC study of a Congolese microfinance institution found that women were 39 per cent of customers "
    "but only 23 per cent of agents, and that female customers were 7.5 percentage points more likely to transact with a female agent; "
    "the odds ratio was 1.518 (World Bank/IFC 2024). A separate Helix Institute survey of eight markets finds that women are better "
    "represented as agents in Kenya, Uganda, Tanzania, Zambia and Senegal than in some other markets, but a much lower share of women "
    "own the mobile-money business (MicroSave/Helix 2016). The distinction between being an agent and owning the business matters: "
    "women may work as agents while remaining dependent on a male owner or a male guarantor."))
story.append(P(
    "Tanzania offers a counterpoint: the 2024 report notes that 61.9 per cent of digital loan accounts were owned by women, even as "
    "the agent network remained male-dominated in the survey evidence. This suggests that digital credit distribution can reach women "
    "through channels other than physical agent ownership, but it does not by itself establish that women have equal bargaining power "
    "or repayment capacity. Gender policy should therefore target ownership, collateral, ID, phone access and training, not only "
    "the number of women visible at an agent desk."))

story.append(P("5.5 Sensitivity and interpretation", "h2"))
story.append(P(
    "Three sensitivity checks qualify the density comparison. First, using active rather than registered agents lowers density: "
    "Ghana's 11.3 falls to 8.1, and any network with a high registration-to-activity ratio will show a similar effect. Second, varying "
    "the adult base by plus or minus 10 per cent changes each density ratio by about plus or minus 10 per cent, which is large enough "
    "to change the ranking of closely spaced countries but not the overall gradient. Third, Nigeria's agent count is an upper bound "
    "because it includes all agent-banking agents; a mobile-money-only count would be lower and the density ratio would fall further. "
    "The direction of the findings is therefore robust, but the precise ordering among Kenya, Ghana and Tanzania is not."))
story.append(P(
    "A further limitation is that agent density is measured at the national level, while exclusion is also national. Both hide local "
    "variation. A country can have a high national density and a remote district with no agent, or a low national density and a "
    "dense urban cluster. The five-country comparison is a screening tool, not a targeting tool. The next step for a researcher or "
    "policymaker would be to disaggregate agent counts and exclusion rates to district or grid level, and to add travel-time and "
    "liquidity measures. Without that, the evidence can support broad conclusions about density and model choice, but not precise "
    "intervention priorities."))
story.append(callout(
    "What the comparison shows",
    "Agent density is high where exclusion is high, but the ratio is still low: fewer than 12 agents per 100 excluded adults in every "
    "high-exclusion market, and 1.7 in South Africa. Density is a necessary but insufficient condition for inclusion. The binding "
    "constraints are liquidity, cost, identity, gender and the agent's business model, not the raw number of agents.",
    bg=colors.HexColor("#eef4ee"),
))
story.append(PageBreak())

story.append(P("5.6 Regulatory and density matrix", "h2"))
story.append(P(
    "Table 2 separates the regulatory regime from the density result. Density is a supply measure; regulation shapes what an agent may "
    "charge, how it is licensed and whether customers can switch. A high density under restrictive pricing or a low density under "
    "friendly rules can produce the same access outcome for different reasons."))
t2 = [
    [Paragraph("Country", S["cellb"]), Paragraph("Licensing and oversight", S["cellb"]), Paragraph("Key fee or interoperability rule", S["cellb"]),
     Paragraph("Agents per 100 excluded (est.)", S["cellb"])],
    [P("Kenya"), P("CBK agent and payment-service-provider licensing; National Payments Strategy 2022-2025."),
     P("Free transfers up to US$9; interoperability from July 2022."), P("9.5")],
    [P("Nigeria"), P("CBN Regulatory Framework for Agent Banking (2023)."),
     P("On-us NGN100 per NGN20,000; 0.5% cap on not-on-us up to NGN10,000; no direct agent fees."), P("5.6")],
    [P("Ghana"), P("BoG agent registration and payment-system oversight; 699,592 registered / 505,122 active agents (2022)."),
     P("Issuer-set fees with disclosure requirements; 5,067,513,712 transactions and GH¢1,072,157m value (2022)."), P("8.1 active / 11.3 registered")],
    [P("Tanzania"), P("BOT National Payment System rules and agent licensing; 1,240,052 agents (2023)."),
     P("Connected-provider model and cross-provider interoperability; 51.72m active accounts (2023)."), P("10.3")],
    [P("South Africa"), P("SARB payment-system oversight; 27,768 registered mobile-money agent outlets (2024)."),
     P("Payment Service Provider regime; low agent penetration relative to account base."), P("1.7")],
]
story.append(Table(t2, colWidths=[2.2*cm, 5.4*cm, 6.6*cm, 3.0*cm], repeatRows=1))
story.append(CAP("Table 2. Comparative regulatory-and-density matrix (author table; density figures from Table 1 are estimates)"))

story.append(PageBreak())

# ---------------------------------------------------------------- 6. policy
story.append(P("6. Policy recommendations", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "The recommendations follow from the evidence and are designed to be feasible for regulators, central banks and development "
    "partners. They are ordered by the strength of the evidence and by the breadth of the market affected. Each recommendation states "
    "the action, the mechanism and the indicator that would show whether it is working."))

story.append(P("6.1 Regulators and central banks", "h2"))
story.append(P(
    "<b>1. Regulate active, well-capitalised agents, not registrations.</b> Reporting should require operators to distinguish registered, "
    "active and underperforming agents, and should publish agent-level health indicators where privacy allows. A registration target "
    "can inflate supply while service quality falls. The indicator is the active-agent share and the share of agents with no transactions "
    "in the last 90 days. This is the single most important measurement reform in high-exclusion markets."))
story.append(P(
    "<b>2. Make liquidity a supervised condition, not an afterthought.</b> Supervisors should require agents to maintain minimum float, "
    "report liquidity shortfalls and participate in a liquidity-backstop or super-agent network. The Congolese evidence shows that "
    "liquidity strengthens inclusion by 27 percentage points; a regulatory regime that ignores float is regulating a number rather "
    "than a service. The indicator is the share of agents who can meet demand during peak hours and the average replenishment time."))
story.append(P(
    "<b>3. Require transparent, all-in pricing and prohibit hidden surcharges.</b> Fee rules should disclose the total customer cost, "
    "including agent surcharges, and should distinguish on-us from not-on-us transactions. Nigeria's on-us/not-on-us distinction is a "
    "good template: it makes the base fee comparable across agents while preserving competition. The indicator is the share of customers "
    "who understand the total cost before transacting and the incidence of complaints about hidden charges."))
story.append(P(
    "<b>4. Use interoperability and e-KYC to lower switching costs.</b> Interoperability is most valuable where wallets are numerous and "
    "small. Tanzania's connected-provider model and Kenya's 2022 interoperability achievement show that switching can be made routine. "
    "The indicator is the share of transactions that cross providers and the cost of a peer-to-peer transfer across providers."))
story.append(P(
    "<b>5. Target gender policy at ownership and assets, not just representation.</b> Agents should be required to report the gender "
    "composition of ownership and management, not only staff. ID, phone, collateral and training should be bundled into women-agent "
    "programs. The indicator is the share of women agent-owners and the gender gap in account ownership, disaggregated by product."))

story.append(P("6.2 Operators and industry", "h2"))
story.append(P(
    "<b>6. Diversify agent revenue beyond CICO commissions.</b> Agents should be able to earn from bill payment, merchant acquiring, "
    "airtime, credit intermediation and data services. Diversification reduces dependence on a single commission rate and makes rural "
    "agents more resilient. The indicator is the share of agent revenue from non-CICO sources and the survival rate of rural agents."))
story.append(P(
    "<b>7. Build working-capital and float products.</b> Operators and super-agents should offer short-term float loans, inventory "
    "finance and digital working capital, with transparent pricing. The Kenya evidence shows rural agents rely on agent-to-agent loans "
    "and digital credit apps when formal replenishment is unavailable; a formal product would reduce cost and risk. The indicator is "
    "the cost and time of float replenishment and the default rate on agent working capital."))
story.append(P(
    "<b>8. Use data to target the last mile.</b> Operators should share anonymised transaction and agent-location data with regulators "
    "and researchers to identify underserved areas and monitor agent performance. Data sharing should be governed by privacy rules and "
    "should not be used for discriminatory pricing. The indicator is the coverage of the lowest-income districts and the disparity in "
    "agent service quality across income groups."))

story.append(P("6.3 Development partners and governments", "h2"))
story.append(P(
    "<b>9. Fund the barriers that agents cannot fix.</b> Identity, connectivity, electricity and financial literacy are complements to "
    "agent networks. In Kenya, lack of a phone and ID were the leading barriers for excluded adults. Grants or subsidized tariffs for "
    "digital ID and connectivity in rural areas can raise the return on agent investment. The indicator is the exclusion rate among "
    "rural youth and the share of adults with both an ID and a handset."))
story.append(P(
    "<b>10. Formalise informal enterprise and deepen usage.</b> In South Africa, the challenge is the banked/unbanked divide and informal "
    "enterprise. Digitizing cash-based incomes, supporting enterprise registration and developing savings, credit and insurance use cases "
    "will do more than adding agents in already-served areas. The indicator is the share of informal enterprises with a formal account "
    "and the rate of active, non-dormant accounts."))
story.append(PageBreak())

# ---------------------------------------------------------------- 7. business model
story.append(P("7. Business-model recommendations", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "Agent sustainability is a business-model problem as much as a regulatory one. An agent who earns too little cannot hold float, "
    "cannot invest in training and cannot stay open. The following recommendations are for mobile-money operators, banks, super-agents "
    "and retailer networks that design or supervise agent economics."))
story.append(P(
    "<b>Price the service, not just the transaction.</b> Operators should test tiered commissions that reflect transaction size, channel "
    "and agent location, with a floor that covers cash handling and a premium for remote or high-volume agents. A flat commission that "
    "works in a dense urban market may not cover the cost of serving a rural customer. The test is agent profitability by segment, not "
    "average commission revenue."))
story.append(P(
    "<b>Make float a shared infrastructure.</b> Super-agents, banks and liquidity providers should offer shared float pools, intraday "
    "replenishment and guaranteed backstopping during peak periods. The Kenya evidence shows rural agents wait 42 minutes on average "
    "to replenish, compared with 26 minutes in urban areas; reducing that gap is a direct service improvement. Shared float is likely "
    "to be more cost-effective than individual agency credit because it avoids duplicating liquidity in every small shop."))
story.append(P(
    "<b>Select agents for capability, not just coverage.</b> Agent selection should assess customer trust, literacy, hours of operation, "
    "digital skills and willingness to serve women and other underserved groups, alongside location. Coverage metrics can encourage "
    "high-volume agents to prioritize profitable customers. The test is service quality and inclusion outcomes by agent, not transactions "
    "per agent alone."))
story.append(P(
    "<b>Give agents digital tools for working capital and customer relationships.</b> Simple dashboards, inventory tracking, customer "
    "credit histories and mobile training can help agents manage float and grow ancillary revenue. Tools should work on basic phones "
    "and offline, because the last mile is often feature-phone. The indicator is agent adoption and the share of agents using digital "
    "replenishment."))
story.append(PageBreak())

# ---------------------------------------------------------------- 8. limitations
story.append(P("8. Limitations and research agenda", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "This report has five main limitations. First, the evidence is a synthesis of secondary sources with different definitions and years; "
    "it is not a harmonised micro-data analysis. Second, agent counts are administrative or survey estimates and vary in what they "
    "include. Third, inclusion measures are largely cross-sectional and self-reported, so they cannot establish causation or capture "
    "usage quality. Fourth, the comparative table uses author calculations that depend on estimated adult bases and on upper-bound "
    "agent counts in Nigeria. Fifth, the literature is dominated by observational studies, and publication bias may favour positive "
    "findings."))
story.append(P(
    "The research agenda has five priorities. The first is district-level measurement: linking agent counts, exclusion rates, travel "
    "times and liquidity data to map the true last mile. The second is causal evidence on liquidity: randomized or quasi-experimental "
    "tests of float support, fee changes and agent-ownership programs. The third is agent business-model research: what commission "
    "structures, revenue diversification and super-agent arrangements keep rural agents open without cross-subsidising bad agents. "
    "The fourth is gender and ownership: distinguishing women agents from women owners, and measuring bargaining power, not just "
    "representation. The fifth is usage quality: moving from account counts to active, frequent, affordable and trusted use, with "
    "measures that capture cost per transaction and time to service."))
story.append(PageBreak())

# ---------------------------------------------------------------- 9. conclusion
story.append(P("9. Conclusion", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "Mobile-money agent networks have done something remarkable in sub-Saharan Africa: they have brought basic financial services to "
    "people who would never have a bank branch nearby. They have also created a fragile last mile, dependent on commissions, float and "
    "regulatory tolerance. The five-country comparison shows that the network is not uniformly dense, not equally productive and not "
    "equally inclusive. South Africa shows that high inclusion can exist with low agent density; Nigeria shows that a large agent "
    "network can coexist with low mobile-money use and high exclusion; Ghana and Tanzania show that mobile money can become the main "
    "account, but only if depth and liquidity keep pace."))
story.append(P(
    "The policy lesson is to stop treating agent counts as the goal. The goal is usable access: a nearby agent with enough cash and "
    "e-money, a fee the customer can see and afford, an identity and phone that work, and a business model that keeps the agent open. "
    "That requires a mix of liquidity support, transparent pricing, interoperability, gender-conscious ownership rules and district-level "
    "evidence. It also requires patience: the marginal gains in inclusion are coming from usage depth and the remaining excluded "
    "populations, not from another round of registration targets."))
story.append(PageBreak())

# ---------------------------------------------------------------- 10. sources
story.append(P("10. Sources", "h1"))
story.append(rule(thickness=1.2, space=0))
story.append(Spacer(1, 0.2 * cm))
story.append(P(
    "The report uses 24 named public sources. Eleven are primary-policy or central-bank documents. All URLs were accessed in December 2026. "
    "Where a source is a survey reported by a different institution, the reporting institution is cited."))
sources = [
    "<b>1.</b> Bank of Ghana (2022). <i>Annual Report 2022</i>. Accra: Bank of Ghana.",
    "<b>2.</b> Bank of Ghana (2023). <i>Payment Systems Oversight Annual Report 2022</i>. Accra: Bank of Ghana.",
    "<b>3.</b> Bank of Tanzania (2023). <i>National Payment System Annual Report 2023</i>. Dodoma: Bank of Tanzania.",
    "<b>4.</b> Bank of Tanzania (2023-2025). <i>Annual Financial Inclusion Reports 2023, 2024 and 2025</i>. Dodoma: Bank of Tanzania.",
    "<b>5.</b> Central Bank of Kenya (2022). <i>National Payments Strategy 2022-2025</i>. Nairobi: Central Bank of Kenya.",
    "<b>6.</b> Central Bank of Kenya (2024). <i>2024 FinAccess Household Survey Report</i>. Nairobi: Central Bank of Kenya, Kenya National Bureau of Statistics and FSD Kenya.",
    "<b>7.</b> Central Bank of Nigeria (2023). <i>Regulatory Framework for Agent Banking in Nigeria</i>. Abuja: Central Bank of Nigeria.",
    "<b>8.</b> Central Bank of Nigeria (2024). <i>Financial Stability Reports, June and December 2024</i>. Abuja: Central Bank of Nigeria.",
    "<b>9.</b> Central Bank of Nigeria (2026). <i>The Guide to Charges by Banks and Other Financial Institutions in Nigeria</i>. Abuja: Central Bank of Nigeria.",
    "<b>10.</b> EFInA (2023). <i>Access to Financial Services in Nigeria 2023</i>. Abuja: Enhancing Financial Innovation and Access.",
    "<b>11.</b> FinDev Gateway (2025). <i>Regulatory Exemplars Country Report: Ghana</i>. London: Financial Inclusion Landscape / FinDev Gateway.",
    "<b>12.</b> FinMark Trust (2024/2025). <i>FinScope South Africa 2022 and subsequent consumer surveys</i>. Cape Town: FinMark Trust.",
    "<b>13.</b> GSMA (2022). <i>Mobile Money Agents: Sustainability in a Digital Era</i>. London: GSMA and MicroSave Consulting.",
    "<b>14.</b> GSMA (2025). <i>The State of the Industry Report on Mobile Money 2025</i>, including the Sub-Saharan Africa regional cut. London: GSMA.",
    "<b>15.</b> IMF (2024). <i>Financial Access Survey: South Africa</i>, data via ALFRED, Federal Reserve Bank of St. Louis. Washington, DC: International Monetary Fund.",
    "<b>16.</b> Ministry of Finance, Planning and Economic Development (2023). <i>2023 Financial Inclusion Report</i>. Accra: Government of Ghana.",
    "<b>17.</b> MicroSave and the Helix Institute (2016). <i>Building a Business Case for Women Agents</i>. London: MicroSave.",
    "<b>18.</b> Bongomin, O. C., et al. (2023). Agent liquidity: A catalyst for mobile money banking among the unbanked poor population in rural sub-Saharan Africa. <i>Cogent Economics &amp; Finance</i>, 11(1), 2203435.",
    "<b>19.</b> Grzybowski, L., Lindlacher, V., &amp; Mothobi, O. (2023). Mobile money and financial inclusion in Sub-Saharan Africa. <i>Information Economics and Policy</i>, 65, 101064.",
    "<b>20.</b> Beyene, A. F., Alemu, Z. K., Semagn, G. A., &amp; W/semayat, T. B. (2026). Impact of mobile money services on digital financial inclusion in East and Sub-Saharan Africa: A systematic review and meta-analysis. <i>Journal of Business Insight</i>, 1(2), 1-30.",
    "<b>21.</b> World Bank (2025). <i>The Global Findex Database 2025: Connectivity and Financial Inclusion</i>. Washington, DC: World Bank.",
    "<b>22.</b> World Bank and IFC (2024). <i>Gender-Diverse Agent Networks Foster Channel Activity and Financial Inclusion for Women</i>. Washington, DC: World Bank.",
    "<b>23.</b> South African Reserve Bank (2024). <i>Digital Payments Roadmap: Towards Inclusive, Accessible, Effective and Sustainable Digital Payments in South Africa</i>. Pretoria: SARB.",
    "<b>24.</b> South African Reserve Bank (2025). <i>National Payment System Regulatory and Oversight Report 2024</i>. Pretoria: SARB.",
]
for s in sources:
    story.append(P(s, "body"))
story.append(Spacer(1, 0.3 * cm))


# ---------------------------------------------------------------- build
if __name__ == "__main__":
    doc = make_doc()
    doc.build(story, canvasmaker=DocCanvas)
    print("built", OUT)
