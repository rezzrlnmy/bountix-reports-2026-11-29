#!/usr/bin/env python3
"""Build the Bountix policy brief PDF (reportlab)."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                               Spacer, Table, TableStyle, PageBreak)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DJ", FONT_DIR + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJ-B", FONT_DIR + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJ-I", FONT_DIR + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DJ-BI", FONT_DIR + "DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFont(TTFont("DJM", FONT_DIR + "DejaVuSansMono.ttf"))

NAVY = colors.HexColor("#17324D")
TEAL = colors.HexColor("#1F6F6B")
LIGHT = colors.HexColor("#EEF3F6")
LIGHT2 = colors.HexColor("#F7FAFB")
RULE = colors.HexColor("#B9C6CE")
GREY = colors.HexColor("#4A5A64")

BODY = ParagraphStyle("body", fontName="DJ", fontSize=9.1, leading=12.1,
                     alignment=TA_JUSTIFY, textColor=colors.HexColor("#1B2429"),
                     spaceAfter=4.5)
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=10, bulletIndent=2,
                       spaceAfter=2.6)
H1 = ParagraphStyle("h1", fontName="DJ-B", fontSize=14.2, leading=17.5,
                   textColor=NAVY, spaceBefore=9, spaceAfter=5)
H2 = ParagraphStyle("h2", fontName="DJ-B", fontSize=10.4, leading=13.2,
                   textColor=TEAL, spaceBefore=6, spaceAfter=3)
TITLE = ParagraphStyle("title", fontName="DJ-B", fontSize=19.5, leading=23,
                      textColor=NAVY, spaceAfter=2)
SUBTITLE = ParagraphStyle("subtitle", fontName="DJ", fontSize=10.4, leading=13.6,
                         textColor=GREY, spaceAfter=6)
KICKER = ParagraphStyle("kicker", fontName="DJ-B", fontSize=7.6, leading=9.5,
                       textColor=TEAL, spaceAfter=3)
CELL = ParagraphStyle("cell", fontName="DJ", fontSize=7.35, leading=9.2,
                     textColor=colors.HexColor("#1B2429"))
CELL_B = ParagraphStyle("cell_b", parent=CELL, fontName="DJ-B")
CELL_H = ParagraphStyle("cell_h", parent=CELL, fontName="DJ-B", textColor=colors.white)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=8.0, leading=10.4,
                     textColor=GREY)
SMALL = ParagraphStyle("small", fontName="DJ", fontSize=7.4, leading=9.4,
                      textColor=GREY, alignment=TA_LEFT)

def P(t, s=BODY):
    return Paragraph(t, s)

def B(t):
    return Paragraph(t, BULLET, bulletText="\u2022")

def table(data, widths, header=True, repeat=1):
    t = Table(data, colWidths=widths, repeatRows=repeat if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.6),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY)]
        start = 1
    else:
        start = 0
    for i in range(start, len(data)):
        if (i - start) % 2 == 1:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t

def header_footer(canv, doc):
    canv.saveState()
    w, h = A4
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(16 * mm, h - 13 * mm, w - 16 * mm, h - 13 * mm)
    canv.setFont("DJ", 7.0)
    canv.setFillColor(GREY)
    canv.drawString(16 * mm, h - 11.5 * mm, "Bountix policy brief  |  Open-source procurement for municipal governments")
    canv.drawRightString(w - 16 * mm, h - 11.5 * mm, "Version 1.0  |  6 December 2026")
    canv.line(16 * mm, 14 * mm, w - 16 * mm, 14 * mm)
    canv.drawString(16 * mm, 10.5 * mm, "Guidance, not legal advice. Check national and local procurement law before use.")
    canv.drawRightString(w - 16 * mm, 10.5 * mm, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(
    "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxbbw6sf00sqo30xehj59dfd.pdf",
    pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
    topMargin=19 * mm, bottomMargin=18 * mm,
    title="Open-source software procurement guidelines for municipal governments",
    author="Bountix policy research", subject="Policy brief",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])

W = doc.width
story = []

# ---------------------------------------------------------------- masthead
story.append(P("BOUNTIX POLICY BRIEF  |  PUBLIC-SECTOR TECHNOLOGY", KICKER))
story.append(P("Open-source software procurement guidelines for municipal governments", TITLE))
story.append(P("Legal, security and operational guidance for public-sector agencies integrating open-source solutions into municipal IT infrastructure", SUBTITLE))

meta = table([
    [P("Order", CELL_B), P("cmxbbwsuc00t0o30xuc55w692", CELL),
     P("Prepared for", CELL_B), P("Bountix commission cmxbbw6sf00sqo30xehj59dfd", CELL)],
    [P("Date", CELL_B), P("6 December 2026", CELL),
     P("Version", CELL_B), P("1.0 (final for review)", CELL)],
    [P("Audience", CELL_B), P("Procurement officers, IT coordinators, non-technical decision-makers", CELL),
     P("Length", CELL_B), P("Under the 4,500-word cap", CELL)],
], [18 * mm, W / 2 - 18 * mm, 24 * mm, W / 2 - 24 * mm], header=False)
meta.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
    ("BOX", (0, 0), (-1, -1), 0.5, RULE),
    ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.white),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 2.6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
]))
story.append(meta)
story.append(Spacer(1, 6))

# ---------------------------------------------------------------- 1. exec
story.append(P("1. Executive summary", H1))
story.append(P(
    "Municipalities buy software to deliver services, and open-source software (OSS) changes the deal, not the need. "
    "The licence usually allows the city to use, inspect, modify and share the code, but it does not provide a support desk, "
    "a patch schedule or a maintenance budget. Those obligations must be created deliberately, in policy, in contracts and "
    "in the working methods of the IT team.", BODY))
story.append(P(
    "Most procurement problems with open source are not licensing scandals. They are gaps: no inventory of what is installed, "
    "no record of which licence applies, no named owner for updates, and no plan for what happens when a project stalls or a "
    "vendor disappears. The result is higher long-run cost, weaker security and a service that is hard to leave.", BODY))
story.append(P(
    "This brief gives procurement officers and IT coordinators a practical way to close those gaps. It covers licensing and "
    "legal basics, security and maintenance across the lifecycle, the support and contract terms that make open source "
    "manageable, and a twelve-month rollout. It includes a risk checklist, model contract clauses, a framework map and a "
    "short list of limitations. It is written to be used, not filed.", BODY))
story.append(P("Six points matter most", H2))
for t in [
    "<b>Screen for licences before price.</b> Ask for licence identity in standard identifiers, the intended use (use, host, modify, distribute, sell) and a commitment to publish changes where the licence requires it.",
    "<b>Treat maintenance as a purchase.</b> Someone must own updates, security fixes and upgrades, with a budget and a named role, after go-live.",
    "<b>Demand an inventory and a software bill of materials (SBOM).</b> You cannot assess risk in components you cannot list.",
    "<b>Write exit into the contract.</b> Open source makes switching possible only if the city can build, operate and migrate.",
    "<b>Publish only what you can sustain.</b> A repository without a maintenance owner and a funding route becomes another risk.",
    "<b>Use recognised frameworks</b> such as FSFE's public-code position, CISA's open-source security guidance, ISO/IEC 5230 for licence compliance and ISO/IEC 5962 for SBOM data.",
]:
    story.append(B(t))
story.append(Spacer(1, 3))
starthere = table([
    [P("<b>Start here in 90 days</b>", CELL_B),
     P("1. Inventory the top 20 systems and record licences.  2. Assign one maintenance owner per critical service.  "
       "3. Adopt patch-time definitions and a triage step.  4. Use the clause library in the next tender.  "
       "5. Run the risk checklist and record the evidence.", CELL)],
], [W], header=False)
starthere.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E4EEEE")),
    ("BOX", (0, 0), (-1, -1), 0.6, TEAL),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(starthere)
story.append(PageBreak())

# ---------------------------------------------------------------- 2. why
story.append(P("2. Why open-source procurement is different", H1))
story.append(P(
    "Open source is not a different category of software; it is a different set of obligations attached to the same delivery. "
    "Four differences matter at tender stage.", BODY))
story.append(P(
    "<b>First, the licence is not the price.</b> A permissive licence lets a city modify and share the code with few strings "
    "attached. A strong copyleft licence may require that derivative works carry the same licence. Internal use, a public-facing "
    "service and a distribution to another authority can fall on different sides of that line.", BODY))
story.append(P(
    "<b>Second, support is optional.</b> Proprietary support is usually part of the product. With open source, patching, advice "
    "and continuity depend on a commercial support contract, an internal team, a contractor or the volunteer community, often "
    "in combination. Each option has a cost and a risk.", BODY))
story.append(P(
    "<b>Third, the dependency graph is invisible.</b> A municipal application may sit on hundreds of components, each with its "
    "own licence, maintainer and vulnerability history. The licence of the main application says little about the risk of the whole.", BODY))
story.append(P(
    "<b>Fourth, exit is assumed rather than engineered.</b> Open source makes switching technically possible, but only if someone "
    "can build, configure, operate and migrate. Without those skills or a support arrangement, the code is an asset the city "
    "cannot use.", BODY))
story.append(P(
    "These four gaps are why a checklist and a clause library are more useful than a general policy statement. They also explain "
    "why the recommendations in this brief are deliberately procedural: a rule that a procurement officer can apply on a "
    "Tuesday afternoon beats an ideal that appears only in a strategy paper.", BODY))

# ---------------------------------------------------------------- 3. legal
story.append(P("3. Legal and licensing considerations", H1))
story.append(P("3.1 Ask four questions before writing a requirement", H2))
story.append(P(
    "Before any requirement is drafted, the city should establish: (a) whether it will use, host, modify, distribute or sell "
    "the software, or a combination, because the obligations change with each; (b) who will own or hold rights in custom code; "
    "(c) what must be published back to the community, if anything; and (d) whether the candidate can be combined with systems "
    "already approved. A requirement written without these answers tends to produce either an uncompliant deployment or an "
    "unnecessary legal argument.", BODY))

story.append(P("3.2 The licence families", H2))
story.append(P("<b>Permissive licences</b> (MIT, BSD, Apache-2.0) allow use, modification and distribution subject to notice "
    "obligations. Apache-2.0 adds an express patent grant and patent-termination terms. Friction with other licences is "
    "usually low, but patent risk may be unmapped.", BODY))
story.append(P("<b>Weak copyleft</b> (LGPL, MPL-2.0) scopes obligations to the component or a defined boundary rather than the "
    "whole work. The boundary rules differ between licences and versions, so legal advice is needed before combining with "
    "proprietary code.", BODY))
story.append(P("<b>Strong copyleft</b> (GPLv2, GPLv3, AGPL) generally requires a derivative work to carry the same licence. "
    "AGPL can be triggered by interaction over a network, which matters for hosted public services. Treating \u201cwe only run it "
    "on our server\u201d as automatically safe is a common and dangerous error.", BODY))
story.append(P("<b>Public-sector licences</b> (the European Union Public Licence, EUPL) were designed for public-sector reuse and "
    "interoperability. Regulation (EU) 2024/903 notes that open licences support transparency and independent audit and that "
    "the EUPL offers a route for solutions shared across member states (2024).", BODY))

story.append(P("3.3 What \u201copen\u201d does not guarantee", H2))
for t in [
    "Not free of cost: hosting, support, staff time and some dependencies still cost money.",
    "Not compliant: licence obligations still apply, and non-compliance is a legal and procurement risk.",
    "Not maintained: projects are abandoned, slowed or relicensed, sometimes with little notice.",
    "Not guaranteed: the community may decline a contribution, and acceptance is never contractual.",
    "Not only code: databases, file formats, APIs and cloud services may be separately controlled.",
]:
    story.append(B(t))

story.append(P("3.4 Compliance artefacts and custom code", H2))
story.append(P(
    "A licence compliance programme needs a policy, named roles, processes and a way to keep working over time. "
    "ISO/IEC 5230:2020 (OpenChain) sets out key requirements for such a programme and is available as a free specification "
    "for self-assessment; it does not replace legal advice. In practice: identify components and licences using SPDX "
    "identifiers; keep a register of what is installed, where and by whom; produce attribution notices and other required "
    "artefacts; and record any source-code offer or written-offer obligation that applies. When custom code is commissioned, "
    "the contract should state the licence or ownership, the source and build materials, and what happens if the contractor "
    "fails.", BODY))
story.append(P(
    "FSFE's Public Money? Public Code! campaign, launched in 2017, argues that software financed by public money should be "
    "made available under a free licence, and works with administrations to adapt that idea to local law. It is a policy "
    "position and an advocacy campaign, not a universal legal rule; whether a municipality can or must release code depends "
    "on national law, procurement rules and third-party rights. Where the city does release code, it should do so deliberately: "
    "a licence, a repository, a maintenance owner, a contribution policy and a funding route for security fixes.", BODY))

# ---------------------------------------------------------------- 4. security
story.append(P("4. Security and maintenance", H1))
story.append(P("4.1 Inventory and the software bill of materials", H2))
story.append(P(
    "You cannot manage what you cannot enumerate. NTIA's 2021 minimum elements for a software bill of materials define three "
    "areas: data fields (supplier, component name, version, unique identifiers, dependency relationship, author, timestamp), "
    "automation (machine-readable generation and consumption), and practices (how often, delivered to whom, with what access "
    "control). Formats include SPDX and CycloneDX; SPDX is specified in ISO/IEC 5962 (2021 edition, updated by ISO/IEC 5962:2026). "
    "Municipal practice: require an SBOM at award and with major releases, store it with the software, and use it to answer "
    "what is running and what is exposed after an incident. An SBOM is a record, not a guarantee; it is only as complete as "
    "the build.", BODY))
story.append(P("4.2 Trust and vulnerability management", H2))
story.append(P(
    "CISA's 2026 guidance, Open Source Software: Security Principles and Practices, gives federal agencies lifecycle guidance "
    "on risk assessment, trust assessment, vulnerability management, SBOM use, secure development and contributing to projects. "
    "Municipal teams can borrow the sequencing, though the obligations are federal. In practice: assess components by exposure "
    "and exploitability, not a single score; keep a register of known vulnerabilities and of exploited vulnerabilities, using "
    "CISA's Known Exploited Vulnerabilities catalogue as a reference; set patch time limits by severity; and record the decision "
    "when a patch is deferred. Suggested local thresholds, to be calibrated with the city's risk appetite, are 72 hours for "
    "actively exploited critical issues, 14 days for high, 30 days for medium and the next maintenance cycle for low.", BODY))
story.append(P("4.3 Supply chain, build and delivery", H2))
story.append(P(
    "Most modern compromises arrive through dependencies and build paths rather than the main application. NCSC's supply chain "
    "guidance sets out twelve principles for controlling suppliers and components. Operational measures include pinned versions "
    "and lockfiles, review of new dependencies before admission, restricted publish rights and strong authentication for package "
    "and developer accounts, private mirrors, verified builds where feasible, and signing of artefacts where the ecosystem "
    "supports it. NCSC has warned that attackers compromise open-source packages at scale, so an unexpected dependency change "
    "should trigger review rather than automatic deployment.", BODY))
story.append(P("4.4 Maintenance sustainability and community contribution", H2))
story.append(P(
    "An open-source project is a team, not a file. Before adopting, check maintainer count and activity, release cadence, "
    "security policy, issue response, funding and whether the licence may change. A single-maintainer project may suit a "
    "low-risk tool and be unsuitable for a core service. Decide the stance: contribute upstream, which requires following "
    "project norms and clear rules on who owns contributions; maintain a fork, which requires budget for divergence and "
    "upstream tracking; or rely on commercial support, which requires a contract. If the city contributes, it must respect "
    "the project's licence and intellectual-property rules, and should check that internal employment or IP arrangements do "
    "not conflict with them. If it does not contribute, it should still fund security fixes or hold a fallback.", BODY))

# ---------------------------------------------------------------- 5. contracts
story.append(P("5. Support models and contract terms", H1))
story.append(P(
    "<b>Support models.</b> Four are common: community-only, where risk sits with the city; vendor support, provided by the "
    "project's sponsor or a company selling support; third-party support from a local integrator or managed service; and a "
    "hosted service, where the city buys a service built on open source and contracts with a provider rather than a licensor. "
    "Open-core products add a paid layer around a free base, and the paid features may be the ones the city needs. The choice "
    "should follow criticality, not fashion: low-risk administrative tools can be community-supported, while core "
    "citizen-facing services need contractual commitments.", BODY))
story.append(P(
    "<b>What the contract must carry.</b> A support contract does not change the software licence. A vendor may charge for "
    "support while the code remains freely licensed, and a support agreement must not restrict the city's rights under that "
    "licence. Specify the scope of components and versions, response and resolution times, patch and upgrade commitments, "
    "security advisories, documentation, knowledge transfer and the right to source. Audit rights should cover security and "
    "licence compliance, not only financial records. Warranties should cover malicious code and non-conformity, with "
    "intellectual-property indemnity and insurance where available.", BODY))
story.append(P(
    "<b>Exit, escrow and portability.</b> Escrow is a backstop, not a strategy. If used, the deposit should include source, "
    "build scripts, dependencies and tests; release triggers should be defined (insolvency, discontinuation, repeated failure); "
    "and the deposit should be verified as buildable periodically. Exit planning should cover data export in open, documented "
    "formats, API access, a transition period with continued support, and cooperation obligations that survive termination. "
    "The cheapest exit is a city that can build and run what it uses.", BODY))

# ---------------------------------------------------------------- 6. checklist
story.append(PageBreak())
story.append(P("6. Risk assessment checklist", H1))
story.append(P(
    "Score each item locally: likelihood (1 low, 3 high) multiplied by impact (1 low, 3 high). Record the evidence you would "
    "accept, not only the answer. Review at least annually and after any major change, acquisition or incident. This is a "
    "local method, not an external standard.", BODY))

rows = [
    ["#", "Area", "Check", "Evidence to accept", "Risk if absent"],
    ["1", "Licensing", "Is every component identified, with licence and version?", "SBOM and licence register", "High"],
    ["2", "Licensing", "Does the licence match the intended use: use, host, modify, distribute, sell?", "Written use-case mapping", "High"],
    ["3", "Licensing", "Have obligations been checked for combining with existing proprietary systems?", "Legal or compatibility note", "High"],
    ["4", "Licensing", "Are attribution, source-offer and notice obligations planned for delivery?", "Notice template, artefact list", "Medium"],
    ["5", "Licensing", "Is the rights position of commissioned custom code defined?", "Contract clause and licence text", "High"],
    ["6", "Licensing", "Is there an approval route for licences outside the approved list?", "Policy and exception record", "Medium"],
    ["7", "Security", "Is there a maintained inventory with an owner for each system?", "Inventory owner and update date", "High"],
    ["8", "Security", "Are SBOMs delivered and stored in a machine-readable format?", "Sample SBOMs, format, retention rule", "High"],
    ["9", "Security", "Are patch time limits set by severity, with exceptions recorded?", "Patch policy and sample records", "High"],
    ["10", "Security", "Is vulnerability intake linked to components and exposure?", "Triage procedure and workload sample", "Medium"],
    ["11", "Security", "Are dependency, build and CI/CD accounts protected and reviewed?", "Access-control evidence, review rule", "High"],
    ["12", "Security", "Is maintenance sustainability assessed: maintainers, releases, funding, licence-change risk?", "Due-diligence note", "Medium"],
    ["13", "Security", "Is there a fallback if a project is abandoned or relicensed?", "Escrow, fork plan or replacement route", "High"],
    ["14", "Exit", "Can data be exported in open, documented formats?", "Export test and format specification", "High"],
    ["15", "Exit", "Is there a tested migration path, or a funded route to one?", "Migration plan or test result", "High"],
    ["16", "Exit", "Do terms survive insolvency, termination for cause and non-renewal?", "Clause checklist", "High"],
    ["17", "Exit", "Is escrow verified, with a release procedure rehearsed?", "Escrow agreement and verification report", "Medium"],
    ["18", "Governance", "Is there a named maintenance owner and budget after go-live?", "Operating model and budget line", "High"],
    ["19", "Governance", "Are publication and contribution decisions documented?", "Publication policy and repository conventions", "Low"],
    ["20", "Governance", "Is the portfolio and this checklist reviewed annually?", "Review minutes and updated register", "Medium"],
]
data = [[P(c, CELL_H) if i == 0 else P(c, CELL_B if j == 0 else CELL) for j, c in enumerate(r)] for i, r in enumerate(rows)]
story.append(table(data, [8 * mm, 20 * mm, 63 * mm, 52 * mm, 23 * mm]))
story.append(Spacer(1, 3))
story.append(P("Score guide: 1\u20133 likelihood \u00d7 1\u20133 impact. Record residual risk and the action that reduces it. "
              "High items should have an owner and a date before the next tender.", NOTE))

# ---------------------------------------------------------------- 7. clauses
story.append(P("7. Recommended contract clauses", H1))
story.append(P(
    "The wording below is a starting point for negotiation, not legal advice. Bracketed values must be completed locally. "
    "Each clause is deliberately short so that it can be used in a tender or a contract schedule.", BODY))
clauses = [
    ("1. Rights and ownership.",
     "The Contractor assigns to the Municipality all right, title and interest in the Deliverables, or grants a perpetual, "
     "irrevocable, worldwide, royalty-free right to use, reproduce, modify, maintain and distribute the software and "
     "documentation, including the right to authorise third parties."),
    ("2. Source and build materials.",
     "Deliverables shall include complete source code, build scripts, dependency manifests, container or infrastructure "
     "definitions, tests and technical documentation sufficient for a competent third party to build and operate the system "
     "without the Contractor."),
    ("3. Open-source compliance.",
     "The Contractor shall identify all open-source components, licences and obligations in a machine-readable manifest; "
     "obtain written approval before using a licence outside the Municipality's approved list; and comply with attribution, "
     "notice and source-availability obligations."),
    ("4. Support and patching.",
     "Support shall cover the named components and versions, with response times of [X] and patch releases within [Y] of a "
     "validated critical vulnerability, plus security advisories and a defined upgrade path."),
    ("5. Vulnerability handling.",
     "The Contractor shall coordinate disclosure, remediate confirmed vulnerabilities within agreed severity-based timelines, "
     "and grant an exception for an unpatched critical issue only with written approval and a compensating control."),
    ("6. SBOM and inventory.",
     "The Municipality shall receive a machine-readable SBOM in SPDX or CycloneDX format at award, at each major release and "
     "on request, covering supplier, component, version, identifier, dependency relationship, author and timestamp."),
    ("7. Data and portability.",
     "Data and configuration shall be exportable in open, documented formats at any time, with documented APIs and no fees "
     "for bulk export."),
    ("8. Exit and transition.",
     "On termination or non-renewal, the Contractor shall provide transition assistance for [period], continued operation at "
     "the then-current rate, and handover of source and build materials where the Municipality is entitled to them."),
    ("9. Escrow.",
     "Where used, escrow shall include source, build scripts and dependencies, with periodic verification that the deposit "
     "builds and defined release triggers."),
    ("10. Audit and records.",
     "The Municipality may audit security and licence-compliance practices and shall retain records for [period], subject to "
     "confidentiality obligations."),
    ("11. Public-code publication.",
     "Where the Municipality releases code, it shall do so under a named licence with a repository, a maintenance owner and "
     "a contribution policy; the Contractor warrants that it has the right to permit such release."),
    ("12. Warranties, liability and total cost.",
     "The Contractor warrants that the software is as described, contains no undisclosed malicious code and complies with "
     "applicable law; intellectual-property indemnity and insurance shall apply; and evaluation shall use total cost of "
     "ownership, including maintenance, training, migration and exit costs."),
]
for lead, text in clauses:
    story.append(P("<b>%s</b> %s" % (lead, text), BODY))

# ---------------------------------------------------------------- 8. roadmap
story.append(P("8. Twelve-month implementation roadmap", H1))
story.append(P(
    "The plan assumes one municipality and a small central IT team. It is sequenced so that policy and inventory come before "
    "procurement, and the pilot before scale. Effort should be costed locally; this is not a business case.", BODY))
road = [
    ["Phase", "Work", "Gate and owner"],
    ["Q1: months 1\u20133\nEstablish",
     "Approve an open-source policy and licence approval list; inventory the highest-risk systems; create a licence register "
     "with named owners; set patch-time definitions; draft the clause library; select one pilot service.",
     "Policy approved and register live for pilot scope. Owner: procurement lead and IT coordinator."],
    ["Q2: months 4\u20136\nPilot",
     "Deploy the pilot under the new clauses; introduce SBOM collection and storage; run a vulnerability triage exercise; "
     "train procurement and IT staff; publish internal guidance.",
     "Pilot evidence: SBOM received, patch process tested, one exit walkthrough. Owner: service owner and security officer."],
    ["Q3: months 7\u20139\nExtend and test",
     "Apply the clauses to the next two tenders; rehearse an exit by restoring from source or migrating a small service; "
     "decide the contribution and publication policy; review support contracts for core services.",
     "Exit exercise completed with lessons learned. Owner: IT coordinator and legal."],
    ["Q4: months 10\u201312\nReview and scale",
     "Evaluate pilot results against the checklist; update the policy and clause library; publish internal tooling only if "
     "it can be maintained; report to leadership; set the next annual review.",
     "Scale decision and twelve-month review. Owner: management sponsor."],
]
data = [[P(c, CELL_H) if i == 0 else P(c, CELL_B if j == 0 else CELL) for j, c in enumerate(r)] for i, r in enumerate(road)]
story.append(table(data, [30 * mm, 82 * mm, 54 * mm]))
story.append(Spacer(1, 3))
story.append(P("No gate is a formality. A missed gate means the next step waits, not that it is waived.", NOTE))

# ---------------------------------------------------------------- 9. frameworks
story.append(P("9. How this brief maps to recognised frameworks", H1))
story.append(P(
    "The table links each framework to the use made of it here. Where a framework is written for another sector or country, "
    "the brief borrows method, not obligations.", BODY))
fw = [
    ["Framework", "What it provides", "How this brief uses it"],
    ["FSFE, Public Money? Public Code! (2017\u2013)",
     "A policy position that publicly financed software should be released under a free licence, with practical materials for administrations.",
     "Section 3.5 and clause 11; publication and contribution policy."],
    ["CISA, Open Source Software: Security Principles and Practices (2026)",
     "Lifecycle guidance on risk and trust assessment, vulnerability management, SBOM use, secure development and contributing to projects.",
     "Sections 4.1\u20134.4 and clauses 4\u20136; sequencing only, not federal obligations."],
    ["ISO/IEC 5230:2020 (OpenChain)",
     "Key requirements for a quality open-source licence compliance programme, with free self-assessment resources.",
     "Section 3.4 and clauses 3 and 10."],
    ["ISO/IEC 5962:2021 and 2026 (SPDX)",
     "International standard for the SPDX software bill-of-materials data format.",
     "Sections 4.1 and 7, clause 6."],
    ["NTIA, SBOM minimum elements (2021)",
     "Data fields, automation support and practices for a useful SBOM.",
     "Section 4.1 and clause 6."],
    ["NCSC supply chain security guidance (2018, reviewed 2025)",
     "Twelve principles for controlling suppliers, components and dependency risk.",
     "Sections 4.3 and 4.4 and clause 4."],
    ["Directive (EU) 2014/24/EU, Articles 67\u201368",
     "Most economically advantageous tender and life-cycle costing, including maintenance and end-of-life costs.",
     "Clause 12 and the evaluation method in the roadmap."],
    ["Regulation (EU) 2024/903 (Interoperable Europe Act)",
     "Priority to interoperable solutions without restrictive licensing terms where equivalent, and sharing of interoperability solutions.",
     "Sections 3.2 and 5 and clauses 7 and 8."],
]
data = [[P(c, CELL_H) if i == 0 else P(c, CELL_B if j == 0 else CELL) for j, c in enumerate(r)] for i, r in enumerate(fw)]
story.append(table(data, [42 * mm, 62 * mm, 62 * mm]))

# ---------------------------------------------------------------- 10. limits
story.append(P("10. Limitations", H1))
for t in [
    "This is guidance, not legal advice. National and local procurement law, thresholds, data-protection, accessibility and export-control rules may impose additional duties.",
    "CISA's guidance is written for US federal agencies; its sequencing is transferable, but its obligations are not.",
    "The brief is jurisdiction-neutral by design. Municipal law varies widely, and the approval list, licence positions and patch times must be set locally.",
    "No cost estimates are given for a specific municipality. The Munich figures in the sources are case-study estimates from one city and are not benchmarks.",
    "Risk ratings are local judgements. The 1\u20133 scoring is a simple local method, not a certified or externally validated scale.",
    "Standards and guidance change. URLs were checked on 6 December 2026; confirm the current edition before relying on a clause.",
]:
    story.append(B(t))

# ---------------------------------------------------------------- 11. sources
story.append(P("11. Sources", H1))
story.append(P("All sources are public and were accessed on 6 December 2026.", NOTE))
srcs = [
    "Free Software Foundation Europe, \u201cPublic Money? Public Code!\u201d, https://fsfe.org/activities/publiccode/",
    "US Cybersecurity and Infrastructure Security Agency, Open Source Software: Security Principles and Practices, 30 July 2026, https://www.cisa.gov/resources-tools/resources/open-source-software-security-principles-and-practices",
    "CISA, Open Source Security resource hub, https://www.cisa.gov/opensource",
    "OpenChain Project, \u201cOpenChain ISO/IEC 5230 \u2013 License Compliance\u201d, https://openchainproject.org/license-compliance",
    "Regulation (EU) 2024/903 of the European Parliament and of the Council of 13 March 2024 (Interoperable Europe Act), EUR-Lex, https://eur-lex.europa.eu/eli/reg/2024/903",
    "Directive (EU) 2014/24/EU, Articles 67 and 68 (contract award criteria and life-cycle costing), EUR-Lex, https://eur-lex.europa.eu/eli/dir/2014/24",
    "UK National Cyber Security Centre, Supply chain security guidance, published 28 January 2018, reviewed 22 October 2025, https://www.ncsc.gov.uk/collection/supply-chain-security",
    "US National Telecommunications and Information Administration, The Minimum Elements For a Software Bill of Materials (SBOM), 12 July 2021, https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom",
    "ISO/IEC 5962:2026, Information technology \u2014 SPDX Specification V3.0, and ISO/IEC 5962:2021 (withdrawn), ISO catalogue, https://www.iso.org/standard/93810.html",
    "Ola Adach, \u201cMunich's Long History with Open Source in Public Administration\u201d, Open Source Observatory / Interoperable Europe Portal, 31 January 2024 (updated 6 February 2024), https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/document/munichs-long-history-open-source-public-administration",
]
for i, s in enumerate(srcs, 1):
    story.append(P("%d. %s" % (i, s), ParagraphStyle("src", parent=BODY, fontSize=7.6, leading=9.8, spaceAfter=2.2, alignment=TA_LEFT)))

story.append(Spacer(1, 4))
story.append(P("Prepared by the Bountix research pipeline. This document is a policy brief for public-sector planning; it does "
              "not create legal obligations or replace advice from qualified counsel.", SMALL))

doc.build(story)
print("built")