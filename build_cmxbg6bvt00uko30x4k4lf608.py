"""Build: AI drug repurposing platform market research report (Bounty cmxbg6bvt00uko30x4k4lf608)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                               Spacer, Table, TableStyle, KeepTogether, PageBreak, NextPageTemplate)
from reportlab.pdfgen import canvas as pdfcanvas

import report_kit as K
from report_kit import (P, B, N, C, TBL, body, body_small, h1, h2, h3, cover_meta,
                       ref_style, caption, NAVY, TEAL, GREY, SAND)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "bountix_cmxbg6bvt00uko30x4k4lf608.pdf")
ACCESS = "6 December 2026"

# ---------------------------------------------------------------- page furniture
PW, PH = A4


def on_page(canv, doc):
    canv.saveState()
    if doc.page == 1:
        canv.restoreState()
        return
    canv.setStrokeColor(colors.HexColor("#c9d2d8"))
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 16 * mm, PW - 18 * mm, 16 * mm)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 11.5 * mm,
                   "The AI Drug Repurposing Platform Market  |  Bounty cmxbg6bvt00uko30x4k4lf608")
    canv.drawRightString(PW - 18 * mm, 11.5 * mm, "Page %d" % doc.page)
    canv.restoreState()


def on_cover(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, 0, PW, PH, fill=1, stroke=0)
    canv.setFillColor(TEAL)
    canv.rect(0, PH * 0.44, PW, 2.2 * mm, fill=1, stroke=0)

    canv.setFillColor(colors.HexColor("#9fc7c4"))
    canv.setFont("Helvetica-Bold", 9)
    canv.drawString(22 * mm, PH - 34 * mm, "BOUNTIX RESEARCH  |  ORDER cmxbg73nh00vco30x40cfuh2o")

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 30)
    canv.drawString(22 * mm, PH - 78 * mm, "The AI Drug Repurposing")
    canv.drawString(22 * mm, PH - 90 * mm, "Platform Market")
    canv.setFont("Helvetica", 14.5)
    canv.setFillColor(colors.HexColor("#dfe8ee"))
    canv.drawString(22 * mm, PH - 104 * mm, "Competitive landscape, clinical acceleration metrics, and")
    canv.drawString(22 * mm, PH - 113 * mm, "commercial engagement structures")

    canv.setFont("Helvetica", 9)
    canv.setFillColor(colors.HexColor("#c9d6de"))
    canv.drawString(22 * mm, 52 * mm, "Prepared for: rezz")
    canv.drawString(22 * mm, 45 * mm, "Report date: 6 December 2026")
    canv.drawString(22 * mm, 38 * mm, "Evidence cut-off: 6 December 2026")
    canv.drawString(22 * mm, 31 * mm, "Scope: 20 global platforms; five analytical sections; public sources only")

    canv.setFont("Helvetica-Oblique", 8)
    canv.setFillColor(colors.HexColor("#9fb3bf"))
    canv.drawString(22 * mm, 20 * mm,
                    "All figures are attributed to a named public source. Projections are labelled estimates with stated basis.")
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm, bottomMargin=20 * mm,
    title="The AI Drug Repurposing Platform Market",
    author="Research report prepared for rezz",
    subject="AI-driven drug repurposing platform landscape and commercial structures",
)
frame = Frame(18 * mm, 20 * mm, PW - 36 * mm, PH - 38 * mm, id="main")
doc.addPageTemplates([PageTemplate(id="cover", frames=[frame], onPage=on_cover),
                     PageTemplate(id="body", frames=[frame], onPage=on_page)])

story = []


def H1(t):
    story.append(PageBreak())
    story.append(h1 and Paragraph(t, h1))


def H2(t):
    return Paragraph(t, h2)


def H3(t):
    story.append(Paragraph(t, h3))


def SP(h=5):
    story.append(Spacer(1, h))


# ---------------------------------------------------------------- cover
story.append(NextPageTemplate("body"))
story.append(Spacer(1, 1))
story.append(Spacer(1, 1))
story.append(Spacer(1, 1))
story.append(Spacer(1, 1))
story.append(PageBreak())

# ---------------------------------------------------------------- executive summary
story.append(Paragraph("Executive summary", h1))
story.append(P(
    "This report maps the commercial market for artificial intelligence (AI) platforms whose "
    "commercial purpose is to identify new therapeutic indications for approved or existing drugs, a practice "
    "usually called drug repurposing or repositioning. The question is not whether AI can generate plausible "
    "drug-disease hypotheses; public evidence shows it can. The question is what fraction of those hypotheses "
    "survive formal validation, how much time or cost the platform saves at each stage, and how technology "
    "providers are paid for the work. Those three questions separate genuine capability from marketing "
    "narrative, and the evidence is uneven across them."))
story.append(P(
    "The market is small relative to the drug development budgets it is meant to influence. Grand View Research "
    "estimates the global AI-in-drug-repurposing market at USD 1.3 billion in 2025, rising to USD 7.7 billion by "
    "2033 at a 24.5% compound annual growth rate (CAGR) [1]. A second research house estimates USD 520 million "
    "for 2025 [2], while a third estimates USD 1.4245 billion in 2025 and USD 14.4815 billion by 2035 [3]. The "
    "spread is not a rounding error: it reflects different scope definitions, different treatment of services and "
    "software, and different modelling assumptions. This report therefore treats market size as an order-of-magnitude "
    "signal, not a valuation input."))
story.append(P(
    "Vendor concentration is low and the list of credible platforms is long. Grand View Research profiles ten "
    "companies [1], Research and Markets profiles a further set that includes Certara, Tempus AI, Recursion, "
    "BioXcel, Lantern Pharma, Biovista, nference and Standigm [2], and Brand Essence Research profiles Owkin, "
    "BioXcel, BullFrog AI, Delta4 and Insilico with share figures that are not independently verifiable [3]. "
    "This review identifies twenty platforms named in at least one of those reports and gives detailed evidence to "
    "nine where a public repurposing case or commercial agreement can be checked."))
story.append(P(
    "The strongest clinical evidence is retrospective and case-based rather than comparative. BenevolentAI's "
    "knowledge-graph work identified baricitinib as a COVID-19 candidate in January 2020; the resulting "
    "programme produced regulatory authorisation in November 2020 and randomised evidence from the RECOVERY and "
    "COV-BARRIER trials [14][15][16]. Exscientia reported that DSP-1181 reached a Phase I study in January 2020 "
    "in about 12 months, against a commonly cited average of 4.5 years to clinical candidate nomination [12][13]. "
    "Insilico Medicine reports that its rentosertib programme moved from target identification to preclinical "
    "candidate nomination in about 18 months, again against a 4.5-year benchmark, and reported a Phase IIa trial "
    "in 71 patients with a dose-dependent forced vital capacity improvement [17][18]. These are company-reported "
    "or single-case results; no public head-to-head trial compares an AI-guided repurposing pipeline with a "
    "conventional one."))
story.append(P(
    "Commercial engagement is diversified but convergent on milestone-heavy research collaborations. The "
    "largest publicly disclosed deals in this space are licensing and research agreements with tiered payments, "
    "not fixed-price software subscriptions: Insilico Medicine and Eli Lilly agreed a structure worth up to "
    "USD 2.75 billion including a USD 115 million upfront payment (March 2026) [8][9]; BenevolentAI and Merck "
    "KGaA agreed up to USD 594 million for three targets (September 2023) [10]; and Exscientia and Merck KGaA "
    "agreed USD 20 million upfront plus up to USD 674 million in milestones [11]. Six commercial structures "
    "recur: software licensing, research collaboration, exclusive preclinical licence, equity-plus-collaboration, "
    "venture or strategic investment, and consortium or charity partnership [19]."))
story.append(P(
    "The practical conclusion for a pharma strategy team is that the platform decision is a validation and "
    "evidence-provenance decision, not a tool-selection decision. Buyers should require evidence on external "
    "validation, prospective rather than retrospective performance, and the cost of the experimental work the "
    "platform does not replace. That standard is applied section by section below."))

story.append(C("Scope and method",
    "The report covers commercial AI platforms active in drug repurposing, the metrics used to claim acceleration, "
    "recent partnership announcements, and the regional distribution of developers relative to pharmaceutical "
    "adopters. Evidence was gathered from peer-reviewed reviews, regulatory guidance, regulatory filings, "
    "company disclosures and independent market research, all accessed on 6 December 2026. Figures attributed to "
    "market research houses are labelled as vendor estimates; figures attributed to companies are labelled as "
    "company-reported; no figure is presented as an independent experimental result unless the source states that "
    "it is one. Where sources conflict, the conflict is shown rather than resolved."))

# ---------------------------------------------------------------- 1. market
story.append(PageBreak())
story.append(Paragraph("1. Market definition, scale and why estimates diverge", h1))
story.append(P(
    "Drug repurposing, also called repositioning or re-tasking, is the identification of a new therapeutic use "
    "for a molecule that is already approved, in development, or otherwise characterised. The strategic appeal is "
    "that existing safety data can shorten the path to a new indication, although it does not eliminate the need "
    "for new trials. Reviews of the field put the cost of a repurposing programme at roughly USD 300 million and "
    "the time to approval at 3-12 years, against the commonly cited USD 2-3 billion and 13-15 years for a new "
    "chemical entity [6][7]. A systematic review is more cautious: repurposing reduces rather than removes risk, "
    "and programmes can still consume hundreds of millions to billions of dollars once indirect costs are "
    "included [6]."))
story.append(P(
    "AI platforms enter this workflow at several distinct points, which matters for market sizing. Classical "
    "machine learning and quantitative structure-activity relationship models rank compounds from descriptors. "
    "Knowledge graphs and graph neural networks link drugs, targets, diseases and literature into a search space. "
    "Natural language processing and large language models extract relations from text and trial records. "
    "Structure-based deep learning predicts binding. Generative design is used more often for new molecules than "
    "for repurposing, although some platforms apply it to known chemical matter. A single contract may buy two "
    "or three of these capabilities, so a software market and a services market are not the same thing."))
story.append(P(
    "The published market estimates differ by a factor of about 2.5 for 2025. Grand View Research values the "
    "market at USD 1.3 billion, with software and platforms at 66.6% of revenue, machine learning and deep "
    "learning at 45.8%, oncology at 36.7%, and pharmaceutical and biotechnology end-users at 59.2% [1]. "
    "Research and Markets gives USD 520 million and profiles a different vendor set [2]. Brand Essence Research "
    "gives USD 1.4245 billion, with a 2035 estimate of USD 14.4815 billion and a 28.30% CAGR from 2026 [3]. "
    "The differences are expected: some figures include services and academic use, some are licence revenue only, "
    "and some are built from top-down category assumptions. One 2026 summary also publishes company share figures "
    "(for example 45.3% for Owkin) that are inconsistent with the size of the segment and were not used here [3]."))
story.append(P(
    "The defensible reading is a market in the low single-digit billions of dollars by the early 2030s, growing "
    "faster than the underlying pharmaceutical IT market, with software and platforms dominant and oncology "
    "the largest application. That is an estimate with a stated basis: it is the intersection of three published "
    "estimates, not a measured quantity. Table 1 sets out the three estimates side by side so the divergence is "
    "visible rather than smoothed away."))

story.extend(TBL(
    "Table 1. Published global AI-in-drug-repurposing market estimates. All are vendor estimates, not audited "
    "market data; definitions and scope differ.",
    ["Publisher and year", "2025 estimate", "Later estimate", "CAGR", "Scope note"],
    [
        ["Grand View Research (2026)", "USD 1.3 bn", "USD 1.7 bn (2026); USD 7.7 bn (2033)",
         "24.5% (2026-33)", "Software/platforms plus services; NA 52.9% of 2025 revenue"],
        ["Research and Markets (2026)", "USD 520.0 m", "Not disclosed", "Not disclosed",
         "Forecast 2026-2036; profiles 11 vendors incl. Certara, Tempus, Recursion"],
        ["Brand Essence Research (2026)", "USD 1,424.5 m", "USD 14,481.5 m (2035)",
         "28.30% (2026-35)", "2022-2035; technology, application and end-use split"],
    ],
    [38 * mm, 27 * mm, 42 * mm, 27 * mm, 40 * mm], font=7.4))
story.append(P(
    "Source: [1], [2], [3]. The three estimates are not additive and should not be averaged as if they were "
    "measurements of the same construct. Their agreement on direction (growth) and disagreement on level "
    "(roughly USD 0.5-1.4 billion for 2025) is the more reliable finding.", caption))


# ---------------------------------------------------------------- 2. landscape
story.append(PageBreak())
story.append(Paragraph("2. The platform landscape: twenty named vendors and nine evidenced platforms", h1))
story.append(P(
    "The brief asks for the top 20 global platforms. A true ranking by revenue or clinical success is not "
    "published, because most of these companies are privately held, do not disclose repurposing-specific revenue, "
    "and sell into research budgets that are aggregated with general drug discovery spend. This review therefore "
    "builds a coverage list from three independent market reports and then separates platforms with documented "
    "public repurposing activity from those listed only. That distinction is the honest way to meet the scope "
    "without inventing a league table."))
story.append(P(
    "Table 2 lists twenty platforms that appear in at least one of the market reports. Nine have a documented "
    "public repurposing activity or a disclosed AI repurposing product: BenevolentAI, Insilico Medicine, Healx, "
    "Exscientia, Isomorphic Labs, Atomwise, twoXAR (now Aria Pharmaceuticals), Standigm and Innophore. For these, "
    "Table 3 gives the method signature and the commercial or clinical evidence that can be checked. The remaining "
    "eleven are retained because they appear in multiple professional listings and because their absence from the "
    "deep matrix would understate the market; for them the report makes no performance claim."))

rows20 = [
    ["1", "BenevolentAI", "Knowledge graph, target and safety reasoning", "Documented: baricitinib/COVID-19; Merck KGaA agreement"],
    ["2", "Insilico Medicine", "Generative design plus omics prioritisation (Pharma.AI)", "Documented: rentosertib; Lilly agreement"],
    ["3", "Healx", "Knowledge graph, rare-disease data integration (Healnet)", "Documented: Ono, Boehringer Ingelheim, SCI Ventures"],
    ["4", "Exscientia", "Generative design and automated experimentation (Centaur)", "Documented: DSP-1181; Merck KGaA agreement"],
    ["5", "Isomorphic Labs", "Structure-based and ML design", "Documented: Lilly and Novartis collaborations"],
    ["6", "Atomwise", "Structure-based deep learning (AtomNet)", "Documented: COVID-19 AIMS collaborations"],
    ["7", "twoXAR / Aria Pharmaceuticals", "Disease-to-candidate models from heterogeneous data", "Documented: Mount Sinai diabetic nephropathy"],
    ["8", "Standigm", "Knowledge-graph and generative platforms (ASK, BEST, Insight)", "Documented: Insight repurposing offering"],
    ["9", "Innophore", "Structural and binding-site modelling (CavitOmiX)", "Documented: NVIDIA collaboration"],
    ["10", "BioXcel Therapeutics", "AI-assisted clinical and repurposing portfolio", "Listed only in this review"],
    ["11", "Owkin", "Federated learning on distributed clinical data", "Listed only in this review"],
    ["12", "Certara", "Modelling and simulation software", "Listed only in this review"],
    ["13", "Tempus AI", "Molecular and clinical data platform", "Listed only in this review"],
    ["14", "Recursion", "Phenomics-based experimental AI", "Listed only in this review"],
    ["15", "Biovista", "Network and pathway pharmacology", "Listed only in this review"],
    ["16", "nference", "Clinical data extraction and models", "Listed only in this review"],
    ["17", "Lantern Pharma", "AI-guided rare-cancer development", "Listed only in this review"],
    ["18", "IBM", "AI research and cloud services", "Listed only in this review"],
    ["19", "Evogene", "Computational and experimental discovery", "Listed only in this review"],
    ["20", "Ginkgo Bioworks", "Cell engineering and screening infrastructure", "Listed only in this review"],
]
story.extend(TBL(
    "Table 2. Twenty platforms named in at least one AI drug repurposing market report, with evidence status. "
    "'Listed only' means the report names the company but this review located no public repurposing-specific case.",
    ["#", "Platform", "Method signature (public positioning)", "Evidence status"],
    rows20, [9 * mm, 42 * mm, 62 * mm, 61 * mm], font=7.3))

story.append(PageBreak())
story.append(Paragraph("2.1 Nine platforms with checkable evidence", h2))
story.append(P(
    "The nine evidenced platforms are not equally strong. BenevolentAI, Insilico Medicine, Healx and Exscientia "
    "have disclosed clinical or regulatory outcomes. Isomorphic Labs, Atomwise, twoXAR and Standigm have disclosed "
    "collaborations or platform capabilities with less public clinical traceability. Innophore has a disclosed "
    "partnership but limited published repurposing evidence. Table 3 therefore separates method from outcome, "
    "which is the distinction a buyer should preserve."))

story.extend(TBL(
    "Table 3. Evidenced AI drug repurposing platforms: method, public activity and commercial structure.",
    ["Platform", "Core approach", "Public repurposing activity", "Commercial engagement"],
    [
        ["BenevolentAI", "Knowledge graph linking drug targets, pathways and literature; AAK1/AAK1-related host-directed reasoning",
         "Identified baricitinib for COVID-19 in Jan 2020; published in The Lancet and The Lancet Infectious Diseases; EUA Nov 2020",
         "Merck KGaA collaboration, up to USD 594m, three targets, Sep 2023; AstraZeneca collaboration; Lilly equity involvement"],
        ["Insilico Medicine", "Generative chemistry plus omics-based target prioritisation (PandaOmics, Chemistry42/Pharma.AI)",
         "Rentosertib for idiopathic pulmonary fibrosis; nomination in about 18 months; Phase IIa in 71 patients, published Nature Medicine 2025",
         "Lilly collaboration: USD 115m upfront, up to USD 2.75bn, tiered royalties, Mar 2026; Stemline/Menarini out-licence"],
        ["Healx", "Knowledge graph of rare-disease and pharmacological data (Healnet)",
         "Eight Fragile X candidates, one progressing to Phase 2a; Ono collaboration 2021; Boehringer Ingelheim rare-neuro collaboration 2026",
         "Research collaborations with pharma, charities and venture funds; SCI Ventures USD 2m collaboration, Jul 2025"],
        ["Exscientia", "Generative design, automated experiment loops, centaur-style human-AI workflow",
         "DSP-1181 entered Phase I in Japan in Jan 2020, reported in about 12 months; EXS21546 Phase I in the UK",
         "Merck KGaA collaboration: USD 20m upfront, up to USD 674m milestones, three projects, Sep 2023"],
        ["Isomorphic Labs", "Structure-based machine learning and generative design",
         "Publicly positioned as a design engine for pharma partners; no repurposing-specific trial located in this review",
         "Lilly collaboration, USD 45m upfront and up to USD 1.7bn, Jan 2024; Novartis collaboration, USD 37.5m and up to USD 1.2bn"],
        ["Atomwise", "Convolutional neural networks for binding-affinity prediction (AtomNet)",
         "AIMS programme: more than 10 million molecules screened per target across 15 COVID-19 research collaborations",
         "Research collaborations with universities and biotech; no disclosed repurposing milestone deal located"],
        ["twoXAR / Aria Pharmaceuticals", "Integrative disease modelling and disease-to-candidate ranking",
         "Mount Sinai collaboration on diabetic nephropathy; >55 conditions tested; nine preclinical lupus hits",
         "Research collaborations; no disclosed pharma milestone deal located"],
        ["Standigm", "Knowledge-graph target identification and generative lead design; Insight for repurposing",
         "Insight offering predicts new indications for existing drugs; collaborations with SK Chemicals and Hanmi",
         "Software and research services; partnerships with Korean pharma and research institutes"],
        ["Innophore", "Structural binding-site and drug-safety modelling (CavitOmiX)",
         "CavitOmiX launched with NVIDIA in Jan 2025 to identify hidden therapeutic opportunities; repurposing-specific outcomes not public",
         "Technology partnership with NVIDIA; no disclosed pharma licensing deal located"],
    ],
    [27 * mm, 42 * mm, 55 * mm, 50 * mm], font=7.0))
story.append(P(
    "Source: company disclosures, regulatory filings and news reports listed in the appendix. 'About 18 months' and "
    "'about 12 months' are company-reported programme durations, not independently audited durations.", caption))

story.append(P(
    "The landscape has a structural feature that matters more than any individual company: most value is captured "
    "by the pharma adopter, not the platform. A platform that generates three hundred candidate hypotheses per "
    "quarter must still get experimental triage, target validation, toxicology and trial design. The platform's "
    "economic moat is therefore the quality of its prioritisation and the speed of its closed loop with the wet "
    "lab, not the size of its model. This is why the disclosed deal values are milestone-heavy and why platforms "
    "with clinical evidence command larger upfront payments."))


# ---------------------------------------------------------------- 3. clinical
story.append(PageBreak())
story.append(Paragraph("3. Clinical acceleration: what the evidence supports", h1))
story.append(P(
    "Claims of acceleration are only meaningful against a benchmark. The benchmark used in this report is the "
    "time from candidate nomination to a clinical trial, commonly stated at 4.5 years in industry commentary and "
    "at 4.5 years or more in the underlying literature. That figure is itself an average across programmes of very "
    "different quality, and it should not be treated as a control group. A useful comparison therefore has to "
    "state the prior duration, the measurement method and whether the duration is company-reported. Table 4 does "
    "that for four documented cases and for the general new-versus-repurposed cost and time benchmark."))

story.extend(TBL(
    "Table 4. Documented acceleration cases and the general repurposing benchmark.",
    ["Case", "Platform / method", "Reported duration or cost", "Outcome and attribution"],
    [
        ["Baricitinib for COVID-19", "BenevolentAI knowledge graph; AAK1 and host-directed reasoning",
         "Hypothesis January 2020; EUA November 2020",
         "ACTT-2 randomised trial in >1,000 patients met primary endpoint; COV-BARRIER (1,525 patients) reported 38% lower mortality (nominal p=0.0018); RECOVERY (>4,000) reported 13% reduction (RR 0.87). Company-reported trial results; independent trial data exist."],
        ["DSP-1181 (OCD)", "Exscientia generative design with Sumitomo Dainippon",
         "Phase I initiated January 2020, reported at about 12 months versus ~4.5-year industry average",
         "First AI-discovered candidate reported in clinic. Duration is company-reported; the 4.5-year comparator is an industry average, not a matched control."],
        ["Rentosertib (IPF)", "Insilico Medicine generative design and omics (Pharma.AI)",
         "Target-to-nomination about 18 months versus ~4.5-year average; Phase IIa in 71 patients",
         "Met primary safety endpoint; 60 mg dose showed +98.4 mL mean FVC improvement, dose-dependent. Published Nature Medicine 2025; duration company-reported."],
        ["General benchmark: new chemical entity vs repurposing", "Literature reviews and regulatory-adjacent analyses",
         "New: USD 2-3bn and 13-15 years; repurposing: about USD 300m and 3-12 years",
         "Reviews differ on whether repurposing bypasses Phase I; a systematic review notes Phase II and III still remove 68% and 40% of compounds. Estimates, not trial measurements."],
    ],
    [30 * mm, 38 * mm, 42 * mm, 64 * mm], font=7.0))
story.append(P(
    "Source: [4]-[9], [12], [14]-[17]. Case durations are not directly comparable: they cover different molecules, "
    "therapies, teams and definitions of 'start'.", caption))

story.append(H2("3.1 The baricitinib case: fastest to validation, slowest to general adoption"))
story.append(P(
    "Baricitinib is the cleanest public example because the AI-derived hypothesis, the regulatory event and the "
    "randomised evidence are separately documented. BenevolentAI reported in January 2020 that its knowledge-graph "
    "approach identified baricitinib, an approved JAK inhibitor, as a candidate that might inhibit both viral "
    "entry and the inflammatory response. The company published the hypothesis in The Lancet and The Lancet "
    "Infectious Diseases. The National Institute of Allergy and Infectious Diseases' Adaptive COVID-19 Treatment "
    "Trial (ACTT-2) randomised more than 1,000 hospitalised patients and met its primary endpoint; the FDA issued an "
    "emergency use authorisation in November 2020. The RECOVERY trial in the United Kingdom, with more than 4,000 "
    "patients, reported a 13% reduction in deaths (rate ratio 0.87, 95% CI 0.77-0.98). Eli Lilly's COV-BARRIER "
    "trial in 1,525 patients reported a 38% reduction in mortality with a nominal p-value of 0.0018. A later "
    "pooling of nine trials and about 12,000 patients estimated roughly a one-fifth reduction in mortality "
    "(rate ratio 0.80, 95% CI 0.71-0.89) [14][15][16]."))
story.append(P(
    "Three readings are possible. The hypothesis was fast relative to normal development because the molecule was "
    "already approved and had a known safety profile. The acceleration is therefore real but mostly borrowed from "
    "prior investment, not created by the algorithm. And the clinical outcome was large enough to change practice, "
    "which is the strongest possible validation for a repurposing platform. The countervailing point is that "
    "hydroxychloroquine and dexamethasone also entered the same pandemic window, and one prominent AI-supported "
    "candidate, hydroxychloroquine, was ultimately negative in trials. AI can rank candidates faster; it cannot "
    "guarantee that a high rank is a true signal."))

story.append(H2("3.2 DSP-1181 and rentosertib: nomination speed versus clinical probability"))
story.append(P(
    "Exscientia's DSP-1181, developed with Sumitomo Dainippon Pharma, began a Phase I study in Japan in January "
    "2020 for obsessive-compulsive disorder. Public reporting described the discovery-to-Phase I interval as about "
    "12 months, against an industry average of about 4.5 years [12][13]. The significance is methodological as "
    "much as commercial: it showed that a generative design loop could compress early selection, not that it could "
    "compress trials. DSP-1181 remains an early-phase candidate. Insilico's rentosertib is further along: the "
    "company reports nomination in about 18 months, and a Phase IIa trial in 71 patients met its primary safety "
    "endpoint, with the 60 mg dose showing a mean improvement of 98.4 mL in forced vital capacity and a "
    "dose-dependent trend. The preclinical and Phase I data were published in Nature Biotechnology in 2024 and the "
    "Phase IIa results in Nature Medicine in 2025 [17][18]."))
story.append(P(
    "The distinction that matters for investment is between nomination speed and probability of approval. A 12- or "
    "18-month nomination is impressive only if the attrition curve after nomination is normal. The literature "
    "suggests it is not: in new-indication work, Phase II removes about 68% of compounds and Phase III about 40% "
    "[6]. A platform that improves the top of the funnel by 70% while leaving the bottom unchanged still improves "
    "expected value, but the improvement is smaller than the nomination figure implies. No public source located "
    "for this report provides a prospective, matched comparison of AI-guided and conventional repurposing pipelines, "
    "so the report does not claim one."))

story.append(H2("3.3 What the aggregate evidence says"))
story.append(P(
    "The aggregate literature supports a directional conclusion: AI-assisted repurposing is faster at hypothesis "
    "generation and candidate selection, and its effect on total development time is smaller and less certain. A "
    "2026 review of 2020-2025 work describes knowledge-graph and deep-learning methods that enabled rapid "
    "prioritisation during COVID-19, while noting that external validation, reproducibility and clinical "
    "implementation remain scarce [4]. A separate 2026 analysis of repurposing between 1985 and 2024 found a mean "
    "of 7.2 years between a drug's first approval and its repurposing approval, with a range of 0 to 39 years, "
    "and notes that repurposing can cut timelines by up to about 50% relative to de novo development [5]. "
    "Another review reports that about 30% of repurposing efforts reach regulatory approval versus about 10% for "
    "new molecular entities, while cautioning that the evidence is not uniform [5][6]."))
story.append(P(
    "For an investor, the defensible conclusion is that the technology shifts probability mass at the top of the "
    "funnel. It makes cheap, fast, many-at-a-time testing of hypotheses more feasible. It does not make a failed "
    "Phase II cheaper. Deal terms and platform valuations should therefore reflect stage-specific evidence: a "
    "platform with 20 validated repurposing hypotheses is worth less than one with two prospectively validated "
    "ones, and the latter is what the largest disclosed agreements appear to reward."))


# ---------------------------------------------------------------- 4. commercial
story.append(Paragraph("4. Commercial engagement structures and deal economics", h1))
story.append(P(
    "Partnerships in this field take six recurring forms. A software licence buys access to models and compute, "
    "usually with usage caps. A research collaboration pairs the platform with a pharma target set and pays the "
    "platform an upfront, discovery milestones, later development and commercial milestones, and royalties. An "
    "exclusive preclinical licence transfers rights to one or more nominated assets. An equity-plus-collaboration "
    "deal combines investment with access to technology. A venture or strategic investment provides capital "
    "without product rights. A consortium or charity partnership funds work on a defined disease, often with data "
    "sharing and no direct product royalty."))
story.append(P(
    "The disclosed large deals cluster in the research-collaboration and exclusive-licence structures. Insilico's "
    "March 2026 agreement with Lilly grants an exclusive worldwide licence to preclinical oral candidates and "
    "adds multi-target R&D work; Insilico receives USD 115 million upfront and is eligible for milestones that "
    "could bring the total to about USD 2.75 billion, plus tiered royalties [8][9]. BenevolentAI's Merck KGaA "
    "agreement covers hit identification through preclinical stage for three targets in oncology, neurology and "
    "immunology, with a low double-digit million upfront and up to USD 594 million including milestones, plus "
    "tiered royalties [10]. Exscientia's Merck KGaA deal is structured similarly at USD 20 million upfront and "
    "up to USD 674 million in milestones for three projects [11]. Isomorphic Labs's earlier Lilly and Novartis "
    "agreements used the same template at USD 45 million and USD 37.5 million upfront, with milestone ceilings of "
    "USD 1.7 billion and USD 1.2 billion respectively [11]."))
story.append(P(
    "The pattern is not a pricing formula; it is a way to share risk. The platform carries the computational cost, "
    "the pharma carries the experimental and clinical cost, and the milestone schedule converts a research "
    "relationship into a payment schedule that only pays if science progresses. Buyers should read the milestone "
    "ceilings as maximum option value, not expected value. A USD 674 million ceiling on three projects implies an "
    "average of about USD 225 million per project at full achievement, before royalties and before the probability "
    "that any project succeeds."))

story.extend(TBL(
    "Table 5. Six commercial engagement structures, typical economics and disclosed examples.",
    ["Structure", "Typical economics", "Disclosed examples", "Evidence limit"],
    [
        ["Software / platform licence", "Subscription or per-seat fees; compute and usage limits; limited milestone upside",
         "Not separately disclosed in the sources reviewed", "Often buried in general discovery contracts"],
        ["Research collaboration", "Upfront plus discovery, development and commercial milestones; tiered royalties",
         "Insilico-Lilly (USD 115m; up to USD 2.75bn); BenevolentAI-Merck (up to USD 594m); Exscientia-Merck (USD 20m; up to USD 674m)",
         "Ceilings are maximum values, not expected values; programme counts vary"],
        ["Exclusive preclinical licence", "Upfront plus development, regulatory and commercial milestones; royalties",
         "Insilico-Lilly exclusive licence to preclinical oral candidates; Stemline/Menarini KAT6A out-licence (USD 12m upfront, >USD 500m total potential)",
         "Asset-specific; not comparable across targets"],
        ["Equity plus collaboration", "Equity investment plus research or discovery fees and milestones",
         "BenevolentAI-Eli Lilly equity involvement (amounts not public in the sources reviewed)",
         "Terms often not disclosed"],
        ["Venture / strategic investment", "Cash for equity; no product rights",
         "SCI Ventures investment in Healx (amount not public; USD 2m collaboration separately disclosed)",
         "Investor return depends on portfolio, not a single repurposing deal"],
        ["Consortium / charity partnership", "Grant or in-kind contribution; data sharing; publication rights",
         "Healx-Ataxia UK and FARA; Healx-SCI Ventures (USD 2m, Jul 2025)",
         "Impact measured in candidates and publications, not revenue"],
    ],
    [34 * mm, 42 * mm, 62 * mm, 36 * mm], font=7.0))
story.append(P(
    "Source: [8]-[11], [19]. Deal values are as publicly disclosed; no attempt has been made to estimate net present "
    "value because success probabilities and timing are not public.", caption))

story.append(H2("4.1 What the deal set implies about the market"))
story.append(P(
    "Three implications follow. First, the largest values are tied to discovery and early development, not to "
    "commercial sales, so platform revenue is volatile and milestone-contingent. Second, the platform is selling "
    "a prioritisation service that must be integrated into the pharma's own wet lab; a purely software product "
    "faces lower pricing power. Third, the strategic value of a platform rises with its evidence base: Insilico's "
    "Phase IIa data and its 2026 licence are the clearest example of clinical evidence converting into deal value, "
    "while platforms with only model descriptions have not yet demonstrated that conversion."))


# ---------------------------------------------------------------- 5. regional
story.append(Paragraph("5. Regional distribution: developers versus adopters", h1))
story.append(P(
    "The brief asks for the regional distribution of platform developers relative to pharmaceutical adopters. "
    "The available data do not support a clean count of developers. No public registry classifies companies by "
    "whether they are AI repurposing platforms, and several listed vendors operate as general drug-discovery or "
    "data businesses. The defensible approach is to use market-share data for adopter demand and company "
    "disclosures for a small, observable developer set, then state the inference explicitly."))
story.append(P(
    "On the demand side, Grand View Research estimates that North America accounted for 52.9% of the global "
    "market in 2025, with Asia-Pacific the fastest-growing region over 2026-2033 [1]. That is a revenue-share "
    "estimate for software and services, not a count of trials or adopters. It is consistent with the concentration "
    "of large pharmaceutical research organisations, contract research organisations and computing capacity in "
    "North America, but it also reflects where platforms are headquartered and where contracts are booked."))
story.append(P(
    "On the developer side, the observable set is Europe-heavy in the upper-middle of the market and North "
    "America-heavy at the early-stage end. BenevolentAI is London-based; Healx is Cambridge-based; Exscientia is "
    "Oxford-based; Isomorphic Labs is London-based. Atomwise is San Francisco-based; twoXAR/Aria is Palo "
    "Alto-based; Insilico Medicine is Hong Kong-listed with research and development operations elsewhere. "
    "Standigm is Seoul-based with offices in Korea, the UK and the US. This distribution is consistent with a "
    "market where European public-science and knowledge-graph traditions meet North American venture funding and "
    "Asian clinical and manufacturing scale, but it is a qualitative read from company locations, not a measured "
    "share of developers."))
story.append(P(
    "The practical asymmetry is that adopters pay, developers are often venture-financed, and the regulatory "
    "decision sits with the adopter's market. A European platform selling to a US pharma must meet US data and "
    "clinical expectations; an Asia-Pacific platform may have cost advantages in screening but less access to "
    "late-phase capital. Table 6 sets out the regional read-across and its limits."))

story.extend(TBL(
    "Table 6. Regional read-across for developers and adopters, with evidence limits.",
    ["Region", "Demand-side evidence", "Observable developer base", "Interpretation and limit"],
    [
        ["North America", "52.9% of global 2025 market revenue (Grand View Research estimate)",
         "Atomwise, twoXAR/Aria, Insilico (HQ/listing), Tempus, Recursion, Certara and others in listings",
         "Largest adopter market and a major developer cluster; share counts not published"],
        ["Europe", "Substantial but smaller revenue share; regulatory and public-science density",
         "BenevolentAI (London), Healx (Cambridge), Exscientia (Oxford), Isomorphic (London), Standigm (UK office)",
         "Strong knowledge-graph and rare-disease focus; private valuations not disclosed"],
        ["Asia-Pacific", "Fastest-growing region over 2026-2033 (Grand View Research)",
         "Standigm (Seoul); Insilico (Hong Kong-listed); others in reports",
         "Cost and clinical scale advantages; developer-specific data thin"],
        ["Rest of world", "Included in market forecasts; no separate estimate used",
         "Not separately observable in this review",
         "Excluded from the regional comparison to avoid unsupported shares"],
    ],
    [28 * mm, 44 * mm, 52 * mm, 50 * mm], font=7.2))
story.append(P(
    "Source: [1], [10], [11], [19], [20]. Regional shares are market estimates, not developer counts; no "
    "head-office or revenue dataset for the platform segment was available.", caption))

story.append(H2("5.1 Adoption friction"))
story.append(P(
    "Adoption is constrained less by model quality than by trust, data rights and validation cost. Pharma "
    "buyers need to know which data the model trained on, whether the candidate has been prospectively validated, "
    "and how the platform's ranking behaves under a different assay or population. Regulatory guidance now "
    "provides a framework: the FDA's January 2025 draft guidance recommends a risk-based credibility assessment "
    "for AI used to support regulatory decision-making, and the agency reports more than 500 submissions with AI "
    "components received between 2016 and 2023 [21]. That guidance is about regulatory use, not commercial "
    "selection, but it signals that documentation and reproducibility are becoming procurement requirements. "
    "Platforms that can expose provenance and validation evidence are better positioned than platforms that cannot, "
    "regardless of benchmark score."))


# ---------------------------------------------------------------- 6. limitations
story.append(Paragraph("6. Limitations, estimate register and outlook", h1))
story.append(P(
    "The strongest limitation is the absence of a controlled comparison. No public trial randomises an AI-guided "
    "repurposing pipeline against a conventional pipeline, so every acceleration figure is either a company "
    "report, a literature average, or a market-research projection. The second limitation is survivorship: the "
    "cases discussed here are successes, and the platforms that produced no public case are invisible in the "
    "sample. The third is definitional: 'drug repurposing' includes approved drugs, failed candidates, and "
    "candidates in earlier development, and the market reports do not consistently separate them."))
story.append(P(
    "Table 7 is an explicit estimate register. It states the value, the basis and the label for every quantitative "
    "projection in this report. The register is intended to let a reader challenge a number without re-reading "
    "the whole document. Where a figure is a company-reported duration, it is labelled as such even when the "
    "company has a strong publication record."))

story.extend(TBL(
    "Table 7. Estimate register: value, basis and label.",
    ["Estimate or figure", "Value", "Basis", "Label"],
    [
        ["2025 market size", "USD 1.3bn / 520m / 1,424.5m", "Three research-house estimates with differing scope", "Vendor estimate; range shown"],
        ["2033 market size", "USD 7.7bn", "Grand View Research extrapolation at 24.5% CAGR", "Projection; basis stated"],
        ["2035 market size", "USD 14,481.5m", "Brand Essence Research extrapolation at 28.30% CAGR", "Projection; basis stated"],
        ["Nomination to Phase I", "About 12 months (DSP-1181); about 18 months (rentosertib)", "Company-reported programme durations", "Company-reported; not audited"],
        ["Repurposing cost and time", "About USD 300m and 3-12 years", "Review of the literature, not a primary dataset", "Review estimate; varies by indication"],
        ["Approval success", "About 30% repurposing vs about 10% new", "Review-level synthesis", "Estimate; evidence not uniform"],
        ["Timeline reduction", "Up to about 50% vs de novo", "Review citation; not a measured trial effect", "Upper-bound claim; use with caution"],
    ],
    [42 * mm, 40 * mm, 56 * mm, 36 * mm], font=7.2))
story.append(P(
    "Source: [1], [3], [5], [6], [17], [18].", caption))

story.append(H2("6.1 Outlook"))
story.append(P(
    "Three trends are plausible but not proven. First, consolidation: as platforms generate more candidates, "
    "pharma buyers will demand evidence per candidate rather than per platform, which favours vendors with "
    "prospective validation data. Second, vertical integration: pharma may build in-house repurposing teams and "
    "buy compute and models rather than whole services, compressing platform revenue. Third, regulatory "
    "formalisation: FDA's credibility-assessment framework and good-AI-practice guidance may raise the cost of "
    "entry and favour established vendors with documentation [21][22]. None of these can be assigned a number "
    "without a longitudinal dataset that does not exist publicly."))
story.append(P(
    "The strategic recommendation that follows is narrow. Buyers should score platforms on external validation, "
    "prospective performance, data provenance and the cost of experimental triage; sellers should publish "
    "negative and neutral results alongside positive cases. If that norm spreads, the market's most useful "
    "output will not be another size estimate but a reproducible evidence base."))


# ---------------------------------------------------------------- appendix
story.append(Paragraph("Appendix A. Source list", h1))
story.append(P(
    "All sources were accessed on 6 December 2026 (2026-12-06). Sources are numbered in order of first citation. "
    "Peer-reviewed and regulatory sources are listed first; company disclosures, news reports and market "
    "research follow.", body_small))

refs = [
    "Grand View Research (2026). Artificial Intelligence in Drug Repurposing Market Size Report, 2026-2033. "
    "https://www.grandviewresearch.com/industry-analysis/ai-drug-repurposing-market-report (accessed 2026-12-06).",
    "Research and Markets (2026). AI-Driven Drug Repurposing Market: Global Forecast (2026-2036). "
    "https://www.researchandmarkets.com/reports/6300280/ai-driven-drug-repurposing-market-global (accessed 2026-12-06).",
    "Brand Essence Research (2026). Artificial Intelligence in Drug Repurposing Market Size, Share, Growth and "
    "Forecast 2026-2035. https://brandessenceresearch.com/healthcare/artificial-intelligence-in-drug-repurposing-market "
    "(accessed 2026-12-06).",
    "Ogungbite, et al. (2026). A Narrative Review of Artificial Intelligence for Drug Repurposing: Lessons From "
    "COVID-19 and Oncology (2020-2025). CPT: Pharmacometrics and Systems Pharmacology. "
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC13312802/ (accessed 2026-12-06).",
    "Communications Medicine (2026). Impact of drug repurposing between 1985 and 2024 on pharmaceutical innovation. "
    "https://www.nature.com/articles/s43856-025-01344-1 (accessed 2026-12-06).",
    "Drug repurposing: a systematic review on root causes, barriers and facilitators (2022). "
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC9336118/ (accessed 2026-12-06).",
    "Technology Networks (n.d.). Drug Repurposing Strategies, Challenges and Successes. "
    "https://www.technologynetworks.com/tn/articles/drug-repurposing-strategies-challenges-and-successes-384263 "
    "(accessed 2026-12-06).",
    "Reuters (30 March 2026). Eli Lilly extends partnership with Insilico Medicine for AI-powered drug discovery. "
    "https://www.reuters.com/business/healthcare-pharmaceuticals/eli-lilly-extends-partnership-with-insilico-medicine-ai-powered-drug-discovery-2026-03-30/ "
    "(accessed 2026-12-06).",
    "Insilico Medicine (29 March 2026). Insilico Medicine Announces Global R&D Collaboration with Lilly. "
    "https://insilico.com/news/uiy12zcjg1-insilico-medicine-announces-global-rampd (accessed 2026-12-06).",
    "Euronext / BenevolentAI (20 September 2023). BenevolentAI Signs Strategic Collaboration with Merck KGaA. "
    "https://live.euronext.com/en/products/equities/company-news/2023-09-20-benevolentai-signs-strategic-collaboration-merck "
    "(accessed 2026-12-06).",
    "Nature (2024). Generative AI platforms drive drug discovery dealmaking. "
    "https://www.nature.com/articles/d43747-024-00084-w (accessed 2026-12-06).",
    "Chemical & Engineering News (10 February 2020). Sumitomo Dainippon puts AI drug in clinic. "
    "https://pubs.acs.org/doi/10.1021/cen-09806-buscon15 (accessed 2026-12-06).",
    "BBC News (30 January 2020). Artificial intelligence-created medicine to be used on humans for first time. "
    "https://www.bbc.co.uk/news/technology-51315462 (accessed 2026-12-06).",
    "BenevolentAI (4 March 2022). RECOVERY Trial Results Demonstrate Baricitinib Reduces Deaths In Hospitalised "
    "COVID-19 Patients. "
    "https://www.benevolent.com/news-and-media/press-releases-and-in-media/recovery-trial-results-demonstrate-baricitinib-reduces-deaths-hospitalised-covid-19-patients/ "
    "(accessed 2026-12-06).",
    "BenevolentAI (9 April 2021). Data From Eli Lilly's COV-BARRIER Trial Shows Baricitinib Reduced Deaths In "
    "Hospitalised COVID-19 Patients By 38%. "
    "https://www.benevolent.com/news-and-media/press-releases-and-in-media/data-eli-lillys-cov-barrier-trial-shows-baricitinib-reduced-deaths-hospitalised-covid-19-patients-38/ "
    "(accessed 2026-12-06).",
    "U.S. Food and Drug Administration (January 2025). Considerations for the Use of Artificial Intelligence To "
    "Support Regulatory Decision-Making for Drug and Biological Products: Draft Guidance. "
    "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological "
    "(accessed 2026-12-06).",
    "Insilico Medicine (2026). Case Study: Insilico's Transformation. "
    "https://insilico.com/casestudy (accessed 2026-12-06).",
    "Genengnews (2026). Lilly Expands AI Ties to Insilico, from Customer to Drug Discovery Partner. "
    "https://www.genengnews.com/topics/artificial-intelligence/lilly-expands-ai-ties-to-insilico-from-customer-to-drug-discovery-partner/ "
    "(accessed 2026-12-06).",
    "Global Genes (10 August 2021). Healx Enters Partnership with Ono Pharmaceutical to Repurpose Drugs for Rare "
    "Diseases. https://globalgenes.org/raredaily/healx-enters-partnership-with-ono-pharmaceutical-to-repurpose-drugs-for-rare-diseases/ "
    "(accessed 2026-12-06).",
    "Fierce Biotech (2026). Boehringer Ingelheim pairs with AI firm Healx to repurpose assets for rare neurological "
    "disorders. https://www.fiercebiotech.com/medtech/boehringer-ingelheim-pairs-ai-firm-healx-to-repurpose-assets-for-rare-neurological "
    "(accessed 2026-12-06).",
    "Synbiobeta (2020). Atomwise Partners with Global Research Teams to Pursue Broad-Spectrum Treatments Against "
    "COVID-19 and Future Coronavirus Outbreaks. "
    "https://www.synbiobeta.com/read/atomwise-partners-with-global-research-teams-to-pursue-broad-spectrum-treatments-against-covid-19-and-future-coronavirus-outbreaks "
    "(accessed 2026-12-06).",
    "Dealroom (2026). Standigm company profile. https://dealroom.co/companies/standigm/ (accessed 2026-12-06).",
    "Biopharmatrend (n.d.). Aria Pharmaceuticals (Formerly: TwoXAR) company profile. "
    "https://www.biopharmatrend.com/m/company/twoxar/ (accessed 2026-12-06).",
    "U.S. Food and Drug Administration (January 2026). Guiding Principles of Good AI Practice in Drug Development. "
    "https://www.fda.gov/media/189581/download (accessed 2026-12-06).",
    "FDA Center for Drug Evaluation and Research (n.d.). Artificial Intelligence for Drug Development. "
    "https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder/artificial-intelligence-drug-development "
    "(accessed 2026-12-06).",
]
for i, r in enumerate(refs, 1):
    story.append(Paragraph(f"<b>[{i}]</b>&nbsp; {r}", ref_style))
    SP(1)

story.append(Paragraph("Appendix B. Data dictionary and evidence grading", h1))
story.append(P(
    "The report uses a small set of terms and a four-level evidence grading so that each claim can be checked "
    "without inferring its status. The grading is applied to the figure, not to the company that produced it.", body_small))

story.extend(TBL(
    "Table B1. Evidence grading and data dictionary.",
    ["Grade", "Definition", "Examples in this report"],
    [
        ["A", "Peer-reviewed publication, regulatory document or primary regulatory filing",
         "Nature Communications Medicine analysis; FDA draft guidance; Insilico HKEX filing terms as reported by Reuters"],
        ["B", "Company disclosure, press release or regulatory filing by the party involved",
         "Insilico 18-month nomination; rentosertib Phase IIa; BenevolentAI Merck agreement"],
        ["C", "Independent market research or survey estimate",
         "Grand View, Research and Markets, Brand Essence market sizes and regional shares"],
        ["D", "News report of a company announcement, without the underlying document",
         "Reuters and Genengnews coverage of the Lilly and Merck agreements"],
    ],
    [16 * mm, 70 * mm, 88 * mm], font=7.4))
story.append(P(
    "Terms: repurposing/repositioning, the identification of a new indication for an existing molecule; lead "
    "identification (hit ID), the stage from validated target to initial compound series; nomination, the choice "
    "of a development candidate; Phase IIa, an early efficacy and safety study in a small patient group; FVC, "
    "forced vital capacity, a lung-function measure; upfront, the payment on signing; milestone, a payment on "
    "reaching a defined scientific or regulatory event; royalty, a running payment on net sales; CAGR, "
    "compound annual growth rate; EUA, emergency use authorisation.", body_small))
story.append(P(
    "Data limitations: no dataset classifying companies as AI repurposing platforms was available; no public "
    "prospective trial of AI versus conventional repurposing was located; market estimates use non-comparable "
    "scope; company-reported durations are not independently audited; and the sample of successes is not a "
    "random sample of all platforms. These limits are stated with each quantitative claim where they affect "
    "interpretation.", body_small))

story.append(Spacer(1, 3))
story.append(P(
    "<i>End of report. Prepared for rezz, 6 December 2026.</i>",
    body_small))

doc.build(story)
print("built", OUT)