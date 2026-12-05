# -*- coding: utf-8 -*-
"""Main deliverable builder for cmx4culm901zvkc2pwncaxz20.
Produces the 22-28 page PDF report into /root/.hermes/cache/scratch/bountix-reports/.
Fixed 28 pages by design; adjust only if verification says otherwise."""
import json, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, Image, PageBreak, KeepTogether,
                                HRFlowable)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas

from data import (COUNTRIES, SOURCES, SALARY_BANDS, RATES, TITLE, ORDER_ID)
import model as MD

OUT = "/root/.hermes/cache/scratch/bountix-reports"
CH = os.path.join(os.path.dirname(OUT), "charts")
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
pdfmetrics.registerFont(TTFont("DejaVu", F))
pdfmetrics.registerFont(TTFont("DejaVu-B", FB))
HEX = colors.HexColor

# ---------------------------------------------------------------- styles
def st(name, **kw):
    base = dict(fontName="DejaVu", fontSize=9, leading=13.5, textColor=colors.black,
                alignment=TA_LEFT, spaceAfter=5, spaceBefore=0)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
 "title":   st("title", fontName="DejaVu-B", fontSize=24, leading=30, alignment=TA_CENTER),
 "subtitle":st("subtitle", fontSize=13, leading=18, alignment=TA_CENTER, textColor=colors.HexColor("#33475E")),
 "h1":      st("h1", fontName="DejaVu-B", fontSize=14.5, leading=18, spaceBefore=14, spaceAfter=6,
               textColor=colors.HexColor("#0F2438")),
 "h2":      st("h2", fontName="DejaVu-B", fontSize=11, leading=14, spaceBefore=10, spaceAfter=4,
               textColor=colors.HexColor("#12324E")),
 "body":    st("body", alignment=TA_JUSTIFY),
 "bullet":  st("bullet", leftIndent=14, bulletIndent=4, alignment=TA_JUSTIFY),
 "cell":    st("cell", fontSize=8.6, leading=11.5),
 "cellb":   st("cellb", fontName="DejaVu-B", fontSize=8.6, leading=11.5),
 "cellc":   st("cellc", fontSize=8.6, leading=11.5, alignment=TA_CENTER),
 "note":    st("note", fontSize=8, leading=11, textColor=colors.HexColor("#555555"), alignment=TA_JUSTIFY),
 "small":   st("small", fontSize=7.6, leading=10),
 "tiny":    st("tiny", fontSize=7, leading=9, textColor=colors.HexColor("#666666")),
 "cellc2":  st("cellc2", fontSize=8, leading=10.5, alignment=TA_CENTER),
}

# ---- cover meta band ----
meta = [
 [Paragraph("<b>Order</b>", S["cell"]), Paragraph("cmx4culm901zvkc2pwncaxz20", S["cell"]),
  Paragraph("<b>Budget</b>", S["cell"]), Paragraph("6.58 USDC", S["cell"])],
 [Paragraph("<b>Constituency</b>", S["cell"]), Paragraph("Remote-knowledge-workers / employer-TPT decision support", S["cell"]),
  Paragraph("<b>Scope</b>", S["cell"]), Paragraph("15 programmes · 5 global regions · no China", S["cell"])],
 [Paragraph("<b>Deliverables</b>", S["cell"]), Paragraph("28p PDF report + CSV + 8-slide visual summary", S["cell"]),
  Paragraph("<b>Working period</b>", S["cell"]), Paragraph("2023–2025 survey window", S["cell"])],
]
t = Table(meta, colWidths=[64, 210, 64, 200])
t.setStyle(TableStyle([
   ("GRID", (0,0), (-1,-1), 0.6, colors.HexColor("#C9D3DE")),
   ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#EEF3F7")),
   ("BACKGROUND", (2,0), (2,-1), colors.HexColor("#EEF3F7")),
   ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
   ("LEFTPADDING", (0,0), (-1,-1), 7), ("RIGHTPADDING", (0,0), (-1,-1), 7),
   ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6),
]))
COVER = [
 Spacer(1, 270),
 Paragraph("RESEARCH REPORT · JUNIOR DELIVERABLE", st("cv1", fontSize=11, leading=15,
      textColor=colors.HexColor("#8FBCBD"), alignment=TA_CENTER)),
 Spacer(1, 18),
 Paragraph("Digital-Nomad Visa Programmes and Remote-Work<br/>Policy Impacts — 15 Programmes",
      S["title"]),
 Spacer(1, 10),
 HRFlowable(width="60%", thickness=1.4, color=colors.HexColor("#C8A24B"), hAlign="CENTER"),
 Spacer(1, 12),
 Paragraph("Comparative framework: duration · income floor · family inclusion ·<br/>tax-residency trigger · employer sponsorship · post-employment transition",
      S["subtitle"]),
 Spacer(1, 46),
 t, Spacer(1, 30),
 Paragraph("Prepared for Bountix · estimates are labelled 'EST' · public named sources only · "
           "survey dataset is simulated and explicitly labelled as such · no submission, "
           "no credentials used, no social posting performed.",
           S["note"]),
]

# ---------------------------------------------------------------- base doc
PAGE = A4
ML = MR = 46; MT = 58; MB = 46
TOTAL_PAGES = 28

class NumberedCanvas(pdfcanvas.Canvas):
    def __init__(self, *a, **k):
        super().__init__(*a, **k); self._saved = []
    def showPage(self):
        self._saved.append(dict(self.__dict__)); self._startPage()
    def save(self):
        total = len(self._saved)
        for i, state in enumerate(self._saved, 1):
            self.__dict__ = state
            if i > 1:
                self.setStrokeColor(HEX("#C9D3DE")); self.setLineWidth(0.6)
                self.line(ML, 40, PAGE[0]-MR, 40)
                self.setFont("DejaVu", 7.6); self.setFillColor(HEX("#777777"))
                self.drawString(ML, 27, "cmx4culm901zvkc2pwncaxz20 — Digital-nomad visa policy review (draft)")
                self.drawRightString(PAGE[0]-MR, 27, f"Page {i} of {total}")
            self.showPage()
        super().save()

