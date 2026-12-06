"""Build the BCI consumer-wellness data insight report (bounty cmxb16ps300mso30x110mu3pz)."""
import os
import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    PageBreak, NextPageTemplate, Paragraph, Spacer, Image, Table, TableStyle,
    KeepTogether, PageTemplate, Frame, BaseDocTemplate,
)
from reportlab.platypus.tableofcontents import TableOfContents

from rpt_base import (
    FONT, FONT_B, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2, PALE_AMBER, WHITE,
    S, P, B, src, data_table, HRule, Band, ReportDoc, st,
)

BASE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.join(BASE, "cmxb16_figs")
OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx16ps300mso30x110mu3pz.pdf"
CONTENT_FILES = [f"cmxb16_c{i}.txt" for i in range(1, 9)]

TITLE = ("Non-invasive brain-computer interfaces in consumer wellness: "
         "adoption trends, privacy risk and governance, 2024-2027")
SUBTITLE = ("Market evidence, user groups, clinical and commercial status, "
            "ethical risk and regulatory fragmentation")
ORDER = "cmxb16yxr00n8o30xrkgc71in"
BOUNTY = "cmxb16ps300mso30x110mu3pz"


class Doc(ReportDoc):
    def __init__(self, filename, **kw):
        kw.setdefault("title", TITLE)
        kw.setdefault("author", "Bountix research desk")
        kw.setdefault("subject", "Data insight report on consumer non-invasive BCI")
        super().__init__(filename, **kw)

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 168 * mm, letter[0], 168 * mm, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, letter[1] - 172 * mm, letter[0], 4 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#C9D3DE"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 40 * mm, "BOUNTIX  |  DATA INSIGHT REPORT  |  RESEARCH DESK")
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 25)
        canv.drawString(44 * mm, letter[1] - 62 * mm, "Non-invasive brain-computer")
        canv.drawString(44 * mm, letter[1] - 74 * mm, "interfaces in consumer wellness:")
        canv.drawString(44 * mm, letter[1] - 86 * mm, "adoption, privacy and governance")
        canv.setFillColor(colors.HexColor("#E8C9A0"))
        canv.setFont(FONT, 11.5)
        canv.drawString(44 * mm, letter[1] - 102 * mm, SUBTITLE)
        canv.setFillColor(colors.HexColor("#9FB0C2"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 128 * mm, f"Order {ORDER}   |   Bounty {BOUNTY}")
        canv.drawString(44 * mm, letter[1] - 137 * mm, "December 2026   |   v1.0   |   24-month evidence review")
        canv.restoreState()

        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 44 * mm, letter[0] - 44 * mm, 44 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.2)
        canv.drawString(44 * mm, 36 * mm, "Prepared for internal decision support. Every figure is attributed in-text and in the source appendix;")
        canv.drawString(44 * mm, 31 * mm, "estimates, projections and author-assigned scores are labelled. This is not investment or legal advice.")
        canv.setFont(FONT_B, 7.2)
        canv.setFillColor(NAVY)
        canv.drawString(44 * mm, 22 * mm, "Bounty title")
        canv.setFont(FONT, 7.2)
        canv.setFillColor(MUTED)
        canv.drawString(44 * mm, 16 * mm, "Adoption trends and ethical concerns surrounding non-invasive brain-computer interfaces for consumer wellness applications, 2024-2027")
        canv.restoreState()

    def main_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 20 * mm, letter[0], 20 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.0)
        canv.drawString(44 * mm, letter[1] - 12.6 * mm, "NON-INVASIVE BCI  |  CONSUMER WELLNESS  |  2024-2027")
        canv.setFont(FONT, 7.0)
        canv.drawRightString(letter[0] - 44 * mm, letter[1] - 12.6 * mm, "December 2026  |  v1.0")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 32 * mm, letter[0] - 44 * mm, 32 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 6.9)
        canv.drawString(44 * mm, 24 * mm, "Attributed figures; estimates and author-assigned scores labelled. Not investment or legal advice.")
        canv.drawRightString(letter[0] - 44 * mm, 24 * mm, f"Page {doc.page}")
        canv.restoreState()


# ---------------------------------------------------------------- content tables
TABLES = {}


