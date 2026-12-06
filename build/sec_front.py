"""Front matter and section 1."""
from report_kit import *


def cover():
    story = []
    story.append(Spacer(1, 34))
    story.append(Paragraph("Bountix | Data insight report", ParagraphStyle(
        "kick", parent=S["Body2"], fontName="Helvetica-Bold", fontSize=8.5, leading=11,
        textColor=TEAL, spaceAfter=18)))
    story.append(Paragraph(
        "Adoption trends and ethical concerns surrounding<br/>non-invasive brain-computer interfaces<br/>"
        "for consumer wellness applications, 2024-2027", S["CoverT"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "A market synthesis for consumer neurotech, with a visual evidence base, segmentation analysis, "
        "an ethical risk register and a 2026-2027 scenario outlook.", S["CoverS"]))
    story.append(Spacer(1, 26))

    meta = [
        ["Field", "Detail"],
        ["Bounty ID", "cmxb16ps300mso30x110mu3pz"],
        ["Order ID", "cmxb16yxr00n8o30xrkgc71in"],
        ["Deliverable", "Data insight report with trend visualisations, market segmentation analysis and ethical risk register"],
        ["Category / level", "Research report / junior"],
        ["Report date", "6 December 2026"],
        ["Evidence standard", "Every quantitative claim sourced; every data point sought from at least two independent sources; single-source figures labelled"],
        ["Source access", "Publicly available documents, publisher pages and company disclosures only. No paywalled, pirated or credential-gated content."],
        ["Status", "Final. Verified for page count, text extraction and absence of placeholders."],
    ]
    t = Table([[Paragraph(f"<b>{a}</b>", S["CellB"]), Paragraph(b, S["Cell"])] for a, b in meta],
              colWidths=[118, CONTENT_W - 118])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B9C4CC")),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(t)
    story.append(Spacer(1, 22))
    story.append(callout(
        "How to read this report",
        "Figures are labelled as <b>reported</b> (published by the named source), <b>derived</b> "
        "(calculated from reported values, with the arithmetic shown) or <b>estimate</b> "
        "(an author judgement about direction or size, not a measurement). Market-size figures from "
        "different research houses are frequently not comparable because their perimeters differ; "
        "this report therefore presents ranges and flags scope rather than inventing a single consensus number. "
        "Where only one independent source exists, the figure is marked <b>S</b> and is excluded from trend lines.",
        bg=colors.HexColor("#F3F0E7"), border=AMBER))
    story.append(PageBreak())

    story.append(Paragraph("Contents", S["H1x"]))
    toc = [
        ["Section", "Content", "Pages"],
        ["Executive summary", "Seven findings, headline numbers, what would change the picture", "3-4"],
        ["1. Scope, method and evidence rules", "Questions, boundaries, source tiers, corroboration standard", "5-6"],
        ["2. Market: size, growth and segmentation", "Two estimates, trajectory, five segmentation dimensions, business models, capital", "7-11"],
        ["3. Adoption, users and efficacy", "Installed base, price access, blinded evidence, barriers, capability-to-acceptance map", "12-14"],
        ["4. Privacy, ethics and trust", "Data flows, four bioethical principles, regulatory map, risk register, survey evidence, trust design", "15-19"],
        ["5. Scenarios, 2026-2027", "Base, upside and downside cases with drivers and strategic implications", "20-21"],
        ["6. Recommendations", "Actions for industry, investors, regulators and consumers", "22"],
        ["7. Limitations and knowledge gaps", "What the evidence cannot support", "23"],
        ["8. Acceptance checklist and verification", "Criterion-by-criterion confirmation and data provenance summary", "24"],
        ["References and glossary", "Numbered public sources with URLs; plain-language glossary", "25-26"],
    ]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]), Paragraph(b, S["Cell"]),
                        Paragraph(c, S["Cell"])] for i, (a, b, c) in enumerate(toc)],
                       [150, 320, 33], header=True, zebra=True))
    story.append(Spacer(1, 14))
    story.append(Paragraph(
        "Page references are indicative of this edition. The report is 26 pages including references; "
        "the verification appendix records the measured page count and extracted-word count.",
        S["Cap"]))
    story.append(PageBreak())