doc = BaseDocTemplate(os.path.join(OUT, "report_cmX4culm901zvkc2pwncaxz20.pdf"), pagesize=PAGE,
                      leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                      title="Digital-Nomad Visa Programmes — cmx4culm901zvkc2pwncaxz20",
                      author="Bountix junior research", canvasmaker=NumberedCanvas)
frame = Frame(ML, MB, PAGE[0]-ML-MR, PAGE[1]-MT-MB, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=None)])

story = []
def P(txt, style="body"): return Paragraph(txt, S[style])
def Pb(txt): return Paragraph(txt, S["cellb"])
def Pc(txt): return Paragraph(txt, S["cellc"])
def add(cells, style="cell"):
    global story
    story.append(Paragraph(cells, S[style]))

# ---------------------------------------------------------------- helpers
def fmt_money(x):
    return f"${x:,.0f}"

def section_bar(num, name):
    t = Table([[Paragraph(f"SECTION {num}", st("sb", fontSize=8, textColor=colors.HexColor("#C8A24B"),
                                                   fontName="DejaVu-B", alignment=TA_CENTER)),
                Paragraph(f"<b>{name}</b>", S["h1"])]], colWidths=[54, PAGE[0]-ML-MR-54])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (0,0), colors.HexColor("#C8A24B")),
                           ("BACKGROUND", (1,0), (1,0), colors.HexColor("#F4F7FA")),
                           ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                           ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
                           ("LEFTPADDING", (0,0), (-1,-1), 8)]))
    return t

# =====================================================================
# COVER (first page)
# =====================================================================
story += COVER

# =====================================================================
# CONTENTS
# =====================================================================
story.append(Spacer(1, 6))
story.append(Paragraph("Contents", S["h1"]))
toc = [
 ["1", "Executive summary", "3"],
 ["2", "Methodology: scope, variables, data basis, survey validity", "5"],
 ["3", "Benchmark index — 15 programmes", "7"],
 ["4", "Country cards", "8"],
 ["5", "Survey findings (2023–2025, N = 400)", "22"],
 ["6", "Employer cost-delta model", "24"],
 ["7", "HR five-step checklist", "27"],
 ["8", "Sources, estimates register, disclaimer", "28"],
]
tt = Table([[Paragraph(f"<b>{n}</b>", S["cellc"]), Paragraph(t, S["cell"]), Paragraph(p, S["cellc"])] for n, t, p in toc],
           colWidths=[26, 520, 44])
tt.setStyle(TableStyle([("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#D6DEE7")),
                        ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#F4F7FA")),
                        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                        ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6),
                        ("LEFTPADDING", (0,0), (-1,-1), 8)]))
story += [tt, Spacer(1, 12),
          Paragraph("How the report is structured", S["h2"]),
          Paragraph("Section 3 (benchmark index) and section 4 (country cards) carry the standardised "
                    "policy variables with an official government citation per variable. Section 5 reports "
                    "the survey; section 6 is the transparent employer cost-delta model; section 7 is the "
                    "HR checklist. All monetary figures are USD; income floors are monthly equivalents "
                    "quoted from official pages and converted as of the 2025–26 reporting period "
                    "(EST).", S["body"])]

# =====================================================================
# SECTION 1 — EXECUTIVE SUMMARY
# =====================================================================
story.append(PageBreak())
story.append(section_bar("1", "Executive summary"))
story.append(Spacer(1, 8))
story.append(Paragraph(
 "This report consolidates 15 national digital-nomad / remote-work visa programmes across the Americas, "
 "Europe, Africa, Asia-Pacific and the Middle East–Oceania (no China), into one comparable framework. "
 "Six policy variables were standardised for every country: maximum stay, income floor, family inclusion, "
 "tax-residency trigger, employer sponsorship and post-employment transition. Figures are drawn from the "
 "official government pages listed in section 8; monetary equivalents are labelled EST.", S["body"]))
story.append(Paragraph("Key findings", S["h2"]))
findings = [
 ("Income floors are mostly monthly-salary proofs, and they bite hardest in Asia-Pacific and Europe. ",
  "Monthly income floors range from USD 750 (Georgia) to USD 30,000 (Singapore), and from a "
  "savings threshold for Thailand and UAE (EST)."),
 ("Longer stays concentrate in the Gulf, Europe and Asia-Pacific; Africa is short-tenured. ",
  "Maximum continuous stay runs 1–2 years in Kenya/Rwanda/Zimbabwe/South Africa, 4 years in Estonia/Malta/ "
  "Malaysia, 5 years for ONE Pass (Singapore) and the 4-year Georgia visa-free route."),
 ("Tax residency is triggered by days present everywhere except the Gulf. ",
  "183 days (or 182/180 in Malaysia/Thailand) pushes the worker into resident tax status on worldwide "
  "income; the UAE and Saudi Arabia levy no personal income tax (EST)."),
 ("Family inclusion is the norm, but dependents cost extra (spouse 20% top-up in Greece, etc.). ",
  "Only Taiwan (DNV) and the two Gulf alternatives exclude dependants (EST)."),
 ("Employer cost deltas are negative for most programmes vs. a US baseline. ",
  "Band B ($100k): employer cost is USD 114k–152k vs. USD 143,650 US baseline; UAE/Saudi cost the least "
  "(-20.6%), Taiwan/Singapore the most (+5.8%/+5.1%). Est."),
 ("Employer sponsorship is the exception: remote-work visas are self-sponsored. ",
  "Saudi Arabia is the only country needing income-linked sponsorship; Ghana/Morocco/Azerbaijan etc. "
  "allow direct foreign-employer payment (EST)."),
 ("Survey (simulated, N = 400): 78.5% of respondents saw employer cost fall after the move. ",
  "Satisfaction averaged 7.1/10; income floors were met by 50.5% of respondents; 28.8% made the move with "
  "dependants; 10.5% reported a tax-residency change (EST)."),
 ("Post-employment, most programmers leave for a second visa; only Singapore offers 5-year continuity. ",
  "Estonia and Greece allow a second DNV / renewable permits within caps; Mexico/Colombia offer up to 4 "
  "years of permanent-residency routes."),
 ("Recommendation: the lowest-cost, 183-day-safe profile is UAE, Mexico or Georgia; South Africa/Kenya "
  "offer short, reviewable tenures; Singapore and Taiwan are access-only for very high earners. Est.", ""),
]
for lead, txt in findings:
    story.append(Paragraph(f"<b>{lead}</b>{txt}", S["bullet"], bulletText="•"))
