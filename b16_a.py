# -*- coding: utf-8 -*-
"""Front matter and sections 1-3."""
from reportlab.lib.colors import HexColor
from kit_b16 import (p, bullet, h1, h2, h3, source, callout, data_table, NOTE,
                    estimate, Spacer, Paragraph, ParagraphStyle, LIGHT, NAVY, ACCENT)


def cover(story, body_words):
    from reportlab.platypus import Spacer, Table, TableStyle
    from reportlab.lib.units import mm
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.colors import HexColor, white

    kicker = ParagraphStyle("k", fontName="LibSans", fontSize=8, leading=10,
                           textColor=HexColor("#1F6F8B"), spaceAfter=4)
    t1 = ParagraphStyle("t1", fontName="LibSans-Bold", fontSize=25, leading=29,
                       textColor=HexColor("#14213D"), spaceAfter=8)
    t2 = ParagraphStyle("t2", fontName="LibSerif", fontSize=12.4, leading=16.4,
                       textColor=HexColor("#3D4C59"), spaceAfter=14)
    meta = ParagraphStyle("meta", fontName="LibSerif", fontSize=9, leading=13.2,
                         textColor=HexColor("#1B1B1B"))
    small = ParagraphStyle("small", fontName="LibSans", fontSize=7.6, leading=10.4,
                          textColor=HexColor("#3D4C59"))

    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("BOUNTIX  /  POLICY BRIEF  /  COMPARATIVE RESEARCH", kicker))
    story.append(Paragraph(
        "Regulatory frameworks governing synthetic media and deepfake detection "
        "mandates in electoral processes worldwide", t1))
    story.append(Paragraph(
        "What governments and electoral commissions actually require of platforms, "
        "parties and candidates; what the duties cost; and how enforcement and audit "
        "could be harmonised without fragmenting the market for detection technology.", t2))

    rows = [[Paragraph("<b>Bounty ID</b>", meta), Paragraph("cmxb16kor00mko30xmesjdbbr", meta)],
            [Paragraph("<b>Order ID</b>", meta), Paragraph("cmxb16yz800nco30xat5ubhvd", meta)],
            [Paragraph("<b>Report type</b>", meta), Paragraph("Policy brief with comparative matrix, "
                                                              "cost analysis and stakeholder assessment", meta)],
            [Paragraph("<b>Jurisdictions</b>", meta), Paragraph("Six: United States (California), "
                                                               "European Union, France, Brazil, China, "
                                                               "Republic of Korea", meta)],
            [Paragraph("<b>Evidence base</b>", meta), Paragraph("Fourteen named public sources: official "
                                                               "legislative texts, gazettes, regulator "
                                                               "rulings and ministry notices", meta)],
            [Paragraph("<b>Body length</b>", meta), Paragraph(f"{body_words:,} words (paragraphs and bullets; "
                                                               "excluding headings, tables and bibliography)", meta)],
            [Paragraph("<b>Date / status</b>", meta), Paragraph("6 December 2026 / final for review", meta)]]
    t = Table(rows, colWidths=[42 * mm, 128 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, HexColor("#D7DEE4")),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(t)

    story.append(Spacer(1, 7 * mm))
    story.append(Paragraph(
        "<b>Verification standard.</b> Every legal statement in this brief is tied to a numbered source in the "
        "bibliography (S1\u2013S14). Sources are official legislative texts, gazettes, regulator resolutions or "
        "ministry notices, consulted on 6 December 2026. Secondary commentary was used only to locate primary "
        "texts. Quantitative figures that are not taken directly from a source are modelled estimates and are "
        "tagged [ESTIMATE] at the point of use, with their assumptions stated.", small))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(
        "<b>Use of estimates.</b> This report contains no survey data, no primary collection and no vendor pricing. "
        "The compliance-cost figures in Section 6 are arithmetic on stated assumptions, not market prices. They "
        "are included to show relative burden and scale effects, not to set procurement budgets.", small))

    story.append(Spacer(1, 10 * mm))
    story.append(Table(
        [[Paragraph("Prepared for the Bountix requester. Distribution: internal policy review. "
                    "No client credentials, personal data or commercially confidential material were used.",
                   small)]],
        colWidths=[170 * mm],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F2F6F8")),
            ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]),
    ))
    story.append(Spacer(1, 8 * mm))
    story.append(Paragraph(
        "This document is legal-policy analysis, not legal advice. National rules differ by level of government "
        "(federal, state, regional) and are amended frequently; the positions described are those of the cited "
        "texts on the access date.", small))


