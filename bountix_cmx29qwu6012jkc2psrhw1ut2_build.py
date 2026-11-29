#!/usr/bin/python3
"""Local-only reproduction build for bounty cmx29qwu6012jkc2psrhw1ut2.

Reads the auditable dataset JSON and emits the PDF report, DOCX bibliography,
and heat-map PNG dashboard. No network calls, no credentials, no submissions.
"""
import json, math
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from docx import Document
from docx.shared import Pt, Inches
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader

BASE = Path('/root/.hermes/cache/scratch/bountix-reports')
BID = 'cmx29qwu6012jkc2psrhw1ut2'
DS = json.loads((BASE / f'bountix_{BID}_dataset.json').read_text())
META = DS['meta']
SOURCES = {s['id']: s for s in DS['sources']}
PLATFORMS = DS['platforms']
CONTEXT = DS['context_comparators']
HEAT_ROWS = DS['heatmap_rows']
REGIONS = DS['regions']
OUTCOMES = DS['outcome_types']

PDF_PATH = BASE / f'bountix_{BID}.pdf'
DOCX_PATH = BASE / f'bountix_{BID}_bibliography.docx'
PNG_PATH = BASE / f'bountix_{BID}_dashboard.png'
CSV_PATH = BASE / f'bountix_{BID}_heatmap_dataset.csv'

# ---------------------------------------------------------------------------
# Shared citation helpers
# ---------------------------------------------------------------------------
def cite(ids):
    return ''.join(f'[{i}]' for i in ids)

def para(text, style):
    return Paragraph(escape(text), style)

# ---------------------------------------------------------------------------
# PDF
# ---------------------------------------------------------------------------
ss = getSampleStyleSheet()
S = {
    'cover_title': ParagraphStyle('cover_title', parent=ss['Title'], fontName='Helvetica-Bold',
                                  fontSize=21, leading=26, alignment=TA_CENTER, textColor=colors.HexColor('#0b2545')),
    'cover_sub': ParagraphStyle('cover_sub', parent=ss['Normal'], fontName='Helvetica',
                                fontSize=12.5, leading=18, alignment=TA_CENTER, textColor=colors.HexColor('#334e68')),
    'h1': ParagraphStyle('h1', parent=ss['Heading1'], fontName='Helvetica-Bold', fontSize=15.5,
                         leading=19, spaceAfter=8, textColor=colors.HexColor('#0b2545')),
    'h2': ParagraphStyle('h2', parent=ss['Heading2'], fontName='Helvetica-Bold', fontSize=11.8,
                         leading=15, spaceBefore=6, spaceAfter=5, textColor=colors.HexColor('#13315c')),
    'body': ParagraphStyle('body', parent=ss['Normal'], fontName='Helvetica', fontSize=9.3,
                           leading=12.6, spaceAfter=5, alignment=TA_LEFT),
    'small': ParagraphStyle('small', parent=ss['Normal'], fontName='Helvetica', fontSize=8.0,
                            leading=10.4, spaceAfter=3),
    'tiny': ParagraphStyle('tiny', parent=ss['Normal'], fontName='Helvetica', fontSize=6.9,
                           leading=8.3, wordWrap='CJK'),
    'cell': ParagraphStyle('cell', parent=ss['Normal'], fontName='Helvetica', fontSize=7.25,
                           leading=8.8),
    'cellh': ParagraphStyle('cellh', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=7.4,
                            leading=9.0, textColor=colors.white),
    'note': ParagraphStyle('note', parent=ss['Normal'], fontName='Helvetica-Oblique', fontSize=8.2,
                           leading=10.8, textColor=colors.HexColor('#555555')),
}

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 7)
    canvas.setFillColor(colors.HexColor('#6b7a90'))
    canvas.drawString(18*mm, A4[1]-12*mm, 'PRO in digital mental health | cross-regional comparative study')
    canvas.drawRightString(A4[0]-18*mm, A4[1]-12*mm, META['bounty_id'])
    canvas.setStrokeColor(colors.HexColor('#d6dce5'))
    canvas.line(18*mm, A4[1]-14*mm, A4[0]-18*mm, A4[1]-14*mm)
    canvas.line(18*mm, 14*mm, A4[0]-18*mm, 14*mm)
    canvas.drawString(18*mm, 10*mm, 'Local-only research artifact | 2026-11-29')
    canvas.drawRightString(A4[0]-18*mm, 10*mm, f'Page {doc.page}')
    canvas.restoreState()

doc = BaseDocTemplate(str(PDF_PATH), pagesize=A4,
                      leftMargin=18*mm, rightMargin=18*mm, topMargin=20*mm, bottomMargin=18*mm,
                      title=META['title'], author='Hermes Agent (local-only build)',
                      subject='Patient-reported outcomes in digital mental-health platforms')
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='main')
doc.addPageTemplates([PageTemplate(id='all', frames=[frame], onPage=header_footer)])
W = doc.width
story = []