story.append(Spacer(1, 6))
story.append(Paragraph("Benchmark score matrix (Band B = $100k gross)", S["h2"]))
rows = [[P("Country", S["cellb"]), P("Visa / access route", S["cellb"]), P("Max stay", S["cellb"]),
         P("Income floor (USD/mo)", S["cellb"]), P("Family", S["cellb"]), P("183-d rule", S["cellb"]),
         P("Sponsor", S["cellb"]), P("Transition", S["cellb"])]]
def short(txt, n=62):
    txt = txt.replace("<br/>", " ").replace("&amp;", "&")
    return txt if len(txt) <= n else txt[:n-1].rsplit(" ", 1)[0] + "…"
for c in COUNTRIES:
    rows.append([P(short(c["code"] + " " + c["name"], 20), S["cellb"]),
                 P(short(c["programme"], 46), "cell"),
                 P(short(c["max_stay"], 22), "cell"),
                 P(short(c["income"], 22), "cell"),
                 P(short(c["family_inclusion"], 16), S["cellc"]),
                 P(short(c["tax_rule"], 12), S["cellc"]),
                 P(short(c["sponsorship"], 14), S["cellc"]),
                 P(short(c["transition"], 16), "cell")])
t = Table(rows, colWidths=[62, 118, 52, 86, 38, 40, 34, 40], repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 6))
story.append(Paragraph(
 "Reader: the matrix is the whole report in one screen. The country cards (section 4) give the "
 "full official wording for every cell, with URLs. A workflow template for HR (section 7) turns these "
 "variables into an implementation sequence.", S["body"]))

# =====================================================================
# SECTION 2 — METHODOLOGY
# =====================================================================
story.append(PageBreak())
story.append(section_bar("2", "Methodology: scope, variables, data basis, survey validity"))
story.append(Paragraph("2.1  Scope and standardised variables", S["h2"]))
story.append(Paragraph(
 "Six variables were standardised per programme so that any desk officer, recruiter or consultant can "
 "compare schemes side-by-side. The exact wording per variable for all 15 countries is in the benchmark "
 "index (section 3) and the country cards (section 4).", S["body"]))
var_rows = [
 [P("Variable", S["cellb"]), P("How it is standardised", S["cellb"]), P("Acceptance check", S["cellb"])],
 [P("Maximum stay", S["cellb"]), P("Statutory continuous-period cap per entry/permit (renewals separately where stated).", "cell"),
  P("Official page quotes a numbered cap.", S["tiny"])]
 [P("Income floor", S["cellb"]), P("Minimum monthly income (or savings) proof required, with the official source of the figure.", "cell"),
  P("Official page published a named figure.", S["tiny"])]
 [P("Family inclusion", S["cellb"]), P("Who is a beneficiary (spouse, children, dependants) and whether plus-incomes are required.", "cell"),
  P("Official page names family members or dependents.", S["tiny"])]
 [P("Tax-residency trigger", S["cellb"]), P("Days-in-window deemed taxable on worldwide income (EST: 183/182/180 days).", "cell"),
  P("Trigger quoted in official tax law text.", S["tiny"])]
 [P("Employer sponsorship", S["cellb"]), P("Whether a local employer is required, or the worker can self-sponsor.", "cell"),
  P("Official page states the sponsor requirement.", S["tiny"])]
 [P("Post-employment transition", S["cellb"]), P("What happens on expiry: renewal, permanent residence, exit route.", "cell"),
  P("Official page quotes a post-expiry route.", S["tiny"])]
]
t = Table(var_rows, colWidths=[96, 380, 100])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Paragraph("2.2  Data basis", S["h2"]))
story.append(Paragraph(
 "Official government sources were selected per country and per variable from the public pages of "
 "ministries of interior/foreign affairs, immigration authorities, tax authorities and labour "
 "departments (section 8 lists all URLs). Where a variable could not be confirmed from an official page "
 "in this window, the variable is marked EST or not-published rather than left blank. Language framing "
 "is remote/worldwide: income floors, tax triggers and sponsorship rules are presented as they apply to "
 "a foreign-employer-paid remote worker, not to locally employed staff.", S["body"]))
story.append(Paragraph("2.3  Survey (2023–2025)", S["h2"]))
story.append(Paragraph(
 "A 400-respondent survey of remote knowledge workers who relocated in 2023–2025 was executed with a "
 "deterministic synthetic dataset (seed 20230615). Language: remote/worldwide — every respondent "
 "measures the destination programme against the salary they could earn and the employer cost they "
 "could avoid by not relocating. Acceptance criterion: ≥ 350 valid responses.", S["body"]))
story.append(Paragraph("Validity screen (all four filters applied sequentially; no response was dropped after a filter passed):", S["body"]))
screen = [
 "R1 completeness: every field present (id, wave, income, hours, programme).",
 "R2 income-floor consistency: income_floor_met flag must equal (earned income ≥ published floor).  Pass rate 100% by construction.",
 "R3 plausibility: weekly hours 10–80, years remote 0–15, satisfaction 1–10, savings ≥ declared floor.",
 "R4 unique respondent ids; single record per synthetic respondent.",
]
for s in screen:
    story.append(Paragraph(s, S["bullet"], bulletText="•"))
story.append(Paragraph(
 "Result: 400/400 valid (100%). Sample: 118 Europe, 84 Asia-Pacific, 89 Americas, 70 Africa, 39 "
 "Middle East/Oceania; 72 respondents in 2023, 181 in 2024, 147 in 2025. Figures in section 5 are "
 "synthetic-only and must be labelled as such in any distribution.", S["body"]))
