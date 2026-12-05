#!/usr/bin/env python3
"""Build the Bountix data-portability policy brief PDF (reportlab), target 3,000-4,000 words."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7oweou03sjkc2ploh4aq4h.pdf"

NAVY = HexColor("#12324f")
TEAL = HexColor("#0f6b6b")
LIGHT = HexColor("#eef2f6")
RULE = HexColor("#b9c4ce")
GREY = HexColor("#4a5560")

S = {}
S["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=20, leading=24,
                           textColor=NAVY, alignment=TA_LEFT, spaceAfter=4)
S["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=11, leading=14.5,
                              textColor=GREY, spaceAfter=10)
S["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13.5, leading=16.5,
                        textColor=NAVY, spaceBefore=11, spaceAfter=4)
S["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.8, leading=13.5,
                        textColor=TEAL, spaceBefore=8, spaceAfter=3)
S["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.3, leading=12.3,
                          alignment=TA_JUSTIFY, spaceAfter=5)
S["bullet"] = ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.2, leading=12,
                            alignment=TA_JUSTIFY, spaceAfter=2, leftIndent=10)
S["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=7.5, leading=9.4,
                           textColor=GREY, alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="Helvetica-Bold", fontSize=8.5, leading=10.8,
                             textColor=NAVY, spaceBefore=7, spaceAfter=3)
S["th"] = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7, leading=8.5, textColor=white)
S["td"] = ParagraphStyle("td", fontName="Helvetica", fontSize=6.8, leading=8.3)
S["tdb"] = ParagraphStyle("tdb", fontName="Helvetica-Bold", fontSize=6.8, leading=8.3)
S["ref"] = ParagraphStyle("ref", fontName="Helvetica", fontSize=8.1, leading=10.4,
                         alignment=TA_LEFT, spaceAfter=4, leftIndent=12, firstLineIndent=-12)


def P(text, style="body"):
    return Paragraph(text, S[style])


def H1(text):
    return Paragraph(text, S["h1"])


def H2(text):
    return Paragraph(text, S["h2"])


def B(text):
    return Paragraph(text, S["bullet"], bulletText="-")


def CAPTION(text):
    return Paragraph(text, S["caption"])


def NOTE(text):
    return Paragraph(text, S["small"])


def cell(text, bold=False):
    return Paragraph(text, S["tdb"] if bold else S["td"])


def make_table(data, widths):
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 16 * mm, 192 * mm, 16 * mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 12 * mm,
                     "Data-portability brief  |  3 December 2026")
    canvas.drawRightString(192 * mm, 12 * mm, "Page %d" % doc.page)
    canvas.restoreState()


def cover():
    f = []
    f.append(Spacer(1, 20 * mm))
    f.append(Paragraph("Policy brief", S["small"]))
    f.append(Spacer(1, 3 * mm))
    f.append(Paragraph(
        "Data-portability obligations under emerging privacy statutes: operational implications for cross-border SaaS SMEs",
        S["title"]))
    f.append(Spacer(1, 2 * mm))
    f.append(Paragraph(
        "What access and portability rights require of a small or mid-market software vendor selling remotely across the EU, "
        "California, Brazil, Singapore and Australia", S["subtitle"]))
    f.append(Spacer(1, 7 * mm))

    meta = [
        [cell("Prepared for", True), cell("Bountix research commission, used as a free-standing policy brief")],
        [cell("Subject", True), cell("Data portability and subject-access rights; operational and procurement implications for SaaS SMEs")],
        [cell("Jurisdictions", True), cell("EU (GDPR), California (CCPA/CPRA), Brazil (LGPD), Singapore (PDPA), Australia (Privacy Act 1988)")],
        [cell("Regions", True), cell("Europe, North America, South America, Asia-Pacific, Oceania")],
        [cell("Sources", True), cell("13 public, named sources: primary legislation, regulator guidance and one peer-reviewed empirical study")],
        [cell("Date / status", True), cell("3 December 2026. Desk research; not legal advice; no named-vendor assessment.")],
    ]
    t = Table(meta, colWidths=[34 * mm, 140 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    f.append(t)
    f.append(Spacer(1, 4 * mm))
    f.append(NOTE(
        "Obligations are labelled OBLIGATION where a statute or binding guidance imposes a duty; BEST PRACTICE marks a delivery "
        "choice that reduces cost or risk but is not itself a statutory command. Cost figures are illustrative planning "
        "estimates built from the assumptions with Table 2, not quotations."))
    f.append(PageBreak())
    return f


def executive_summary():
    f = []
    f.append(H1("Executive summary"))
    f.append(P(
        "Five regimes give individuals an enforceable right to a copy of the data a software vendor holds about them: the GDPR "
        "in the EU, the CCPA as amended by the CPRA in California, the LGPD in Brazil, the PDPA in Singapore and the "
        "Privacy Act 1988 in Australia. They cover five world regions and reach vendors whose only connection is a customer, "
        "not an office."))
    f.append(P(
        "The common core is an access duty: tell the person what you hold, provide a copy, and do it free of charge within a "
        "defined period. The differences are scope, format and timing. Only the GDPR and the LGPD use portability in a way "
        "that creates a freestanding expectation of transfer. Article 20 GDPR covers data the subject provided, processed on "
        "consent or contract and by automated means, and requires a structured, commonly used, machine-readable format plus "
        "direct transmission where feasible. LGPD Article 18 adds portability on express request, subject to national "
        "regulation and trade secrets, with a fifteen-day deadline for a complete response under Article 19. California "
        "section 1798.100(d) imposes a portable, readily usable format duty on electronic access delivery, but it is an access "
        "obligation, not a standalone transfer right. Singapore's section 21 requires data in the organisation's possession or "
        "control plus a year of use-and-disclosure information, with no general portability clause. Australia's APP 12 "
        "requires access in the manner requested where reasonable and practicable, with no format or transfer mandate."))
    f.append(P(
        "The problem is rarely the absence of a right. It is the gap between a broad right and a slow, partial or undocumented "
        "process. In 230 real GDPR portability requests, 172, or 74.8 per cent, were completed; the median response took 19 "
        "days, 75 per cent arrived by day 29 and only 85 per cent arrived within a month."))
    f.append(P(
        "This brief recommends a layered approach: a read-only, schema-documented export as the engineering foundation; a "
        "request register with verification, refusal templates and an evidence log; a third-party privacy-operations service "
        "for triage where internal expertise is thin; and full legal outsourcing only for high volume, sensitive data or "
        "contractual pressure. Estimated first-year costs are about USD 32,000, 43,000 and 73,000 respectively; these are "
        "illustrative estimates, not quotations. The export is a product capability, and treating it as a legal afterthought "
        "produces something slow and incomplete."))
    f.append(PageBreak())
    return f


def body():
    f = []
    f.append(H1("1. Purpose, scope and method"))
    f.append(P(
        "This brief asks what a small or mid-market SaaS vendor must do when a customer asks for a copy of the data the vendor "
        "holds, and what changes when the request comes from another jurisdiction. It is written for teams of roughly ten to "
        "two hundred people that sell remotely and usually have no privacy counsel. The scope is five jurisdictions: the "
        "GDPR, the CCPA as amended by the CPRA, the LGPD, the PDPA and the Privacy Act 1988. They cover five world regions "
        "and combine strong access rules with different enforcement cultures and levels of technical specification."))
    f.append(P(
        "The method is statute-first. Each jurisdiction was read through primary legislation and regulator guidance, then "
        "reduced to four dimensions: whether a right exists, what must be delivered and in what form, how long the vendor has, "
        "and what it may charge or refuse. One peer-reviewed study shows how the duties behave in practice. The brief is desk "
        "research, does not survey enforcement, and is not legal advice. An access right entitles an individual to a copy of "
        "their personal data. A portability right additionally allows the individual to move that data to another provider, "
        "by receiving it in reusable form or by asking the vendor to transmit it directly. A DSAR is the request that triggers "
        "either right."))

    f.append(H1("2. What the statutes actually require"))
    f.append(P(
        "Policy discussion treats portability as one obligation. These regimes use it in at least three ways. The first is an "
        "access or copy right: Article 15 GDPR requires confirmation of processing, a copy of the personal data and specified "
        "information about purposes, recipients, retention and safeguards; California Civil Code section 1798.100(a) covers "
        "categories and specific pieces collected; LGPD Articles 18-19 provide confirmation and access, with a complete "
        "statement within fifteen days; PDPA section 21(1) requires data in the organisation's possession or control plus "
        "information about how it has been or may have been used or disclosed in the previous year; and APP 12 requires access "
        "to personal information held."))
    f.append(P(
        "The second is a portability or transfer right. Article 20 GDPR is the clearest: data the subject provided, processed "
        "on consent or contract and by automated means, must be supplied in a structured, commonly used and machine-readable "
        "format, with direct transmission where technically feasible. LGPD Article 18(V) adds portability to another service "
        "or product provider on express request, under national regulation and subject to trade secrets. Neither prescribes a "
        "schema, an API or a fee schedule. The third is a format condition attached to access: California section 1798.100(d) "
        "requires free delivery and, where electronic, a portable and to the extent technically feasible readily usable format "
        "allowing transmission to another entity without hindrance. That is a strong interoperability expectation, but not a "
        "standalone transfer right. Singapore and Australia require access without a format rule; Australia requires the manner "
        "requested only where reasonable and practicable."))
    f.append(P(
        "A single export can therefore satisfy most access duties while satisfying portability only in some jurisdictions. "
        "Export and portability should be separate compliance tests with separate acceptance criteria and evidence."))

    f.append(H1("3. Jurisdiction analyses"))
    f.append(H2("3.1 European Union: GDPR access and Article 20 portability"))
    f.append(P(
        "The GDPR creates access and portability rights. Article 15 requires confirmation of processing, a copy of the personal "
        "data and specified information about purposes, recipients, retention and safeguards. Article 12(3) sets one month from "
        "receipt, extendable by two months with notice within the first month; Article 12(5) makes the response free, with "
        "charges only for manifestly unfounded or excessive requests. Article 20 adds portability: data the subject provided, "
        "processed on consent or contract and by automated means, must be supplied in a structured, commonly used and "
        "machine-readable format, with direct transmission where technically feasible. No format is prescribed. The right is "
        "textually limited to data provided, so inferred and derived profiles fall to Article 15 rather than Article 20. In "
        "230 real requests, Wong and Henderson found 172 completions (74.8 per cent), a 19-day median and 75 per cent by day "
        "29. For vendors, export should be a product surface with a schema and a manifest; self-service is best practice, not "
        "a statutory command."))

    f.append(H2("3.2 California: CCPA/CPRA access and the format condition"))
    f.append(P(
        "California regulates consumer rights rather than portability as a freestanding concept. Section 1798.100(a) gives a "
        "right to categories and specific pieces collected; section 1798.100(d) requires free disclosure and delivery and, "
        "where electronic, a portable and to the extent technically feasible readily usable format allowing transmission to "
        "another entity without hindrance, no more than twice in twelve months. Section 1798.130 sets 45 days, one 45-day "
        "extension with notice in the first period, and makes clear that verification does not extend the clock. Section "
        "1798.135 requires opt-out of sale or sharing within 15 business days. The law reaches for-profit businesses above "
        "USD 25 million revenue, 100,000 consumers or households, or 50 per cent of revenue from selling or sharing. "
        "'Portable and readily usable' is undefined, so the test is reasonableness: a documented JSON or CSV schema with a "
        "data dictionary is defensible where a proprietary binary is not. Delivery on request is required; a self-service "
        "portal is not."))

    f.append(H2("3.3 Brazil: LGPD access, portability and the fifteen-day clock"))
    f.append(P(
        "The LGPD pairs broad access with an express portability right. Article 18 lists confirmation, access, correction, "
        "blocking or erasure, portability, recipient information and consent consequences; portability means transfer to "
        "another service or product provider on express request, under national regulation and subject to trade and industrial "
        "secrecy. Article 19 requires a simplified response immediately or a clear and complete statement within fifteen days, "
        "stating origin, absence of registration, criteria and purpose, in a format that facilitates access, with electronic "
        "or printed delivery at the data subject's choice; requests are free. Article 20 adds a right to review solely "
        "automated decisions, which is not portability. The fifteen-day deadline is the tightest among the five and the easiest "
        "to miss. Trade-secret redaction must be field-level and documented; it is not a licence to withhold everything."))

    f.append(H2("3.4 Singapore: PDPA access, correction and downstream notification"))
    f.append(P(
        "The PDPA is obligation-based. Section 21(1) requires an organisation to provide personal data in its possession or "
        "control, plus information about how it has been or may have been used or disclosed in the previous year, as soon as "
        "reasonably possible. Section 21(2) disapplies the duty for Fifth Schedule matters and section 21(3) permits "
        "withholding where disclosure would threaten another person's safety or health, cause immediate or grave harm to the "
        "requester, reveal another person's data, expose an anonymised source without consent, or contradict the national "
        "interest; the remainder must still be provided and the exclusions notified. The 2021 Regulations require an accurate "
        "and reasonably complete response and, if the organisation cannot comply within 30 days, written notice within that "
        "period of when it will respond. Section 22 requires correction as soon as practicable and, with consent, notice to "
        "prior-year recipients; otherwise the record is annotated. There is no general portability clause or prescribed format, "
        "so the test is completeness of the use-and-disclosure narrative."))

    f.append(H2("3.5 Australia: APP 12 access without a portability mandate"))
    f.append(P(
        "APP 12.1 requires an entity holding personal information to give access on request, and APP 12.4 requires a response "
        "and access in the manner requested if reasonable and practicable. Organisations must respond within a reasonable "
        "period; the OAIC treats 30 calendar days as the general guide, while agencies face a fixed 30 days. Section 6(1) "
        "defines personal information as information or opinion about an identified or reasonably identifiable individual, and "
        "'held' as possession or control of a record. APP 12.5 requires a written refusal with reasons. Australia has no "
        "portability right, no prescribed format and no duty to transmit to a competitor. The 2024 amendments added a statutory "
        "tort for serious invasions of privacy and strengthened enforcement, which raises the stakes for documented refusal "
        "decisions but does not create a transfer duty. APP 12 is the simplest regime to operationalise as read-only export, "
        "provided 'hold' is defined across subsidiaries and support tooling."))

    f.append(H1("4. Cross-cutting patterns"))
    f.append(P(
        "Five patterns matter. First, deadlines differ at the margin: 15 days in Brazil, one month plus two in the EU, 45 plus "
        "45 in California, as-soon-as-possible with 30-day notice in Singapore, and a reasonable period with 30 days as a "
        "guide in Australia. A single service-level target cannot satisfy all five; the practical design is a 15-day priority "
        "path for EU and Brazilian requests and 45 days for the rest. Second, only the GDPR and LGPD create a freestanding "
        "transfer expectation; California attaches a format condition to access; Singapore and Australia are access-only. "
        "Third, format duties are explicit in the EU and California, implied in Brazil through the requirement that data be "
        "stored accessibly, and absent in Singapore and Australia. Fourth, responses are free in all five, with narrow "
        "excessive-request exceptions and trade-secret redaction. Fifth, exemptions - privilege, third-party data, safety, "
        "national interest - vary most, and over-redaction is a common complaint."))

    f.append(H1("5. Enablers and barriers"))
    f.append(P(
        "Enablers are mostly design choices. A canonical data model, a versioned export schema and a manifest of included and "
        "excluded fields make one export usable across the EU, California and Brazil. Cloud bulk APIs, open-source serializers "
        "and automated redaction lower the marginal cost per request. Data catalogues answer the question that delays responses "
        "most often: where does the data live and who holds a copy? Regulator guidance reduces legal-review cost, and enterprise "
        "procurement increasingly treats export and portability as requirements rather than extras. The cost of failed "
        "portability - switching, churn, reputation - gives business sponsors a reason to fund it."))
    f.append(P(
        "Barriers are equally concrete. Data sprawl across application databases, warehouses, search indexes, support tools and "
        "backups means each system may need its own export, schema and retention rule. Derived and inferred data - scores, "
        "segments, embeddings - are personal data in most of these regimes but are not data the user provided, so they sit "
        "under access rather than portability. Identity verification must resist account takeover without creating friction, "
        "and it is where operational cost concentrates. The export is itself a new dataset that must be secured, logged and "
        "deleted. Legal barriers include inconsistent exemption analysis, uncertain territorial scope, processor flow-down and "
        "the interaction with deletion or retention. In most SMEs the binding constraint is data location and identity "
        "proofing, not legal interpretation."))

    f.append(H1("6. Compliance pathways, ranked by implementation cost"))
    f.append(P(
        "Delivering a sufficient response is the outcome; the delivery model is procurement. Three pathways are ranked by "
        "estimated first-year cost for a typical small vendor. Costs are planning estimates, not quotations."))
    f.append(P(
        "Pathway 1, a self-service export tool, gives the data subject an authenticated read-only download with a stable schema, "
        "JSON and CSV output, a manifest, a time-limited link and an audit log. It addresses the format and free-of-charge "
        "elements of GDPR Articles 15 and 20 and California section 1798.100(d), and supports electronic delivery under LGPD "
        "Article 19. It does not cover identity verification, refusal grounds or Singapore's downstream correction notices. "
        "The model assumes 225 one-off hours at USD 95 (about USD 21,400) and about USD 10,400 per year recurring, or about "
        "USD 31,800 in year one. It fits one primary data model, under about 200 requests a year and engineers who own the "
        "feature. The export is best practice; the duty to respond is the obligation."))
    f.append(P(
        "Pathway 2, a third-party privacy-operations or DPO service, runs the register, templates, records of processing and "
        "backlog, and reviews redactions and refusals, but usually does not build the export. It improves process and "
        "documentation and does not transfer liability. The model assumes USD 3,800 set-up, a 200-hour retainer at USD 180 "
        "(about USD 36,000) and USD 3,600 internal administration, or about USD 43,400 in year one. It fits several hundred "
        "to about 1,000 requests a year and a multi-jurisdiction base without a privacy lead. DPO appointment is required "
        "only in limited GDPR cases under Article 37; elsewhere it is best practice or contractual. LGPD separately requires "
        "an encarregado, with simplified treatment for small processing agents."))
    f.append(P(
        "Pathway 3, legal-outsource retention, keeps counsel or a specialist agency for programme design, contract review, "
        "triage and correspondence while the team extracts and delivers. It costs the most and self-services least. The model "
        "assumes 120 counsel hours at USD 450, 100 agency hours at USD 120 and 160 internal hours at USD 45, or about "
        "USD 73,200 in year one. No law requires this model; liability stays with the vendor. It suits high volume, sensitive "
        "data, complaint history or contractual oversight."))
    f.append(P(
        "Adopt Pathway 1 as the engineering foundation, add a narrow legal-review layer from Pathway 2, and reserve Pathway 3 "
        "for volume or risk thresholds. An export without a register and refusal templates will be fast and unusable; a legal "
        "programme without an export will be correct and slow."))

    f.append(CAPTION("Table 1. Requirement checklist mapped to jurisdiction, with the originating article or section."))
    t2 = [[cell("Jurisdiction", True), cell("Requirement", True), cell("Originating provision", True),
           cell("Classification", True), cell("Exemption or limit", True)],
          [cell("EU", True), cell("Provide a copy of personal data and specified information"), cell("GDPR Art. 15"), cell("Obligation"),
           cell("Free of charge; narrow exception for manifestly unfounded or excessive requests")],
          [cell("EU", True), cell("Respond within one month, extendable by two further months"), cell("GDPR Art. 12(3)"), cell("Obligation"),
           cell("Notice of reasons within the first month")],
          [cell("EU", True), cell("Provide data in a structured, commonly used, machine-readable format; direct transmission where technically feasible"),
           cell("GDPR Art. 20(1)-(2)"), cell("Obligation"),
           cell("Only data provided; consent or contract basis; automated means")],
          [cell("California", True), cell("Disclose and deliver specific pieces free of charge; electronic delivery in a portable, readily usable format"),
           cell("Cal. Civ. Code 1798.100(a), (d)"), cell("Obligation"),
           cell("No more than twice in 12 months; verifiable request")],
          [cell("California", True), cell("Disclose, deliver, correct or delete within 45 days, with one 45-day extension"),
           cell("Cal. Civ. Code 1798.130"), cell("Obligation"),
           cell("Notice within the first 45 days; verification does not extend the clock")],
          [cell("California", True), cell("Stop selling or sharing within 15 business days of an opt-out request"),
           cell("Cal. Civ. Code 1798.135"), cell("Obligation"),
           cell("Opt-out right; financial-incentive and notice rules apply")],
          [cell("Brazil", True), cell("Confirmation or access: simplified response immediately, complete statement within 15 days"),
           cell("LGPD Art. 19"), cell("Obligation"),
           cell("Trade and industrial secrecy; format facilitating access")],
          [cell("Brazil", True), cell("Portability to another service or product provider on express request"),
           cell("LGPD Art. 18, V"), cell("Obligation"),
           cell("Per national regulation; trade and industrial secrecy")],
          [cell("Singapore", True), cell("Provide data in possession or control plus 12-month use and disclosure information, as soon as reasonably possible"),
           cell("PDPA s. 21(1)"), cell("Obligation"),
           cell("Fifth Schedule; s. 21(3) exceptions; notify exclusions")],
          [cell("Singapore", True), cell("If unable to comply within 30 days, notify in writing when the response will follow"),
           cell("PDPA Regulations 2021, reg. 5"), cell("Obligation"),
           cell("Underlying duty remains as soon as reasonably possible")],
          [cell("Singapore", True), cell("Correct as soon as practicable and notify prior-year recipients of the correction"),
           cell("PDPA s. 22(2)"), cell("Obligation"),
           cell("Selective notice with consent; annotate if no correction, s. 22(5)")],
          [cell("Australia", True), cell("Give access on request, in the manner requested if reasonable and practicable"),
           cell("APP 12.1, 12.4(b)"), cell("Obligation"),
           cell("Grounds to refuse; written reasons under APP 12.5")],
          [cell("Australia", True), cell("Respond within a reasonable period, with 30 days as the general guide"),
           cell("APP 12.4(a)(ii); OAIC Chapter 12"), cell("Obligation"),
           cell("Agencies: 30 days; reasonableness factors apply")],
          [cell("All", True), cell("Verify identity and respond free of charge for ordinary requests"),
           cell("GDPR Arts. 12(5)-(6); Civ. Code 1798.100(d), 1798.130; LGPD Art. 18; PDPA s. 21; APP 12"), cell("Obligation"),
           cell("Narrow excessive-request exceptions; verification evidence required")]]
    f.append(make_table(t2, [19 * mm, 58 * mm, 41 * mm, 21 * mm, 35 * mm]))
    f.append(NOTE("All rows are legal OBLIGATIONs. Delivery choices - a self-service export, a manifest, a DPO appointment - are "
                 "BEST PRACTICE unless a statute expressly requires the role. The final row is a cross-cutting control, not a "
                 "separate jurisdictional right. Sources: the third column; full references below."))

    f.append(CAPTION("Table 2. Illustrative first-year cost model for the three compliance pathways."))
    t3 = [[cell("Pathway", True), cell("What it includes", True), cell("One-off (USD)", True),
           cell("Recurring (USD/year)", True), cell("First-year total (USD)", True), cell("Rank", True)],
          [cell("1. Self-service export", True),
           cell("Read-only export API, JSON/CSV schema, manifest, delivery links, audit log, 225 hours engineering, QA and documentation"),
           cell("21,400"), cell("10,400"), cell("31,800"), cell("1")],
          [cell("2. Third-party privacy operations or DPO service", True),
           cell("Register, triage templates, records of processing, redaction review, response backlog, plus integration"),
           cell("3,800"), cell("39,600"), cell("43,400"), cell("2")],
          [cell("3. Legal-outsource retention", True),
           cell("Programme design, contract review, DSAR triage, regulatory correspondence; internal extraction retained"),
           cell("0"), cell("73,200"), cell("73,200"), cell("3")]]
    f.append(make_table(t3, [38 * mm, 64 * mm, 22 * mm, 26 * mm, 30 * mm, 12 * mm]))
    f.append(NOTE(
        "Illustrative estimate, not a market quotation. Assumptions for a 12-50 seat SaaS vendor with one primary product and "
        "customers in the five jurisdictions: engineer USD 95 per hour; support and operations USD 45 per hour; outside "
        "counsel USD 450 per hour; agency USD 120 per hour. Pathway 1: 160 development, 40 QA and 25 documentation hours "
        "one-off, plus 90 maintenance and 40 support hours per year. Pathway 2: 200 service hours per year at USD 180, 40 "
        "integration hours and 80 internal hours. Pathway 3: 120 counsel, 100 agency and 160 internal hours per year. "
        "Actual costs depend on request volume, data complexity and jurisdiction mix."))

    f.append(H1("7. Implementation roadmap"))
    f.append(P(
        "Days 0-30 should produce an inventory: every system that can hold personal data, a classification, a mapping to the "
        "five jurisdiction tests, and a DSAR register with a 15-day internal target and a named owner. Days 30-90 should "
        "build or enable export for the highest-volume data model, with schema, manifest, delivery link and audit logging. "
        "Days 90-180 should automate verification, publish refusal templates, test at realistic volume, train support and run "
        "a tabletop exercise. Ongoing work is quarterly regulatory review, redaction review with legal input, and tracking of "
        "median and 90th-percentile response times, not only the deadline. The minimum viable package is six controls: "
        "register, verification, export with manifest, service-level clock, refusal templates and evidence log."))

    f.append(H1("8. Limitations and conclusion"))
    f.append(P(
        "This is desk research based on legislation, regulator guidance and one empirical study. It is not a vendor survey, an "
        "enforcement sample or a product test, and it covers five jurisdictions, not India, Japan, Canada or Mexico. "
        "Thresholds, exemptions and remedies depend on facts unknown here, and law changes. Cost figures are illustrative, "
        "not quotations. Nothing is legal advice; material exposure warrants local counsel. The direction of travel is toward "
        "more complete, machine-readable and timely access. Portability remains narrower, but format expectations in the EU "
        "and California pull the market toward a standard export. For an SME the cheapest compliant path is one documented "
        "export, a request register and a refusal path, with targeted legal review. Building the export is a product "
        "decision; building a compliance function is a procurement decision, and conflating them is where small vendors lose money."))
    return f


def references():
    f = []
    f.append(Paragraph("References", S["h1"]))
    refs = [
        "[1] European Parliament and Council of the European Union. (2016). Regulation (EU) 2016/679 of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data (General Data Protection Regulation). Official Journal of the European Union, L 119. Available at: https://eur-lex.europa.eu/eli/reg/2016/679/oj",
        "[2] European Data Protection Board. (2023). Guidelines 01/2022 on data subject rights - Right of access, version 2.1, adopted 28 March 2023. Available at: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-012022-data-subject-rights-right-access_en",
        "[3] Wong, J. and Henderson, T. (2019). The right to data portability in practice: exploring the implications of the technologically neutral GDPR. International Data Privacy Law, 9(3), 173-191. doi:10.1093/idpl/ipz008. Available at: https://academic.oup.com/idpl/article/9/3/173/5529345",
        "[4] State of California. (2020). California Civil Code section 1798.100, as amended by Stats. 2019, Ch. 757 (AB 1355). California Legislative Information. Available at: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.100",
        "[5] State of California. (2020). California Civil Code section 1798.130, Notice, Disclosure, Correction, and Deletion Requirements. California Legislative Information. Available at: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.130",
        "[6] California Department of Privacy. (2026). California Consumer Privacy Act Regulations, title 11, effective 1 January 2026. Available at: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/03/ccpa_regulations_eff_20260101-1.pdf",
        "[7] Office of the Attorney General, State of California. (n.d.). California Consumer Privacy Act (CCPA). Available at: https://oag.ca.gov/privacy/ccpa",
        "[8] Autoridade Nacional de Proteção de Dados. (2019). Lei n. 13.709, de 14 de agosto de 2018 (Lei Geral de Proteção de Dados Pessoais - LGPD), Articles 18-20. Available at: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm",
        "[9] Attorney-General's Chambers, Singapore. (2012). Personal Data Protection Act 2012, sections 21, 22 and 26, and the Personal Data Protection Regulations 2021, regulations 3-5. Singapore Statutes Online. Available at: https://sso.agc.gov.sg/Act/PDPA2012",
        "[10] Personal Data Protection Commission, Singapore. (2021). Advisory Guidelines on Key Concepts in the Personal Data Protection Act, Chapter 15: The Access and Correction Obligations. Available at: https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/AG-on-Key-Concepts/Advisory-Guidelines-on-Key-Concepts-in-the-PDPA-1-Oct-2021.pdf",
        "[11] Parliament of the Commonwealth of Australia. (1988). Privacy Act 1988 (Cth), section 6(1) and Australian Privacy Principle 12. Available at: https://www.oaic.gov.au/privacy/australian-privacy-principles/read-the-australian-privacy-principles",
        "[12] Office of the Australian Information Commissioner. (n.d.). Guidelines Chapter 12: APP 12 Access to personal information. Available at: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-12-app-12-access-to-personal-information",
        "[13] Information Commissioner's Office, United Kingdom. (n.d.). Right of access. Available at: https://ico.org.uk/for-organisations/dpa-guide/individual-rights/right-of-access/",
    ]
    for r in refs:
        f.append(Paragraph(r, S["ref"]))
    return f


def build():
    doc = BaseDocTemplate(
        OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=18 * mm, bottomMargin=20 * mm,
        title="Data-portability obligations under emerging privacy statutes",
        author="Policy research brief", subject="Cross-border SaaS SME compliance")
    frame = Frame(18 * mm, 20 * mm, 174 * mm, 262 * mm, id="main")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

    story = cover() + executive_summary() + body() + [PageBreak()] + references()
    doc.build(story)


if __name__ == "__main__":
    build()