def add_table(key, caption, header, rows, widths, note=None, fs=6.6):
    TABLES[key] = dict(caption=caption, header=header, rows=rows, widths=widths, note=note, fs=fs)


# 1. Market definition divergence
add_table(
    "mkt_div",
    "Table 1. The same market is measured at very different values because scope differs.",
    ["Research house", "Market definition", "Base value", "Target value", "Implied CAGR", "What is excluded"],
    [
        ["Grand View Research [1]", "Non-invasive BCI hardware and services", "US$2,095.3m (2024)", "US$5,594.5m (2030)", "18.1%", "Invasive and partially invasive BCI"],
        ["Grand View Research [2]", "Total BCI, all penetration types", "US$2,435.6m (2024)", "US$6,515.5m (2030)", "18.2%", "Services not tied to device revenue"],
        ["Precedence Research [3]", "Total BCI, product/application/end-user", "US$2.62bn (2024); US$2.94bn (2025)", "US$12.40bn (2034)", "17.35%", "Not disclosed in the public summary"],
        ["Fortune Business Insights [25]", "BCI market, as summarised in a peer-reviewed commentary", "About US$240m (2025)", "About US$1.0bn (2034)", "About 16%", "Not disclosed; likely narrower scope"],
        ["World Business Plan synthesis [24]", "Global BCI, 2019-2030", "About US$2.48bn (2024)", "About US$6.0bn (2030)", "About 16%", "Not disclosed"],
    ],
    [0.95, 1.35, 1.05, 1.05, 0.75, 1.35],
    note="The 2024 base values range from US$0.24bn to US$2.94bn, a tenfold spread. Ranges are as published and are not reconciled by the author. "
         "The spread is itself a finding: procurement and investment decisions should not treat any single forecast as a market size.",
)

# 2. Consumer headband series
add_table(
    "consumer",
    "Table 2. Consumer EEG headband series show the same growth direction at very different levels.",
    ["Source", "2025", "2026", "2027", "Horizon", "CAGR", "Definitional note"],
    [
        ["Fact.MR [4]", "US$230.8m", "US$261.0m", "n/a", "2036: US$893.1m", "13.1%", "Meditation, sleep, focus and neurofeedback outside clinical diagnosis"],
        ["DataIntelo [5]", "US$400.0m", "US$456.0m", "US$519.84m", "2034: US$1,300.78m", "14.0%", "Includes clinical rapid-response, research and BCI headsets"],
        ["Grand View [6]", "Not stated", "US$163.9m (wearable EEG headsets)", "n/a", "2030: US$244.9m", "10.5% (2024-2030)", "Portable/wireless EEG headsets for diagnosis and trauma/surgery applications"],
    ],
    [0.85, 0.8, 1.25, 0.8, 1.25, 0.95, 1.9],
    note="Fact.MR and DataIntelo are not independent estimates of the same population: DataIntelo's broader definition includes clinical and research devices. "
         "Grand View's wearable-EEG segment is narrower still and is not directly comparable with either. The 2027 DataIntelo value is the published forecast, not an interpolation.",
)

# 3. Adoption drivers
add_table(
    "drivers",
    "Table 3. Adoption drivers, the mechanism by which they act, and the evidence available.",
    ["Driver", "Mechanism", "Evidence and source", "Confidence"],
    [
        ["Consumer wellness demand for sleep, focus and stress relief", "Positions neural sensing as a lifestyle metric, not a diagnostic", "FDA general-wellness categories include relaxation, mental acuity and sleep management [16]; consumer messaging by manufacturers [26][27]", "Medium"],
        ["Wearable convergence and comfortable form factors", "Reduces the friction that limited earlier EEG hardware", "Dry-electrode and ear-EEG designs; Emotiv MN8 earbuds at US$399 [27]; Muse dry EEG channels [26]", "Medium"],
        ["On-device machine learning", "Makes real-time feedback possible without raw-data uploads, a precondition for consumer trust", "Consumer-grade systems increasingly rely on small electrode sets and compact processing [19]", "Medium"],
        ["Neurofeedback and cognitive-training markets", "Creates a repeat-use and subscription rationale", "Meta-analysis finds modest distress effects but no cognitive or mindfulness benefit [17]; manufacturers sell training programmes [26]", "Low for efficacy; medium for demand"],
        ["Clinical and assistive need", "Provides a justified use case that anchors credibility and reimbursement", "Portable EEG neurofeedback shows a short-term ADHD advantage in a 10-trial meta-analysis, with small samples [18]; assistive BCI is a distinct accessibility use case [8]", "Medium"],
        ["Venture and public R&D funding", "Compresses hardware and software costs over time", "BCI-specific deals rose from 3 (2024) to 15 (2025) to 48 (2026 YTD) [8]; neurotech deal count rose from 48 to 64 [8]", "High"],
        ["Regulatory clarification", "Creates expectations (consent, sensitive-data rules) that can raise compliance cost but also legitimacy", "Colorado HB24-1058 [12]; UNESCO Recommendation [11]; EU AI Act [15]", "High"],
        ["Media and celebrity attention", "Drives awareness more than purchase; amplifies both hope and fear", "Public-perception analysis finds anticipation, trust and fear as dominant emotions [21]", "Medium"],
    ],
    [1.25, 1.35, 2.35, 1.0],
    note="Confidence is the author's assessment of the strength and directness of the evidence, not a statistical measure. 'Low for efficacy' means the demand signal is real while the claimed benefit is not established.",
)

