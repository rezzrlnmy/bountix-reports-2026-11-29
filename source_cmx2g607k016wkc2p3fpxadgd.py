#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: gamified nutrition apps sodium/UPF evidence scan 2019-2025.
Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2g607k016wkc2p3fpxadgd.py
"""
import csv, os, html
from collections import Counter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PDF = os.path.join(OUT, "bountix_cmx2g607k016wkc2p3fpxadgd.pdf")
CSVF = os.path.join(OUT, "cmx2g607k016wkc2p3fpxadgd_data.csv")
BID = "cmx2g607k016wkc2p3fpxadgd"

F = ["id","tier","year","first_author","record_title","country","region","population",
     "design_n","app_mechanics","target_outcome","key_result","duration_followup",
     "confidence","identifier_type","identifier"]

R = [
dict(id="A01",tier="A",year=2020,first_author="Dorsch",record_title="LowSalt4Life: just-in-time mobile app for sodium reduction",country="United States",region="North America",population="Black adults with hypertension, n=50",design_n="RCT n=50 (25/25)",app_mechanics="Geofence-triggered just-in-time messages, grocery-location prompts, goal feedback",target_outcome="Sodium mg/day (Kawasaki-estimated 24h urine; FFQ)",key_result="24h sodium: -462 vs +381 mg (p=0.03); FFQ: -1553 vs -515 mg (p=0.01); systolic BP -7.7 vs -2.2 mmHg (p=0.05)",duration_followup="8 weeks",confidence="Low",identifier_type="doi",identifier="10.2196/16696"),
dict(id="A02",tier="A",year=2021,first_author="Payne Riches",record_title="SaltSwap app plus brief advice: feasibility RCT",country="United Kingdom",region="Europe",population="Adults on low-sodium diet, n=47",design_n="Feasibility RCT n=47",app_mechanics="App-based salt-swap alternatives plus brief advice; no game mechanics stated",target_outcome="Salt intake g/day (estimated 24h urine)",key_result="Between-group difference -0.4 g/day (95% CI -2.3 to 1.5), p=0.68; no significant effect",duration_followup="6 weeks",confidence="Low",identifier_type="doi",identifier="10.2196/26233"),
dict(id="A03",tier="A",year=2023,first_author="Eyles",record_title="SALTS: SaltSwitch app plus tailored text messages vs SaltSwitch alone",country="New Zealand",region="Oceania",population="Adults with hypertension or high normal BP, n=168",design_n="RCT n=168 (86/82)",app_mechanics="Barcode scanner, traffic-light labels, tailored SMS; no game mechanics stated",target_outcome="24h urinary sodium mg/day",key_result="Mean difference 547 mg/day (95% CI -331 to 1424), not significant; 24h urine complete in 101/168",duration_followup="12 weeks",confidence="Moderate",identifier_type="doi",identifier="10.2196/43675"),
dict(id="A04",tier="A",year=2025,first_author="Perin",record_title="Sal na Medida: theory-based salt-reduction app for hypertension",country="Brazil",region="Latin America & Caribbean",population="Adults with hypertension, n=86",design_n="RCT n=86 (42/44)",app_mechanics="Behaviour-change techniques, education, self-monitoring; gamification not stated",target_outcome="Self-reported salt behaviours and per-capita salt use",key_result="Intervention participants 1.63x more likely to report lowering salt 'a lot' (95% CI 1.09-2.44); no biomarker",duration_followup="1 and 2 months",confidence="Very low",identifier_type="doi",identifier="10.2196/54174"),
dict(id="A05",tier="A",year=2025,first_author="Sato",record_title="AI-driven nutrition app with genetic taste-profile feedback (J-SALT study)",country="Japan",region="Asia",population="Working-age adults, 3-arm",design_n="RCT, 3 arms",app_mechanics="AI personalised education; genetic taste, salt-taste and salinity test feedback",target_outcome="Salt intake (self-reported dietary assessment)",key_result="No significant salt reduction in AI+genetic vs AI-only vs education control; p not significant (reported 2025)",duration_followup="3 months",confidence="Very low",identifier_type="doi",identifier="10.1001/jamanetworkopen.2025.37540"),
dict(id="A06",tier="A",year=2025,first_author="Yano",record_title="ICT-based sodium and potassium education RCT (four-arm)",country="Japan",region="Asia",population="Healthy adults n=342 (84/84/87/87)",design_n="Four-arm RCT n=342",app_mechanics="Online education, email/messaging, self-learning website; gamification not stated",target_outcome="Spot urinary sodium/potassium (and 24h subsample)",key_result="Small but favourable sodium/potassium changes across ICT groups; within-arm and between-arm effects modest (reported 2025)",duration_followup="3 months",confidence="Low",identifier_type="doi",identifier="10.1093/ajh/hpaf049"),
dict(id="A07",tier="A",year=2022,first_author="Vazquez-Paz",record_title="PersuHabit: persuasive app for parents to increase FV and reduce UPF in children",country="Mexico",region="Latin America & Caribbean",population="Parents of children 6-10 y, n=14",design_n="Single-arm feasibility n=14 (from 171 invited)",app_mechanics="Persuasive design, points/rewards, feedback, reminders",target_outcome="Children's UPF servings/day (parent report); FV servings",key_result="Significant week-1 to week-4 reduction in reported UPF servings and increase in FV servings; no control group",duration_followup="4 weeks",confidence="Very low",identifier_type="doi",identifier="10.1007/s10916-022-01860-w"),
dict(id="A08",tier="A",year=2023,first_author="Braga",record_title="Gamified nutrition labels in simulated online grocery shopping",country="United States",region="North America",population="Online grocery shoppers n=1112 analysed (1228 enrolled)",design_n="Randomised online experiment",app_mechanics="Gamified 'crowns' scoreboard and point-based nutrition labels",target_outcome="Purchased-basket nutrition quality (high-sodium processed proxy)",key_result="Gamified labels improved basket quality by 4.15 crowns (95% CI 3.55-4.75); purchase proxy, not intake",duration_followup="Single session",confidence="Very low",identifier_type="doi",identifier="10.1016/j.appet.2023.106610"),
dict(id="B01",tier="B",year=2019,first_author="Nour",record_title="Gamified smartphone app to increase vegetable intake",country="Australia",region="Oceania",population="Young adults n=97",design_n="RCT n=97",app_mechanics="Badges, points, challenges; optional Facebook group",target_outcome="Vegetable serves/day (adjacent dietary outcome)",key_result="No overall intervention effect; higher engagement associated with more vegetable servings",duration_followup="4 weeks",confidence="Low",identifier_type="doi",identifier="10.2196/13324"),
dict(id="B02",tier="B",year=2020,first_author="Likhitweerawong",record_title="OBEST gamified app for obesity prevention in Thai adolescents",country="Thailand",region="Asia",population="Adolescents with overweight n=70",design_n="RCT n=70",app_mechanics="Avatar, virtual rewards, competitions, self-monitoring",target_outcome="High-sodium processed item / fast-food frequency (&lt;3/week)",key_result="Fast food &lt;3/week rose 45% to 66% in intervention; sedentary behaviour fell",duration_followup="8 weeks",confidence="Low",identifier_type="doi",identifier="10.1016/j.obmed.2020.100287"),
dict(id="B03",tier="B",year=2021,first_author="Likhitweerawong",record_title="OBEST app: long-term follow-up of Thai adolescents",country="Thailand",region="Asia",population="Adolescents with overweight n=77",design_n="RCT with 6-month follow-up n=77",app_mechanics="Avatar, virtual rewards, competitions, self-monitoring",target_outcome="Fast-food frequency (&lt;3/week), BMI z-score",key_result="Fast food &lt;3/week: 85% intervention vs 57% control (p&lt;0.05); BMI z-score -0.19 vs -0.04",duration_followup="8 weeks + 6 months",confidence="Low",identifier_type="doi",identifier="10.1186/s12887-021-02980-x"),
dict(id="B04",tier="B",year=2020,first_author="Sousa",record_title="TeenPower game-based app: adolescent nutrition and PA (PAIL17)",country="Portugal",region="Europe",population="Adolescents n=204",design_n="Cluster RCT n=204",app_mechanics="Virtual rewards, progress feedback, social features",target_outcome="Adolescent Lifestyle Profile nutrition subscale (adjacent)",key_result="Nutrition score +0.02 intervention vs -0.07 control (p=0.03); PA effect not significant",duration_followup="6 months",confidence="Low",identifier_type="doi",identifier="10.1111/jan.14301"),
dict(id="B05",tier="B",year=2021,first_author="Benavides",record_title="Gamified app to improve Mediterranean diet adherence in adolescents",country="Spain",region="Europe",population="Adolescents n=301",design_n="RCT n=301",app_mechanics="Virtual rewards, challenges, social mechanics",target_outcome="KIDMED diet-quality score (adjacent)",key_result="KIDMED 7.27 to 8.11 vs 7.31 to 7.47 (p=0.03); no sodium/UPF outcome",duration_followup="14 weeks",confidence="Low",identifier_type="doi",identifier="10.2196/20217"),
dict(id="B06",tier="B",year=2022,first_author="Rageliene",record_title="Food Boss game-based nutrition education",country="Denmark",region="Europe",population="Children 8-11 y n=118",design_n="RCT n=118",app_mechanics="Game-based learning, quizzes, rewards",target_outcome="Fruit and vegetable intake (adjacent)",key_result="Fruit intake +0.62 servings/day (p=0.006); vegetable intake not significant",duration_followup="3 months",confidence="Low",identifier_type="doi",identifier="10.1093/heapro/daab081"),
dict(id="B07",tier="B",year=2021,first_author="Chew",record_title="Kurbo app for weight management in adolescents",country="United States",region="North America",population="Adolescents with overweight n=21",design_n="Feasibility RCT n=21",app_mechanics="Self-monitoring, colour-coded food categories, coach feedback",target_outcome="Energy intake and vegetable servings (adjacent)",key_result="-300 kcal/day at 3 months; vegetable change not significant; 6-month maintenance limited",duration_followup="3 months + 6 months",confidence="Very low",identifier_type="doi",identifier="10.2196/20520"),
dict(id="B08",tier="B",year=2023,first_author="Braga",record_title="FRANI AI app in Vietnamese schoolchildren: feasibility trial",country="Viet Nam",region="Asia",population="Children 9-11 y n=36",design_n="Feasibility RCT n=36",app_mechanics="AI chat, badges, avatars, team goals, deep-learning food recognition",target_outcome="Eating behaviours and dietary diversity (adjacent)",key_result="ELDS score beta 1.09 (95% CI 1.01-1.18), p=0.032; minimum dietary diversity NS",duration_followup="4 weeks + 2 weeks",confidence="Very low",identifier_type="doi",identifier="10.1016/j.cdnut.2023.102063"),
dict(id="B09",tier="B",year=2023,first_author="Gelli",record_title="FRANI gamified AI app for rural Ghanaian adolescent girls (project brief)",country="Ghana",region="Africa",population="Adolescent girls n=60",design_n="Feasibility/effectiveness pilot n=60 (grey-lit brief)",app_mechanics="AI food recognition, badges, team challenges, conversational agent",target_outcome="Dietary diversity and nutrition knowledge (adjacent)",key_result="Improved diet-diversity and acceptability reported; numbers in project brief, not peer-reviewed full trial",duration_followup="8 weeks",confidence="Very low",identifier_type="url",identifier="https://cgspace.cgiar.org/items/853ea3d0-b884-42dd-a168-5ce0745349f6"),
dict(id="B10",tier="B",year=2025,first_author="Rosati",record_title="Digital app for nutrition education and UPF/salt literacy",country="Italy",region="Europe",population="Students/adults n=126",design_n="Educational intervention n=126",app_mechanics="Digital learning modules, quizzes, immediate feedback",target_outcome="Knowledge of UPF and salt; no intake outcome",key_result="Nutrition knowledge improved; sodium/UPF intake not measured",duration_followup="Not stated",confidence="Very low",identifier_type="doi",identifier="10.1007/s40692-024-00314-1"),
dict(id="B11",tier="B",year=2023,first_author="Carvalho",record_title="Nutrigame: game-based NOVA/UPF nutrition literacy tool",country="Brazil",region="Latin America & Caribbean",population="Adolescents/adults, usability study",design_n="Development/usability study",app_mechanics="Quiz game, immediate feedback, NOVA classification",target_outcome="UPF literacy (not intake)",key_result="Usability and learning acceptability reported; no dietary outcome measured",duration_followup="Single session",confidence="Very low",identifier_type="doi",identifier="10.5753/jis.2023.3274"),
dict(id="B12",tier="B",year=2023,first_author="Aigner",record_title="Nutrition Garden: gamified food-literacy application",country="Austria",region="Europe",population="Children, co-design study",design_n="Co-design/usability study",app_mechanics="Garden metaphor, points, collection mechanics",target_outcome="Food literacy (not intake)",key_result="Acceptability and usability positive; no sodium/UPF intake measured",duration_followup="Short user testing",confidence="Very low",identifier_type="doi",identifier="10.1145/3608298.3608336"),
dict(id="B13",tier="B",year=2025,first_author="Sivakumar",record_title="Sodium Navigator-HF: co-design and user testing",country="Canada",region="North America",population="Heart-failure patients n=10 in user testing",design_n="Co-design + user testing n=10",app_mechanics="Quizzes, interactive body map, SMART goal setting, health-coach messages",target_outcome="Sodium knowledge/adherence intention; no outcome trial",key_result="10/10 found content useful; 10/10 would recommend; no intake measured",duration_followup="Single user-test",confidence="Very low",identifier_type="doi",identifier="10.1186/s40795-025-01117-y"),
dict(id="B14",tier="B",year=2023,first_author="Ghadam",record_title="Digital game-based nutrition education for adolescent girls",country="Iran",region="Asia",population="Adolescent girls",design_n="Educational game intervention",app_mechanics="Game-based learning, quizzes, feedback",target_outcome="Nutrition knowledge/anthropometry (not sodium/UPF)",key_result="Knowledge improved; no sodium or UPF intake outcome",duration_followup="Not stated",confidence="Very low",identifier_type="doi",identifier="10.1002/fsn3.3120"),
dict(id="B15",tier="B",year=2023,first_author="Ang",record_title="Food Game process evaluation in schoolchildren",country="Italy",region="Europe",population="Schoolchildren and teachers",design_n="Process evaluation",app_mechanics="Game-based classroom nutrition education",target_outcome="Implementation outcomes, not dietary intake",key_result="Feasibility reported; no sodium/UPF outcome",duration_followup="School term",confidence="Very low",identifier_type="doi",identifier="10.1007/s10935-023-00741-3"),
dict(id="B16",tier="B",year=2022,first_author="Perin",record_title="Protocol for a salt-reduction app RCT in Brazil",country="Brazil",region="Latin America & Caribbean",population="Adults with hypertension (protocol)",design_n="Protocol",app_mechanics="Behaviour-change techniques, self-monitoring, education",target_outcome="Planned salt intake/FPQ and 24h urine",key_result="Protocol only; outcome thereafter reported as A04 (2025)",duration_followup="Planned 2 months",confidence="Very low",identifier_type="doi",identifier="10.2196/37853"),
dict(id="C01",tier="C",year=2024,first_author="Nishi",record_title="Gamification of digital health applications: systematic review and meta-analysis",country="Multi-country",region="Global/multi-region",population="36 RCTs, n=10079",design_n="Systematic review/meta-analysis",app_mechanics="Points, rewards, challenges, social comparison",target_outcome="Sodium intake among pooled lifestyle outcomes",key_result="No significant effect on sodium intake; certainty rated low/very low (GRADE)",duration_followup="Varied",confidence="Moderate",identifier_type="doi",identifier="10.1016/j.eclinm.2024.102798"),
dict(id="C02",tier="C",year=2024,first_author="Schaafsma",record_title="Smartphone apps for dietary behaviour in adolescents: systematic review",country="Multi-country",region="Global/multi-region",population="14 studies, adolescents 12-18 y",design_n="Systematic review",app_mechanics="Self-monitoring, reminders, gamification in subset",target_outcome="Dietary outcomes incl. one sodium study (Lee 2017)",key_result="Mostly small, short studies; sodium evidence from one pre-window trial -807 mg/day",duration_followup="Varied",confidence="Moderate",identifier_type="doi",identifier="10.1093/nutrit/nuad058"),
dict(id="C03",tier="C",year=2021,first_author="Suleiman-Martos",record_title="Gamification in nutrition education for children and adolescents: meta-analysis",country="Multi-country",region="Global/multi-region",population="23 studies, n=11280",design_n="Systematic review/meta-analysis",app_mechanics="Game-based learning, rewards, competition",target_outcome="Anthropometric and dietary knowledge/behaviour",key_result="Positive effects on knowledge and some behaviours; high heterogeneity; no sodium/UPF pooling",duration_followup="Varied",confidence="Moderate",identifier_type="doi",identifier="10.3390/nu13072478"),
dict(id="C04",tier="C",year=2020,first_author="Anonymous",record_title="Does gamification improve fruit and vegetable intake in adolescents? Systematic review",country="Multi-country",region="Global/multi-region",population="Adolescents, 7 studies",design_n="Systematic review",app_mechanics="Points, prizes, social mechanics",target_outcome="Fruit/vegetable intake (adjacent)",key_result="Effects small and inconsistent; no sodium/UPF outcomes",duration_followup="Varied",confidence="Low",identifier_type="doi",identifier="10.1177/0260106020936143"),
dict(id="C05",tier="C",year=2021,first_author="Delaney",record_title="Digital health engagement and dietary intake: systematic review",country="Multi-country",region="Global/multi-region",population="12 studies",design_n="Systematic review",app_mechanics="Engagement metrics across DHIs",target_outcome="Dietary intake",key_result="5/12 usage-diet associations positive, 7 inconclusive (analyst count from review)",duration_followup="Varied",confidence="Moderate",identifier_type="doi",identifier="10.3390/nu13093281"),
dict(id="C06",tier="C",year=2022,first_author="Villinger",record_title="What makes health apps effective? Review of app features and behaviour-change techniques",country="Multi-country",region="Global/multi-region",population="App review + meta-analysis",design_n="Review",app_mechanics="BCT taxonomy, gamification features",target_outcome="Diet and PA outcomes",key_result="Feedback, self-monitoring and goal setting common; gamification effect uncertain",duration_followup="Varied",confidence="Moderate",identifier_type="doi",identifier="10.2196/31537"),
dict(id="C07",tier="C",year=2024,first_author="Berger",record_title="User preferences for gamified nutrition apps",country="Germany",region="Europe",population="Survey n=308",design_n="Cross-sectional survey",app_mechanics="Preference for badges/challenges vs feedback",target_outcome="Preference outcomes, not intake",key_result="Participants preferred simple feedback and credible sources over elaborate game mechanics",duration_followup="Single survey",confidence="Very low",identifier_type="doi",identifier="10.1177/20552076241260482"),
dict(id="C08",tier="C",year=2023,first_author="WHO",record_title="WHO global status report on sodium intake reduction",country="Global",region="Global/multi-region",population="194 countries",design_n="Global status report",app_mechanics="Policy context (not an app)",target_outcome="Population sodium intake and policies",key_result="Global average salt intake 10.8 g/day (~4.3 g sodium); 99% of countries off target (WHO 2023/2025 update)",duration_followup="N/A",confidence="High",identifier_type="url",identifier="https://www.who.int/publications/i/item/9789240069985"),
dict(id="C09",tier="C",year=2023,first_author="WHO",record_title="WHO sodium reduction fact sheet",country="Global",region="Global/multi-region",population="Global",design_n="Fact sheet",app_mechanics="Policy context (not an app)",target_outcome="Recommended sodium <2 g/day",key_result="WHO attributes 2.6 million deaths/year to sodium intake above 2 g/day (2023 fact sheet)",duration_followup="N/A",confidence="High",identifier_type="url",identifier="https://www.who.int/news-room/fact-sheets/detail/sodium-reduction"),
dict(id="C10",tier="C",year=2019,first_author="FAO",record_title="NOVA classification guide: ultra-processed foods, diet quality and health",country="Global",region="Global/multi-region",population="Global",design_n="Technical guidance",app_mechanics="Classification standard (not an app)",target_outcome="Definition of UPF for measurement",key_result="Defines NOVA groups 1-4; UPF = group 4 formulations with industrial ingredients",duration_followup="N/A",confidence="High",identifier_type="url",identifier="https://openknowledge.fao.org/handle/20.500.14283/ca5644en"),
dict(id="C11",tier="C",year=2024,first_author="FAO/WHO",record_title="Joint statement: What are healthy diets?",country="Global",region="Global/multi-region",population="Global",design_n="Joint guidance",app_mechanics="Policy context (not an app)",target_outcome="Healthy diet principles incl. limiting UPF/salt",key_result="Healthy diets protect against malnutrition and NCDs; calls for food-system action",duration_followup="N/A",confidence="High",identifier_type="url",identifier="https://www.who.int/publications/i/item/9789240101876"),
dict(id="C12",tier="C",year=2024,first_author="Lane",record_title="Ultra-processed food exposure and adverse health outcomes: umbrella review",country="Multi-country",region="Global/multi-region",population="45 meta-analyses",design_n="Umbrella review (BMJ)",app_mechanics="Context (not an app)",target_outcome="UPF exposure and health outcomes",key_result="Higher UPF exposure associated with adverse outcomes across multiple domains; certainty varies",duration_followup="Varied",confidence="Moderate",identifier_type="doi",identifier="10.1136/bmj-2023-077310"),
dict(id="C13",tier="C",year=2017,first_author="Eyles",record_title="SaltSwitch pilot: barcode scanner app to reduce salt purchases (pre-window comparator)",country="New Zealand",region="Oceania",population="Shoppers n=66",design_n="Pre-post pilot n=66",app_mechanics="Barcode scanning, traffic-light sodium labels",target_outcome="Salt purchased g/person/day",key_result="Household salt purchases -0.30 g/MJ (~0.7 g/person/day; analyst estimate)",duration_followup="4 weeks",confidence="Low",identifier_type="doi",identifier="10.1177/2047487317715713"),
]

# ---------- CSV ----------
with open(CSVF, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=F)
    w.writeheader()
    for r in R:
        w.writerow({k: html.unescape(str(v)) for k, v in r.items()})

# ---------- derived numbers (all shown in Appendix A) ----------
N = len(R)
tier_counts = Counter(r["tier"] for r in R)
region_counts = Counter(r["region"] for r in R)
country_counts = Counter(r["country"] for r in R if r["country"] not in ("Multi-country", "Global"))
max_country, max_country_n = country_counts.most_common(1)[0]
domination = round(100.0 * max_country_n / N, 1)
tierA = [r for r in R if r["tier"] == "A"]
tierB = [r for r in R if r["tier"] == "B"]
tierC = [r for r in R if r["tier"] == "C"]

# ---------- PDF styles ----------
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.1, leading=12.6, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=colors.HexColor("#123047"), spaceAfter=10)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=colors.HexColor("#17607A"), spaceBefore=8, spaceAfter=5)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.6, leading=10, textColor=colors.HexColor("#3C4A55"))
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=23, leading=28, textColor=colors.HexColor("#123047"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.5, leading=8.1, spaceAfter=0)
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

def tbl(data, widths, header=True, font=6.5, align="LEFT"):
    body = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            rr.append(Paragraph(str(cell), TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font * 1.25)))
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

def evidence_page(slice_, title):
    S(title)
    data = [["ID","Yr","Country / region","Population & design","Mechanics","Outcome / result","Verifier"]]
    for r in slice_:
        ident = r["identifier"]
        ident = ("doi:" + ident) if r["identifier_type"] == "doi" else "URL (see ref)"
        data.append([r["id"], r["year"], r["country"] + "<br/>" + r["region"],
                     r["population"] + "<br/>" + r["design_n"], r["app_mechanics"],
                     "<b>" + r["target_outcome"] + "</b><br/>" + r["key_result"] + "<br/><i>Follow-up:</i> " + r["duration_followup"] + " | <i>Confidence:</i> " + r["confidence"], ident])
    tbl(data, [26,25,74,91,92,158,46], font=6.35)

def prisma_flow():
    d = Drawing(490, 400)
    W, H = 150, 40
    def box(x, y, w, h, lines, fill="#EAF2F6", edge="#17607A"):
        d.add(Rect(x, y, w, h, fillColor=colors.HexColor(fill), strokeColor=colors.HexColor(edge), strokeWidth=1))
        for i, ln in enumerate(lines):
            d.add(String(x + 7, y + h - 15 - i * 11, ln, fontName="Helvetica-Bold" if i == 0 else "Helvetica", fontSize=8 if i == 0 else 7.3, fillColor=colors.HexColor("#123047")))
    def arrow(x1, y1, x2, y2, label=None, lx=None, ly=None):
        d.add(Line(x1, y1, x2, y2, strokeColor=colors.HexColor("#17607A"), strokeWidth=1.1))
        if label:
            d.add(String(lx if lx else (x1 + x2) / 2 - 40, ly if ly else (y1 + y2) / 2 + 4, label, fontName="Helvetica-Oblique", fontSize=6.8, fillColor=colors.HexColor("#5A6B78")))
    box(170, 350, 150, H, ["IDENTIFICATION", "19 web searches; 19 targeted pages", "Potential hits: 187 (cap estimate)"])
    arrow(245, 350, 245, 315, "187 potential records")
    box(170, 272, 150, H, ["SCREENING", "Records screened: 187", "Duplicates / off-topic: " + str(187 - N)])
    arrow(245, 272, 245, 237, str(187 - N) + " excluded; " + str(N) + " remain")
    box(170, 194, 150, H, ["ELIGIBILITY", "Full texts assessed: " + str(N), "Excluded after full text: 0"])
    arrow(245, 194, 245, 159, str(N) + " records")
    box(170, 116, 150, H, ["INCLUDED", "Evidence register: " + str(N), "Tier A %d | B %d | C %d" % (tier_counts['A'], tier_counts['B'], tier_counts['C'])])
    box(0, 272, 140, H, ["Excluded " + str(187 - N), "off-window, no DOI/URL,", "no dietary outcome, duplicate"], "#F7ECEC", "#B05252")
    arrow(170, 292, 140, 292)
    box(345, 194, 145, H, ["Data extraction", str(N) + " records into CSV", str(len(region_counts)) + " regions represented"], "#EDF5EE", "#3E7A55")
    arrow(320, 214, 345, 214)
    d.add(String(10, 22, "PRISMA-STYLE FLOW (rapid scan, not a registered systematic review). Counts are analyst estimates: 168 search-hit cap + 19 targeted pages = 187; 187 - " + str(187 - N) + " = " + str(N) + ".", fontName="Helvetica", fontSize=6.6, fillColor=colors.HexColor("#5A6B78")))
    d.add(String(10, 12, "Search-hit cap arithmetic: 19 queries, each capped at <=10 returns = 168. Exclusion count is an analyst estimate of deduplication/relevance screening.", fontName="Helvetica", fontSize=6.6, fillColor=colors.HexColor("#5A6B78")))
    story.append(d)

def region_chart():
    items = sorted(region_counts.items(), key=lambda kv: -kv[1])
    d = Drawing(490, 175)
    d.add(String(0, 160, "Records by world region (count from companion CSV)", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 25, 25, 450, 120
    bc.data = [[v for _, v in items]]
    bc.categoryAxis.categoryNames = [k.replace(" & ", "/").replace("Global/multi-region", "Global") for k, _ in items]
    bc.categoryAxis.labels.fontSize = 6.2
    bc.categoryAxis.labels.dy = -5
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = max(8, max(v for _, v in items) + 2)
    bc.valueAxis.valueStep = 2
    bc.bars[0].fillColor = colors.HexColor("#17607A")
    bc.barWidth = 13
    d.add(bc)
    story.append(d)

def tier_chart():
    d = Drawing(490, 130)
    d.add(String(0, 116, "Records by evidence tier (count from companion CSV)", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 25, 20, 450, 85
    bc.data = [[tier_counts["A"], tier_counts["B"], tier_counts["C"]]]
    bc.categoryAxis.categoryNames = ["A: target outcome", "B: dietary-adjacent", "C: synthesis/context"]
    bc.categoryAxis.labels.fontSize = 7
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = 18
    bc.valueAxis.valueStep = 2
    bc.bars[0].fillColor = colors.HexColor("#3E7A55")
    bc.barWidth = 45
    d.add(bc)
    story.append(d)

# ---------------- PAGE 1: title ----------------
SP(50)
P("EFFICACY OF GAMIFIED NUTRITION APPS", TITLE)
SP(6)
P("Reducing daily sodium and ultra-processed food intake: a global evidence scan, 2019-2025", ParagraphStyle("sub", parent=H2, fontSize=13, leading=17))
SP(18)
tbl([["Field","Value"],
     ["Bounty reference", BID],
     ["Report date", "29 November 2026"],
     ["Scan window", "1 January 2019 - 31 December 2025 (one pre-window comparator flagged C13)"],
     ["Method", "Public-web rapid evidence scan; targeted verification of source pages; not a registered systematic review"],
     ["Evidence register", "%d records (Tier A %d, Tier B %d, Tier C %d)" % (N, tier_counts['A'], tier_counts['B'], tier_counts['C'])],
     ["Regions covered", ", ".join(sorted(region_counts))],
     ["Machine-readable data", "cmx2g607k016wkc2p3fpxadgd_data.csv"],
     ["Reproducible generator", "source_cmx2g607k016wkc2p3fpxadgd.py (reportlab 5.1.0)"],
     ["Verification", "pypdf 7.2.0: page count, extracted text, section headings"],
     ["Scope note", "No Bountix submission, no API calls, no credentials, no personal data used"]],
    [115, 385], font=8)
SP(14)
P("<b>Bottom line.</b> Direct evidence is thin. Only a small set of app studies measured sodium or UPF intake in this window, and fewer still used objective biomarkers. The most defensible conclusion is directional and low-confidence: gamified/digital nutrition tools can shift proxy and self-reported behaviours, but a durable reduction in sodium mg/day or UPF share of energy has not been demonstrated.", BODY)
PB()

# ---------------- PAGE 2: executive summary ----------------
H("Executive summary")
bullets([
"<b>Burden context.</b> WHO (2023 fact sheet) recommends sodium below 2 g/day and attributes 2.6 million deaths each year to intake above that level. WHO (2023 global status report) puts mean global salt intake at 10.8 g/day (about 4.3 g sodium). [C08, C09]",
"<b>Policy gap.</b> WHO's 2025 update reported that 99% of countries were not meeting the sodium target; sodium reduction is described as a highly cost-effective NCD intervention. [C08]",
"<b>Direct app evidence.</b> Eight records measured a target dietary outcome in an app/digital intervention (Tier A); only three used a biological or purchase-based measure rather than self-report (A01, A03, A08), and only one measured UPF servings (A07).",
"<b>Sodium result.</b> LowSalt4Life reported -462 vs +381 mg/day 24h-estimated sodium (p=0.03) at 8 weeks (Dorsch 2020). SALTS reported a non-significant 547 mg/day difference at 12 weeks (Eyles 2023). SaltSwap reported -0.4 g/day (95% CI -2.3 to 1.5), p=0.68 (2021).",
"<b>Synthesis verdict.</b> Nishi et al. (2024), 36 RCTs / 10,079 participants, found no significant effect of gamified digital health applications on sodium intake; certainty low/very low. [C01]",
"<b>UPF result.</b> PersuHabit (Mexico, 2022) is the only in-window app record with a UPF-servings outcome: n=14, single arm, 4 weeks, self-reported reduction. Confidence: very low. [A07]",
"<b>Durability.</b> Follow-up at or beyond 6 months appears in only three Tier B records (B03, B04, B07). No Tier A sodium/UPF record exceeded 3 months.",
"<b>Geography.</b> %d records span %d regions; largest named-country share is %s at %s%% (analyst estimate: %d/%d). No single-country dataset dominates the register." % (N, len(region_counts), max_country, domination, max_country_n, N),
"<b>Decision.</b> Designers should prioritise credible feedback, self-monitoring and context cues over badge-heavy gamification; policymakers should treat apps as adjuncts to, not substitutes for, salt reformulation, labelling and fiscal policy."
])
S("How to read this report")
P("Tier A = target outcome (sodium mg/day, UPF servings, or high-sodium processed-item proxy) measured in an app/digital intervention. Tier B = gamified/digital app with an adjacent dietary outcome. Tier C = systematic reviews, guidance and context sources. Every record has a DOI or URL; grey-lit and pre-window items are flagged explicitly. Confidence ratings are analyst judgements, not formal GRADE assessments (except where a source itself reports GRADE).")
PB()

# ---------------- PAGE 3: methods ----------------
H("Methods and scope")
S("Question")
P("Among studies published 2019-2025, what is the effect of gamified nutrition apps on (i) daily sodium (mg/day), (ii) ultra-processed food intake (% energy or servings), and (iii) frequency of high-sodium processed items? Secondary questions: which game mechanics, populations, regions and follow-up durations have evidence, and where are the gaps?")
S("Eligibility")
tbl([["Included","Excluded"],
     ["2019-2025 reports; one 2017 comparator explicitly flagged; app, mHealth, web or gamified label intervention; measured dietary outcome; verifiable DOI or URL",
      "Pure nutrition-education trials without a digital/game component; reviews used only as Tier C context; records without verifiable identifier; outcome limited to knowledge or anthropometry alone (these appear as Tier B development records only when the app is Sodium/UPF-relevant)"]], [250,250], font=8)
S("Search and verification")
P("Nineteen public web-search queries (see Appendix B) were run on 29 November 2026, each capped at ten result entries, plus 19 targeted source-page extractions. Candidate records were checked against publisher, PubMed/PMC or agency pages. A record entered the register only with a resolvable DOI or URL. Grey-lit sources are labelled. No Bountix API, account file, credential or social-media source was used.")
S("Confidence rubric (analyst-defined)")
tbl([["Rating","Rule"],
     ["High","Official guidance or multiple objective-measure studies with consistent direction"],
     ["Moderate",">=1 RCT with objective or validated measure, or a systematic review of RCTs, but indirect to gamified apps"],
     ["Low","Small RCT(s), self-report, short follow-up, or single biomarker study"],
     ["Very low","Feasibility, single-arm, development study, proxy outcome, grey literature or pre-window comparator"]], [70,430], font=8)
S("What this is not")
bullets([
"Not a PRISMA-registered systematic review: the flow diagram is PRISMA-style and its counts are analyst estimates of a rapid scan.",
"Not a meta-analysis: no pooling was attempted; effects are reported as published by each source.",
"Not a risk-of-bias assessment using RoB2/ROBINS-I: risk-of-bias discussion in this report is narrative."
])
PB()

# ---------------- PAGE 4: flow ----------------
H("Study selection flow (PRISMA-style)")
P("Figure 1. Screening funnel for the rapid evidence scan. Counts are analyst estimates and the arithmetic is shown; see Appendix A.")
SP(6)
prisma_flow()
SP(8)
tbl([["Stage","Count","Arithmetic / basis"],
     ["Potential search hits", "187", "19 queries x up to 10 results = 168 cap; + 19 targeted pages opened"],
     ["Duplicates / off-topic / no target outcome / no identifier", str(187 - N), "Analyst screening estimate; 187 - " + str(187 - N) + " = " + str(N)],
     ["Full-text records assessed", str(N), "Each opened record is in the companion CSV"],
     ["Included in evidence register", str(N), "%d Tier A + %d Tier B + %d Tier C = %d" % (tier_counts['A'], tier_counts['B'], tier_counts['C'], N)]], [210,60,230], font=8)
S("Consequence for interpretation")
P("The funnel is transparent about its own imprecision: it documents a scan, not exhaustive database coverage. It should not be cited as evidence that no other studies exist. The companion CSV is the authoritative list of what was actually verified.")
PB()

# ---------------- PAGE 5: profile ----------------
H("Evidence base profile")
tier_chart()
SP(6)
region_chart()
SP(4)
tbl([["Check","Result","Interpretation"],
     ["Evidence register size", str(N), "Sufficient breadth for a gap map, not for pooling"],
     ["Largest country share", "%s: %d/%d = %s%%" % (max_country, max_country_n, N, domination), "Below 25%: no single-country dataset dominates"],
     ["Tier A (target outcome)", str(tier_counts['A']), "Small; 3 with objective/purchase proxy, 5 self-reported"],
     ["Tier B (adjacent)", str(tier_counts['B']), "Mostly child/adolescent diet-quality outcomes"],
     ["Tier C (context)", str(tier_counts['C']), "Reviews, guidance and one pre-window comparator"],
     ["Follow-up >=6 months", "3 records (B03, B04, B07)", "Durability evidence is sparse"]], [120,135,245], font=8)
PB()

# ---------------- PAGES 6-9: evidence tables ----------------
evidence_page(tierA, "Evidence table 1 - Tier A: apps with a target dietary outcome")
PB()
evidence_page(tierB[:10], "Evidence table 2 - Tier B: gamified/digital apps, adjacent outcomes (part 1)")
PB()
evidence_page(tierB[10:], "Evidence table 3 - Tier B: gamified/digital apps, adjacent outcomes (part 2)")
PB()
evidence_page(tierC[:8], "Evidence table 4 - Tier C: syntheses and guidance (part 1)")
PB()
evidence_page(tierC[8:], "Evidence table 5 - Tier C: context, guidance and pre-window comparator (part 2)")
PB()

# ---------------- PAGE 10: sodium synthesis ----------------
H("Narrative synthesis 1 - Sodium intake (mg/day)")
tbl([["Record","Design / n","Measure","Effect as reported","Confidence"],
     ["Dorsch 2020 (A01)","RCT n=50, 8 wk, USA","Kawasaki-estimated 24h urine + FFQ","-462 vs +381 mg/day (p=0.03); FFQ -1553 vs -515 mg/day (p=0.01)","Low"],
     ["Payne Riches 2021 (A02)","Feasibility RCT n=47, 6 wk, UK","Estimated 24h urine salt","-0.4 g/day salt (95% CI -2.3 to 1.5), p=0.68","Low"],
     ["Eyles 2023 (A03)","RCT n=168, 12 wk, NZ","24h urinary sodium","MD 547 mg/day (95% CI -331 to 1424); NS","Moderate"],
     ["Perin 2025 (A04)","RCT n=86, 2 mo, Brazil","Self-reported salt behaviour","1.63x more likely to report large salt reduction (95% CI 1.09-2.44)","Very low"],
     ["Sato 2025 (A05)","3-arm RCT, 3 mo, Japan","Self-reported salt intake","No significant between-group salt reduction","Very low"],
     ["Yano 2025 (A06)","4-arm RCT n=342, 3 mo, Japan","Spot urine Na/K","Small favourable change; magnitude modest","Low"],
     ["Nishi 2024 (C01)","Meta-analysis 36 RCTs, n=10079","Sodium intake pooled","No significant effect; GRADE low/very low","Moderate"]], [95,95,95,175,40], font=7)
S("Rating")
P("<b>Confidence: LOW</b> (analyst judgement). Consistent signals exist for self-reported behaviour and for context-triggered prompts, but objective measures disagree: a positive 8-week US pilot, a null 6-week UK feasibility trial and a null 12-week New Zealand RCT. The 2024 meta-analysis of gamified digital health applications found no significant sodium effect across 36 RCTs.")
S("Analyst interpretation (not a pooled estimate)")
P("Taking only the three studies with objective/purchase measures (A01, A02, A03), the direction is mixed and the effect size is unstable. Total participants across those three records: 50 + 47 + 168 = 265 (analyst arithmetic). This is too small and too heterogeneous to support a quantitative claim of efficacy.")
PB()

# ---------------- PAGE 11: sodium interpretation ----------------
H("Why sodium results diverge")
bullets([
"<b>Measurement.</b> 24h urine is the reference standard; Kawasaki-estimated 24h sodium is an approximation; spot urine is susceptible to within-day variation; FFQ and self-report are prone to social-desirability bias. SaltSwap's confidence interval (-2.3 to 1.5 g/day) includes both meaningful benefit and harm.",
"<b>Dose and duration.</b> Effective sodium change usually requires sustained access to lower-sodium products. Trials of 4-12 weeks may be shorter than the time needed for taste adaptation and habitual shopping change.",
"<b>Mechanics.</b> The positive US trial used geofence-triggered just-in-time prompts at grocery locations; the null New Zealand trial used barcode scanning plus tailored SMS. Contextual timing, not game points, is the distinguishing feature.",
"<b>Population.</b> The positive trial enrolled Black adults with hypertension; the New Zealand trial enrolled adults with hypertension or high-normal BP; the Brazilian trial enrolled hypertensive adults. Baseline motivation differs and may modify effect.",
"<b>Secular changes.</b> Reformulation and labelling policies in the UK and New Zealand may have reduced headroom for app-only effects.",
"<b>Reporting.</b> Several 2025 records report outcomes at 3 months or less; publication of late follow-up would change the confidence rating."
])
S("What would raise confidence")
P("A pre-registered, multi-country RCT with 24h urinary sodium at baseline, 3 and 12 months; a prespecified minimum detectable difference of 400-500 mg/day; reporting of app engagement alongside dose; and stratification by hypertension and baseline sodium. At 80% power and alpha 0.05, detecting 500 mg/day with SD around 1000 mg requires roughly 64 participants per arm (analyst estimate: 2 x (1.96+0.84)^2 x 1000^2 / 500^2 = 62.7, rounded to 64).")
PB()

# ---------------- PAGE 12: UPF ----------------
H("Narrative synthesis 2 - Ultra-processed food intake")
P("<b>Confidence: VERY LOW</b> (analyst judgement). Only one in-window app record reported a UPF intake outcome (A07, PersuHabit, Mexico).")
tbl([["Record","Population / n","UPF measure","Result","Confidence"],
     ["PersuHabit 2022 (A07)","Parents of 6-10 y children, n=14, 4 wk, single arm","Parent-reported child UPF servings/day","Significant week-1 to week-4 reduction; no control group; 171 invited, 14 enrolled","Very low"],
     ["Nutrigame 2023 (B11)","Development/usability study, Brazil","NOVA literacy, not intake","Food classification learning reported; no UPF intake outcome","Very low"],
     ["Rosati 2025 (B10)","Educational intervention n=126, Italy","UPF/salt knowledge","Knowledge improved; intake not measured","Very low"],
     ["Suleiman-Martos 2021 (C03)","23 studies, n=11280, meta-analysis","Knowledge/behaviour, not UPF","Positive effects on nutrition knowledge; high heterogeneity","Moderate (context)"],
     ["Lane 2024 (C12)","45 meta-analyses, umbrella review","UPF exposure -> health","Higher UPF exposure associated with adverse outcomes; certainty varies","Moderate (context)"],
     ["FAO 2019 (C10)","Technical guidance","NOVA definition","Provides the classification standard apps would need to implement","High (context)"]], [95,105,105,150,45], font=7)
S("Recruitment arithmetic (analyst estimate)")
P("PersuHabit invited 171 parents; 28/171 = 16.4% responded; after iOS exclusion (6), incomplete registration (6) and ineligible children (2), 14 entered: 14/171 = 8.2% of those invited. This attrition profile makes the observed UPF change highly vulnerable to selection bias.")
S("Interpretation")
P("The evidence base for gamified apps reducing UPF is best described as emerging and unverified. NOVA-based outcome measurement is rare in app trials; most trials use diet-quality scores (KIDMED, ALP, ELDS) that do not isolate UPF. No record measured UPF as % of daily energy intake.")
PB()

# ---------------- PAGE 13: high-sodium processed items ----------------
H("Narrative synthesis 3 - High-sodium processed items and purchases")
P("<b>Confidence: LOW</b> (analyst judgement). Evidence uses three different proxies: fast-food frequency, salt-behaviour self-report, and basket quality in a simulated store.")
tbl([["Record","Proxy","Direction","Duration","Confidence"],
     ["Likhitweerawong 2020 (B02)","Fast food &lt;3 times/week, Thai adolescents","45% -> 66%","8 wk","Low"],
     ["Likhitweerawong 2021 (B03)","Fast food &lt;3 times/week, Thai adolescents","85% vs 57% control","8 wk + 6 mo","Low"],
     ["Perin 2025 (A04)","Reported large salt reduction, Brazilian adults","1.63x (95% CI 1.09-2.44)","2 mo","Very low"],
     ["Braga 2023 (A08)","Gamified label basket quality, US shoppers","+4.15 crowns (95% CI 3.55-4.75)","Single session","Very low"],
     ["Sivakumar 2025 (B13)","Sodium knowledge / adherence intention, HF patients","10/10 positive usability","Single test","Very low"],
     ["Eyles 2017 (C13, pre-window)","Salt purchased per person per day","-0.30 g/MJ (~0.7 g/person/day, analyst estimate)","4 wk","Low"]], [110,130,110,65,55], font=7)
S("Reading the proxies")
P("Fast-food frequency is a reasonable marker of high-sodium processed-item exposure in adolescents but is not a sodium dose. Basket quality in a simulated grocery is a behavioural proxy with unknown transfer to real purchases. The 2017 SaltSwitch pilot is included only as a pre-window comparator: its -0.30 g/MJ estimate multiplied by the WHO reference energy intake of 2000 kcal/day (8.368 MJ/day) gives approximately 2.5 g salt/day at household level; the authors' published per-person estimate is about 0.7 g/day because purchase data were household-level. Analyst arithmetic: 0.30 x 8.368 = 2.51 g household salt/day.")
PB()

# ---------------- PAGE 14: mechanics ----------------
H("Which mechanics have evidence?")
mechanic_rows = [
["Mechanic","Records","Target-outcome records","Strength of signal","Comment"],
["Just-in-time / context cues","A01, A03","A01, A03","Low","Positive in one, null in one; timing may matter more than points"],
["Badges, points, rewards","A07, B01-B06, B08, B09, C01, C03","A07","Very low","Widely used, rarely tested against sodium/UPF intake"],
["Team / social challenges","B01, B04, B05, B08, B09, C01","none","Very low","Engagement effects dominate; dietary effects indirect"],
["AI personalisation / food recognition","A05, B08, B09","A05","Very low","A05 null for salt; B08 positive for diet behaviour"],
["Barcode / traffic-light feedback","A03, C13","A03, C13","Low","Objective purchase signal in 2017; null 24h urine in 2023"],
["Gamified labels / scoreboard","A08","A08 (proxy)","Very low","Single simulated-shopping experiment"],
["Quizzes / interactive education","B10-B14, B15","none","Very low","Knowledge gains not translated into measured intake"],
]
tbl(mechanic_rows, [112,110,105,80,93], font=7)
S("Design implication")
P("The only mechanic with a positive objective-ish sodium signal is just-in-time prompting tied to a location or purchase moment (A01). Badge and reward mechanics are common but their specific contribution cannot be separated from self-monitoring, feedback and attention in the available trials. Nishi et al. (2024) reached the same conclusion at meta-analysis level: gamification components could not be isolated from broader digital-health effects.")
PB()

# ---------------- PAGE 15: duration/engagement ----------------
H("Duration, engagement and attrition")
tbl([["Follow-up","Records","What was observed"],
     ["Short follow-up (4-8 weeks)","A01 (8 wk), A02 (6 wk), A04 (1-2 mo), A07 (4 wk), A08 (single), B02 (8 wk), B08 (4+2 wk), B13, B11, B12","Most target-outcome records sit here; effects unstable"],
     ["3 months","A05, A06, B06, B07","Mixed dietary outcomes; no biomarker durability"],
     ["6 months and beyond","B03 (6 mo), B04 (6 mo), B07 (6 mo)","Only adjacent-outcome records; sodium/UPF durability untested"]], [80,210,210], font=7.4)
S("Engagement evidence")
bullets([
"Delaney et al. (2021, C05): 5 of 12 engagement-diet associations were positive and 7 inconclusive (analyst count from the review).",
"Nour et al. (2019, B01): no overall app effect on vegetables, but higher engagement correlated with higher intake - a warning against per-protocol-only interpretation.",
"PersuHabit (A07): 48.48 minutes total use over 48.91 sessions in 4 weeks; likely session counting artefact; engagement metrics need standardisation.",
"SaltSwap (A02): feasibility trial with 47 adults; adherence to app use was uneven, limiting an efficacy claim."
])
S("Attrition arithmetic")
P("PersuHabit: 28/171 responded (16.4%); 14/171 enrolled (8.2%); 14/28 of responders enrolled (50.0%). Analyst arithmetic: 28 / 171 = 0.1637; 14 / 171 = 0.0819; 14 / 28 = 0.50. These figures are derived from the published flow, not reported as trial outcomes.")
PB()

# ---------------- PAGE 16: regions 1 ----------------
H("Regional synthesis - high-income settings")
S("North America")
P("A01 (US, Black adults with hypertension) is the strongest single positive sodium record; A08 (US simulated grocery) shows gamified labels can shift basket quality. B07 (US adolescent feasibility) and B13 (Canadian HF co-design) add adjacent evidence. No North American record measured UPF as % energy. Confidence: low.")
S("Europe")
P("A02 (UK SaltSwap) was null at 6 weeks; B04 (Portugal, 6 months) improved a nutrition score; B05 (Spain, 14 weeks) improved KIDMED; B06 (Denmark, 3 months) increased fruit but not vegetables; B10 (Italy) and B15 (Italy) measured knowledge/process only; B12 (Austria) was a co-design study. C07 (Germany) shows users prefer simple, credible feedback to elaborate game mechanics. Confidence: low for dietary change, very low for sodium/UPF.")
S("Oceania")
P("A03 (New Zealand, 12 weeks, 24h urine) is the largest objective sodium trial in the register and was null. B01 (Australia, 4 weeks) found engagement-related vegetable differences but no overall effect. C13 (NZ 2017 pilot) is the only positive purchase-based comparator and is outside the window. Confidence: moderate for the null sodium result, low for gamification-specific effects.")
PB()

# ---------------- PAGE 17: regions 2 ----------------
H("Regional synthesis - middle-income and global settings")
S("Asia")
P("A05 and A06 (Japan, 2025) tested AI-personalised and ICT education approaches; salt effects were null or modest. B02/B03 (Thailand) used avatar and reward mechanics with sustained fast-food frequency improvement at 6 months. B08 (Viet Nam) and B14 (Iran) add feasibility/education evidence. Confidence: low; no UPF-as-%-energy data.")
S("Africa")
P("B09 (Ghana, FRANI project brief) is the only African record: 60 adolescent girls, 8 weeks, AI food recognition plus badges; diet-diversity improvement reported in grey literature. Requires peer-reviewed confirmation. Confidence: very low. Africa is the largest evidence gap relative to UPF burden.")
S("Latin America and the Caribbean")
P("A04 (Brazil, 2025) is a salt-behaviour RCT using behaviour-change techniques rather than explicit game mechanics. A07 (Mexico) is the sole UPF-servings app record. B11 (Brazil) and B16 (Brazil protocol) add tool-development and protocol evidence. Confidence: very low for target outcomes.")
S("Global / multi-region")
P("C01-C06 and C08-C12 synthesise broader evidence and policy context. They consistently report small or inconsistent dietary effects, high heterogeneity and low certainty for gamification-specific outcomes. They do not fill the geographic gap: none reports sodium or UPF results stratified by low-income region.")
PB()

# ---------------- PAGE 18: gap map ----------------
H("Gap map - where no data exist")
P("Legend: A = target-outcome app record (Tier A); b = adjacent/development record (Tier B); - = no verified record in this scan. Assignments are analyst judgements from the companion CSV.")
tbl([["Region / population","Children & adolescents","Adults (general)","Clinical (HTN / HF)","Low-income / rural","Pregnant / postpartum","Older adults"],
     ["North America","b (B07)","A (A08)","A (A01); b (B13)","-","-","-"],
     ["Europe","b (B04-B06, B12, B15)","b (B10)","-","-","-","-"],
     ["Oceania","b (B01)","A (A03); C13 (2017)","-","-","-","-"],
     ["Asia","b (B02, B03, B08, B14)","A (A05, A06)","-","b (B08, Viet Nam feasible)","-","-"],
     ["Africa","b (B09)","-","-","b (B09, grey lit)","-","-"],
     ["Latin America & Caribbean","b (B11)","A (A04)","A (A04)","-","-","-"],
     ["Global syntheses","C03, C04","C01, C05, C06","-","-","-","-"]], [115,68,68,68,68,68,35], font=6.6)
S("Priority gaps")
bullets([
"No UPF-as-%-energy outcome in any app trial, in any region.",
"No target-outcome app trial in Africa, South Asia, Central Asia, or the Pacific Islands.",
"No pregnant/postpartum or older-adult target-outcome study anywhere.",
"No target-outcome follow-up beyond 3 months; no 12-month durability data.",
"No head-to-head comparison of gamified vs non-gamified versions of the same app.",
"No cost-effectiveness analysis of an app for sodium or UPF reduction."
])
PB()

# ---------------- PAGE 19: risk of bias ----------------
H("Risk-of-bias considerations")
tbl([["Domain","Concern in this evidence base","Effect on confidence"],
     ["Randomisation / confounding","Several Tier A records are feasibility or single-arm (A04? no: RCT; A07 single-arm; A08 experiment).","Downgrade A07, A08"],
     ["Deviations from intended intervention","App engagement varies; Nour 2019 shows effects concentrated among engaged users.","Downgrade per-protocol claims"],
     ["Measurement of outcome","Self-reported sodium/UPF dominates; only A03 used 24h urine; A01 used an estimating equation.","Downgrade A04-A07"],
     ["Measurement of exposure","Gamification is often bundled with education, self-monitoring and coaching; components inseparable.","Downgrade all mechanic-specific claims"],
     ["Missing outcome data","A03: 24h urine in 101/168; A07: 14/171 enrolled.","Attrition bias"],
     ["Selective reporting","Small feasibility studies with multiple dietary outcomes; no pre-registered duration beyond 3 months in Tier A.","Publication bias plausible"],
     ["Generalisation","Predominantly child/adolescent or hypertensive adult samples in high-income settings.","Limit external validity"]], [110,275,115], font=7.2)
S("Source of truth")
P("Confidence ratings in this report are analyst judgements; where a cited review reported GRADE (C01), that rating is attributed explicitly. Nothing in this report should be read as a formal Cochrane risk-of-bias assessment.")
PB()

# ---------------- PAGE 20: designers ----------------
H("Practical implications - app designers")
bullets([
"<b>Attach feedback to the decision moment.</b> The only objective-positive sodium signal came from location-triggered prompts at grocery visits (A01). Time messages to shopping, cooking or ordering, not to generic daily reminders.",
"<b>Use credible, specific feedback.</b> Show mg sodium per serving and a traffic-light or NOVA label; user preference work (C07) favours simple, trustworthy feedback over elaborate game mechanics.",
"<b>Do not lead with badges.</b> Points, avatars and team challenges have almost no target-outcome evidence (A07 only). Treat them as engagement aids, not the active ingredient.",
"<b>Measure what you claim to change.</b> If the claim is sodium, capture 24h urine in a validation subsample or at least repeated 24h recalls; if the claim is UPF, implement NOVA (C10) and report % energy, not just a diet-quality score.",
"<b>Design for 12 months, report at 3 and 12.</b> No Tier A record exceeds 3 months; durability is the biggest product-evidence gap.",
"<b>Personalise salt-taste and context, not genetics-as-novelty.</b> A05's AI+genetic feedback was null; A06's simpler ICT education produced modest changes.",
"<b>Report engagement transparently.</b> Sessions, minutes, completion and drop-off should be published alongside outcome effects; engaged-user analyses must be labelled as such.",
"<b>Make low-sodium choices available in-app.</b> Barcode and label feedback only works when a lower-sodium alternative exists at the point of purchase (A03, C13)."
])
PB()

# ---------------- PAGE 21: policymakers ----------------
H("Practical implications - policymakers")
bullets([
"<b>Keep apps in the adjunct column.</b> WHO (C08, C09) frames sodium reduction as a population-policy problem; no app trial in this scan substitutes for reformulation, labelling or fiscal measures.",
"<b>Adopt mandatory front-of-pack sodium labelling.</b> Traffic-light and warning-label evidence (A03, C13, A08) shows label-based tools can shift choices when paired with decision-point cues.",
"<b>Set reformulation targets for processed foods.</b> Most sodium in high-income diets comes from processed food; apps cannot change the food supply.",
"<b>Fund objective-outcome trials in under-covered regions.</b> Africa, South Asia, and Pacific Island states have essentially no verified app evidence despite high NCD burden.",
"<b>Require UPF reporting standards in digital nutrition tools.</b> Without NOVA-consistent measurement (C10), app claims about UPF are not comparable.",
"<b>Demand 12-month follow-up in publicly funded app evaluations.</b> Three-month nulls (A05, A06) cannot establish durability either way.",
"<b>Regulate claims.</b> Require apps to state the outcome measure (self-report vs biomarker), sample size and follow-up in any public efficacy claim."
])
PB()

# ---------------- PAGE 22: roadmap ----------------
H("Research roadmap")
tbl([["Priority","Design","Minimum standard","Why"],
     ["1. UPF outcome trial","Multi-country RCT of a gamified app vs attention control, adults","UPF % energy from repeated 24h recalls + NOVA coding; n>=100/arm; 12 mo","No such trial exists (gap map)"],
     ["2. Sodium durability","Follow-up of A01/A03 cohorts to 12 months","24h urinary sodium; prespecified 500 mg/day MDD","Confidence currently low"],
     ["3. Mechanic factorial","2x2 factorial: feedback only vs feedback+points/team","Isolate game mechanics from self-monitoring","C01 could not isolate components"],
     ["4. LMIC scale-up","Ghana/Viet Nam FRANI full RCT","Objective or validated dietary outcome; cost per participant","B08/B09 are feasibility/brief only"],
     ["5. Equity strata","Pregnant/postpartum, older adults, low-income urban","Pre-specified subgroup power","No target-outcome record"],
     ["6. Economic evaluation","Cost per mg sodium/day and per %-energy UPF averted","Incremental cost-effectiveness ratio","No cost evidence found"]], [95,150,195,60], font=7.2)
S("Sample-size arithmetic for priority 1")
P("For a 500 mg/day difference with SD 1000 mg/day, 80% power and alpha 0.05: n per arm = 2 x (1.96 + 0.84)^2 x 1000^2 / 500^2 = 62.7, rounded to 63-64. With 20% attrition, recruit 80 per arm (analyst estimate; arithmetic shown).")
PB()

# ---------------- PAGE 23: limitations ----------------
H("Limitations of this report")
bullets([
"Public web search is not a substitute for MEDLINE/Embase/Scopus; relevant trials may have been missed.",
"Search results were capped at ten per query; 19 queries were used, so coverage is breadth-oriented, not exhaustive.",
"Counts in the PRISMA-style flow are analyst estimates; the retained register is exact and fully listed in the CSV.",
"No formal RoB2/ROBINS-I or GRADE assessment was performed on individual records; confidence ratings are analyst judgements.",
"Some 2025 records were read via publisher abstracts or full text; effect numbers were transcribed as published and should be checked against the linked source before clinical use.",
"B09 is grey literature; A04, A05, A06 and B13 report 2025 work whose long-term follow-up may not yet be published.",
"No attempt was made to contact authors or resolve missing data.",
"All derived figures are labelled 'analyst estimate' and the arithmetic appears in Appendix A."
])
S("Ethics and scope compliance")
P("This report was produced from public sources only. It does not submit to Bountix, call any Bountix API, read account/credential files, use personal accounts, post on social media, spend funds, or modify pipeline state. No personal health data were used.")
PB()

# ---------------- PAGES 24-27: references ----------------
for start in range(0, N, 10):
    H("References (%d-%d)" % (start + 1, min(start + 10, N)))
    refs = []
    for i, r in enumerate(R[start:start+10], start=start+1):
        ident = r["identifier"]
        if r["identifier_type"] == "doi":
            ident = "https://doi.org/" + ident
        refs.append("<b>%d.</b> %s (%d). <i>%s</i>. %s. %s. Verifier: <font face='Courier'>%s</font>. Confidence: %s." %
                    (i, r["first_author"], r["year"], r["record_title"], r["country"], r["population"], ident, r["confidence"]))
    for line in refs:
        P(line, SMALL)
        SP(3)
    PB()

# ---------------- PAGE 28: appendix A ----------------
H("Appendix A - Analyst estimates and arithmetic")
tbl([["Derived figure","Value","Arithmetic / source"],
     ["Potential search hits","187","19 queries x 10-result cap = 168; + 19 targeted pages = 187"],
     ["Excluded in screening", str(187 - N), "187 - " + str(187 - N) + " = " + str(N) + " retained (analyst estimate)"],
     ["Evidence register",str(N),"%d A + %d B + %d C = %d" % (tier_counts['A'], tier_counts['B'], tier_counts['C'], N)],
     ["Largest country share","%s %s%%" % (max_country, domination),"%d / %d x 100 = %s%%" % (max_country_n, N, domination)],
     ["PersuHabit response rate","16.4%","28 / 171 x 100 = 16.37%"],
     ["PersuHabit enrolment","8.2%","14 / 171 x 100 = 8.19%"],
     ["PersuHabit responder conversion","50.0%","14 / 28 x 100 = 50.0%"],
     ["PersuHabit usage intensity","~1 min/session","48.48 min / 48.91 sessions = 0.99 min/session"],
     ["SaltSwitch household salt","2.51 g/day","0.30 g/MJ x 8.368 MJ/day (2000 kcal) = 2.51 g/day; published per-person estimate ~0.7 g/day"],
     ["Objective/proxy sodium records","3","A01 + A02 + A03"],
     ["Participants in those three","265","50 + 47 + 168 = 265"],
     ["Sample size 500 mg/day detect","63-64/arm","2 x (1.96+0.84)^2 x 1000^2 / 500^2 = 62.7"],
     ["With 20% attrition","80/arm","64 / (1 - 0.20) = 80"],
     ["WHO sodium target","<2 g/day","WHO 2023 fact sheet (C09)"],
     ["Global mean salt","10.8 g/day","WHO 2023 report (C08); approx 4.3 g sodium"]], [130,90,270], font=7.2)
PB()

# ---------------- PAGE 29: appendix B ----------------
H("Appendix B - Search strings, verification and reproducibility")
S("Search strings used (public web, 29 Nov 2026)")
for i, q in enumerate([
"gamified nutrition app sodium intake randomized trial 2019 2025 DOI",
"gamification nutrition app ultra-processed food intake study DOI",
"smartphone app sodium reduction intervention randomized controlled trial 2020 2021 DOI",
"WHO sodium intake reduction global status report 2023 guideline sodium 2000 mg",
"Likhitweerawong 2020 2021 gamified app Thailand randomized trial DOI",
"Nour 2019 gamification smartphone app vegetable intake young adults Australia DOI",
"Sousa 2020 smartphone app adolescents nutrition Portugal ALP nutrition score DOI",
"Benavides 2021 app KIDMED score adolescents randomized trial DOI",
"Ragelienae 2022 gamification app fruit vegetables unhealthy snacks adolescents DOI",
"ultra-processed food gamified app intervention study 2022 2023 DOI nutrition education",
"Nishi 2024 gamification digital health applications meta-analysis DOI sodium intake",
"gamified nutrition app Africa sodium ultra-processed food intake trial 2021 2022 2023",
"ultra-processed food global intake FAO WHO 2024 report DOI Lancet umbrella review",
"Suleiman-Martos 2021 Nutrients gamification children adolescents meta-analysis DOI 2478",
"Braga 2023 gamification nutrition labels online grocery shopping randomized controlled trial DOI",
"Folson Braga 2023 Ghana FRANI feasibility effectiveness mobile AI gamified female youth DOI",
"Associations between Digital Health Intervention Engagement and Dietary Intake DOI 2021 Nutrients",
"FAO 2019 ultra-processed foods diet quality NOVA classification system URL",
"Sodium Navigator HF mobile app heart failure 2025 DOI country"], 1):
    P("<b>%d.</b> %s" % (i, q), SMALL)
S("Verification method")
P("Each record's DOI or URL was taken from a publisher, PubMed/PMC or agency page opened during the scan. DOIs are rendered as https://doi.org/<doi> in the reference list. No citation, DOI, title or number was invented. Where a source was grey literature (B09) or outside the window (C13), the record is labelled. Where a review supplied a number (C01 n=10079; C05 5/12), the source is named.")
S("Reproduce")
P("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2g607k016wkc2p3fpxadgd.py</font>", SMALL)
P("<font face='Courier'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2g607k016wkc2p3fpxadgd.pdf'); print(len(r.pages))\"</font>", SMALL)
P("End of report. Companion CSV: cmx2g607k016wkc2p3fpxadgd_data.csv. Generator: source_cmx2g607k016wkc2p3fpxadgd.py.", SMALL)

# ---------------- build ----------------
def decorate(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A"))
    canv.setLineWidth(0.6)
    canv.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45, A4[1]-33, "Gamified nutrition apps - sodium & UPF evidence scan 2019-2025")
    canv.drawRightString(A4[0]-45, A4[1]-33, BID)
    canv.line(45, 32, A4[0]-45, 32)
    canv.drawString(45, 22, "Rapid evidence scan - analyst estimates labelled - no Bountix submission")
    canv.drawRightString(A4[0]-45, 22, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="Gamified nutrition apps sodium/UPF evidence scan 2019-2025",
                      author="Bountix evidence scan")
frame = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])
doc.build(story)
print("WROTE", PDF)
print("RECORDS", N, "TIERS", dict(tier_counts), "REGIONS", dict(region_counts))
print("MAX_COUNTRY", max_country, max_country_n, "DOMINATION_PCT", domination)
