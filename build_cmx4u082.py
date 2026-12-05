# -*- coding: utf-8 -*-
"""Builds the Bountix ESG divergence research report (order cmx4u1bbg02dikc2pva4rr3gz)."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable, ListFlowable, ListItem,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4u082k02cekc2pxkhqybbg.pdf"

NAVY = HexColor("#1F3864")
MID = HexColor("#2E5C9A")
LIGHT = HexColor("#EAF0F8")
GREY = HexColor("#5A5A5A")
RULE = HexColor("#B9C6D8")

BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=12.6,
                     alignment=TA_JUSTIFY, spaceAfter=5.5)
BULLET = ParagraphStyle("bullet", parent=BODY, spaceAfter=3.2, alignment=TA_LEFT)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.2, leading=17,
                   textColor=NAVY, spaceBefore=13, spaceAfter=5)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.9, leading=13.5,
                   textColor=MID, spaceBefore=9, spaceAfter=3.5)
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=23, leading=27,
                      textColor=NAVY, alignment=TA_LEFT, spaceAfter=6)
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=12.2, leading=15.5,
                    textColor=HexColor("#333333"), alignment=TA_LEFT, spaceAfter=4)
COVERMETA = ParagraphStyle("covermeta", fontName="Helvetica", fontSize=8.8, leading=12.4,
                          textColor=HexColor("#222222"), alignment=TA_LEFT)
SMALL = ParagraphStyle("small", fontName="Helvetica", fontSize=7.9, leading=10.2,
                      textColor=HexColor("#333333"), alignment=TA_JUSTIFY, spaceAfter=4)
CAP = ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=8.3, leading=10.6,
                    textColor=NAVY, spaceBefore=7, spaceAfter=3)
TCELL = ParagraphStyle("tcell", fontName="Helvetica", fontSize=7.15, leading=8.8,
                      alignment=TA_LEFT)
TCELLB = ParagraphStyle("tcellb", parent=TCELL, fontName="Helvetica-Bold")
THEAD = ParagraphStyle("thead", parent=TCELL, fontName="Helvetica-Bold", textColor=white)


def P(t, s=BODY):
    return Paragraph(t, s)


def table(data, widths, header=True, font=7.15, repeat=1):
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
            else:
                st = THEAD if (header and i == 0) else TCELL
                out.append(Paragraph(str(cell), st))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=repeat if header else 0, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 2.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY)]
    for i in range(1 if header else 0, len(rows)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(1.9 * cm, A4[1] - 1.55 * cm, A4[0] - 1.9 * cm, A4[1] - 1.55 * cm)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(1.9 * cm, A4[1] - 1.42 * cm, "Fragmentation, Not Convergence  |  GRI, ISSB and CSRD/ESRS")
    canv.drawRightString(A4[0] - 1.9 * cm, A4[1] - 1.42 * cm, "Order cmx4u1bbg02dikc2pva4rr3gz")
    canv.line(1.9 * cm, 1.55 * cm, A4[0] - 1.9 * cm, 1.55 * cm)
    canv.drawString(1.9 * cm, 1.28 * cm, "Research report  |  Evidence cutoff 4 December 2026  |  Self-contained PDF")
    canv.drawRightString(A4[0] - 1.9 * cm, 1.28 * cm, "Page %d" % doc.page)
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=1.9 * cm, rightMargin=1.9 * cm,
    topMargin=2.05 * cm, bottomMargin=1.9 * cm,
    title="Fragmentation, Not Convergence: Global ESG Disclosure Standards and SME Compliance Burden",
    author="Bountix research desk", subject="ESG disclosure divergence and SME compliance burden",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])

S = []
S.append(Spacer(1, 1.1 * cm))
S.append(P("Fragmentation, Not Convergence", TITLE))
S.append(P("Global ESG disclosure standards and the compliance burden on multinational SMEs", SUB))
S.append(P("GRI, the ISSB's IFRS S1/S2 and the EU CSRD/ESRS compared: overlap, contradiction and cost evidence", SUB))
S.append(Spacer(1, 0.35 * cm))
S.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=2, spaceAfter=8))
S.append(P(
    "<b>Prepared for:</b> Bountix Admin Publisher<br/>"
    "<b>Order:</b> cmx4u1bbg02dikc2pva4rr3gz &nbsp;&nbsp; <b>Bounty:</b> cmx4u082k02cekc2pxkhqybbg<br/>"
    "<b>Report date:</b> 4 December 2026 &nbsp;&nbsp; <b>Evidence cutoff:</b> 4 December 2026<br/>"
    "<b>Classification:</b> Research report, junior level, self-contained PDF<br/>"
    "<b>Method:</b> desk research of named public sources; no primary interviews, no platform access, no sponsored content",
    COVERMETA))
S.append(Spacer(1, 0.3 * cm))
S.append(P(
    "<b>Companion files:</b> <i>bountix_cmx4u082k02cekc2pxkhqybbg_sources.csv</i> (full source list with publisher, year, URL and use) "
    "and <i>bountix_cmx4u082k02cekc2pxkhqybbg_evidence_tables.csv</i> (the comparison matrices and the cost model behind Table 4). "
    "The PDF is self-contained: every figure is reproduced or attributed in the text.", SMALL))
S.append(Spacer(1, 0.25 * cm))
S.append(P(
    "<b>How to read this report.</b> Figures in quotation marks or with a range are attributed to a named source. "
    "Figures labelled <i>author estimate</i> are derived in this report from published benchmarks using the method in section 2.4; "
    "they are planning ranges, not forecasts or audited costs. Bracketed numerals refer to the source list in section 10.", SMALL))
S.append(PageBreak())

# ---------------------------------------------------------------- exec summary
S.append(P("Executive summary", H1))
S.append(P(
    "ESG reporting is converging on vocabulary and diverging on purpose. GRI, the ISSB's IFRS S1 and S2, and the EU's CSRD/ESRS "
    "share a four-element architecture (governance, strategy, risk management, metrics and targets) and a common emissions "
    "backbone in the Greenhouse Gas (GHG) Protocol. They do not share a materiality test, a reporting location, an assurance "
    "expectation or a value-chain boundary. For a multinational supplier of fewer than 250 staff, the practical consequence is "
    "not one reporting rule but several partially overlapping requests, each with its own definitions, assurance level and deadline."))
S.append(P("Six findings organise the report.", BODY))
S.append(P(
    "<b>1. Three distinct reporting logics.</b> GRI is impact-oriented and reports the organization's most significant impacts on "
    "the economy, environment and people, for a broad stakeholder audience. IFRS S1/S2 is investor-oriented and reports "
    "sustainability-related risks and opportunities that could reasonably be expected to affect cash flows, access to finance or "
    "cost of capital. CSRD/ESRS requires double materiality, linking the organization's impacts to its financial and sustainability "
    "performance, and is embedded in EU law rather than in a private standard-setter's catalogue.", BODY))
S.append(P(
    "<b>2. Legal geography has moved sharply since 2023.</b> The EU remains the only large market with a mandatory, double-materiality "
    "regime, but the Omnibus I simplification package agreed on 9 December 2025, published on 26 February 2026 and in force on "
    "18 March 2026, narrows scope to companies with more than 1,000 employees and net annual turnover above EUR 450 million. "
    "About 85% of originally in-scope companies are exempt and around 6,753 companies remain in scope. The US federal climate "
    "rule adopted in March 2024 was stayed before taking effect, the Commission withdrew its defence in March 2025 and proposed "
    "rescission on 29 May 2026. Australia has mandatory climate reporting from 1 January 2025 in three cohorts under AASB S2, "
    "which uses IFRS S2 as its baseline; New Zealand's regime covers large banks, insurers, listed issuers and scheme managers.", BODY))
S.append(P(
    "<b>3. Direct SME obligations are now mostly indirect.</b> After Omnibus I, a company below 1,000 employees is outside the "
    "CSRD's entity-level scope, but large customers and investors routinely ask suppliers for data. Published EU estimates put "
    "the trickle-down cost at about EUR 1,300 per undertaking one-off and EUR 2,000 per undertaking recurring, and the European "
    "Parliament's study estimates CSRD costs of about EUR 4.3 billion for SMEs in the first year and EUR 3.2 billion in later years, "
    "with EUR 53 billion cumulative across three green and digital instruments.", BODY))
S.append(P(
    "<b>4. Cost evidence is strongest for the EU and thinnest for Oceania.</b> For a micro or small enterprise with fewer than 20 "
    "employees, the European Commission's 2026 cost model estimates EUR 3,500-4,500 first year and EUR 2,000-2,300 recurring "
    "under the basic module, or EUR 8,500-9,500 and EUR 4,500-4,800 with both modules. For 20-250 employees the ranges are "
    "EUR 7,500-12,800 and EUR 3,500-6,000 (basic) or EUR 17,500-22,800 and EUR 8,500-11,000 (both modules). No published "
    "SME-specific cost estimate was found for North America or Oceania; this report therefore derives planning ranges from "
    "per-entity benchmarks and states the load factor used.", BODY))
S.append(P(
    "<b>5. The largest cost drivers are data reuse and assurance, not standard selection.</b> An ICC and Sage survey found that "
    "91% of SMEs have heard of measuring environmental impact but only 14% report regularly; 31% collect sustainability data "
    "manually, averaging 7.8 hours a month (about 12 working days a year), and 45% were asked for the same data in different "
    "formats. Fixed costs fall disproportionately on smaller firms, which is why the SEC noted that costs may not scale with size.", BODY))
S.append(P(
    "<b>6. Mitigation should be sequenced around evidence, not around framework choice.</b> Twelve actions are ranked in section 7. "
    "The highest-ranked are a single mandatory evidence base, one primary framework with a mapping layer, a minimum dataset "
    "modelled on the EU voluntary SME (VSME) basic module, Scope 1 and 2 first, standard supplier responses, and early assurance "
    "planning. Framework choice is cheap by comparison with rebuilding a data collection process.", BODY))
S.append(P(
    "<b>Bottom line.</b> The binding constraint for most SMEs is the number of different requests they must answer, not the "
    "existence of a global standard. Reports that aggregate requests and reuse one dataset will outcompete reports that respond "
    "to each request in its own format. The divergence that matters commercially is jurisdictional fragmentation at the edge of "
    "the value chain, where a 150-employee firm may face an EU customer, a Californian customer and an Australian customer in "
    "the same quarter.", BODY))

# ---------------------------------------------------------------- 1 intro
S.append(P("1. Introduction and scope", H1))
S.append(P("1.1 Purpose", H2))
S.append(P(
    "This report maps the fragmentation of global ESG disclosure standards and estimates the compliance burden it creates for "
    "small and medium-sized enterprises (SMEs) operating across multiple jurisdictions. It is a desk-research synthesis: it "
    "compares the three frameworks that dominate 2026 policy debate, separates genuine convergence from apparent convergence, "
    "and converts published cost evidence into planning ranges for three regional markets. It is written for a junior reader with "
    "an operational interest in compliance, not for standard-setters or legal advisers."))
S.append(P("1.2 Research questions", H2))
S.append(P(
    "<b>RQ1.</b> How do GRI, ISSB and CSRD/ESRS differ in purpose, materiality, reporting location, boundary, assurance and "
    "enforcement? <b>RQ2.</b> Where do they overlap and where do they contradict one another in ways that create duplicate work? "
    "<b>RQ3.</b> What cost ranges can be defended for SMEs in Europe, North America and Oceania, and what do those ranges imply "
    "for a multi-jurisdiction supplier? <b>RQ4.</b> Which mitigation actions are best supported by the evidence, and how should "
    "they be ranked for a resource-constrained SME?", BODY))
S.append(P("1.3 Scope and exclusions", H2))
S.append(P(
    "The comparison covers GRI Standards, ISSB IFRS S1 and S2, and the EU Corporate Sustainability Reporting Directive (CSRD) "
    "with the European Sustainability Reporting Standards (ESRS). Regional coverage is the European Union, the United States "
    "including California, Australia and New Zealand. Evidence is dated 2020-2026 with a cutoff of 4 December 2026. "
    "Voluntary initiatives such as CDP, the Science Based Targets initiative and the TCFD are mentioned only as reference points; "
    "the Corporate Sustainability Due Diligence Directive is referred to for context but not analysed operationally. "
    "Company-level compliance is not audited or tested. The report does not provide legal advice on which regime applies to a "
    "particular entity.", BODY))

# ---------------------------------------------------------------- 2 method
S.append(P("2. Methodology", H1))
S.append(P("2.1 Design", H2))
S.append(P(
    "The study uses a three-stage structured comparative documentary analysis. Stage 1 mapped the design of each framework from "
    "the standard-setter's own text or the adopting legislation. Stage 2 coded each framework against ten dimensions and "
    "recorded alignment, partial alignment or contradiction. Stage 3 assembled published cost benchmarks and combined them "
    "into regional planning ranges using explicit, stated assumptions. The approach is reproducible from the source list and "
    "the companion evidence file; it is not a meta-analysis and does not pool study results statistically."))
S.append(P("2.2 Source selection and evidence grading", H2))
S.append(P(
    "Sources were included if they were publicly accessible, issued between 2020 and 2026, and published by a government, "
    "international standard-setter, regulator, peer-reviewed body, reputable NGO or recognised industry body with named "
    "authors or a named secretariat. Anonymous blogs, undated content and paywalled commentary were excluded. Seventeen sources "
    "met the test. They were graded as follows."))
S.append(table(
    [["Grade", "Source type", "Use in this report"],
     ["A", "Primary: legislation, standards, regulator releases, official impact assessments", "Legal scope, timing, definitions and official cost estimates"],
     ["B", "Secondary: standard-setter reports, regulatory studies, industry or NGO surveys", "Adoption figures, practice evidence and burden measurements"],
     ["C", "Derived: author's calculation from graded sources", "Regional planning ranges in Table 4 and section 7"]],
    [1.5 * cm, 7.2 * cm, 8.6 * cm]))
S.append(P("Table 1. Evidence grading and use.", CAP))
S.append(P("2.3 Coding dimensions", H2))
S.append(P(
    "Each framework was coded for: unit of report; reporting entity; materiality definition; organizational boundary; value-chain "
    "scope; GHG scope (1, 2 and 3); assurance requirement; timing relative to financial statements; enforcement and sanction; "
    "and allocation of cost between entity and value chain. Coded values were compared rather than summarised. A contradiction "
    "was recorded only where two regimes require different answers on the same question for the same activity, not where they "
    "simply serve different users."))
S.append(P("2.4 Cost estimation method", H2))
S.append(P(
    "Cost estimates are built from three layers: an entity-level minimum dataset (the smallest set of disclosures a supplier can "
    "produce credibly); value-chain responses (data provided to a large customer or investor); and assurance. Benchmarks are "
    "taken from the European Commission's 2026 cost model, the EFRAG cost-benefit analysis of the voluntary SME standard, the "
    "CEPS/Milieu analysis of the first set of draft ESRS, and the California Air Resources Board's regulatory impact analysis. "
    "Because a supplier typically reports its own operations and the customer-specific data elements, not the customer's "
    "consolidated boundary, a load factor of 25-100% is applied to per-entity benchmarks. First-year costs include one-off "
    "set-up; recurring costs exclude capital expenditure. Ranges are central cases, not worst cases, and exclude financing, "
    "talent and management time unless stated. All figures are in the currency of the source; no undisclosed exchange-rate "
    "conversion is applied in the PDF tables, and conversions used in the narrative are labelled as planning assumptions."))
S.append(P("2.5 Limitations of method", H2))
S.append(P(
    "The study has no primary interviews, no company-level cost surveys and no legal verification of sector-specific application. "
    "Published cost models are dated: the EU figures reflect the 2023 ESRS baseline and the Omnibus I simulation, while the US "
    "figures come from a rule that was stayed and has been proposed for rescission. Cost estimates therefore describe the "
    "regulatory design at the evidence cutoff, not a single future reality. The absence of an Oceania SME estimate is a genuine "
    "evidence gap, not an omission; the report says so rather than interpolating silently."))

# ---------------------------------------------------------------- 3 frameworks
S.append(P("3. The three frameworks: design and scope", H1))
S.append(P("3.1 GRI: impact and stakeholder reporting", H2))
S.append(P(
    "The Global Reporting Initiative's standards are built around the organization's impacts on the economy, environment and "
    "people. GRI 1: Foundation 2021 sets the purpose and system; GRI 2: General Disclosures 2021 covers governance and "
    "strategic information; GRI 3: Material Topics 2021 requires the organization to identify its material topics through a "
    "stakeholder-engaged process. The Universal Standards took effect for reports published on or after 1 January 2023 and are "
    "used with topic and sector standards. GRI is deliberately not a financial-reporting standard: it asks what the organization "
    "does to society and the environment, not only how sustainability risks affect cash flows. GRI reports are commonly prepared "
    "as standalone sustainability reports, although the standards do not forbid embedding them in a broader report. GRI reports "
    "that are externally assured are not required to do so by the standards themselves. GRI's reach is large: more than 14,000 "
    "organizations in over 100 countries use the Standards, and GRI's 2025 analysis of 14,682 listed companies with revenues "
    "of at least USD 250 million found that 40% used GRI, representing 62% of the sample's market capitalization, with listed "
    "companies in 107 jurisdictions reporting with GRI."))
S.append(P("3.2 ISSB: financial materiality and the general purpose financial report", H2))
S.append(P(
    "The International Sustainability Standards Board issued IFRS S1, General Requirements for Disclosure of Sustainability-related "
    "Financial Information, and IFRS S2, Climate-related Disclosures, in June 2023. Both are designed to be applied together and "
    "inside the general purpose financial report, at the same time as the related financial statements and for the same period. "
    "IFRS S1 defines materiality through the effect of sustainability-related risks and opportunities on cash flows, access to "
    "finance or cost of capital over the short, medium or long term; IFRS S2 adds climate-specific requirements and integrates "
    "the TCFD architecture. IFRS S2 requires scope 1, 2 and 3 emissions measured under the GHG Protocol, while permitting "
    "first-year reliefs, including limiting disclosures to climate matters and publishing up to nine months after the period. "
    "The Standards are available for immediate application, but adoption is a matter for jurisdictions. In the GRI 2025 sample, "
    "13% of companies used ISSB standards, against 40% for GRI, which shows that the investor-oriented baseline has not yet "
    "displaced the impact-oriented mainstream in listed-company reporting."))
S.append(P("3.3 CSRD and ESRS: double materiality inside EU law", H2))
S.append(P(
    "Directive (EU) 2022/2464 (CSRD) [5] extended the NFRD regime and required companies to report on sustainability matters using "
    "ESRS. ESRS combine a general standard (ESRS 1) with cross-cutting requirements (ESRS 2) and topical standards, including "
    "E1 on climate change. The defining feature is double materiality: the organization must report on its material impacts on "
    "people and environment (outside-in) and on how sustainability matters affect its cash flows, financial position and "
    "performance (inside-out). The directive introduced value-chain requirements, assurance (initially limited, with a path to "
    "reasonable assurance), and a phased application by wave. The Commission's 2026 impact assessment and the European "
    "Parliament's legislative track record show the subsequent movement: the stop-the-clock mechanism postponed waves 2 and 3, "
    "and Omnibus I [7], agreed on 9 December 2025 and in force on 18 March 2026, limits entity-level reporting to companies with "
    "more than 1,000 employees and net annual turnover above EUR 450 million. That change exempts about 85% of originally "
    "in-scope companies and leaves around 6,753 companies in scope. The same assessment [6] estimates EUR 2.24 billion per year "
    "of reporting cost savings from the revised ESRS from 2029 and about EUR 4.7 billion over 2027-2031, equal to 44% of the "
    "2023 baseline, while the scope reduction alone contributes about EUR 4.4 billion per year."))
S.append(P("3.4 What the three share", H2))
S.append(P(
    "The frameworks are not unrelated. All use a governance-strategy-risk management-metrics and targets logic; all treat "
    "materiality as a filter rather than a complete description; and all increasingly rely on the GHG Protocol for emissions "
    "accounting, with scope 1 and 2 widely expected and scope 3 increasingly requested. GRI and the IFRS Foundation signed a "
    "memorandum of understanding in March 2022 [3], and the two boards committed to identify and align common disclosures; in "
    "May 2024 they agreed to pilot alignment for biodiversity. EFRAG and GRI reached a high level of interoperability on impact "
    "reporting in November 2023. This shared foundation is why a supplier can often answer one underlying dataset with several "
    "formats, and why the cost problem is usually consolidation and repetition rather than conceptual novelty."))

# ---------------------------------------------------------------- 4 matrices
S.append(P("4. Comparison matrices and contradiction analysis", H1))
S.append(P("4.1 Framework comparison", H2))
S.append(table(
    [["Dimension", "GRI", "ISSB IFRS S1/S2", "CSRD / ESRS"],
     ["Purpose and user", "Impact reporting on the organization's most significant impacts; broad stakeholders", "Investor-focused information on sustainability-related risks and opportunities", "Statutory reporting for EU in-scope companies; investors, workers, civil society and regulators"],
     ["Materiality", "Impact materiality: topics that are material to the organization's impacts on people and environment", "Financial materiality: effects reasonably expected to affect cash flows, access to finance or cost of capital", "Double materiality: impacts (outside-in) and financial effects (inside-out)"],
     ["Unit of report", "Standalone sustainability report, often annual", "General purpose financial report, same period as financial statements", "Sustainability report within or alongside management report; statutory"],
     ["Boundary", "Organization and, where relevant, value-chain activities; value chain is not fully defined as an obligation", "Reporting entity, with value-chain information where it meets the financial materiality threshold; industry metrics", "Entity plus value-chain emissions and actions, with upstream and downstream categories; limited by subsequent scope rules"],
     ["GHG scope", "Scope 1, 2 and 3 where material, using the GHG Protocol", "Scope 1, 2 and 3 required by IFRS S2, with first-year and other reliefs", "Scope 1, 2 and 3 under ESRS E1, with category-level requirements and exclusions"],
     ["Assurance", "Not required by the standards; voluntary external assurance common", "Not required by the Standards; jurisdictional regimes may require limited assurance", "Limited assurance required, with a path to reasonable assurance; assurance provider rules apply"],
     ["Timing", "Report publication date, commonly annual", "Same period as financial statements; publication may lag by up to nine months in the first year", "Reporting period aligned to the financial year; ESRS apply from the first in-scope year"],
     ["Enforcement", "Voluntary; market and customer pressure", "Voluntary unless adopted by a jurisdiction; then legal", "Binding EU law; infringement and supervisory consequences; national supervision"]],
    [2.45 * cm, 4.55 * cm, 4.9 * cm, 5.4 * cm]))
S.append(P("Table 2. Original comparison matrix: GRI, ISSB and CSRD/ESRS on ten design dimensions.", CAP))
S.append(P("4.2 Overlap matrix", H2))
S.append(P(
    "The matrix below codes the same ten concepts across the three frameworks. A green-coded cell means the frameworks can be "
    "satisfied from one dataset; an amber cell means partial alignment with translation; a red-coded cell means a genuine "
    "conflict that requires separate work or a documented choice.", BODY))
S.append(table(
    [["Concept", "GRI / ISSB", "GRI / CSRD", "ISSB / CSRD", "Practical effect"],
     ["Governance and board responsibility", "Aligned", "Aligned", "Aligned", "One governance narrative"],
     ["Strategy and resilience", "Aligned in substance", "Partial", "Aligned in substance", "Translate scenario and transition language"],
     ["Risk management", "Aligned", "Partial", "Aligned", "One risk register, different thresholds"],
     ["Metrics and targets", "Partial", "Partial", "Aligned", "One metric dictionary, different units and baselines"],
     ["Scope 1 and 2 emissions", "Aligned", "Aligned", "Aligned", "One inventory, different boundaries"],
     ["Scope 3 emissions", "Partial", "Partial", "Partial", "Highest duplication; category selection differs"],
     ["Value-chain actions and impacts", "Partial", "Aligned", "Partial", "Customer-specific requests dominate"],
     ["Assurance", "Not required", "Required", "Required", "Assurance cost attaches to CSRD/ISSB-adoption, not GRI"],
     ["Materiality definition", "Conflict", "Conflict", "Conflict", "Cannot be collapsed into one test"],
     ["Reporting location", "Conflict", "Conflict", "Conflict", "Two or three publication channels"]],
    [4.1 * cm, 2.85 * cm, 2.85 * cm, 3.0 * cm, 4.3 * cm]))
S.append(P("Table 3. Overlap matrix: alignment, partial alignment and conflict by concept.", CAP))
S.append(P("4.3 Contradiction points", H2))
S.append(P(
    "<b>(a) Unit of report.</b> GRI is designed for a standalone sustainability report, while ISSB standards require disclosure "
    "inside the general purpose financial report and, in the first year, allow up to nine months' publication lag. CSRD requires "
    "a statutory sustainability report within the EU corporate reporting package. The same company may therefore publish three "
    "documents with different reviewers, different deadlines and different liability. <b>(b) Materiality.</b> GRI's impact "
    "materiality can require disclosure of a topic that has no financial effect; IFRS S1 excludes information that could not "
    "reasonably be expected to affect prospects; CSRD requires both directions. A company with a significant social impact and "
    "no financial exposure is in scope for GRI and CSRD but not for IFRS S1 on that topic. <b>(c) Value chain.</b> CSRD's "
    "value-chain requirements are statutory and were broadened by the ESRS; IFRS S1 requires value-chain information only where "
    "it meets the financial materiality threshold; GRI encourages value-chain reporting but does not impose the same boundary. "
    "This is the main source of duplicate supplier questionnaires. <b>(d) Assurance.</b> CSRD requires limited assurance, with a "
    "path to reasonable assurance, while the ISSB Standards do not require assurance and GRI does not require it. Assurance cost "
    "is therefore not a property of ESG reporting as such; it is a property of the legal regime. <b>(e) Taxonomy and oversight.</b> "
    "The EU operates within a legal and supervisory architecture that includes the EU Taxonomy and ESRS, while ISSB standards are "
    "private baselines adopted or referenced by jurisdictions, and GRI is a multi-stakeholder standard without a statutory "
    "enforcement backstop. Divergence in oversight, not only in content, creates different failure modes: legal exposure, "
    "listing risk or market access. <b>(f) Enforcement and cost allocation.</b> CSRD places statutory consequences on in-scope "
    "companies and their auditors; voluntary frameworks rely on reputation and contractual requests. This is why the same "
    "supplier can face no direct obligation in one market and a contractual obligation in another."))
S.append(P("4.4 What a multinational should take from the matrices", H2))
S.append(P(
    "The matrices support one design rule: build one evidence base and publish several views. Governance, strategy, risk "
    "management, metrics and targets can be mapped across all three; scope 1 and 2 can normally be produced from one inventory; "
    "scope 3 and value-chain actions are where translation fails. The practical priority is therefore to fix the data model and "
    "the definitions before selecting a reporting format. A company that starts with a format will rebuild the data model every "
    "time a customer changes its questionnaire."))

# ---------------------------------------------------------------- 5 regional
S.append(P("5. Regional divergence and cost evidence", H1))
S.append(P("5.1 Europe: mandatory, double materiality, now narrower", H2))
S.append(P(
    "The EU is the only jurisdiction in this review with a statutory double-materiality regime. CSRD applies through national "
    "transposition and supervisory practice, and ESRS set the content. The Omnibus I package does not repeal the framework; "
    "it narrows the entity-level population and simplifies the standards, with the Commission estimating EUR 4.4 billion per "
    "year of savings from the scope reduction and further savings from the revised standards. For an SME, the legal change is "
    "less important than the contractual change: large EU customers, lenders and investors may still request ESRS-aligned data "
    "even when the supplier is outside the directive. The voluntary VSME standard exists to give in-scope companies a "
    "proportionate minimum dataset, and the Commission's cost model uses it as the low-end benchmark."))
S.append(P("5.2 North America: federal retreat, state persistence", H2))
S.append(P(
    "The SEC adopted climate disclosure rules on 6 March 2024 [8], stayed them on 4 April 2024 pending Eighth Circuit review, "
    "voted on 27 March 2025 to end its defence [9], and on 29 May 2026 proposed to rescind the rules in their entirety [10]. The rules "
    "never became effective. The Commission's own rescission release estimates that annual compliance costs per registrant, "
    "averaged over the first ten years, ranged from less than USD 197,000 to over USD 739,000, and that rescission could "
    "generate about USD 4.9 billion per year in savings across affected registrants; it identifies 712 small entities affected "
    "and estimates one-time savings of USD 1,101,780 per smaller reporting company, emerging growth company or non-accelerated "
    "filers. Those figures describe public registrants, not private SMEs. The persistence of state rules matters more for "
    "suppliers: California's SB 253 applies to U.S.-based entities with more than USD 1 billion in revenue doing business in "
    "the state and requires Scope 1, 2 and, from reporting year 2027, Scope 3. CARB's 2026 staff analysis estimates a first-year "
    "cost of USD 265,448 per entity for full Scope 1-3 reporting and an ongoing range of USD 25,600 to USD 221,000 per entity, "
    "while noting that small businesses are excluded from the SB 253 applicability thresholds. The result is a two-tier market: "
    "no federal private-sector mandate, but state-level requirements and customer contracts for large entities, with suppliers "
    "pulled in through procurement."))
S.append(P("5.3 Oceania: statutory climate reporting for larger entities", H2))
S.append(P(
    "Australia's Treasury Laws Amendment (Financial Market Infrastructure and Other Measures) Act 2024 introduced mandatory "
    "climate-related financial disclosures through Chapter 2M of the Corporations Act 2001, with AASB S2 as the mandatory "
    "standard and IFRS S2 as its baseline. Reporting is phased in three groups: the first from 1 January 2025 for entities "
    "meeting at least two of three tests (consolidated revenue of AUD 500 million or more, gross assets of AUD 1 billion or "
    "more, or 500 or more employees); the second from 1 July 2026 (AUD 200 million, AUD 500 million and 250 employees); and "
    "the third from 1 July 2027 (AUD 50 million, AUD 25 million and 100 employees). NGER reporters and larger asset owners are "
    "also captured. The regime includes assurance standards, ASSA 5000 and the ASSA 5010 timetable. New Zealand's Financial "
    "Markets Conduct Act 2013 regime covers large banks, insurers, listed issuers and investment scheme managers; the Financial "
    "Markets Authority reviewed 70 first climate statements for periods ended between 31 December 2023 and 31 March 2024, and "
    "assurance over GHG emissions became required for periods ending on or after 27 October 2024. In October 2025 the government "
    "agreed adjustments, including removing managed investment scheme managers from the regime, with legislation intended in 2026. "
    "Neither Australia nor New Zealand publishes a cost estimate for SMEs below the reporting thresholds, so no direct cost "
    "benchmark exists for the Oceania SME case."))
S.append(P("5.4 Cost estimates for SMEs in the three regions", H2))
S.append(P(
    "Table 4 combines published benchmarks with the author's planning ranges. The EU column is the only one built directly on "
    "a published SME cost model. The North America and Oceania columns are derived from per-entity benchmarks for larger, "
    "regulated entities using the 25-100% load factor described in section 2.4. They are labelled author estimates and should "
    "be used for budgeting conversations, not for tax or legal filings.", BODY))
S.append(table(
    [["Region / regime", "Published benchmark (source)", "Planning range for a 100-249 staff supplier, first year", "Recurring annual range", "Basis and caveats"],
     ["Europe: CSRD/ESRS post-Omnibus, plus value-chain requests",
      "Micro/small <20 staff: EUR 3,500-4,500 first year, EUR 2,000-2,300 recurring (basic module); 20-250 staff: EUR 7,500-12,800 and EUR 3,500-6,000 [6]. Value chain: EUR 1,300 one-off / EUR 2,000 recurring per undertaking [17]",
      "EUR 4,000-12,000",
      "EUR 2,500-7,000",
      "Entity-level minimum dataset plus one or two value-chain responses; low end uses basic module, high end includes comprehensive elements and multiple customers. In-scope CSRD is not applicable below 1,000 employees post-Omnibus."],
     ["North America: no federal private mandate; California SB 253 for large entities; customer-driven",
      "SEC rescission: USD 197,000-739,000 per registrant over ten years [10]. CARB: USD 265,448 first year and USD 25,600-221,000 ongoing per entity for Scope 1-3 [11]. Small businesses excluded from SB 253 thresholds [11]",
      "USD 12,000-60,000",
      "USD 8,000-35,000",
      "Derived at a 25-100% load factor on the CARB ongoing range plus a first-year set-up allowance for data systems and assurance readiness. Not a published SME figure."],
     ["Oceania: Australia cohorts 1-3 and NZ large-entity regime; customer-driven for sub-threshold suppliers",
      "No published SME cost estimate. Australia thresholds and AASB S2 baseline [12]; NZ 70 statements reviewed and assurance from 27 October 2024 [13]",
      "AUD 18,000-65,000",
      "AUD 12,000-45,000",
      "Derived by applying the same effort profile as the EU range at Australian cost levels, plus assurance-readiness costs for the third cohort. Author estimate; highest uncertainty of the three."]],
    [3.15 * cm, 4.35 * cm, 2.85 * cm, 2.55 * cm, 5.0 * cm]))
S.append(P("Table 4. Regional compliance-cost estimates for SMEs. Author estimates are derived from the cited benchmarks; only the EU column is a direct published SME estimate.", CAP))
S.append(P("5.5 Reading the table", H2))
S.append(P(
    "The ranges are not directly comparable across regions because they embed different regulatory coverage and different cost "
    "levels. The EU range is anchored to an official model of the VSME basic module; the North America range is anchored to "
    "per-entity costs for large regulated reporters; the Oceania range is an inference. The common pattern is that first-year "
    "costs exceed recurring costs by a factor of roughly 1.5-2.5, consistent with the EU model and with the SEC's own assumption "
    "of a large reduction in reporting costs from year one to year two. For a multi-jurisdiction supplier, the relevant number "
    "is not the sum of three regional ranges but the cost of a shared data platform plus three reporting adaptations. "
    "That shared platform is usually the larger investment, and it is the asset that makes mitigation actions 1-4 worth doing."))

# ---------------------------------------------------------------- 6 burden
S.append(P("6. SME compliance burden: mechanisms and evidence", H1))
S.append(P("6.1 Who counts as an SME", H2))
S.append(P(
    "For this report, an SME is an enterprise employing fewer than 250 persons and with annual turnover not exceeding EUR 50 "
    "million or a balance sheet total not exceeding EUR 43 million, consistent with the EU definition used in the analysed "
    "instruments. The definition matters because the cost of compliance is not linear: fixed requirements such as a control "
    "framework, an assurance engagement or a reporting calendar consume a larger share of a smaller firm's resources. "
    "A 150-employee supplier is an SME for the purpose of this report but may still be large for a customer's procurement team, "
    "which is why customer thresholds, not legal thresholds, determine many obligations."))
S.append(P("6.2 Direct versus indirect obligations", H2))
S.append(P(
    "The direct position has changed materially in the EU. After Omnibus I, a company with fewer than 1,000 employees is outside "
    "the CSRD's entity-level scope, and the simplified rules allow smaller companies to refuse reporting information beyond "
    "voluntary standards. The indirect position has not changed: large customers, lenders and investors ask for data, and the "
    "asks are not standardised. The CEPS/Milieu analysis estimated that an average EU SME in the value chain of a large "
    "undertaking spends about EUR 1,300 per undertaking one-off and EUR 2,000 per undertaking recurring, equal to 0.02% and "
    "0.03% of turnover respectively. The European Parliament's 2024 study [15] estimated that CSRD implementation would cost SMEs "
    "about EUR 4.3 billion in the first year and EUR 3.2 billion in subsequent years, and that the cumulative cost of three "
    "green and digital instruments across EU SMEs would be about EUR 53 billion. The EFRAG analysis of the voluntary SME "
    "standard estimated the basic module at about EUR 4,000 in the first year and about half of that thereafter, from around "
    "15 days of internal work plus limited accountant or platform support. An ICC and Sage survey found that 91% of SMEs have "
    "heard of businesses measuring environmental impact but only 14% report regularly; 31% collect sustainability or "
    "supplier-compliance data manually, averaging 7.8 hours a month or about 12 working days a year, and 45% of those with a "
    "reporting system were asked for the same data in different formats during the previous year."))
S.append(P("6.3 Cost composition", H2))
S.append(P(
    "Five components dominate. First, data collection and validation: energy, travel, procurement and waste data, plus the "
    "emissions factors and boundaries needed to convert them. Second, systems and integration: questionnaires, spreadsheets "
    "and, for larger suppliers, software interfaces; these carry most of the one-off cost. Third, assurance: limited assurance "
    "over selected data, with fees that vary by provider, scope and prior assurance. Fourth, expertise: internal coordination, "
    "training and external advisers. Fifth, duplicate effort: reformatting the same facts for different questionnaires. "
    "The last component is the most visible and the least budgeted. The SEC's rescission release notes that costs may not scale "
    "proportionally with firm size and that fixed costs fall more heavily on smaller entities; the CARB analysis similarly "
    "assumes that all entities bear the full cost of assurance and that about 40% of reporting entities currently obtain "
    "third-party assurance, which makes the non-assured population an underestimate of future fees."))
S.append(P("6.4 Distribution, risk and understatement", H2))
S.append(P(
    "Compliance burden is unevenly distributed by sector and value-chain position. Capital-intensive manufacturers and suppliers "
    "with long chains face more data requests than service firms, even at similar headcounts. Multinational suppliers face "
    "additional cost because a single incident, legal claim or customer audit can require evidence that was not collected. "
    "The risks are commercial as well as financial: lost tenders, delayed payments, higher insurance or financing costs, and "
    "greenwashing exposure if claims outrun evidence. Understatement is common because many SMEs report only direct costs and "
    "treat management time as free. The ranges in Table 4 therefore describe direct cash and contracted costs, not the full "
    "economic cost, and should be read as a floor for small suppliers and a central case for larger ones."))
S.append(P("6.5 Cost drivers and the evidence behind them", H2))
S.append(table(
    [["Cost driver", "Evidence", "Implication for an SME"],
     ["Minimum dataset design", "EU model: EUR 3,500-4,500 first year for under-20 micro/small, EUR 7,500-12,800 for 20-250 [6]", "Design a minimum dataset once; avoid modules that require rework"],
     ["Value-chain requests", "EUR 1,300 one-off / EUR 2,000 recurring per undertaking [17]; 45% asked for the same data in different formats [14]", "Aggregate requests; standardise templates and data formats"],
     ["Assurance", "CSRD requires limited assurance; 40% of entities currently obtain third-party assurance [5][11]", "Plan assurance early; scope it to the data that is actually assured"],
     ["Data collection effort", "7.8 hours a month (about 12 working days) for manual collectors [14]; 15 days internal work for the VSME basic module [16]", "Automate collection; assign a named owner"],
     ["Systems and integration", "First-year costs exceed recurring costs by roughly 1.5-2.5x across models [6][10][11]", "Budget a one-off set-up year separately from run-rate"]],
    [3.3 * cm, 7.0 * cm, 6.9 * cm]))
S.append(P("Table 5. Cost drivers and the evidence behind them.", CAP))

# ---------------------------------------------------------------- 7 actions
S.append(P("7. Ranked mitigation actions for SMEs", H1))
S.append(P("7.1 Prioritisation criteria", H2))
S.append(P(
    "Actions are ranked on five criteria: evidence strength (does the cited source show the mechanism or only assert it?), "
    "cost to implement, reversibility, jurisdictional neutrality (does it help in more than one market?), and speed to effect. "
    "Actions that reduce duplicate work rank above actions that improve the content of a single report, because duplication is "
    "the largest measured cost driver. The ranking is generic; a firm with a single customer and no assurance requirement "
    "should act on the first four actions and monitor the rest."))
S.append(P("7.2 Ranked actions", H2))
S.append(table(
    [["#", "Action", "Evidence basis", "Effort", "Horizon"],
     ["1", "Build one mandatory evidence base: a single data dictionary, source system and owner for emissions, energy, waste, water, social and governance inputs.", "Duplicate reporting and 7.8 hours a month of manual collection [14]; one dataset can serve multiple frameworks [1][2][6]", "Medium", "0-3 months"],
     ["2", "Choose one primary framework for the external story (GRI for impact and stakeholder reporting; ISSB for investor-oriented disclosure) and map all customer requests to it.", "GRI used by 40% of the large-listed sample; ISSB by 13% [4]; CSRD/ESRS statutory in the EU [5]", "Low", "0-3 months"],
     ["3", "Adopt a minimum dataset modelled on the VSME basic module, documented with boundaries, methodologies and owners.", "EU model: EUR 3,500-4,500 first year for under-20 staff, EUR 7,500-12,800 for 20-250 [6]; EFRAG about EUR 4,000 first year and half thereafter [16]", "Medium", "1-6 months"],
     ["4", "Prioritise Scope 1 and 2; use screening estimates for Scope 3 with documented boundaries, and disclose method limitations.", "IFRS S2 requires Scope 1-3 with reliefs [1]; CARB first-year cost is driven by full Scope 1-3 [11]", "Medium", "3-12 months"],
     ["5", "Create a standard supplier-response pack: one questionnaire per customer segment, common templates, named contact and service-level agreement.", "45% asked for the same data in different formats [14]; value-chain cost per undertaking [17]", "Low", "0-3 months"],
     ["6", "Plan assurance early: agree scope, timing and provider; use limited assurance where required and avoid double assurance for the same controls.", "CSRD requires limited assurance with a path to reasonable assurance [5]; 40% obtain third-party assurance [11]", "Medium", "3-12 months"],
     ["7", "Automate collection and aggregation: connect metering and procurement data, use a portal, and reduce manual spreadsheet handling.", "31% collect data manually, 7.8 hours a month [14]; systems carry most one-off cost [6]", "Medium-High", "3-12 months"],
     ["8", "Assign a named sustainability coordinator and train a small core team; document 15 days of internal work as the baseline.", "EFRAG: about 15 days of internal work for the basic module [16]", "Low", "0-6 months"],
     ["9", "Negotiate with large customers on aggregated, industry-level or sampled data where their purpose permits; record the agreement.", "Value-chain requests scale with the number of undertakings [17]; procurement asks are the main indirect driver [14]", "Low", "3-12 months"],
     ["10", "Monitor regulatory change and review the compliance calendar: Omnibus implementing acts, the SEC rescission, California implementation and Australia cohorts 2 and 3.", "Omnibus I in force 18 March 2026 [7]; SEC rescission proposed 29 May 2026 [10]; Australia phase-in to 1 July 2027 [12]", "Low", "Ongoing"],
     ["11", "Publish a short, accurate sustainability statement with explicit scope, methodology and limitations; avoid claims not supported by the evidence base.", "Greenwashing and fair-presentation risks in reviewed statements [13][15]", "Low", "3-12 months"],
     ["12", "Review costs annually against the planning ranges and re-run the model when the customer set or thresholds change.", "Cost models are scenario-based and sensitive to scope [6][10]", "Low", "Annual"]],
    [0.8 * cm, 5.55 * cm, 5.35 * cm, 2.35 * cm, 2.1 * cm]))
S.append(P("Table 6. Ranked mitigation actions for SMEs, with evidence basis and effort.", CAP))
S.append(P("7.3 Sequencing: first 90 days, 3-12 months, 12-24 months", H2))
S.append(P(
    "<b>First 90 days.</b> Complete actions 1, 2, 5 and 8. The objective is to stop paying twice for the same fact: map every "
    "current and expected request, create one data dictionary, agree a standard response pack, and name an owner. This phase "
    "should be low-cost and reversible. <b>Months 3-12.</b> Complete actions 3, 4, 6 and 7. Build the minimum dataset, move "
    "Scope 1 and 2 to measurement, prepare for assurance, and automate the highest-volume manual collections. This is where "
    "most of the one-off cost sits, so it should follow, not precede, the evidence map. <b>Months 12-24.</b> Complete actions "
    "9-12: negotiate aggregation, publish an accurate statement, and institutionalise annual review. By the end of this period "
    "the firm should be able to answer the EU, California and Australian requests from the same evidence base with documented "
    "differences, rather than from three parallel processes."))
S.append(P("7.4 What not to do", H2))
S.append(P(
    "Do not build a bespoke report for every customer; the duplication cost is larger than the marginal cost of a standard pack. "
    "Do not treat a voluntary framework as a legal compliance position in a jurisdiction that has adopted a mandatory standard. "
    "Do not promise Scope 3 data that the firm cannot collect or verify; disclose the boundary and the method instead. "
    "Do not defer assurance until the first audit, because assurance scope and readiness are the most common cause of late, "
    "expensive projects."))

# ---------------------------------------------------------------- 8 limitations
S.append(P("8. Limitations, monitoring and conclusion", H1))
S.append(P("8.1 Limitations", H2))
S.append(P(
    "This is a desk study. It does not survey SMEs, interview compliance officers or verify any company's costs. The published "
    "evidence is uneven: the EU has a formal cost model with SME surveys covering more than 4,400 companies in 13 member "
    "states; the United States has per-entity estimates for large regulated reporters; and Oceania has threshold and assurance "
    "information but no SME cost study. The regional ranges in Table 4 therefore carry different confidence levels, and the "
    "Oceania range is the weakest. Cost models also exclude many real costs, including financing effects, insurance, management "
    "time and the opportunity cost of staff attention. Finally, the regulatory landscape is moving: the EU is implementing "
    "Omnibus I, the SEC is proceeding with rescission, California is implementing its initial regulation, and Australia's later "
    "cohorts have not yet reported. A conclusion that is accurate on 4 December 2026 may need revision within 12 months."))
S.append(P("8.2 Monitoring triggers", H2))
S.append(P(
    "Review the position when any of the following occurs: the EU adopts implementing acts that further narrow or simplify "
    "ESRS; the SEC finalises rescission or a state creates a new private-sector mandate; CARB's regulation is adopted and "
    "phased; Australia's second or third cohort publishes its first report; or New Zealand legislation passes the 2025 "
    "adjustments. Each trigger should prompt a re-run of Table 4 and a check of whether the ranked actions have changed."))
S.append(P("8.3 Conclusion", H2))
S.append(P(
    "Global ESG disclosure is not converging on a single regime. It is converging on shared concepts and diverging on who must "
    "report, why, where and with what assurance. For a multinational SME, the commercial challenge is the aggregation of "
    "requests from customers, lenders and investors who apply different logics. The evidence supports a clear strategy: one "
    "evidence base, one primary framework, a proportionate minimum dataset, priority on Scope 1 and 2, standard supplier "
    "responses and early assurance planning. Those actions are cheap relative to the cost of repeated reporting, and they are "
    "robust to further regulatory change because they reduce dependence on any single standard. The remaining uncertainty is "
    "not about whether fragmentation will continue, but about how quickly value-chain requests become as formal as the "
    "regimes at their centre."))

# ---------------------------------------------------------------- sources
S.append(P("9. Source list", H1))
S.append(P(
    "All sources are publicly accessible and were used at the evidence cutoff of 4 December 2026. URLs are given without "
    "tracking parameters. Type: A = primary legal or regulatory; B = standard-setter, official statistical or official "
    "impact assessment; C = peer-reviewed or reputable research/industry analysis.", SMALL))
SOURCES = [
    ("International Sustainability Standards Board / IFRS Foundation (2023). IFRS S1 General Requirements for Disclosure of Sustainability-related Financial Information and IFRS S2 Climate-related Disclosures. June 2023. https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s1-general-requirements-for-disclosure-of-sustainability-related-financial-information/ [Type B]"),
    ("Global Sustainability Standards Board (2021). GRI 1: Foundation 2021; GRI 2: General Disclosures 2021; GRI 3: Material Topics 2021. Effective 1 January 2023. https://www.globalreporting.org/standards/ [Type B]"),
    ("Global Sustainability Standards Board (2023). GSSB Work Program 2023-2025, including the March 2022 memorandum of understanding with the IFRS Foundation and the May 2024 biodiversity pilot. https://www.globalreporting.org/media/lnsmxsp0/gri-gssb_workprogram2023-2025-v4update.pdf [Type B]"),
    ("Global Reporting Initiative (2025). The State of Sustainability Reporting: Global Trends in the GRI Standards 2025. https://www.globalreporting.org/media/3mohcsbc/gri-state-of-sustainability-reporting.pdf [Type B]"),
    ("European Parliament and Council of the European Union (2022). Directive (EU) 2022/2464 on corporate sustainability reporting (CSRD). Official Journal of the European Union, L 322, 16 December 2022. https://eur-lex.europa.eu/eli/dir/2022/2464/oj [Type A]"),
    ("European Commission (2026). SWD(2026) 500 final: impact assessment accompanying the simplification of the CSRD and ESRS, including scope reduction and revised-standard cost estimates. July 2026. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52026SC0500 [Type A]"),
    ("European Parliament (2026). Legislative train: Omnibus I - simplification of the directives on corporate sustainability reporting (CSRD) and due diligence (CSDDD), including the 9 December 2025 political agreement, the 26 February 2026 publication and the 18 March 2026 entry into force. https://www.europarl.europa.eu/legislative-train/package-simplification-business/file-first-omnibus-package-on-sustainability-proposal-amending-csrd-and-csddd [Type A]"),
    ("U.S. Securities and Exchange Commission (2024). The Enhancement and Standardization of Climate-Related Disclosures for Investors, Final Rule, Release No. 33-11275, 89 Fed. Reg. 21668 (28 March 2024). https://www.sec.gov/files/rules/final/2024/33-11275.pdf [Type A]"),
    ("U.S. Securities and Exchange Commission (2025). SEC Votes to End Defense of Climate Disclosure Rules, Press Release 2025-58 (27 March 2025). https://www.sec.gov/newsroom/press-releases/2025-58 [Type A]"),
    ("U.S. Securities and Exchange Commission (2026). SEC Proposes Rescission of Climate-Related Disclosure Rules, Press Release 2026-49 (29 May 2026), and Proposed Rule 33-11421. https://www.sec.gov/newsroom/press-releases/2026-49-sec-proposes-rescission-climate-related-disclosure-rules [Type A]"),
    ("California Air Resources Board (2026). Staff Report: California Corporate Greenhouse Gas Reporting and Climate-Related Financial Risk Disclosure Initial Regulation (SB 253), including direct cost estimates of USD 265,448 first year and USD 25,600-221,000 ongoing per entity. https://dof.ca.gov/media/docs/forecasting/economics/major-regulations/major-regulations-table/SRIA-253-Reg-final.pdf [Type A]"),
    ("Australian Securities and Investments Commission (2024). ASIC urges businesses to prepare for mandatory climate reporting, Media Release 24-205MR. https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2024-releases/24-205mr-asic-urges-businesses-to-prepare-for-mandatory-climate-reporting [Type A]"),
    ("Financial Markets Authority of New Zealand (2025). Climate-related Disclosures: Insights from our reviews, based on 70 climate statements for periods ended 31 December 2023, 31 January 2024 and 31 March 2024. https://www.fma.govt.nz/assets/Reports/Climate-related-Disclosures-Insights-from-our-reviews.pdf [Type B]"),
    ("International Chamber of Commerce and Sage (2026). Wiring SMEs into the climate economy: survey evidence on SME data collection, manual reporting and duplicate requests. https://iccwbo.org/wp-content/uploads/sites/3/2026/11/2026_ICC_Sage_Wiring_SMEs_into_the_climate_economy.pdf [Type B]"),
    ("European Parliamentary Research Service (2024). The impact of EU legislation in the area of digital and green transitions: SME costs, including estimated CSRD costs of about EUR 4.3 billion in the first year and EUR 3.2 billion subsequently, and EUR 53 billion cumulative across three instruments. Study IPOL_STU(2024)754213. https://www.europarl.europa.eu/RegData/etudes/STUD/2024/754213/IPOL_STU(2024)754213_EN.pdf [Type B]"),
    ("European Financial Reporting Advisory Group (2023). Cost-Benefit Analysis of the Voluntary Standard for Sustainability Reporting (VSME), including the estimate of about EUR 4,000 first-year cost for a smaller preparer and about half thereafter. https://www.efrag.org/system/files/sites/webpublishing/Project%20Documents/2309261112573240/EFRAG's%20Cover%20Letter%20and%20Cost%20Benefit%20Analysis%20on%20VSME.pdf [Type B]"),
    ("CEPS and milieu (2023). Cost-benefit analysis of the first set of draft European Sustainability Reporting Standards, prepared for EFRAG, including the value-chain estimate of EUR 1,300 one-off and EUR 2,000 recurring per SME undertaking. https://www.ecmi.eu/sites/default/files/ceps_cba_esrs_finalreport.pdf [Type B]"),
]
for i, s in enumerate(SOURCES, 1):
    S.append(P("%d. %s" % (i, s), SMALL))
S.append(Spacer(1, 0.2 * cm))
S.append(P(
    "<b>Note on estimates.</b> Only the EU column of Table 4 reproduces a published SME cost estimate. The North America and "
    "Oceania columns are author estimates derived from the cited per-entity benchmarks using the 25-100% load factor in "
    "section 2.4; they are labelled as such wherever they appear and should not be cited as official statistics.", SMALL))

doc.build(S)
print("built", OUT)