# 4. User groups
add_table(
    "users",
    "Table 4. User groups, primary use cases and the data sensitivity that each group brings.",
    ["User group", "Primary use", "Representative products or segments", "Status", "Data sensitivity"],
    [
        ["Healthy consumers seeking sleep, relaxation or focus", "Everyday wellness tracking, neurofeedback training, meditation", "Muse S Athena (EEG + fNIRS, US$474.99 device only) [26]; Emotiv MN8 (US$399) and Insight (US$499) [27]", "Commercial; no disease claims; generally outside device regulation if claims stay general [16]", "High: neural activity, sleep and cognitive-state inferences"],
        ["Families and parents", "Children's attention, sleep and 'brain training'", "Consumer headbands and gamified training platforms; no paediatric-specific validation cited", "Commercial; weaker evidence base", "Very high: data from known children is a separate sensitive category in several regimes"],
        ["Students and exam candidates", "Focus monitoring, performance optimisation", "Consumer and education pilots; EEG headsets sold to education [27]", "Commercial/pilot; efficacy evidence mixed", "High, plus age and consent complexity"],
        ["Employees and athletes", "Focus, fatigue and recovery monitoring; performance coaching", "Workplace wellness pilots; sports use cases; no verified consumer-wide deployment cited", "Pilot/commercial, often B2B2C", "High: proximity to employment and consent power asymmetry"],
        ["People with neurological or motor conditions", "Rehabilitation, communication, attention management", "Portable EEG neurofeedback for ADHD meta-analysis [18]; assistive communication devices [8]", "Clinical or clinical-trial; some products cleared for specific indications", "Very high: health data plus inferred diagnosis or impairment"],
        ["Researchers and developers", "Method development, benchmarking, application building", "OpenBCI and developer headsets; research-use devices [8]", "Research/commercial; protocols vary widely", "High: data often shared with third parties"],
    ],
    [1.15, 1.25, 1.75, 1.35, 1.55],
    note="Product examples are illustrative, not a market share estimate. The list is not exhaustive and product availability changes.",
)

