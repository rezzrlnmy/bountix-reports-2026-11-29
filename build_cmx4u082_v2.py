# -*- coding: utf-8 -*-
"""Compact build: Bountix ESG divergence report, order cmx4u1bbg02dikc2pva4rr3gz."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4u082k02cekc2pxkhqybbg.pdf"
NAVY = HexColor("#1F3864")
MID = HexColor("#2E5C9A")
LIGHT = HexColor("#EAF0F8")
GREY = HexColor("#5A5A5A")
RULE = HexColor("#B9C6D8")

BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9.2, leading=12.1,
                     alignment=TA_JUSTIFY, spaceAfter=4.5)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13.6, leading=16.2,
                   textColor=NAVY, spaceBefore=11, spaceAfter=4)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
                   textColor=MID, spaceBefore=7, spaceAfter=3)
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=22, leading=26,
                      textColor=NAVY, spaceAfter=5)
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=11.4, leading=14.6,
                    textColor=HexColor("#333333"), spaceAfter=3)
META = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=11.8, spaceAfter=2)
SMALL = ParagraphStyle("small", fontName="Helvetica", fontSize=7.6, leading=9.9,
                      alignment=TA_JUSTIFY, spaceAfter=3.5)
CAP = ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=8.1, leading=10.2,
                    textColor=NAVY, spaceBefore=6, spaceAfter=2.5)
TCELL = ParagraphStyle("tcell", fontName="Helvetica", fontSize=6.9, leading=8.5, alignment=TA_LEFT)
THEAD = ParagraphStyle("thead", parent=TCELL, fontName="Helvetica-Bold", textColor=white)


def P(t, s=BODY):
    return Paragraph(t, s)


def table(data, widths, header=True):
    rows = []
    for i, row in enumerate(data):
        out = []
        for cell in row:
            if isinstance(cell, Paragraph):
                out.append(cell)
            else:
                out.append(Paragraph(str(cell), THEAD if (header and i == 0) else TCELL))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="CENTER")
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 2.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4)]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
    for i in range(1 if header else 0, len(rows)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


def hf(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(1.8 * cm, A4[1] - 1.45 * cm, A4[0] - 1.8 * cm, A4[1] - 1.45 * cm)
    canv.setFont("Helvetica", 7)
    canv.setFillColor(GREY)
    canv.line(1.8 * cm, 1.45 * cm, A4[0] - 1.8 * cm, 1.45 * cm)
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawRightString(A4[0] - 1.8 * cm, 1.2 * cm, "Page %d" % doc.page)
    canv.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                     topMargin=1.9 * cm, bottomMargin=1.75 * cm,
                     title="Fragmentation, Not Convergence: Global ESG Disclosure Standards and SME Compliance Burden",
                     author="Bountix research desk")
doc.addPageTemplates([PageTemplate(id="main", frames=[
    Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="n")], onPage=hf)])

S = []
S.append(Spacer(1, 0.9 * cm))
S.append(P("Fragmentation, Not Convergence", TITLE))
S.append(P("Global ESG disclosure standards and the compliance burden on multinational SMEs", SUB))
S.append(P("GRI, the ISSB's IFRS S1/S2 and the EU CSRD/ESRS compared: overlap, contradiction and cost evidence", SUB))
S.append(Spacer(1, 0.25 * cm))
S.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceBefore=2, spaceAfter=7))
S.append(P("<b>Prepared for:</b> Bountix Admin Publisher<br/>"
          "<b>Order:</b> cmx4u1bbg02dikc2pva4rr3gz &nbsp; <b>Bounty:</b> cmx4u082k02cekc2pxkhqybbg<br/>"
          "<b>Report date / evidence cutoff:</b> 4 December 2026<br/>"
          "<b>Method:</b> desk research of named public sources; no primary interviews, no platform access", META))
S.append(Spacer(1, 0.2 * cm))
S.append(P("<b>Companion files:</b> <i>..._sources.csv</i> (17 sources with publisher, year, URL and use) and "
           "<i>..._evidence_tables.csv</i> (matrices and the cost model). The PDF is self-contained; every figure is "
           "attributed or labelled as an author estimate. Bracketed numerals refer to section 9.", SMALL))
S.append(PageBreak())

# ------------------------------------------------------------------ executive summary
S.append(P("Executive summary", H1))
S.append(P(
    "ESG reporting is converging on vocabulary and diverging on purpose. GRI, IFRS S1/S2 and CSRD/ESRS share a four-element "
    "architecture (governance, strategy, risk management, metrics and targets) and a common GHG Protocol backbone. They do "
    "not share a materiality test, a reporting location, an assurance expectation or a value-chain boundary. For a supplier "
    "with fewer than 250 staff, the result is not one reporting rule but several overlapping requests, each with different "
    "definitions, assurance and deadlines."))
S.append(P("<b>1. Three reporting logics.</b> GRI reports the organization's most significant impacts on people and environment, "
           "for a broad stakeholder audience. IFRS S1/S2 reports risks and opportunities that could reasonably be expected to "
           "affect cash flows, access to finance or cost of capital. CSRD/ESRS requires double materiality: impacts and "
           "financial effects, under EU law.", BODY))
S.append(P("<b>2. Legal geography has moved.</b> The EU remains the only large market with mandatory double materiality, but "
           "Omnibus I (agreed 9 December 2025, in force 18 March 2026) limits entity-level reporting to companies with more "
           "than 1,000 employees and net turnover above EUR 450 million; about 85% of in-scope companies are exempt and "
           "around 6,753 remain. The US rule adopted in March 2024 was stayed before taking effect, the SEC withdrew its "
           "defence on 27 March 2025 and proposed rescission on 29 May 2026. Australia mandates climate reporting from "
           "1 January 2025 in three cohorts under AASB S2 (IFRS S2 baseline); New Zealand covers large banks, insurers, "
           "listed issuers and scheme managers.", BODY))
S.append(P("<b>3. Direct SME obligations are mostly indirect.</b> Post-Omnibus, a firm below 1,000 employees is outside the "
           "CSRD's entity scope, but customers, lenders and investors still ask for data. EU estimates put trickle-down cost "
           "at about EUR 1,300 per undertaking one-off and EUR 2,000 recurring; the European Parliament estimates "
           "EUR 4.3 billion for SME CSRD costs in year one, EUR 3.2 billion later and EUR 53 billion cumulative across three "
           "instruments.", BODY))
S.append(P("<b>4. Cost evidence is strongest for the EU.</b> The Commission's 2026 model estimates EUR 3,500-4,500 first "
           "year and EUR 2,000-2,300 recurring for firms under 20 employees (basic module), and EUR 7,500-12,800 / "
           "EUR 3,500-6,000 for 20-250. No published SME estimate exists for North America or Oceania; planning ranges "
           "are derived from per-entity benchmarks with a stated load factor.", BODY))
S.append(P("<b>5. The largest drivers are duplicate work and assurance.</b> An ICC and Sage survey found 91% of SMEs have "
           "heard of measuring environmental impact but only 14% report regularly; 31% collect data manually, averaging "
           "7.8 hours a month (about 12 working days), and 45% were asked for the same data in different formats. Fixed "
           "costs fall disproportionately on smaller firms.", BODY))
S.append(P("<b>6. Mitigation should be sequenced around evidence.</b> Twelve actions are ranked in section 7: one mandatory "
           "evidence base, one primary framework with a mapping layer, a VSME-like minimum dataset, Scope 1 and 2 first, "
           "standard supplier responses, early assurance planning, automation, training and customer negotiation.", BODY))
S.append(P("<b>Bottom line.</b> The binding constraint is the number of different requests an SME must answer, not the "
           "existence of a global standard. Aggregated requests and one reusable dataset will beat three parallel reports. "
           "The commercially decisive fragmentation is at the value-chain edge, where a 150-employee firm may face an EU, "
           "a Californian and an Australian customer in the same quarter.", BODY))

# ------------------------------------------------------------------ 1
S.append(P("1. Introduction and scope", H1))
S.append(P("1.1 Purpose", H2))
S.append(P(
    "This report maps global ESG disclosure fragmentation and estimates the burden it places on SMEs operating across "
    "jurisdictions. It is a desk-research synthesis for a reader with an operational interest in compliance. It compares "
    "the three frameworks that dominate 2026 policy debate, separates real convergence from apparent convergence, and converts "
    "published cost evidence into planning ranges for Europe, North America and Oceania."))
S.append(P("1.2 Research questions", H2))
S.append(P(
    "<b>RQ1.</b> How do GRI, ISSB and CSRD/ESRS differ in purpose, materiality, location, boundary, assurance and enforcement? "
    "<b>RQ2.</b> Where do they overlap and where do they contradict one another in ways that create duplicate work? "
    "<b>RQ3.</b> What cost ranges can be defended for SMEs in the three regions, and what do they imply for a multi-jurisdiction "
    "supplier? <b>RQ4.</b> Which mitigation actions are best supported by evidence, and how should they be ranked?", BODY))
S.append(P("1.3 Scope and exclusions", H2))
S.append(P(
    "The comparison covers the GRI Standards, IFRS S1/S2 and the CSRD with the ESRS. Regions are the EU, the United States "
    "including California, Australia and New Zealand. Evidence runs from 2020 to the 4 December 2026 cutoff. Voluntary "
    "initiatives (CDP, SBTi, TCFD) appear only as reference points; the CSDDD is noted for context, not analysed. "
    "Company compliance is not audited. The report is not legal advice on which regime applies to a particular entity."))

# ------------------------------------------------------------------ 2
S.append(P("2. Methodology", H1))
S.append(P("2.1 Design", H2))
S.append(P(
    "The study uses a three-stage structured comparative documentary analysis. Stage 1 mapped each framework from the "
    "standard-setter's text or adopting legislation. Stage 2 coded all three against ten dimensions and recorded alignment, "
    "partial alignment or contradiction. Stage 3 combined published cost benchmarks into regional planning ranges using "
    "explicit assumptions. It is reproducible from the source list and companion evidence file; it is not a meta-analysis."))
S.append(P("2.2 Source selection and evidence grading", H2))
S.append(P(
    "Sources had to be public, dated 2020-2026, and published by a government, standard-setter, regulator, peer-reviewed "
    "body, reputable NGO or recognised industry body with named authors. Anonymous blogs, undated content and paywalled "
    "commentary were excluded. Seventeen sources met the test and were graded A (primary legal or regulatory), B "
    "(standard-setter, official or survey) or C (derived)."))
S.append(table(
    [["Grade", "Source type", "Use"],
     ["A", "Legislation, standards, regulator releases, official impact assessments", "Scope, timing, definitions, official costs"],
     ["B", "Standard-setter reports, regulatory studies, industry or NGO surveys", "Adoption, practice, burden measurement"],
     ["C", "Author's calculation from graded sources", "Regional planning ranges in Table 4"]],
    [1.4 * cm, 8.2 * cm, 7.4 * cm]))
S.append(P("Table 1. Evidence grading and use.", CAP))
S.append(P("2.3 Coding dimensions", H2))
S.append(P(
    "Frameworks were coded for unit of report; reporting entity; materiality; boundary; value-chain scope; GHG scope; "
    "assurance; timing; enforcement; and cost allocation between entity and value chain. A contradiction was recorded only "
    "where two regimes require different answers for the same activity, not where they simply serve different users."))
S.append(P("2.4 Cost estimation method", H2))
S.append(P(
    "Costs are built from three layers: an entity-level minimum dataset (the smallest credible disclosure set); value-chain "
    "responses to a large customer or investor; and assurance. Benchmarks come from the Commission's 2026 cost model, the "
    "EFRAG VSME analysis, the CEPS/Milieu analysis of the first draft ESRS, and the California Air Resources Board's "
    "regulatory impact analysis. A supplier reports its own operations and customer-specific data, not the customer's "
    "consolidated boundary, so a load factor of 25-100% is applied to per-entity benchmarks. First-year costs include set-up; "
    "recurring costs exclude capital expenditure. Ranges are central cases, exclude financing and talent costs, and are not "
    "forecasts."))
S.append(P("2.5 Limitations of method", H2))
S.append(P(
    "There are no primary interviews, company surveys or legal verifications of sector application. Published cost models are "
    "dated: EU figures reflect the 2023 ESRS baseline and the Omnibus I simulation, while US figures come from a rule that "
    "was stayed and has been proposed for rescission. The absence of an Oceania SME estimate is a genuine evidence gap, not "
    "an omission."))

# ------------------------------------------------------------------ 3
S.append(P("3. The three frameworks", H1))
S.append(P("3.1 GRI: impact and stakeholder reporting", H2))
S.append(P(
    "GRI is built around an organization's impacts on the economy, environment and people. GRI 1: Foundation 2021 sets the "
    "purpose and system; GRI 2: General Disclosures 2021 covers governance and strategic information; GRI 3: Material Topics "
    "2021 requires identification of material topics through stakeholder engagement. The Universal Standards apply to reports "
    "published on or after 1 January 2023, with topic and sector standards. GRI is not a financial-reporting standard: it asks "
    "what the organization does to society and the environment, not only how sustainability risks affect cash flows. Reports "
    "are commonly standalone, and external assurance is voluntary. More than 14,000 organizations in over 100 countries use "
     "the Standards; in GRI's 2025 analysis of 14,682 listed companies, 40% used GRI, representing 62% of market capitalization."))
S.append(P("3.2 ISSB: financial materiality and the general purpose financial report", H2))
S.append(P(
    "The ISSB issued IFRS S1 and IFRS S2 in June 2023. They are designed to be applied together inside the general purpose "
    "financial report, at the same time as the financial statements and for the same period. IFRS S1 defines materiality through "
    "effects on cash flows, access to finance or cost of capital over the short, medium or long term; IFRS S2 adds climate "
    "requirements and integrates the TCFD architecture. IFRS S2 requires scope 1, 2 and 3 emissions under the GHG Protocol, "
    "with first-year reliefs, including climate-only disclosure and publication up to nine months after the period. Adoption "
    "is a matter for jurisdictions. In the GRI 2025 sample, 13% of companies used ISSB standards against 40% for GRI."))
S.append(P("3.3 CSRD and ESRS: double materiality in EU law", H2))
S.append(P(
    "Directive (EU) 2022/2464 (CSRD) [5] extended the NFRD regime and required reporting using the ESRS, which combine ESRS 1, "
    "cross-cutting ESRS 2 and topical standards including E1 on climate. The defining feature is double materiality: impacts "
    "on people and environment (outside-in) plus effects on cash flows, financial position and performance (inside-out). The "
    "directive added value-chain requirements, assurance (limited, with a path to reasonable assurance) and phased waves. "
    "The stop-the-clock mechanism postponed waves 2 and 3; Omnibus I [7], agreed on 9 December 2025 and in force on "
    "18 March 2026, limits entity-level reporting to more than 1,000 employees and net turnover above EUR 450 million, "
    "exempting about 85% of in-scope companies and leaving around 6,753 in scope. The Commission's 2026 assessment [6] "
    "estimates EUR 2.24 billion per year of savings from revised ESRS from 2029 and about EUR 4.7 billion over 2027-2031 "
    "(44% of the 2023 baseline), while the scope reduction contributes about EUR 4.4 billion per year."))
S.append(P("3.4 What the three share", H2))
S.append(P(
    "All use a governance-strategy-risk management-metrics and targets logic; all treat materiality as a filter; and all "
    "increasingly rely on the GHG Protocol, with scope 1 and 2 widely expected and scope 3 increasingly requested. GRI and "
    "the IFRS Foundation signed a memorandum of understanding in March 2022 [3] and committed to align common disclosures; "
    "in May 2024 they agreed to pilot biodiversity alignment. EFRAG and GRI reached high interoperability on impact reporting "
    "in November 2023. This is why one dataset can often serve several formats, and why the cost problem is usually "
    "consolidation and repetition rather than conceptual novelty."))

# ------------------------------------------------------------------ 4
S.append(P("4. Comparison matrices and contradictions", H1))
S.append(P("4.1 Framework comparison", H2))
S.append(table(
    [["Dimension", "GRI", "ISSB IFRS S1/S2", "CSRD / ESRS"],
     ["Purpose and user", "Impacts on people and environment; broad stakeholders", "Investor-focused risks and opportunities", "Statutory reporting for in-scope EU companies"],
     ["Materiality", "Impact materiality", "Financial materiality (prospects)", "Double materiality (impacts and financial effects)"],
     ["Unit of report", "Standalone sustainability report", "General purpose financial report, same period", "Statutory sustainability report within corporate reporting"],
     ["Boundary", "Organization; value chain where relevant", "Reporting entity; value chain if material to prospects", "Entity plus value-chain emissions and actions"],
     ["GHG scope", "Scope 1-3 where material, GHG Protocol", "Scope 1-3 required, with reliefs", "Scope 1-3 under ESRS E1, category-level"],
     ["Assurance", "Not required; voluntary", "Not required; jurisdiction may require", "Limited assurance, path to reasonable assurance"],
     ["Timing", "Report publication, commonly annual", "Same period; up to nine months' lag in first year", "Aligned to financial year and in-scope first year"],
     ["Enforcement", "Voluntary; market and customer pressure", "Voluntary unless adopted by a jurisdiction", "Binding EU law; supervisory and infringement consequences"]],
    [2.6 * cm, 4.5 * cm, 5.0 * cm, 6.0 * cm]))
S.append(P("Table 2. Original comparison matrix: GRI, ISSB and CSRD/ESRS on eight design dimensions.", CAP))
S.append(P("4.2 Overlap matrix", H2))
S.append(P(
    "Amber cells indicate partial alignment requiring translation; red cells indicate a genuine conflict requiring separate "
    "work or a documented choice.", SMALL))
S.append(table(
    [["Concept", "GRI / ISSB", "GRI / CSRD", "ISSB / CSRD", "Practical effect"],
     ["Governance and board responsibility", "Aligned", "Aligned", "Aligned", "One governance narrative"],
     ["Strategy and resilience", "Aligned", "Partial", "Aligned", "Translate scenario and transition language"],
     ["Risk management", "Aligned", "Partial", "Aligned", "One risk register, different thresholds"],
     ["Metrics and targets", "Partial", "Partial", "Aligned", "One metric dictionary, different units and baselines"],
     ["Scope 1 and 2 emissions", "Aligned", "Aligned", "Aligned", "One inventory, different boundaries"],
     ["Scope 3 emissions", "Partial", "Partial", "Partial", "Highest duplication; category selection differs"],
     ["Value-chain actions and impacts", "Partial", "Aligned", "Partial", "Customer-specific requests dominate"],
     ["Assurance", "Not required", "Required", "Required", "Assurance attaches to the legal regime, not to ESG reporting"],
     ["Materiality definition", "Conflict", "Conflict", "Conflict", "Cannot be collapsed into one test"],
     ["Reporting location", "Conflict", "Conflict", "Conflict", "Two or three publication channels"]],
    [4.1 * cm, 2.7 * cm, 2.7 * cm, 3.0 * cm, 4.9 * cm]))
S.append(P("Table 3. Overlap matrix: alignment, partial alignment and conflict by concept.", CAP))
S.append(P("4.3 Contradiction points", H2))
S.append(P(
    "<b>(a) Unit of report.</b> GRI assumes a standalone report, IFRS S1/S2 require the general purpose financial report "
    "(with a first-year publication lag of up to nine months), and CSRD requires a statutory sustainability report. One firm "
    "may face three documents, reviewers and deadlines. <b>(b) Materiality.</b> GRI's impact materiality can require disclosure "
    "with no financial effect; IFRS S1 excludes information not reasonably expected to affect prospects; CSRD requires both. "
    "A significant social impact with no financial exposure is in scope for GRI and CSRD but not for IFRS S1. "
    "<b>(c) Value chain.</b> CSRD's value-chain rules are statutory; IFRS S1 requires value-chain information only where it "
    "meets the financial materiality threshold; GRI encourages it without the same boundary. This is the main source of "
    "duplicate supplier questionnaires. <b>(d) Assurance.</b> CSRD requires limited assurance with a path to reasonable "
    "assurance; the ISSB Standards and GRI do not. Assurance cost is therefore a property of the legal regime, not of ESG "
    "reporting as such. <b>(e) Taxonomy and oversight.</b> The EU operates within a legal and supervisory architecture including "
    "the EU Taxonomy; ISSB standards are private baselines adopted by jurisdictions; GRI is a multi-stakeholder standard without "
    "a statutory backstop. <b>(f) Enforcement.</b> CSRD creates statutory consequences for in-scope companies and auditors; "
    "voluntary frameworks rely on reputation and contract. The same supplier can face no direct obligation in one market and "
    "a contractual obligation in another."))
S.append(P("4.4 Design rule for a multinational", H2))
S.append(P(
    "Build one evidence base and publish several views. Governance, strategy, risk management, metrics and targets can be "
    "mapped across all three; scope 1 and 2 can usually come from one inventory; scope 3 and value-chain actions are where "
    "translation fails. Fix the data model and definitions before choosing a format, or the model is rebuilt whenever a "
    "customer changes its questionnaire."))

# ------------------------------------------------------------------ 5
S.append(P("5. Regional divergence and cost evidence", H1))
S.append(P("5.1 Europe: mandatory, double materiality, now narrower", H2))
S.append(P(
    "The EU is the only jurisdiction here with a statutory double-materiality regime. CSRD applies through national "
    "transposition and supervision; ESRS set the content. Omnibus I does not repeal the framework: it narrows the entity-level "
    "population and simplifies standards, with estimated savings of about EUR 4.4 billion per year from scope reduction. For "
    "an SME the legal change matters less than the contractual change: large customers, lenders and investors may still request "
    "ESRS-aligned data outside the directive. The voluntary VSME standard provides a proportionate minimum dataset and is the "
    "low-end benchmark in the Commission's cost model."))
S.append(P("5.2 North America: federal retreat, state persistence", H2))
S.append(P(
    "The SEC adopted climate rules on 6 March 2024 [8], stayed them on 4 April 2024 pending Eighth Circuit review, voted on "
    "27 March 2025 to end its defence [9] and proposed rescission on 29 May 2026 [10]; the rules never took effect. The "
    "Commission estimates per-registrant compliance costs of less than USD 197,000 to over USD 739,000 averaged over ten years, "
    "and rescission savings of about USD 4.9 billion per year; 712 small entities are affected, with one-time savings of "
    "USD 1,101,780 per smaller reporting company, emerging growth company or non-accelerated filer. Those are public-registrant "
    "figures, not SME figures. State rules matter more for suppliers: California's SB 253 covers U.S.-based entities with more "
    "than USD 1 billion in revenue doing business in the state, requiring Scope 1, 2 and from reporting year 2027 Scope 3. "
    "CARB's 2026 analysis estimates USD 265,448 first-year cost per entity for full Scope 1-3 reporting and an ongoing range of "
    "USD 25,600-221,000, while excluding small businesses from the SB 253 thresholds. The result is a two-tier market: no "
    "federal private-sector mandate, but state requirements and customer contracts for large entities, with suppliers pulled "
    "in through procurement."))
S.append(P("5.3 Oceania: statutory reporting for larger entities", H2))
S.append(P(
    "Australia's Treasury Laws Amendment (Financial Market Infrastructure and Other Measures) Act 2024 introduced mandatory "
    "climate disclosures under Chapter 2M of the Corporations Act 2001, with AASB S2 as the mandatory standard and IFRS S2 "
    "as its baseline. Groups report from 1 January 2025 (AUD 500 million revenue, AUD 1 billion assets or 500 employees), "
    "1 July 2026 (AUD 200 million, AUD 500 million, 250 employees) and 1 July 2027 (AUD 50 million, AUD 25 million, "
    "100 employees), with NGER reporters and larger asset owners also captured. Assurance standards ASSA 5000 and the "
    "ASSA 5010 timetable apply. New Zealand's FMC Act regime covers large banks, insurers, listed issuers and scheme managers; "
    "the FMA reviewed 70 first climate statements for periods ended 31 December 2023 to 31 March 2024, and assurance over "
    "GHG emissions became required for periods ending on or after 27 October 2024. October 2025 Cabinet adjustments removed "
    "managed investment scheme managers, with legislation intended in 2026. Neither jurisdiction publishes an SME cost estimate "
    "below the reporting thresholds."))
S.append(P("5.4 Cost estimates for SMEs in the three regions", H2))
S.append(P(
    "Table 4 combines published benchmarks with the author's planning ranges. The EU column is a direct published SME estimate; "
    "the North America and Oceania columns are derived from per-entity benchmarks for larger regulated entities using the "
    "25-100% load factor in section 2.4. They are planning ranges for budgeting, not tax or legal figures.", SMALL))
S.append(table(
    [["Region", "Published benchmark (source)", "First year, 100-249 staff", "Recurring", "Caveat"],
     ["Europe (CSRD/ESRS post-Omnibus plus value-chain requests)",
      "Under 20 staff: EUR 3,500-4,500 / EUR 2,000-2,300 (basic); 20-250: EUR 7,500-12,800 / EUR 3,500-6,000 [6]. Value chain: EUR 1,300 one-off, EUR 2,000 recurring per undertaking [17]",
      "EUR 4,000-12,000", "EUR 2,500-7,000",
      "Only direct SME estimate; minimum dataset plus one or two value-chain responses."],
     ["North America (no federal private mandate; California SB 253 for large entities; customer-driven)",
      "SEC: USD 197,000-739,000 per registrant over ten years [10]. CARB: USD 265,448 first year / USD 25,600-221,000 ongoing for Scope 1-3 [11]. SB 253 excludes small businesses [11]",
      "USD 12,000-60,000", "USD 8,000-35,000",
      "Derived at a 25-100% load factor plus set-up allowance. Not a published SME figure."],
     ["Oceania (Australia cohorts 1-3; NZ large-entity regime; customer-driven below thresholds)",
      "No published SME estimate. Australia thresholds and AASB S2 [12]; NZ 70 statements reviewed, assurance from 27 October 2024 [13]",
      "AUD 18,000-65,000", "AUD 12,000-45,000",
      "Same effort profile as the EU at Australian cost levels. Author estimate; least certain."]],
    [3.1 * cm, 5.2 * cm, 2.6 * cm, 2.3 * cm, 3.8 * cm]))
S.append(P("Table 4. Regional compliance-cost estimates for SMEs; only the EU column is a published SME estimate.", CAP))
S.append(P("5.5 Reading the table", H2))
S.append(P(
    "The ranges are not directly comparable: they embed different regulatory coverage and cost levels. The EU range is "
    "anchored to an official VSME model, North America to per-entity costs for large reporters, and Oceania is an "
    "inference. First-year costs exceed recurring costs by about 1.5-2.5x. A multi-jurisdiction supplier faces one shared "
    "platform plus three adaptations, not the sum of three ranges."))

# ------------------------------------------------------------------ 6
S.append(P("6. SME compliance burden: mechanisms and evidence", H1))
S.append(P("6.1 Who counts as an SME", H2))
S.append(P(
    "An SME here employs fewer than 250 persons and has turnover not exceeding EUR 50 million or a balance sheet total not "
    "exceeding EUR 43 million, consistent with the EU definition used in the analysed instruments. The definition matters "
    "because cost is not linear: fixed controls, assurance and a reporting calendar consume a larger share of a smaller firm's "
    "resources. A 150-employee supplier may be an SME legally but large in a customer's procurement ranking, so customer "
    "thresholds, not legal thresholds, determine obligations."))
S.append(P("6.2 Direct versus indirect obligations", H2))
S.append(P(
    "The EU direct position has changed: after Omnibus I, a firm below 1,000 employees is outside the CSRD's entity scope, and "
    "the simplified rules allow refusal of information beyond voluntary standards. The indirect position has not: large "
    "customers, lenders and investors ask for data, and the asks are not standardised. CEPS/Milieu estimated that an average "
    "EU SME in a large undertaking's value chain spends about EUR 1,300 per undertaking one-off and EUR 2,000 recurring "
    "(0.02% and 0.03% of turnover). The European Parliament's 2024 study [15] estimated CSRD costs of about EUR 4.3 billion "
    "for SMEs in year one and EUR 3.2 billion subsequently, with EUR 53 billion cumulative across three green and digital "
    "instruments. EFRAG estimated the VSME basic module at about EUR 4,000 in year one and half thereafter, from around "
     "15 days of internal work plus limited support. An ICC and Sage survey found 91% of SMEs have heard of measuring "
     "environmental impact but only 14% report regularly; 31% collect data manually, averaging 7.8 hours a month (about "
     "12 working days), and 45% were asked for the same data in different formats."))
S.append(P(

    "Five components dominate: data collection and validation (energy, travel, procurement, waste, factors and boundaries); "
    "systems and integration (questionnaires, spreadsheets, interfaces), which carry most one-off cost; assurance (fees vary "
    "with scope, provider and prior assurance); expertise (coordination, training, advisers); and duplicate effort (reformatting "
    "the same facts). The last is the most visible and least budgeted. The SEC notes costs may not scale with firm size and "
    "that fixed costs fall more heavily on smaller entities. CARB assumes all entities bear full assurance costs and that "
    "about 40% of reporting entities currently obtain third-party assurance, so the non-assured population understates future fees."))
# ------------------------------------------------------------------ 7
S.append(P("7. Ranked mitigation actions", H1))
S.append(P("7.1 Prioritisation criteria", H2))
S.append(P(
    "Actions are ranked on evidence strength, implementation cost, reversibility, jurisdictional neutrality and speed. Actions "
    "that reduce duplicate work rank above actions that improve one report, because duplication is the largest measured cost "
    "driver."))
S.append(P("7.2 Ranked actions", H2))
S.append(table(
    [["#", "Action", "Evidence basis", "Effort", "Horizon"],
     ["1", "Build one mandatory evidence base: data dictionary, source system and owner for emissions, energy, waste, water, social and governance inputs.",
      "Duplicate reporting; 7.8 hours a month manual [14]; one dataset serves all frameworks [1][2][6]", "Medium", "0-3 months"],
     ["2", "Choose one primary framework for the external story (GRI for impact; ISSB for investors) and map every request to it.",
      "GRI 40% vs ISSB 13% of the large-listed sample [4]; CSRD/ESRS statutory in the EU [5]", "Low", "0-3 months"],
     ["3", "Adopt a VSME-like minimum dataset with boundaries, methods and owners documented.",
      "EU model EUR 3,500-4,500 / EUR 7,500-12,800 [6]; EFRAG about EUR 4,000 first year [16]", "Medium", "1-6 months"],
     ["4", "Prioritise Scope 1 and 2; use screened Scope 3 estimates with documented boundaries.",
      "IFRS S2 requires Scope 1-3 with reliefs [1]; CARB cost driven by full Scope 1-3 [11]", "Medium", "3-12 months"],
     ["5", "Create a standard supplier-response pack: one questionnaire per segment, common templates, named contact and service level.",
      "45% asked for the same data in different formats [14]; value-chain cost per undertaking [17]", "Low", "0-3 months"],
     ["6", "Plan assurance early: agree scope, timing and provider; assure only what is assured.",
      "CSRD requires limited assurance, with a path to reasonable [5]; about 40% obtain assurance [11]", "Medium", "3-12 months"],
     ["7", "Automate collection and aggregation: connect metering and procurement data, replace manual spreadsheets.",
      "31% collect manually at 7.8 hours a month [14]; systems carry most one-off cost", "Medium-High", "3-12 months"],
     ["8", "Assign a named coordinator and train a small core team; document the internal effort baseline.",
      "EFRAG: about 15 days of internal work for the basic module [16]", "Low", "0-6 months"],
     ["9", "Negotiate aggregated, industry-level or sampled data with large customers where purpose permits; record the agreement.",
      "Value-chain cost scales with undertakings [17]; procurement asks are the main indirect driver [14]", "Low", "3-12 months"],
     ["10", "Monitor regulatory change and the compliance calendar: Omnibus acts, SEC rescission, California, Australia cohorts 2-3.",
      "Omnibus I in force 18 March 2026 [7]; SEC rescission proposed 29 May 2026 [10]; Australia to 1 July 2027 [12]", "Low", "Ongoing"],
     ["11", "Publish a short accurate statement with explicit scope, method and limitations; avoid unsupported claims.",
      "Fair-presentation and greenwashing risks in reviewed statements [13][15]", "Low", "3-12 months"],
     ["12", "Review costs annually against the planning ranges; re-run the model when customers or thresholds change.",
      "Cost models are scenario-based and scope-sensitive [6][10]", "Low", "Annual"]],
    [0.8 * cm, 5.7 * cm, 5.7 * cm, 2.3 * cm, 2.2 * cm]))
S.append(P("Table 5. Ranked mitigation actions for SMEs, with evidence basis and effort.", CAP))
S.append(P("7.3 Sequencing", H2))
S.append(P(
    "<b>First 90 days:</b> actions 1, 2, 5 and 8. Map every current and expected request, create one data dictionary, agree a "
    "standard response pack and name an owner. Low cost, reversible. <b>Months 3-12:</b> actions 3, 4, 6 and 7. Build the "
    "minimum dataset, measure Scope 1 and 2, prepare for assurance and automate the highest-volume manual collections. Most "
    "one-off cost sits here, so it follows the evidence map. <b>Months 12-24:</b> actions 9-12: negotiate aggregation, publish "
    "an accurate statement and institutionalise annual review. The firm should then answer EU, California and Australian "
    "requests from one evidence base with documented differences."))
S.append(P("8. Limitations, monitoring and conclusion", H1))
S.append(P("8.1 Limitations", H2))
S.append(P(
    "This is a desk study: no SME survey, no compliance interviews, no verified company costs. Evidence is uneven. The EU has "
    "a formal cost model with SME surveys covering more than 4,400 companies in 13 member states; the US has per-entity "
    "estimates for large regulated reporters; Oceania has thresholds and assurance information but no SME cost study. "
    "The Table 4 ranges therefore carry different confidence levels, and Oceania is weakest. Cost models exclude financing, "
    "insurance, management time and staff opportunity cost. The landscape is moving: Omnibus implementation, SEC rescission, "
    "California implementation and Australia's later cohorts."))
S.append(P("8.2 Conclusion", H2))
S.append(P(
    "Global ESG disclosure is not converging on one regime. It is converging on shared concepts and diverging on who must report, "
    "why, where and with what assurance. For a multinational SME the commercial challenge is aggregating requests from customers, "
    "lenders and investors who apply different logics. The evidence supports one evidence base, one primary framework, a "
    "proportionate minimum dataset, priority on Scope 1 and 2, standard supplier responses and early assurance planning. These "
    "actions are cheap relative to repeated reporting and robust to further change because they reduce dependence on any single "
    "standard. The remaining uncertainty is how quickly value-chain requests become as formal as the regimes at their centre."))

# ------------------------------------------------------------------ sources
S.append(P("9. Source list", H1))
S.append(P("All sources are public, dated 2020-2026 and were used at the 4 December 2026 cutoff. Type: A = primary legal/regulatory; "
           "B = standard-setter, official impact assessment or survey; C = derived.", SMALL))
SOURCES = [
    "International Sustainability Standards Board / IFRS Foundation (2023). IFRS S1 General Requirements for Disclosure of Sustainability-related Financial Information and IFRS S2 Climate-related Disclosures. June 2023. https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s1-general-requirements-for-disclosure-of-sustainability-related-financial-information/ [B]",
    "Global Sustainability Standards Board (2021). GRI 1: Foundation 2021; GRI 2: General Disclosures 2021; GRI 3: Material Topics 2021. Effective 1 January 2023. https://www.globalreporting.org/standards/ [B]",
    "Global Sustainability Standards Board (2023). GSSB Work Program 2023-2025, including the March 2022 memorandum of understanding with the IFRS Foundation and the May 2024 biodiversity pilot. https://www.globalreporting.org/media/lnsmxsp0/gri-gssb_workprogram2023-2025-v4update.pdf [B]",
    "Global Reporting Initiative (2025). The State of Sustainability Reporting: Global Trends in the GRI Standards 2025. https://www.globalreporting.org/media/3mohcsbc/gri-state-of-sustainability-reporting.pdf [B]",
    "European Parliament and Council of the European Union (2022). Directive (EU) 2022/2464 on corporate sustainability reporting (CSRD). OJ L 322, 16 December 2022. https://eur-lex.europa.eu/eli/dir/2022/2464/oj [A]",
    "European Commission (2026). SWD(2026) 500 final: impact assessment on the simplification of the CSRD and ESRS, including scope reduction and revised-standard cost estimates. July 2026. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52026SC0500 [A]",
    "European Parliament (2026). Legislative train: Omnibus I, simplification of the CSRD and CSDDD directives, covering the 9 December 2025 political agreement and the 18 March 2026 entry into force. https://www.europarl.europa.eu/legislative-train/package-simplification-business/file-first-omnibus-package-on-sustainability-proposal-amending-csrd-and-csddd [A]",
    "U.S. Securities and Exchange Commission (2024). The Enhancement and Standardization of Climate-Related Disclosures for Investors, Final Rule, Release No. 33-11275, 89 Fed. Reg. 21668 (28 March 2024). https://www.sec.gov/files/rules/final/2024/33-11275.pdf [A]",
    "U.S. Securities and Exchange Commission (2025). SEC Votes to End Defense of Climate Disclosure Rules, Press Release 2025-58 (27 March 2025). https://www.sec.gov/newsroom/press-releases/2025-58 [A]",
    "U.S. Securities and Exchange Commission (2026). SEC Proposes Rescission of Climate-Related Disclosure Rules, Press Release 2026-49 (29 May 2026) and Proposed Rule 33-11421. https://www.sec.gov/newsroom/press-releases/2026-49-sec-proposes-rescission-climate-related-disclosure-rules [A]",
    "California Air Resources Board (2026). Staff Report: California Corporate Greenhouse Gas Reporting and Climate-Related Financial Risk Disclosure Initial Regulation (SB 253), including USD 265,448 first-year and USD 25,600-221,000 ongoing per entity. https://dof.ca.gov/media/docs/forecasting/economics/major-regulations/major-regulations-table/SRIA-253-Reg-final.pdf [A]",
    "Australian Securities and Investments Commission (2024). ASIC urges businesses to prepare for mandatory climate reporting, Media Release 24-205MR. https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2024-releases/24-205mr-asic-urges-businesses-to-prepare-for-mandatory-climate-reporting [A]",
    "Financial Markets Authority of New Zealand (2025). Climate-related Disclosures: Insights from our reviews, based on 70 statements for periods ended 31 December 2023, 31 January 2024 and 31 March 2024. https://www.fma.govt.nz/assets/Reports/Climate-related-Disclosures-Insights-from-our-reviews.pdf [B]",
    "International Chamber of Commerce and Sage (2026). Wiring SMEs into the climate economy: SME data collection, manual reporting and duplicate requests. https://iccwbo.org/wp-content/uploads/sites/3/2026/11/2026_ICC_Sage_Wiring_SMEs_into_the_climate_economy.pdf [B]",
    "European Parliamentary Research Service (2024). Impact of EU legislation on the green and digital transitions: SME costs of about EUR 4.3 billion in year one and EUR 3.2 billion subsequently for CSRD, and EUR 53 billion cumulative across three instruments. Study IPOL_STU(2024)754213. https://www.europarl.europa.eu/RegData/etudes/STUD/2024/754213/IPOL_STU(2024)754213_EN.pdf [B]",
    "European Financial Reporting Advisory Group (2023). Cost-Benefit Analysis of the Voluntary Standard for Sustainability Reporting (VSME), including about EUR 4,000 first-year cost for a smaller preparer. https://www.efrag.org/system/files/sites/webpublishing/Project%20Documents/2309261112573240/EFRAG's%20Cover%20Letter%20and%20Cost%20Benefit%20Analysis%20on%20VSME.pdf [B]",
    "CEPS and milieu (2023). Cost-benefit analysis of the first set of draft European Sustainability Reporting Standards, prepared for EFRAG, including EUR 1,300 one-off and EUR 2,000 recurring per SME undertaking. https://www.ecmi.eu/sites/default/files/ceps_cba_esrs_finalreport.pdf [B]",
]
for i, s in enumerate(SOURCES, 1):
    S.append(P("%d. %s" % (i, s), SMALL))
S.append(Spacer(1, 0.15 * cm))
S.append(P("<b>Note on estimates.</b> Only the EU column of Table 4 reproduces a published SME estimate. The other two "
            "columns are author estimates using the 25-100% load factor in section 2.4; they are not official statistics.", SMALL))

doc.build(S)
print("built", OUT)