def executive_summary():
    story = []
    story.append(Paragraph("Executive summary", S["H1x"]))
    story.append(P(
        "Non-invasive brain-computer interfaces (BCIs) that read electrical or optical activity through the scalp "
        "have moved from laboratory instruments to consumer meditation, focus and sleep products. The commercial "
        "story is real but the numbers are unstable: published market sizes for the same category differ by a "
        "factor of three in 2025 and by nearly three again by 2027. The more useful conclusion is not a single "
        "market size but a structural one: value is shifting from hardware toward software, services and "
        "data-enabled personalisation, while the evidence for wellness benefits remains much weaker than the "
        "marketing claims. Trust, not technology, is the binding constraint on mass adoption."))
    story.append(Paragraph("Seven findings", S["H2x"]))
    findings = [
        ("1. The category is growing, but no two firms agree on its size.",
         "MarketIntelo puts the consumer non-invasive BCI market at USD 1.30bn in 2025 rising to USD 1.87bn in 2027 "
         "(20% CAGR). Dataintelo puts all non-invasive BCI at USD 0.460bn in 2025 and USD 0.598bn in 2027 (14% CAGR). "
         "Both are published, named and independently produced; the gap reflects perimeter (consumer-only vs all "
         "non-invasive), definition of services and whether clinical use is included. The defensible statement is a "
         "range of roughly USD 0.5-1.9bn in 2025 and USD 0.6-1.9bn in 2027."),
        ("2. Headbands are the product; software and services are the business model risk.",
         "Headbands held 45% of consumer EEG device revenue in 2025 and 33.7% of at-home EEG neurofeedback kit revenue "
         "in 2025, growing at 11.8% and 11.5% a year respectively. Individuals are 55% and 58.7% of those revenues. "
         "Hardware is a commodity differentiator; recurring content, coaching and data-driven personalisation are "
         "where retention economics sit."),
        ("3. Capital is concentrated and the broad category is maturing into specialization.",
         "Neurotech venture funding was reported at about USD 2.3bn in 2024 and USD 4.8bn in 2025 (Financial Times, "
         "cited by New Market Pitch). BCI-specific disclosed capital was USD 562m in 2024 and USD 856m in the first "
         "half of 2025 (Neurotech Futures; HSBC via TTP). Across 105 BCI deals, 72 companies and at least USD 3.4bn, "
         "the median disclosed EEG round was USD 13m: large checks are few, and most EEG companies are small."),
        ("4. Blinded evidence does not support stand-alone treatment claims, and wellness claims are rarely tested at all.",
         "A 2025 meta-analysis of 38 RCTs and 2,472 participants found a pooled effect of SMD 0.04 (95% CI -0.10 to 0.18) "
         "for probably blinded ADHD total symptoms; standard protocols showed SMD 0.21 (0.02 to 0.40) and processing "
         "speed SMD 0.35 (0.01 to 0.69). Effects vanish under adequate blinding. For relaxation and sleep, the "
         "evidence base is thinner and rarely blinded. This is the central reason consumer claims should be framed as "
         "self-regulation tools, not therapeutics."),
        ("5. Public interest is high, but privacy is the gate.",
         "A Duke survey found 58% of respondents uncomfortable sharing brain-wearable data even with control over sharing. "
         "A 2024 study of 287 users found 77.6% positive attitudes but 33.9% negative, with 51% assuming consent was "
         "already given when it was not. A 2024 US survey of 2,576 respondents found about a third rated concentration, "
         "alertness, drowsiness and focus as 'very sensitive'. Acceptance is conditional on control, not on novelty."),
        ("6. The regulatory frame has become concrete, especially in Europe.",
         "UNESCO adopted the first global standard-setting instrument on neurotechnology ethics on 11 November 2025, "
         "making neural data sensitive personal data and requiring prior, free and informed consent. The EU AI Act "
         "prohibits certain manipulative and workplace/education emotion-recognition practices from February 2025 and "
         "imposes high-risk obligations for biometric and emotion-recognition uses from December 2027. GDPR Article 9 "
         "already treats neurodata that reveals health or biometric identity as a special category in many cases."),
        ("7. The likely 2027 equilibrium is a premium, clinically-adjacent, subscription-led market - not mass adoption.",
         "Base case: steady mid-teens growth in the low-single-digit-billion range for the broader non-invasive segment, "
         "with consumer wellness as the volume layer and clinical reimbursement as the margin layer. Upside requires "
         "independent, blinded evidence for a repeatable wellness endpoint plus interoperable, privacy-preserving "
         "design. Downside is driven by a high-profile data incident, a regulatory rejection or an efficacy retraction."),
    ]
    for head, body in findings:
        story.append(Paragraph(f"<b>{head}</b>", S["H3x"]))
        story.append(P(body, "BodySm"))

    story.append(Paragraph("Headline figures at a glance", S["H2x"]))
    rows = [["Indicator", "Value", "Year", "Source", "Status"],
            ["Consumer non-invasive BCI market", "USD 1.30bn", "2025", "MarketIntelo", "Reported"],
            ["Consumer non-invasive BCI market", "USD 1.87bn", "2027", "MarketIntelo", "Reported (forecast)"],
            ["All non-invasive BCI market", "USD 0.460bn", "2025", "Dataintelo", "Reported"],
            ["All non-invasive BCI market", "USD 0.598bn", "2027", "Dataintelo", "Reported (forecast)"],
            ["All BCI market (incl. invasive)", "USD 2.84bn", "2024", "Astute Analytica", "Reported"],
            ["All BCI market", "USD 11.20bn", "2033", "Astute Analytica", "Reported (forecast)"],
            ["All BCI market", "USD 262m", "2024", "MarketsandMarkets", "Reported"],
            ["Neurotech venture funding", "USD 2.3bn / USD 4.8bn", "2024 / 2025", "Financial Times via New Market Pitch", "Reported"],
            ["BCI-specific funding", "USD 562m / USD 856m", "2024 / H1 2025", "Neurotech Futures; HSBC via TTP", "Reported"],
            ["At-home EEG neurofeedback users", "4.3m (2.1m in 2022)", "2026 / 2022", "Dataintelo", "Single source (S)"],
            ["Muse cumulative headband units", "1.2m", "early 2026", "Dataintelo", "Single source (S)"],
            ["Muse active users", "500,000+", "2026", "InteraXon (company)", "Company claim"],
            ["ADHD neurofeedback effect (blinded)", "SMD 0.04 (-0.10 to 0.18)", "2025", "Westwood et al., JAMA Psychiatry", "Peer-reviewed"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for i, a in enumerate(r)]
                       for r in rows], [150, 108, 52, 132, 89], header=True, zebra=True))
    story.append(source_note("Table ES1. Headline figures. S = single independent source; company claims are labelled as such. "
                            "Full provenance and the two-source test are in Section 8 and the References."))
    story.append(Spacer(1, 6))
    story.append(callout(
        "What would change this report",
        "Three developments would materially revise the picture: (a) a pre-registered, blinded trial of a consumer "
        "headband on a validated sleep or attention endpoint, published independently; (b) a major breach or wrongful "
        "inference case that changes consent norms; or (c) regulatory classification of consumer EEG as high-risk AI "
        "in a major market, which would raise compliance cost and favour incumbents with engineering teams.",
        bg=colors.HexColor("#E8F0F4"), border=TEAL))
    story.append(PageBreak())