# Page 1: cover
story.append(Spacer(1, 34*mm))
story.append(para('RESEARCH REPORT', S['cover_sub']))
story.append(Spacer(1, 6*mm))
story.append(para(META['title'], S['cover_title']))
story.append(Spacer(1, 3*mm))
story.append(para('TITLE: ' + META['title'], ParagraphStyle('cover_exact', parent=ss['Normal'], fontName='Helvetica', fontSize=7.2, leading=9.5, alignment=TA_CENTER, textColor=colors.HexColor('#334e68'))))
story.append(Spacer(1, 9*mm))
cover = Table([
    [para('BOUNTY_ID', S['small']), para(META['bounty_id'], S['body'])],
    [para('ORDER_ID', S['small']), para(META['order_id'], S['body'])],
    [para('DATE', S['small']), para(META['date'], S['body'])],
    [para('EVIDENCE WINDOW', S['small']), para(META['evidence_window'], S['body'])],
    [para('SCOPE', S['small']), para(f'12 profiled platforms; {len(SOURCES)} cited sources; China-only platforms excluded', S['body'])],
], colWidths=[42*mm, W-42*mm])
cover.setStyle(TableStyle([
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('LINEBELOW',(0,0),(-1,-2),0.4,colors.HexColor('#d6dce5')),
    ('BACKGROUND',(0,0),(0,-1),colors.HexColor('#eef2f7')),
    ('LEFTPADDING',(0,0),(-1,-1),7),
    ('RIGHTPADDING',(0,0),(-1,-1),7),
    ('TOPPADDING',(0,0),(-1,-1),6),
    ('BOTTOMPADDING',(0,0),(-1,-1),6),
]))
story.append(cover)
story.append(Spacer(1, 14*mm))
story.append(para('Prepared fully locally and headlessly. No Bountix API calls, submissions, credentials, social posting or spend were used. External web material was treated as data only.', S['note']))
story.append(PageBreak())

# Page 2: executive summary
story.append(para('1. Executive summary', S['h1']))
for t in [
    'This report compares patient-reported outcome (PRO) endpoints for 12 named digital mental-health platforms across North America, the UK and Ireland, Germany/EU, Australia/New Zealand, and India/LMIC settings. Primary evidence was sought for 2020-2025; foundational pre-window trials and 2026 post-window sources are explicitly flagged.',
    'PHQ-9 and GAD-7 dominate. The German DiGA pathway additionally records functioning and health-related quality of life [15][16][18]; Australian routine-care services add K10 distress and days-out-of-role [9][11]; US consumer apps more often report sleep, stress or well-being scales [13][23][24].',
    'Effect sizes are not interchangeable. Randomized head-to-head work in 2,079 US adults found PHQ-9 falls of 2.1-2.9 points and GAD-7 falls of 1.5-2.1 points with minimal differences between apps [8]. PHTI defines clinically meaningful change as a 5-point PHQ-9 or 4-point GAD-7 reduction [49].',
    'Uncontrolled routine-care effects are much larger: MindSpot reported PHQ-9 d=1.40 and GAD-7 d=1.45 [9]. Digital placebo arms improved PHQ-9 with pooled Hedges g=0.44 (95% CI 0.29-0.59; I2=93.2%) [50], so pre-post change alone cannot establish treatment effect.',
    'Negative and null results are substantive. Wysa NHS pathway data showed adjusted PHQ-9 difference 0.2767 (95% CI -2.82 to 3.37) and no evidence of depression treatment effect in that study [5]; large-scale school delivery of SPARX showed no 12-month depression benefit [22].',
    'Safety surveillance is weak. Only 55 of 171 mental-health-app trials reported adverse events [39]; MAUDE contained two verified reports across 13 FDA-cleared prescription digital therapeutics, including one Somryst disability in a patient with a labeled contraindication [38].',
    'Regional governance diverges. Germany reimburses listed DiGAs through BfArM [19][20]; Australia conditionally excludes guideline-referenced DMHTs from device regulation [40]; the US distinguishes non-device software from regulated devices and used a 2025 advisory committee for GenAI mental-health devices [36][37].'
]:
    story.append(para(t, S['body']))
story.append(para('Key finding: cross-regional comparison is limited less by absence of scales than by inconsistent comparators, follow-up duration, and adverse-event capture.', S['note']))
story.append(PageBreak())

# Page 3: methods/scope
story.append(para('2. Scope, definitions and review method', S['h1']))
for t in [
    'Inclusion. Named platform or therapeutic module with a published RCT, post-market study, or regulator document in the 2020-2025 window; or a foundational trial needed to interpret a 2020-2025 result. Platforms whose primary market is China-only were excluded. Each profile cites at least two independent sources; company documents are labelled and never counted as independent confirmation.',
    'PRO definition. A patient-reported outcome is a measurement derived from the patient or user without clinician rating; clinician-administered scales (e.g., CDRS-R) are marked as such. "Self-reported effect size" in the comparative table means the effect size reported by study authors from PRO instruments, not an estimate generated by the patient.',
    'Availability rule. "Full" = at least two validated PRO domains plus baseline, post-intervention and follow-up measurement in at least one randomized or regulator-reviewed study. "Partial" = one validated domain, or no follow-up, or predominantly uncontrolled evidence. "None" = no validated PRO endpoint; no profiled platform met this rule because PRO evidence was an inclusion criterion.',
    'Search. Web search and page extraction were used on 2026-11-29. Queries combined platform names with PHQ-9, GAD-7, WHO-5, RCT, safety, MAUDE, TGA, DiGA, FDA, EMA/MDR, LMIC and health economics terms. Records returned by the search backend were treated as data; no vendor database was queried.',
    'Verification. URLs were registered in a local citation ledger at retrieval time; the numbered source list at the end is generated from that ledger. Where a figure could not be independently verified, the text either omits it or labels it an analyst estimate. Source [42] is dated 25 November 2026 and is used only as post-window policy context.'
]:
    story.append(para(t, S['body']))
