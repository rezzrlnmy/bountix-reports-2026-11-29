# -*- coding: utf-8 -*-
"""Section 4 (landscape matrix) and section 5 (findings)."""
from reportlab.platypus import PageBreak, NextPageTemplate, Spacer, Table, TableStyle, Paragraph
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from kit_b16 import (p, bullet, h1, h2, h3, source, callout, data_table, NOTE,
                    estimate, CELL, CELL_S, CELL_H, LIGHT, NAVY, ACCENT, SLATE)


def s4(csv_path=None):
    import csv
    import os
    s = []
    s.append(NextPageTemplate("landscape"))
    s.append(PageBreak())
    s.append(Paragraph("4&nbsp;&nbsp;Comparative regulatory matrix", ParagraphStyle(
        "m1", fontName="LibSans-Bold", fontSize=16, leading=19, textColor=NAVY, spaceAfter=3)))
    s.append(Paragraph(
        "Six jurisdictions. Provisions are quoted or closely paraphrased from the official texts listed as S1\u2013S14. "
        "\u201cRemoval\u201d includes blocking, demotion or cessation orders where the instrument provides for them.",
        ParagraphStyle("ms", fontName="LibSerif", fontSize=8.4, leading=11, textColor=SLATE, spaceAfter=6)))

    header = ["Jurisdiction and instrument (status)",
              "Content covered and trigger",
              "Duty bearer",
              "Labelling and provenance",
              "Detection and removal",
              "Enforcement and remedies",
              "Election-specific?"]
    rows = [
        [Paragraph("<b>United States (California)</b><br/>AB 2655, Stats. 2024, ch. 261, Elec. Code "
                   "\u00a7\u00a7 20510\u201320520, in force 1 Jan 2025; AB 2839, ch. 262, Elec. Code "
                   "\u00a7 20012 and Code Civ. Proc. \u00a7 35, urgency statute (S3, S4, S5)", CELL_S),
         Paragraph("Materially deceptive audio or visual media of candidates, elected officials and elections "
                   "officials, and content about voting equipment, ballots, voting sites or the canvass. Removal "
                   "window: 120 days before an election through election day, extended to 60 days after for "
                   "elections officials, equipment and the canvass. Labelling window: six months before (S3 \u00a7\u00a7 20513\u201320514).", CELL_S),
         Paragraph("\u201cLarge online platform\u201d \u2014 a public-facing site, app, video platform, ad network or "
                   "search engine with at least 1,000,000 California users in the prior 12 months (AB 2655 "
                   "\u00a7 20512(h)). AB 2839 separately binds any person, committee or entity that distributes with malice.", CELL_S),
         Paragraph("Outside the removal window, reported posts must be labelled within 72 hours with the formula "
                   "\u201cThis [image/audio/video] has been manipulated and is not authentic\u201d, with a click-through "
                   "explanation; platforms must respond to a reporter within 36 hours (S3 \u00a7\u00a7 20514\u201320515). "
                   "AB 2839 permits a manipulation disclosure as a defence to its distribution prohibition.", CELL_S),
         Paragraph("Platforms must use \u201cstate-of-the-art techniques\u201d to identify and remove reported material "
                   "meeting the statutory description, during the window; no general scanning duty and no performance "
                   "threshold. Satire or parody is exempt, as are qualifying broadcasting stations and regularly "
                   "published online newspapers (S3 \u00a7\u00a7 20513, 20516).", CELL_S),
         Paragraph("Injunctive relief for candidates, elected officials, elections officials, the Attorney General and "
                   "a district or city attorney, with precedence in court; AB 2839 creates a distribution prohibition "
                   "with a malice element and coordinated civil-remedy provisions in Code Civ. Proc. \u00a7 35 "
                   "(S3, S4).", CELL_S),
         Paragraph("<b>Yes</b> \u2014 election content and campaign windows are the object of the rule.", CELL_S)],
        [Paragraph("<b>European Union</b><br/>Regulation (EU) 2024/1689 (AI Act), Art. 50 and Art. 99; "
                   "entered into force 1 Aug 2024, with phased application (S1, S2)", CELL_S),
         Paragraph("AI-generated or manipulated audio, image, video or text, including \u201cdeep fakes\u201d as defined: "
                   "content resembling existing persons, objects, places, entities or events that would falsely appear "
                   "authentic (Art. 3(60), Art. 50). Text published to inform the public on matters of public interest "
                   "is covered unless human-reviewed and editorially responsible (S1 Art. 50).", CELL_S),
         Paragraph("Providers of generative systems (including general-purpose AI systems) must mark outputs; deployers "
                   "must disclose deepfakes. The obligations divide by role, not by sector (S1 Art. 50(2), (4)).", CELL_S),
         Paragraph("Outputs must be marked in a machine-readable format and detectable as artificially generated, "
                   "effective, interoperable, robust and reliable as technically feasible (Art. 50(2)). Deepfake "
                   "disclosure must be clear and distinguishable at the latest at first interaction or exposure, "
                   "accessible (Art. 50(4)\u2013(5)). Evidently artistic, creative, satirical, fictional or analogous "
                   "works get a limited disclosure that does not hamper display (Art. 50(4)).", CELL_S),
         Paragraph("Article 50 creates no takedown duty. It requires makers to make outputs detectable and deployers to "
                   "disclose, which is designed to let downstream actors and users identify content; the regulation "
                   "expressly leaves illegal-content enforcement to the Digital Services Act regime (S1 Recital 136).", CELL_S),
         Paragraph("Market-surveillance enforcement; breaches of Article 50 fall within Article 99(4): up to EUR 15 "
                   "million or 3% of total worldwide annual turnover, whichever is higher, with a reduced cap for "
                   "SMEs and start-ups (S1 Art. 99(4); S2).", CELL_S),
         Paragraph("<b>No</b> \u2014 general AI transparency; electoral content is covered only as a category of content.", CELL_S)],
        [Paragraph("<b>France</b><br/>Loi n\u00b0 2018-1202 of 22 December 2018, art. L. 163-2 Code "
                   "g\u00e9lectoral; upheld by D\u00e9cision n\u00b0 2018-773 DC of 20 December 2018 (S6, S7)", CELL_S),
         Paragraph("False or misleading allegations about facts capable of altering the sincerity of an upcoming "
                   "election, disseminated deliberately, artificially or automatically and massively through an online "
                   "public communication service, during the three months before the first day of the month of general "
                   "elections and until the ballot round (S6 art. L. 163-2).", CELL_S),
         Paragraph("No platform duty. The provision empowers a judge to order cessation against the disseminator; "
                   "applicants include the public prosecutor, any candidate, any party or political grouping, and "
                   "any person with an interest (S6).", CELL_S),
         Paragraph("None. The instrument is a cessation mechanism, not a labelling regime.", CELL_S),
         Paragraph("The judge of interim relief may order cessation of dissemination and must rule within 48 hours of "
                   "being seized; an appeal is also decided within 48 hours. The mechanism is available only inside the "
                   "statutory window and only for conduct meeting the deliberately, artificially or automatically and "
                   "massively test (S6).", CELL_S),
         Paragraph("Interim judicial order to cease dissemination; enforcement depends on the dispossessed applicant and "
                   "the court's order. The provision itself provides for the order, not for a fine.", CELL_S),
         Paragraph("<b>Yes</b> \u2014 electoral sincerity and a defined pre-election window.", CELL_S)],
        [Paragraph("<b>Brazil</b><br/>Lei n\u00ba 14.192 of 4 August 2021 (Code of Electoral Procedure art. 323); "
                   "TSE Resolution 23.610/2019 art. 9-B; TSE Resolution 23.732/2024 art. 9-C (S8\u2013S10)", CELL_S),
         Paragraph("Knowingly false facts about parties or candidates, in electoral advertising or during the campaign, "
                   "capable of influencing the electorate (art. 323, caput). Producing, offering or selling video with "
                   "false content attracts the same penalty (\u00a7 1\u00ba); the penalty rises by one-third to one-half "
                   "for internet, social-media or real-time transmission and for gender, race or ethnic "
                   "discrimination (\u00a7 2\u00ba). Resolution 23.732/2024 adds a bar on fabricated content used to spread "
                   "notoriously false or decontextualized facts that could harm the electoral equilibrium (art. 9-C).", CELL_S),
         Paragraph("Candidates, parties and sponsors of electoral advertising for the labelling duties; the electoral "
                   "courts for enforcement. Resolution 23.610/2019 art. 9-B imposes the labelling duty on the person "
                   "using synthetic multimedia in electoral advertising (S9, S10).", CELL_S),
         Paragraph("Synthetic multimedia in electoral advertising must carry an explicit, prominent and accessible "
                   "statement that the content was fabricated or manipulated and which technology was used, at the start "
                   "of the piece; static images also require audiodescription, and watermark or equivalent identification "
                   "is permitted (S9 art. 9-B; S10).", CELL_S),
         Paragraph("No platform scanning duty. The electoral court can act on complaint or investigation, order removal "
                   "and impose the penalties attached to art. 323 \u2014 detention of two months to one year or 120 to "
                   "150 days-fine, aggravated as noted (S8). Resolution 23.732/2024 also requires disposal of "
                   "non-compliant content within the resolution's procedural rules (S10).", CELL_S),
         Paragraph("Electoral courts (TSE and regional courts): removal orders, administrative penalties within the "
                   "electoral process, and the criminal-type sanctions of art. 323. The offence requires knowledge of "
                   "falsity, which is the principal evidential hurdle (S8, S9).", CELL_S),
         Paragraph("<b>Yes</b> \u2014 electoral advertising and the campaign period.", CELL_S)],
        [Paragraph("<b>China</b><br/>Measures for the Administration of Deep Synthesis of Internet Information "
                   "Services, Order No. 12 of the CAC, MIIT and MPS, 25 November 2022, in force 10 January 2023, "
                   "arts. 15\u201322 (S11)", CELL_S),
         Paragraph("Deep synthesis services providing internet information services in China: generated or edited text, "
                   "images, audio, video or virtual scenes, including content that may concern elections. The rules also "
                   "reach technical supporters and app-distribution platforms (S11 arts. 2, 13).", CELL_S),
         Paragraph("Deep synthesis service providers and technical supporters, plus app-store distributors for upload "
                   "review (S11 arts. 7, 13, 19\u201320).", CELL_S),
         Paragraph("All generated or edited content must carry a non-intrusive technical marking and logs (art. 16). "
                   "Services likely to confuse the public \u2014 natural-person text, synthetic or altered voice, face "
                   "generation/replacement/control, immersive realistic scenes, and other content-generation functions "
                   "\u2014 must carry a prominent public notice; other services must provide a marking function and prompt "
                   "users (art. 17). Deleting, altering or concealing a mark is prohibited (art. 18).", CELL_S),
         Paragraph("Providers must review inputs and outputs, maintain feature libraries and logs, report illegal or "
                   "harmful content, and apply warnings, feature limits, suspension or account closure (art. 10); a "
                   "debunking mechanism is required (art. 11). Regulators may order suspension of updates, registrations "
                   "or other services for significant risk and require rectification (art. 21).", CELL_S),
         Paragraph("CAC, telecoms and public-security authorities; administrative penalties under the relevant laws and "
                   "regulations, heavier penalties for serious consequences, public-security penalties, and criminal "
                   "liability where constituted (art. 22). Filing, security assessment and safety audits apply to "
                   "specified services (arts. 15, 19\u201320).", CELL_S),
         Paragraph("<b>No</b> \u2014 general deep-synthesis regulation; electoral material is covered only as one "
                   "category of regulated information.", CELL_S)],
        [Paragraph("<b>Republic of Korea</b><br/>Framework Act on AI Development and Trust-Based Foundation, "
                   "Act No. 21311, art. 31, in force 22 January 2026 (S12, S13)", CELL_S),
         Paragraph("Generative AI outputs and high-impact or generative AI products and services. Article 31 covers "
                   "notice that a service operates on AI, marking that an output was generated by generative AI, and "
                   "clear notice or marking of realistic audio, image or video; artistic or creative works may be "
                   "disclosed without hampering exhibition or enjoyment (S12 art. 31).", CELL_S),
         Paragraph("AI business operators providing high-impact or generative AI products or services (S12 art. 31).", CELL_S),
         Paragraph("Prior notice of AI operation; marking of generative outputs; for outputs indistinguishable from "
                   "reality, notice or marking in a manner users can clearly recognise. Invisible marking requires a "
                   "notice or audio prompt at least once (S12 art. 31(1)\u2013(3); S13).", CELL_S),
         Paragraph("No detection or removal duty appears in the provision examined. The Act is a general transparency "
                   "framework; this brief does not attribute a takedown obligation to it.", CELL_S),
         Paragraph("Enforcement under the Act's general provisions, which are not election-specific and are not "
                   "quantified here; the transparency duties in art. 31 are the operative rule for this review.", CELL_S),
         Paragraph("<b>No</b> \u2014 general AI act; no election-specific provision identified.", CELL_S)],
    ]
    t = Table([ [Paragraph(h, CELL_H) for h in header] ] + rows,
              colWidths=[32 * mm, 40 * mm, 32 * mm, 38 * mm, 42 * mm, 47 * mm, 34 * mm],
              repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#C3CFD8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BACKGROUND", (0, 1), (-1, 1), HexColor("#F2F6F8")),
        ("BACKGROUND", (0, 3), (-1, 3), HexColor("#F2F6F8")),
        ("BACKGROUND", (0, 5), (-1, 5), HexColor("#F2F6F8")),
    ]))
    s.append(t)
    s.append(Paragraph(
        "Table 3. Comparative regulatory matrix. Sources: S1\u2013S14. \u201cNo\u201d in the final column means the instrument "
        "is not election-specific, not that electoral content is unregulated.",
        ParagraphStyle("cap", fontName="LibSans", fontSize=7.2, leading=9.4, textColor=SLATE, spaceBefore=3, spaceAfter=8)))

    s.append(Spacer(1, 3 * mm))
    s.append(callout(
        "The matrix in one sentence",
        "Only one reviewed instrument imposes a platform duty to identify synthetic electoral content, and it does so "
        "on report and against a technology-neutral \u201cstate-of-the-art\u201d standard; the other five rely on marking, "
        "disclosure, judicial cessation or electoral-court process, and none sets a measurable detection target or "
        "requires independent certification of a detector."))
    if csv_path:
        def _plain(cell):
            try:
                return " ".join(cell.getPlainText().split())
            except Exception:
                return " ".join(str(cell).split())

        src_ids = ["S3, S4, S5", "S1, S2", "S6, S7", "S8, S9, S10", "S11", "S12, S13"]
        with open(csv_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["jurisdiction_instrument", "content_trigger", "duty_bearer", "labelling_provenance",
                        "detection_removal", "enforcement", "election_specific", "source_ids"])
            for r, sid in zip(rows, src_ids):
                w.writerow([_plain(c) for c in r] + [sid])
    return s