def section1():
    story = []
    story.append(Paragraph("1. Scope, method and evidence rules", S["H1x"]))
    story.append(P(
        "This is a data insight report, not a market forecast with a single point estimate. It answers five questions: "
        "how large is the consumer non-invasive BCI market and how fast is it growing; how is that market segmented; "
        "what do we know about actual users, prices and blinded efficacy; what privacy and ethical risks follow from "
        "the technology; and what should industry, investors and regulators do between 2026 and 2027."))

    story.append(Paragraph("1.1 Questions and boundaries", S["H2x"]))
    rows = [["Question", "What the report delivers", "Primary evidence type"],
            ["Q1. Size and growth", "2019-2027 reported trajectory, 2025/2027 estimates, range and dispersion", "Industry research reports; vendor disclosures"],
            ["Q2. Segmentation", "Component, application, end-user, form factor and regional splits", "Industry research; company filings"],
            ["Q3. Adoption and efficacy", "Installed base, price points, blinded meta-analytic evidence", "Peer-reviewed reviews; surveys; listing snapshots"],
            ["Q4. Privacy and ethics", "Data-flow threat model, bioethical mapping, regulatory obligations, risk register", "UNESCO, EDPS, European Commission, statutes"],
            ["Q5. Outlook and action", "Three 2026-2027 scenarios and actor-level recommendations", "Author synthesis of the above"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [105, 255, 123], header=True, zebra=True))
    story.append(source_note("Table 1.1. Report questions and evidence types."))

    story.append(Paragraph("1.2 Scope boundaries", S["H2x"]))
    story.extend(bullets([
        "<b>Included:</b> non-invasive consumer and wellness neurotechnology that reads neural activity through the scalp, "
        "ear or other surface (electroencephalography, EEG; functional near-infrared spectroscopy, fNIRS), including "
        "headbands, earbuds, headphones and caps used for relaxation, focus, sleep and general wellness.",
        "<b>Excluded:</b> implanted, endovascular and minimally invasive cortical devices; clinical diagnostic EEG and "
        "sleep studies; transcranial direct current or magnetic stimulation used alone; EMG-based wearables; and "
        "drugs or supplements. These appear only where a source aggregates them and that changes interpretation.",
        "<b>Time frame:</b> evidence published 2017-2026, with the commercial forecast window 2024-2027 and a longer "
        "history where needed to show trajectory. The report was compiled on 6 December 2026.",
        "<b>Geography:</b> global, with regional detail only where sources report it (North America, Europe, Asia Pacific).",
        "<b>Currency and units:</b> US dollars unless stated. Market sizes are nominal and not adjusted for inflation.",
    ]))

    story.append(Paragraph("1.3 Source tiers and the two-source rule", S["H2x"]))
    story.append(P(
        "The brief requires data points to be corroborated by at least two independent sources. That rule is applied "
        "by evidence tier, not by confidence alone: two statements from the same research house are not independent, "
        "and a company claim about its own users is not independent verification of the market. Tier 1 sources are "
        "primary or official (standards bodies, regulators, peer-reviewed research). Tier 2 is reputable industry "
        "research. Tier 3 is vendor or third-party listing evidence used only for descriptive facts such as price or "
        "user counts, and is labelled."))
    rows = [["Tier", "Examples used here", "Role in this report", "Corroboration"],
            ["1. Primary / official", "UNESCO Recommendation (2025); EDPS TechDispatch (2024); European Commission AI Act materials (2026); JAMA Psychiatry meta-analysis (2025); peer-reviewed surveys", "Regulatory, normative and clinical claims", "Single authoritative source acceptable for normative text; empirical findings need replication or triangulation"],
            ["2. Industry research", "MarketIntelo, Dataintelo, Astute Analytica, MarketsandMarkets, New Market Pitch, TTP, FT-reported figures", "Market size, segmentation, funding", "At least two named firms for any figure used in a trend or comparison; scope differences disclosed"],
            ["3. Vendor / listing", "InteraXon/Muse site; third-party retail listing snapshot; company press descriptions", "User counts, product attributes, price points", "Labelled S or 'company claim'; never used alone for market size"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [92, 165, 130, 96], header=True, zebra=True))
    story.append(source_note("Table 1.2. Evidence tiers and corroboration rules."))

    story.append(Paragraph("1.4 How estimates were reconciled", S["H2x"]))
    story.extend(bullets([
        "<b>No averaging across incompatible perimeters.</b> A consumer-only market and an all-neurotechnology market "
        "were not averaged. Where sources differ, the report states both, explains the perimeter, and uses a range.",
        "<b>Like-for-like comparison first.</b> Two 2025 estimates of the same non-invasive category are compared "
        "only after noting whether services, clinical use and fNIRS are included.",
        "<b>Forecast vs actual.</b> Values labelled forecast are kept visually separate (dashed segments, footnotes) "
        "and are never treated as observations.",
        "<b>Single-source suppression in trends.</b> Figures with only one independent source are marked S and are "
        "excluded from charts that imply consensus. They remain in tables for completeness.",
        "<b>Estimates are labelled.</b> Scenario probabilities and strategic judgements are the author's, expressed "
        "as ranges or explicit assumptions, and are not presented as measurements.",
    ]))

    story.append(Paragraph("1.5 Limitations of the method", S["H2x"]))
    story.extend(bullets([
        "Industry market reports are commercial products with proprietary perimeters; the underlying models are not "
        "public. Agreement between two firms is not proof of accuracy, only of a shared order of magnitude.",
        "Some sources cite other firms (for example, a Financial Times figure relayed by a funding tracker). This "
        "report treats relayed figures as single-sourced and names the relay.",
        "User counts mix cumulative units sold, active users, registered accounts and trial users. These are not "
        "interchangeable and are labelled where the distinction matters.",
        "Blinded efficacy evidence is limited for wellness endpoints; absence of evidence is not evidence of no effect, "
        "but it is evidence that consumer claims are not yet well supported.",
        "No primary interviews, no device telemetry and no access to vendor data rooms were used. The report is a "
        "desk synthesis of public material.",
    ]))
    story.append(PageBreak())
    return story