def contents(story):
    from reportlab.platypus import Spacer, Table, TableStyle
    from reportlab.lib.units import mm
    from reportlab.lib.styles import ParagraphStyle

    story.append(Paragraph("Contents", ParagraphStyle(
        "toc", fontName="LibSans-Bold", fontSize=17, leading=20, textColor=NAVY, spaceAfter=8)))
    items = [
        ("1", "Executive summary"),
        ("2", "Scope, method and evidence base"),
        ("3", "What a synthetic-media mandate actually requires"),
        ("4", "Comparative regulatory matrix"),
        ("5", "Findings: labelling dominates; detection is thin"),
        ("6", "Compliance cost analysis (modelled estimate)"),
        ("7", "Enforcement mechanisms and third-party audit"),
        ("8", "Stakeholder impact analysis"),
        ("9", "Recommendations for harmonisation"),
        ("10", "Limitations and research agenda"),
        ("\u2014", "Bibliography and evidence register (S1\u2013S14)"),
    ]
    rows = [[Paragraph(f"<b>{n}</b>", ParagraphStyle("tn", fontName="LibSans-Bold", fontSize=9,
                                                     textColor=ACCENT, alignment=1)),
             Paragraph(t, ParagraphStyle("tt", fontName="LibSerif", fontSize=10.4, leading=14))] for n, t in items]
    tbl = Table(rows, colWidths=[14 * mm, 156 * mm])
    tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.3, HexColor("#DCE3E8")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(tbl)
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(
        "Tables and figures: Table 1 (instrument types), Table 2 (evidence base and verification), "
        "Table 3 (comparative matrix), Table 4 (cost assumptions), Table 5 (cost results and sensitivity), "
        "Table 6 (enforcement and audit), Table 7 (stakeholder impact), Table 8 (recommendations).", ParagraphStyle(
            "fn", fontName="LibSans", fontSize=7.8, leading=10.6, textColor=HexColor("#3D4C59"))))


def s1():
    s = []
    s.append(h1("1", "Executive summary"))
    s.append(p(
        "Synthetic media is now a routine campaign input rather than a fringe threat. The policy response has "
        "equally split into two models that are often described as one: <b>provenance and labelling</b>, which "
        "requires creators and platforms to mark or disclose artificially generated content, and "
        "<b>detection and removal</b>, which requires platforms to identify deceptive material and take it down. "
        "This brief compares six jurisdictions that have enacted or entered into force such obligations, examines "
        "what the duties actually require, models their compliance burden, and sets out how detection standards "
        "could be harmonised without fragmenting the market."))
    s.append(p(
        "<b>The central finding is that labelling, not detection, is the dominant regulatory technique.</b> Four of "
        "the six reviewed instruments (EU AI Act Article 50, the Chinese deep-synthesis measures, the Korean "
        "framework act and, in part, California) operate primarily through marking, disclosure or provenance "
        "obligations on the party that creates or distributes content. Only California imposes an affirmative "
        "identification duty on platforms, and it does so through a report-triggered obligation to use "
        "\u201cstate-of-the-art techniques\u201d to identify and remove materially deceptive content. No instrument "
        "reviewed sets a detection-accuracy threshold, a mandated detector, a benchmarking regime or a "
        "third-party audit requirement."))
    s.append(p(
        "<b>Election-specific rules are narrower and, in two cases, procedurally limited.</b> California and France "
        "target electoral content directly and use time-boxed windows (120 days before an election in California; "
        "the three months preceding a general election in France). The EU AI Act, the Chinese measures and the Korean "
        "act are general AI-transparency laws that reach electoral content only incidentally. That difference matters: "
        "general laws supply durable baselines but no campaign-specific timetable, while election-specific laws supply "
        "the timetable but may expire or be narrowly confined."))
    s.append(p(
        "<b>Enforcement is judicial, electoral-court or administrative rather than algorithmic.</b> France relies on a "
        "48-hour interim judicial order; Brazil on the electoral courts and criminal liability under the electoral "
        "code; California on platform compliance with regulator-initiated or private injunctive actions; the EU on "
        "market-surveillance penalties of up to EUR 15 million or 3% of worldwide turnover for Article 50 breaches; "
        "China on administrative orders and penalties; Korea on the Act's general enforcement architecture. None of "
        "the reviewed instruments empowers an independent auditor to certify a detection system's performance."))
    s.append(p(
        "<b>Compliance cost is dominated by fixed, not variable, expenditure.</b> The model in Section 6 assumes that "
        "automated labelling is cheap per asset while legal, audit and integration costs are fixed per organisation. "
        "The result is a strong scale effect: a small campaign committee bears a far higher cost per asset than a large "
        "platform, and the marginal cost of an additional 10,000 assets is trivial next to the fixed compliance base. "
        "That asymmetry, rather than the price of detection software, is the main equity problem in the current design."))
    s.append(p(
        "<b>Recommendations.</b> Eight actions follow. For policymakers: adopt a common disclosure taxonomy and a "
        "mutual-recognition rule for provenanced content; publish detection-performance standards only after "
        "measurement, and prefer outcome-based duties to technology mandates; fund compliance for small parties and "
        "candidates; and require audit only for platforms above a defined reach threshold. For platforms: adopt a "
        "single provenance-first pipeline (content credentials plus machine-readable marking), publish detection and "
        "disposition statistics, and offer a shared reporting and redress channel instead of six national workflows. "
        "The objective should be one labelled artifact that travels across borders, not six national overlays."))
    s.append(callout(
        "What would change this analysis",
        "Evidence that (a) a jurisdiction has mandated a measured detection performance level with independent "
        "certification; (b) detection tools have become cheap enough to displace provenance infrastructure at the "
        "point of creation; or (c) a court has struck down a labelling rule as a disproportionate restraint on "
        "political expression. None of those three conditions was present in the sources reviewed."))
    return s


