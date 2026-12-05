#!/usr/bin/env python3
"""Build the Bountix research report: digital identity verification and consumer trust."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                               Spacer, Table, TableStyle, PageBreak)
from reportlab.graphics.shapes import Drawing, Rect, String, Line

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7r1gny03tzkc2ped960i5i.pdf"

INK = colors.HexColor("#14213d")
ACCENT = colors.HexColor("#1f4e79")
LIGHT = colors.HexColor("#e8eef5")
RULE = colors.HexColor("#9fb3c8")
GREY = colors.HexColor("#1a1a1a")
SUBGREY = colors.HexColor("#3d4a5c")

BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=13.0,
                     alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=GREY)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13.5, leading=16.5,
                   textColor=ACCENT, spaceBefore=12, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.6, leading=13.5,
                   textColor=INK, spaceBefore=8, spaceAfter=4)
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=19, leading=22.5,
                      textColor=INK, spaceAfter=4)
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=10.2, leading=13.5,
                    textColor=SUBGREY, spaceAfter=10)
CAP = ParagraphStyle("cap", fontName="Helvetica-Oblique", fontSize=7.6, leading=9.6,
                    textColor=SUBGREY, spaceBefore=3, spaceAfter=8)
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.1, leading=8.7, textColor=GREY)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")
CELLH = ParagraphStyle("cellh", parent=CELL, fontName="Helvetica-Bold", textColor=colors.white)
REF = ParagraphStyle("ref", fontName="Helvetica", fontSize=7.9, leading=10.2,
                    spaceAfter=3.5, alignment=TA_JUSTIFY)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 272 * mm, 192 * mm, 272 * mm)
    canvas.setFont("Helvetica", 7.4)
    canvas.setFillColor(SUBGREY)
    canvas.drawString(18 * mm, 275 * mm,
                     "Digital identity verification and consumer trust in borderless fintech")
    canvas.drawRightString(192 * mm, 275 * mm, "Research report | December 2026")
    canvas.line(18 * mm, 17 * mm, 192 * mm, 17 * mm)
    canvas.drawString(18 * mm, 12.5 * mm,
                     "Independent research deliverable. Sources cited in text and listed in References.")
    canvas.drawRightString(192 * mm, 12.5 * mm, "Page %d" % doc.page)
    canvas.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=26 * mm, bottomMargin=22 * mm,
    title="Digital Identity Verification Standards and Consumer Trust Dynamics",
    author="Research report", subject="Fintech identity verification, trust and regulation")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=header_footer)])

S = []
S.append(Paragraph("Digital Identity Verification Standards and Consumer Trust Dynamics "
                   "Across Borderless Fintech Services", TITLE))
S.append(Paragraph("A junior-level research report comparing verification methods, trust and conversion "
                   "behaviour, and regulatory divergence across markets", SUB))

S.append(Paragraph("1. Executive summary", H1))
S.append(Paragraph(
    "Cross-border onboarding sits between two pressures: each jurisdiction requires proof of who the "
    "customer is, and customers abandon at the first step that feels opaque or invasive. This report "
    "maps five verification archetypes used by global and regional entrants — document and selfie "
    "proofing with liveness, biometric authentication, passkeys and other phishing-resistant "
    "authenticators, consent-based data aggregation, and decentralised identifiers with verifiable "
    "credentials — and assesses what public evidence says about trust and conversion for each.", BODY))
S.append(Paragraph(
    "The evidence is uneven. The strongest quantitative findings come from two places: FIDO Alliance "
    "measurements across member deployments, where 93% of accounts were eligible for passkeys, 36% "
    "carried one, passkeys accounted for 26% of sign-ins, and reported login success was 93% against "
    "63% for other methods; and Singapore's Singpass and MyInfo operations, where 97% of citizens and "
    "permanent residents aged 15 and above hold an account, and data prefill reduced application time "
    "by up to 80% with businesses reporting approval gains of up to 15%.", BODY))
S.append(Paragraph(
    "Biometric performance is the weakest link. NIST's face-recognition evaluations found false-positive "
    "rates varying by factors of 10 to 100 across demographic groups, while false negatives varied by "
    "less than 3. In one comparison the false-match rate for Nigerian women aged 65 and over was 1 in 35 "
    "against 1 in 26,000 for Polish men aged 35 to 50 at a common threshold. For a fintech that asymmetry "
    "becomes abandonment, repeat attempts and support cost — the main reason that a better algorithm does "
    "not automatically produce higher trust.", BODY))
S.append(Paragraph(
    "Regulatory pressure is not a single gradient. The European Union is moving toward a mandated, "
    "wallet-based acceptance model with a 2026 deadline; India builds consent-based intermediary "
    "architecture under Reserve Bank of India directions; Singapore relies on government-issued "
    "authoritative data plus consent; the United States treats NIST guidance as non-binding for private "
    "market participants. Section 6 identifies where evidence on long-term trust, portability and real-world "
    "capture performance remains thin.", BODY))
S.append(PageBreak())

S.append(Paragraph("2. Scope, method and evidence quality", H1))
S.append(Paragraph(
    "This is a desk review of published standards, regulator and government publications, and one large "
    "industry measurement effort. It commissions no survey, runs no experiment and accesses no proprietary "
    "vendor benchmark. Claims about consumer behaviour therefore rest on three evidence types: standards "
    "texts that specify what a method must achieve; government-published adoption and outcome statistics; "
    "and federally evaluated accuracy measurements. Industry survey data are used only where sample size, "
    "field dates and question wording are reported.", BODY))
S.append(Paragraph(
    "The evidence is not commensurable. A login success rate from nine enterprise deployments is not a "
    "market penetration figure. A prefill time saving reported by businesses using MyInfo is not a trust "
    "measure. A false-match rate from an algorithm benchmark is not an observed customer outcome. Where "
    "this report quotes a number, the source is named in the sentence or in the reference list. Where a "
    "judgement is the author's synthesis of cited material, it is labelled as an analyst judgement. Figures "
    "that circulate widely in industry commentary but rest on non-comparable baselines are reported only "
    "as directional observations.", BODY))


S.append(Paragraph("3. Verification archetypes", H1))
S.append(Paragraph("3.1 Document and selfie proofing with liveness", H2))
S.append(Paragraph(
    "This is the default onboarding path for most cross-border fintechs. The customer presents a "
    "government-issued identity document and a live selfie; the service checks document integrity and "
    "data quality, runs a liveness or presentation-attack detection step, compares the selfie with the "
    "portrait, and returns a pass, a fail or an identity tier. NIST SP 800-63A-4 (2025) treats this work "
    "as identity proofing and enrollment rather than as a single authentication step: it introduces fraud "
    "management requirements, guidance on digital injection prevention and forged-media detection, and "
    "requirements for provider privacy risk assessments, while adjusting evidence-collection expectations "
    "for its lowest assurance level. Its costs are effort, "
    "elapsed time and sensitivity to document quality, name transliteration and address formats that differ "
    "between the document and the application. For migrants, customers who changed names, and users in "
    "jurisdictions with nonstandard ID layouts, the method fails for reasons that have nothing to do with "
    "identity.", BODY))

S.append(Paragraph("3.2 Biometric authentication", H2))
S.append(Paragraph(
    "Biometrics perform two distinct jobs that are often conflated. As a proofing input, a face or finger "
    "measurement is matched against a reference stored at enrollment. As a day-to-day authenticator, the same "
    "measurement unlocks a device or confirms a high-value transaction without a secret. NIST IR 8280 (2019) "
    "is the clearest public account of how much these systems differ by population: false-positive rates "
    "often varied by factors of 10 to beyond 100, driven mainly by race and by sex, whereas false-negative "
    "differences were usually smaller than a factor of 3. Highest false-positive rates appeared for West and "
    "East African and East Asian subjects, lowest for East European subjects; false positives ran 2 to 5 "
    "times higher in women than men; and rates were elevated for the elderly and for young children. In "
    "border-crossing imagery, false negatives were generally higher for people born in Africa and the "
    "Caribbean, with the effect stronger among older applicants. NIST IR 8429 (2022) makes the practical "
    "consequence concrete: at a threshold set to reach a false-match rate of 1 in 25,000 for Polish men aged "
    "35 to 50, Nigerian women aged 65 and over showed a false-match rate of about 1 in 35.", BODY))
S.append(Paragraph(
    "Two design points follow. First, error rates are threshold choices, not fixed properties: raising the "
    "bar reduces false matches and increases false rejections, so a vendor's headline accuracy is meaningless "
    "without the operating point. Second, the two error types have opposite commercial meanings. A false "
    "match is a security event; a false non-match is a conversion event. For onboarding, the second usually "
    "costs more, and it lands disproportionately on the customers least able to retry.", BODY))

S.append(Paragraph("3.3 Passkeys and phishing-resistant authenticators", H2))
S.append(Paragraph(
    "A passkey is a credential generated by an authenticator and bound to the relying party's origin, so a "
    "phishing site cannot obtain a usable assertion even if the user is deceived. NIST SP 800-63-4 (2025) "
    "adds explicit options for phishing-resistant authentication, permits synced authenticators at its second "
    "assurance level, treats wallets as authenticators, and prepares the framework for mobile driver's "
    "licenses and verifiable credentials. Adoption evidence is more mixed than the security case. FIDO "
    "Alliance (2025a) reports, across nine participating organisations, an average of 93% of accounts "
    "eligible for passkeys, 36% of accounts carrying an enrolled passkey, and passkeys used in 26% of all "
    "sign-ins; reported login success was 93% for passkeys against 63% for other methods, with participants "
    "also reporting a 73% reduction in login time and up to an 81% reduction in sign-in-related help-desk "
    "incidents. FIDO Alliance (2025b) found, in a survey of 1,389 adults across the US, UK, China, South "
    "Korea and Japan, that 69% had enabled passkeys on at least one account, 54% considered them more "
    "convenient than passwords and 53% more secure, while 48% of the world's top 100 websites supported "
    "passkeys. These are self-reported, organisation-selected and market-specific findings, not population "
    "estimates.", BODY))

S.append(Paragraph("3.4 Consent-based data aggregation and KYC reuse", H2))
S.append(Paragraph(
    "A different logic avoids re-proving identity at every service. The customer consents to an intermediary "
    "retrieving verified attributes from authoritative sources, and the receiving service accepts those "
    "attributes instead of repeating checks. India's Account Aggregator framework, established by the Reserve "
    "Bank of India's Master Direction of 2 September 2016, permits no retrieval, sharing or transfer of "
    "financial information without an explicit, standardised consent artefact; account aggregators are "
    "non-bank financial companies that cannot retain the data and may pass it only to regulated information "
    "users. By 31 March 2026 the Department of Financial Services reported 179 financial information "
    "providers, 989 information users, 2.88 billion accounts enabled for sharing and 284.6 million accounts "
    "linked by users. Singapore's MyInfo performs a comparable function for government and business forms: "
    "roughly 200,000 transactions a day, with prefill reducing application time by up to 80% and businesses "
    "reporting up to a 15% higher approval rate from better data quality. ", BODY))

S.append(Paragraph("3.5 Decentralised identifiers and verifiable credentials", H2))
S.append(Paragraph(
    "Decentralised identifiers give an entity a globally resolvable identifier not controlled by a single "
    "registry, and verifiable credentials let an issuer hold a signed assertion — an age, an address, a "
    "qualification — that a verifier can check without contacting the issuer. The regulatory direction in "
    "Europe is now explicit: Regulation (EU) 2024/1183, in force on 20 May 2024, requires member states to "
    "offer at least one European Digital Identity Wallet by the end of 2026, obliges service providers that "
    "are legally required to identify customers to accept the wallet for authentication, and defines "
    "attribute attestations with cross-border legal effect under data-minimisation and user-control rules. "
    "NIST SP 800-63-4 (2025) prepares the US framework for mobile driver's licenses and verifiable "
    "credentials. Open engineering questions are the bottlenecks: how verifiers discover trusted issuers, how "
    "trust lists are governed, how a wallet recovers from device loss, and why a credential is only as "
    "strong as the assurance level behind its issuer.", BODY))

S.append(PageBreak())
S.append(Paragraph("4. What the evidence says about trust and conversion", H1))
S.append(Paragraph("4.1 Friction, abandonment and password pain", H2))
S.append(Paragraph(
    "The most reliable consumer finding in this review is that abandonment is driven by credential failure "
    "more than by biometric failure. In the FIDO Alliance's 2025 survey, 36% of respondents reported that at "
    "least one of their accounts had been compromised because of weak or stolen passwords, and 48% said they "
    "had abandoned an online purchase because they forgot a password. Awareness is high among the surveyed "
    "markets — 74% had heard of passkeys and 69% had enabled one somewhere — but enablement is uneven: "
    "38.4% said they had enabled passkeys on every account where possible, 30.6% on at least one, and in "
    "Japan 44.3% answered that they did not know. ", BODY))
S.append(Paragraph("4.2 Success rates and their commercial reading", H2))
S.append(Paragraph(
    "The FIDO Passkey Index reports a 93% login success rate for passkeys against 63% for other methods, a "
    "73% reduction in login time, and up to 81% fewer sign-in-related help-desk incidents. Read carefully, "
    "these support a narrow claim: in participating deployments, passkey flows produced fewer failed "
    "authentications and shorter sessions than the comparison methods those deployments also used. They do "
    "not show that passkeys cause higher conversion in a market where the alternative is a well-implemented "
    "one-time code, nor do they isolate the effect of authentication from the rest of the onboarding flow. "
    "The Singapore data answer a different question: there, the measured effect was on application completion "
    "rather than on authentication, with prefill cutting application time by up to 80% and associated with "
    "up to 15% higher approval rates. ", BODY))
S.append(Paragraph("4.3 Fairness, error asymmetry and perceived legitimacy", H2))
S.append(Paragraph(
    "Trust in a verification flow is partly a judgement about whether the system will recognise you. The "
    "NIST evaluations quantify why that judgement is well founded: false-positive differentials of 10 to 100 "
    "times, with false negatives typically varying by less than 3, and a documented example in which the "
    "false-match rate for one demographic group was more than 700 times that of another at a common threshold. "
    "When a customer experiences repeated failure, the interpretation they reach is rarely 'the threshold is "
    "set for security'; it is 'this system does not work for people like me'. That interpretation has a direct "
    "cost in retry rate, support contacts and abandonment, and it is harder to recover from an initial "
    "negative impression than a later improvement in error rates. Analyst judgement, not a measured effect: "
    "the fairness literature reviewed here supports a mechanism, not a quantified conversion loss.", BODY))


S.append(Paragraph("5. Regulatory divergence", H1))
S.append(Paragraph(
    "Regulatory pressure differs less in intensity than in mechanism. Some regimes mandate a specific "
    "acceptance outcome, some mandate a consent architecture, and some publish guidance that private firms "
    "adopt voluntarily. The distinction determines who bears the cost of compliance and where the friction "
    "lands.", BODY))

S.append(Paragraph("5.1 European Union: mandated acceptance by a deadline", H2))
S.append(Paragraph(
    "The European Digital Identity Framework Regulation (EU) 2024/1183, in force on 20 May 2024, requires "
    "each member state to provide at least one European Digital Identity Wallet, and requires service "
    "providers legally obliged to identify their customers to accept the wallet for authentication. The "
    "framework emphasises privacy by design, strict data minimisation and user control over which attributes "
    "are released, and creates attribute attestations — address, age, qualifications, payment data — that can "
    "travel with legal effect across borders. For a fintech, the consequence is that verification becomes "
    "partly a wallet-interoperability problem: the firm must integrate a certified wallet, map assurance "
    "levels, and decide what to do when a wallet asserts an attribute the firm cannot independently corroborate. "
    "Acceptance obligations arrive on a schedule, which converts a long engineering question into a dated "
    "project.", BODY))

S.append(Paragraph("5.2 India: consent architecture with a regulated intermediary", H2))
S.append(Paragraph(
    "India's approach is not a universal wallet but a consent-and-relay model. The Reserve Bank of India's "
    "2016 Master Direction requires explicit consent as the precondition for any data movement, imposes "
    "standardised consent artefacts, and restricts account aggregators to a relay function in which the data "
    "is not retained. Regulation therefore shapes the data flow — who may hold what, for how long, with what "
    "notice — more than the biometric or document technology chosen. The result is that a fintech can onboard "
    "with an aggregator and still perform its own risk assessment, but it inherits the aggregator's licence "
    "and consent-handling obligations. The Department of Financial Services' 2026 progress figures, covering "
    "179 information providers and 989 information users, indicate that the plumbing is largely in place; "
    "adoption of linking, at 284.6 million accounts against 2.88 billion enabled, is the metric that matters "
    "for conversion.", BODY))

S.append(Paragraph("5.3 Singapore: authoritative data and consent at the point of use", H2))
S.append(Paragraph(
    "Singapore combines a near-universal national identity account with a data-sharing layer. Singpass held "
    "more than 4.5 million users, covering 97% of citizens and permanent residents aged 15 and above, by "
    "2022, and supported over 2,000 services from more than 700 organisations, with more than 350 million "
    "personal and corporate transactions a year. MyInfo adds consented prefill: about 200,000 transactions a "
    "day, with up to 80% less application time and reported approval gains of up to 15%. "
    "Regulatory pressure operates through access to government-held data and service-level requirements rather than a mandate that every private verifier use one method, which anchors high baseline trust in the identity source and lowers the perceived risk of a second check.", BODY))

S.append(Paragraph("5.4 The United States: standards that are not law for private firms", H2))
S.append(Paragraph(
    "NIST SP 800-63-4 (2025) is a guidance publication for identity proofing, authentication and federation; "
    "it is not itself a statute and does not bind private market participants. Its influence comes from "
    "adoption by federal agencies and from the fact that its assurance levels give the market a shared vocabulary "
    "for comparing methods. This is a meaningful regulatory difference: a US fintech faces state-level "
    "requirements, sector rules and contractual expectations, while the federal baseline is a reference model. "
    "", BODY))

S.append(Paragraph("5.5 What the divergence produces", H2))
S.append(Paragraph(
    "Three patterns follow. First, the cost of verification is distributed differently: in the EU it is "
    "front-loaded into wallet integration, in India it is carried by a licensed intermediary, in Singapore it "
    "is absorbed by government data holdings, and in the US it is negotiated contract by contract. Second, "
    "cross-border portability is not implied by local compliance: a verification performed for one regulator "
    "does not automatically satisfy another's assurance expectations. Third, trust is local: a customer with a well-known national identity account will rate an unfamiliar foreign verifier differently from one without such an account, so global templates over-simplify the experience for a minority of users.", BODY))

S.append(Paragraph("Table 2. Regulatory posture by jurisdiction", H2))
t2_data = [[Paragraph("Jurisdiction", CELLH), Paragraph("Instrument and date", CELLH),
           Paragraph("Core requirement", CELLH), Paragraph("Effect on verification design", CELLH)],
          [Paragraph("European Union", CELLB), Paragraph("Regulation (EU) 2024/1183, in force 20 May 2024", CELL),
           Paragraph("Member states to offer a wallet by end-2026; obliged verifiers must accept it; data minimisation and attribute attestations", CELL),
           Paragraph("Wallet integration and assurance mapping become dated project work; cross-border attribute exchange", CELL)],
          [Paragraph("India", CELLB), Paragraph("RBI Master Direction, 2 September 2016", CELL),
           Paragraph("No data movement without explicit standardised consent; aggregators do not retain data", CELL),
           Paragraph("Consent UX and intermediary contracting dominate; own risk assessment still required", CELL)],
          [Paragraph("Singapore", CELLB), Paragraph("National digital identity and MyInfo programmes, 2020s", CELL),
           Paragraph("Access to government-held data with consent; service and data-quality requirements", CELL),
           Paragraph("Prefill and single-source verification; trust anchored in the identity source", CELL)],
          [Paragraph("United States", CELLB), Paragraph("NIST SP 800-63-4, July 2025 (guidance)", CELL),
           Paragraph("No statutory mandate for private firms; assurance-level framework and federal adoption", CELL),
           Paragraph("Assurance vocabulary standardises comparison; compliance is state-, sector- and contract-specific", CELL)]]
t2 = Table(t2_data, colWidths=[24 * mm, 38 * mm, 52 * mm, 58 * mm], repeatRows=1)
t2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
S.append(t2)
S.append(Paragraph(
    "Sources: European Commission (2025); Interoperable Europe Portal (2026); Reserve Bank of India (2016); "
    "Government of India, Department of Financial Services (2026); Ministry of Digital Development and "
    "Information, Singapore (2022); NIST (2025). This table synthesises those sources; the "
    "'effect' column is analyst judgement.", CAP))

S.append(PageBreak())
S.append(Paragraph("6. Where the evidence is thin", H1))
S.append(Paragraph(
    "Four gaps matter for a team designing a cross-border product. First, longitudinal trust: no public source "
    "follows a customer through repeated verification events to test whether early failure predicts later "
    "abandonment. Second, portability: assurance is defined locally and there is little evidence on how much "
    "of a verification result survives a border. Third, real-world capture: benchmark accuracy assumes "
    "controlled conditions, while onboarding happens on low-end devices, in variable light, for users whose "
    "documents and names do not match template expectations; NIST's finding that image quality drives false "
    "negatives points to a lever vendors under-report. Fourth, intermediary risk: consent-based aggregation "
    "shifts trust to a party the customer did not choose, and the public record describes the rules and "
    "volumes, not the customer's assessment. A fifth gap is methodological: most public numbers are "
    "producer-reported, and few evaluations compare methods on the same population and journey, so claims "
    "that one method converts better should be treated as hypotheses.", BODY))

S.append(Paragraph("7. Conclusion", H1))
S.append(Paragraph(
    "Verification method and regulatory context are not separable. Passkeys reduce a specific failure mode — "
    "phishing and credential reuse — and the reported success and time gains are consistent with that, but "
    "they do not address the failure modes that dominate cross-border onboarding: document mismatch, name "
    "variation, image quality and unfamiliarity with the service. Consent-based aggregation and wallet-based "
    "interoperability reduce repetition of checks while moving trust onto intermediaries and standards "
    "bodies. The practical implication is layered: choose the method that matches the risk and the regulator, "
    "measure failure by demographic group and by step rather than in aggregate, and treat a low global success "
    "rate as a signal that some segment is being excluded. ", BODY))

S.append(Paragraph("Figure 1. Passkey deployment and login performance, participating FIDO Alliance deployments", H2))
fig = Drawing(174 * mm, 62 * mm)

def draw_lab(x, y, lines):
    if isinstance(lines, str):
        lines = [lines]
    for i, ln in enumerate(lines):
        fig.add(String(x, y - i * 3.0 * mm, ln, fontName="Helvetica", fontSize=6.2,
                      textAnchor="middle", fillColor=GREY))
ax, ay, aw, ah = 14 * mm, 12 * mm, 72 * mm, 40 * mm
vals_a = [93, 36, 26]
labels_a = [["Accounts", "eligible"], ["Accounts with", "enrolled passkey"], ["Share of", "all sign-ins"]]
barw = 15 * mm
gap = (aw - 3 * barw) / 2
for i, (v, lab) in enumerate(zip(vals_a, labels_a)):
    x = ax + i * (barw + gap)
    h = (v / 100.0) * (ah - 9 * mm)
    fig.add(Rect(x, ay, barw, h, fillColor=ACCENT, strokeColor=None))
    draw_lab(x + barw / 2, ay - 3.0 * mm, lab)
    fig.add(String(x + barw / 2, ay + h + 1.2 * mm, str(v) + "%", fontName="Helvetica-Bold",
                  fontSize=6.6, textAnchor="middle", fillColor=INK))
fig.add(String(ax + aw / 2, ay + ah + 7 * mm, "A. Adoption and usage (%)", fontName="Helvetica-Bold",
              fontSize=7.2, textAnchor="middle", fillColor=INK))

bx, by, bw, bh = 104 * mm, 12 * mm, 64 * mm, 40 * mm
vals_b = [93, 63]
labels_b = ["Passkey", "Other methods"]
barw2 = 17 * mm
gap2 = (bw - 2 * barw2) / 3
for i, (v, lab) in enumerate(zip(vals_b, labels_b)):
    x = bx + i * (barw2 + gap2)
    h = (v / 100.0) * (bh - 9 * mm)
    fig.add(Rect(x, by, barw2, h, fillColor=colors.HexColor("#4a7ba7"), strokeColor=None))
    draw_lab(x + barw2 / 2, by - 3.0 * mm, lab)
    fig.add(String(x + barw2 / 2, by + h + 1.2 * mm, str(v) + "%", fontName="Helvetica-Bold",
                  fontSize=6.6, textAnchor="middle", fillColor=INK))
fig.add(String(bx + bw / 2, by + bh + 7 * mm, "B. Reported login success (%)", fontName="Helvetica-Bold",
              fontSize=7.2, textAnchor="middle", fillColor=INK))
fig.add(Line(ax, by + 2 * mm, ax + aw, by + 2 * mm, strokeColor=RULE, strokeWidth=0.6))
fig.add(Line(bx, by + 2 * mm, bx + bw, by + 2 * mm, strokeColor=RULE, strokeWidth=0.6))
S.append(fig)
S.append(Paragraph(
    "Information basis: FIDO Alliance (2025a), FIDO Passkey Index (October 2025), pp. 11-12 and 66-77: 93% of "
    "accounts eligible, 36% of accounts with an enrolled passkey, 26% of all sign-ins using passkeys, and "
    "reported login success of 93% for passkeys versus 63% for other methods. Panel A mixes three different "
    "denominators (accounts, and sign-ins) as defined by the source; Panel B compares two authentication "
    "methods within the same deployments. Figures are self-reported by participating organisations and are "
    "not market estimates. Sections 3.3 and 4.2 use exactly these values.", CAP))

S.append(Paragraph("Table 1. Verification methods, trust and compliance trade-offs", H2))
t1_data = [[Paragraph("Method", CELLH), Paragraph("Typical cross-border use", CELLH),
           Paragraph("Trust and conversion signal", CELLH),
           Paragraph("Compliance and operational load", CELLH), Paragraph("Evidence basis", CELLH)],
          [Paragraph("Document and selfie proofing with liveness", CELLB),
           Paragraph("Initial KYC for accounts, loans and onboarding at scale", CELL),
           Paragraph("High legal legibility and auditability; conversion sensitive to document quality and name mismatch", CELL),
           Paragraph("Heavy: document verification, liveness, fraud management, record-keeping; high per-case cost", CELL),
           Paragraph("NIST SP 800-63A-4 (2025); NIST IR 8280 (2019)", CELL)],
          [Paragraph("Biometric authentication", CELLB),
           Paragraph("Device unlock, step-up, kiosk or in-person verification", CELL),
           Paragraph("Fast and preferred when it works; error asymmetry can exclude groups and raise retries", CELL),
           Paragraph("Moderate technology load, high fairness and testing obligations; threshold tuning required", CELL),
           Paragraph("NIST IR 8280 (2019); NIST IR 8429 (2022)", CELL)],
          [Paragraph("Passkeys / phishing-resistant authenticators", CELLB),
           Paragraph("Login and step-up, replacing passwords and OTPs", CELL),
           Paragraph("Reported higher success and shorter sessions; adoption uneven and familiarity-dependent", CELL),
           Paragraph("Moderate: credential management, account recovery, device and syncing policy", CELL),
           Paragraph("FIDO Alliance (2025a, 2025b); NIST SP 800-63-4 (2025)", CELL)],
          [Paragraph("Consent-based data aggregation / KYC reuse", CELLB),
           Paragraph("Loan, wealth and account-linking workflows; form prefill", CELL),
           Paragraph("Strong completion gains where data is authoritative; trust depends on the intermediary", CELL),
           Paragraph("High regulatory load: consent artefacts, licensing, data-minimisation and retention limits", CELL),
           Paragraph("RBI (2016); Govt of India DFS (2026); MDDI Singapore (2022)", CELL)],
          [Paragraph("Decentralised identifiers and verifiable credentials", CELLB),
           Paragraph("Portable attributes, age and entitlement checks, wallet-mediated verification", CELL),
           Paragraph("Potentially high convenience and portability; trust depends on issuer assurance and trust-list governance", CELL),
           Paragraph("Evolving: wallet integration, trust registry design, recovery, certification", CELL),
           Paragraph("European Commission (2025); NIST SP 800-63-4 (2025)", CELL)]]
t1 = Table(t1_data, colWidths=[30 * mm, 33 * mm, 38 * mm, 42 * mm, 35 * mm], repeatRows=1)
t1.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
]))
S.append(t1)
S.append(Paragraph(
    "Analyst synthesis of the cited sources. Trust and compliance entries are qualitative judgements, not "
    "measured scores; no numeric conversion or cost figures are asserted. Evidence basis identifies the source "
    "each row draws on.", CAP))

S.append(Paragraph("References", H1))
refs = [
    "European Commission (2025). European Digital Identity (EUDI) Regulation. Digital Strategy, European Commission. https://digital-strategy.ec.europa.eu/en/policies/eudi-regulation",
    "FIDO Alliance (2025a). FIDO Passkey Index, October 2025. https://fidoalliance.org/wp-content/uploads/2025/10/FIDO-Passkey-Index-October-2025.pdf",
    "FIDO Alliance (2025b). Consumer Password and Passkey Trends, World Password Day 2025. https://fidoalliance.org/wp-content/uploads/2025/04/World-Password-Day-2025-Final.pdf",
    "Government of India, Department of Financial Services (2026). Account Aggregator Framework. https://financialservices.gov.in/account-aggregator-framework",
    "GovTech Singapore and World Bank (2022). National Digital Identity and Government Data Sharing in Singapore: A Case Study of Singpass and APEX (Abridged Report). https://www.developer.tech.gov.sg/assets/files/GovTech%20World%20Bank%20NDI%20APEX%20report%20(abridged%20version).pdf",
    "Interoperable Europe Portal (2026). Electronic identification and trust services including e-signatures (Rolling Plan 2026). European Commission. https://interoperable-europe.ec.europa.eu/collection/rolling-plan-ict-standardisation/electronic-identification-and-trust-services-including-e-signatures-rp-2026",
    "Ministry of Digital Development and Information, Singapore (2022). Singpass: Singapore's National Digital Identity (Factsheet). https://www.mddi.gov.sg/newsroom/singpass-factsheet-02032022/",
    "Ministry of Digital Development and Information, Singapore (2025). MyInfo. Singapore Government Developer Portal. https://www.developer.tech.gov.sg/products/categories/digital-identity/myinfo/overview",
    "National Institute of Standards and Technology (2019). Face Recognition Vendor Test (FRVT) Part 3: Demographic Effects, NISTIR 8280. https://doi.org/10.6028/NIST.IR.8280",
    "National Institute of Standards and Technology (2022). Face Recognition Vendor Test (FRVT) Part 8: Summarizing Demographic Differentials, NISTIR 8429. https://pages.nist.gov/frvt/reports/demographics/nistir_8429.pdf",
    "National Institute of Standards and Technology (2025a). Digital Identity Guidelines, NIST SP 800-63-4. July 2025. https://csrc.nist.gov/pubs/sp/800/63/4/final",
    "National Institute of Standards and Technology (2025b). Digital Identity Guidelines: Identity Proofing and Enrollment, NIST SP 800-63A-4. July 2025. https://csrc.nist.gov/pubs/sp/800/63a/4/final",
    "Reserve Bank of India (2016). Master Direction — Non-Banking Financial Company — Account Aggregator (Reserve Bank) Directions, 2016. https://rbi.org.in/Scripts/NotificationUser.aspx?Id=10598",
]
for i, r in enumerate(refs, 1):
    S.append(Paragraph("%d. %s" % (i, r), REF))

doc.build(S)
print("built", OUT)