def s5():
    s = []
    s.append(NextPageTemplate("portrait"))
    s.append(PageBreak())
    s.append(h1("5", "Findings: labelling dominates; detection is thin"))
    s.append(h2("5.1 Labelling is the dominant technique, and its cost is set at creation"))
    s.append(p(
        "Four instruments work mainly by requiring a mark or a statement: the EU AI Act's machine-readable marking "
        "and disclosure duties, China's two-tier marking regime, Korea's notice-and-mark duties, and California's "
        "labelling obligation for content that falls outside the removal window. Brazil sits between the two models: "
        "its resolution requires an explicit, prominent and accessible disclosure in electoral advertising, while its "
        "penal provision reaches knowingly false factual claims rather than synthetic content as such."))
    s.append(p(
        "This matters for cost. A labelling obligation can be engineered into the generation or publishing step, where "
        "the system already knows what it produced, and it does not require the platform to judge authenticity at "
        "scale. A detection obligation must be applied to content that has escaped the creation step, often after "
        "re-encoding, cropping or screenshotting, and it therefore imports the full apparatus of classifiers, human "
        "review and appeals. The regulatory preference for labelling is defensible on efficiency grounds, but it "
        "shifts the burden to provenance infrastructure and to users who strip metadata."))
    s.append(h2("5.2 Only one instrument imposes a genuine identification duty, and it is report-triggered"))
    s.append(p(
        "California is the outlier. Section 20513 requires a large online platform to use state-of-the-art techniques "
        "to identify and remove materially deceptive content about candidates and elections officials, but only after "
        "a report and only within the statutory window. Section 20514 imposes a labelling duty, with a 72-hour response "
        "deadline, for content outside that window. The statute does not define \u201cstate-of-the-art\u201d, does not set a "
        "precision or recall target, and does not require independent validation. In practice that creates a "
        "compliance question that is procedural rather than technical: the platform must be able to show that its "
        "process is current, not that it would have caught a particular video."))
    s.append(p(
        "The other identification-adjacent duties are different in kind. The EU requires providers to make outputs "
        "detectable in machine-readable form, which is a property of the artifact rather than a judgement about a "
        "given video. China requires review of inputs and outputs and the maintenance of detection feature libraries, "
        "which is closer to a detection duty but is embedded in a general content-management regime with its own "
        "disposal measures. Neither provides a campaign-specific reporting channel for candidates."))
    s.append(h2("5.3 Timing: campaign windows create compliance peaks, not just campaign rules"))
    s.append(p(
        "California's windows are the most elaborate: 120 days for candidate and official material, six months for "
        "labelling, and 60 days after the election for elections officials, equipment and the canvass. France's window "
        "opens three months before the month in which general elections begin and closes with the ballot round. Brazil's "
        "rules follow the electoral-advertising cycle. The EU, China and Korea have no campaign-specific timing; their "
        "duties apply continuously."))
    s.append(p(
        "The practical effect is a seasonal workload spike for platforms and a permanent baseline for general laws. "
        "A platform that builds one detection pipeline for continuous use must still tune thresholds and review queues "
        "to the pre-election period, because the legal standard (malice, falsity, likely harm to the election) is "
        "stricter there. Jurisdictions without campaign windows avoid the spike but forgo the legislative signal that "
        "election period is a distinct risk regime. This is a genuine design trade-off, not a defect in any single law."))
    s.append(h2("5.4 Enforcement is dispersed, and independent audit is absent"))
    s.append(p(
        "The reviewed instruments use four enforcement models: judicial interim orders (France), electoral-court "
        "process with criminal-type sanctions (Brazil), regulator-driven administrative penalties with private and "
        "public injunctive actions (California and the EU), and administrative supervision with sectoral penalties "
        "(China). Korea's act operates through general enforcement that this review did not analyse in detail. None "
        "of them creates an independent certification body for detection systems, and none requires a platform to "
        "publish detection performance metrics. The EU's market-surveillance model is the closest to technical audit, "
        "but it audits compliance with the transparency obligation, not the accuracy of a classifier."))
    s.append(p(
        "That absence has a predictable consequence: regulators must rely on complaint investigation, and platforms "
        "bear the burden of demonstrating a reasonable process. Where the law sets no metric, the demonstration is "
        "documentary rather than empirical. A harmonised standard therefore has a choice to make: specify a metric and "
        "create a certification market, or specify a process and accept documentary compliance. The first is more "
        "effective against sophisticated bad actors; the second is cheaper and less prone to false positives."))
    s.append(h2("5.5 Expression, satire and the knowledge requirement"))
    s.append(p(
        "Every reviewed instrument carves out protected speech in some form, and the carve-outs differ in ways that "
        "will determine real-world application. The EU AI Act exempts evidently artistic, creative, satirical, "
        "fictional or analogous works from full disclosure, replacing it with a limited disclosure that does not "
        "hamper display. California exempts satire and parody and certain broadcasters and periodicals. China prohibits "
        "tampering with marks, which protects the integrity of the label rather than the content. Brazil's art. 323 "
        "requires knowledge of falsity, so a good-faith error is not the offence; the TSE resolutions separately require "
        "labelling regardless of falsity, because the disclosure duty is autonomous."))
    s.append(p(
        "The distinction between a labelling duty (which can apply without falsity) and an offence (which usually "
        "requires knowledge, intent or actual malice) is the most useful analytical line in this whole review. It "
        "explains why a regime can be strict about disclosure and lenient about punishment, and why compliance advice "
        "should focus on provenance and disclosure rather than on predicting which videos a court will find malicious."))
    s.append(callout(
        "Answer to the brief's core question",
        "There is no global regime of \u201cdetection mandates\u201d in the strong sense. There is a dense layer of marking, "
        "disclosure and campaign-period takedown rules, plus a single report-triggered identification duty in "
        "California and general review duties in China. Harmonisation should therefore target the labelled artifact, "
        "the reporting channel and the evidence standard for process \u2014 not a universal detector."))
    return s