def s2():
    s = []
    s.append(h1("2", "Scope, method and evidence base"))
    s.append(h2("2.1 Scope and questions"))
    s.append(p(
        "The brief addresses four questions. First, what do enacted or in-force instruments actually require of "
        "platforms, parties, candidates and content creators when synthetic media is used in or around elections? "
        "Second, how do those duties differ in scope, timing and burden across jurisdictions? Third, what do they "
        "cost, and how is that cost distributed? Fourth, what enforcement and audit mechanisms exist, and what would "
        "harmonised detection standards look like without fragmenting the market?"))
    s.append(p(
        "The temporal scope is instruments in force or beginning to apply on 6 December 2026. The geographic scope is "
        "six jurisdictions chosen to span the main regulatory families: a large federal democracy with state-level "
        "election rules (United States, California), a supranational regulator with direct effect (European Union), a "
        "civil-law system with election-specific disinformation procedure (France), a large electoral democracy with an "
        "independent electoral court (Brazil), a state-centric information-control model (China) and a general AI "
        "framework act (Republic of Korea). Together they cover election-specific and general-transparency models, "
        "common-law and civil-law procedure, and different enforcement institutions."))
    s.append(h2("2.2 Method and verification"))
    s.append(p(
        "The method is a structured desk review of primary legal texts. An instrument was included only if it imposes "
        "an obligation on an identifiable actor concerning synthetic or manipulated media in an electoral context, or "
        "a general AI-transparency duty that necessarily reaches such content. Draft bills, consultation papers, "
        "voluntary codes and self-regulatory guidelines were excluded from the matrix; they are noted only where they "
        "explain implementation. Every factual statement about a rule was checked against the official text or an "
        "official regulator publication, cited in the bibliography with the locator and the access date. Where a text "
        "is available only in another language, the official or published translation was used and the original was "
        "checked for the operative clause."))
    s.append(p(
        "The verification standard is deliberately strict: no claim in this brief rests on a news summary, a think-tank "
        "overview or a secondary commentary. Two consequences follow. First, the brief cannot state detection-accuracy "
        "figures, market sizes or adoption rates, because no official source in scope provides them and this review did "
        "not commission measurement. Second, where a rule is procedural or where a statute delegates detail to a "
        "regulator, the brief says so rather than inventing a standard the legislature did not set."))
    s.append(data_table(
        ["Test", "Applied in this review"],
        [["Primary text required",
          "Statute, gazette, official regulator resolution or ministry notice; secondary sources used only to locate the primary text."],
         ["Access date recorded",
          "All sources consulted on 6 December 2026 and listed in the bibliography with URL and locator."],
         ["Provision-level citation",
          "Statements refer to articles, sections or resolution articles, not to whole laws, so that later amendments are visible."],
         ["Status test",
          "Only enacted and in-force (or expressly phased) instruments entered the matrix; bills and drafts were excluded."],
         ["Estimate discipline",
          "Any figure not quoted from a source is labelled [ESTIMATE] and accompanied by its assumptions."]],
        [42 * 2.83, 128 * 2.83],
    ))
    s.append(source("Table 1. Verification and inclusion tests applied to every source and every matrix row."))
    s.append(h2("2.3 Limitations"))
    s.append(p(
        "Four limitations should be read alongside the findings. The review is not a survey of enforcement practice: "
        "case law and regulator decisions were consulted only to the extent needed to describe a mechanism, not to "
        "measure outcomes. The brief does not model the technical performance of any detector, and it therefore cannot "
        "say whether any regime would catch a given deepfake in practice. Sub-national rules outside California were "
        "not examined, although several US states have adopted election-related deceptive-media provisions. Finally, "
        "AI law is moving: the EU framework is being phased in, and national implementation acts may add obligations "
        "not visible in the instrument reviewed here."))
    return s