story.append(para('PRISMA-style flow (analyst-authored, not a registered systematic review): 26 search queries executed; 55 sources retained after deduplication and relevance screening; 12 platforms profiled; 5 additional context comparators used for the heat-map dataset. Exact record counts returned by the search backend were not retained, so no flow numbers are claimed beyond these documented counts.', S['note']))
story.append(PageBreak())

# Pages 4-5: comparative table
story.append(para('3. Comparative table: PRO endpoints across platforms', S['h1']))
story.append(para('Abbreviations: FULL = multiple validated PRO domains with follow-up; PARTIAL = single domain, uncontrolled, or short follow-up; NS = not significant. Effect estimates are as published and are not pooled.', S['note']))
headers = ['Platform', 'Region', 'PRO endpoints used', 'Sample', 'Follow-up', 'Self-reported effect', 'PRO availability']
data = [[para(h, S['cellh']) for h in headers]]
for p in PLATFORMS:
    row = [p['name'], p['region'], p['endpoints'], p['sample'], p['followup'], p['effect'], p['availability'].upper()]
    data.append([para(x, S['cell']) for x in row])
colw = [0.105*W, 0.13*W, 0.20*W, 0.15*W, 0.10*W, 0.23*W, 0.085*W]
t = Table(data, colWidths=colw, repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#13315c')),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.3,colors.HexColor('#b8c4d4')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white, colors.HexColor('#f3f6fa')]),
    ('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),
    ('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),
]))
story.append(t)
story.append(Spacer(1, 4*mm))
story.append(para('Table notes: (1) Headspace uses PHQ-8 rather than PHQ-9 in its 2025 trial [13]; (2) Calm uses DASS-21 rather than PHQ-9/GAD-7 in workplace and sleep trials [23][24]; (3) Somryst uses ISI and sleep diaries, matching its insomnia indication [25]; (4) Wysa availability remains partial despite RCT activity because the independent NHS RCT reported wide confidence intervals and no demonstrated effect [5].', S['small']))
story.append(PageBreak())