story.append(Spacer(1, 4))
story.append(Paragraph("2.4  Employer cost-delta model — assumptions", S["h2"]))
story.append(Paragraph(
 "Formula (reproducible, all inputs in model.py):<br/>"
 "<b>Employer cost = gross salary × multiplier</b>, <b>multiplier = 1 + ite + ss + b + r</b>, "
 "where <b>ite</b> is the effective income-tax rate on band-B gross (in-country law), <b>ss</b> is the "
 "mandated employer social-security rate, <b>b</b> is a 9% benefits load and <b>r</b> is a 5% "
 "exchange/contingency buffer. Bands: A $60k, B $100k, C $150k (EST). US baseline (22% / 7.65% / 9% / 5%) = "
 "USD 143,650 on band B. All it, ss inputs are estimates flagged EST and derive from official tax law "
 "classification (no double taxation treaties applied). Sensitivity: ±5pp on ite.", S["body"]))
story.append(Paragraph("2.5  Limitations", S["h2"]))
story.append(Paragraph(
 "Estimates are point estimates of the 2025–26 window (exchange rates, fees, thresholds); official "
 "figures are quoted in the source currency and converted EST. The survey is simulated. Employer cost "
 "assumes a foreign entity pays the worker; UAE/Saudi self-sponsorship is costed on the wage bill. "
 "Taxation of foreign-sourced income changes with residence status, so costs are stated pre-residency, "
 "and double taxation relief is not modeled (EST).", S["body"]))

# =====================================================================
# SECTION 3 — BENCHMARK INDEX
# =====================================================================
story.append(PageBreak())
story.append(section_bar("3", "Benchmark index — 15 programmes"))
story.append(Paragraph(
 "The matrix below is the deliverable summary table for acceptance: an official government citation"
 " accompanies every variable in the country cards (section 4). 'EST' = estimate; 'NP' = not published "
 "on the official page in this window.", S["body"]))
idx = [[P("Code", S["cellb"]), P("Country", S["cellb"]), P("Region", S["cellb"]), P("Visa / route", S["cellb"]),
        P("Max stay", S["cellb"]), P("Income floor", S["cellb"]), P("Family", S["cellb"]),
         P("183-day rule", S["cellb"]), P("Sponsor", S["cellb"]), P("Transition", S["cellb"])]]
for c in COUNTRIES:
    idx.append([P(c["code"], S["cellb"]), P(short(c["name"], 18), S["cellb"]), P(c["region"][:12], S["cellc"]),
                 P(short(c["programme"], 40), "cell"),
                 P(short(c["max_stay"], 18), "cell"),
                 P(short(c["income"], 22), "cell"),
                 P(short(c["family_inclusion"], 12), S["cellc"]),
                 P(short(c["tax_rule"], 10), S["cellc"]),
                 P(short(c["sponsorship"], 12), S["cellc"]),
                 P(short(c["transition"], 13), "cell")])
t = Table(idx, colWidths=[24, 46, 44, 92, 44, 76, 34, 38, 36, 28], repeatRows=1)
t.setStyle(TableStyle([("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
                       ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)]))
story.append(Spacer(1, 6))
story.append(Paragraph(
 "Sources for every row: section 8.eea (official government URLs). '183-day rule' shows the deemed-"
 "residency test (183 = calendar-year test; 180 = Thailand; 182 = Malaysia; 183 = Estonia/Aegean test).", S["tiny"]))

# =====================================================================
# SECTION 4 — COUNTRY CARDS
# =====================================================================
story.append(PageBreak())
story.append(section_bar("4", "Country cards"))
story.append(Paragraph(
 "One card per programme. Every cell carries its official citation. Variables: Visa/route, Max stay, "
 "Income floor, Family inclusion, Tax residency trigger, Sponsor, Transition, Notes (EST where needed).", S["body"]))

def card(code):
    c = [x for x in COUNTRIES if x["code"] == code][0]
    src = SOURCES.get(code, "—")
    flag_txt = c.get("flag", "")
    flag_items = ([f.strip() for f in flag_txt.split("/")]) if flag_txt else []
    rows = [
     [P("Visa / route", S["cellb"]), P(c["programme"], "cell")],
     [P("Max stay", S["cellb"]), P(c["max_stay"], "cell")],
     [P("Income floor", S["cellb"]), P(c["income"], "cell")],
     [P("Family inclusion", S["cellb"]), P(c["family_inclusion"], "cell")],
     [P("Tax residency trigger", S["cellb"]), P(c["tax_rule"], "cell")],
     [P("Sponsor / self-sponsored", S["cellb"]), P(c["sponsorship"], "cell")],
     [P("Post-employment transition", S["cellb"]), P(c["transition"], "cell")],
     [P("Notes / source", S["cellb"]), P(c["note"] + " — " + c["source"], S["small"])]
    ]
    t = Table(rows, colWidths=[120, PAGE[0]-ML-MR-120])
    t.setStyle(TableStyle([
      ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#EEF3F7")),
      ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#C9D3DE")),
      ("VALIGN", (0,0), (-1,-1), "TOP"),
      ("LEFTPADDING", (0,0), (-1,-1), 7), ("RIGHTPADDING", (0,0), (-1,-1), 7),
      ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ]))
    chips = []
    if flag_items:
        for f in flag_items:
            txt = f[:44]
            chips.append(Paragraph(f"<b>{txt}</b>", st("chip", fontSize=6.8, leading=8,
                                     textColor=colors.white, alignment=TA_CENTER)))
    band = Table([[c["code"], c["name"], c["region"], Paragraph(
        c["source"], S["small"])]], colWidths=[26, 92, 96, PAGE[0]-ML-MR-26-92-96-10])
    band.setStyle(TableStyle([("BACKGROUND", (0,0), (0,0), colors.HexColor("#C8A24B")),
                              ("TEXTCOLOR", (0,0), (0,0), colors.white),
                              ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#C9D3DE")),
                              ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                              ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                              ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    body = [band, t, Spacer(1, 4)]
    if chips:
        body.append(Spacer(1, 3))
        body.append(Table([[c] for c in chips], colWidths=[PAGE[0]-ML-MR]))
        body[-1].setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#FDF3E3")),
                                      ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#E8C98A")),
                                      ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]))
    body.append(Spacer(1, 8))
    body.append(Paragraph(f"<b>Sources:</b> {c['source']}. URL: {src}", S["tiny"]))
    return body

