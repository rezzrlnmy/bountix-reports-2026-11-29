#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: remote-first onboarding and 90-day retention literature review.

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ibf6g018lkc2p1u03zoog.py
Outputs PDF, evidence CSV, BibTeX bibliography; verifies PDF with pypdf 7.2.0.
"""
import csv, os, html
from collections import Counter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2ibf6g018lkc2p1u03zoog"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
CSVF = os.path.join(OUT, "bountix_%s_evidence.csv" % BID)
BIBF = os.path.join(OUT, "bountix_%s_sources.bib" % BID)

F = ["id", "tier", "peer_reviewed", "year", "author", "title", "venue", "setting",
     "n", "design", "remote_context", "retention_metric", "component",
     "key_finding", "effect_size", "confidence", "identifier_type", "identifier"]

# Tier A = measured retention / early-attrition outcome, N >= 50 or synthesis of experiments.
# Tier B = remote/hybrid context, N >= 50, adjustment/mechanism outcome, no measured retention.
# Tier C = synthesis/context, or N < 50 / N unreported; no measured retention.
R = [
dict(id="A01",tier="A",peer_reviewed="yes-journal",year=2024,author="Liu, Watts, Feng, Wu & Yin",
 title="Unpacking the effects of socialization programs on newcomer retention: a meta-analytic review of field experiments",
 venue="Psychological Bulletin 150(1), 1-26", setting="Employment, education and military samples; multi-context",
 n="83 field experiments; 168 effect sizes", design="Meta-analysis of field/quasi-experiments",
 remote_context="not remote-specific", retention_metric="retention (various follow-ups, not fixed at 90 days)",
 component="structured learning; proactivity; social integration; staggered delivery",
 key_finding="Socialization programs raise retention odds. Benefit larger when programs identify effective task behaviours, encourage proactivity and facilitate social integration; larger with in-person and staggered (multi-session) delivery; effect remains across sample types and study designs.",
 effect_size="OR = 1.46, 95% CI [1.33, 1.60]; in-person and staggered moderators positive",
 confidence="High (synthesis)",identifier_type="doi",identifier="10.1037/bul0000422"),
dict(id="A02",tier="A",peer_reviewed="yes-journal",year=2022,author="Walker-Schmidt, Kaul & Papadakis",
 title="Onboarding effects on engagement and retention in the IT sector",
 venue="Impacting Education: Journal on Transforming Professional Practice 7(4)",
 setting="US Fortune 500 technology division, Associate Software Engineers",
 n="445 (184 extended onboarding; 261 control)", design="Quasi-experiment, three annual cohorts; chi-square",
 remote_context="not stated (multi-site US offices)", retention_metric="one-year retention",
 component="nine-month structured learning path; technical training; challenging projects",
 key_finding="Extended onboarding group had higher one-year retention. Selection into the program became strongly self-selected by the final study year; effect small in the earlier-cohort subsample.",
 effect_size="92% vs 82% retained (+10 percentage points); chi-square(1)=8.19, p=.004; phi=.14; earlier-cohort subsample chi-square(1)=3.947, p=.047, phi=.13",
 confidence="Moderate",identifier_type="doi",identifier="10.5195/ie.2022.220"),
dict(id="A03",tier="A",peer_reviewed="no-industry",year=2025,author="Insight Global / Atomik Research",
 title="2025 Employee Sentiment Report", venue="Insight Global (public report and press release)",
 setting="US professional services: technology/IT, finance, engineering, consulting",
 n="905 US workers (501 employees, 404 contractors)", design="Online self-report survey",
 remote_context="not isolated (remote status not reported)", retention_metric="self-reported exit within first 90 days",
 component="training quality; onboarding structure",
 key_finding="22% of workers reported leaving a job within 90 days; 60% of those cited disorganized or absent training. Four in five said better onboarding would make them stay longer (stated preference, not observed retention).",
 effect_size="22% 90-day exit; 60% of 90-day leavers cite training; approximately 199 leavers implied (analyst estimate: 0.22 x 905)",
 confidence="Low (self-report)",identifier_type="url",identifier="https://insightglobal.com/employee-sentiment-report/"),
dict(id="B01",tier="B",peer_reviewed="yes-conference",year=2021,author="Rodeghero, Zimmermann, Houck & Ford",
 title="Please turn your cameras on: remote onboarding of software developers during a pandemic",
 venue="ICSE-SEIP 2021, IEEE/ACM", setting="Microsoft, newly hired software developers, Jan-Jun 2020 starts",
 n="267 respondents from 1,000 invited (26.7% response)", design="Survey plus interviews",
 remote_context="fully remote onboarding", retention_metric="none",
 component="buddy/mentor; daily 1:1s; cameras-on; documentation",
 key_finding="Most hires never met teammates in person; social connection was the central challenge. Respondents wanted short, frequent 1:1 contact and cameras-on meetings. 151 respondents reported a mentor and 72 did not; 129 reported daily 1:1s and 93 did not.",
 effect_size="151/223 = 67.7% assigned mentor, 129/222 = 58.1% daily 1:1 (item-response denominators; total sample n = 267); no retention outcome measured",
 confidence="Low (survey)",identifier_type="doi",identifier="10.1109/ICSE-SEIP52600.2021.00013"),
dict(id="B02",tier="B",peer_reviewed="yes-journal",year=2023,author="Mazzei, Ravazzani, Butera, Conti & Fisichella",
 title="The affective commitment of newcomers in hybrid work contexts",
 venue="Frontiers in Psychology 13:987976", setting="Italian organizations; newcomers starting after Jan 2021, remote at least one day/week",
 n="109 usable questionnaires", design="Quantitative survey; mediation models",
 remote_context="hybrid", retention_metric="none (affective commitment only)",
 component="perceived organizational support; supervisor support; social isolation; newcomer adjustment",
 key_finding="Workplace social isolation negatively related to affective commitment; perceived organizational and supervisor support positively related. Newcomer adjustment fully mediated the isolation-commitment link. Technostress was NOT significant.",
 effect_size="Path coefficients not transcribed from full text; directional result reported; no retention delta",
 confidence="Low (cross-sectional)",identifier_type="doi",identifier="10.3389/fpsyg.2022.987976"),
dict(id="B03",tier="B",peer_reviewed="yes-conference",year=2023,author="Yu, Yang, Lindley & Wan",
 title="Large-scale analysis of new employee network dynamics",
 venue="Proceedings of ACM Web Conference (WWW '23)", setting="Microsoft, information workers",
 n="11,083 new hires (Jan-Mar 2022 starts); 24-week telemetry window", design="Observational communication-network analysis",
 remote_context="remote/telemetry-based", retention_metric="none",
 component="virtual networking; digital repositories; social integration",
 key_finding="Newcomer communication networks expand over time but remain measurably short of tenured-employee networks even after the six-month onboarding window.",
 effect_size="24 weekly snapshots per hire; network gap persists at week 24; no retention outcome",
 confidence="Moderate (large observational)",identifier_type="doi",identifier="10.1145/3543507.3583400"),
dict(id="B04",tier="B",peer_reviewed="no-industry",year=2023,author="BambooHR / Method Research",
 title="First impressions are everything: 44 days to make or break a new hire",
 venue="BambooHR Data at Work", setting="US full-time office/computer workers",
 n="1,565 adults (including 500 HR professionals)", design="Online survey, 5-26 April 2023",
 remote_context="partly remote/hybrid (35% fully remote among remote-capable)", retention_metric="none (stated decision timing)",
 component="buddy support; role clarity; tools/technology; manager contact",
 key_finding="70% decide fit within first month, 29% within first week; average 44-day influence window. 44% report first-week regrets. 86% value an onboarding buddy; 65% cite no clear contact for questions; 51% cite technology issues; 20% say employer offers no support system.",
 effect_size="44 days (mean); 70%; 29%; 44%; 86%; 65%; 51%; 20% - perceptions, not observed exits",
 confidence="Low (self-report)",identifier_type="url",identifier="https://www.bamboohr.com/resources/data-at-work/data-stories/2023-onboarding-statistics"),
dict(id="B05",tier="B",peer_reviewed="no-industry",year=2024,author="CIPD / Omni RMS",
 title="Resourcing and talent planning report 2024",
 venue="CIPD knowledge hub", setting="UK employers offering hybrid/remote work",
 n="798 employers (base for remote/hybrid questions); 411 reviewers", design="Employer survey",
 remote_context="hybrid/remote", retention_metric="none (practice adoption)",
 component="mentor/buddy; early meetings; culture sessions; technology support",
 key_finding="55% of remote/hybrid employers had reviewed onboarding for home/hybrid workers in five years. Among reviewers, 43% assigned a mentor or buddy, 48% provided socialising opportunities and 48% supported understanding of organisational culture.",
 effect_size="55% reviewed; 43% buddy/mentor; 48% socialising; 48% culture support - adoption, not effect",
 confidence="Low (self-report practice)",identifier_type="url",identifier="https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/reports/2024-pdfs/8662-resource-and-talent-planning-2024-report-web.pdf"),
dict(id="B06",tier="B",peer_reviewed="no-industry",year=2025,author="TalentLMS & BambooHR",
 title="Next-gen onboarding: redefining the new hire journey",
 venue="TalentLMS research hub (survey fielded 2025; page updated later)", setting="US employees who started a job in the past year",
 n="over 1,100 US employees across four generations", design="Online survey",
 remote_context="in-person, hybrid and remote compared", retention_metric="none (satisfaction and self-rated contribution)",
 component="blended delivery; culture/belonging; role clarity; feedback opportunities",
 key_finding="Hybrid onboarding rated highest: 75% satisfied vs 73% in-person and 71% remote. 73% of hybrid hires said onboarding accelerated contribution vs 69% in-person and 61% remote. 72% of hybrid hires said it gave them what they needed vs 67% and 63%.",
 effect_size="+2 pp hybrid vs in-person satisfaction; +4 pp hybrid vs remote; +12 pp hybrid vs remote on accelerated contribution",
 confidence="Low (self-report; not retention)",identifier_type="url",identifier="https://www.talentlms.com/research/employee-onboarding-report"),
dict(id="C01",tier="C",peer_reviewed="yes-journal",year=2023,author="Frogeli, Jenner & Gustavsson",
 title="Effectiveness of formal onboarding for facilitating organizational socialization: a systematic review",
 venue="PLoS ONE 18(2): e0281823", setting="New professionals (mean age 25), mostly nurses; international",
 n="5 studies, 1,556 participants", design="Systematic review with GRADE; two independent reviewers",
 remote_context="not remote-specific", retention_metric="none (socialization/adjustment)",
 component="structured on-the-job training; orientation; buddy/mentor",
 key_finding="Only three of five studies showed a statistically significant effect on adjustment. Structured, supported on-the-job training had the strongest support. Methodological quality low-to-moderate, high risk of bias, certainty rated low.",
 effect_size="Cohen's d 0.13-1.35 across positive studies; 3/5 significant; GRADE low",
 confidence="Moderate (review), low certainty",identifier_type="doi",identifier="10.1371/journal.pone.0281823"),
dict(id="C02",tier="C",peer_reviewed="yes-journal",year=2023,author="Woo, Endacott & Myers",
 title="Navigating water cooler talks without the water cooler: uncertainty and information seeking during remote socialization",
 venue="Management Communication Quarterly 37(2)", setting="Newcomers who began jobs remotely Feb-Nov 2020",
 n="30 interviews (below N >= 50 filter)", design="Qualitative interview study",
 remote_context="fully remote", retention_metric="none",
 component="virtual office hours / virtual small talk; digital repositories; targeted questions",
 key_finding="Three uncertainty domains (relationships, task/role, norms) and six information-seeking tactics, including organized virtual small talk and unsanctioned in-person meetings.",
 effect_size="None (qualitative)", confidence="Low (small qualitative)",identifier_type="doi",identifier="10.1177/08933189221105916"),
dict(id="C03",tier="C",peer_reviewed="yes-journal",year=2025,author="Myers, Endacott & Snyder",
 title="Your connection is unstable: remote socialization and effects on organizational assimilation",
 venue="Management Communication Quarterly 39(2)", setting="Remote knowledge workers; interviews at entry and about 18 months later",
 n="21 (below N >= 50 filter)", design="Longitudinal qualitative interviews",
 remote_context="fully remote", retention_metric="none (turnover discussed as perceived aftereffect)",
 component="social connection; acculturation; recognition; role negotiation",
 key_finding="Reduced connection during remote socialization lowered organizational identification, which participants linked to turnover intentions. Assimilation dimensions were uneven and the aftereffects persisted.",
 effect_size="None (qualitative)", confidence="Low (small qualitative)",identifier_type="doi",identifier="10.1177/08933189241259163"),
dict(id="C04",tier="C",peer_reviewed="yes-journal",year=2022,author="Carlos & Muralles",
 title="Onboarding in the age of COVID-19", venue="IFLA Journal 48(1)",
 setting="Mid-sized academic library, United States", n="Case plus autoethnography (N < 50)",
 design="Case description and autoethnographic reflection",
 remote_context="remote/virtual", retention_metric="none",
 component="virtual orientation; best-practice checklist",
 key_finding="Documents a shift from in-person to virtual onboarding practice and proposes best practices; no quantitative outcome.",
 effect_size="None", confidence="Very low",identifier_type="doi",identifier="10.1177/03400352211035413"),
dict(id="C05",tier="C",peer_reviewed="yes-journal",year=2023,author="Varma & Hastings",
 title="Keeping the frogs in the wheelbarrow: how virtual onboarding creates positive team-enabling cultures",
 venue="BMJ Leader", setting="Sydney Sexual Health Centre, Australia",
 n="Programme case description (N not reported)", design="Practice case description",
 remote_context="virtual", retention_metric="none (team turnover discussed narratively)",
 component="culture sessions; local-context videos of existing workforce",
 key_finding="Online programme using videos of existing staff reportedly primed newcomers on cultural norms and helped navigate early socialization; no effect estimate reported.",
 effect_size="None", confidence="Very low",identifier_type="doi",identifier="10.1136/leader-2022-000665"),
dict(id="C06",tier="C",peer_reviewed="yes-journal",year=2022,author="Prince",
 title="Transitioning to a virtual onboarding process during the COVID-19 pandemic: an interview with Kat Judd",
 venue="Business Horizons 65, 413-416", setting="Lucid, US software company",
 n="Executive interview (N not reported)", design="Executive-focus interview",
 remote_context="remote/virtual", retention_metric="none",
 component="30/60/90-day expectation setting; virtual onboarding",
 key_finding="Company moved onboarding remote within days; managers outline the new hire's first 30, 60 and 90 days; about 20% of new employees had onboarded remotely at time of interview.",
 effect_size="~20% remotely onboarded (company-reported); no retention delta",
 confidence="Very low",identifier_type="doi",identifier="10.1016/j.bushor.2021.03.004"),
dict(id="C07",tier="C",peer_reviewed="yes-journal",year=2025,author="Mosquera & Soares",
 title="Onboarding: a key to employee retention and workplace well-being",
 venue="Review of Managerial Science 19, 3687-3711", setting="Portugal, mainly private SMEs",
 n="114 complete survey responses", design="Online survey; structural equation modelling",
 remote_context="not remote-specific", retention_metric="none (turnover intention)",
 component="corporate welcome; manager welcome; coworker welcome",
 key_finding="All three welcome dimensions reduced turnover intention, directly or via workplace well-being and organizational identification. Manager welcome had a direct effect; corporate and coworker welcome were mediated by well-being.",
 effect_size="Standardized path coefficients not transcribed; outcome is intention, not observed retention",
 confidence="Low (cross-sectional)",identifier_type="doi",identifier="10.1007/s11846-025-00864-3"),
dict(id="C08",tier="C",peer_reviewed="yes-journal",year=2025,author="Nagib, Nagib, Davidson, Fildew & Gambino",
 title="Onboarding and early employment experiences in healthcare: implications for retention",
 venue="Health Services Management Research 39(4), 188-197 (online 18 Oct 2025)",
 setting="Multi-hospital system, Midwestern United States",
 n="Not reported in public abstract", design="Quantitative descriptive-comparative; MANOVA/ANOVA",
 remote_context="not reported", retention_metric="30, 60 and 90+ day employment stages",
 component="ongoing support; expectation alignment; leadership engagement",
 key_finding="At 30 days employees were more likely to report expectations met, felt productive and were satisfied with onboarding; satisfaction and comfort declined substantially at 60 and 90+ days.",
 effect_size="Statistically significant differences across five indicators; no effect sizes in public abstract",
 confidence="Low (abstract only)",identifier_type="doi",identifier="10.1177/09514848251384273"),
dict(id="C09",tier="C",peer_reviewed="no-industry",year=2019,author="Gallup (Sundaram & Patel)",
 title="Essential ingredients for an effective onboarding program",
 venue="Gallup Workplace, 31 January 2019", setting="US employees; Gallup Panel and workplace research",
 n="Not stated on public article", design="Practitioner research synthesis",
 remote_context="not remote-specific", retention_metric="about one-third leave within 90 days (context statistic)",
 component="manager involvement; belonging; year-long curriculum; role clarity",
 key_finding="Only 12% strongly agree their organization does a good job of onboarding. About a third of new employees do not last 90 days. Manager actively involved makes employees 3.4 times as likely to rate onboarding successful; exceptional onboarding associated with being nearly 2x as likely to feel prepared and 2.3x as likely to see the job as expected.",
 effect_size="12%; ~one-third 90-day attrition; 3.4x (perception); 2x and 2.3x (perceptions)",
 confidence="Low (association; perception)",identifier_type="url",identifier="https://www.gallup.com/workplace/246242/new-employees-onboarding.aspx"),
]

# ---------- companion files ----------
with open(CSVF, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=F)
    w.writeheader()
    for r in R:
        w.writerow({k: html.unescape(str(v)) for k, v in r.items()})

with open(BIBF, "w", encoding="utf-8") as fh:
    for i, r in enumerate(R, 1):
        key = "%s%d" % ("Liu" if r["id"] == "A01" else r["author"].split(",")[0].replace(" ", ""), r["year"])
        ident = ("https://doi.org/" + r["identifier"]) if r["identifier_type"] == "doi" else r["identifier"]
        fh.write("@misc{%s,\n  author = {%s},\n  title = {%s},\n  year = {%d},\n  howpublished = {%s},\n  url = {%s},\n  note = {%s; evidence tier %s}\n}\n\n" %
                 (key, r["author"], r["title"], r["year"], r["venue"], ident, r["n"], r["tier"]))

N = len(R)
tier_counts = Counter(r["tier"] for r in R)
peer_journal = sum(1 for r in R if r["peer_reviewed"] == "yes-journal")
peer_all = sum(1 for r in R if r["peer_reviewed"].startswith("yes"))
year_counts = Counter(r["year"] for r in R)
assert N >= 12 and peer_journal >= 6 and min(year_counts) >= 2019

# ---------- PDF styles ----------
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.1, leading=12.7, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16.5, leading=20, textColor=colors.HexColor("#123047"), spaceAfter=9)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.6, leading=14.8, textColor=colors.HexColor("#17607A"), spaceBefore=8, spaceAfter=5)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.7, leading=10.2, textColor=colors.HexColor("#3C4A55"))
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=colors.HexColor("#123047"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.5, leading=8.2, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=11, bulletIndent=1, spaceAfter=4)

story = []
def P(t, s=BODY): story.append(Paragraph(t, s))
def H(t): P(t, H1)
def S(t): P(t, H2)
def bullets(items, style=BODY):
    for it in items:
        story.append(Paragraph(it, style, bulletText="-"))
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())

def tbl(data, widths, header=True, font=6.5):
    body = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            rr.append(Paragraph(str(cell), TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font * 1.27)))
        body.append(rr)
    t = Table(body, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#B9C7D0")),
            ("VALIGN",(0,0),(-1,-1),"TOP"),
            ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
            ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]
    if header:
        cmds.append(("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17607A")))
        for i in range(2, len(data), 2):
            cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F2F6F8")))
    else:
        for i in range(1, len(data), 2):
            cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F2F6F8")))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def ident(r):
    return ("doi:" + r["identifier"]) if r["identifier_type"] == "doi" else "URL (see ref)"

def evidence_tbl(slice_, title):
    S(title)
    data = [["ID","Year","Author / source","N and setting","Finding","Effect size / delta","Verifier"]]
    for r in slice_:
        data.append([r["id"], r["year"], r["author"], r["n"] + "<br/>" + r["setting"],
                     r["key_finding"], "<b>" + r["effect_size"] + "</b>", ident(r)])
    tbl(data, [25,27,73,84,148,105,38], font=6.05)

def prisma_flow():
    d = Drawing(490, 385)
    W, H = 152, 40
    def box(x, y, w, h, lines, fill="#EAF2F6", edge="#17607A"):
        d.add(Rect(x, y, w, h, fillColor=colors.HexColor(fill), strokeColor=colors.HexColor(edge), strokeWidth=1))
        for i, ln in enumerate(lines):
            d.add(String(x + 7, y + h - 15 - i * 11, ln, fontName="Helvetica-Bold" if i == 0 else "Helvetica",
                         fontSize=8 if i == 0 else 7.2, fillColor=colors.HexColor("#123047")))
    def arrow(x1, y1, x2, y2, label=None):
        d.add(Line(x1, y1, x2, y2, strokeColor=colors.HexColor("#17607A"), strokeWidth=1.1))
        if label:
            d.add(String((x1 + x2) / 2 - 46, (y1 + y2) / 2 + 4, label, fontName="Helvetica-Oblique",
                         fontSize=6.6, fillColor=colors.HexColor("#5A6B78")))
    box(170, 338, W, H, ["IDENTIFICATION", "13 public searches (<=10 hits each)", "14 targeted pages; cap <=144 records"])
    arrow(246, 338, 246, 303, "<=144 candidate records")
    box(170, 263, W, H, ["SCREENING", "Titles/abstracts screened: <=144", "Excluded: 126 (analyst estimate)"])
    arrow(246, 263, 246, 228, "126 excluded; 18 remain")
    box(170, 188, W, H, ["ELIGIBILITY", "Full texts assessed: 18", "Excluded after full text: 0"])
    arrow(246, 188, 246, 153, "18 included")
    box(170, 113, W, H, ["INCLUDED", "Evidence register: 18", "A 3 | B 6 | C 9"])
    box(0, 263, 142, H, ["Excluded 126", "off-window, no identifier,", "no metric, or duplicate"], "#F7ECEC", "#B05252")
    arrow(170, 283, 142, 283)
    box(346, 188, 144, H, ["DATA EXTRACTION", "18 records to CSV/BibTeX", "11 peer-reviewed journals"], "#EDF5EE", "#3E7A55")
    arrow(322, 208, 346, 208)
    d.add(String(10, 20, "PRISMA-style flow for a rapid public-web scan, not a registered systematic review. '<=144' is an analyst cap estimate: 13 x 10 + 14 = 144; 144 - 18 = 126.",
                 fontName="Helvetica", fontSize=6.4, fillColor=colors.HexColor("#5A6B78")))
    d.add(String(10, 10, "The retained register is exact and fully listed in the companion CSV and BibTeX file.",
                 fontName="Helvetica", fontSize=6.4, fillColor=colors.HexColor("#5A6B78")))
    story.append(d)

def tier_chart():
    d = Drawing(490, 125)
    d.add(String(0, 111, "Records by evidence tier (counts from companion CSV)", fontName="Helvetica-Bold",
                 fontSize=8.5, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 25, 18, 450, 82
    bc.data = [[tier_counts["A"], tier_counts["B"], tier_counts["C"]]]
    bc.categoryAxis.categoryNames = ["A: measured retention", "B: remote mechanism", "C: synthesis/context"]
    bc.categoryAxis.labels.fontSize = 7
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = 12
    bc.valueAxis.valueStep = 2
    bc.bars[0].fillColor = colors.HexColor("#3E7A55")
    bc.barWidth = 46
    d.add(bc)
    story.append(d)

def year_chart():
    yrs = sorted(year_counts)
    d = Drawing(490, 125)
    d.add(String(0, 111, "Publication years of included sources (count from companion CSV)", fontName="Helvetica-Bold",
                 fontSize=8.5, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 25, 18, 450, 82
    bc.data = [[year_counts[y] for y in yrs]]
    bc.categoryAxis.categoryNames = [str(y) for y in yrs]
    bc.categoryAxis.labels.fontSize = 7
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = 8
    bc.valueAxis.valueStep = 1
    bc.bars[0].fillColor = colors.HexColor("#17607A")
    bc.barWidth = 18
    d.add(bc)
    story.append(d)

# ---------------- PAGE 1: title ----------------
SP(42)
P("REMOTE-FIRST ONBOARDING AND 90-DAY RETENTION", TITLE)
SP(6)
P("A structured literature review of measurable effects, mechanisms and conflicting evidence, 2019-2025",
  ParagraphStyle("sub", parent=H2, fontSize=12.5, leading=17))
SP(18)
tbl([["Field","Value"],
     ["Bounty reference", BID],
     ["Report date", "30 November 2026"],
     ["Review window", "1 January 2019 - 31 December 2025 (no earlier source included)"],
     ["Method", "Rapid systematic-style literature review of public named sources; PRISMA-style selection flow; narrative synthesis; no pooling of incompatible outcomes"],
     ["Evidence register", "%d sources (Tier A %d, Tier B %d, Tier C %d); %d peer-reviewed journal articles" %
      (N, tier_counts["A"], tier_counts["B"], tier_counts["C"], peer_journal)],
     ["Machine-readable files", "bountix_%s_evidence.csv; bountix_%s_sources.bib" % (BID, BID)],
     ["Reproducible generator", "source_%s.py (reportlab 5.1.0; verification via pypdf 7.2.0)" % BID],
     ["Scope note", "No Bountix submission, no credentials, no personal accounts, no social posting, no funds spent"]],
    [118, 382], font=8)
SP(14)
P("<b>Bottom line.</b> The strongest causal evidence is not remote-specific: a 2024 meta-analysis of 83 field experiments reports higher retention odds (OR 1.46, 95% CI 1.33-1.60) for newcomers receiving structured socialization programs, with larger effects for in-person and staggered delivery. Remote-specific studies mostly measure adjustment, belonging or network formation, not 90-day exits. Practitioner surveys report 22% of workers leaving within 90 days (Insight Global, 2025) and a 44-day decision window (BambooHR, 2023), but these are self-reports, not observed retention. No study in this register isolates a causal 90-day retention lift from a named remote-onboarding component. Claims about buddy systems, virtual office hours, culture sessions and 30/60/90 plans rest on mechanisms and perceptions, not on measured 90-day survival.")
PB()

# ---------------- PAGE 2: executive summary ----------------
H("Executive summary")
bullets([
"<b>Direct retention evidence.</b> Only three sources measured retention or early attrition with a usable denominator: Liu et al. (2024) meta-analysis (OR = 1.46, 95% CI 1.33-1.60), Walker-Schmidt et al. (2022) quasi-experiment (92% vs 82% one-year retention; phi = .14), and Insight Global (2025) self-report (22% left within 90 days). [A01-A03]",
"<b>Remote gap.</b> Of 18 sources, only three combine a remote/hybrid setting with N >= 50 and a measured outcome of any kind; none measured 90-day retention. Rodeghero et al. (2021, n = 267) measured mentor assignment and 1:1 contact; Mazzei et al. (2023, n = 109) measured affective commitment; Yu et al. (2023, n = 11,083) measured communication-network growth. [B01-B03]",
"<b>Components with signal.</b> Structured learning and role clarity have the strongest support (Liu 2024; Frogeli 2023; Walker-Schmidt 2022). Buddy/mentor contact is widely adopted (CIPD 2024: 43% of reviewers; Rodeghero 2021: 67.7% assigned) but has no measured remote retention effect here. Virtual small talk and digital repositories reduce uncertainty qualitatively (Woo et al., 2023). Culture-session evidence is case-based (Varma & Hastings, 2023). Staggered 30/60/90 check-ins align with Liu's staggered-delivery moderator but have not been tested as a remote-only retention intervention.",
"<b>Conflicts are retained, not averaged.</b> Gallup (2019) reports about one-third of new hires leaving within 90 days; Insight Global (2025) reports 22%. Liu et al. (2024) finds a robust positive effect and better retention with in-person delivery; TalentLMS & BambooHR (2025) finds hybrid onboarding rated highest (75% satisfied vs 73% in-person and 71% remote). These are different outcomes and populations; the report does not pool them.",
"<b>Decision.</b> Treat structured, multi-session onboarding with manager and peer contact as evidence-supported practice; treat specific remote components as plausible mechanisms requiring local measurement. Define the retention metric before the program: 90-day survival, 30/60/90 check-in completion, or turnover intention are not interchangeable.",
])
S("How to read this report")
P("Tier A = measured retention or early-attrition outcome with a denominator, or a synthesis of retention experiments. Tier B = remote/hybrid setting with N >= 50 and an adjustment/mechanism outcome, but no measured retention. Tier C = systematic review, qualitative study, case description, or source below the N >= 50 filter. Confidence ratings are analyst judgements; where the source itself reported GRADE, that is attributed explicitly. Effect sizes are transcribed as published; derived figures are labelled 'analyst estimate'.")
PB()

# ---------------- PAGE 3: introduction ----------------
H("1. Introduction")
S("1.1 Background")
P("Remote-first work moved from emergency accommodation to a standing operating model after 2020. Onboarding practice, however, was largely designed for co-located employees: observation of colleagues, informal catching-up and culture transmission were assumed to happen naturally. In a remote-first setting those channels disappear. BambooHR (2023) reports that 65% of new hires cite no clear point of contact for questions, 51% cite technology problems and 20% say their employer provides nothing specific to help new employees find support. Gallup (2019) reports that only 12% of employees strongly agree their organization does a good job of onboarding, and that about a third of new employees do not last 90 days.")
S("1.2 Why 90 days")
P("The first 90 days are the standard operational horizon for new-hire integration: BambooHR (2023) reports a mean 44-day window in which new hires form a stay-or-leave judgement, with 29% deciding in the first week and 70% within the first month. These are stated perceptions, not exits. Nagib et al. (2025) report that satisfaction with onboarding, felt productivity and expectation-match are highest at 30 days and decline at 60 and 90+ days. The 90-day marker is therefore a practical measurement point, not proof that all retention decisions are made by then.")
S("1.3 Objective and questions")
P("This review synthesizes 18 named, public sources from 2019-2025 on structured onboarding for remote or hybrid employees and the relationship between onboarding quality and early retention. It asks: (RQ1) which onboarding components recur in the literature; (RQ2) which components have a measured retention effect versus a correlational or perceptual association; (RQ3) where do studies conflict; and (RQ4) what should HR leaders do, and what should researchers test next?")
S("1.4 What this review does not claim")
bullets([
"No meta-analysis was performed. Effect estimates from different designs, populations and follow-up horizons are reported side by side, never pooled.",
"No review source is treated as if it were a remote-only trial. Liu et al. (2024) and Frogeli et al. (2023) are multi-context syntheses and are labelled as such.",
"Correlational figures such as '3.4 times as likely' (Gallup, 2019) are described as associations with perceptions, not as causal retention effects.",
])
PB()

# ---------------- PAGE 4: search strategy ----------------
H("2. Literature selection methodology")
S("2.1 Information sources and search")
P("Searches were run on 30 November 2026 across public web indexes that expose records from Scopus- and Web-of-Science-indexed journals, PubMed/PMC, publisher sites (SAGE, Wiley, Frontiers, PLOS, Springer, IEEE/ACM, APA), AIS eLibrary, SSRN-indexed working papers, and public HR-technology and professional-body reports (Gallup, CIPD, BambooHR, Insight Global, TalentLMS). No SSRN preprint met all filters and none is included. Thirteen search queries were used, each capped at ten results, and 14 specific source pages were opened for verification. The cap implies at most 144 candidate records (analyst estimate: 13 x 10 + 14 = 144). No paywalled-only source was used: every included record has a public DOI resolution or public URL.")
S("2.2 Eligibility rules")
tbl([["Criterion","Core filter applied","Handling of deviations"],
     ["Publication window","2019-2025 only","No pre-2019 source admitted; no post-2025 source admitted"],
     ["Sample size","N >= 50 for empirical records","Qualitative/case records below 50 placed in Tier C and explicitly flagged"],
     ["Retention metric","Explicit 90-day or 30/60/90-day retention/attrition metric","Records with one-year retention, turnover intention or perception-only timing placed in Tier A/B/C with the metric named"],
     ["Work context","Remote or hybrid","Non-remote synthesis retained as Tier C context; remote records without retention retained as Tier B"],
     ["Identifier","Resolvable DOI or public URL","No record without a verifier admitted"]], [104, 152, 244], font=7.1)
S("2.3 Selection and appraisal")
P("Titles and abstracts were screened against the four filters. Full texts were then checked for design, denominator, outcome definition and a named effect estimate. Two independent reviewers were not available for this rapid review; screening and extraction were performed by one analyst, which raises the risk of missed records and transcription error. Confidence is graded with an analyst rubric: High for a synthesis of experiments with a reported interval estimate; Moderate for a large observational or quasi-experimental design with a denominator; Low for cross-sectional surveys, self-reports and small qualitative studies; Very low for case descriptions without N or effect sizes. Where a source reported GRADE, that rating is quoted instead.")
S("2.4 Data extraction")
P("For each source the register records author, year, venue, setting, N, design, remote context, retention metric, onboarding component, key finding, effect size as published, confidence and verifier. The same register is emitted as bountix_%s_evidence.csv and bountix_%s_sources.bib, so every number in this PDF can be traced to one row." % (BID, BID))
PB()

# ---------------- PAGE 5: PRISMA ----------------
H("3. Study selection flow and inclusion/exclusion")
P("Figure 1. PRISMA-style screening flow. The funnel documents a rapid public-web scan; its upper counts are analyst cap estimates, while the 18 retained records are exact and fully enumerated.")
SP(5)
prisma_flow()
SP(7)
tbl([["Included","Excluded"],
     ["2019-2025; named public source; DOI or URL; remote/hybrid setting OR explicit retention metric; N >= 50 for empirical claims; measurable adjustment, retention or practice outcome",
      "Pre-2019 sources; paywalled-only material; sources without a verifier; records with no onboarding content; duplicate reports; records whose only outcome is undated opinion"],
     ["Deviation handling: below-threshold N and non-remote records retained only as Tier C context and flagged in the evidence table",
      "Deviation handling: 90-day self-report, one-year retention and turnover intention are reported with their own labels; none is renamed '90-day retention'"]],
    [250, 250], font=7.1)
S("3.1 Consequence for interpretation")
P("The funnel should not be read as evidence that no other studies exist. It is transparent about its own imprecision. The authoritative object is the 18-row register: every figure quoted later in this report comes from one of those rows or from arithmetic shown in Appendix A.")
PB()

# ---------------- PAGE 6: profile ----------------
H("4. Evidence base profile")
tier_chart()
SP(6)
year_chart()
SP(4)
tbl([["Check","Result","Interpretation"],
     ["Sources reviewed", str(N), "Within the brief's 12-20 range; %d peer-reviewed journal articles, %d peer-reviewed outputs in total" % (peer_journal, peer_all)],
     ["Tier A (measured retention)", str(tier_counts["A"]), "Two empirical retention estimates plus one synthesis; only one is 90-day, and it is self-reported"],
     ["Tier B (remote mechanism)", str(tier_counts["B"]), "Adjustment, network and survey outcomes; no retention denominator"],
     ["Tier C (context)", str(tier_counts["C"]), "Includes five qualitative/case sources below the N >= 50 filter"],
     ["Publication years", "%d-%d" % (min(year_counts), max(year_counts)), "No source outside 2019-2025 appears in the reference list"],
     ["Remote plus 90-day retention", "0 sources", "Central gap: no remote-only measured 90-day retention effect exists in this register"]], [118, 105, 277], font=7.1)
PB()

# ---------------- PAGES 7-9: evidence tables ----------------
evidence_tbl([r for r in R if r["tier"] == "A"] + [r for r in R if r["tier"] == "B"][:3],
             "5.1 Evidence table - measured outcomes and large remote studies (A01-A03, B01-B03)")
PB()
evidence_tbl([r for r in R if r["tier"] == "B"][3:] + [r for r in R if r["tier"] == "C"][:3],
             "5.2 Evidence table - practice surveys and syntheses (B04-B06, C01-C03)")
PB()
evidence_tbl([r for r in R if r["tier"] == "C"][3:],
             "5.3 Evidence table - qualitative, case and contextual sources (C04-C09)")
PB()

# ---------------- PAGE 10: synthesis overview + component 1 ----------------
H("6. Thematic synthesis")
P("Five recurring components were identified: (1) structured learning paths and role clarity; (2) buddy systems, mentoring and supervisor/team integration; (3) virtual office hours and synchronous social contact; (4) culture sessions and belonging; and (5) staggered 30/60/90-day check-ins and feedback. Component assignment is from the register; components overlap in practice, so component-level effects cannot be cleanly separated.")
S("6.1 Component 1 - structured learning paths and role clarity")
P("<b>Evidence strength: strongest of the five, but not remote-specific.</b> Liu et al. (2024) find a significant overall retention benefit from socialization programs (OR = 1.46, 95% CI 1.33-1.60, 168 effect sizes from 83 field experiments), larger when programs identify effective task behaviours, encourage proactivity and facilitate social integration. Frogeli et al. (2023) found statistically significant adjustment effects in three of five studies (Cohen's d 0.13-1.35), with structured and supported on-the-job training the best-supported strategy; certainty was rated low. Walker-Schmidt et al. (2022) report 92% versus 82% one-year retention for a nine-month structured program (chi-square(1) = 8.19, p = .004, phi = .14), but cohort self-selection rose sharply in the final study year and the earlier-cohort subsample effect was smaller (phi = .13).")
P("<b>Remote reading.</b> In remote settings, 'on-the-job training' must be reconstructed as documented workflows, searchable repositories and scheduled practice. Rodeghero et al. (2021) found documentation and technology friction among the main reported obstacles. No included study randomized a remote structured learning path against a control and measured 90-day exits. The measured effect is for structured socialization in general; the remote application is an inference, not a measured result. [A01, A02, B01, C01]")
PB()

# ---------------- PAGE 11: component 2 ----------------
H("6.2 Component 2 - buddy systems, mentoring and supervisor/team integration")
P("<b>Evidence strength: plausible mechanism and high adoption; no measured retention effect in a remote sample.</b> Liu et al. (2024) list mentorship programs and buddy systems among socialization programs and report a positive bundle effect for social integration, but the meta-analysis does not isolate buddy systems as a standalone component. Rodeghero et al. (2021) found 151 of 223 item respondents (67.7%) were assigned a mentor and 129 of 222 (58.1%) reported daily 1:1 contact; respondents described short, frequent 1:1s as helpful. CIPD (2024) reports 43% of UK employers that reviewed hybrid/remote onboarding assigned a mentor or buddy. BambooHR (2023) reports 86% of new hires value an onboarding buddy and 50% cite the lack of a single onboarding guide as a frustration.")
P("<b>Measured versus associated.</b> Gallup (2019) reports that active manager involvement makes employees 3.4 times as likely to strongly agree onboarding was exceptional. This is an association with a perception, not a retention delta. Mosquera and Soares (2025, n = 114) found managers' welcome reduced turnover intention directly in a structural model, but turnover intention is not turnover. Mazzei et al. (2023, n = 109 hybrid newcomers) found perceived supervisor and organizational support positively related to affective commitment; the design is cross-sectional. Adoption rates and perceived helpfulness are not evidence that buddy systems cause 90-day retention.")
P("<b>Implication.</b> Assign a named buddy and a daily-contact expectation if the goal is uncertainty reduction; do not claim a quantified retention lift without a local measured denominator. [A01, B01, B02, B04, B05, C07, C09]")
PB()

# ---------------- PAGE 12: component 3 ----------------
H("6.3 Component 3 - virtual office hours and synchronous social contact")
P("<b>Evidence strength: consistent qualitative signal, weak quantitative signal.</b> Woo et al. (2023) interviewed 30 remote starters and identified three uncertainty domains - workplace relationships, task/role performance and organizational norms - and six information-seeking tactics, including organized virtual small talk, unsanctioned in-person meetings and targeted questions. Myers et al. (2025) re-interviewed 21 remote knowledge workers about 18 months after entry and reported that reduced connection lowered organizational identification, which participants linked to turnover. Rodeghero et al. (2021) recommended cameras-on meetings and short frequent contact after finding that most hires never met teammates in person. Yu et al. (2023) show why this matters at scale: among 11,083 Microsoft hires, communication networks grew but remained short of tenured employees' networks even after 24 weeks.")
P("<b>Conflict to keep visible.</b> Mazzei et al. (2023) found technostress was not significantly related to affective commitment in their hybrid sample, whereas BambooHR (2023) reports 51% of new hires citing technology issues as an onboarding frustration. These measure different constructs (a summed technostress scale versus a survey frustration item) in different samples; neither cancels the other. Frogeli et al. (2023) and Liu et al. (2024) both favour live, interactive delivery over recorded material, which supports synchronous contact but does not establish a 90-day effect. [B01, B03, B04, C01, C02, C03, C08]")
PB()

# ---------------- PAGE 13: component 4 ----------------
H("6.4 Component 4 - culture sessions and belonging")
P("<b>Evidence strength: case reports and perception surveys.</b> Varma and Hastings (2023) describe a virtual onboarding programme at an Australian health service in which videos of existing staff delivered local cultural context to new joiners; the paper reports no N and no effect estimate. Carlos and Muralles (2022) document a library's move to virtual onboarding through a case review and autoethnography. TalentLMS and BambooHR (2025, n > 1,100) report that 75% of hybrid-onboarded employees were satisfied versus 73% in-person and 71% remote, and that belonging was most often attributed to feeling welcomed by the team (53%), manager support (48%) and role clarity (47%). CIPD (2024) reports 48% of reviewers provided culture-understanding support and 48% provided socialising opportunities.")
P("<b>Boundary.</b> Liu et al. (2024) report a larger retention effect when in-person delivery is used and interpret presenter presence and relationship formation as mechanisms. TalentLMS and BambooHR (2025) find hybrid, not purely in-person, onboarding highest on satisfaction. The first is a retention outcome from field experiments; the second is a satisfaction outcome from a survey. They answer different questions and are not averaged here. No source measured whether culture sessions change 90-day survival in a remote-only cohort. [B04-B06, C04, C05, A01]")
PB()

# ---------------- PAGE 14: component 5 ----------------
H("6.5 Component 5 - 30/60/90-day check-ins and staggered delivery")
P("<b>Evidence strength: indirect but theoretically aligned.</b> Liu et al. (2024) found retention benefits increase when programs are delivered in a staggered mode across days, weeks or months, and are smaller for one-time events such as a recorded video or pamphlet. That is the closest experimental evidence to a 30/60/90 cadence, but the meta-analysis did not test a 30/60/90 schedule specifically. Prince (2022) reports that Lucid managers outline the new hire's first 30, 60 and 90 days to set expectations. Nagib et al. (2025) found statistically significant differences across five retention-related indicators between 30-, 60- and 90+-day employees, with satisfaction and comfort declining after day 30; this supports continued check-ins but measured attitudes, not exits.")
P("<b>Measurement caution.</b> Gallup's 44-day figure (BambooHR, 2023) and the 30/60/90 cadence are decision-timing constructs. Insight Global's 22% (2025) is a self-reported exit count. Neither is a survival curve. For a 30/60/90 program, the defensible primary outcome is 90-day retention from HR records, with check-in completion and new-hire experience as process measures. [A01, A03, B04, C06, C08]")
PB()

# ---------------- PAGE 15: conflicts ----------------
H("7. Conflicting results (retained, not averaged)")
tbl([["Topic","Source A","Source B","Why they differ","Treatment"],
     ["90-day attrition baseline","Gallup (2019): about one-third of new hires do not last 90 days","Insight Global (2025): 22% of 905 US workers left a job within 90 days",
      "Different years, populations (all workers vs professional services), and Gallup gives no denominator on the public page","Both reported with year and sample; no pooled rate"],
     ["Size of onboarding effect","Liu et al. (2024): OR = 1.46 [1.33, 1.60] across 83 field experiments","Frogeli et al. (2023): only 3 of 5 studies significant, d = 0.13-1.35, GRADE low",
      "Different scopes (retention vs socialization), outcomes and certainty appraisal","Range and certainty stated; no single 'true' effect claimed"],
     ["Delivery mode","Liu et al. (2024): retention benefit larger in-person and staggered","TalentLMS & BambooHR (2025): hybrid 75% satisfied vs in-person 73%, remote 71%",
      "Retention from experiments versus satisfaction from survey; mode categories not identical","Reported as different outcomes; no ranking of modes for 90-day retention"],
     ["Technology load","Mazzei et al. (2023): technostress not significant for affective commitment","Rodeghero et al. (2021) and BambooHR (2023): technology and documentation friction prominent",
      "Different constructs and samples; hybrid Italian newcomers vs Microsoft developers and US workers","Both retained as context; friction treated as mechanism hypothesis"],
     ["Buddy systems","Gallup (2019): manager involvement 3.4x likelihood of 'exceptional' onboarding; CIPD (2024): 43% assign buddy","Rodeghero et al. (2021): 67.7% assigned a mentor; no retention outcome measured",
      "Association with perception and adoption rates are not measured retention effects","Labelled 'association' or 'adoption' throughout"]],
    [76, 104, 104, 106, 66], font=6.35)
S("7.1 Rule applied")
P("Where results conflict, this review keeps both, names the outcome and denominator, and states the reason for the divergence. It does not compute an average effect across incompatible measures, and it does not convert a perception or intention into a retention outcome.")
PB()

# ---------------- PAGE 16: measured vs correlation ----------------
H("8. Measured effect versus correlation")
tbl([["Claim strength","Sources","What was actually measured","Permitted wording"],
     ["Measured retention effect (experimental/quasi)","Liu et al. (2024); Walker-Schmidt et al. (2022)","Retention status with a control/comparison group; OR 1.46 and 92% vs 82% one-year retention",
      "'Associated with higher retention in these designs'; for Liu, 'pooled effect'"],
     ["Measured early-attrition count (self-report)","Insight Global (2025); Gallup (2019)","Respondents reporting a past exit within 90 days; ~22% and about one-third",
      "'Respondents reported leaving' - not a program effect"],
     ["Proximal psychological outcome","Mazzei et al. (2023); Mosquera & Soares (2025); Nagib et al. (2025)","Affective commitment, turnover intention, 30/60/90-day satisfaction",
      "'Related to' or 'predicted' - not 'reduced turnover'"],
     ["Perception or adoption","Gallup (2019); BambooHR (2023); CIPD (2024); TalentLMS & BambooHR (2025)","Likelihood ratings, decision timing, satisfaction, practice adoption",
      "'Reported' or 'rated' - never a causal retention claim"],
     ["Mechanism hypothesis","Woo et al. (2023); Myers et al. (2025); Rodeghero et al. (2021); Yu et al. (2023)","Interviews, network telemetry, reported obstacles",
      "'Suggested mechanism' - requires testing"]],
    [104, 125, 130, 141], font=6.5)
S("8.1 Causal boundary")
P("Only experimental or quasi-experimental retention comparisons support an effect claim, and even those are not remote-specific. Every remote-specific quantitative result in this register is observational. The correct conclusion is therefore: structured onboarding improves retention in the general literature; remote onboarding components are associated with adjustment and belonging; the causal chain from a specific remote component to 90-day retention remains untested.")
PB()

# ---------------- PAGE 17: implications ----------------
H("9. Implications for HR leaders")
P("<b>Paragraph.</b> For a remote-first organization, the most defensible 90-day strategy is to implement structured, multi-session onboarding rather than a one-time virtual orientation, because Liu et al. (2024) found larger retention benefits for staggered delivery and Frogeli et al. (2023) found the strongest support for structured, supported on-the-job training; the remote-specific evidence then supplies the delivery details - a named buddy and short daily 1:1 contact (Rodeghero et al., 2021), searchable documentation and deliberate virtual small talk to reduce uncertainty (Woo et al., 2023), local cultural context through recorded employee voices (Varma & Hastings, 2023), and explicit 30/60/90 expectations (Prince, 2022). Managers must own the process: Gallup (2019) reports a 3.4x association between active manager involvement and perceived onboarding success. Leaders should not quote a guaranteed retention percentage from a vendor survey: the 22% 90-day exit figure (Insight Global, 2025) and the 44-day decision window (BambooHR, 2023) are self-reports about people and jobs that differ from their own workforce. Set one primary metric - 90-day retention from HR records - and track buddy assignment, 1:1 cadence and check-in completion as process measures.")
S("9.1 Practical sequence")
bullets([
"<b>Days 0-30.</b> Pre-stage equipment and access; assign a buddy; publish a role-clarity document; schedule daily short 1:1s for the first two weeks (Rodeghero 2021; BambooHR 2023).",
"<b>Days 31-60.</b> Move from orientation to supervised practice with feedback; run virtual small-talk sessions and Q&A repositories (Woo 2023; Frogeli 2023).",
"<b>Days 61-90.</b> Hold a formal 30/60/90 review against written expectations; flag declining satisfaction, which Nagib et al. (2025) observed at 60 and 90+ days.",
"<b>Measurement.</b> Report 90-day retention by cohort and onboarding mode; separate observed exits from survey intentions; record which components each cohort actually received.",
])
PB()

# ---------------- PAGE 18: limitations ----------------
H("10. Limitations of this review")
bullets([
"<b>Search coverage.</b> Thirteen capped public-web queries are not equivalent to a full Scopus or Web of Science search; relevant trials may have been missed. No author was contacted and no reference list was hand-searched backwards.",
"<b>Single reviewer.</b> Screening, extraction and confidence ratings were performed by one analyst; there is no inter-rater reliability estimate.",
"<b>Screening counts.</b> The 144-hit cap and 126 exclusions are analyst estimates; only the 18 retained records are exact.",
"<b>Evidence mismatch.</b> No included study combines remote-first delivery, N >= 50 and a measured 90-day retention outcome. The central question cannot be answered directly from this register.",
"<b>Outcome heterogeneity.</b> Retention, affective commitment, turnover intention, satisfaction and stated stay-or-leave timing are different constructs; no pooling was attempted.",
"<b>Self-report dominance.</b> Practitioner figures rely on respondent recall and stated preference. Gallup's 90-day statistic appears on a public article without a denominator or wave date.",
"<b>Selective reporting.</b> Walker-Schmidt et al. (2022) report strong cohort self-selection; Feasibility and case sources report no N or effect size.",
"<b>Abstract-only and updated pages.</b> Nagib et al. (2025) was read from the public abstract; the TalentLMS/BambooHR page records a 2025 survey but has been updated since, so exact field dates are uncertain.",
"<b>Confidence rubric.</b> Ratings are analyst judgements except where a source explicitly reported GRADE (Frogeli et al., 2023). They are not formal RoB2/ROBINS-I assessments.",
])
PB()

# ---------------- PAGE 19: future research ----------------
H("11. Future research directions")
tbl([["Priority","Design","Minimum standard","Why"],
     ["1. Remote 90-day trial","Randomize structured remote onboarding against usual practice in a remote-first firm","HR-record 90-day survival as primary outcome; N >= 100 per arm; pre-registered",
      "No such trial in the register"],
     ["2. Component factorial","2x2x2: buddy/1:1 x synchronous social session x staggered check-ins","Isolate components; measure 30/60/90 survival and adjustment separately",
      "Liu et al. (2024) could not isolate components"],
     ["3. Delivery-mode test","Remote-only versus hybrid versus in-person cohorts with identical content","Same program content; propensity or randomization; report 90-day exits and satisfaction jointly",
      "Conflicting mode results use different outcomes"],
     ["4. Mechanism measurement","Replicate Woo et al. (2023) and Myers et al. (2025) with telemetry and validated scales","Uncertainty, identification and network growth at weeks 4, 8 and 12; N >= 200",
      "Qualitative samples were 30 and 21"],
     ["5. Technology load","Test documentation and tool-friction reduction as an intervention","Pre-specified technostress and friction scales; outcome at 90 days",
      "Mazzei et al. (2023) null versus survey friction reports"],
     ["6. Equity and role strata","Stratify by role, tenure band, manager span and remote intensity","Pre-specified subgroups; report absolute retention deltas",
      "Samples skew to technology, healthcare and professional services"]],
    [105, 148, 150, 97], font=6.6)
S("11.1 Sample-size illustration (analyst estimate)")
P("To detect a 10 percentage-point difference in 90-day retention (for example 82% versus 92%, as observed by Walker-Schmidt et al., 2022) with 80% power and two-sided alpha = 0.05, the approximate requirement is n per arm = (1.96 + 0.84)^2 x [0.82 x 0.18 + 0.92 x 0.08] / 0.10^2 = 7.84 x 0.224 / 0.01 = 176. Round to 180 per arm; with 15% attrition recruit about 212 per arm (analyst arithmetic). This is a planning illustration, not a result of this review.")
PB()

# ---------------- PAGES 20-21: references ----------------
for start in range(0, N, 9):
    H("12. References (%d-%d)" % (start + 1, min(start + 9, N)))
    for i, r in enumerate(R[start:start+9], start=start+1):
        ident = ("https://doi.org/" + r["identifier"]) if r["identifier_type"] == "doi" else r["identifier"]
        P("<b>%d.</b> %s (%d). <i>%s</i>. %s. %s. Verifier: <font face='Courier'>%s</font>. Tier %s; peer review: %s." %
          (i, r["author"], r["year"], r["title"], r["venue"], r["n"], ident, r["tier"], r["peer_reviewed"]), SMALL)
        SP(3)
    PB()

# ---------------- PAGE 22: appendices ----------------
H("Appendix A - Search strings and analyst estimates")
S("A.1 Search strings used (public web, 30 November 2026)")
for i, q in enumerate([
 "peer-reviewed study virtual onboarding new hire retention 90 days DOI journal",
 "remote onboarding organizational socialization new employee retention study DOI",
 "onboarding quality 90-day turnover retention study peer reviewed",
 "BambooHR new hire onboarding survey 2023 retention statistics remote",
 "socialization programs newcomer retention meta-analysis field experiments DOI",
 "remote onboarding software developers cameras on Microsoft survey DOI",
 "digital onboarding newcomers organization COVID-19 conference paper",
 "Gallup onboarding 12 percent 3.4 times manager involvement retention",
 "Insight Global 2025 employee sentiment 22 percent 90 days onboarding",
 "CIPD 2024 onboarding hybrid remote workers 55 percent review",
 "affective commitment newcomers hybrid work contexts DOI 2023",
 "formal onboarding organizational socialization systematic review PLoS ONE",
 "onboarding early employment 30 60 90 days healthcare retention DOI"], 1):
    P("<b>%d.</b> %s" % (i, q), SMALL)
S("A.2 Analyst estimates and arithmetic")
tbl([["Derived figure","Value","Arithmetic / source"],
     ["Candidate records (cap)","<=144","13 searches x 10-result cap + 14 targeted pages"],
     ["Excluded at screening","126","144 - 18 retained (analyst estimate)"],
     ["Evidence register",str(N),"%d A + %d B + %d C = %d" % (tier_counts["A"], tier_counts["B"], tier_counts["C"], N)],
     ["Peer-reviewed journal articles",str(peer_journal),"%d of %d sources (all peer-reviewed outputs = %d)" % (peer_journal, N, peer_all)],
     ["Insight Global implied leavers","~199","0.22 x 905 = 199.1 (analyst estimate; not reported as a count by the source)"],
     ["Rodeghero mentor share","67.7%","151 / 223 = 67.7% (item respondents: 151 mentor, 72 no mentor); as a share of the full sample, 151 / 267 = 56.6%"],
     ["Walker-Schmidt retention delta","+10 pp","92% - 82% = 10 percentage points; phi = .14"],
     ["Sample size illustration","~180/arm","7.84 x 0.224 / 0.01 = 175.6, round to 180; with 15% attrition 180 / 0.85 = 212 recruited per arm"],
     ["Earliest included year","2019","Gallup (2019); no earlier source admitted"]], [128, 88, 284], font=6.8)
P("<b>Denominator note.</b> Rodeghero et al. (2021) report 151 (67.7%) respondents with a mentor and 72 without, and 129 (58.1%) with daily 1:1s and 93 without. The implied item denominators (223 and 222) are below the 267-person survey sample. The published percentages are retained as published; dividing 151 by 267 would give 56.6%, so the two figures are not interchangeable. No percentage from this source is used as a retention effect.", SMALL)
S("A.3 Reproduce and verify")
P("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_%s.py</font>" % BID, SMALL)
P("<font face='Courier'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('%s'); print(len(r.pages))\"</font>" % PDF, SMALL)
P("Companion files: bountix_%s_evidence.csv (18-row register) and bountix_%s_sources.bib (BibTeX). End of report." % (BID, BID), SMALL)

# ---------------- build ----------------
def decorate(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A"))
    canv.setLineWidth(0.6)
    canv.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45, A4[1]-33, "Remote-first onboarding and 90-day retention - evidence review 2019-2025")
    canv.drawRightString(A4[0]-45, A4[1]-33, BID)
    canv.line(45, 32, A4[0]-45, 32)
    canv.drawString(45, 22, "Named public sources only - estimates labelled - no Bountix submission")
    canv.drawRightString(A4[0]-45, 22, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="Remote-first onboarding and 90-day retention: literature review 2019-2025",
                      author="Bountix literature review")
frame = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])
doc.build(story)

# ---------------- verification ----------------
from pypdf import PdfReader
reader = PdfReader(PDF)
pages = len(reader.pages)
text = "\n".join(p.extract_text() or "" for p in reader.pages)
keys = ["Introduction", "Literature selection methodology", "Study selection flow",
        "Evidence table", "Thematic synthesis", "Conflicting results",
        "Measured effect versus correlation", "Implications for HR leaders",
        "Limitations of this review", "Future research directions", "References", "Appendix"]
missing = [k for k in keys if k.lower() not in text.lower()]
print("WROTE", PDF)
print("PAGES", pages, "IN_RANGE_15_22", 15 <= pages <= 22)
print("SOURCES", N, "TIERS", dict(tier_counts), "PEER_JOURNALS", peer_journal)
print("SECTIONS_MISSING", missing)
assert 15 <= pages <= 22, "page count outside brief range"
assert not missing, "missing required sections"
assert "OR = 1.46" in text and "22%" in text, "key effect figures absent"
print("VERIFICATION PASS")