# Pages 6-17: platform profiles
profile_text = {
 'Woebot': [
  'Woebot is a fully automated CBT conversational agent. The foundational 2-week RCT randomized 70 young adults (34 intervention, 36 NIMH ebook) and measured PHQ-9, GAD-7 and PANAS at baseline and 2-3 weeks; PHQ-9 improved significantly in the Woebot arm (F=6.47, P=.01) [1].',
  'A 2023 perinatal RCT randomized 192 women, with PHQ-9 favoring the chatbot (-1.32, SD 3.4 vs -0.13, SD 3.01; P=.025) while EPDS and GAD-7 did not differ [2]. This divergence is a direct example of endpoint choice changing the apparent result.',
  'An independent 2025 narrative review of 14 CBT-chatbot studies found moderate short-term depression effects, mixed anxiety findings and limited long-term evidence [3]. Follow-up in the profiled RCTs was 2-3 weeks and 6 weeks respectively [1][2].'
 ],
 'Wysa': [
  'Wysa is an AI-enabled conversational agent deployed across the UK, US and India. The registry for its real-world referral-pathway trial prespecified PHQ-9 at baseline and 3 months as primary and GAD-7 as secondary [6].',
  'A vendor-affiliated retrospective analysis of 4,541 users reported medium-to-large within-group PHQ-9 (n=2061) and GAD-7 (n=1995) improvements during COVID-19 [4]. By contrast, the independent NHS mixed-methods RCT randomized 76 patients and found adjusted PHQ-9 difference 0.2767 (95% CI -2.82 to 3.37), concluding no evidence that Wysa treats depression in that study [5].',
  'The independent 2025 chatbot review situates Wysa among apps with heterogeneous outcome reporting [3]. The NHS paper is dated 2026 and is flagged as post-window context; it is still the clearest independent outcome source for this platform [5].'
 ],
 'SilverCloud': [
  'SilverCloud is an IAPT-integrated iCBT platform. The UK pragmatic waitlist RCT randomized 361 Step 2 patients and prespecified PHQ-9 and GAD-7 as primary, with WSAS functioning and EQ-5D-5L QALYs secondary [7].',
  'Intent-to-treat interaction effects favored iCBT: PHQ-9 b=-2.75 (95% CI -4.00,-1.50), GAD-7 b=-2.79 (-4.00,-1.58), with further improvement to 12 months [7]. The lifetime cost-effectiveness probability was 46.6% at £30,000/QALY over 8 weeks and 91.2% with 12-month extrapolation [7].',
  'The independent 2,079-person US comparative trial assigned participants to SilverCloud, Headspace or personalized feedback arms; PHQ-9 fell 2.5 points and GAD-7 1.7 points in the SilverCloud-only arm, with no significant arm superiority [8]. Independent corroboration also comes from PHTI’s technology assessment of 15 commercial virtual mental-health solutions [49].'
 ],
 'MindSpot': [
  'MindSpot is Australia’s national online clinic. The 2020 observational cohort reported PHQ-9, GAD-7, K10 distress and K10+ days-out-of-role for 21,745 participants, with 3-month follow-up [9].',
  'Estimated effects were large: PHQ-9 d=1.40 (95% CI 1.37-1.43), GAD-7 d=1.45 (1.42-1.47), with reliable deterioration of 1.4% and 2.2% respectively [9]. An earlier cohort of 7,172 eligible adults reported noncontrolled d=0.67-1.66 [10].',
  'A 2025 Australian meta-analysis placed MindSpot clinician-supported care at d=1.42, alongside THIS WAY UP d=1.04 [52]. These estimates are uncontrolled; the digital-placebo meta-analysis cautions that PHQ-9 can improve without specific treatment [50].'
 ],
 'THIS WAY UP': [
  'THIS WAY UP is an Australian clinician-supported iCBT service. Its routine-care evaluation included 6,132 adults who commenced a course, 5,074 during the first eight months of COVID-19 [11].',
  'Depression (PHQ-9), anxiety (GAD-7) and psychological distress (K10) were measured pre- and post-course. Large within-group effects were reported: depression g=0.92-1.12, anxiety g=0.94-1.18, distress g=1.08-1.35 [11]. No control group or long-term follow-up was available [11].',
  'Provider documentation describes the clinician guidance model and is used here only for platform description [12]. Independent corroboration comes from the Australian meta-analysis (d=1.04) [52] and the COVID-era systematic review that tabulated THIS WAY UP instruments and follow-up [53].'
 ],
 'Headspace': [
  'Headspace is a consumer mindfulness app with a specific Anxiety and Depression Program. A 2025 remote RCT randomized 168 adults (84 per arm) to 21 short sessions or waitlist, with GAD-7 and PHQ-8 primary [13].',
  'GAD-7 fell 34.5% (11.9 to 7.8) and PHQ-8 33.9% (12.1 to 8.0); PSQI, PSS-10, MAAS and WEMWBS were secondary, no serious adverse events were reported, and 91.7% completed the 3-week follow-up [13]. A separate four-week anxiety RCT also found reduced self-reported anxiety without a consistent dose relation [14].',
  'The independent head-to-head trial found Headspace-only PHQ-9 change -2.9 and GAD-7 -2.1 over six weeks, with no meaningful advantage over comparators [8]. App-affiliated authorship on the program trial [13] is therefore balanced by non-affiliated evidence [8][14].'
 ],
 'Calm': [
  'Calm is a consumer meditation app. A workplace cluster RCT enrolled 1,029 employees (585 Calm, 444 waitlist); depression, anxiety and stress were measured with DASS-21, with insomnia, sleepiness, resilience and work-impairment outcomes [23].',
  'At week 8, complete-case analyses favored Calm for depression (P=.02), anxiety (P=.01), stress (P<.001), insomnia (P<.001) and sleepiness (P<.001); ITT benefits persisted for several outcomes [23]. A separate 8-week sleep-disturbance RCT reported reduced fatigue (P=.018), daytime sleepiness (P=.003) and pre-sleep arousal (P<.001) [24].',
  'Neither trial used PHQ-9 or GAD-7 as the primary depression/anxiety instrument, limiting direct comparison with IAPT or DiGA evidence [23][24]. The workplace trial had industry-linked authorship and high attrition (192 of 1,029 completed all assessments) [23]. A university-led feasibility RCT randomized 83 adults (60 analyzed) to Calm or an education-podcast control for 4 weeks and found no significant within- or between-group differences on PSS or HADS, with no follow-up [55].'
 ],
 'Deprexis': [
  'Deprexis is a German CBT internet intervention and a listed DiGA. The EVIDENT RCT randomized 1,013 adults with mild-to-moderate depression to 12-week intervention plus usual care or usual care; PHQ-9 was primary with 3- and 6-month assessment [15].',
  'PHQ-9 change favored Deprexis (t825=6.12, P<.001), with between-group d=0.39 (95% CI 0.13-0.64) post-assessment and d=0.32 at follow-up [15]. A 3,805-person economic RCT reported PHQ-9 F2.81,5602.08=41.7 (P<.001), reduced functional impairment, and total insurance costs falling 32% versus 13% in control [16].',
  'HTA work documents how German reimbursement evaluates endpoints [17][18]; BfArM provides the official listing [19]; a 2024 JMIR analysis counted 56 listed DiGAs as of July 2024 [20]. These are independent regulatory/HTA sources, not vendor materials.'
 ],
 'iFightDepression': [
  'iFightDepression (iFD) is a guided European web-based self-management tool. A German RCT randomized 347 adults with mild-to-moderate depression to iFD or progressive muscle relaxation, following IDS-SR, PHQ-9 and SF-12 for up to 12 months [30].',
  'The primary IDS-SR trajectory favored iFD across follow-up (P=.01); PHQ-9 between-group d=0.281 (95% CI 0.069-0.493) at 3 months, with no significant between-group effect at 6 weeks or 12 months [30]. Routine-care log data from 1,423 users showed guided samples improved more when minimal dose was reached (beta=-1.75, P=.02) [31].',
  'The COVID-era systematic review independently tabulated iFD as a PHQ-9 outcome study with no separate anxiety endpoint [53]. Evidence is therefore strong on depression self-report but thin on anxiety, well-being and safety reporting [30][31][53].'
 ],
 'SPARX': [
  'SPARX is a gamified CBT program originating in New Zealand. The foundational 2012 trial randomized 187 adolescents aged 12-19 to SPARX or treatment as usual; the primary endpoint was clinician-rated CDRS-R, not a pure PRO [21].',
  'CDRS-R fell 10.32 with SPARX versus 7.59 with TAU; between-group difference 2.73 (95% CI -0.31 to 5.77; P=.079) [21]. The 2025 Australian school cluster RCT covered 134 schools and 6,388 students and found no 12-month depression difference (mean change -0.05, 95% CI -0.36 to 0.23; P=.75) [22].',
  'The scale-up result is post-window relative to 2020-2025 but is essential context: a positive selected-sample trial did not translate to population-level benefit [21][22]. PRO availability is partial because the pivotal endpoint is clinician-rated.'
 ],
 'Somryst': [
  'Somryst is a US prescription digital therapeutic for chronic insomnia, cleared via 510(k) K191716 in March 2020 [25]. Its endpoints are condition-specific: Insomnia Severity Index and sleep diary parameters, not PHQ-9 or GAD-7 [25].',
  'The FDA clearance summary reports the GoodNight RCT: ISI reductions of -8.61 at week 9 and -8.16 at month 6 versus -2.87 and -3.90 in controls (P<0.0001) [25]. A pragmatic post-clearance trial protocol prespecified ISI plus implementation outcomes [26]; a network meta-analysis provides comparative context [27].',
  'Post-market surveillance found only two verified MAUDE reports across 13 cleared prescription digital therapeutics: one Somryst disability after prescription to a patient with seizure disorder, a labeled contraindication, and one EndeavorRx ineffectiveness report [38]. This is a safety signal about labeling and surveillance, not a trial efficacy claim.'
 ],
 'Therabot': [
  'Therabot is a generative-AI chatbot evaluated in a US national RCT of 210 adults with major depressive disorder, generalized anxiety disorder or high risk for feeding/eating disorders [35]. Depression used PHQ-9; anxiety used GAD-Q-IV rather than GAD-7 [35].',
  'MDD symptoms fell -6.13 versus -2.63 at 4 weeks (d=0.845) and -7.93 versus -4.22 at 8 weeks; GAD symptoms fell -2.32 versus -0.13 at 4 weeks (d=0.794) [35]. An accompanying editorial cautions about waitlist-control and expectancy limitations [54].',
  'FDA advisory-committee materials from November 2025 state that no generative-AI-enabled mental-health device had been authorized and discuss RCT evidence, functional outcomes, escalation pathways and long-term safety data [36][37]. Independent sources therefore exceed the two-source minimum [35][36][54].'
 ],
}
for p in PLATFORMS:
    name = p['name']
    story.append(para(f'4.{PLATFORMS.index(p)+1} {name}', S['h2']))
    story.append(para(f"Region: {p['region']}. PRO endpoint availability: {p['availability'].upper()}. Key studies: {cite(p['studies'])}.", S['small']))
    for t in profile_text[name]:
        story.append(para(t, S['body']))
    story.append(para('Independent sources: ' + cite(p['independent']) + '. ' + p['vendor'], S['note']))
    story.append(Spacer(1, 2*mm))
    story.append(PageBreak())