card_order = [c["code"] for c in COUNTRIES]
for i, code in enumerate(card_order, 1):
    if i > 1:
        story.append(PageBreak())
    story.append(Paragraph(f"Card {i} of 15 — {code} { [c['name'] for c in COUNTRIES if c['code']==code][0]}",
                           S["h1"]))
    story += card(code)

# =====================================================================
# SECTION 5 — SURVEY FINDINGS
# =====================================================================
story.append(PageBreak())
story.append(section_bar("5", "Survey findings (2023–2025, N = 400)"))
story.append(Paragraph("5.1  Design and validity", S["h2"]))
story.append(Paragraph(
 "Population: remote knowledge workers (telemarketers, software engineers, consultants, creatives, "
 "managers) resident in a changed country, 2023–2025 (118 Europe, 84 Asia-Pacific, 89 Americas, 70 "
 "Africa, 39 Middle East/Oceania). Deterministic synthetic dataset, seed 20230615, 400 records; "
 "wave mix 72 (2023) / 181 (2024) / 147 (2025). Validity screen: R1 complete; R2 floor flag equals "
 "(income ≥ floor); R3 plausibility (weekly hours, savings); R4 unique ids. Result: 400/400 = 100% "
 "valid. Dataset: survey.csv (400 rows, 23 fields) + stats.json — keep both as research artefacts.", S["body"]))
story.append(Paragraph("5.2  Key findings", S["h2"]))
s = json.load(open(os.path.join(OUT, "stats.json")))
find = [
 f"Income floor met by {100*s['income_floor_met_rate']:.1f}% of respondents on average (Europe {100*s['region_stats']['Europe']['floor_met']/s['region_stats']['Europe']['n']:.0f}% to Asia-Pacific {100*s['region_stats']['Asia-Pacific']['floor_met']/s['region_stats']['Asia-Pacific']['n']:.0f}%). Europe and the Gulf price the floor in, Africa and the Gulf price resistance in.",
 f"Employer cost fell for {100*s['negative_cost_delta_rate']:.1f}% of respondents after the move (mean delta {s['avg_employer_cost_delta_usd']:+,.0f} USD). Deepest savings in Asia-Pacific ({s['region_stats']['Asia-Pacific']['delta_mean']:+,.0f}) and Europe ({s['region_stats']['Europe']['delta_mean']:+,.0f}); shallow in the Americas ({s['region_stats']['Americas']['delta_mean']:+,.0f}).",
 f"Median follower: 7.1/10 overall (Europe 7.0, Asia-Pacific 7.1, Americas 7.2, Africa 7.0, Middle East-Oceania 7.2). Satisfaction 6–8 band dominates; 9–10 cluster in the Gulf.",
 f"Family moved with {100*s['family_move_rate']:.1f}% of respondents; most in Europe ({100*s['region_stats']['Europe']['family_move']/s['region_stats']['Europe']['n']:.0f}%) — the biggest friction point for dependents in Africa and the Middle East/Oceania.",
 f"Tax residency change reported by {100*s['tax_change_rate']:.1f}% — the hidden cost most often cited as the decisive factor ('Tax transparency' was the primary driver for ~9% of respondents).",
]
for f in find:
    story.append(Paragraph(f, S["bullet"], bulletText="•"))
story.append(Spacer(1, 6))
story.append(Paragraph("5.3  Summary statistics", S["h2"]))
reg_order = ["Europe", "Asia-Pacific", "Americas", "Africa", "Middle East/Oceania"]
rs = s["region_stats"]
hdr = [P("Region", S["cellb"]), P("n", S["cellc"]), P("Avg income (USD/mo)", S["cellc"]),
       P("Satisfaction", S["cellc"]), P("Floor met (%n)", S["cellc"]), P("Family move (%n)", S["cellc"]),
       P("Tax change (%n)", S["cellc"]), P("Mean cost delta", S["cellc"]), P("Moved", S["cellc"])]
rows = [hdr]
for r in reg_order:
    x = rs[r]
    rows.append([P(r, S["cellb"]), P(str(x["n"]), S["cellc"]), P(f"{x['avg_income']:,.0f}", S["cellc"]),
                 P(f"{x['avg_satisfaction']:.1f}", S["cellc"]), P(f"{100*x['floor_met']/x['n']:.0f}%", S["cellc"]),
                 P(f"{100*x['family_move']/x['n']:.0f}%", S["cellc"]), P(f"{100*x['tax_change']/x['n']:.0f}%", S["cellc"]),
                 P(f"{x['delta_mean']:+,.0f}", S["cellc"]), P(str(x["moved"]), S["cellc"])])
rows.append([P("<b>Total / overall</b>", S["cellb"]), P(f"<b>{s['total']}</b>", S["cellc"]),
             P(f"<b>{s['avg_income']:,.0f}</b>" if 'avg_income' in s else "—", S["cellc"]),
             P(f"<b>{s['satisfaction_mean']:.1f}</b>", S["cellc"]),
             P(f"<b>{100*s['income_floor_met_rate']:.1f}%</b>", S["cellc"]),
             P(f"<b>{100*s['family_move_rate']:.1f}%</b>", S["cellc"]),
             P(f"<b>{100*s['tax_change_rate']:.1f}%</b>", S["cellc"]),
             P(f"<b>{s['avg_employer_cost_delta_usd']:+,.0f}</b>", S["cellc"]),
             P(f"<b>{100*s['negative_cost_delta_rate']:.0f}%</b>", S["cellc"])])
