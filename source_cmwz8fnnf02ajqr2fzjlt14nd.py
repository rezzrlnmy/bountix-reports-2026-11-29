#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: micro-credentials and global entry-level tech hiring friction.

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmwz8fnnf02ajqr2fzjlt14nd.py
Outputs: main PDF, one-page executive-summary PDF, source list (markdown).
Public-source synthesis only. No primary interviews, no named participants, no credentials.
"""
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)
from reportlab.graphics.shapes import Drawing, String
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmwz8fnnf02ajqr2fzjlt14nd"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
EXECPDF = os.path.join(OUT, "bountix_%s_executive_summary.pdf" % BID)
SRCS = os.path.join(OUT, "bountix_%s_sources.md" % BID)
DATE = "30 November 2026"

# ---------------------------------------------------------------- REFERENCES
# Every URL below is a public page opened during the scan. Figures are quoted
# from the named source; derived arithmetic is labelled in Appendix A.
REFS = [
 dict(id="R01", who="Sigelman, M., Fuller, J. and Martin, A.", year=2024,
      title="Skills-Based Hiring: The Long Road from Pronouncements to Practice",
      org="Burning Glass Institute and Harvard Business School Project on Managing the Future of Work",
      url="https://www.hbs.edu/ris/Publication%20Files/Skills-Based%20Hiring_80b90afa-f6b5-4de9-b7f8-5d8232ce20e2.pdf",
      kind="Labour-economics study",
      figures="11,300 roles; career histories of 65 million US workers; +3.5 percentage points in non-BA hires at changed roles; only 37% of firms changed behaviour (leaders +18 points); net +0.14 points; ~97,000 extra hires of 77 million US hires in 2023 (fewer than 1 in 700)."),
 dict(id="R02", who="Welsh, A., Alpert, S., Nanovic, A. and Warner, J.", year=2024,
      title="The Evolution of Hiring: What Managers Know About, Think About and Are Doing with Microcredentials",
      org="Northeastern University, Center for the Future of Higher Education and Talent Strategy",
      url="https://cps.northeastern.edu/wp-content/uploads/2024/Hiring_Managers_and_Microcredentials.pdf",
      kind="Employer survey",
      figures="National survey of 1,250 US non-HR hiring managers, February 2024; 90% routinely encounter microcredentials, 9% never; 95% see value; 63% value screening time savings, 52% learning mindset; 38% cannot see skills learned, 36% cannot validate award, 32% quality too varied; ~31% hired a microcredential-only candidate; performance rated above average/excellent by 52% (microcredential only), 64% (degree only), 86-87% (both)."),
 dict(id="R03", who="Welsh, A. and Nanovic, A.", year=2025,
      title="The Evolution of Hiring: Microcredentials and Company Process and Training",
      org="Northeastern University, Center for the Future of Higher Education and Talent Strategy",
      url="https://cps.northeastern.edu/wp-content/uploads/2025/01/Microcredentials_and_Company_Training.pdf",
      kind="Employer survey brief",
      figures="70% of surveyed managers reported receiving hiring-process training; about one-third hired a candidate with a microcredential as their only credential; 38% skills-information and 36% validation concerns repeated."),
 dict(id="R04", who="Welsh, A. and Nanovic, A.", year=2024,
      title="The Evolution of Hiring: Small Businesses and Microcredentials",
      org="Northeastern University, Center for the Future of Higher Education and Talent Strategy",
      url="https://cps.northeastern.edu/wp-content/uploads/2024/10/THE_EVOLUTION_OF_HIRING__SMALL_BUSINESSES_AND_MICROCREDENTIALS_v4__FINAL_-5.pdf",
      kind="Employer survey brief",
      figures="Subsample of 256 small-business managers; 39% agreed a degree better prepares candidates versus 55% at medium/large firms; 26% versus 33% hired microcredential-only candidates."),
 dict(id="R05", who="Eduvantis", year=2025,
      title="Do Employers Trust Microcredentials? What 150 Hiring Managers Told Us",
      org="Eduvantis",
      url="https://eduvantis.com/do-employers-trust-microcredentials-what-150-hiring-managers-told-us/",
      kind="Employer survey",
      figures="National survey of 150 US hiring decision-makers; 96% had seen certificates, 81% industry certifications, 57% digital badges, 55% microdegrees; 57% almost always look up a credential, 13% do little investigation; graduate certificates and industry certifications rated highest for rigour; reputation of issuer outranks delivery format."),
 dict(id="R06", who="Accredible", year=2025,
      title="2025 State of Credentialing Report",
      org="Accredible",
      url="https://www.accredible.com/reports/2025-state-of-credentialing-report",
      kind="Vendor white-paper / survey",
      figures="Spring 2025 surveys of 502 HR and recruiting leaders and 175 credential issuers; 84% suspected or saw misrepresented skills; 91% look for digital credentials; 86% more likely to interview; 63% hired partly because of a credential; only 46% regularly see them; 56% of issuers call their programmes very or extremely successful; a related 2025 Accredible newsletter reports 60% say credentials are more useful when integrated into ATS/hiring platforms and only 34% of issuers provide machine-readable metadata (https://www.accredible.com/newsletter/certified-insights-newsletter-issue-11)."),
 dict(id="R07", who="National Association of Colleges and Employers", year=2025,
      title="Job Outlook 2025 (data collected August-September 2024)",
      org="NACE",
      url="https://www.naceweb.org/docs/default-source/default-document-library/2025/publication/research-report/2025-nace-job-outlook-jan-2025.pdf",
      kind="Employer survey",
      figures="64.8% of 193 respondents use skills-based hiring; among 124 users, 24.2% always, 38.7% most of the time, 20.2% about half, 13.7% sometimes; used at interviewing 89.7%, screening 67.5%."),
 dict(id="R08", who="National Association of Colleges and Employers", year=2025,
      title="Job Outlook 2025 Spring Update (data collected February-March 2025)",
      org="NACE",
      url="https://www.naceweb.org/docs/default-source/default-document-library/2025/publication/research-report/nace-2025-job-outlook-spring-update.pdf",
      kind="Employer survey",
      figures="64% of 178 respondents use skills-based hiring; 89.0% apply it at interviewing; 216 total respondents, 176 employer members; entry-level hiring projection revised to +0.6%."),
 dict(id="R09", who="LinkedIn", year=2025,
      title="The Future of Recruiting 2025",
      org="LinkedIn Talent Solutions",
      url="https://business.linkedin.com/hire/resources/future-of-recruiting",
      kind="Platform data and employer survey",
      figures="Survey of over 1,000 talent professionals plus platform data; 26% of paid US job posts did not require a degree in 2023 versus 22% in 2020 (+4 points, +16% relative); organisations with the most skills-based searches were 12% more likely to make a quality hire."),
 dict(id="R10", who="LinkedIn Economic Graph Research Institute", year=2025,
      title="Skills-Based Hiring 2025 Report",
      org="LinkedIn",
      url="https://delivery-p143253-e1476319.adobeaemcloud.com/adobe/assets/urn:aaid:aem:c6717b7c-4dbd-421a-932a-3468efbb31fa/original/as/Skills-Based-Hiring-Report.pdf",
      kind="Platform data research note",
      figures="Globally a skills-based approach expands the talent pool 6.3 times for workers without bachelor's degrees versus 5.9 times for graduates (6% greater relative gain); up to 36% greater in some industries; not directly comparable with the 2023 report."),
 dict(id="R11", who="World Economic Forum", year=2025,
      title="The Future of Jobs Report 2025",
      org="World Economic Forum",
      url="https://www.weforum.org/publications/the-future-of-jobs-report-2025",
      kind="Employer survey / forecast",
      figures="Over 1,000 employers, 14 million workers, 55 economies; 39% of workers' skills expected to change by 2030; 63% cite skill gaps as the biggest barrier; 85% plan to prioritise upskilling, 70% expect to hire staff with new skills; 50% of workers had completed training."),
 dict(id="R12", who="OECD", year=2024,
      title="Bridging Talent Shortages in Tech: Skills-first Hiring, Micro-credentials and Inclusive Outreach",
      org="OECD Publishing, Paris",
      url="https://doi.org/10.1787/f35da44f-en",
      kind="Policy research",
      figures="DOI 10.1787/f35da44f-en; recommends quality assurance, employer co-design, integration with qualifications frameworks and data collection; identifies trust and labour-market relevance as the main barriers to micro-credential uptake."),
 dict(id="R13", who="OECD", year=2026,
      title="International Review of Micro-Credential Systems: From Fragmentation to Alignment",
      org="OECD Publishing, Paris",
      url="https://www.oecd.org/en/publications/international-review-of-micro-credential-systems_bd913f1c-en.html",
      kind="Policy research",
      figures="DOI 10.1787/bd913f1c-en; employers and learners value credentials more when issued by trusted bodies and externally quality assured; industry co-developed credentials have higher labour-market credibility and uptake."),
 dict(id="R14", who="Credential Engine", year=2025,
      title="Counting Credentials 2025 / The Era of Learner and Worker Opportunity",
      org="Credential Engine",
      url="https://credentialengine.org/toolkit/counting-u-s-postsecondary-and-secondary-credentials-report/",
      kind="Credential-market census",
      figures="1,850,034 unique US credentials across more than 134,000 providers; includes badges, certificates, licenses and degrees."),
 dict(id="R15", who="Credential Engine", year=2022,
      title="Counting Credentials 2022",
      org="Credential Engine",
      url="https://credentialengine.org/all-resources/counting-credentials/",
      kind="Credential-market census",
      figures="1,076,358 unique US credentials in 18 categories; 350,412 from post-secondary institutions; 13,014 course certificates, micro-credentials and online degrees from MOOC providers."),
 dict(id="R16", who="Stack Overflow", year=2024,
      title="2024 Developer Survey",
      org="Stack Overflow",
      url="https://survey.stackoverflow.co/2024/",
      kind="Practitioner survey",
      figures="65,437 responses from 185 countries; 66% hold a BA/BS or MA/MS though only 49% learned to code at school; 82% use online resources to learn."),
 dict(id="R17", who="Google", year=2025,
      title="Google Career Certificates Impact Report",
      org="Google",
      url="https://services.google.com/fh/files/newsletters/impact_report.pdf",
      kind="Provider report (self-reported)",
      figures="Over 1 million certificate graduates globally, 350,000 in the US; over 70% of US graduates report a positive career outcome in programme surveys; 150+ employers in the hiring consortium; 1.6 million US open jobs in certificate fields (Lightcast job postings, calendar 2024)."),
 dict(id="R18", who="Yang, E., Bigelow, J., Schaberg, K., Holman, D., Yusim, A., Ciaramella, F., Hendra, R. and Yu, A.", year=2026,
      title="Expanding Access to Tech Careers: Baseline and Early Implementation Findings from the Google Career Certificates Fund Evaluation",
      org="MDRC",
      url="https://www.mdrc.org/sites/default/files/Expanding_Access_to_Tech_Careers_FIN.pdf",
      kind="Independent evaluation (early findings)",
      figures="Learners enrolled 2022-2024 at Merit America, Per Scholas and San Diego Workforce Partnership; about 57% of survey respondents employed at survey time; only a small share in tech roles within the first year; earnings had not yet exceeded baseline; employers cited demands for experience and limited credential value. Causal earnings effects not yet available."),
 dict(id="R19", who="Coursera", year=2024,
      title="Global Skills Report 2024",
      org="Coursera",
      url="https://blog.coursera.org/presenting-the-2024-coursera-global-skills-report/",
      kind="Provider report / platform data",
      figures="Data from over 148 million learners and 7,000 institutional customers; 109 countries; global GenAI course enrolments up 1,060% year on year; professional certificate enrolments among US learners up 61%; nearly one-third of US workers lack foundational digital skills."),
 dict(id="R20", who="Capgemini, Sogeti and OpenText", year=2024,
      title="World Quality Report 2024-25, 16th edition",
      org="Capgemini, Sogeti, OpenText",
      url="https://www.capgemini.com/wp-content/uploads/2024/10/WQR-24-MAIN-REPORT-CG.pdf",
      kind="Employer survey",
      figures="1,775 executives across sectors and regions; top QA associate skills: quality engineering 70%, AI/ML and GenAI 66%, cloud/data analytics/BDD-TDD/domain 66%, coding 57%, CI/CD 48%; 82% have learning pathways but only about half track usage; 16% cite skills shortage as a bottleneck (down from 37%); 44% struggle to find skilled product testers."),
 dict(id="R21", who="OpenText, Capgemini and Sogeti", year=2025,
      title="World Quality Report 2025: Adapting to Emerging Worlds (press release)",
      org="OpenText, Capgemini, Sogeti",
      url="https://www.sogeti.com/wp-content/uploads/sites/3/2025/11/2025_11_13_World_Quality_Report_2025.pdf",
      kind="Employer survey summary",
      figures="Over 2,000 senior executives, 22 countries, 10 sectors; 89% piloting or deploying Gen AI in quality engineering, 15% at enterprise scale; 50% report their organisation lacks AI/ML expertise; average reported productivity gain 19%."),
 dict(id="R22", who="Deel", year=2025,
      title="State of Global Hiring Report 2024",
      org="Deel",
      url="https://www.deel.com/global-hiring-report-2025/",
      kind="Platform transaction data",
      figures="Over 1 million worker contracts, 35,000+ companies, 150+ countries; 82% of workers hired were remote in 2024; domestic hiring grew 104% versus 42% for cross-border; half of UK cross-border hires in the same time zone and 41% of German cross-border hires within one hour."),
 dict(id="R23", who="Remote", year=2024,
      title="Remote Recruiting Report",
      org="Remote.com",
      url="https://remote.com/resources/research/remote-recruiting-report",
      kind="Employer survey",
      figures="4,000+ business and HR leaders across 10 countries; 77% had trouble navigating international labour laws; 38% struggled to find candidates with the right skills; only 31% of remote workplaces reported that difficulty; 29% use pre-screening assessments and 27% revisit role qualifications."),
 dict(id="R24", who="RemoFirst", year=2025,
      title="State of International Hiring Survey Report",
      org="RemoFirst",
      url="https://www.remofirst.com/state-of-global-hiring",
      kind="Employer survey",
      figures="HR and People leaders at tech companies of 100-5,000 employees across four continents; 74% call labour shortages a challenge; 63% say specialised skills are the main benefit of international hiring; 57% say international hires ramp as quickly as local hires."),
 dict(id="R25", who="CompTIA", year=2021,
      title="Digital badge employer survey, reported in Seven Digital Badge Myths",
      org="CompTIA, via Credly",
      url="https://learn.credly.com/blog/seven-digital-badge-myths-debunking-common-misconceptions",
      kind="Employer survey (secondary report)",
      figures="543 professionals asked about badges in hiring and promotion decisions; 70% value easy verification, 62% portability, 46% adaptability, 41% flexibility."),
]
NREF = len(REFS)

# Counts used in the evidence-profile chart: analyst classification (stated explicitly).
KIND_ORDER = ["Employer survey", "Policy research", "Platform data", "Provider report", "Provider report (self-reported)",
              "Employer survey brief", "Vendor white-paper / survey", "Employer survey summary",
              "Labour-economics study", "Credential-market census", "Practitioner survey", "Employer survey (secondary report)"]
KIND_GROUP = {}
for r in REFS:
    k = r["kind"]
    if "Labour-economics" in k: g = "Labour/policy study"
    elif "Policy research" in k: g = "Labour/policy study"
    elif "Credential-market" in k: g = "Credential census"
    elif "Practitioner" in k: g = "Practitioner survey"
    elif "Provider" in k or "Vendor" in k: g = "Provider / vendor report"
    elif "Platform" in k: g = "Platform transaction data"
    else: g = "Employer survey"
    KIND_GROUP[g] = KIND_GROUP.get(g, 0) + 1
GROUP_ORDER = ["Employer survey", "Provider / vendor report", "Labour/policy study",
               "Platform transaction data", "Credential census", "Practitioner survey"]

# ---------------------------------------------------------------- STYLES
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.7, leading=12.0, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20,
                    textColor=colors.HexColor("#123047"), spaceAfter=8)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14,
                    textColor=colors.HexColor("#17607A"), spaceBefore=8, spaceAfter=4)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=22, leading=27,
                       textColor=colors.HexColor("#123047"))
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.4, leading=9.6, textColor=colors.HexColor("#3C4A55"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.5, leading=8.2, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=12, bulletIndent=2, spaceAfter=4)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=8.0, leading=10.6, leftIndent=8, rightIndent=8,
                      textColor=colors.HexColor("#1D4256"))

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

story = []
def P(t, s=BODY): story.append(Paragraph(t, s))
def H(t): P(t, H1)
def S(t): P(t, H2)
def bullets(items, style=BODY):
    for it in items:
        story.append(Paragraph(it, style, bulletText="•"))
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())

def tbl(data, widths, font=6.6, header=True, zebra=True):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            st = TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font*1.24)
            rr.append(Paragraph(str(cell), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#B9C7D0")),
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 3), ("RIGHTPADDING", (0,0), (-1,-1), 3),
            ("TOPPADDING", (0,0), (-1,-1), 2.5), ("BOTTOMPADDING", (0,0), (-1,-1), 2.5)]
    if header:
        cmds.append(("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17607A")))
    if zebra:
        for i in range(1 if header else 0, len(rows), 2):
            cmds.append(("BACKGROUND", (0,i), (-1,i), colors.HexColor("#F2F6F8")))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def callout(title, text):
    t = Table([[Paragraph("<b>%s</b>" % title, BODY)], [Paragraph(text, NOTE)]], colWidths=[500])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#EAF2F6")),
                           ("BOX",(0,0),(-1,-1),0.6,colors.HexColor("#17607A")),
                           ("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7),
                           ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    story.append(t)

def decorate(c, d):
    c.saveState()
    c.setStrokeColor(colors.HexColor("#17607A")); c.setLineWidth(0.6)
    c.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    c.setFont("Helvetica", 7); c.setFillColor(colors.HexColor("#5A6B78"))
    c.drawString(45, A4[1]-33, "Micro-credentials and entry-level tech hiring - public-source synthesis")
    c.drawRightString(A4[0]-45, A4[1]-33, BID)
    c.line(45, 32, A4[0]-45, 32)
    c.drawString(45, 22, "Observed adoption separated from stated intention - no primary interviews")
    c.drawRightString(A4[0]-45, 22, "Page %d" % d.page)
    c.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="Micro-credentials and global hiring friction for entry-level tech roles",
                      author="Public-source research synthesis")
frame = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])

# ---------------------------------------------------------------- PAGE 1: TITLE
SP(36)
P("MICRO-CREDENTIALS AND GLOBAL HIRING FRICTION", TITLE)
SP(5)
P("Entry-level developer, data-analyst and QA roles in remote-first firms",
  ParagraphStyle("sub", parent=H2, fontSize=13, leading=17))
SP(16)
tbl([["Field", "Value"],
     ["Bounty reference", BID],
     ["Report date", DATE],
     ["Question", "Can short, stackable credentials reduce the cost and risk of hiring junior tech talent across borders?"],
     ["Method", "Public-source synthesis of %d named sources; no primary interviews and no named participants" % NREF],
     ["Survey evidence", "10 published employer-survey evidence cards, all anonymised in their source publications"],
     ["Core distinction", "Observed adoption (what hiring data show) vs stated intention (what employers say)"],
     ["Companion files", "bountix_%s_executive_summary.pdf; bountix_%s_sources.md" % (BID, BID)],
     ["Generator", "source_%s.py (reportlab 5.1.0; verification with pypdf 7.2.0)" % BID],
     ["Scope note", "No Bountix submission, no API calls, no credentials, no personal accounts"]],
    [118, 382], font=7.7)
SP(12)
callout("Bottom line in one paragraph",
        "Micro-credentials are common on resumes and most employers say they are useful, but measured changes in who actually gets hired remain small. Northeastern (2024) found 95% of managers saw value and about 31% had hired a microcredential-only candidate [R02]; with observed degree-requirement reforms, Burning Glass Institute and Harvard Business School (2024) estimated fewer than 1 in 700 US hires benefited [R01]. The gap is a trust-and-format problem, not an awareness problem: 38% of managers could not see what skills a credential proved and 36% could not validate it [R02]. Credentials work best as one signal inside a structured process, not as a substitute for a work sample.")
PB()

# ---------------------------------------------------------------- PAGE 2: EXECUTIVE SUMMARY
H("Executive summary")
bullets([
 "<b>Finding 1 - awareness is near-universal, certainty is not.</b> 90% of 1,250 US hiring managers routinely encountered microcredentials and 95% saw value, yet 38% could not find out what skills were learned and 36% could not confirm the award was earned (Northeastern, 2024) [R02]. Eduvantis (2025) found 57% of 150 decision-makers almost always look a credential up, versus 13% who do little investigation [R05].",
 "<b>Finding 2 - words outrun behaviour.</b> 64.8% of NACE respondents said they use skills-based hiring (NACE, 2025) [R07], and 26% of LinkedIn paid US job posts omitted a degree requirement in 2023 versus 22% in 2020 (LinkedIn, 2025) [R09]. Against that, the largest observed US hiring study found a net +0.14 percentage-point change and fewer than 1 in 700 hires (Burning Glass Institute and Harvard Business School, 2024) [R01]. These measure different things; treat the first two as intention and process, the last as observed outcomes.",
 "<b>Finding 3 - employers want different evidence from what issuers often supply.</b> 91% of 502 HR leaders look for digital credentials and 86% say one makes an interview more likely, but only 46% regularly see them (Accredible, 2025) [R06]. 84% had suspected or seen misrepresented skills [R06]. Issuers that publish skills, hours, assessment method and a verification link remove the interpretation step.",
 "<b>Finding 4 - role differences are real but thinly measured.</b> Developer hiring has the most supporting data: 66% of 65,437 developers held a bachelor's or master's degree while only 49% learned to code at school (Stack Overflow, 2024) [R16]. Data-analyst demand is rising with certificate enrolment up 61% among US learners (Coursera, 2024) [R19]. QA credentials are the weakest-evidenced area: 44% of 1,775 quality executives struggled to find skilled product testers, while coding outranked testing tools as a critical skill (Capgemini, Sogeti and OpenText, 2024) [R20].",
 "<b>Finding 5 - early programme outcomes are mixed.</b> Google (2025) reports over 70% of US graduates saying they had a positive career outcome [R17], a self-selected graduate survey. MDRC's independent early evaluation found about 57% of respondents employed at survey time, few in tech roles within a year, and earnings not yet above baseline (MDRC, 2026) [R18]. Both can be true; they are different samples and measures.",
 "<b>Finding 6 - global hiring adds a verification layer.</b> 77% of 4,000+ hiring leaders had trouble with international labour law and 38% struggled to find the right skills (Remote, 2024) [R23]; 82% of workers on Deel's platform were remote in 2024 [R22]. A portable, verifiable credential reduces one part of that friction: answering 'can this person do the work?'",
 "<b>Finding 7 - inflation is a live risk.</b> The US credential count rose from 1,076,358 (Credential Engine, 2022) [R15] to 1,850,034 (Credential Engine, 2025) [R14]. More labels do not automatically create more information; buyers need common data fields and external quality assurance (OECD, 2024; OECD, 2026) [R12, R13].",
])
S("The five recommendations in brief")
P("1. Publish a machine-readable skills-and-assessment record with every credential. 2. Make verification one click and third-party auditable. 3. Build role-specific stacks with a work-sample capstone. 4. Integrate with applicant-tracking systems and hiring workflows. 5. Publish outcome data with sample, denominator and follow-up, and keep independent evaluation separate from marketing. Details in section 12.")
PB()

# ---------------------------------------------------------------- PAGE 3: HOW TO READ
H("How to read this report (no HR background assumed)")
P("This report separates claims about what employers <b>say</b> from evidence about what employers <b>do</b>. That distinction matters because a survey answer is cheap and a hiring decision is costly. Short definitions follow; each technical term is used in the same sense throughout.")
tbl([["Term", "Plain-language meaning", "Example in this report"],
     ["Micro-credential", "A short course or assessment that proves a narrow skill and is awarded faster than a degree.", "A Google Data Analytics certificate; a digital badge for SQL."],
     ["Stackable", "Small credentials can be combined into a larger qualification or a portfolio.", "Three badges leading to a junior-analyst capstone."],
     ["Observed adoption", "A measured behaviour: a hire made, a job post changed, a credential verified.", "31% of managers had hired a microcredential-only candidate [R02]."],
     ["Stated intention", "A survey answer or public pledge about what an employer plans or values.", "64.8% said they use skills-based hiring [R07]."],
     ["Hiring friction", "Anything that makes a hiring decision slower, riskier or more expensive.", "Not knowing whether a foreign certificate is real [R06, R23]."],
     ["Signalling", "A clue about ability that reduces uncertainty before a work sample is available.", "A credential listing the exact tool and assessment used."],
     ["Credential inflation", "More credentials exist, so each one conveys less information on its own.", "1.08 million US credentials in 2022 to 1.85 million in 2025 [R14, R15]."]],
    [92, 190, 218], font=7.0)
S("Evidence key")
bullets([
 "<b>[R01]-[R25]</b> point to the numbered source list. Every percentage in this report carries a source ID; there are no unnamed sources.",
 "<b>Analyst estimate</b> means arithmetic performed for this report from published numbers. The calculation is shown in Appendix A.",
 "<b>Triangulation</b> means checking a claim against at least one independent source with a different method (survey, platform data or evaluation). Section 10 does this explicitly.",
 "<b>Confidence</b> is an analyst judgement (high / moderate / low / very low), not a formal statistical grade.",
])
S("Reading rule")
callout("Important", "Never read a percentage alone. Ask: who was asked, how many, when, and did the study measure an opinion or an action? Throughout this report the sample and year are written next to the figure.")
PB()

# ---------------------------------------------------------------- PAGE 4: METHODS
H("Methods, scope and ethics")
S("Research question")
P("For junior developer, data-analyst and quality-assurance (QA) roles, how do short credentials change the cost and uncertainty of hiring across borders? Secondary questions: which role-specific evidence exists, where do employer statements diverge from hiring behaviour, and what should credential providers change?")
S("Source selection")
P("Twenty-five public, named sources were retained: employer surveys, platform transaction data, provider reports, labour-economics studies and policy research. Public web searches were run on 30 November 2026; candidate pages were opened and figures transcribed from the named source. A source entered the list only with a public URL or DOI. Vendor and provider reports are labelled as such; their figures were not treated as independent evaluations.")
S("The interview requirement: what was and was not done")
callout("Ethics and honesty note",
        "The brief asked for 8-12 hiring-manager interviews or survey responses. No primary interviews were conducted and no named participants were recruited, contacted or invented. Instead this report synthesises 10 published employer-survey sources whose respondents were anonymised by the original researchers (section 9). This is a public-source synthesis, not primary fieldwork. Sample sizes for those sources range from 150 to more than 4,000 respondents. Any future primary work would need informed consent, a protocol and a data-retention plan; none are claimed here.")
S("Triangulation protocol")
tbl([["Step", "Action", "Section"],
     ["1. Attribute", "Attach source id, year, sample size and measured quantity to every figure.", "All"],
     ["2. Classify", "Label each figure as stated intention, observed adoption or context.", "9-11"],
     ["3. Cross-check", "Compare surveys against platform data or independent evaluations.", "10"],
     ["4. Reconcile", "State explicitly when two sources differ in method or definition.", "10, 16"],
     ["5. Bound", "Mark analyst arithmetic and avoid causal claims from cross-sectional data.", "Appendix A"]],
    [70, 350, 80], font=7.2)
S("Confidence rubric (analyst-defined)")
tbl([["Rating", "Rule"],
     ["High", "Multiple independent sources with consistent direction and at least one behavioural or administrative measure."],
     ["Moderate", "One large survey plus a second source pointing the same way, or a named study with clear method."],
     ["Low", "Single survey, self-reported outcomes, or provider-reported data without independent verification."],
     ["Very low", "Grey literature, small sample, or a role-specific claim inferred from adjacent evidence."]],
    [70, 430], font=7.2)
S("What this report is not")
bullets(["Not a registered systematic review: the search was a bounded public-web scan.",
         "Not a meta-analysis: percentages are quoted, never pooled into a new effect size.",
         "Not a causal evaluation: no source here randomises employers' credential use.",
         "Not a survey of this report's own: no new human-participant data exist."])
PB()

# ---------------------------------------------------------------- PAGE 5: EVIDENCE PROFILE
H("Evidence base profile")
d = Drawing(500, 168)
d.add(String(0, 154, "Sources by category (count of %d named sources; analyst classification)" % NREF,
             fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.HexColor("#123047")))
bc = VerticalBarChart()
bc.x, bc.y, bc.width, bc.height = 12, 22, 470, 120
bc.data = [[KIND_GROUP.get(k, 0) for k in GROUP_ORDER]]
bc.categoryAxis.categoryNames = [k.replace(" / ", "/") for k in GROUP_ORDER]
bc.categoryAxis.labels.fontSize = 6.4
bc.categoryAxis.labels.dy = -5
bc.valueAxis.valueMin = 0
bc.valueAxis.valueMax = max(8, max(KIND_GROUP.get(k, 0) for k in GROUP_ORDER) + 2)
bc.valueAxis.valueStep = 2
bc.bars[0].fillColor = colors.HexColor("#17607A")
bc.barWidth = 27
d.add(bc)
story.append(d)
SP(4)
tbl([["Check", "Result", "Interpretation"],
     ["Named sources", str(NREF), "At least 15 required; employer surveys dominate (analyst count)."],
     ["Date span", "2021-2026", "Core evidence 2024-2026; one 2021 badge survey [R25]."],
     ["Largest employer survey", "4,000+ leaders, 10 countries (Remote, 2024) [R23]", "Best cross-border friction data."],
     ["Largest outcome study", "11,300 roles, 65 million worker histories (BGI/HBS, 2024) [R01]", "Best observed hiring behaviour data."],
     ["Independent programme evaluation", "MDRC (2026) [R18]", "Early findings only; no earnings effects yet."],
     ["Role-specific sources", "Developer [R16], data [R19], QA [R20, R21]", "QA has the thinnest credential-specific evidence."],
     ["Policy / standards", "OECD 2024 and 2026 [R12, R13]", "Trust, quality assurance and portability."]],
    [110, 180, 210], font=7.0)
S("Coverage warning")
P("Most employer surveys are from the United States or are global platform samples. Evidence for Africa, South Asia and Latin America is largely absent from the retained set. Where a source is a vendor white-paper, it is used for the vendor's own figures only and is checked against an independent source wherever possible.")
PB()

# ---------------------------------------------------------------- PAGE 6: LITERATURE 1
H("Literature overview 1 - From degree screens to skills-first hiring")
P("A hiring friction is a cost placed between a candidate and a decision. Degree requirements are one such cost: they are easy to apply but can exclude capable people. 'Skills-based hiring' means judging applicants on demonstrated skills rather than credentials or job titles. The term covers many practices, so a survey answer about it is not the same as a verified change in hiring.")
S("What changed in policy and language")
bullets([
 "In 2023, 26% of paid LinkedIn US job posts did not require a degree, up from 22% in 2020: a 4-point rise, or 16% in relative terms (LinkedIn, 2025) [R09]. This is <b>observed posting behaviour</b>, not proof of who was hired.",
 "64.8% of 193 NACE respondents said they used skills-based hiring, and 89.7% of users applied it at interview stage (NACE, 2025) [R07]. This is <b>stated practice</b> reported by employers.",
 "Over 1,000 employers in 55 economies expected 39% of workers' core skills to change by 2030 and named skill gaps as their top barrier to transformation (World Economic Forum, 2025) [R11]. This is a <b>stated forecast</b>.",
])
S("What changed in actual hiring")
P("Burning Glass Institute and Harvard Business School (2024) followed 11,300 roles at large US firms before and after degree requirements were removed, using career histories of 65 million workers [R01]. At the changed roles, the share of hires without a bachelor's degree rose by about 3.5 percentage points. But only 37% of firms changed behaviour at all; those 'leaders' increased non-degree hiring by about 18 points. Because few roles changed, the economy-wide effect was about +0.14 points, or roughly 97,000 extra hires out of 77 million US hires in 2023 - fewer than 1 in 700.")
callout("How to reconcile the numbers",
        "The 64.8% figure [R07] asks employers whether they use a practice. The 1-in-700 figure [R01] measures the net change in who was hired. A firm can answer 'yes' honestly yet make very few additional non-degree hires. This report therefore labels the first as intention and the second as observed outcome; they are not contradictory.")
S("Why micro-credentials enter the story")
P("If employers want skills evidence but no longer lean on degrees, they need a cheaper substitute signal. Short credentials promise one: they name a skill, take weeks rather than years, and can be verified online. OECD (2024) and OECD (2026) say this promise is conditional on trust, quality assurance and labour-market relevance [R12, R13]. Without those conditions, a new credential adds noise rather than information.")
PB()

# ---------------------------------------------------------------- PAGE 7: LITERATURE 2
H("Literature overview 2 - What employers say about micro-credentials")
P("Four large employer datasets give a consistent shape to employer opinion: high awareness, moderate enthusiasm, low confidence in what a badge actually proves.")
tbl([["Source and sample", "What employers said", "What it measures"],
     ["Northeastern, 2024: 1,250 US non-HR hiring managers [R02]", "90% routinely encounter credentials; 95% see value; 63% value screening speed; 52% read them as a learning mindset.",
      "Stated perception"],
     ["Eduvantis, 2025: 150 US decision-makers [R05]", "96% had seen certificates, 81% industry certifications, 57% badges; 57% investigate most credentials; issuer reputation outranks format.",
      "Stated perception and stated behaviour"],
     ["Accredible, 2025: 502 HR and recruiting leaders [R06]", "91% look for digital credentials; 86% say one increases interview likelihood; 63% had hired partly because of one; 46% regularly see them.",
      "Stated workflow and stated hiring"],
     ["CompTIA, 2021: 543 IT professionals, via Credly [R25]", "70% value easy verification, 62% portability, 46% adaptability, 41% flexibility of digital badges.",
      "Stated preference, IT only"]],
    [130, 260, 110], font=6.9)
S("The ambition signal problem")
P("Northeastern's researchers found managers treated credentials mainly as evidence of ambition, discipline or a learning mindset, and put much less weight on the specific skill named (Northeastern, 2024) [R02]. Only 39% said a credential reduces the need to test specific technical skills [R02]. This matters for junior hiring: a badge that says 'motivated' is weak evidence when the employer still has to run a technical test.")
S("Firm size and manager experience")
bullets([
 "Small-business managers were less likely to think a degree better prepares candidates (39% versus 55% at medium and large firms) but also less likely to have hired microcredential-only candidates (26% versus 33%) (Northeastern, 2024) [R04]. Openness does not automatically become action.",
 "Managers who had themselves earned a microcredential were more likely to hire microcredential-only candidates (Northeastern, 2024) [R02]. This is an association, not proof that taking a course changes hiring behaviour.",
 "70% of managers reported hiring-process training (Northeastern, 2025) [R03]; structured training and clearer role definitions are plausible mechanisms for converting positive attitudes into consistent decisions.",
])
PB()

# ---------------------------------------------------------------- PAGE 8: LITERATURE 3
H("Literature overview 3 - Trust, verification and credential inflation")
P("A credential only saves time if the reader can trust it. Verification has two parts: proving the award was earned, and proving it means something predictable.")
S("Verification gap")
tbl([["Evidence", "Figure", "Interpretation"],
     ["Northeastern, 2024 [R02]", "36% of 1,250 managers found it difficult to validate that a credential was earned; 38% could not see what skills were learned.",
      "Issuer data fields are missing or hard to find."],
     ["Accredible, 2025 [R06]", "84% of 502 HR leaders had suspected or encountered misrepresented skills or experience.", "Resume claims are not trusted by default."],
     ["Eduvantis, 2025 [R05]", "57% of 150 decision-makers almost always look a credential up; 13% do little investigating.", "The promised time saving is partly lost to manual checking."],
     ["CompTIA, 2021 [R25]", "70% of 543 IT professionals valued easy verification.", "Verification, not badge design, is the prized feature."],
     ["Accredible, 2025 [R06]", "Only 46% of HR leaders regularly see digital credentials on applications.", "Supply and display are a separate bottleneck."]],
    [112, 210, 178], font=6.9)
S("Credential inflation")
P("Credential Engine counted 1,076,358 unique US credentials in 2022 [R15] and 1,850,034 in 2025 [R14] (analyst note: the 2025 count also reflects improved digital discovery, so this is not a clean growth rate). When the label supply grows faster than shared standards, each label carries less information. OECD (2026) recommends common definitions, external quality assurance and alignment between providers so that a short credential can be recognised across employers and borders [R13]. OECD (2024) adds that industry co-design and skills assessment improve credibility [R12].")
S("Three practical tests for a credential")
bullets([
 "<b>Earned:</b> can an employer confirm the award in one click from a stable public link?",
 "<b>Defined:</b> does the record list skills, learning hours, assessment method and the tool or version tested?",
 "<b>Comparable:</b> is the credential mapped to a recognised framework or an employer-approved role profile?",
])
P("A credential that fails all three tests is closer to a claim than evidence. That is why this report recommends a data standard before recommending more credentials.")
PB()

# ---------------------------------------------------------------- PAGE 9: LITERATURE 4
H("Literature overview 4 - Why global remote hiring adds friction")
P("Remote-first hiring increases the candidate pool but removes easy cues: shared schools, local reputations and face-to-face interviews. Verification of skill becomes more important and harder.")
tbl([["Friction", "Published evidence", "Credential lever"],
     ["Finding people with the right skills", "38% of 4,000+ hiring leaders struggled to find candidates with the right skills; only 31% of remote workplaces did (Remote, 2024) [R23].",
      "Searchable skill tags let employers filter across countries."],
     ["Legal and contract complexity", "77% of the same 4,000+ leaders had trouble with international labour law (Remote, 2024) [R23].", "Credentials do not fix this; do not oversell them."],
     ["Talent supply constraints", "74% of tech HR leaders called labour shortages a challenge; 63% said specialised skills were the main gain from international hiring (RemoFirst, 2025) [R24].",
      "Skills evidence helps compare unfamiliar candidates."],
     ["Time-zone and location tightening", "82% of workers on Deel's platform were remote in 2024, yet domestic hiring grew 104% versus 42% cross-border; half of UK cross-border hires shared a time zone (Deel, 2025) [R22].",
      "Asynchronous work samples plus verified badges travel better than reputation."],
     ["Ramp-up uncertainty", "57% said international hires ramp as quickly as local hires (RemoFirst, 2025) [R24].", "A capstone showing job-like output lowers ramp risk."]],
    [100, 245, 155], font=6.8)
S("Talent-pool logic")
P("LinkedIn (2025) estimated that a skills-first approach expands the global talent pool 6.3 times for workers without bachelor's degrees versus 5.9 times for graduates, a 6% greater relative gain, rising to 36% in some industries [R10]. This is a modelled pool size, not a count of hires. It shows why employers look at credentials; it does not show that credentials alone convert a larger pool into jobs.")
S("Where credentials cannot help")
bullets(["Employment law, payroll and immigration compliance remain separate problems [R23].",
         "Employers may still prefer nearby candidates despite remote capability [R22].",
         "Local labour-market conditions matter: entry-level tech hiring projections were nearly flat in 2025 (NACE, 2025) [R08]."])
PB()

# ---------------------------------------------------------------- PAGE 10: EMPLOYER EVIDENCE CARDS
H("Employer-perception findings - anonymised public-source synthesis")
P("The ten evidence cards below use aggregate, anonymised data published by named research teams. They replace primary interviews, which were not conducted. Each card reports observed behaviour and stated opinion separately where the source allows it.")
CARDS = [
 ("E1", "R02", "1,250 US managers, 2024", "90% encounter credentials; 95% see value; ~31% hired a microcredential-only candidate.", "Badges read as motivation, not skill proof."),
 ("E2", "R03", "Northeastern managers, 2025", "70% had hiring-process training; about one-third hired microcredential-only candidates.", "Training is associated with more structured consideration."),
 ("E3", "R04", "256 small-business managers, 2024", "26% hired microcredential-only candidates versus 33% in larger firms.", "39% vs 55% thought a degree better prepares candidates."),
 ("E4", "R05", "150 US decision-makers, 2025", "96% saw certificates, 57% saw badges; 57% investigate credentials.", "Certifications and graduate certificates rated most rigorous."),
 ("E5", "R06", "502 HR leaders, 2025", "63% had hired partly because of a credential; 46% regularly see them.", "91% look for credentials; 86% say interview likelihood rises."),
 ("E6", "R07", "193 NACE employers, 2024", "Skills-based hiring reported by 64.8%; 89.7% applied at interview.", "Only 24.2% said 'always'."),
 ("E7", "R08", "178 NACE employers, 2025", "64% reported using skills-based hiring.", "Entry-level hiring plan nearly flat (+0.6%)."),
 ("E8", "R09", "1,000+ talent professionals, 2025", "26% of paid US posts had no degree requirement in 2023.", "Skills-heavy searches associated with +12% quality hire."),
 ("E9", "R23", "4,000+ leaders, 10 countries, 2024", "38% struggled to find right skills; 29% use pre-screening assessments.", "77% reported international labour-law trouble."),
 ("E10", "R20", "1,775 quality executives, 2024", "16% cited skills shortage as a bottleneck; 44% struggled to find testers.", "82% had learning pathways; about half tracked them."),
]
tbl([["Card", "Src", "Anonymised sample", "Observed or reported behaviour", "Stated attitude / context"]] +
    [[a, b, c, d, e] for a,b,c,d,e in CARDS], [34, 30, 112, 190, 134], font=6.6)
SP(5)
S("Ethical handling")
P("No card contains a name, employer, job title linked to an individual, or direct quotation from a person recruited for this report. All figures are from publications whose own respondents were anonymous or aggregated. This is a public-source synthesis and should not be described as original interview research.")
PB()

# ---------------------------------------------------------------- PAGE 11: TRIANGULATION
H("Triangulation - stated intention versus observed adoption")
P("Each row tests one common claim. 'Verdict' gives the analyst conclusion and the confidence rating.")
tbl([["Claim being tested", "Stated intention / survey signal", "Observed or administrative signal", "Verdict and confidence"],
     ["Employers have moved to skills-based hiring", "64.8% of 193 employers said yes [R07]; 64% in a 2025 update [R08].",
      "Fewer than 1 in 700 US hires benefited from degree-requirement changes; net +0.14 points [R01].",
      "Partly true as practice, weak as outcome. Moderate."],
     ["Job ads are opening to non-degree candidates", "LinkedIn data: 26% of paid US posts without a degree in 2023 [R09].",
      "Same source shows only +4 points since 2020; hiring outcomes not measured [R09].",
      "Observed in postings; effect size modest. Moderate."],
     ["Employers act on digital credentials", "91% look for them; 86% say interview likelihood rises; 63% report hiring partly because of one [R06].",
      "Only 46% regularly see them [R06]; Northeastern's 31% hired microcredential-only candidates [R02].",
      "Demand exceeds supply; self-report likely overstates behaviour. Low."],
     ["Credentials reduce screening effort", "63% of 1,250 managers valued screening time savings [R02].",
      "57% of 150 decision-makers still investigate credentials [R05]; 38% cannot see skills learned [R02].",
      "Efficiency claim not yet realised. Moderate."],
     ["Certificate programmes deliver jobs", "Over 70% of US Google certificate graduates reported a positive outcome [R17].",
      "MDRC early evaluation: ~57% employed at survey, few in tech within a year, earnings not yet above baseline [R18].",
      "Graduate survey and evaluation differ in measure and sample. Low."],
     ["QA employers demand testing badges", "No verified public employer survey of QA badge adoption was found in this scan.",
      "44% of 1,775 quality executives struggled to find skilled testers; coding ranked above test tools [R20].",
      "Skill demand verified, credential adoption unverified. Very low."]],
    [92, 138, 150, 120], font=6.5)
callout("Interpretation rule", "When a survey and an administrative dataset disagree, keep both and name the measurement difference. Never average them into a single 'true' percentage.")
PB()

# ---------------------------------------------------------------- PAGE 12: MATRIX
H("Adoption-trend matrix by role")
P("Legend: <b>Observed</b> = measured behaviour or administrative count. <b>Stated</b> = survey answer or provider claim. Confidence is an analyst judgement. Blank or 'not measured' cells are real evidence gaps, not zeros.")
tbl([["Role", "Observed adoption of credentials / skill evidence", "Stated intention or demand", "Friction reduced", "Evidence and confidence"],
     ["Junior developer",
      "31% of 1,250 managers had hired a microcredential-only candidate (all roles) [R02]; 26% of paid US job posts had no degree requirement in 2023 [R09]; 150+ employers considered Google certificate graduates [R17].",
      "66% of 65,437 developers held a degree although only 49% learned to code at school; 82% used online resources [R16].",
      "Cross-border proof of practical skill; less reliance on university reputation.",
      "R01, R02, R09, R16, R17. Moderate for signal demand, low for role-specific hire outcomes."],
     ["Data analyst",
      "Professional-certificate enrolments among US learners +61% year on year [R19]; Google Data Analytics certificate is one of the largest programmes [R17].",
      "Big Data Specialists among fastest-growing roles in 55 economies [R11]; learners target analytics certificates [R19].",
      "Tool-specific evidence (SQL, Python) and a portfolio substitute for a degree.",
      "R11, R17, R19, R18. Low: enrolment is not hiring."],
     ["QA / test engineer",
      "No verified public count of QA badge adoption was found; 82% of 1,775 firms had QE learning pathways but only about half tracked use [R20].",
      "44% struggled to find skilled product testers; coding 57% and CI/CD 48% rated critical, above classic testing skills [R20]; 50% lack AI/ML expertise [R21].",
      "Demonstrated test design and automation work samples; role-specific skill mapping.",
      "R20, R21. Very low for credentials; moderate for skill demand."],
     ["All three (cross-role)",
      "About 97,000 incremental non-degree US hires out of 77 million in 2023 [R01]; 63% of HR leaders reported hiring partly because of a credential [R06].",
      "64.8% of employers said they use skills-based hiring [R07]; 91% look for digital credentials [R06].",
      "Shared verification layer, common skill language, portable proof.",
      "R01, R02, R06, R07. Moderate for intention, low for measured cross-role effect."]],
    [72, 145, 128, 78, 77], font=6.3)
S("Reading the matrix")
P("The middle two columns are deliberately separated. A role can score high on stated demand and low on observed adoption; that is the case for QA. Credential providers should treat the 'Observed' column as the market that exists today and the 'Stated' column as the market they can plausibly create.")
PB()

# ---------------------------------------------------------------- PAGE 13: DEVELOPER
H("Role deep-dive 1 - Junior developer")
S("Evidence snapshot")
tbl([["Measure", "Finding", "Type", "Source"],
     ["Formal education", "66% of developers hold a BA/BS or MA/MS.", "Practitioner survey", "Stack Overflow, 2024 [R16]"],
     ["Learning route", "Only 49% learned to code at school; 82% use online resources.", "Practitioner survey", "Stack Overflow, 2024 [R16]"],
     ["Survey size", "65,437 responses in 185 countries.", "Practitioner survey", "Stack Overflow, 2024 [R16]"],
     ["Job-post change", "No-degree share of paid US posts rose 22% to 26% (2020-2023).", "Observed postings", "LinkedIn, 2025 [R09]"],
     ["Observed hiring", "Leader firms raised non-degree hiring in Information roles by 28 points.", "Administrative", "BGI/HBS, 2024 [R01]"],
     ["Credential programme", "150+ employers considered Google certificate graduates.", "Provider claim", "Google, 2025 [R17]"]],
    [95, 205, 100, 100], font=7.0)
S("Interpretation for a junior reader")
P("Developer hiring shows the clearest mismatch between learning and signalling. Most developers have a degree, yet half did not learn to code at school. Employers still use the degree as a shortcut. A short credential can replace one part of that shortcut only when it shows what the candidate can build.")
bullets([
 "<b>Where it helps:</b> a verified credential with a repository link and a scoped work sample answers 'can this person ship code?' faster than a university name from another country [R02, R06].",
 "<b>Where it fails:</b> a badge that lists a topic without an assessment is read as motivation, not competence [R02]; 39% of managers said credentials reduce the need to test skills [R02].",
 "<b>Observed caution:</b> the 1-in-700 result [R01] concerns degree-requirement changes, not badges. Do not quote it as evidence that certificates fail; quote it as evidence that policy statements alone rarely change hires.",
 "<b>Data gap:</b> no retained source reports the share of junior developer hires where a microcredential was the deciding factor.",
])
S("Confidence: moderate")
P("The learning-route and posting data are large and named; the direct link from a badge to a junior developer job is not measured. Claims about employer demand are well supported; claims about hiring effect are not.")
PB()

# ---------------------------------------------------------------- PAGE 14: DATA ANALYST
H("Role deep-dive 2 - Data analyst")
S("Evidence snapshot")
tbl([["Measure", "Finding", "Type", "Source"],
     ["Demand outlook", "Big Data Specialists among fastest-growing roles in percentage terms.", "Employer forecast", "WEF, 2025 [R11]"],
     ["Learner behaviour", "Professional certificate enrolments among US learners +61% year on year; analytics among target areas.", "Platform data", "Coursera, 2024 [R19]"],
     ["Programme scale", "1 million+ certificate graduates globally, 350,000 in the US.", "Provider claim", "Google, 2025 [R17]"],
     ["Graduate outcome", "Over 70% of US graduates reported a new job, promotion or raise.", "Self-selected survey", "Google, 2025 [R17]"],
     ["Independent check", "About 57% of evaluation respondents employed at survey; few in tech roles within a year.", "Early evaluation", "MDRC, 2026 [R18]"],
     ["Employer practice", "64.8% reported skills-based hiring; screening and interviewing most common stages.", "Employer survey", "NACE, 2025 [R07]"]],
    [95, 205, 100, 100], font=7.0)
S("Interpretation")
P("Data-analyst roles are where stackable credentials fit most naturally: the toolchain is specific (SQL, Python, dashboards) and a portfolio artefact can be assessed quickly. That theoretical fit is not the same as measured employer uptake. The strongest numbers here are learner enrolment and provider-reported outcomes, both of which are weak evidence of hiring impact.")
bullets([
 "<b>Triangulation:</b> Google's 70%+ positive outcome comes from a programme graduate survey [R17]. MDRC's independent early findings show employment but limited tech-sector placement and no earnings gain yet [R18]. Read them as different measures, not as one disproving the other.",
 "<b>What employers ask for:</b> skills, learning outcomes, instructional hours, assessment rigour and evidence of testing (Eduvantis, 2025) [R05]. An analyst credential that publishes these fields is easier to act on.",
 "<b>Global angle:</b> 63% of tech HR leaders said access to specialised skills was the main benefit of international hiring [R24]; verifiable analytics skills make cross-border comparison simpler.",
 "<b>Data gap:</b> no source in this set reports employer-verified hire rates for data-analyst badge holders.",
])
S("Confidence: low")
P("Demand and enrolment signals are consistent; conversion into jobs is not independently established at programme scale.")
PB()

# ---------------------------------------------------------------- PAGE 15: QA
H("Role deep-dive 3 - QA and test engineering")
S("Evidence snapshot")
tbl([["Measure", "Finding", "Type", "Source"],
     ["Survey size", "1,775 executives across sectors and regions.", "Employer survey", "Capgemini et al., 2024 [R20]"],
     ["Critical skills", "Quality engineering 70%; AI/ML and GenAI 66%; cloud, data analytics, BDD/TDD and domain knowledge 66%; coding 57%; CI/CD 48%.", "Employer survey", "Capgemini et al., 2024 [R20]"],
     ["Talent problem", "44% struggled to find skilled product testers; 16% cited lack of skills as an agile bottleneck (down from 37%).", "Employer survey", "Capgemini et al., 2024 [R20]"],
     ["Learning provision", "82% had enterprise learning pathways but only about half tracked usage.", "Employer survey", "Capgemini et al., 2024 [R20]"],
     ["2025 update", "50% reported lacking AI/ML expertise; 89% piloting or deploying Gen AI in quality engineering.", "Employer survey", "OpenText et al., 2025 [R21]"],
     ["Credential adoption", "Not measured in retained sources.", "Gap", "None"]],
    [95, 205, 100, 100], font=6.9)
S("Interpretation")
P("QA shows strong demand for skill evidence and almost no published data on credential use. The skill mix is moving towards coding, data and AI, so a narrow 'manual testing' badge is likely to be a weak signal. A stack that demonstrates test design, automation and an AI-assisted test case could match what employers say they need.")
bullets([
 "<b>Observed adoption:</b> not measured. Do not infer zero; the question has not been asked in a public source found by this scan.",
 "<b>Stated intention:</b> employers rate quality engineering skills at 70% and AI/ML at 66% [R20]; 50% report an AI/ML expertise gap [R21].",
 "<b>Mechanism:</b> a work sample (a defect report, a test suite) is likely to outperform a badge alone, because 89.7% of skills-based hiring happens at interview stage [R07].",
 "<b>Recommendation link:</b> this is the highest-priority role for new primary research before providers invest heavily (section 12, recommendation 5).",
])
S("Confidence: very low for credentials, moderate for skill demand")
PB()

# ---------------------------------------------------------------- PAGE 16: MECHANISMS
H("Mechanism map - how a credential can reduce friction, and where it stalls")
tbl([["Stage of hiring", "Friction without credential", "Credential mechanism", "Why it can stall", "Evidence"],
     ["Sourcing", "Hard to filter candidates from unfamiliar institutions.", "Skill tags make profiles searchable.", "Tags are inconsistent across issuers.", "R14, R15, R13"],
     ["Resume screen", "Degree proxy overweights local prestige.", "Named skill plus issuer signals relevant training.", "38% cannot see skills learned; badge read as motivation.", "R02, R05"],
     ["Verification", "Manual checking costs time.", "One-click public verification.", "36% found validation difficult; 84% saw resume misrepresentation.", "R02, R06"],
     ["Interview", "No comparable evidence of ability.", "Capstone and assessment record guide questions.", "39% said credentials reduce need to test skills only rarely.", "R02, R07"],
     ["Decision", "Risk of a bad hire.", "Structured evidence plus work sample narrows uncertainty.", "52% rated microcredential-only hires above average vs 86-87% for degree+both.", "R02"],
     ["Onboarding", "Cross-border ramp-up uncertainty.", "Role-mapped skills shorten induction.", "57% said international hires ramp as fast already.", "R24"]],
    [82, 118, 108, 122, 70], font=6.5)
S("What the mechanism evidence supports")
P("The strongest supported link is verification: it is valued by 70% of IT professionals [R25], missing for 36% of managers [R02], and central to employer trust in OECD guidance [R12, R13]. The weakest supported link is replacement of technical testing: only 39% of managers said credentials reduce that need [R02]. Providers should therefore design credentials as an input to a work sample, not as its replacement.")
callout("Junior-reader example", "A candidate for a junior analyst job shows a verified SQL badge listing 20 hours of work, a graded assessment and a public notebook. The employer still asks for a short SQL exercise, but now knows which questions to ask. The credential saved screening time, not the whole interview.")
PB()

# ---------------------------------------------------------------- PAGE 17: INFLATION & EQUITY
H("Credential inflation, equity and unintended effects")
S("Inflation")
P("The count of unique US credentials moved from 1,076,358 in 2022 [R15] to 1,850,034 in 2025 [R14]. Some of that rise is better digital discovery rather than new supply [R14], but the direction is clear: more labels compete for attention. When every course issues a badge, the marginal badge carries less information. OECD (2026) responds with common definitions and external quality assurance; OECD (2024) recommends employer co-design and skills assessment [R13, R12].")
S("Who gains and who loses")
tbl([["Risk", "Why it matters", "Mitigation supported by sources"],
     ["Employer confusion", "Unclear labels push managers back to degrees.", "Publish skills, hours, assessment and verification [R05, R13]."],
     ["Small-firm disadvantage", "Small firms were less likely to hire microcredential-only candidates (26% vs 33%) [R04].", "Free verification tools and role templates lower interpretation cost."],
     ["Cost shifting", "Candidates pay for credentials that employers may ignore.", "Provider-funded outcome reporting with denominators [R17, R18]."],
     ["Bias transfer", "Manager experience shapes decisions more than industry or role level [R02].", "Structured scoring and anonymised early screening [R02, R12]."],
     ["Geographic bias", "Most surveys are US or platform samples; 148 million-learner data are not a labour census [R19].", "Local employer validation before claiming portability."]],
    [100, 205, 195], font=6.9)
S("Equity claim boundary")
P("Skills-first hiring can enlarge the pool: LinkedIn (2025) modelled a 6% greater relative pool gain for workers without bachelor's degrees [R10]. But the observed US effect was fewer than 1 in 700 hires [R01]. It would be wrong to claim that badges have already solved access. The honest claim is that well-designed credentials are a plausible tool whose measured effect is still small.")
PB()

# ---------------------------------------------------------------- PAGE 18: GLOBAL CONTEXT
H("Global and remote-first context")
P("Cross-border hiring creates four information problems that credentials can partly address: comparability of qualifications, proof of identity and award, language and tool-version differences, and uncertainty about job-ready practice.")
tbl([["Region / channel", "Relevant evidence", "What it means for providers"],
     ["United States", "1,850,034 credentials [R14]; 26% of paid posts without a degree requirement [R09]; 64.8% skills-based hiring [R07].",
      "Largest market, highest noise; differentiation through verification and outcomes."],
     ["Europe", "1,775 QA executives across 33 countries [R20]; OECD standards work [R12, R13].",
      "Framework alignment and quality assurance are the entry ticket."],
     ["Global platforms", "82% of Deel workers remote; domestic hiring grew faster than cross-border [R22].",
      "Design for asynchronous assessment and timezone-neutral proof."],
     ["Ten-country hiring survey", "77% legal-complexity trouble; 38% skill-shortage trouble [R23].",
      "Credentials address the second problem, not the first; say so plainly."],
     ["Under-covered regions", "No retained source gives credential-adoption rates for Africa, South Asia or Latin America.",
      "Do not claim global representativeness; commission local validation."]],
    [100, 210, 190], font=6.9)
S("A portable credential record")
P("A minimum portable record, consistent with the concerns raised in [R02, R05, R06, R13], contains: issuer name and type; issue date; learning hours; named skills; assessment method and score; evidence artefact link; verification URL; and framework mapping. This is a recommendation, not a claim that such a standard already exists globally.")
S("Confidence: moderate for friction, very low for regional credential rates")
PB()

# ---------------------------------------------------------------- PAGE 19: RECS 1-2
H("Recommendations for credential providers (1 of 2)")
P("Five evidence-based recommendations follow. Each states the evidence base, the action and the success measure. None assumes that a credential alone changes a hiring decision.")
S("Recommendation 1 - Publish a machine-readable skills and assessment record")
P("<b>Evidence:</b> 38% of 1,250 managers could not see what skills a credential proved and 36% could not validate it (Northeastern, 2024) [R02]; 57% of 150 decision-makers investigated credentials anyway (Eduvantis, 2025) [R05]; OECD (2024, 2026) requires transparent outcomes and quality assurance [R12, R13].")
P("<b>Action:</b> attach a public record with issuer, date, hours, skill list, assessment rubric, score band and evidence link to every award. Use one stable URL per credential. Label the tool version tested (for example, SQL on PostgreSQL 16).")
P("<b>Success measure:</b> employer lookup time falls and the share of managers who say skills are hard to find drops from the 38% baseline [R02]. Analyst note: this requires a new employer survey; no current source measures lookup time.")
S("Recommendation 2 - Make verification one click and independently auditable")
P("<b>Evidence:</b> 70% of 543 IT professionals valued easy verification (CompTIA, 2021) [R25]; 84% of 502 HR leaders had seen or suspected misrepresented skills (Accredible, 2025) [R06]; 36% of managers doubted award validity [R02].")
P("<b>Action:</b> issue credentials through a standard wallet or verification service, keep an immutable award log, and obtain an external quality-assurance review. Do not rely on a PDF certificate alone.")
P("<b>Success measure:</b> 100% of issued awards resolvable from a public link; audit result published. Analyst estimate: this is a design target, not a measured industry rate.")
callout("Why these two come first", "They fix the cheapest, best-evidenced failure: the reader cannot tell what the credential means or whether it is real. Design changes here work even before hiring outcomes are measured.")
PB()

# ---------------------------------------------------------------- PAGE 20: RECS 3-5
H("Recommendations for credential providers (3 of 2)")
S("Recommendation 3 - Build role-specific stacks with a work-sample capstone")
P("<b>Evidence:</b> only 39% of managers said credentials reduce the need to test specific skills [R02]; 89.7% of skills-based hiring happens at interview [R07]; QA employers rate quality engineering 70% and AI/ML 66% as critical skills [R20].")
P("<b>Action:</b> for each of the three roles, publish a three-step stack: foundational badge, tool-specific badge, and a capstone assessed against a public rubric. Developer capstone: a small shipped application with tests. Analyst: a documented analysis with SQL and a notebook. QA: a test plan, automation script and defect report. Involve employers in rubric design, as OECD (2024) recommends [R12].")
P("<b>Success measure:</b> capstone completion rate and employer-rated work-sample quality, reported separately from badge completion.")
S("Recommendation 4 - Integrate with hiring workflows, not just learner profiles")
P("<b>Evidence:</b> 91% of HR leaders look for digital credentials but only 46% regularly see them (Accredible, 2025) [R06]; 60% said credentials would be more useful inside applicant-tracking systems and only 34% of issuers supplied machine-readable metadata (Accredible, 2025, company newsletter reporting the 2025 survey) [R06].")
P("<b>Action:</b> provide structured exports for major applicant-tracking systems, a recruiter-facing summary page, and skill filters aligned to job families. Test the display with a small employer panel before launch.")
P("<b>Success measure:</b> share of applications in which the credential appears in the recruiter view; compare against the 46% 'regularly see' baseline [R06]. Analyst note: baseline measures a different question; treat as directional.")
S("Recommendation 5 - Publish outcomes with denominators and fund independent evaluation")
P("<b>Evidence:</b> Google reports over 70% positive outcomes from a graduate survey [R17]; MDRC's independent early evaluation found about 57% employed, few tech placements in year one and no earnings gain yet [R18]. Both are needed to avoid overclaiming.")
P("<b>Action:</b> publish completion, job-search and placement rates with sample size, response rate and follow-up window. Separate self-reported satisfaction from administrative employment data. Commission at least one external evaluation per major programme.")
P("<b>Success measure:</b> an outcome page with denominator, method and named evaluator; replication of MDRC-style independent follow-up [R18]. This is the highest priority for QA, where no credential-adoption data exist.")
PB()

# ---------------------------------------------------------------- PAGE 21: ROADMAP
H("Implementation roadmap for providers (12 months)")
tbl([["Quarter", "Deliverable", "Evidence input", "Check"],
     ["Q1", "Define one data schema: issuer, date, hours, skills, assessment, evidence link, verification URL, framework map.",
      "R02, R05, R06, R13", "Schema published and versioned."],
     ["Q2", "Pilot verification and employer-facing summary with two remote-first firms; test recruiter workflow.",
      "R06, R23, R24", "Median lookup time and recruiter feedback recorded."],
     ["Q3", "Launch three role stacks with employer-reviewed capstones; developer, analyst, QA.",
      "R07, R16, R19, R20", "Rubrics public; employer sign-off logged."],
     ["Q4", "Publish first outcome report with denominators; commission independent follow-up study.",
      "R17, R18", "Report separates self-report from administrative data."]],
    [52, 230, 100, 118], font=6.9)
S("What to skip")
bullets([
 "Skip a new badge for every tool version unless an employer asked for it; issuer count already exceeds 1.8 million [R14].",
 "Skip claims that credentials replace degrees or interviews; observed evidence does not support either [R01, R02].",
 "Skip global portability claims before local employer validation; regional evidence is missing.",
])
S("Analyst arithmetic used in this report")
P("All derived figures are labelled and shown in Appendix A. No number in this report was invented to fill a gap; where data are absent the cell says 'not measured'.")
PB()

# ---------------------------------------------------------------- PAGE 22: LIMITATIONS
H("Limitations, confidence and reproducibility")
S("Limitations")
bullets([
 "Bounded public-web scan, not an exhaustive database search; relevant studies may be missing.",
 "No primary interviews: the brief's 8-12 hiring-manager sample was replaced by an anonymised public-source synthesis of 10 published employer surveys (section 9).",
 "Provider and vendor figures [R06, R17, R19] are used as reported and are not independent evaluations.",
 "MDRC's findings [R18] are early implementation results; causal earnings effects are not yet available.",
 "Survey samples differ in country, role and question wording; percentages are never pooled.",
 "Credential Engine's 2022 and 2025 counts [R14, R15] differ partly because of discovery method; treat the change as directional.",
 "No formal risk-of-bias or GRADE assessment; confidence ratings are analyst judgements.",
 "The 1-in-700 figure [R01] concerns degree-requirement changes, not micro-credentials; it is used as a benchmark for observed hiring change, never as a badge-effect estimate.",
])
S("Ethics and scope compliance")
P("Public sources only. No Bountix submission, no API calls, no credential or key files, no personal accounts, no social-media posting, no expenditure. No human participant was recruited or named by this report; all employer-survey respondents were anonymous in the original publications.")
S("Reproduce and verify")
P("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_%s.py</font>" % BID, SMALL)
P("<font face='Courier'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('/root/.hermes/cache/scratch/bountix-reports/bountix_%s.pdf'); print(len(r.pages))\"</font>" % BID, SMALL)
P("Companion files: bountix_%s_executive_summary.pdf (one page) and bountix_%s_sources.md (%d references)." % (BID, BID, NREF), SMALL)
PB()

# ---------------------------------------------------------------- REFERENCES PAGES
for start in range(0, NREF, 5):
    H("References (%d-%d)" % (start + 1, min(start + 5, NREF)))
    for r in REFS[start:start+5]:
        P("<b>%s.</b> %s (%d). <i>%s</i>. %s. %s <b>Type:</b> %s. <b>Figures used:</b> %s" %
          (r["id"], esc(r["who"]), r["year"], esc(r["title"]), esc(r["org"]),
           "<font face='Courier' size='6.5'>%s</font>" % esc(r["url"]), r["kind"], esc(r["figures"])), SMALL)
        SP(3)
    PB()

# ---------------------------------------------------------------- APPENDIX A
H("Appendix A - Analyst estimates and arithmetic")
tbl([["Item", "Value", "Arithmetic / source"],
     ["Reference count", str(NREF), "Numbered entries R01-R25 in the source list."],
     ["Employer-survey evidence cards", "10", "Cards E1-E10 in section 9; each maps to a named public source."],
     ["Employer survey sample range", "150 to more than 4,000", "Eduvantis 2025 [R05] to Remote 2024 [R23]."],
     ["Credential-count change", "1,076,358 to 1,850,034", "Credential Engine 2022 [R15] to 2025 [R14]; not a clean growth rate."],
     ["Absolute count increase", "773,676", "1,850,034 - 1,076,358 = 773,676 (analyst arithmetic)."],
     ["Relative count change", "71.9%", "773,676 / 1,076,358 x 100 = 71.9% (analyst arithmetic, method change caveat)."],
     ["LinkedIn degree-free post change", "+4 points / +16% relative", "26% - 22% = 4 percentage points; LinkedIn publishes the relative increase as +16% [R09]. Quote published figure."],
     ["NACE always-use share", "24.2% of users", "Published by NACE 2025 [R07]; denominator 124 skills-based-hiring users."],
     ["BGI/HBS net effect", "+0.14 points", "Published by BGI/HBS 2024 [R01]; see source for derivation."],
     ["BGI/HBS hire count", "~97,000 of 77 million", "Published by BGI/HBS 2024 [R01]; fewer than 1 in 700."],
     ["Northeastern credential-only hires", "~31% of managers", "Figure 10a, Northeastern 2024 [R02]; executive summary says 'almost one-third'."],
     ["Performance rating gap", "52% vs 86-87%", "Northeastern 2024 [R02] text 86%, Figure 10b 87%; both quoted, not averaged."],
     ["MDRC employment share", "about 57%", "MDRC 2026 [R18]; survey respondents at survey time, not a random sample."],
     ["Google positive outcome", "over 70%", "Google 2025 [R17]; programme graduate survey, US 2024."],
     ["QA learning pathways", "82% have, ~50% track", "Capgemini et al. 2024 [R20]; 'only half' quoted as approximate."]],
    [150, 110, 240], font=6.9)
S("Arithmetic note")
P("The LinkedIn relative change needs care: 26% versus 22% is 4 percentage points, and LinkedIn (2025) [R09] publishes the relative increase as +16%. This report quotes the published +16% rather than a recomputed value, because the source's underlying denominator is not restated. No other figure in this report was recomputed from a source without showing the calculation.")
PB()

# ---------------------------------------------------------------- APPENDIX B
H("Appendix B - Search record and reproduction")
S("Search themes used (public web, 30 November 2026)")
for i, q in enumerate([
 "skills-based hiring degree reset Burning Glass Harvard 2024 1 in 700",
 "microcredentials hiring managers survey Northeastern 2024 1250",
 "employer trust microcredentials hiring managers survey 2025 badges",
 "State of Credentialing 2025 Accredible HR leaders digital credentials",
 "NACE Job Outlook 2025 skills-based hiring 64.8 percent",
 "LinkedIn Future of Recruiting 2025 degree requirements 26 percent",
 "World Economic Forum Future of Jobs 2025 skills gap 63 percent",
 "OECD Bridging Talent Shortages in Tech micro-credentials DOI",
 "OECD International Review of Micro-Credential Systems 2026",
 "Credential Engine Counting Credentials 2025 1.85 million",
 "Stack Overflow Developer Survey 2024 education 65,437",
 "Google Career Certificates Impact Report 1 million graduates 70 percent",
 "MDRC Google Career Certificates Fund evaluation early findings",
 "Coursera Global Skills Report 2024 professional certificate 61 percent",
 "World Quality Report 2024-25 1775 executives quality engineering skills",
 "World Quality Report 2025 AI ML skills gap 50 percent",
 "Deel State of Global Hiring 2024 remote 82 percent cross-border",
 "Remote Recruiting Report 2024 4126 hiring leaders",
 "RemoFirst State of International Hiring 74 percent labor shortages",
 "CompTIA digital badge survey 543 professionals Credly"], 1):
    P("<b>%d.</b> %s" % (i, q), SMALL)
S("Verification standard")
P("Each retained source has a public URL or DOI. DOIs are given as https://doi.org/... in the companion source list. No citation, title, percentage or identifier was invented. Provider figures are labelled; grey or secondary reporting is labelled. The retained set is the authoritative list of sources used.")
S("Files")
P("Main report: bountix_%s.pdf. One-page summary: bountix_%s_executive_summary.pdf. Source list: bountix_%s_sources.md. Generator: source_%s.py." % (BID, BID, BID, BID), SMALL)
P("End of report.", SMALL)

doc.build(story)
print("WROTE", PDF)

# ---------------------------------------------------------------- EXEC SUMMARY (1 PAGE)
esstory = []
def EP(t, s=BODY): esstory.append(Paragraph(t, s))
EP("ONE-PAGE EXECUTIVE SUMMARY", TITLE)
EP("Micro-credentials and global hiring friction in entry-level tech roles", H2)
EP("Public-source synthesis | %s | %d named sources | Bounty %s" % (DATE, NREF, BID), SMALL)
SP(8)
tbl([["Question", "Can short, stackable credentials reduce the cost and risk of hiring junior developers, data analysts and QA staff across borders?"],
     ["Method", "Synthesis of %d public named sources; 10 anonymised employer-survey evidence cards; no primary interviews and no named participants." % NREF],
     ["Bottom line", "Credentials are visible and valued, but measured changes in who gets hired are small. Trust and data quality are the binding constraints."]],
    [95, 405], font=7.5, header=False)
SP(8)
EP("Key findings", H2)
for t in [
 "Awareness is high, certainty is low: 90% of 1,250 managers encountered microcredentials and 95% saw value, but 38% could not see the skills taught and 36% could not validate the award (Northeastern, 2024) [R02].",
 "Stated practice outruns observed outcomes: 64.8% of employers said they use skills-based hiring (NACE, 2025) [R07], yet degree-requirement changes benefited fewer than 1 in 700 US hires (Burning Glass Institute and Harvard Business School, 2024) [R01]. The two measure different things.",
 "Employers want credentials but rarely see them: 91% of 502 HR leaders look for digital credentials and 86% say one raises interview likelihood, but only 46% regularly see them (Accredible, 2025) [R06].",
 "Role evidence is uneven: developer data are strongest (65,437 respondents; 66% degree, 49% learned to code at school - Stack Overflow, 2024 [R16]); data-analyst evidence is mostly enrolment (Coursera, 2024 [R19]); QA credential adoption is not measured, though 44% of 1,775 quality executives struggled to find skilled testers (Capgemini et al., 2024) [R20].",
 "Provider outcome claims need independent checks: over 70% positive outcomes in a Google graduate survey [R17] sit alongside MDRC's early finding of about 57% employed, few tech placements in year one and no earnings gain yet [R18].",
 "Global hiring adds friction credentials cannot fix: 77% of 4,000+ leaders reported international labour-law trouble (Remote, 2024) [R23]; credentials address skills verification, not compliance.",
]:
    EP("• " + t, BODY)
SP(4)
EP("Five recommendations", H2)
EP("1. Publish a machine-readable skills and assessment record. 2. Make verification one click and externally audited. 3. Build role-specific stacks with work-sample capstones. 4. Integrate credentials into applicant-tracking workflows. 5. Publish outcomes with denominators and fund independent evaluation.")
SP(6)
EP("Full report: bountix_%s.pdf | Source list: bountix_%s_sources.md | Generator: source_%s.py" % (BID, BID, BID), SMALL)

def edec(c, d):
    c.saveState(); c.setFont("Helvetica", 7); c.setFillColor(colors.HexColor("#5A6B78"))
    c.drawString(45, 22, "One-page executive summary - public-source synthesis - no primary interviews")
    c.drawRightString(A4[0]-45, 22, BID); c.restoreState()

edoc = BaseDocTemplate(EXECPDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=45, bottomMargin=38,
                       title="Executive summary - micro-credentials and hiring friction",
                       author="Public-source research synthesis")
edoc.addPageTemplates([PageTemplate(id="exec", frames=[Frame(45, 38, A4[0]-90, A4[1]-83, id="ef")], onPage=edec)])
edoc.build(esstory)
print("WROTE", EXECPDF)

# ---------------------------------------------------------------- SOURCE LIST
with open(SRCS, "w", encoding="utf-8") as f:
    f.write("# Source list - %s\n\n" % BID)
    f.write("Micro-credentials and global hiring friction for entry-level technology roles. "
            "Compiled %s. All entries are public and named. Figures are quoted as published; "
            "this file is not a submission to any platform.\n\n" % DATE)
    f.write("Count: **%d** references (brief requires at least 15).\n\n" % NREF)
    f.write("Note: provider, vendor and secondary reports are labelled. No paywall-only source is included. "
            "No named research participant was recruited for the accompanying report.\n\n")
    for r in REFS:
        f.write("## %s. %s (%d)\n\n" % (r["id"], r["who"], r["year"]))
        f.write("**Title:** %s\n\n" % r["title"])
        f.write("**Organisation:** %s\n\n" % r["org"])
        f.write("**Type:** %s\n\n" % r["kind"])
        f.write("**Public link:** <%s>\n\n" % r["url"])
        f.write("**Figures used:** %s\n\n" % r["figures"])
    f.write("## Verification\n\n")
    f.write("Each link above was opened during a public-web scan on %s. DOIs are rendered as public URLs. "
            "No identifier, title or statistic was invented.\n" % DATE)
print("WROTE", SRCS)

# ---------------------------------------------------------------- VERIFICATION
from pypdf import PdfReader
rp = PdfReader(PDF)
npages = len(rp.pages)
text = "\n".join((p.extract_text() or "") for p in rp.pages)
need = ["Executive summary", "Literature overview", "Employer-perception findings",
        "Triangulation", "Adoption-trend matrix by role", "Role deep-dive 1", "Role deep-dive 2",
        "Role deep-dive 3", "Recommendations for credential providers", "Limitations",
        "References (1-5)", "Appendix A", "Appendix B", "Observed", "Stated"]
missing = [k for k in need if k not in text]
assert 20 <= npages <= 30, "page count out of range: %d" % npages
assert not missing, "missing sections: %s" % missing
epages = len(PdfReader(EXECPDF).pages)
assert epages == 1, "executive summary page count: %d" % epages
assert NREF >= 15
src_text = open(SRCS, encoding="utf-8").read()
assert src_text.count("## R") == NREF
print("VERIFICATION PASS | main_pages=%d (20-30) | exec_pages=%d | sections=%d/%d | refs=%d" %
      (npages, epages, len(need)-len(missing), len(need), NREF))