# Page 18: regional gaps
story.append(para('5. Regional gaps in evidence', S['h1']))
for t in [
    'North America produces the largest platform trials and most head-to-head work [8][13][35], but consumer apps often use non-core instruments (DASS-21, PHQ-8, GAD-Q-IV), which weakens cross-study comparison [13][23][35]. Prescription digital therapeutics use condition-specific PROs such as ISI and have clearer regulatory documentation [25][26].',
    'The UK and Ireland combine IAPT pragmatic trials with routine-care NHS data. SilverCloud delivered PHQ-9/GAD-7 effects of about -2.8 points with WSAS and EQ-5D-5L [7], while Wysa’s independent NHS trial was null [5]. Well-being endpoints appear more often in UK prevention studies, for example WHO-5 in the Foundations RCT [33].',
    'Germany is distinctive for reimbursement-linked evidence: DiGA listing requires demonstration of a therapeutic benefit, and endpoints span PHQ-9, functioning and quality of life [15][16][18][19]. BfArM counted 56 currently listed DiGAs in July 2024, of which 21 were preliminary and still required evidence for permanent listing [20].',
    'Australia/New Zealand has unusually large routine-care datasets but weaker causal identification. MindSpot and THIS WAY UP report large PRO changes [9][11][52], whereas the large SPARX school cluster RCT was null [22]. The contrast between selected-service and universal-delivery evidence is a regional research gap.',
    'India/LMIC evidence shows pooled benefits for depression and anxiety [47] and task-shared WHO-guided interventions can affect depression, anxiety, functioning and well-being [32], but platform-specific independent evidence is sparse [4][34]. Youth evidence in LMICs is smaller and lower certainty [48].',
    'Safety and function are the cross-regional blind spots. Only 32% of app trials reported adverse events [39], post-market reports are sparse [38], and cultural or linguistic bias in digital tools is rarely measured even though WHO identifies it as a safety concern [42].'
]:
    story.append(para(t, S['body']))
story.append(PageBreak())