# 5. Clinical/commercial status
add_table(
    "status",
    "Table 5. Commercial and clinical status separates consumer wellness from regulated clinical use.",
    ["Segment", "Examples", "Regulatory and evidence status", "Commercial evidence", "Key gap"],
    [
        ["Consumer wellness EEG/fNIRS", "Muse, Emotiv, Neurable, OpenBCI, BrainCo, NeuroSky, NextSense, Cognixion [8][26][27]", "General-wellness products may fall outside device regulation when they avoid disease claims [16]; manufacturers do not all claim medical clearance [8]", "Product pricing and large user claims (Muse: 500,000+ users; 200+ third-party studies) [26]; funding rounds [8]", "Independent, repeatable outcome evidence for everyday wellness claims"],
        ["Clinical EEG neurofeedback", "Portable EEG neurofeedback for ADHD and other conditions [18]", "Meta-analysis of 10 RCTs; short-term symptom benefit, small samples, heterogeneous devices [18]", "Not a mass-market consumer revenue line; clinical procurement", "Standardisation, blinding, durability of effect"],
        ["Assistive BCI", "Non-invasive communication and control for ALS, cerebral palsy and similar conditions [8]", "Often medical-device regulated; assistive purpose", "Pre-commercial to early commercial", "Cost, training, caregiver burden, reimbursement"],
        ["Invasive / partially invasive BCI", "Neuralink, Synchron, Paradromics, Precision Neuroscience, Blackrock [8]", "Investigational; clinical trials; not equivalent to marketing approval", "Large private raises (e.g. Neuralink US$650m in 2025) [8]", "Not the subject of this consumer report; included only to show the regulatory boundary"],
        ["Wellness software and subscriptions", "Training programmes, AI coaches, sleep optimisation add-ons [26]", "Generally software/wellness; weaker device oversight", "Recurring revenue implied by device-plus-subscription models [26]", "Outcome measurement, churn, data-use terms"],
    ],
    [1.1, 1.45, 1.65, 1.5, 1.35],
    note="Regulatory status is described at a high level and changes by jurisdiction and claim. It is not a legal opinion.",
)

# 6. Risk register
add_table(
    "risks",
    "Table 6. Ethical and security risk register. Likelihood and impact are author-assigned on a 1-5 scale.",
    ["ID", "Risk", "Affected right or interest", "L", "I", "Score", "Mitigation", "Evidence anchor"],
    [
        ["R1", "Consent fatigue or consent that is technically present but not meaningfully informed", "Autonomy; cognitive liberty", "4", "4", "16", "Just-in-time, purpose-specific consent; plain-language summaries; easy withdrawal; no dark patterns", "[9][11][20]"],
        ["R2", "Secondary use of neural data for model training, advertising or product analytics without meaningful notice", "Privacy; data sovereignty", "3", "5", "15", "Purpose limitation; opt-in for secondary use; separate contractual consent; data-use disclosures", "[9][12][21]"],
        ["R3", "Inference of emotion, cognition or intent beyond what the user understands or requested", "Mental privacy; dignity", "4", "4", "16", "Infer only with validated purpose; disclose inferential outputs; human review for consequential decisions", "[9][15][21]"],
        ["R4", "Data breach, re-identification or linkage with other datasets", "Privacy; security", "3", "5", "15", "Encryption; minimisation; on-device processing; retention limits; breach notification", "[9][12]"],
        ["R5", "Overstated efficacy or wellness claims that outrun the evidence", "Non-maleficence; informed choice", "4", "3", "12", "Evidence-graded claims; clinical-review labelling; no diagnostic language; post-market claim monitoring", "[16][17][19]"],
        ["R6", "Workplace or educational use that pressures employees or students to disclose neural state", "Autonomy; dignity; privacy", "3", "5", "15", "Prohibit emotion inference in workplaces/education (EU AI Act model); voluntary use; works-council consultation", "[15]"],
        ["R7", "Decoder bias across skin tone, age, sex, language and neurophysiology", "Equity; non-discrimination", "3", "4", "12", "Diverse validation sets; performance reporting by subgroup; refusal to deploy where error is unacceptable", "[9][19]"],
        ["R8", "Minors' data and developmental neuroplasticity concerns", "Best interests of the child; privacy", "3", "5", "15", "Age assurance; parental consent plus child assent; default-off; no advertising to children", "[11][12]"],
        ["R9", "Adversarial manipulation of on-device models or sensor signals", "Security; safety", "3", "4", "12", "Model integrity checks; anomaly detection; secure update; user-visible warnings", "[9][19]"],
        ["R10", "Price and design exclude lower-income users, widening a cognitive-health gap", "Justice; equitable access", "4", "3", "12", "Tiered pricing; public-interest licensing; interoperable open standards; subsidy schemes", "[11][20]"],
        ["R11", "Dependency, self-monitoring burden or ironic effects of continuous tracking", "Well-being; autonomy", "4", "2", "8", "Optional tracking; clear stopping guidance; clinical signposting; no gamified compulsion", "[17][19]"],
        ["R12", "Regulatory fragmentation and no global minimum for neural data", "Rights protection; cross-border trade", "4", "3", "12", "Adopt a common baseline; mutual recognition; procurement leverage; standards participation", "[11][13][24]"],
    ],
    [0.4, 1.55, 1.05, 0.3, 0.3, 0.42, 1.95, 1.03],
    note="Score = likelihood x impact. The heat map in Figure 4 uses the same coordinates. Scores are structured judgments for prioritisation, not predictions.",
)