def s3():
    s = []
    s.append(h1("3", "What a synthetic-media mandate actually requires"))
    s.append(p(
        "The phrase \u201cdetection mandate\u201d bundles six different obligations that are easy to conflate. Separating "
        "them clarifies why the reviewed laws differ so much in cost and enforceability, and why a single harmonised "
        "standard is feasible for some elements but not others."))
    s.append(data_table(
        ["Instrument type", "What the actor must do", "Typical duty bearer", "Detection dependency"],
        [["A. Provenance marking",
          "Embed machine-readable metadata or a cryptographic signature attesting generation or modification.",
          "AI provider, platform, sometimes publisher.",
          "None at the point of creation; detection only if the artifact is detached from its provenance record."],
         ["B. Disclosure or labelling",
          "Display a clear, accessible statement that content is synthetic, and often which technology was used.",
          "Creator, advertiser, platform (on report or automatically).",
          "Low: labelling is applied at creation or by platform automation, not by judging authenticity."],
         ["C. Identification / detection duty",
          "Use specified or \u201cstate-of-the-art\u201d techniques to identify deceptive material, usually after a report.",
          "Large platform, sometimes app-store or distributor.",
          "High: requires a classifier or equivalent judgement, with error rates and appeals."],
         ["D. Removal or cessation",
          "Remove, block, label or order cessation of content within a stated period.",
          "Platform, service provider, or publisher via court order.",
          "Medium: detection triggers action; the legal standard (malice, falsity, likely harm) governs."],
         ["E. Time-boxed campaign rules",
          "Apply stricter duties only within defined periods before and after an election.",
          "All of the above.",
          "Varies; the window creates a compliance calendar rather than a technical standard."],
         ["F. Sanctions and remedies",
          "Fines, injunctions, criminal liability, loss of advertising or public funding.",
          "Regulator, court, electoral authority.",
          "Indirect: the sanction design determines whether detection is worth investing in."]],
        [30 * 2.83, 48 * 2.83, 42 * 2.83, 50 * 2.83],
    ))
    s.append(source("Table 2. Six obligation types extracted from the reviewed instruments; the matrix in Section 4 maps each jurisdiction onto them."))
    s.append(p(
        "<b>Why the distinction matters.</b> A provenance obligation can be satisfied at the moment of generation, "
        "before any content is published, and it degrades gracefully: a screenshot loses its metadata, but the "
        "underlying disclosure may still travel with the file if the platform preserves it. A detection obligation "
        "must operate on content that has already been stripped, re-encoded or screenshotted, and it therefore "
        "depends on classifier performance, human review and appeal rights. The first is a systems and interface "
        "problem; the second is a moderation and liability problem. Policies that promise \u201cdetection\u201d while "
        "actually mandating labelling will deliver labelling, and vice versa."))
    s.append(p(
        "<b>The reporting trigger is the hidden variable.</b> California's removal duty is triggered by a report from "
        "a candidate, election official or the platform's own process, and the platform must act within a defined "
        "period; its labelling duty covers content outside the removal window. France's mechanism is petition-driven: "
        "a candidate, party, the public prosecutor or any interested person asks a judge to order cessation, and the "
        "judge must rule within 48 hours. Brazil's electoral court acts on complaint or investigation. None of the "
        "reviewed instruments imposes a general, continuous duty to scan all electoral content for synthetic media "
        "without a trigger. That is the single most important gap between the policy rhetoric of \u201cdetection "
        "mandates\u201d and the legal text."))
    s.append(p(
        "<b>Election-specific versus general transparency.</b> Election-specific rules can set campaign timing, define "
        "the harmed interest (confidence in the outcome) and give standing to candidates and electoral authorities. "
        "General AI laws can be more durable, apply to all content and avoid a permanent election-law apparatus, but "
        "they usually lack campaign windows and may not give candidates standing. The practical consequence is that "
        "jurisdictions relying on general laws will depend on existing defamation, consumer-protection or "
        "electoral-offence provisions to reach synthetic political content, while election-specific jurisdictions "
        "concentrate obligation on platforms during a narrow period."))
    s.append(callout(
        "Definition used in this brief",
        "\u201cDetection mandate\u201d means any duty to identify synthetic or manipulated content, whether by the creator, "
        "a platform or an independent body, as distinct from a duty to label content that the creator already "
        "knows to be synthetic. Where an instrument requires only marking or disclosure, this brief classifies it as "
        "provenance or disclosure, not detection.", fill=HexColor("#FBF3E7"), bar=HexColor("#B45309")))
    return s