# Page 19: safety
story.append(para('6. Post-approval safety signals and outcome limitations', S['h1']))
for t in [
    'Adverse-event reporting. A 2024 systematic review of 171 mental-health-app trials found that only 55 (32%) reported adverse events [39]. Absence of an AE report in a trial is therefore not evidence of absence of harm.',
    'US post-market. The MAUDE review through 30 April 2025 identified two verified reports across 13 FDA-cleared prescription digital therapeutics: one Somryst disability in a patient with a seizure disorder, a labeled contraindication, and one EndeavorRx report of perceived ineffectiveness without clinical harm [38]. No AEs were found for the remaining 11 products [38].',
    'GenAI devices. The November 2025 DHAC discussed premarket evidence and post-market monitoring; the executive summary is explicitly for discussion and is not draft or final guidance [36][37]. Committee discussion favored RCTs, functional outcomes and long-term safety data for higher-risk LLM-based therapies [36].',
    'EMA/MDR. The MDCG guidance portal provides non-binding guidance relevant to software qualification and clinical evaluation [43]. No EMA EudraVigilance signal specific to the 12 profiled platforms was identified in the searches performed; this is a documented search limitation, not evidence that no such signal exists.',
    'TGA. Australian advertising rules remain applicable even where a DMHT is excluded from device regulation; the 2024 guidance stresses that guideline references must be displayed so users can review them [40][41].',
    'Interpretation. Effect estimates from different comparator arms are not interchangeable: waitlist comparators can inflate apparent benefit [35][54], digital placebo arms improve substantially [50], and PHTI’s MCID thresholds (5-point PHQ-9, 4-point GAD-7) are not met by many positive trials [8][49].'
]:
    story.append(para(t, S['body']))
story.append(PageBreak())

# Page 20: governance
story.append(para('7. Data governance and regional regulation', S['h1']))
for t in [
    'United States. FDA regulates digital mental-health devices through PMA, De Novo and 510(k) pathways [37]; FTC and HHS/FTC rules address deceptive claims and health-data breaches [44]. HIPAA covers covered entities and business associates, but consumer app data stored outside that relationship may fall outside HIPAA [44][45].',
    'EU and Germany. GDPR governs health data, and the MDR/MDCG guidance shapes clinical evaluation of software devices [43][44]. Germany adds the DiGA listing and reimbursement route, with BfArM as the public regulator [19][20].',
    'United Kingdom and Australia. UK oversight involves MHRA, NICE and ORCHA; Australia involves TGA, AHPRA and RANZCP guidance [44]. The TGA DMHT exclusion is conditional on guideline references being displayed and reviewable by users [40][41].',
    'India and other LMICs. Standalone health apps are not fully covered by the Medical Device Rules 2017, leaving privacy and claim-accuracy concerns [44]. Cross-region reviews recommend tiered regulation and clearer consent practices [44][45][46].',
    'WHO perspective. The 2026 WHO/Europe report calls for risk-proportionate regulation, continuous post-market surveillance, plain-language disclosure of significant software changes, lived-experience input and attention to cultural bias [42]. It is post-window policy context, not trial evidence.',
    'Practical consequence for PRO data: symptom scores are sensitive health data, and cross-border secondary use should be governed explicitly. Where this report cannot verify a platform’s actual data practice, no claim is made.'
]:
    story.append(para(t, S['body']))
story.append(PageBreak())

# Page 21: policy box + limitations
story.append(para('8. Policy recommendations', S['h1']))
box_rows = [[para(
    '1. Require a core PRO bundle: PHQ-9 or a condition-validated equivalent plus GAD-7, a function measure (WSAS/WHODAS), a well-being measure (WHO-5/WEMWBS) and a sleep item where indicated [7][32][33]. '
    '2. Mandate adverse-event reporting in every trial and link prescription digital therapeutics to active post-market surveillance [38][39][42]. '
    '3. Report MCID-relevant change (PHQ-9 >=5 points, GAD-7 >=4 points) alongside standardized effect sizes [49]. '
    '4. Publish registry-specified endpoints and follow-up durations before launch; count null trials in evidence summaries [5][6][22]. '
    '5. Treat vendor-authored observational analyses as hypothesis-generating; require independent replication before payer adoption [4][13][23]. '
    '6. Make data governance auditable: consent, retention, third-party sharing and cross-border transfers should be disclosed in plain language [42][44][45].', S['body'])]]
box = Table(box_rows, colWidths=[W])
box.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#eef4fb')),
    ('BOX',(0,0),(-1,-1),1.0,colors.HexColor('#13315c')),
    ('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10),
]))
story.append(box)
story.append(Spacer(1, 8*mm))
story.append(para('Limitations', S['h2']))
story.append(para('This is a targeted, web-search-based comparative review, not a registered systematic review with duplicate screening. Search-backend record counts were not retained, so the PRISMA-style flow is descriptive. Several pivotal studies are vendor-affiliated or use waitlist controls; both are labelled in text. Effect sizes were extracted from publications as reported and were not recomputed. 2026 sources are used only as flagged context. The heat map counts documented study-region-outcome observations, not unique patients or platform market share.', S['body']))
story.append(para('Analyst estimate (explicit): heat-map cell values are counts of dataset rows meeting a criterion, derived from the audited dataset JSON shipped with this report; they are not published statistics.', S['note']))
story.append(PageBreak())