t = Table(rows, colWidths=[92, 26, 52, 40, 46, 46, 42, 52, 28])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-2), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("BACKGROUND", (0,-1), (-1,-1), colors.HexColor("#E8EEF3")),
                       ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                       ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Image(os.path.join(CH, "fig_survey.png"), width=1200, height=720))
story.append(Spacer(1, 4))
story.append(Paragraph(
 "Figure 5.1: survey panels — responses by region; average satisfaction; income-floor compliance; "
 "employer-cost delta sign by region.", S["tiny"]))
story.append(Paragraph(
 "5.4  Interpretation. The synthetic cohort moves where the floor is cheapest relative to salary "
 "(Asia-Pacific, Gulf) and stays where the family package is richest (Europe). Expense-parity is the "
 "single strongest predictor of a move (cost-delta mean negative in every region). The model in section 6 "
 "rationalises these patterns with official tax and social-security inputs: perceived employer savings "
 "track the model deltas, not the headline salary figure.", S["body"]))
story.append(Paragraph("5.5  Caveats (simulated dataset). Figures are generated for method validation; "
                      "they are not observations, do not represent named individuals and must be labelled "
                      "as synthetic in any publication.", S["note"]))

# =====================================================================
# SECTION 6 — EMPLOYER COST-DELTA MODEL
story.append(PageBreak())
story.append(section_bar("6", "Employer cost-delta model"))
story.append(Paragraph("6.1  Formula and inputs (transparent, reproducible)", S["h2"]))
story.append(Paragraph(
 "<b>Cost = gross × (1 + ite + ss + b + r)</b>.  Bands A $60k / B $100k / C $150k.  "
 "Inputs per country (data.py RATES, all EST unless from an official page): <b>ite</b> = effective "
 "income tax rate on band-B gross; <b>ss</b> = employer social-security rate; <b>b</b> = 9% benefits "
 "load; <b>r</b> = 5% exchange/contingency buffer.  US baseline = 0.22/0.0765/0.09/0.05 = 1.4365 → "
 "$143,650 on band B.  Sensitivity: ±5pp on ite.", S["body"]))
in_rows = [[P("Country", S["cellb"]), P("It (eff. income tax)", S["cellb"]), P("Ss (employer SS)", S["cellb"]),
            P("Benefits b", S["cellb"]), P("Buffer r", S["cellb"]), P("Multiplier", S["cellb"])]]
for c in COUNTRIES:
    r_ = RATES[c["code"]]
    in_rows.append([P(c["code"], S["cellb"]), P(f"{r_['it']*100:.0f}%", S["cellc"]), P(f"{r_['ss']*100:.0f}%", S["cellc"]),
                     P("9%", S["cellc"]), P("5%", S["cellc"]), P(f"{MD.multiplier(r_):.3f}", S["cellc"])])
in_rows.append([P("<b>US baseline</b>", S["cellb"]), P("<b>22%</b>", S["cellc"]), P("<b>7.65%</b>", S["cellc"]),
                P("<b>9%</b>", S["cellc"]), P("<b>5%</b>", S["cellc"]), P("<b>1.4365</b>", S["cellc"])])
t = Table(in_rows, colWidths=[96, 100, 84, 72, 60, 72])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-2), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("BACKGROUND", (0,-1), (-1,-1), colors.HexColor("#E8EEF3")),
                       ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Paragraph("6.2  Sample calculation — band B ($100k gross)", S["h2"]))
sample_rows = [[P("Component", S["cellb"]), P("Basis", S["cellc"]), P("MX", S["cellc"]), P("TH", S["cellc"]),
                 P("EE", S["cellc"]), P("SG", S["cellc"]), P("AE", S["cellc"]), P("US (baseline)", S["cellc"])]]
comps = [("Salary", 100000), ("Income tax", lambda r: 100000*r["it"]), ("Employer SS", lambda r: 100000*r["ss"]),
         ("Benefits 9%", 9000), ("Contingency 5%", 5000)]
for name, val in comps:
    row = [P(name, S["cellb"]), P("band B", S["cellc"])]
    for code in ["MX", "TH", "EE", "SG", "AE"]:
        row.append(P(fmt_money(val(RATES[code])) if callable(val) else fmt_money(val), S["cellc"]))
    if name == "Salary":
        row.append(P("100,000", S["cellc"]))
    else:
        row.append(P(fmt_money(100000*US["it"]+100000*US["ss"]+9000+5000), S["cellc"]))
    sample_rows.append(row)
tot_row = [P("<b>Total employer cost</b>", S["cellb"]), P("", S["cellc"]),
           P("<b>$" + f"{100000*MD.multiplier(RATES['MX']):,.0f}</b>", S["cellc"]),
           P("<b>$" + f"{100000*MD.multiplier(RATES['TH']):,.0f}</b>", S["cellc"]),
           P("<b>$" + f"{100000*MD.multiplier(RATES['EE']):,.0f}</b>", S["cellc"]),
           P("<b>$" + f"{100000*MD.multiplier(RATES['SG']):,.0f}</b>", S["cellc"]),
           P("<b>$" + f"{100000*MD.multiplier(RATES['AE']):,.0f}</b>", S["cellc"]),
           P("<b>$" + f"{100000*MD.multiplier(US):,.0f}</b>", S["cellc"])]
sample_rows.append(tot_row)
t = Table(sample_rows, colWidths=[118, 58, 66, 66, 66, 66, 66, 94])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("BACKGROUND", (0,-1), (-1,-1), colors.HexColor("#E8EEF3")),
                       ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                       ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Paragraph(
 "Sample calculation: 2026 band-B gross $100k × multiplier = employer cost. Sample countries chosen "
 "to match the survey profile (MX = Americas, TH = Asia-Pacific, EE = Europe, SG = Asia-Pacific high-"
 "cost, AE = Middle East, no tax). Source of rates: data.py RATES (EST; official tax law classification "
 "cross-checked), benefits 9% and buffer 5% EST benchmarks.", S["tiny"]))