# 7. Equity
add_table(
    "equity",
    "Table 7. Equity and access factors, the consumer risk, and a mitigation that goes beyond subsidising hardware.",
    ["Factor", "Consumer risk", "Mitigation", "Evidence anchor"],
    [
        ["Upfront device cost", "Only higher-income households can trial the category", "Tiered entry models; refurbished or shared devices; public library and clinic pilots", "[11][20]"],
        ["Digital and data literacy", "Consents and dashboards are inaccessible; users over-trust or mistrust", "Plain-language flows; community onboarding; accessibility testing; local-language support", "[9][20]"],
        ["Decoder performance across bodies and languages", "Weaker accuracy for some users creates false reassurance or exclusion", "Subgroup validation; published error rates; clear limitations", "[9][19]"],
        ["Work and school power asymmetry", "Employees or students cannot refuse without social cost", "Voluntary-only rules; prohibition on consequential use; independent monitoring", "[15]"],
        ["Geographic and regulatory asymmetry", "Users in weaker-data-protection jurisdictions face lower protection", "Minimum global baseline; procurement standards; no jurisdiction shopping", "[11][24]"],
        ["Assistive-technology exclusion", "Accessibility benefits are captured by well-resourced users first", "Accessibility-first design; interoperability; public procurement", "[8][11]"],
        ["Data colonialism and cross-border transfer", "Neural data is processed or stored in jurisdictions with weaker protections", "Local processing options; transfer impact assessments; data-residency choices", "[9][12]"],
    ],
    [1.35, 1.7, 2.0, 1.0],
    note="The table distinguishes access to the device from access to benefit. A cheaper device that produces unusable or biased output does not close the gap.",
)

# 8. Governance actions
add_table(
    "gov",
    "Table 8. Governance actions, the design requirement they imply, and the priority for a market entrant.",
    ["Action", "Design or operating requirement", "Priority", "Evidence link"],
    [
        ["Adopt a neural-data charter", "Purpose limitation, data-minimisation, retention limits, no sale, no secondary use without opt-in", "Critical", "[9][11][12]"],
        ["Redesign consent", "Granular, revocable, just-in-time, plain-language; separate toggles for product improvement, research and third-party sharing", "Critical", "[11][20][21]"],
        ["Minimise inference", "Do not infer emotion, intent or diagnosis unless there is a validated, disclosed purpose", "High", "[9][15][21]"],
        ["Validate before claiming", "Independent studies; subgroup performance; pre-registered endpoints; plain-language evidence summary", "High", "[17][18][19]"],
        ["Protect by architecture", "On-device processing; encryption; local storage options; short retention; deletion and portability", "High", "[9][12]"],
        ["Govern workplace and education use", "Voluntary-only; no emotion inference; consultation with workers/students; no consequential decisions", "High", "[15]"],
        ["Audit and disclose", "Independent privacy and security audit; algorithmic impact assessment; annual transparency report", "Medium-high", "[11][19]"],
        ["Plan for incidents", "Breach response specific to neural data; notification; user remediation; regulator engagement", "Medium-high", "[9][12]"],
        ["Support equitable access", "Tiered pricing, public-interest pilots, accessibility standards, open interfaces", "Medium", "[8][11]"],
        ["Engage standards and policy", "Contribute to standards; participate in rule-making; avoid regulatory arbitrage", "Medium", "[11][24]"],
    ],
    [1.35, 3.0, 0.85, 1.0],
    note="Priority is the author's recommendation for a commercial entrant, not a legal requirement.",
)