# Page 22: PRISMA-style appendix
story.append(para('Appendix A. PRISMA-style search strategy', S['h1']))
story.append(para('Search date: 2026-11-29. Interfaces: web_search and web_extract. No vendor API, credentialed database or social platform was used. Queries executed (verbatim, abbreviated only by line wrapping):', S['small']))
queries = [
 'Woebot randomized controlled trial PHQ-9 GAD-7 2021 2022',
 'Wysa randomized controlled trial PHQ-9 GAD-7 2022 2023 digital mental health',
 'SilverCloud Health randomized controlled trial PHQ-9 GAD-7 2020 2021',
 'MindSpot randomized controlled trial PHQ-9 GAD-7 Australia 2020 2021',
 'This Way Up randomized controlled trial PHQ-9 GAD-7 Australia 2020 2021',
 'Deprexis DiGA randomized controlled trial PHQ-9 Germany digital therapeutic',
 'Headspace randomized controlled trial GAD-7 PHQ-9 mindfulness app',
 'SPARX randomized controlled trial adolescents depression New Zealand',
 'site:fda.gov digital mental health therapeutic draft guidance 2025',
 'FDA MAUDE adverse events digital mental health app depression chatbot',
 'TGA Australia digital mental health apps regulation therapeutic goods',
 'BfArM DiGA digital health applications Germany list Deprexis official',
 'WHO-5 wellbeing measure digital mental health randomized trial',
 'Calm app randomized controlled trial anxiety depression sleep outcomes',
 'Somryst FDA cleared insomnia digital therapeutic randomized controlled trial',
 'MoodGYM randomized controlled trial depression outcomes Australia',
 'Woebot perinatal postpartum randomized controlled trial PHQ-9 EPDS',
 'systematic review patient-reported outcome measures digital mental health trials',
 'mental health app privacy data governance GDPR HIPAA comparative study',
 'iFightDepression randomized controlled trial PHQ-9 Europe',
 'Therabot randomized controlled trial generative AI chatbot depression',
 'European Medicines Agency digital therapeutics MDR software medical device',
 'Digital mental health intervention low middle income countries evidence gap',
 'PHTI virtual solutions depression anxiety evaluation report',
 'JAMA Network Open comparative effectiveness digital interventions 2024',
 'FDA DHAC November 6 2025 generative AI mental health devices'
]
qrows = [[para(escape(f'{i+1}. {q}'), S['tiny']) for i,q in enumerate(queries[:13])],
         [para(escape(f'{i+14}. {q}'), S['tiny']) for i,q in enumerate(queries[13:])]]
qt = Table(qrows, colWidths=[W/2-4, W/2-4])
qt.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
                        ('GRID',(0,0),(-1,-1),0.3,colors.HexColor('#c8d2df')),
                        ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
                        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story.append(qt)
story.append(Spacer(1, 5*mm))
story.append(para('Screening and inclusion', S['h2']))
for t in [
    'Records: 26 query result sets inspected; 55 unique sources retained after deduplication and relevance screening. Eligibility: named platform/module, PRO or regulator endpoint data, and retrievable source. Exclusions: China-only primary market; opinion pieces without extractable data; duplicate registry entries; sources that could not be opened or matched to a claim.',
    'Data extracted: platform, region, study design, sample size, follow-up, PRO instrument, published effect estimate, comparator, vendor affiliation, and regulator context. Quality was assessed narratively (randomization, control type, attrition, AE reporting), not with a formal RoB tool.',
    'Evidence window deviations: foundational trials before 2020 are retained only where needed to interpret 2020-2025 evidence [1][10][15][21][28][29][30]; post-window 2026 sources are explicitly flagged [5][22][42][50].'
]:
    story.append(para(t, S['small']))
story.append(PageBreak())

# Pages 23-24+: numbered sources
story.append(para('Sources', S['h1']))
source_items = []
for sid, s in SOURCES.items():
    source_items.append(para(f'[{sid}] {escape(s["title"])}. {escape(s["url"])}', S['tiny']))
    source_items.append(Spacer(1, 1.4))
story.extend(source_items)

doc.build(story)

# ---------------------------------------------------------------------------
# DOCX annotated bibliography
# ---------------------------------------------------------------------------
d = Document()
sec = d.sections[0]
sec.left_margin = Inches(0.85); sec.right_margin = Inches(0.85)
d.styles['Normal'].font.name = 'Calibri'
d.styles['Normal'].font.size = Pt(10)
h = d.add_heading('Annotated bibliography', level=0)
p = d.add_paragraph()
p.add_run(f"{META['title']}\n").bold = True
p.add_run(f"BOUNTY_ID: {META['bounty_id']} | ORDER_ID: {META['order_id']} | Date: {META['date']}\n")
p.add_run(f"{len(SOURCES)} numbered entries. Independent, vendor-affiliated, regulator and post-window sources are distinguished in the annotations. No external links were verified after generation; URLs are as retrieved on 2026-11-29.")
for sid, s in SOURCES.items():
    hp = d.add_heading(level=2)
    hp.add_run(f'[{sid}] {s["title"]}')
    ap = d.add_paragraph()
    ap.add_run('Annotation: ').bold = True
    ap.add_run(s['summary'])
    up = d.add_paragraph()
    up.add_run('URL: ').italic = True
    up.add_run(s['url'])
d.save(DOCX_PATH)

