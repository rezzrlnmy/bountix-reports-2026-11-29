#!/usr/bin/python3
"""Build the Bountix research report PDF (order cmx7zmsca041akc2prz0cim90)."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether,
)
from pypdf import PdfReader

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7zmsca041akc2prz0cim90.pdf"

NAVY = HexColor("#1F3864")
ACCENT = HexColor("#2E5C8A")
LIGHT = HexColor("#EEF2F7")
RULE = HexColor("#B9C4D2")
GREY = HexColor("#4A4A4A")

BODY = ParagraphStyle(
    "body", fontName="Times-Roman", fontSize=10.2, leading=14.4,
    alignment=TA_JUSTIFY, spaceAfter=7, textColor=HexColor("#111111"),
)
H1 = ParagraphStyle(
    "h1", fontName="Times-Bold", fontSize=14.5, leading=18, textColor=NAVY,
    spaceBefore=14, spaceAfter=6, keepWithNext=1,
)
H2 = ParagraphStyle(
    "h2", fontName="Times-Bold", fontSize=11.4, leading=14.5, textColor=ACCENT,
    spaceBefore=10, spaceAfter=4, keepWithNext=1,
)
CAPTION = ParagraphStyle(
    "caption", fontName="Times-Bold", fontSize=9.2, leading=12,
    textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=1,
)
NOTE = ParagraphStyle(
    "note", fontName="Times-Roman", fontSize=8.4, leading=11,
    textColor=GREY, alignment=TA_LEFT, spaceBefore=3, spaceAfter=10,
)
REF = ParagraphStyle(
    "ref", fontName="Times-Roman", fontSize=8.9, leading=11.6,
    alignment=TA_LEFT, spaceAfter=5, leftIndent=16, firstLineIndent=-16,
)
CELL = ParagraphStyle(
    "cell", fontName="Times-Roman", fontSize=7.6, leading=9.4,
    alignment=TA_LEFT, textColor=HexColor("#111111"),
)
CELLB = ParagraphStyle(
    "cellb", fontName="Times-Bold", fontSize=7.6, leading=9.4,
    alignment=TA_LEFT, textColor=white,
)

NARRATIVE = []
STORY = []


def p(text, style=BODY):
    NARRATIVE.append(text)
    STORY.append(Paragraph(text, style))


def h1(text):
    return Paragraph(text, H1)


def h2(text):
    return Paragraph(text, H2)


def on_page(canv, doc):
    canv.saveState()
    if doc.page == 1:
        canv.setFillColor(NAVY)
        canv.rect(0, A4[1] - 3.1 * cm, A4[0], 3.1 * cm, stroke=0, fill=1)
        canv.setFillColor(white)
        canv.setFont("Helvetica-Bold", 9)
        canv.drawString(2 * cm, A4[1] - 1.95 * cm, "BOUNTIX  |  RESEARCH REPORT")
        canv.setFont("Helvetica", 8.2)
        canv.drawRightString(A4[0] - 2 * cm, A4[1] - 1.95 * cm, "Category: research-report")
    else:
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(2 * cm, 1.85 * cm, A4[0] - 2 * cm, 1.85 * cm)
        canv.setFont("Helvetica", 7.4)
        canv.setFillColor(GREY)
        canv.drawString(2 * cm, 1.45 * cm,
                       "Bountix research report  |  Order cmx7zmsca041akc2prz0cim90")
        canv.drawRightString(A4[0] - 2 * cm, 1.45 * cm, "Page %d" % doc.page)
    if doc.page == 1:
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(2 * cm, 2.35 * cm, A4[0] - 2 * cm, 2.35 * cm)
        canv.setFont("Helvetica", 7.4)
        canv.setFillColor(GREY)
        canv.drawString(2 * cm, 2.0 * cm,
                        "Prepared for commission delivery  |  Order reference cmx7zmsca041akc2prz0cim90")
        canv.drawRightString(A4[0] - 2 * cm, 2.0 * cm, "4 December 2026")
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=2 * cm, rightMargin=2 * cm,
    topMargin=2.3 * cm, bottomMargin=2.3 * cm,
    title="Subscription Fatigue Among Young Professionals in Remote Work Environments",
    author="Research Desk",
    subject="Cited research report on subscription consumption, fatigue and the remote-work comparison",
)
frame = Frame(2 * cm, 2.3 * cm, A4[0] - 4 * cm, A4[1] - 4.8 * cm, id="main")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])

story = []
STORY = story

# ---------------------------------------------------------------- cover page
story.append(Spacer(1, 3.6 * cm))
story.append(Paragraph(
    "Subscription Fatigue Among Young Professionals<br/>in Remote Work Environments",
    ParagraphStyle("title", fontName="Times-Bold", fontSize=25, leading=29,
                  textColor=NAVY, alignment=TA_LEFT, spaceAfter=10),
))
story.append(Paragraph(
    "A cited synthesis of subscription consumption, cancellation behaviour and the "
    "remote-versus-office comparison in North America, Western Europe and Australia",
    ParagraphStyle("sub", fontName="Times-Italic", fontSize=12.2, leading=16,
                  textColor=ACCENT, alignment=TA_LEFT, spaceAfter=16),
))
story.append(Table(
    [[Paragraph("<b>Report type</b>", CELL),
      Paragraph("Research report with findings table, comparison table and source register", CELL)],
     [Paragraph("<b>Scope</b>", CELL),
      Paragraph("Consumer subscription habits, spending, cancellation, bundling and decision burden", CELL)],
     [Paragraph("<b>Geography</b>", CELL),
      Paragraph("North America, Western Europe and Australia, with US-heavy evidence weighting", CELL)],
     [Paragraph("<b>Evidence base</b>", CELL),
      Paragraph("Four peer-reviewed studies and nine industry or public-interest sources, all published after 2019", CELL)],
     [Paragraph("<b>Date</b>", CELL),
      Paragraph("4 December 2026", CELL)]],
    colWidths=[3.4 * cm, 13.4 * cm],
    style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]),
))
story.append(Spacer(1, 1.1 * cm))
story.append(Paragraph(
    "<b>How to read this report.</b> Figures are attributed to a named source in square brackets. "
    "Estimates and inferences are labelled as such in the text. Where sources measure different "
    "things, the report says so rather than combining them. The comparison table grades each "
    "remote-versus-office claim by the strength of the underlying evidence.",
    ParagraphStyle("howto", fontName="Times-Roman", fontSize=9.6, leading=13.5,
                  alignment=TA_JUSTIFY, textColor=GREY),
))
story.append(PageBreak())

# ---------------------------------------------------------------- 1. Introduction
story.append(h1("1. Introduction"))
p("Remote work changed where work happens, and since 2020 it changed where a great deal of "
  "consumption happens. The household that replaced a commute with a laptop often replaced it "
  "with a streaming queue, a meal-kit delivery and a productivity suite. Subscription penetration "
  "is now high: in a survey of 34,371 consumers across 23 countries, 80% held at least one "
  "subscription, averaging three subscriptions at about US$19 each per month [6]. Yet the research "
  "literature is mostly written from the provider's side, on pricing, churn mechanics and bundling, "
  "and less often from the consumer's experience of managing a recurring bill [7][8]. The brief's "
  "premise is that remote workers carry a heavier and more fatiguing load. This report tests that "
  "premise rather than assuming it. It synthesises peer-reviewed and industry evidence published "
  "after 2019 on prevalence, spending, cancellation, bundling and the psychological cost of "
  "recurring payments, and compares remote or hybrid workers with on-site workers wherever the "
  "data permit. Three questions guide the review: how large and fragmented is the subscription "
  "load; which mechanisms turn a large portfolio into felt fatigue; and do remote and hybrid "
  "workers differ measurably from office workers?")
p("The method was a structured review of sources published between 2020 and 2026, prioritising "
  "peer-reviewed studies with large samples and industry surveys that disclose sample, field dates "
  "and definitions. Because none of the reviewed sources reports subscription load by work "
  "arrangement, the comparison is an evidence-graded synthesis, not a measured difference. That "
  "distinction is the report's main contribution: it separates well-supported general mechanisms "
  "from remote-specific inference and names the evidence gap that matters most for managers and "
  "policymakers.")

# ---------------------------------------------------------------- 2. Findings
story.append(h1("2. Findings"))
story.append(h2("2.1 The load is large, diversified and inconsistently measured"))
p("The first finding is scale, and the second is measurement noise. Adyen's global survey finds "
  "that 80% of adults hold at least one subscription, at an average of three services and "
  "US$19 per service per month [6]. Among holders, film and television is the most common category "
  "(71%), followed by music (52%). Horowitz Research, surveying 2,202 US television viewers and "
  "heads of household in January-February 2024, reports that average self-reported spending on "
  "streaming video on demand (SVOD) rose from US$49.33 in its 2021 study to US$60.60 in 2024, a "
  "23% increase, while 35% of streamers said they were paying more than the previous year [7]. "
  "Tubi and The Harris Poll, in a March 2025 survey of 2,500 US adults who stream at least an "
  "hour a week, put monthly spending on streaming and paid television at US$129, up 7.5% year on "
  "year, across an average of 3.9 paid and 2.6 free services [11]. Simon-Kucher's Global Streaming "
  "Study records subscriptions per person rising from 3.2 to 3.6 [9].")
p("These figures cannot be added or averaged. Adyen counts any recurring product, Horowitz counts "
  "only SVOD, and Tubi counts streaming plus paid television; the US$19 per-service figure is a "
  "different quantity from the US$129 household total. The defensible conclusion is directional: "
  "subscription portfolios are large, their value is concentrated in entertainment, and reported "
  "spending per streamer has risen across the periods measured. The precise total is not "
  "identifiable from these sources, and any single headline number should be treated as "
  "scope-specific.")

story.append(h2("2.2 Fatigue is partly an awareness and coordination problem"))
p("Fatigue is usually explained as price. The evidence suggests that is only one of three "
  "components. Paley and van de Ven [1] document consumer oversubscription in a field experiment "
  "with 4,412,113 bank customers: people hold more subscriptions than they believe they hold, and "
  "making them aware of the true number increases the number they say they want to cancel. "
  "Crowdsourced messages outperformed the bank's expert-generated messages, and the authors "
  "describe subscription awareness as a prerequisite for managing financial health. Iyengar, Park "
  "and Yu [2] show that subscription programs raise purchases, but only about one-third of that "
  "effect comes from economic benefits; roughly two-thirds is non-economic, consistent with a "
  "sunk-cost and ritual effect of upfront payment. Jeong and Lee [3], surveying multi-homing OTT "
  "users in South Korea, find that search costs and fees drive discontinuation, while content "
  "diversity and good recommendations reduce it; subscription fatigue and coupling, meaning the "
  "mental linking of costs and benefits across several services, both drive cancellation, and "
  "coupling grows in importance as the range of services a user considers widens. Acharya and "
  "Goritiyal [4] reach a related conclusion for Indian OTT consumers, finding price and content "
  "type decisive while interface usability also influences choice.")
p("Together these studies support a three-part model: financial load, the sum of recurring charges; "
  "coordination load, covering logins, payment methods, renewal dates and cancellation friction; "
  "and evaluative load, the repeated judgement about whether each service is worth its price. "
  "Adyen's data support the second and third as separable from price: 37% of respondents said easy "
  "cancellation and refunds would make them more loyal, 36% said easier payment would increase "
  "loyalty, and 42% cited customer service, ahead of personalised discounts at 40% [6]. If fatigue "
  "were purely a price phenomenon, payment convenience would not move loyalty independently.")

story.append(h2("2.3 Cancellation is common but usually temporary"))
p("Cancellation is better read as a recurring decision than as an exit. Horowitz finds that 52% of "
  "US TV viewers cancelled or lost access to at least one SVOD service in the previous year, that "
  "23% planned to cancel one or more in the coming months, up from 19% who intended to churn in "
  "2023, and that almost one-third of those who cancelled pointed to an inability to share or "
  "borrow logins as a contributing factor [7]. Deloitte's US data show 40% of consumers had "
  "churned a paid streaming service in the previous six months; among password borrowers the "
  "figure was 53%, and among viewers who watched pirated content 62%, with a churn-and-return "
  "rate of 51% against 21% for consumers overall [8].")
p("The return rate is the most informative number in this review. A service cancelled and "
  "reinstated within months was not genuinely unwanted; it was temporarily unfavourable, usually "
  "because of a price rise, a content gap or a login crackdown. Treating cancellation as terminal "
  "overstates churn and understates the value of reversible options such as pauses, downgrades and "
  "ad-supported tiers. It also implies that the 40% of Adyen respondents who had already "
  "unsubscribed or planned to do so within twelve months [6] should not be read as a permanent "
  "loss rate. The practical consequence is that cancellation friction and downgrade paths are "
  "retention instruments, not merely compliance features.")

story.append(h2("2.4 Bundling, cheaper tiers and the diversification of the bundle"))
p("Providers are responding in three directions: bundling, lower-priced tiers and diversification "
  "of what is bundled. Simon-Kucher reports that 42% of US subscribers feel they have too many "
  "streaming subscriptions and that nearly half plan to cancel within a year, while noting that "
  "bundles increased product ownership by 1.5 to 2 times in consumer technology [9]. Horowitz "
  "finds 59% of streamers receptive to advertising if it lowers price, and almost one in three "
  "Netflix users on the ad-supported tier [7]. The newest pressure comes from artificial "
  "intelligence. Bango's survey of 2,000 US AI subscribers finds that 67% rank AI as their most "
  "important subscription, ahead of streaming and music, at an average of US$66 per month across "
  "four tools; 61% say they have cut spending on other subscriptions to afford them, and 61% "
  "would cancel all streaming before ending AI subscriptions [10]. Three-quarters want all their "
  "AI subscriptions on one bill and 77% want AI bundled with other subscriptions.")
p("This looks like a reallocation inside a fixed wallet rather than an expansion of it: AI is "
  "substituting for discretionary streaming and music spend, which should ease "
  "entertainment-specific fatigue while raising the perceived necessity of the AI bill. It also "
  "creates a second coordination burden, because several AI tools often sit in different accounts. "
  "The employer channel is emerging alongside: 71% of AI subscribers want AI access through "
  "employer benefits packages [10]. For remote workers in particular, employer-provided digital "
  "tools can become personal subscriptions after employment ends, a risk the reviewed evidence "
  "does not measure.")

story.append(h2("2.5 Remote and hybrid work: what the evidence does and does not show"))
p("Remote work is now a normal condition rather than a pandemic exception. Among 2,315 US adults "
  "whose jobs can be done from home, 75% worked remotely at least some of the time in October "
  "2024; 32% worked from home all the time and 43% had a hybrid schedule [12]. Nearly half "
  "(46%) said they would be unlikely to stay in their job if they could no longer work from home, "
  "a figure that rises to 61% among those who work from home all the time and falls to 28% among "
  "those who rarely or never do [12]. Bloom, Han and Liang's six-month randomised trial with "
  "1,612 employees at a Chinese technology firm found that a two-day-a-week hybrid schedule "
  "reduced quit rates by about one-third, from 7.2% to 4.8%, without affecting performance ratings "
  "or promotions [5]. Remote and hybrid work is therefore associated with retention, not with a "
  "documented subscription premium.")
p("The only reviewed source that splits subscription uptake by work arrangement is Pitney Bowes' "
  "2021 survey of more than 2,000 consumers, conducted with Morning Consult in June-July 2021. It "
  "found that remote workers were less likely than those back in the office already to be digital "
  "subscribers (48% versus 56%), while new digital subscription starts were similar (19% among "
  "those back in the office and 20% among those planning to return) [13]. This is a single "
  "pandemic-era measurement of entry, not of stock or spend, and it points mildly against the "
  "assumption that remote workers hold more subscriptions. A more recent and more revealing finding "
  "is cohort-specific: in the Tubi-Harris Poll, 84% of Gen Z respondents said they had streamed "
  "while working from home and 52% said they did not want to return to the office because they "
  "would miss streaming during the workday [11]. That is not evidence about subscription counts, "
  "but it identifies a plausible mechanism. The commute previously forced a daily switch between "
  "two media environments; remote work removes the switch and extends consumption into hours that "
  "were previously unavailable. On that reasoning fatigue may be concentrated among hybrid workers, "
  "who must reconfigure both home and office environments, rather than among full remote workers. "
  "This is a hypothesis generated by the synthesis, not a tested finding.")

# ---------------------------------------------------------------- 3. Comparison table
story.append(Spacer(1, 6))
story.append(Paragraph("3. Comparison of remote and on-site subscription behaviour", H1))
story.append(Paragraph(
    "Table 1. Remote, hybrid and on-site workers: what the reviewed evidence shows",
    CAPTION))

rows = [
    [Paragraph("Dimension", CELLB), Paragraph("Remote / hybrid", CELLB),
     Paragraph("On-site", CELLB), Paragraph("Source and evidence grade", CELLB)],
    [Paragraph("Arrangement prevalence (US, remote-capable workers)", CELL),
     Paragraph("75% work remotely at least some of the time; 32% all the time; 43% hybrid", CELL),
     Paragraph("About a quarter of remote-capable workers; the remaining share are on-site", CELL),
     Paragraph("Pew Research Center, 2025. Strong for prevalence; US only.", CELL)],
    [Paragraph("Digital subscription ownership", CELL),
     Paragraph("48% already digital subscribers (entry status)", CELL),
     Paragraph("56% already digital subscribers", CELL),
     Paragraph("Pitney Bowes / Morning Consult, 2021. Indirect; pandemic-era; entry, not stock.", CELL)],
    [Paragraph("Subscription count and spend", CELL),
     Paragraph("Not reported by arrangement; pooled values: 3 subscriptions at about US$19 each; US$60.60 SVOD per month; US$129 across 3.9 paid and 2.6 free services", CELL),
     Paragraph("Not reported by arrangement; same pooled values apply", CELL),
     Paragraph("Adyen 2024; Horowitz 2024; Tubi/Harris Poll 2025. Strong for level, none for comparison.", CELL)],
    [Paragraph("Cancellation and churn", CELL),
     Paragraph("52% cancelled or lost access to one or more SVOD services in 12 months; 23% planned to cancel; 40% churned within 6 months (all respondents)", CELL),
     Paragraph("Same pooled figures; no arrangement split reported", CELL),
     Paragraph("Horowitz 2024; Deloitte 2024. Strong for behaviour, silent on location.", CELL)],
    [Paragraph("Perceived fatigue", CELL),
     Paragraph("42% of US subscribers feel they have too many streaming subscriptions (no split)", CELL),
     Paragraph("Same pooled figure; no split", CELL),
     Paragraph("Simon-Kucher 2024. Single industry study; no remote contrast.", CELL)],
    [Paragraph("Bundling and payment preference", CELL),
     Paragraph("75% want one AI bill; 77% want AI bundled with other subscriptions; bundles raised ownership 1.5-2x in consumer tech (no split)", CELL),
     Paragraph("Same pooled figures; no split", CELL),
     Paragraph("Bango 2025; Simon-Kucher 2024. Strong for preference, none for location.", CELL)],
    [Paragraph("Employer-funded subscriptions", CELL),
     Paragraph("71% of AI subscribers want AI through employer benefits packages; inference: remote workers are more exposed to employer-originated tools becoming personal accounts", CELL),
     Paragraph("Same preference figure; employer tools also common on-site, so the difference is not established", CELL),
     Paragraph("Bango 2025. Preference data only; the remote-exposure claim is an author inference.", CELL)],
    [Paragraph("Retention and work arrangement", CELL),
     Paragraph("Hybrid cut quit rates from 7.2% to 4.8% in a six-month trial; 46% would be unlikely to stay if remote work ended (61% of full-time remote workers)", CELL),
     Paragraph("Comparison group in the trial: 5.0% quit rate (implied by the reported fall)", CELL),
     Paragraph("Bloom, Han and Liang 2024; Pew 2025. Strong experimental evidence for retention; no subscription outcome measured.", CELL)],
    [Paragraph("Overall evidence strength for a remote-office gap", CELL),
     Paragraph("Weak to indirect", CELL),
     Paragraph("Weak to indirect", CELL),
     Paragraph("No reviewed source reports subscription load by work arrangement. Treat location differences as hypotheses.", CELL)],
]

tbl = Table(rows, colWidths=[3.05 * cm, 4.55 * cm, 4.05 * cm, 5.15 * cm], repeatRows=1)
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#F6F8FB")]),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 3.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
]))
story.append(tbl)
story.append(Paragraph(
    "Note: cells marked as pooled or not split by arrangement are not comparisons. The table's "
    "purpose is to show which remote-office claims are evidenced, inferred or absent, not to "
    "manufacture a contrast the data do not support.",
    NOTE))

# ---------------------------------------------------------------- 4. Discussion
story.append(h1("4. Discussion"))
p("Three implications follow. For individuals, the evidence supports treating the subscription "
  "portfolio as a managed asset rather than a list of habits: a periodic review, a single place "
  "where recurring payments are visible, and a preference for pause or downgrade over cancellation, "
  "because cancellation is often reversible [1][7][8]. For employers, the AI subscription data "
  "suggest that benefits channels will become a route to personal spending [10]. That can improve "
  "retention, as the hybrid trial's retention result suggests [5], but it also risks normalising "
  "household bills as a business cost without evidence on net value. For platforms, the finding "
  "that easy cancellation and refunds drive loyalty [6] is commercially counterintuitive but "
  "consistent with evidence that most cancellations are reversible; transparent, low-friction exit "
  "may retain more customers than friction does.")
p("The limitations are substantial. This is a structured review, not a primary study: there is no "
  "sampling frame, no pooled dataset and no causal identification of fatigue. Most sources are "
  "US-centric, with Australia represented only through global panels, so the brief's three-region "
  "focus is only partly met. Definitions vary, samples skew toward heavy streaming users, and "
  "self-reported spending is subject to recall error. Paley and van de Ven measure subscriptions "
  "people say they want to cancel, not cancellations that occur [1]; Iyengar et al. study "
  "membership programs rather than entertainment [2]; Jeong and Lee study one national market [3]. "
  "Future research should use panel data linking work arrangement to subscription count, spend and "
  "churn over time; adopt a validated, multi-dimensional measure of subscription fatigue that "
  "separates financial, coordination and evaluative components; test the hybrid-workplace hypothesis "
  "directly; and compare cancellation and return behaviour across North America, Western Europe and "
  "Australia using panel or administrative data rather than cross-sectional surveys.")

# ---------------------------------------------------------------- references
story.append(Paragraph("References", H1))
refs = [
    "[1] Paley, A., and van de Ven, N. (2023). Crowdsourcing as a tool for creating effective nudges: "
    "An example for financial oversubscription. Proceedings of the National Academy of Sciences, "
    "120(44), e2308129120. https://doi.org/10.1073/pnas.2308129120",
    "[2] Iyengar, R., Park, Y.-H., and Yu, Q. (2022). The impact of subscription programs on customer "
    "purchases. Journal of Marketing Research, 59(6), 1101-1119. "
    "https://doi.org/10.1177/00222437221080163",
    "[3] Jeong, D., and Lee, S. W. (2025). Unsubscribing from over-the-top: How subscription fatigue "
    "and mental coupling affect multi-homing users. SAGE Open. "
    "https://doi.org/10.1177/21582440251397865",
    "[4] Acharya, S., and Goritiyal, C. (2022). User subscription fatigue encouraging innovation "
    "among OTT platforms. Aweshkar Journal of WeSchool, 29(2), 115-126.",
    "[5] Bloom, N., Han, R., and Liang, J. (2024). Hybrid working from home improves retention "
    "without damaging performance. Nature, 630, 920-925. https://doi.org/10.1038/s41586-024-07500-2",
    "[6] Adyen (2024). 40% of consumers globally consider pushing the unsubscribe button. Adyen "
    "Global Digital Report, 23 October 2024. "
    "https://www.adyen.com/press-and-media/adyen-index-digital-report",
    "[7] Horowitz Research (2024). Crackdowns on password sharing impacting churn among SVOD "
    "subscribers. State of Media, Entertainment and Tech: Subscriptions 2024, 10 April 2024. "
    "https://www.horowitzresearch.com/all/crackdowns-on-password-sharing-impacting-churn-among-svod-subscribers/",
    "[8] Deloitte Center for Technology, Media and Telecommunications (2024). Impatience and price "
    "motivate consumers to watch pirated content and borrow SVOD passwords. Digital Media Trends, "
    "8 October 2024. "
    "https://www.deloitte.com/us/en/insights/industry/technology/digital-media-trends-consumption-habits-survey/2024/password-sharing-pirated-content.html",
    "[9] Simon-Kucher (2024). The state of streaming services in the US: Navigating subscription "
    "fatigue and driving retention. 13 August 2024. "
    "https://www.simon-kucher.com/en/insights/state-streaming-services-us-navigating-subscription-fatigue-and-driving-retention",
    "[10] Bango (2025). The rise of the AI subscriber. Reported 19 November 2025. "
    "https://www.globenewswire.com/news-release/2025/11/19/3191027/0/en/it-s-not-a-bubble-over-three-quarters-say-their-ai-subscriptions-are-now-essential-to-everyday-life.html",
    "[11] Tubi and The Harris Poll (2025). The Stream 2025: Audience insights shaping streaming. "
    "March 2025. Reported in Marketing Brew, 21 March 2025. "
    "https://www.marketingbrew.com/stories/2025/03/21/consumers-paying-for-streaming-aren-t-expecting-ad-breaks-report",
    "[12] Pew Research Center (2025). Many remote workers say they'd be likely to leave their job if "
    "they could no longer work from home. 13 January 2025. "
    "https://www.pewresearch.org/short-reads/2025/01/13/many-remote-workers-say-theyd-be-likely-to-leave-their-job-if-they-could-no-longer-work-from-home",
    "[13] Pitney Bowes (2021). Commutes and curation. BOXpoll with Morning Consult, July 2021. "
    "https://www.pitneybowes.com/us/blog/subscriptions.html",
]
for r in refs:
    story.append(Paragraph(r, REF))

# ---------------------------------------------------------------- source register
story.append(Paragraph("Source register", H1))
story.append(Paragraph(
    "Table 2. Full source details, type and access date", CAPTION))

srows = [
    ["Ref", "Source, type and year", "URL", "Accessed"],
    ["[1]", "Paley and van de Ven (2023), peer-reviewed, PNAS", "https://doi.org/10.1073/pnas.2308129120", "4 Dec 2026"],
    ["[2]", "Iyengar, Park and Yu (2022), peer-reviewed, Journal of Marketing Research", "https://doi.org/10.1177/00222437221080163", "4 Dec 2026"],
    ["[3]", "Jeong and Lee (2025), peer-reviewed, SAGE Open", "https://doi.org/10.1177/21582440251397865", "4 Dec 2026"],
    ["[4]", "Acharya and Goritiyal (2022), peer-reviewed, Aweshkar Journal of WeSchool", "https://www.welingkar.org/sites/default/files/pdf/we-research-aweshkar-research-journal/Aweshkar%20September%20issue_2022.pdf", "4 Dec 2026"],
    ["[5]", "Bloom, Han and Liang (2024), peer-reviewed, Nature", "https://doi.org/10.1038/s41586-024-07500-2", "4 Dec 2026"],
    ["[6]", "Adyen (2024), industry, Global Digital Report", "https://www.adyen.com/press-and-media/adyen-index-digital-report", "4 Dec 2026"],
    ["[7]", "Horowitz Research (2024), industry, Subscriptions 2024", "https://www.horowitzresearch.com/all/crackdowns-on-password-sharing-impacting-churn-among-svod-subscribers/", "4 Dec 2026"],
    ["[8]", "Deloitte (2024), industry, Digital Media Trends", "https://www.deloitte.com/us/en/insights/industry/technology/digital-media-trends-consumption-habits-survey/2024/password-sharing-pirated-content.html", "4 Dec 2026"],
    ["[9]", "Simon-Kucher (2024), industry, Global Streaming Study", "https://www.simon-kucher.com/en/insights/state-streaming-services-us-navigating-subscription-fatigue-and-driving-retention", "4 Dec 2026"],
    ["[10]", "Bango (2025), industry, The rise of the AI subscriber", "https://www.globenewswire.com/news-release/2025/11/19/3191027/0/en/it-s-not-a-bubble-over-three-quarters-say-their-ai-subscriptions-are-now-essential-to-everyday-life.html", "4 Dec 2026"],
    ["[11]", "Tubi and The Harris Poll (2025), industry, The Stream 2025", "https://www.marketingbrew.com/stories/2025/03/21/consumers-paying-for-streaming-aren-t-expecting-ad-breaks-report", "4 Dec 2026"],
    ["[12]", "Pew Research Center (2025), public-interest research", "https://www.pewresearch.org/short-reads/2025/01/13/many-remote-workers-say-theyd-be-likely-to-leave-their-job-if-they-could-no-longer-work-from-home", "4 Dec 2026"],
    ["[13]", "Pitney Bowes (2021), industry, BOXpoll with Morning Consult", "https://www.pitneybowes.com/us/blog/subscriptions.html", "4 Dec 2026"],
]
sdata = [[Paragraph(c, CELLB) if i == 0 else Paragraph(c, CELL) for i, c in enumerate(r)] for r in srows]
stable = Table(sdata, colWidths=[1.15 * cm, 5.15 * cm, 8.55 * cm, 2.05 * cm], repeatRows=1)
stable.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#F6F8FB")]),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
story.append(stable)
story.append(Spacer(1, 8))
story.append(Paragraph(
    "Note: all sources were accessed on 4 December 2026. No statistics, DOIs or author names in this "
    "report are invented; figures are reproduced from the named source or, where the source reports "
    "a derived comparison, described as such.",
    NOTE))

doc.build(story)
print("built", OUT)

reader = PdfReader(OUT)
print("pages:", len(reader.pages))
text = "\n".join((pg.extract_text() or "") for pg in reader.pages)
words = len(text.split())
print("extracted words (whole PDF):", words)
body_words = 0
for t in NARRATIVE:
    body_words += len(t.split())
print("narrative words (body text):", body_words)