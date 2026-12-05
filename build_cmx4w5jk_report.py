#!/usr/bin/env python3
"""Build the Bountix data insight report PDF (order cmx4w6gb202etkc2pvqb8h6lr)."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, KeepTogether, PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4w5jkb02edkc2pf3hd8jfz.pdf"

NAVY = colors.HexColor("#14213d")
TEAL = colors.HexColor("#2a6f97")
LIGHT = colors.HexColor("#eef3f8")
LIGHT2 = colors.HexColor("#f7f9fb")
GREY = colors.HexColor("#5b6570")
RULE = colors.HexColor("#c9d3dc")

body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.1, leading=12.2,
                     alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=colors.HexColor("#1c2430"))
small = ParagraphStyle("small", parent=body, fontSize=7.9, leading=10.2, textColor=GREY)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3.2)
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.2, leading=17.5,
                   textColor=NAVY, spaceBefore=11, spaceAfter=5)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.6, leading=13.5,
                   textColor=TEAL, spaceBefore=7, spaceAfter=3)
title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=24.5,
                      textColor=NAVY, spaceAfter=4)
subtitle = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=11.4, leading=14.5,
                         textColor=GREY, spaceAfter=6)
meta = ParagraphStyle("meta", fontName="Helvetica", fontSize=7.9, leading=10.6, textColor=GREY)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.1, leading=8.7,
                     textColor=colors.HexColor("#1c2430"))
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)
tag = ParagraphStyle("tag", parent=body, fontSize=8.4, leading=11.2, leftIndent=0)


def P(t, s=body):
    return Paragraph(t, s)


def bullets(items):
    return [Paragraph(t, bullet, bulletText="\u2022") for t in items]


def table(data, widths, font=7.1, header_bg=NAVY, zebra=True, pad=3.0):
    total = sum(widths)
    if total > doc.width:
        widths = [w * doc.width / total for w in widths]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(style))
    return t


class NumberedCanvas:
    pass


from reportlab.pdfgen import canvas as rlcanvas


class Doc(rlcanvas.Canvas):
    def __init__(self, *a, **kw):
        rlcanvas.Canvas.__init__(self, *a, **kw)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        n = len(self._saved)
        for st in self._saved:
            self.__dict__.update(st)
            self.draw_footer(n)
            rlcanvas.Canvas.showPage(self)
        rlcanvas.Canvas.save(self)

    def draw_footer(self, total):
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(0.7 * inch, 0.62 * inch, 7.9 * inch, 0.62 * inch)
        self.setFont("Helvetica", 7)
        self.setFillColor(GREY)
        self.drawString(0.7 * inch, 0.46 * inch,
                       "Bountix data insight report | order cmx4w6gb202etkc2pvqb8h6lr | 4 December 2026")
        self.drawRightString(7.9 * inch, 0.46 * inch, "Page %d of %d" % (self._pageNumber, total))
        self.restoreState()


def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(0.7 * inch, 10.55 * inch, 7.9 * inch, 10.55 * inch)
    canv.setFont("Helvetica-Bold", 7.4)
    canv.setFillColor(NAVY)
    canv.drawString(0.7 * inch, 10.62 * inch, "ADOPTION AND CHURN IN LOW-VOLUNTEER FUNDRAISING PLATFORMS")
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawRightString(7.9 * inch, 10.62 * inch, "Data insight report | 2026")
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=letter,
    leftMargin=0.7 * inch, rightMargin=0.7 * inch,
    topMargin=0.85 * inch, bottomMargin=0.8 * inch,
    title="Adoption drivers and churn patterns in low-volunteer nonprofit fundraising platforms",
    author="Research desk",
    subject="Bountix order cmx4w6gb202etkc2pvqb8h6lr",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])

S = []

# ---------------------------------------------------------------- front matter
S.append(P("Adoption drivers and churn patterns in low-volunteer nonprofit fundraising platforms", title))
S.append(P("What public evidence says about how small organisations discover, adopt and stop using donor-recruitment software", subtitle))
S.append(P("Order cmx4w6gb202etkc2pvqb8h6lr &nbsp;|&nbsp; Bounty cmx4w5jkb02edkc2pf3hd8jfz &nbsp;|&nbsp; Prepared 4 December 2026 &nbsp;|&nbsp; Evidence cut-off 4 December 2026", meta))
S.append(Spacer(1, 8))

S.append(P("Executive summary", h1))
S.extend(bullets([
    "<b>Retention is the binding constraint, and it is front-loaded.</b> 43.3% of 2024 donors gave again in 2025, but only 18.9% of first-time donors did, versus 59.3% of established donors [S5].",
    "<b>Platforms compete on entry cost and who absorbs the fee, not on core features.</b> The six compared charge 0% with donor tips (Givebutter, Zeffy), 2.95-3.95% on a free plan (Donorbox), 5% (Funraise) or a revenue-based subscription from $99 (Neon One) [S1-S4, S8].",
    "<b>Donor-side norms make fee-shifting viable.</b> Funraise reports that about 90% of donors cover fees, and Zeffy reports that roughly two in three donors leave a tip [S3, S4].",
    "<b>Trust and connection dominate stated exit reasons.</b> 24% of donors stopped giving over a lack of transparency, 44% over distrust of how funds were used, and 39% over a lost connection to the organisation [S6, S7].",
    "<b>Staff capacity, not donor apathy, is the reported bottleneck.</b> 82% of fundraisers cite limited staff and resources, versus 30% who rank donor fatigue highest, while only 36% provide the impact updates 65% of donors want [S6].",
    "<b>Inference.</b> The durable differentiator is recurring-gift depth plus stewardship workflow, not form building: free tiers win trials, and fee structures retain organisations that scale. This is the author's reading of the sources, not a measured result.",
]))

# ---------------------------------------------------------------- 1
S.append(P("1. Question, scope and method", h1))
S.append(P("1.1 Question and scope", h2))
S.append(P(
    "The brief asks how nonprofits discover, adopt and discontinue donor-recruitment software, and what that implies for platform stickiness. "
    "This report covers platforms sold worldwide to organisations that recruit individual donors through recurring gifts, peer-to-peer campaigns and event or online forms. "
    "\"Low-volunteer\" means small nonprofits whose donor relationships are maintained by one or two paid staff and a thin volunteer layer. "
    "Six platforms are compared on six buckets: entry cost, platform fee, processing fee, published scale evidence, switching cost and a retention signal."))
S.append(P("1.2 Method and evidence rules", h2))
S.append(P(
    "Only public, named sources were used: vendor pricing pages, two fundraiser surveys, one donor survey, a Fundraising Effectiveness Project (FEP) summary and one corporate announcement. "
    "All were accessed on 4 December 2026. Figures are reported as published; none was re-estimated. Vendor descriptions of their own customers are labelled vendor-reported. "
    "FEP figures come from a Cotara summary rather than the FEP report itself, which was not retrieved. "
    "No platform churn surveys, app-store mining, interviews or proprietary CRM data were used."))
S.append(P("1.3 Observed and inferred", h2))
S.append(P(
    "<b>[Observed]</b> marks a figure or statement a named source makes. <b>[Inferred]</b> marks the author's interpretation or implication, which is not itself measured. "
    "A number appears only with its source marker; interpretation sits in a separate sentence. "
    "The journeys in section 8 are composites, not descriptions of identified organisations."))

# ---------------------------------------------------------------- 2
S.append(P("2. The retention arithmetic", h1))
S.append(P(
    "The most useful public number is a cohort retention rate, not a market-size claim. The FEP Q4 2025 summary reports that 43.3% of donors who gave in 2024 gave again in 2025, "
    "but splits sharply by giving history: 18.9% of first-time donors returned, against 59.3% of established donors [S5]. "
    "Most year-one loss is therefore concentrated in first-time donors, so early onboarding and the first stewardship touch matter more than brand. "
    "This is a one-year measure, not lifetime retention.", body))
S.append(Spacer(1, 3))
t1 = table(
    [[P("Cohort, 2024 giving", cellh), P("Gave again in 2025", cellh), P("Reading", cellh)],
     [P("All donors in the 2024 base", cell), P("43.3%", cellb), P("Blended rate; hides the new-versus-repeat gap", cell)],
     [P("First-time donors in 2024", cell), P("18.9%", cellb), P("Roughly four in five did not return in 2025", cell)],
     [P("Established donors in 2024", cell), P("59.3%", cellb), P("Returning supporters are the more stable base", cell)]],
    [2.15 * inch, 1.15 * inch, 3.95 * inch])
S.append(t1)
S.append(P("Source: Cotara, <i>Donor retention 2025: the 18.9% problem</i>, citing the Fundraising Effectiveness Project Q4 2025 [S5]. "
           "Definitions follow the source: donors who gave in 2024 and gave again in 2025.", small))
S.append(Spacer(1, 4))
S.append(P(
    "Two cautions follow. The FEP base skews toward US nonprofits with disclosed data and is not a global census. "
    "Retention is also a donor outcome, not a platform outcome: a nonprofit can lose a first-time donor while keeping its platform. "
    "Platform churn must therefore be inferred from pricing friction, migration cost and stewardship capacity.", body))

# ---------------------------------------------------------------- 3
S.append(P("3. Adoption drivers", h1))
S.append(P(
    "Adoption looks less like buying software than like choosing where to route a low-cost, high-volume transaction. "
    "The public evidence clusters around six drivers: pre-donation research, CRM penetration, stewardship expectations, fee coverage, donor tipping and staff capacity. "
    "Each driver is observable in a source, although none of the sources measures adoption causally.", body))
S.append(Spacer(1, 3))
t2 = table(
    [[P("Adoption driver", cellh), P("Observed evidence", cellh), P("Source", cellh)],
     [P("Pre-donation research", cell), P("85% of donors visit a nonprofit website and 70% visit social profiles before giving", cell), P("[S7]")],
     [P("CRM penetration and leverage", cell), P("94% of fundraisers use a CRM, but only 47% say they fully leverage it", cell), P("[S6]")],
     [P("Stewardship expectation", cell), P("65% of donors want regular impact updates; 36% of nonprofits provide them", cell), P("[S6]")],
     [P("Donor fee coverage", cell), P("About 90% of Funraise donors cover fees; Donorbox says most donors cover over 90% of processing fees", cell), P("[S1, S4]")],
     [P("Donor tipping", cell), P("Zeffy reports that about two in three donors leave an optional tip; the gift is unaffected if they do not", cell), P("[S3]")],
     [P("Staff capacity", cell), P("82% cite limited staff and resources as the biggest retention challenge; 30% rank donor fatigue highest", cell), P("[S6]")],
     [P("Channel gap", cell), P("Text is donors' third-most-preferred channel, but only 13% of fundraisers use it", cell), P("[S6]")],
     [P("Measurement", cell), P("Only 38% of fundraisers track first-time donor retention rates", cell), P("[S6]")]],
    [1.42 * inch, 4.72 * inch, 0.72 * inch])
S.append(t2)
S.append(P("Sources as marked. Percentages are self-reported survey results and vendor statements, not independent audit figures.", small))
S.append(Spacer(1, 4))
S.append(P(
    "<b>[Inferred]</b> Adoption seems driven by cost-to-entry and fee allocation more than feature depth. "
    "Both a percentage fee and donor tips lower the monthly decision to zero, which suits one-staff teams. "
    "CRM data cuts the other way: near-universal use with partial leverage implies a workflow constraint, not an access constraint. "
    "That fits section 4, but the sources do not test it.", body))

# ---------------------------------------------------------------- 4
S.append(P("4. Churn and exit patterns", h1))
S.append(P(
    "Exit evidence is fragmented: donor surveys explain donor attrition, fundraiser surveys explain capacity, and vendor pricing explains switching costs. "
    "No retrieved source reports platform-level logo churn or subscription cancellations. The patterns below are therefore stacked, not summed.", body))
S.append(Spacer(1, 3))
t3 = table(
    [[P("Pattern", cellh), P("Observed evidence", cellh), P("Source", cellh)],
     [P("First-year attrition", cell), P("18.9% of 2024 first-time donors returned in 2025, versus 59.3% of established donors", cell), P("[S5]")],
     [P("Trust and transparency", cell), P("24% of donors stopped giving because they lacked transparency about how funds were used; 44% cited no longer trusting that donations were used wisely", cell), P("[S6, S7]")],
     [P("Connection", cell), P("39% stopped because they no longer felt connected to the organisation", cell), P("[S7]")],
     [P("Capacity, not apathy", cell), P("82% cite limited staff and resources, versus 30% who rank donor fatigue greatest", cell), P("[S6]")],
     [P("Stewardship gap", cell), P("36% provide impact updates that 65% of donors want", cell), P("[S6]")],
     [P("Commercial consolidation", cell), P("GoFundMe completed an all-equity acquisition of Classy in May 2022; terms were not disclosed", cell), P("[S11]")]],
    [1.42 * inch, 4.72 * inch, 0.72 * inch])
S.append(t3)
S.append(P("Sources as marked. The two trust figures come from different surveys, years and question wordings; they are not additive.", small))
S.append(Spacer(1, 4))
S.append(P(
    "<b>[Observed]</b> Donor-side exit is dominated by trust and connection; organisation-side pressure is dominated by staffing and stewardship workload. "
    "<b>[Inferred]</b> The intersection is the stewardship gap: a platform that automates impact reporting but not follow-up may retain donors while the organisation still churns internally. "
    "Consolidation matters separately: absorption into a larger group can change pricing and roadmaps without a user-initiated exit, a switching-cost signal rather than a satisfaction one. "
    "Neither mechanism is measured here.", body))

# ---------------------------------------------------------------- 5
S.append(P("5. Platform comparison", h1))
S.append(P(
    "The six platforms span the fee spectrum: two are funded by donor tips, one by a percentage on a free plan, one by a higher percentage with a paid upgrade, "
    "one by a revenue-based subscription, and one is a CRM-led subscription with a more complex pricing structure. "
    "Processing fees are shown for US nonprofits using the named processor; they are not charged to the platform.", body))
S.append(Spacer(1, 3))
t4 = table(
    [[P("Platform", cellh), P("Entry cost", cellh), P("Platform fee", cellh), P("Processing fee, US nonprofit", cellh),
      P("Published scale evidence", cellh), P("Switching / retention signal", cellh)],
     [P("Donorbox", cellb), P("$0/mo Standard (5 seats); $150/mo Pro (10); quote, Premium (30)", cell),
      P("2.95-3.95%; 1.75-2.00%; 1.60-2.00%", cell),
      P("Stripe 2.2% + $0.30; PayPal 1.99% + $0.49", cell),
      P("100,000+ orgs; $4B+ raised; 300,000+ campaigns; 96+ countries", cell),
      P("$195 to migrate recurring donors on Standard/Pro; included on Premium", cell)],
     [P("Givebutter", cellb), P("Free core; Plus from $29/mo; unlimited contacts and users", cell),
      P("0% with tips; 3% flat if tips off", cell),
      P("2.9% + $0.30 cards; 1.9% + $0.30 ACH when tips are off", cell),
      P("10M changemakers; $10B raised (vendor claim)", cell),
      P("Free migration, including recurring Stripe plans; Magic Migration waitlist for some CRMs", cell)],
     [P("Zeffy", cellb), P("$0, one plan, no paid tier", cell), P("0%", cell),
      P("Covered by Zeffy", cell),
      P("100,000+ orgs; $2B+ raised (vendor claim)", cell),
      P("Import contacts or a spreadsheet; no per-contact cost", cell)],
     [P("Funraise", cellb), P("$0/mo for organisations raising under $1M; Premium by quote", cell),
      P("5% free plan; 0-3% Premium", cell),
      P("2.9% + $0.60", cell),
      P("No scale figure in the sources reviewed", cell),
      P("Recurring migration \"in most cases\", gateway-dependent", cell)],
     [P("Neon One", cellb), P("From $99/mo; $89-$450 for the $0-$1M revenue band", cell),
      P("Included in revenue-based subscription", cell),
      P("2.75% + $0.30", cell),
      P("6,000+ organisations", cell),
      P("Unlimited records and seats; add-ons +10% (memberships, volunteers), +25% (events)", cell)],
     [P("Bloomerang", cellb), P("Quote-based; not published in the sources reviewed", cell),
      P("Included in subscription", cell),
      P("Separate processor", cell),
      P("Top-20% customer retention 64% versus 42% industry average (vendor-reported)", cell),
      P("94% use a CRM; 47% say they fully leverage it", cell)]],
    [0.95 * inch, 1.12 * inch, 1.00 * inch, 1.08 * inch, 1.58 * inch, 2.15 * inch])
S.append(t4)
S.append(P("Sources: Donorbox pricing [S1]; Givebutter pricing [S2]; Zeffy pricing [S3]; Funraise pricing [S4]; Neon One pricing [S8] and 2025 partner deck [S9]; Bloomerang impact page [S10]. "
           "Vendor scale claims are self-reported and are not independently verified.", small))
S.append(Spacer(1, 4))
S.append(P(
    "<b>[Observed]</b> Every platform except Zeffy charges beyond the sticker price: a percentage, a monthly minimum, a feature gate or a migration fee. "
    "<b>[Inferred]</b> That creates a predictable path: start free, upgrade when volume or features cross a threshold. The thresholds are misaligned. "
    "Donorbox's fee cut starts at $150 per month [S1], Givebutter's advanced features at $29 [S2], Neon's bands rise with fundraising [S8, S9], and Funraise's free tier is capped by dollars raised [S4]. "
    "A small organisation can face a cost increase unrelated to its own growth.", body))

# ---------------------------------------------------------------- 6
S.append(P("6. Retention duration and switching friction", h1))
S.append(P(
    "Retention duration is only indirectly observable: the strongest public figure is a one-year cohort rate, while vendor pages offer longer claims with no disclosed method. "
    "Switching friction is more tractable: it shows up in migration pricing, record limits, add-on percentages and whether recurring gifts can be moved.", body))
S.append(Spacer(1, 3))
t5 = table(
    [[P("Evidence type", cellh), P("Finding", cellh), P("Read for retention duration", cellh)],
     [P("FEP cohort, one year", cell), P("43.3% overall; 18.9% first-time; 59.3% established", cell),
      P("Most loss occurs in year one; year-two retention is the realistic planning horizon", cell)],
     [P("Vendor customer data, one year", cell), P("Top-20% Bloomerang customers retain 64%, 1.5x a 42% industry average", cell),
      P("Suggests a large top-decile gap, but customers are self-selected and the industry benchmark is not defined", cell)],
     [P("Vendor claim, five years", cell), P("70% cumulative revenue growth over five years", cell),
      P("Cumulative and vendor-reported; it cannot be converted into an annual churn rate", cell)],
     [P("Pricing structure", cell), P("Neon bands scale with revenue; records and seats are unlimited; add-ons add 10-25%", cell),
      P("Cost scales with fundraising, not database size, lowering one classic switching barrier", cell)]],
    [1.35 * inch, 2.75 * inch, 2.75 * inch])
S.append(t5)
S.append(P("Sources: [S5], [S9], [S10].", small))
S.append(Spacer(1, 4))
S.append(P(
    "<b>[Inferred]</b> If year-one retention is the bottleneck, winners are those that make the first stewardship touch automatic. "
    "Migration cost matters less to a new buyer than to a switcher; the $195 recurring-donor fee is a concrete entry ticket for that segment [S1]. "
    "The five-year vendor figure is directional only, not a churn rate, and should not be averaged with cohort data.", body))

# ---------------------------------------------------------------- 7
S.append(P("7. Sector-specific read-across", h1))
S.append(P(
    "No retrieved source publishes a sector split by environmental, human-rights or animal-welfare organisations. "
    "The only segment-specific evidence is generational: 62% of Gen X and 56% of Gen Z would fundraise for a cause they support, while Baby Boomers were least likely [S7]. "
    "The table below states platform-fit mechanisms and flags them as inference.", body))
S.append(Spacer(1, 3))
t6 = table(
    [[P("Sector", cellh), P("Platform-fit mechanisms", cellh), P("Retention risk (inference)", cellh)],
     [P("Environmental NGOs", cell),
      P("Project and campaign pages, recurring gifts and event ticketing map to seasonal campaigns [S1, S2]",
       cell),
      P("Grant-cycle volatility and year-end event concentration can leave a small team with one stewardship season per year", cell)],
     [P("Human-rights groups", cell),
      P("Low-cost forms and fee-shifting lower the barrier for dispersed, small-budget teams [S2, S3]",
       cell),
      P("Trust and transparency scrutiny is high; a weak impact-update habit can accelerate donor exit [S6]", cell)],
     [P("Animal-welfare groups", cell),
      P("Peer-to-peer and volunteer-led campaigns suit community mobilisation [S1, S2]",
       cell),
      P("Volunteer dropout can drain the same network that supplies donor recruitment", cell)]],
    [1.15 * inch, 3.0 * inch, 2.7 * inch])
S.append(t6)
S.append(P("Platform-fit mechanisms are features named in the cited pricing pages; retention-risk rows are the author's inference, not measured sector data.", small))
S.append(Spacer(1, 4))
S.append(P(
    "<b>[Inferred]</b> The sector difference is probably less about features than about who can absorb a stewardship lapse. "
    "A paid development officer can sustain a quarterly cadence; a volunteer-dependent body may not. "
    "A single platform comparison would then understate retention risk for volunteer-dependent sectors.", body))

# ---------------------------------------------------------------- 8
S.append(P("8. Three user journeys", h1))
S.append(P(
    "The following are composite profiles, constructed from the evidence above to show how the drivers and exit patterns could combine. "
    "They are not interviews, case studies or identified organisations.", body))

S.append(P("Journey 1: the one-staff environmental NGO", h2))
S.append(P(
    "<b>[Composite]</b> A small environmental charity raises most income from a spring campaign and a monthly giving programme, with one development officer and a volunteer committee. "
    "It starts on a free donation-form tier because the monthly cost is zero and the fee is charged only when a gift arrives [S1]. "
    "The trigger is speed: forms and pages can be embedded without a sales call [S1, S2]. "
    "The friction is the percentage fee, which rises as campaign volume rises, and the fact that recurring-donor migration is a paid add-on outside the top plan [S1]. "
    "<b>[Inferred]</b> The likely exit point is not the form but the stewardship cycle: if the monthly programme receives no impact update, the 18.9% first-year retention figure suggests slow decay [S5, S6].", tag))

S.append(P("Journey 2: the dispersed human-rights group", h2))
S.append(P(
    "<b>[Composite]</b> A human-rights organisation with supporters in several countries needs a low-cost way to collect small recurring gifts without a CRM budget. "
    "It chooses a donor-tipped model because the nonprofit pays nothing when tips are enabled, and donors can opt out without changing the gift [S2, S3]. "
    "The trigger is political as much as financial: a visible platform fee can be awkward to explain to a small donor base [Inferred]. "
    "The friction is dependency on donor behaviour: if tips are disabled, a flat 3% platform fee applies [S2]. "
    "<b>[Inferred]</b> This group is sensitive to trust signals, so transparency about fund use matters more than event features; the 24% transparency figure is the relevant exit risk [S6].", tag))

S.append(P("Journey 3: the animal-welfare peer-to-peer organiser", h2))
S.append(P(
    "<b>[Composite]</b> An animal-welfare charity runs community fundraising events and relies on volunteers to create team pages. "
    "It adopts a platform with free peer-to-peer and event tools, then adds a CRM once volunteer data accumulates [S1, S2]. "
    "The trigger is mobilisation: Gen X and Gen Z supporters are the most willing to fundraise for a cause [S7]. "
    "The friction is workflow: only 47% of fundraisers say they fully leverage a CRM, and only 13% use text messaging despite it being a preferred channel [S6]. "
    "<b>[Inferred]</b> Retention risk sits between events: the year after a campaign, if follow-up is manual, first-time fundraisers are the pool most likely to lapse [S5, S6].", tag))

# ---------------------------------------------------------------- 9
S.append(KeepTogether(
    [P("9. Implications for platform buyers", h1)]
    + bullets([
    "<b>Budget the fee, not the subscription.</b> Model a $100 gift across all six buckets: a 0% tip-funded platform, a 2.95-3.95% free tier and a 5% free tier differ by $2-$5 per gift before processing [S1-S4].",
    "<b>Treat migration as a purchase cost.</b> A $195 recurring-donor fee is small in absolute terms but signals that portability is gated by plan [S1].",
    "<b>Buy the stewardship workflow, not the form.</b> Only 38% track first-time retention and 36% provide updates 65% want, so follow-up likely offers the most [S6].",
    "<b>Plan a year-one retention review.</b> With 18.9% first-year return, a platform decision should be revisited after the first stewardship cycle, not after a contract renewal [S5].",
    ])
))

# ---------------------------------------------------------------- 10
S.append(P("10. Limitations", h1))
S.append(P(
    "This is a desk review, not a study of platform behaviour. Vendor pages are self-reported and change without notice; FEP figures come through a secondary summary; "
    "the two fundraiser surveys differ in sample and wording; and no source reports platform-level churn, logo counts or cancellation reasons. "
    "Sector and regional claims are inferences. The six-platform set is illustrative, not a census. Prices were valid on 4 December 2026 and may vary by country, currency and contract. "
    "A stronger study would pair platform data with nonprofit interviews and a matched cohort analysis.", body))

# ---------------------------------------------------------------- sources
S.append(P("Source log", h1))
S.append(P("All URLs accessed 4 December 2026; publisher and year are as published, with the access year used where a page is undated.", small))
srcs = [
    "[S1] Donorbox, \"Pricing\", 2026. https://donorbox.org/plans/pricing",
    "[S2] Givebutter, \"Pricing\", 2026. https://givebutter.com/pricing",
    "[S3] Zeffy, \"Pricing & Fees: 100% Free for Nonprofits\", 2026. https://www.zeffy.com/home/free-online-fundraising-platform",
    "[S4] Funraise, \"Pricing\", 2026. https://www.funraise.org/pricing",
    "[S5] Cotara, \"Donor retention 2025: the 18.9% problem\", citing the Fundraising Effectiveness Project Q4 2025. https://usecotara.com/insights/donor-retention-2025",
    "[S6] Bloomerang, \"Mission Retainable\" report release, PRNewswire, 18 February 2025. https://www.prnewswire.com/news-releases/bloomerang-report-shows-gap-between-donor-expectations-and-nonprofit-actions-highlights-what-inspires-giving-302378941.html",
    "[S7] Bloomerang, \"Generational Giving Report\" release, 27 August 2024. https://bloomerang.com/news/bloomerangs-generational-giving-report",
    "[S8] Neon One, \"Pricing\", 2026. https://neonone.com/pricing",
    "[S9] Neon One, \"2025 Partner Program Kickoff\" presentation, 2025. https://neonone.com/wp-content/uploads/2025/09/2025-NEON-ONE-Partner-Program-Kickoff.pdf",
    "[S10] Bloomerang, \"Customer Impact: Limit Less, Raise More\", 2026. https://bloomerang.com/experience/impact",
    "[S11] Business Wire, \"GoFundMe Completes Acquisition of Classy\", 17 May 2022. https://www.businesswire.com/news/home/20220517006221/en/GoFundMe-Completes-Acquisition-of-Classy",
]
for s in srcs:
    S.append(P(s, ParagraphStyle("src", parent=small, fontSize=7.5, leading=9.6, spaceAfter=2.2, alignment=TA_LEFT)))

S.append(Spacer(1, 8))
S.append(P("Companion file: bountix_cmx4w5jkb02edkc2pf3hd8jfz_evidence_register.csv, containing the platform-level figures in section 5 and the source key above.", small))

doc.build(S, canvasmaker=Doc)
print("built", OUT)