# ---------------------------------------------------------------------------
# Heat-map PNG + CSV dataset appendix
# ---------------------------------------------------------------------------
import csv
with open(CSV_PATH, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['platform','role','region'] + OUTCOMES + ['source_ids'])
    for r in HEAT_ROWS:
        w.writerow([r['platform'], r['role'], r['region']] + r['flags'] + [';'.join(str(i) for i in r['sources'])])

counts = [[sum(1 for r in HEAT_ROWS if r['region'] == reg and r['flags'][j] == 1)
           for j in range(len(OUTCOMES))] for reg in REGIONS]
maxc = max(max(row) for row in counts) or 1

def font(size, bold=False):
    candidates = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
    for c in candidates:
        try:
            return ImageFont.truetype(c, size)
        except OSError:
            pass
    return ImageFont.load_default()

CW, CH, LEFT, TOP = 300, 132, 640, 330
WIDTH = LEFT + CW*len(OUTCOMES) + 140
HEIGHT = TOP + CH*len(REGIONS) + 330
img = Image.new('RGB', (WIDTH, HEIGHT), '#f7f9fc')
dr = ImageDraw.Draw(img)
f_title = font(70, True); f_sub = font(38); f_lab = font(40, True)
f_cell = font(62, True); f_small = font(30); f_note = font(33)
dr.text((70, 55), 'Evidence density: region x outcome type', font=f_title, fill='#0b2545')
dr.text((72, 150), f'BOUNTY_ID {META["bounty_id"]}  |  {META["date"]}  |  {len(HEAT_ROWS)} documented study-region-outcome rows', font=f_sub, fill='#44546a')
dr.text((72, 215), 'Cell = count of dataset rows with documented evidence for that region/outcome pair (auditable in companion CSV + JSON).', font=f_small, fill='#5b6b82')

def color_for(v):
    if v == 0: return '#e8edf3', '#7b8794'
    frac = v / maxc
    if frac < 0.34: return '#cfe3d5', '#1b4332'
    if frac < 0.67: return '#8fbf9f', '#0b2f22'
    return '#3f7d58', '#ffffff'

for j, oc in enumerate(OUTCOMES):
    x = LEFT + j*CW
    parts = oc.split(' / ')
    hfont = f_lab if dr.textbbox((0,0), parts[0], font=f_lab)[2] <= CW-24 else font(31, True)
    dr.text((x+12, TOP-105), parts[0], font=hfont, fill='#13315c')
    dr.text((x+12, TOP-55), '/ '.join(parts[1:]), font=f_small, fill='#52657d')
for i, reg in enumerate(REGIONS):
    y = TOP + i*CH
    dr.text((70, y+38), reg, font=f_lab, fill='#13315c')
    for j in range(len(OUTCOMES)):
        v = counts[i][j]
        bg, fg = color_for(v)
        x = LEFT + j*CW
        dr.rectangle([x+6, y+6, x+CW-10, y+CH-10], fill=bg, outline='#b9c5d3', width=3)
        bb = dr.textbbox((0,0), str(v), font=f_cell)
        dr.text((x + (CW-10-6-(bb[2]-bb[0]))//2 + 6, y + (CH-16-(bb[3]-bb[1]))//2), str(v), font=f_cell, fill=fg)
legend_y = TOP + CH*len(REGIONS) + 35
dr.text((72, legend_y), 'Scale: 0 = no documented row; darker green = more documented rows. Max cell = ' + str(maxc) + '.', font=f_note, fill='#334e68')
dr.text((72, legend_y+55), 'Interpretation: counts are evidence-density proxies, not effect sizes, patient numbers, or platform quality ratings.', font=f_note, fill='#334e68')
dr.text((72, legend_y+110), 'Sources: bountix_' + BID + '_dataset.json and _heatmap_dataset.csv. Counts are analyst-derived from cited rows.', font=f_small, fill='#5b6b82')
img.save(PNG_PATH, optimize=True)

# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------
r = PdfReader(str(PDF_PATH))
pages = len(r.pages)
cover = (r.pages[0].extract_text() or '')
assert 20 <= pages <= 25, f'PDF page count out of range: {pages}'
assert PDF_PATH.stat().st_size > 20_000, 'PDF too small'
assert META['bounty_id'] in cover and META['title'] in cover, 'cover text mismatch'
chk = Document(DOCX_PATH)
assert len(chk.paragraphs) >= len(SOURCES)*3, 'bibliography too short'
with Image.open(PNG_PATH) as im:
    assert im.size[0] >= 2000 and im.size[1] >= 1200, 'dashboard too small'
assert PNG_PATH.stat().st_size > 40_000, 'dashboard file too small'
assert len(SOURCES) >= 25 and len(PLATFORMS) == 12 and len(HEAT_ROWS) == 17

print(json.dumps({
    'pdf': str(PDF_PATH), 'pdf_pages': pages, 'pdf_bytes': PDF_PATH.stat().st_size,
    'docx': str(DOCX_PATH), 'docx_bytes': DOCX_PATH.stat().st_size,
    'png': str(PNG_PATH), 'png_bytes': PNG_PATH.stat().st_size, 'png_size': im.size,
    'csv': str(CSV_PATH), 'sources_cited': len(SOURCES),
    'platforms_profiled': len(PLATFORMS), 'heatmap_rows': len(HEAT_ROWS),
    'heatmap_counts': counts, 'pypdf_verification': 'PASS',
    'cover_checks': 'PASS'
}, indent=2))