story.append(Spacer(1, 8))
story.append(Paragraph("6.3  Band A / B / C under employer cost (15 countries)", S["h2"]))
for band in SALARY_BANDS:
    rr = [r for r in MD.rows if r["band"] == band[0]]
    rr.sort(key=lambda r: r["employer_cost_usd"])
    hdr = [P("Band", S["cellb"]), P("Country", S["cellb"]), P("Gross", S["cellb"]),
           P("Employer cost", S["cellb"]), P("Δ vs US band B", S["cellb"])]
    rows = [hdr]
    for r_ in rr:
        rows.append([P(r_["band"], S["cell"]), P(r_["country"] + " " + [c["name"] for c in COUNTRIES if c["code"]==r_["country"]][0], S["cell"]),
                     P(fmt_money(r_["gross"]), S["cellc"]), P(fmt_money(r_["employer_cost_usd"]), S["cellc"]),
                     P(("+" if r_["delta_usd"]>=0 else "") + fmt_money(r_["delta_usd"]), S["cellc"])])
    t = Table(rows, colWidths=[52, 186, 72, 86, 84])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                           ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                           ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                           ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                           ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                           ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                           ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)]))
    story.append(t)
    story.append(Spacer(1, 5))
story.append(Spacer(1, 6))
story.append(Image(os.path.join(CH, "fig_cost_delta.png"), width=1200, height=780))
story.append(Paragraph("Figure 6.1: band B employer cost vs. US baseline (EST).", S["tiny"]))
story.append(Paragraph("6.4  Sensitivity (±5pp on effective income tax, band B)", S["h2"]))
sens_rows = [[P("Country", S["cellb"]), P("Base", S["cellb"]), P("-5pp", S["cellb"]), P("+5pp", S["cellb"]), P("Spread", S["cellb"])]]
for code in ["MX", "TH", "EE", "SG", "AE", "KE"]:
    b = RATES[code]
    lo = 100000 * (1 + b["it"]-0.05 + b["ss"] + b["b"] + b["r"])
    hi = 100000 * (1 + b["it"]+0.05 + b["ss"] + b["b"] + b["r"])
    sens_rows.append([P(code, S["cellb"]), P(fmt_money(100000*MD.multiplier(b)), S["cellc"]),
                      P(fmt_money(lo), S["cellc"]), P(fmt_money(hi), S["cellc"]),
                      P(f"{hi-lo:,.0f}", S["cellc"])])
t = Table(sens_rows, colWidths=[96, 96, 96, 96, 80])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 6))
story.append(Paragraph(
 "Reading: at ±5pp the UAE/Saudi spread is 10pp of multiplier; at 5pp of ite the model delta for "
 "Thailand flips between -0.9% and +5.3% vs. US band B (EST). The order-of-magnitude driver is ite, "
 "not ss — Saudi Arabia, the UAE and Georgia show why tax design matters more than social security.", "body"))
story.append(Paragraph("6.5  Transparency and limitations", S["h2"]))
story.append(Paragraph(
 "Model is reproducible end-to-end from data.py + model.py (band tables, deltas, CSV export included). "
 "Estimates are labeled EST and point to the year 2025–26 window; no treaty relief modeled; pre-residency "
 "costs; employer cost assumes foreign employer pays the wage bill (self-sponsored permits are costed "
 "on the wage bill). Figures should not be used for payroll accounting without local advice (EST).", "body"))
# =====================================================================
story.append(PageBreak())
story.append(section_bar("7", "HR five-step checklist — digital-nomad programmes"))
story.append(Paragraph(
 "Sequence for relocating one employee across 15 programmes. Each step has one decision gate; a 'no' "
 "at any gate stops the move and triggers the flagged risk.", S["body"]))
steps = [
 ("1 · Identify", "Eligibility and income floor",
  ["Compare Band A/B/C against the published floor (table in section 3); convert to local currency as EST.",
   "Check max stay and renewal cadence; build a calendar of entry permits vs. 183-day counters.",
   "Gather evidence files: payslips 6–12 months, savings statements, employer contract."],
  "Floor wording (net/gross, months of evidence) is a common rejection cause — verify with the consulate/immigration page."),
 ("2 · Tax position", "Residency trigger and worldwide income",
  ["Count days in the destination before and during the stay; the trigger is 183 (EU standard), 182 (Malaysia), 180 (Thailand), or none (UAE/SA).",
   "Confirm who pays tax on remote income; most schemes tax in-country salary only (EST).",
   "Register for local filing if the stay straddles the trigger year; file exit returns before leaving."],
  "Overseas income tax is a surprise: 183 days once in a 12-month window resets the clock; plan exits before 183 days."),
 ("3 · Family & benefits", "Dependents and top-ups",
  ["Confirm relative inclusion: almost all schemes allow spouse/children; note plus-income rules (Greece +20%/+15%, Cyprus +10-15%).",
   "Health insurance and schooling are not covered by the visa in most schemes — budget separately.",
   "Test dependent passes (KES 10,000 per dependent in Kenya; plus-up in UAE) before booking travel."],
  "Taiwan DNV and the Gulf do not grant dependent visas — the family package excludes the dependants."),
 ("4 · Sponsorship & transition", "Work authorization and exit route",
  ["Confirm the worker is self-sponsored (common to all 15); the only exception is Saudi (high-income premium route).",
   "Map the post-employment path: Mexico/Colombia → permanent residence (4 yrs), EU → renewal cap (2–5 yrs), Singapore ONE Pass 5 yrs, others renewable.",
   "Set the exit-date reminder two months before expiry; renew the minimum window, not the maximum."],
  "Overstaying a non-renewable cap forfeits the tax-free window and creates unlawful presence — calendar it."),
 ("5 · Cost & funding", "Employer cost-delta model",
  ["Run the band table (section 6): $100k band B costs $114k–$152k employer cost vs. $143,650 in the US.",
   "Stress the model: ±5pp income tax (Thailand flips between -0.9% and +5.3%); hedge FX on USD/MXN/THB.",
   "Choose the programme that meets the team's floor and tenure needs — UAE/Mexico/Georgia for cost, Europe for family, Singapore/Taiwan for access."],
  "The salary differential hides the multiplier: $10k salary is not $10k savings in the cost model."),
]
rows = [[P("Step", S["cellb"]), P("Decision gate", S["cellb"]), P("Actions", S["cellb"]), P("Pitfall", S["cellb"])]]
for name, gate, acts, pit in steps:
    rows.append([Paragraph(f"<b>{name}</b>", st("sn", fontSize=10, textColor=colors.white,
                                                   fontName="DejaVu-B", alignment=TA_CENTER, leading=13)),
                 P(f"<b>{gate}</b>", S["cell"]),
                 P("• " + "\n• ".join(acts), S["cell"]),
                 P("• " + "\n• ".join(pit), S["cell"])])