# 9. Scenarios
add_table(
    "scen",
    "Table 9. Illustrative 2027 scenarios. Values are author estimates built from published ranges, not forecasts.",
    ["Scenario", "Core assumption", "2027 consumer headband value (author estimate)", "Adoption signal", "Confidence"],
    [
        ["Base", "Efficacy evidence improves slowly; cost falls modestly; consent rules tighten", "US$650m-US$800m", "Growth in wellness, steady clinical use; privacy becomes a purchase criterion", "Medium"],
        ["Upside", "Independent trials show durable benefit for a defined use; reimbursement or procurement follows", "US$900m-US$1.1bn", "Mainstream retail distribution; employer/insurer pilots", "Low-medium"],
        ["Downside", "A high-profile breach or a failed efficacy trial triggers caution; claims are restricted", "US$450m-US$600m", "Consolidation; shift to clinical and assistive segments", "Low"],
    ],
    [0.8, 2.15, 1.75, 1.75, 0.85],
    note="The 2025 published base is US$230.8m (Fact.MR) or US$400.0m (DataIntelo); the scenario range is deliberately wider than either because scope and adoption are uncertain. "
         "The estimate is a scenario construction, not a market forecast.",
)


def parse_table(key):
    t = TABLES[key]
    header = t["header"]
    rows = t["rows"]
    widths = t["widths"]
    tot = float(sum(widths))
    k = 5.45 / tot
    widths = [w * k for w in widths]
    hdr = [Paragraph(h, S["thead"] if i == 0 else S["theadc"]) for i, h in enumerate(header)]
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            sty = S["tcell"] if i in (0, len(r) - 1) else S["tcellc"]
            if i == 0:
                sty = S["tcell"]
            cells.append(Paragraph(str(c), sty))
        body.append(cells)
    tb = Table([hdr] + body, colWidths=[w * mm for w in widths], repeatRows=1, hAlign="CENTER")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
        ("GRID", (0, 0), (-1, -1), 0.25, RULE),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, NAVY),
    ]
    for i in range(1, len(body) + 1):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    tb.setStyle(TableStyle(cmds))
    out = [Paragraph(t["caption"], S["caption"]), tb]
    if t["note"]:
        out.append(Paragraph(f"<b>Note.</b> {t['note']}", S["caption"]))
    return out


def build():
    story = [NextPageTemplate("main"), PageBreak()]
    toc = TableOfContents()
    toc.levelStyles = [S["toc0"], S["toc1"]]
    story += [Paragraph("Contents", S["h2"]), Spacer(1, 4), toc, Spacer(1, 8)]
    story += parse_table("doc_control") if "doc_control" in TABLES else []

    for fn in CONTENT_FILES:
        path = os.path.join(BASE, fn)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for raw in fh:
                line = raw.rstrip("\n")
                if not line.strip():
                    continue
                if line.startswith("@H1 "):
                    story.append(Paragraph(line[4:], S["h1"]))
                    story.append(HRule(width=100 * mm))
                    story.append(Spacer(1, 4))
                elif line.startswith("@H2 "):
                    story.append(Paragraph(line[4:], S["h2"]))
                elif line.startswith("@H3 "):
                    story.append(Paragraph(line[4:], S["h3"]))
                elif line.startswith("@P "):
                    story.append(Paragraph(line[3:], S["body"]))
                elif line.startswith("@B "):
                    story.append(Paragraph(f"<bullet>&bull;</bullet>{line[3:]}", S["bullet"]))
                elif line.startswith("@Q "):
                    story.append(Band(line[3:], width=170 * mm, bg=LIGHT, bar=NAVY, style="body", pad=7))
                    story.append(Spacer(1, 4))
                elif line.startswith("@T "):
                    story += parse_table(line[3:])
                    story.append(Spacer(1, 4))
                elif line.startswith("@F "):
                    key, caption = line[3:].split("|", 1)
                    img = Image(os.path.join(FIGDIR, key + ".png"), width=172 * mm)
                    img.hAlign = "CENTER"
                    story += [img, Spacer(1, 2), Paragraph(caption, S["caption"]), Spacer(1, 6)]
                elif line.startswith("@N "):
                    story.append(Paragraph(line[3:], S["source"]))
                elif line.startswith("@PB"):
                    story.append(PageBreak())
                elif line.startswith("@CALLOUT "):
                    story.append(Band(line[9:], width=170 * mm, bg=PALE_AMBER, bar=AMBER, style="body", pad=7))
                    story.append(Spacer(1, 5))
                else:
                    story.append(Paragraph(line, S["body"]))

    doc = Doc(OUT)
    doc.multiBuild(story)


if __name__ == "__main__":
    build()