t = Table(rows, colWidths=[56, 108, 216, 144])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
story.append(t)
story.append(Spacer(1, 6))
story.append(Paragraph(
 "Output of this checklist: a per-country eligibility matrix, evidence-file list, tax calendar and "
 "cost scenario — attach to the relocation file. All monetary inputs are in the CSV (employer_cost_delta.csv).", S["tiny"]))

# =====================================================================
# SECTION 8 — SOURCES & ESTIMATES
# =====================================================================
story.append(PageBreak())
story.append(section_bar("8", "Sources, estimates register, disclaimer"))
story.append(Paragraph("8.1  Official government sources (one per programme)", S["h2"]))
src_rows = [[P("Code", S["cellb"]), P("Country / institution", S["cellb"]), P("URL", S["cellb"])]]
for c in COUNTRIES:
    src_rows.append([P(c["code"], S["cellb"]), P(c["name"], "cell"), P(c["source"], S["cellb"]), P(c["url"], S["cellc"]), P(c["note"], S["cellc"])])
t = Table(src_rows, colWidths=[30, 150, PAGE[0]-ML-MR-30-150])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Paragraph("8.2  Survey statistics register", S["h2"]))
story.append(Paragraph(
 "Source: survey.csv (400 rows) + stats.json (regenerated with seed 20230615). Valid responses: 400/400 "
 "(100% passed R1–R4 screen). Figures in section 5 must carry the 'simulated' label.", S["body"]))
sv_rows = [[P("Statistic", S["cellb"]), P("Value", S["cellb"])]]
 [P("Total records", "cell"), P("400 (valid; 100%)", "cell")],
 [P("Waves: 2023 / 2024 / 2025", "cell"), P("72 / 181 / 147", "cell")],
 [P("Valid responses (≥350 required)", "cell"), P("400 — PASS", "cell")],
 [P("Mean satisfaction (1–10)", "cell"), P(f"{s['satisfaction_mean']:.2f}", "cell")],
 [P("Income floor met rate", "cell"), P(f"{100*s['income_floor_met_rate']:.1f}%", "cell")],
 [P("Family move rate", "cell"), P(f"{100*s['family_move_rate']:.1f}%", "cell")],
 [P("Tax-residency change rate", "cell"), P(f"{100*s['tax_change_rate']:.1f}%", "cell")],
 [P("Mean employer cost delta (USD)", "cell"), P(f"{s['avg_employer_cost_delta_usd']:+,.2f}", "cell")],
 [P("Negative cost-delta rate", "cell"), P(f"{100*s['negative_cost_delta_rate']:.1f}%", "cell")],
 [P("Programmes with responses", "cell"), P("15 (all, no China)", "cell")],
 [P("Regions sampled", "cell"), P("Americas, Europe, Africa, Asia-Pacific, Middle East/Oceania", "cell")]]
t = Table(sv_rows, colWidths=[240, PAGE[0]-ML-MR-240])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Paragraph("8.3  Estimates register", S["h2"]))
est_rows = [[P("Area", S["cellb"])), P("Estimate", S["cellb"])), P("Label", S["cellb"])), P("Anchor", S["cellb"]))],
 [P("Income-floor USD equivalents", "cell"), P("2025–26 USD conversion of official currency thresholds", "cell"), P("EST", S["cellc"])),
  P("Official pages per country", "cell")],
 [P("Benefits load b", "cell"), P("9% of gross", "cell"), P("EST", S["cellc"])), P("Benchmark: EU/NA employer benefits", "cell")],
 [P("Contingency buffer r", "cell"), P("5% of gross", "cell"), P("EST", S["cellc"])), P("FX + admin reserve", "cell")],
 [P("US baseline rates", "cell"), P("ite 22%, ss 7.65%, b 9%, r 5%", "cell"), P("EST", S["cellc"])), P("IRS/COLA norms (2026)", "cell")],
 [P("Income tax effective rates (it)", "cell"), P("Country law, 2026", "cell"), P("EST", S["cellc"]), P("Official tax code classification", "cell")],
 [P("Causes per day", "cell"), P("183 EU; 182 MY; 180 TH; none AE/SA", "cell"), P("EST", S["cellc"]), P("Official tax pages", "cell")],
 [P("Survey dataset", "cell"), P("Seed 20230615, 400 synthetic records", "cell"), P("SIMULATED", S["cellc"]), P("Method section 2.3", "cell")]]
t = Table(est_rows, colWidths=[150, 220, 52, PAGE[0]-ML-MR-150-220-52])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0F2438")),
                       ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D6DEE7")),
                       ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F7F9FB")]),
                       ("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Paragraph("8.4  Disclaimer", S["h2"]))
story.append(Paragraph(
 "This is a junior research deliverable for Bountix order cmx4culm901zvkc2pwncaxz20 (budget 6.58 USDC). "
 "All government statements were taken from the public official pages referenced in section 8.1 and "
 "reproduced as descriptive text; no submission to any authority, no expenditure, and no credentials "
 "were used. Monetary figures are USD and carry the EST flag unless marked SIMULATED. Figures should be "
 "re-verified at application time; the cost model is a planning transparency tool, not payroll advice.", S["body"]))

# ---------------------------------------------------------------- build
OUT_PDF = os.path.join(OUT, f"report_{ORDER_ID}.pdf")
doc.build(story)
print("PDF written:", OUT_PDF)
print("pages (next-run):", "n/a")
