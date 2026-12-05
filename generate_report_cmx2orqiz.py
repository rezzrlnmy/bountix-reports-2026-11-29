#!/usr/bin/python3
"""Generate the Bountix logistics-reskilling research report (target: 28 pages).

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/generate_report_cmx2orqiz.py
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, ListFlowable, ListItem,
)
import os

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2orqiz01ldkc2pasnlrfhw.pdf"
TITLE = "Workforce Reskilling Pathways in Global Logistics and Freight, 2024-2027"
SHORT = "Bountix Research Report | Reskilling Pathways in Logistics"

ss = getSampleStyleSheet()
INK = colors.HexColor("#16212b")
BLUE = colors.HexColor("#174f7a")
LIGHT = colors.HexColor("#eef3f7")
GREY = colors.HexColor("#596873")
LINE = colors.HexColor("#c7d3dc")

def S(name, **kw):
    opts = dict(fontName="Helvetica", fontSize=9.2, leading=12.6,
                textColor=INK, alignment=TA_JUSTIFY, spaceAfter=5)
    opts.update(kw)
    return ParagraphStyle(name, parent=ss["Normal"], **opts)

BODY = S("body")
BODY_TIGHT = S("bodytight", fontSize=8.9, leading=11.7, spaceAfter=3.5)
SMALL = S("small", fontSize=6.6, leading=8.2, spaceAfter=0, alignment=TA_LEFT)
CELL = S("cell", fontSize=7.1, leading=8.9, spaceAfter=0, alignment=TA_LEFT)
CELLB = S("cellb", fontSize=7.1, leading=8.9, spaceAfter=0, alignment=TA_LEFT,
          fontName="Helvetica-Bold", textColor=BLUE)
CELLH = S("cellh", fontSize=7.2, leading=8.9, spaceAfter=0, alignment=TA_LEFT,
          fontName="Helvetica-Bold", textColor=colors.white)
REFC = S("refc", fontSize=6.0, leading=7.1, spaceAfter=0, alignment=TA_LEFT)
H1 = S("h1", fontSize=16, leading=19, fontName="Helvetica-Bold", textColor=BLUE,
       alignment=TA_LEFT, spaceBefore=2, spaceAfter=8)
H2 = S("h2", fontSize=11.5, leading=14, fontName="Helvetica-Bold", textColor=BLUE,
       alignment=TA_LEFT, spaceBefore=6, spaceAfter=4)
H3 = S("h3", fontSize=9.6, leading=12, fontName="Helvetica-Bold", textColor=INK,
       alignment=TA_LEFT, spaceBefore=5, spaceAfter=3)
TITLE_ST = S("title", fontSize=23, leading=27, fontName="Helvetica-Bold",
             textColor=BLUE, alignment=TA_LEFT, spaceAfter=14)
SUB_ST = S("sub", fontSize=12.5, leading=17, textColor=GREY, alignment=TA_LEFT,
           spaceAfter=12)
CAP = S("cap", fontSize=7.6, leading=10, textColor=GREY, alignment=TA_LEFT,
        spaceBefore=2, spaceAfter=7)

def P(t, st=BODY): return Paragraph(t, st)
def h1(t): return P(t, H1)
def h2(t): return P(t, H2)
def h3(t): return P(t, H3)
def sp(h=5): return Spacer(1, h)

def rule():
    return HRFlowable(width="100%", thickness=0.7, color=LINE,
                      spaceBefore=2, spaceAfter=6)

def bullets(items, st=BODY_TIGHT):
    return ListFlowable([ListItem(P(x, st), leftIndent=10, value="bullet")
                         for x in items], bulletType="bullet", start="circle",
                        leftIndent=12, bulletFontSize=6, spaceAfter=4)

def tbl(data, widths, header=True, styles=None):
    rows = []
    for ri, row in enumerate(data):
        out = []
        for cell in row:
            if hasattr(cell, "wrap"):
                out.append(cell)
            else:
                st = CELLH if (header and ri == 0) else CELL
                out.append(P(str(cell), st))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    base = [
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
    ]
    if header:
        base += [("BACKGROUND", (0, 0), (-1, 0), BLUE),
                 ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT])]
    if styles:
        base += styles
    t.setStyle(TableStyle(base))
    return t

def callout(title, text):
    inner = [[P("<b>%s</b>" % title, CELLB)], [P(text, BODY_TIGHT)]]
    t = Table(inner, colWidths=[497])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t

PW, PH = A4
LM, RM, TM, BM = 44, 44, 48, 42
FRAME_W = PW - LM - RM

def decorate(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.2)
    canvas.setFillColor(GREY)
    if doc.page > 1:
        canvas.drawString(LM, PH - 29, SHORT)
        canvas.drawRightString(PW - RM, PH - 29, "2024-2027 | public sources | labelled estimates")
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.4)
        canvas.line(LM, PH - 34, PW - RM, PH - 34)
    canvas.line(LM, 31, PW - RM, 31)
    canvas.drawString(LM, 21, "Cited research report | estimates labelled | no China-based featured bodies")
    canvas.drawRightString(PW - RM, 21, "Page %d" % doc.page)
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                      topMargin=TM, bottomMargin=BM, title=TITLE,
                      author="Junior research desk", subject="Logistics reskilling 2024-2027")
frame = Frame(LM, BM, FRAME_W, PH - TM - BM, id="body",
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=decorate)])

PROGRAMMES = [
    dict(
        short="Amazon Career Choice / technical tracks",
        place="United States (benefit global)",
        kind="Employer-sponsored",
        target="Hourly warehouse associates moving into data analyst, supply-chain logistics, IT support, cloud and cybersecurity roles.",
        curriculum="16-week technical tracks: data analytics, supply chain and logistics, computer support, cloud operations, cybersecurity. Built with Correlation One; cohorts every three months.",
        duration="16 weeks per technical track [published partner figure]. Degree routes through Career Choice are longer and vary by college.",
        completion="90% completion across the partner's Amazon technical programmes [partner-reported, Correlation One]. Amazon has declined to publish one overall Career Choice completion rate.",
        placement="5,000+ associates placed in higher-paid roles [partner-reported count, not a rate]. Amazon does not publish a placement percentage by track.",
        funding="Employer-funded education benefit; Amazon reports prepaid tuition and a large college-provider network. Training delivery paid by Amazon to the provider.",
        refs="[15] [16] [17]",
        note="Use this as an example of a narrow track with a clear target job. The 90% figure belongs to the partner's tracks, not to every Career Choice course."
    ),
    dict(
        short="UPS Earn & Learn",
        place="United States",
        kind="Employer-sponsored",
        target="Part-time package handlers and other hourly staff moving into driving, skilled trades, management or a first career path through college.",
        curriculum="Employee chooses an accredited course. Common logistics uses include commercial driver licence (CDL) training, business, IT and operations degrees. No management approval needed for the standard benefit.",
        duration="Varies with the course: weeks for a licence, 1-4 years for a degree [published benefit design]. The UPS women-in-operations course is 9 weeks.",
        completion="Not published by UPS. Sector benchmark: the 5% Club 2024 audit found 27% of employers reported 100% completion of their earn-and-learn schemes and 23% reported under 70% [published, sector-wide, not UPS].",
        placement="Not published. UPS reports 18,000 current managers promoted from union jobs and 14,000 part-time staff moved to full-time in 2021; these are internal moves, not a placement rate.",
        funding="Employer-funded tuition reimbursement: up to USD 5,250 per year, USD 25,000 lifetime maximum. UPS reports USD 380 million paid since 1997 to 141,000 part-time employees.",
        refs="[18] [19] [54]",
        note="A useful tuition model, but a weak outcomes model. Ask UPS-style partners for a denominator before you copy the headline numbers."
    ),
    dict(
        short="FedEx - IYF Jóvenes con Entrega",
        place="Mexico, El Salvador, Colombia",
        kind="Employer-sponsored / public schools",
        target="School-age and young logistics entrants for warehouse, inventory, transport and supply-chain support roles.",
        curriculum="270-hour logistics curriculum co-written by FedEx managers: ISO compliance, inventory systems, supply-chain operations, electric fleets, energy-efficient warehousing, automation and safety.",
        duration="270 training hours [published case study]; delivered inside 24 schools, reaching 15,000+ students a year.",
        completion="Not published as a rate. The case study reports 34,000+ graduates by 2024 [published count].",
        placement="51.9% of graduates found jobs within 4-6 months [published case study; 15% above the programme target].",
        funding="Company-funded. FedEx invested about USD 1.5 million; a graduate-income study reported close to USD 4.5 million in added income (203.98% ROI, partner figure).",
        refs="[20] [21]",
        note="Strong example of employer staff helping to write the curriculum. Placement is measured after 4-6 months, not on the last training day."
    ),
    dict(
        short="DHL Supply Chain Supervisory Academy",
        place="Global (32 countries)",
        kind="Employer-sponsored",
        target="Front-line warehouse and logistics supervisors, a group of about 10,000 at DHL Supply Chain worldwide.",
        curriculum="Leading people, doing the job, customer contact and operational knowledge. Designed by DHL IT, operations excellence and HR teams; technology-enabled delivery.",
        duration="15-18 months [published case study], run in cohorts.",
        completion="Not published. DHL reports 2,100+ participants started, 130 cohorts in 32 countries, and 7,400 graduates expected by the end of 2025 [published counts, not a completion rate].",
        placement="Not published. The programme is for existing supervisors, so the relevant measure is retention and role change, which DHL does not report here.",
        funding="Internal company investment; no public fee to participants. Case study describes it as a significant investment in supervisors.",
        refs="[23] [24]",
        note="Shows why mid-career tracks matter: supervisors are the people who must run automated sites. Ask for cohort completion data before treating 7,400 as a result."
    ),
    dict(
        short="England Skills Bootcamps - HGV driving",
        place="England, United Kingdom",
        kind="Government-funded",
        target="New and existing heavy goods vehicle (HGV) drivers; also used to move warehouse staff into driving roles.",
        curriculum="Practical HGV training to Category C/C1 entitlement, driving tests and job-search support. Bootcamps last up to 16 weeks and include a job interview offer.",
        duration="Up to 16 weeks [published programme rule].",
        completion="69.5% in 2023-24 (7,420 completions from 10,670 starts) [published DfE data; the headline release rounds this to about 70%]. Earlier Wave 3 HGV completion was 61%.",
        placement="86.8% of HGV completers achieved a positive outcome in 2023-24 (6,440 from 7,420); 60.4% of all HGV starters [published DfE data]. 'Outcome' includes new work, self-employment or new responsibilities.",
        funding="Government-funded through DfE national contracts and grants to local authorities; employers may co-fund. Co-funded learners had 16 points higher completion and 40 points higher outcome rates.",
        refs="[25] [26] [27]",
        note="Best public outcome data in this review. Use the completion and outcome definitions exactly as DfE defines them; do not call the outcome rate a 'job placement rate'."
    ),
    dict(
        short="SkillsFuture Career Transition Programme - Digital Supply Chain",
        place="Singapore",
        kind="Government-funded",
        target="Mid-career workers moving into supply-chain management, planning, sourcing, procurement and logistics management.",
        curriculum="Digital supply-chain competencies; first run from 2024 at the Singapore Institute of Technology. Courses include industry projects and employment support.",
        duration="Up to 12 months [published programme rule].",
        completion="Not published. SSG reports 54% of SCTP trainees employed within six months of course completion in 2024 [published agency figure].",
        placement="55% of almost 4,300 previously unemployed SCTP trainees found a new job within six months of finishing, as of December 2024 [published MOE answer].",
        funding="Government-funded through SkillsFuture Singapore, with employer and individual co-payment depending on course. Course-level details are on the MySkillsFuture portal.",
        refs="[28] [29] [30]",
        note="The 55% figure covers all SCTP sectors, not only digital supply chain. Singapore's sample is small enough that MOE says sector splits are not always possible."
    ),
    dict(
        short="Dual apprenticeship: Fachkraft für Lagerlogistik",
        place="Germany",
        kind="Government-regulated / employer-funded",
        target="New entrants and careers changers training as warehouse logistics specialists (3-year occupation).",
        curriculum="Dual training in a company and a vocational school: goods receipt, storage, picking, packing, dispatch, stock control, quality and safety. A related 2-year qualification is Fachlagerist.",
        duration="36 months [official training regulation].",
        completion="90.6% success rate I (exam-participation based) and 92.1% success rate II in 2024 [published BIBB data]. Contract dissolution before the end was 30.6%, which is not the same as dropping out.",
        placement="Not published as a rate. BIBB records 7,575 people passing the exam in 2024; it does not track their jobs after qualifying.",
        funding="Company pays trainee wages and practical training; public vocational schools deliver theory. Some training contracts are publicly funded [BIBB records 153 such starts in 2024].",
        refs="[32] [33]",
        note="Do not compare the 92% exam pass rate with a course completion rate. The contract-dissolution figure is the more honest warning sign."
    ),
    dict(
        short="SBB MBO logistics routes (BBL)",
        place="Netherlands",
        kind="Government-funded / employer levy",
        target="Logistics employees and school leavers training as logistics worker, team leader or supervisor.",
        curriculum="SBB sets the qualification. The work-based BBL route puts at least 60% of the course in a training company; the worker is there four days a week and at college one day.",
        duration="4 years (6,400 study hours) for level 4 logistics qualifications [SBB certificate supplement]; lower levels are shorter.",
        completion="Logistics-specific rate not published. A UK government review of Dutch VET reported 93% completion across MBO generally [published secondary source]; treat as a system benchmark, not a logistics result.",
        placement="Not published. SBB publishes qualification and work-placement data, not a placement percentage by occupation.",
        funding="Central government funds colleges; employers pay wages and contribute through sector training levies. Companies must be quality-assured to host learners.",
        refs="[34] [35] [36]",
        note="The Dutch system is strong on employer ownership of standards. Its public data still does not answer the simple question: how many graduates got the job?"
    ),
    dict(
        short="Transport and Logistics VET qualifications",
        place="Australia",
        kind="Government-funded / fee-for-service",
        target="Warehouse, freight, supply-chain and transport workers at Certificate II-IV and Diploma level.",
        curriculum="Nationally recognised TLI training package units: supply-chain operations, warehousing, freight forwarding, transport operations and logistics management.",
        duration="Certificate II/III usually 1-2 years; Diploma of Logistics about 1-2 years [typical registered-course lengths].",
        completion="18.3% after four years for the 2021 TLI commencing cohort, the lowest of the ten largest training packages [published NCVER data]. All VET qualifications averaged 48.9%.",
        placement="A placement rate is not published for TLI. Across all VET completers, 64.4% reported improved employment status after training and 28.3% worked in the same occupation as their qualification [published NCVER survey].",
        funding="Mixed: state and territory government funding, plus employer and fee-for-service payments. NCVER notes TLI completion has been persistently low, especially in domestic fee-for-service Certificates II and III.",
        refs="[37] [38] [39]",
        note="A warning against assuming that a national qualification is enough. Long courses with weak work placement have poor completion."
    ),
    dict(
        short="PMKVY / Logistics Sector Skill Council",
        place="India",
        kind="Government-funded",
        target="Youth and workers entering logistics roles such as warehouse operations, delivery and freight handling.",
        curriculum="National occupational standards set by the Logistics Sector Skill Council (LSSC): warehouse operations, packing, dispatch, inventory and soft skills. Centres include simulators for light and heavy vehicles.",
        duration="Short courses commonly a few weeks to 3 months [scheme design]; exact length depends on the job role and training partner.",
        completion="40% completion reported for the measured scheme stream in the MSDE 2023-24 annual report [published government figure]. It is not logistics-only.",
        placement="NSDC Academy public dashboard showed about 23% of 2.83 million enrolled candidates placed as of June 2026 [published dashboard reported by Business Standard]; all sectors, not logistics-only. A separate MSDE project reported 75% placement for batches 90 days after results.",
        funding="Government-funded through PMKVY and the National Skill Development Corporation; industry and corporate social responsibility funding also used. LSSC's own revenue from government programmes fell from 90% to 41% in five years.",
        refs="[40] [41] [42] [43]",
        note="A clear scale lesson: millions trained, but placement falls far behind enrolment. Always ask for the placement denominator."
    ),
    dict(
        short="Ontario Skills Development Fund - Training Stream",
        place="Canada (Ontario)",
        kind="Government-funded",
        target="Employed workers and jobseekers in shortage sectors; funded projects include logistics and transportation training.",
        curriculum="Project-designed by funded organisations: experiential learning, job placements, incumbent upskilling and job search support. Minimum provincial standards apply to completion and employment results.",
        duration="Set by each funded project; commonly weeks to months [published application guide].",
        completion="About 71.6% across rounds 1-4, from over 486,000 completions among over 679,000 participants [report-calculated from published auditor counts]. The Ministry's 80% completion target is a KPI target, not an observed result.",
        placement="100,857 unemployed participants found work within 60 days of finishing [published auditor count]. The audit reports this as 64% of target, not as a percentage of all participants.",
        funding="Provincial government grants to training organisations. The 2024-25 guide set an 80% minimum completion standard and an 80% employment standard for most participant groups.",
        refs="[44] [45] [46]",
        note="Funds the system rather than one course. The auditor found wide differences between funded projects, so the average hides good and poor delivery."
    ),
    dict(
        short="Dubai Logistics Academy - Masar33 / CCTOS",
        place="United Arab Emirates",
        kind="Government-funded",
        target="UAE nationals preparing for customs, freight forwarding, clearance, import/export and compliance roles in private logistics firms.",
        curriculum="Certified Specialist in Customs and Trade Operations: customs law, Mirsal 2, rules of origin, Incoterms, valuation, land/air/sea freight, supply-chain security and customs data.",
        duration="32 days: 27 classroom days plus 5 practical days [published programme description].",
        completion="Not published. Dubai Customs reports 115 Emiratis secured roles through specialised programmes and scholarships under Masar33 [published government count].",
        placement="Guaranteed job placements with private logistics companies are part of the programme design [government statement]. A measured placement percentage is not published.",
        funding="Fully funded by Dubai Customs / Ports, Customs and Free Zone Corporation for participating companies; delivered with the national Nafis programme.",
        refs="[47] [48] [49]",
        note="A short, employer-linked route with a placement promise. The promise is not the same as a published placement rate; ask for cohort-level proof."
    ),
]

REC_TITLE = "Recommendations for HR leaders designing in-house upskilling tracks"
REC = """
Start with tasks, not job titles. Write down which tasks in each logistics role can be done by software, robots or autonomous vehicles in the next three years. Then mark which tasks still need a person. In transport, route planning may be automated while the driver still handles loading, customer contact and difficult roads. This task map is the basis of every good track. It stops the company from sending people to a generic course that does not match the work. Ask each site manager to check the map twice a year, because the technology changes fast.

Build two tracks, not one. The first is a 'stay and adapt' track for workers whose job remains but changes. Teach them to run, clean, troubleshoot and question the new systems. The second is a 'move and grow' track for workers whose role is likely to shrink. Give them a real destination job, such as maintenance technician, fleet controller, supply-chain analyst or robot supervisor. Publish both tracks before the technology arrives. Workers trust a plan more when they can see the route and the end point. Do not promise that everyone will move into a technical job; some will prefer a shorter route to a different shift or site.

Use paid time and small cohorts. The programmes in this report that publish good completion figures usually protect study time. England's HGV bootcamps paid employers to release workers, and co-funded learners completed 16 points more often than independent learners. Germany's apprenticeships put training inside paid working hours. Follow that pattern. Give each worker a fixed block of paid study time each week, and keep cohorts small enough for a trainer to help someone who falls behind. Measure whether people finish before measuring whether they enjoyed it.

Define and publish your own rates. Most employer schemes in this review do not publish a completion or placement rate. That makes it hard for workers to judge the offer. Choose two definitions and use them everywhere. Completion means the learner passed every assessment. Placement means the learner started a paid role in the trained occupation within 90 or 180 days. Report both as a number over everyone who started, not only over people who finished. Publish the count and the percentage. If the number is weak, say so and fix the course. A clear 45% is more useful than a headline about 'thousands trained'.

Make funding visible to the worker. Tuition help is common, but workers often do not know it exists. UPS reports a lifetime maximum of USD 25,000 for eligible part-time staff; Amazon prepays tuition for Career Choice. Put the benefit in the first-week induction, in payslips and on the shift noticeboard. Explain who pays, what is covered and what happens if a worker leaves. Prefer prepaid or direct-payment models where possible: reimbursement schemes ask low-paid workers to front the money first. If you require a service commitment, state it in plain words before the worker enrols.

Pick curriculum from the systems you actually run. FedEx staff helped write a 270-hour logistics course used in schools. DHL used its own IT and operations experts to design a supervisor academy. Copy that method. Build short modules around your warehouse management system, your transport planning tool, your robot fleet and your customs paperwork. Use the vendor's own training only after your team has checked it for local rules and safety. Add one module on exception handling: what to do when the scanner, robot or software fails. That module is often the difference between a worker who is replaced and a worker who is promoted.

Measure at 60, 90 and 180 days. A course ending is not a result. At 60 days, check whether the worker uses the new skill on the job. At 90 days, check pay, role and manager feedback. At 180 days, check retention and whether the team's error rate or waiting time improved. Compare trained and untrained groups where you can. Keep the data by cohort and by site. Singapore's Ministry of Education was honest that it could not split employment outcomes by sector because samples were too small; smaller companies should be just as careful before claiming a sector result from a tiny group.

Share the cost and the risk. No company can carry automation training alone. Use public bootcamps, vocational colleges and sector funds where they exist. England's Skills Bootcamps, Singapore's SkillsFuture scheme, Ontario's Skills Development Fund and Germany's dual system all show different ways to split cost between the state, employers and learners. Bring suppliers into the plan: a robot vendor should help train the people who maintain the robot. The ITF driverless-trucks work shows that transition boards and pilots were recommended by employers, unions and regulators together. A worker who helps design the track is more likely to finish it.
""".strip()

def count_words(t): return len(t.replace("\n", " ").split())
REC_WORDS = count_words(REC)

story = []

# 1 title
story += [
    sp(24),
    P(TITLE, TITLE_ST),
    P("A junior research report on employer-sponsored and government-funded reskilling for logistics workers, with public-source evidence and labelled estimates.", SUB_ST),
    rule(),
    tbl([
        ["Report ID", "cmx2orqiz01ldkc2pasnlrfhw"],
        ["Period covered", "2024-2027, with forecast horizons to 2030 and 2035 where the source requires it"],
        ["Programmes reviewed", "12 named programmes across 12 countries or territories; at least 10 required"],
        ["References", "55 public employer, government, intergovernmental and research sources"],
        ["Evidence rule", "Figures carry their source. Calculated figures and estimates are labelled. Missing figures say 'not published'."],
        ["Scope exclusion", "No China-based operator or government body is featured."],
        ["Reading level", "Plain English. Acronyms are spelled out at first use."],
        ["Verification", "PDF generated with reportlab 5.1.0 and checked with pypdf 7.2.0."],
    ], [112, 385], header=False,
       styles=[("BACKGROUND", (0, 0), (0, -1), LIGHT),
               ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold")]),
    sp(16),
    callout("What this report does not do",
            "It does not predict exact job losses in 2027. No reviewed forecast publishes a 2027-only table by occupation. Where this report places a role on a 2027 risk scale, that placement is a labelled report estimate built from longer-horizon forecasts and current programme evidence."),
    sp(12),
    P("Prepared for the Bountix research-report brief. All web sources were public on the date of writing. No credentials, payments, social platforms or submissions were used.", CAP),
]

# 2 exec
story += [PageBreak(), h1("Executive summary"), rule(),
    P("Automation is arriving in logistics unevenly. Robots, automated storage systems, route software and autonomous trucks change tasks faster than they remove whole jobs. The strongest public forecasts agree on direction but not on speed. The World Economic Forum (WEF) expected 23% structural churn in the 2023-2027 window. McKinsey's Global Institute put transport and warehousing third among sectors by automation potential. The International Transport Forum (ITF) warned that fast adoption of driverless trucks could make 3.4-4.4 million of 6.4 million projected US and European driver jobs redundant by 2030. Each figure has a different horizon. None is a 2027 job-loss count."),
    h2("Five findings"),
    bullets([
        "<b>Job risk is task risk.</b> Repetitive picking, packing, document checking and long-haul driving carry the highest exposure. Roles that need judgement, customer contact and machine repair carry less.",
        "<b>Public outcome data is thin.</b> Of 12 programmes, only the England HGV bootcamps publish both a completion rate and an outcome rate for the same cohort. Several employer schemes publish counts but no rates.",
        "<b>Employer co-funding helps.</b> DfE data shows co-funded HGV and other bootcamp learners completed 16 percentage points more often than independent learners.",
        "<b>Short, tied training works better.</b> The Dubai Customs route is 32 days with a placement promise. FedEx's 270-hour course reports 51.9% of graduates in jobs within 4-6 months.",
        "<b>Scale without measurement fails.</b> India's national scheme trained millions, yet a public dashboard showed about 23% of enrolled candidates placed across all sectors.",
    ]),
    h2("What HR leaders should do now"),
    P("Map tasks, run two tracks (adapt and move), protect paid study time, publish completion and placement rates over all starters, and measure results at 60, 90 and 180 days. The full recommendations section starts on page 26."),
    callout("Reading the numbers",
            "PUBLISHED = figure on a public employer or government page. PARTNER-REPORTED = figure on a supplier's or delivery partner's page. REPORT-CALCULATED = arithmetic in this report from published counts. ESTIMATE = a labelled judgement by this report, not a source claim. NOT PUBLISHED = no public figure found."),
]

# 3 method
story += [PageBreak(), h1("Method and evidence labels"), rule(),
    h2("How programmes were chosen"),
    P("The brief asks for at least 10 employer-sponsored or government-funded reskilling programmes worldwide, each verified through a public employer or government website. This report reviews 12. Each entry names the operator, the target role, the curriculum focus, a typical duration, completion and placement evidence, and the funding model. Programmes were chosen to cover North America, Europe, the Middle East, South Asia and Australasia. No China-based operator or public body is included."),
    h2("Evidence labels used in every profile"),
    tbl([
        ["Label", "Meaning", "How to use it"],
        ["PUBLISHED", "Figure printed by a government department, agency, regulator or the employer itself.", "Treat as the best available evidence, but check the cohort and the date."],
        ["PARTNER-REPORTED", "Figure printed by a delivery partner, supplier or funded non-profit describing its own work.", "Useful, but not the same as an audited employer figure."],
        ["REPORT-CALCULATED", "This report divides one published count by another.", "The calculation is shown so the reader can repeat it."],
        ["ESTIMATE", "This report's judgement where no public number exists.", "Never quoted as if a source said it."],
        ["NOT PUBLISHED", "No public figure found on the named public pages.", "A gap in evidence, not a zero."],
    ], [96, 190, 211]),
    h2("Limits"),
    bullets([
        "Completion definitions differ. Germany measures exam success; England measures training finished plus an interview offer; NCVER tracks a qualification over four years. They are not comparable.",
        "Placement definitions differ. Singapore counts a job within six months; Ontario counts work within 60 days; England counts a wider positive outcome, including new duties in the same job.",
        "Several employer pages are marketing pages. This report keeps their claims attributed to the partner that made them.",
        "No survey of workers was carried out for this report. It is a public-source literature and programme review.",
    ]),
    h2("Search and check process"),
    P("Public web search was used to find named programmes, then each key figure was checked on the employer's or government's own page where one existed. Where only a partner case study was public, the figure is marked PARTNER-REPORTED. Where a government statistic was published as a data table, the table is cited rather than a news article. The reference list at the end gives numbered links for all 55 sources."),
]

# 4 context
story += [PageBreak(), h1("1. What is changing in logistics, 2024-2027"), rule(),
    P("Four technology waves shape the period. They do not affect every country or every site at the same speed. Most importantly, they change task mixes before they change headcounts."),
    h2("1.1 Warehousing and robotics"),
    P("Automated storage and retrieval systems, autonomous mobile robots and pick-by-vision are spreading in large fulfilment sites. McKinsey notes that transportation and warehousing has the third-highest automation potential of any sector and describes fully automated high-rack warehouses as a plausible end point. In Japan's 2024 white paper, the Ministry of Land, Infrastructure, Transport and Tourism reports warehouse automation and drone logistics as technologies that replace or support labour, and warns that road capacity could fall short by about 34% by fiscal 2030 without action [1] [6] [52]."),
    h2("1.2 Road freight and autonomous trucks"),
    P("Trials of autonomous heavy trucks are under way in the United States and Europe. ITF's scenario work suggests strong adoption could remove 50-70% of driver demand in those markets by 2030. The same report also says many of the jobs that autonomous trucks might fill are already vacant because of driver shortages. That tension matters for 2027: the pressure may show up first as a change in the driver's tasks, not as immediate job loss [9] [10]."),
    h2("1.3 Last mile, drones and lockers"),
    P("Route optimisation, parcel lockers, cargo bikes, drones and delivery robots change the last mile. WEF's 2025 survey expects light truck and delivery service drivers to grow in absolute numbers, even while the planning around their work is automated [1] [3]. In other words, a role can grow and still be reshaped."),
    h2("1.4 Customs, paperwork and planning"),
    P("AI tools can read invoices, classify goods, check origin rules and draft customs papers. This hits clerical tasks hardest. WEF's 2025 report puts cashiers, ticket clerks, administrative assistants and accountants among the fastest-declining roles; customs brokerage and freight documentation share many of the same task patterns [2]. Singapore's Jobs Transformation Map study reached a similar conclusion for supply-chain management: digital and sustainability skills change what planners and coordinators do [30]."),
    callout("Plain-English takeaway",
            "The year 2027 is not a cliff. It is a point inside several five-to-ten-year forecasts. The safest HR response is to train for tasks that are already changing, not to bet on one prediction."),
    h2("1.5 Why training systems are under pressure"),
    P("Logistics UK told a UK Parliament committee that 87% of logistics workers receive on-the-job training [55]. Yet public outcome measures are weak. That gap - high training activity, low published results - is the central problem this report examines."),
]

# 5 forecast 1
story += [PageBreak(), h1("2. Forecast one: WEF Future of Jobs"), rule(),
    P("Source: World Economic Forum, Future of Jobs Report 2023 and Future of Jobs Report 2025 [1] [2] [4] [5]. This is an industry forecast based on a survey of large employers, not a government projection."),
    h2("2.1 The 2023 report speaks directly to 2027"),
    bullets([
        "Employers expected 23% structural churn in the five years to 2027: 69 million jobs created and 83 million eliminated across the data set of 673 million workers.",
        "Employers expected 42% of tasks to be automated by 2027, down from an earlier 47% estimate for 2025. Expectations changed; they did not disappear.",
        "The Supply Chain and Transportation industry was expected to see 29% churn, above the average.",
        "Within logistics, heavy truck and bus drivers were expected to gain about 2 million jobs (12.5%). Car, van and motorcycle drivers were expected to lose about 0.6 million (4%). Logistics specialists and light truck drivers were expected to see small gains.",
    ]),
    h2("2.2 The 2025 report extends the window"),
    P("The 2025 survey covered more than 1,000 employers with over 14 million workers in 55 economies. It estimated 170 million jobs created and 92 million displaced by 2030 - 22% of today's formal jobs in combined churn. Robotics and autonomous systems were expected to be the largest net displacer, at about 5 million jobs. Supply chain and logistics specialists were among the fastest-growing roles, with reported net growth around 15% in the survey's ordering [1] [2]."),
    h2("2.3 What it says about displacement"),
    P("WEF does not say that drivers vanish. Its 2023 report is explicit that some employers wanted more heavy truck and bus drivers while others wanted fewer. The clearest displacement signal is not the job title 'driver' but the routine parts of driving and the clerical work around it. Car and van drivers, who do shorter and more repetitive urban work, were the group expected to decline in the 2023 survey. Delivery drivers, by contrast, were among the largest-growing roles in the 2025 survey. Both statements can be true because they cover different time windows and different driver types."),
    callout("2027 reading (REPORT ESTIMATE)",
            "Treat long-haul driving and van courier work as mixed: task displacement high, headcount direction uncertain. Treat warehouse clerical and documentation roles as higher displacement. Treat supply-chain analyst roles as lower displacement and more augmented. This is this report's reading of WEF, not a WEF 2027 number."),
    h2("2.4 Caveat"),
    P("The WEF method asks employers what they expect. Expectations can move with the business cycle. The 2023 report itself revised automation expectations downward compared with 2020. Use it as a directional signal, not a headcount plan."),
]

# 6 forecast 2
story += [PageBreak(), h1("3. Forecast two: McKinsey Global Institute"), rule(),
    P("Sources: McKinsey & Company, 'Automation in logistics: Big opportunity, bigger uncertainty'; MGI, 'Workforce transitions in a time of automation'; and 'The future of work in America' [6] [7] [8]. These are industry research forecasts using task-level automation models."),
    h2("3.1 Headline findings"),
    bullets([
        "Transportation and warehousing has the third-highest automation potential of any sector in MGI's model.",
        "In the midpoint adoption scenario, about 30% of working hours globally could be automated by 2030. The full scenario range runs from almost zero to about one third.",
        "Between 400 million and 800 million people could need to change jobs by 2030 under the midpoint and fast-adoption scenarios.",
        "Heavy truck drivers are named as a role with high technical automation potential and wages that give firms an economic reason to automate.",
        "In the United States, transportation services was modelled at about 1.2 million displaced workers by 2030 in the midpoint scenario.",
        "McKinsey reports that fully automated warehouses could cut overall logistics costs by up to 40% in pilots, which creates a strong business case even when adoption is slow.",
    ]),
    h2("3.2 The occupation signal"),
    P("McKinsey's logistics paper focuses on four worker groups: material handlers, packers, supervisors and truck drivers. It says many can move into roles that involve working with and maintaining the new machines. It does not claim that all warehouse jobs disappear. Its America report is blunter about timing: autonomous trucks will disrupt the supply chain, but drivers may still be needed for the next decade at different stages of the journey. Robots also struggle with packages that vary in size, weight and material."),
    h2("3.3 How this changes a 2027 plan"),
    P("The useful part of the McKinsey model is the task detail. A packer's job is not one task; it is reaching, identifying, scanning, placing and checking. Some of those steps automate easily and some do not. An HR plan that trains packers to maintain the robots, check quality and handle exceptions is following the model's own logic. One that simply reduces headcount is not."),
    callout("2027 reading (REPORT ESTIMATE)",
            "Highest task displacement: repetitive packing, sorting and material movement. Medium: long-haul driving and routine fleet planning. Lower: maintenance, exception handling and supervision. The 2027 placement of these groups is this report's judgement from a 2030 model."),
    h2("3.4 Caveat"),
    P("Automation potential is not adoption. McKinsey itself says investment in warehouse automation grew more slowly than in other areas, about 3-5% a year to 2025 in that paper. Technical possibility plus cost is still slower than a forecast chart suggests."),
]

# 7 forecast 3
story += [PageBreak(), h1("4. Forecast three: ITF / OECD on driverless freight"), rule(),
    P("Sources: International Transport Forum with ACEA, ITF and IRU, 'Managing the Transition to Driverless Road Freight Transport'; ITF news release; OECD Employment Outlook 2023; OECD 'Adapting (to) Automation - Transport Workforce in Transition' [9] [10] [11] [12]. ITF is an intergovernmental organisation linked to the OECD."),
    h2("4.1 The scenario"),
    bullets([
        "Without driverless trucks, about 6.4 million professional driver jobs were projected to be needed across Europe and the United States by 2030, against fewer than 5.6 million workers available and willing under current conditions.",
        "With fast adoption, 3.4 million to 4.4 million of those 6.4 million jobs could become redundant by 2030. That is a 50-70% demand reduction in one scenario, not a forecast of what will happen.",
        "Even after allowing for fewer people entering the trade, more than 2 million drivers could be directly displaced in some scenarios.",
        "The report says displacement could happen within three to seven years of driverless trucks being introduced. This is the closest reviewed source gives to a 2027 transition window.",
        "Recommended policy tools included a transition advisory board, a temporary permit system to manage adoption speed, common standards and continued pilots.",
    ]),
    h2("4.2 The OECD task evidence"),
    P("The OECD's task-based measure puts transport and material moving among the four occupation groups at highest automation risk, alongside construction, farming and production. Across 25 OECD countries, the transport and material moving risk score was 2.57, about 11% above the all-occupation average of 2.31. Vehicle occupations scored about 9% above the average. OECD also notes a productivity effect: if automation lowers picking costs enough, a firm may cut prices, sell more and hire more packers or forklift operators. Net employment can rise in an occupation whose tasks are heavily automated."),
    h2("4.3 What this adds"),
    P("The ITF work is the only reviewed forecast that was negotiated jointly by truck manufacturers, operators and transport unions. That gives the transition advice practical weight. It also shows the danger of reading a single number: a scenario about 2030 can imply a hiring freeze and retraining need several years earlier."),
    callout("2027 reading (REPORT ESTIMATE)",
            "Long-haul driver roles face the highest scenario risk if pilots move to commercial fleets before 2027. Local and specialist driving remains safer because of loading, customer and non-highway work. This is a report interpretation, not an ITF 2027 figure."),
]

# 8 synthesis
story += [PageBreak(), h1("5. Cross-forecast view: highest-displacement roles by 2027"), rule(),
    P("The table below compares the three forecasts on the logistics occupations they discuss. 'Displacement signal' is the direction of task or job pressure, not a count. The final column is this report's labelled 2027 reading."),
    tbl([
        ["Logistics occupation / task group", "WEF 2023 / 2025", "McKinsey MGI", "ITF / OECD", "2027 reading (ESTIMATE)"],
        ["Long-haul heavy truck driver", "Mixed: 2023 net growth of 2m; 2025 sees growth in delivery roles", "High technical potential; drivers needed during transition", "Highest scenario risk; 3.4-4.4m jobs redundant by 2030 in fast adoption", "High task change, uncertain headcount"],
        ["Van / courier driver", "2023 net decline of 0.6m (4%); 2025 light truck drivers grow", "Routine routing and navigation automate first", "Urban driving less exposed than highway driving", "Medium-high; varies by city"],
        ["Warehouse picker / packer", "Not singled out; clerical roles decline fastest", "Third-highest sector automation potential; packing highly automatable", "Productivity effect may raise packer demand after cost falls", "High task change, mixed jobs"],
        ["Forklift / material mover", "Not singled out", "Autonomous vehicles in aisles", "Transport and material moving at high automation risk; forklift demand may rise", "Medium-high"],
        ["Customs broker / freight clerk", "Clerical and administrative roles among fastest declining", "AI takes repetitive activities", "Not central to transport forecast", "High; document tasks automate"],
        ["Fleet dispatcher / planner", "Supply-chain roles grow but change; specialists in demand", "AI takes scheduling and routine communication", "Back-office systems change with fleets", "Medium-high"],
        ["Warehouse supervisor", "Not singled out", "Supervisors can be reassigned to machine-team roles", "Supervision rated less automatable", "Medium; role broadens"],
        ["Supply-chain analyst", "Logistics specialists grow around 15% in 2025 survey", "Higher-skill machine roles expand", "Not central to transport forecast", "Low displacement; augmented"],
    ], [92, 100, 98, 108, 99]),
    sp(5),
    P("Reading note: no source in the table publishes an occupation-specific 2027 displacement rate. The right-hand column is the report's synthesis and must not be quoted as a source claim.", CAP),
    h2("Where the forecasts disagree"),
    P("WEF is more optimistic about driver headcount than ITF. McKinsey is more confident about technical potential than about adoption speed. OECD warns that automation can raise employment in a role through lower costs and higher demand. Together they support one practical conclusion: plan for task change in every logistics role, and for job loss only where the task is repetitive and the cost saving is large."),
]

# 9 risk table
story += [PageBreak(), h1("6. Role-displacement risk table (8 logistics job titles)"), rule(),
    P("Impact level is a 2027 planning judgement (REPORT ESTIMATE) built from the three forecasts on page 8 and the OECD task evidence. 'Direction' shows what the sources suggest for headcount. 'Main automation pressure' names the technology. 'Safer path' names the closest training destination in the programmes reviewed."),
    tbl([
        ["Job title", "2027 impact level", "Direction", "Main automation pressure", "Safer path / reskilling target"],
        ["Heavy-tractor / long-haul truck driver", "HIGH", "Uncertain mix: shortage and automation at once", "Autonomous highway trucking, platooning, telematics", "Fleet controller, tractor-trailer maintenance, specialist / local driving (CDL routes)"],
        ["Warehouse picker / packer", "HIGH", "Tasks shrink faster than headcount", "AS/RS, autonomous mobile robots, pick-by-vision", "Robot technician, quality checker, inventory controller"],
        ["Forklift / material-moving equipment operator", "MEDIUM-HIGH", "Task mix changes; some demand may rise", "Autonomous forklifts and guided vehicles", "AMR fleet supervisor, safety and maintenance technician"],
        ["Customs broker / freight documentation clerk", "HIGH", "Headcount pressure", "AI document reading, single-window systems, rules engines", "Trade compliance specialist, exception manager, customs data quality"],
        ["Last-mile courier / van driver", "MEDIUM", "Route tasks automate; driving remains", "Route optimisation, lockers, cargo bikes, delivery robots", "Hub controller, bike-fleet maintenance, customer-facing delivery"],
        ["Fleet dispatcher / logistics coordinator", "MEDIUM-HIGH", "Smaller teams, wider span of control", "AI planning, predictive ETAs, automated scheduling", "Network planner, control-tower analyst, AI oversight"],
        ["Warehouse supervisor / team leader", "MEDIUM", "Role broadens, not removed", "Dashboards, remote monitoring, automated performance reports", "Automation lead, people manager, continuous-improvement coach (DHL academy model)"],
        ["Supply-chain analyst / logistics specialist", "LOW", "Demand grows; tools change", "AI analytics, automated reporting", "Data analyst, supply-chain planner, demand forecasting (Career Choice / SCTP model)"],
    ], [92, 61, 83, 118, 143],
       styles=[("BACKGROUND", (1, 1), (1, 2), colors.HexColor("#fbe2e0")),
               ("BACKGROUND", (1, 3), (1, 5), colors.HexColor("#fff1d6")),
               ("BACKGROUND", (1, 6), (1, 7), colors.HexColor("#fff1d6")),
               ("BACKGROUND", (1, 8), (1, 8), colors.HexColor("#e3f1e4"))]),
    sp(5),
    P("Levels: HIGH = large task change and plausible headcount fall by 2027; MEDIUM-HIGH = substantial task change with mixed job direction; MEDIUM = tools change but role mostly remains; LOW = role grows and is augmented. Levels are this report's estimates, not source figures.", CAP),
    h2("How to use the table"),
    P("Start with the HIGH rows when planning 2027 budgets. Pair each affected title with a named destination role and a training provider. Keep the MEDIUM rows for adaptation training rather than redundancy planning. Review the table every six months against your own automation rollout dates."),
]

# 10-11 comparison
story += [PageBreak(), h1("7. Programme comparison (1 of 2)"), rule(),
    P("All figures below are attributed in the programme profiles that follow. 'NP' means not published. Where a source reports an outcome rather than a placement, the cell says so."),
    tbl([
        ["Programme / place", "Target role", "Curriculum focus", "Duration", "Completion", "Placement / outcome", "Funding model"],
        ["Amazon Career Choice technical tracks - US", "Warehouse associate to analyst / IT / supply chain", "Data, logistics, cloud, cybersecurity", "16 weeks", "90% (partner)", "5,000+ higher-paid roles (count)", "Employer-paid tuition"],
        ["UPS Earn & Learn - US", "Part-time staff to driver, trade or degree", "Employee-chosen accredited study; CDL common", "Weeks to 4 years", "NP (sector 27% at 100%)", "NP; internal moves reported", "Reimbursement, $5,250/yr, $25k max"],
        ["FedEx - IYF Jóvenes con Entrega - Mexico / El Salvador / Colombia", "Young entrants to warehouse and logistics", "ISO, inventory, supply chain, EV and safety", "270 hours", "NP; 34,000+ graduates", "51.9% jobs in 4-6 months", "Company-funded, ~$1.5m"],
        ["DHL Supervisory Academy - 32 countries", "Front-line logistics supervisor", "Leadership, operations, customer contact", "15-18 months", "NP; 2,100+ started", "NP; retention not reported", "Internal company investment"],
        ["England Skills Bootcamps - HGV", "New and existing HGV drivers", "Cat C/C1 driving, test, interview support", "Up to 16 weeks", "69.5% (7,420/10,670)", "86.8% of completers; 60.4% of starters", "Government + employer co-funding"],
        ["Singapore SCTP - Digital Supply Chain", "Mid-career into supply-chain roles", "Digital supply-chain skills, industry project", "Up to 12 months", "NP", "55% of 4,300 unemployed in work within 6 months", "Government-funded with co-pay"],
    ], [83, 78, 87, 47, 73, 79, 50]),
    sp(6),
    callout("Denominators matter",
            "England's 86.8% is completions who reached a positive outcome. Singapore's 55% is unemployed starters who found work within six months. FedEx's 51.9% is graduates in work within 4-6 months. These are three different measures; a league table would be misleading."),
]

story += [PageBreak(), h1("7. Programme comparison (2 of 2)"), rule(),
    tbl([
        ["Programme / place", "Target role", "Curriculum focus", "Duration", "Completion", "Placement / outcome", "Funding model"],
        ["Germany dual apprenticeship - Fachkraft für Lagerlogistik", "Warehouse logistics specialist", "Goods receipt, storage, picking, dispatch, stock", "36 months", "90.6% / 92.1% exam success (2024)", "NP; 7,575 passed", "Company wages + public school"],
        ["Netherlands SBB MBO logistics (BBL)", "Logistics worker, team leader, supervisor", "60%+ workplace learning; SBB standards", "4 years (level 4)", "NP; 93% MBO system benchmark", "NP", "Government + employer levies"],
        ["Australia TLI VET qualifications", "Warehouse, freight, supply-chain staff", "TLI units: operations, forwarding, management", "1-2 years typical", "18.3% (TLI, 4-year)", "NP; 64.4% improved status (all VET)", "State funding + fees"],
        ["India PMKVY / LSSC", "Youth into logistics jobs", "Warehouse, packing, dispatch, inventory", "Weeks to 3 months", "40% (scheme stream)", "~23% placed (NSDC Academy, all sectors)", "Government + industry/CSR"],
        ["Ontario Skills Development Fund - Canada", "Workers and jobseekers incl. logistics", "Project design; placements and upskilling", "Weeks to months", "~71.6% (calculated)", "100,857 in work within 60 days", "Provincial grants"],
        ["Dubai Logistics Academy - Masar33 / CCTOS - UAE", "Emiratis into customs and freight roles", "Customs law, Incoterms, freight, compliance", "32 days", "NP; 115 roles via Masar33", "Guaranteed placement by design", "Fully government-funded"],
    ], [83, 78, 87, 47, 73, 79, 50]),
    sp(6),
    h2("What the comparison shows"),
    bullets([
        "Only two programmes publish a completion rate tied to a named cohort: England's HGV bootcamps and Germany's apprenticeship exams. They measure different things.",
        "Only three publish a job or outcome rate: England, Singapore and the FedEx-IYF case study. Each uses a different time window.",
        "Duration varies from 32 days to 4 years. Short courses report faster placement; long qualifications report deeper skill but weaker completion.",
        "Funding follows the outcome. Employer schemes often report internal moves; government schemes report employment within a fixed window.",
    ]),
]

# 12-23 profiles
for i, pr in enumerate(PROGRAMMES):
    story += [PageBreak(), h1("8.%d %s" % (i + 1, pr["short"])), rule(),
        tbl([
            ["Field", "Evidence"],
            ["Country / territory", pr["place"]],
            ["Type", pr["kind"]],
            ["Target role", pr["target"]],
            ["Curriculum focus", pr["curriculum"]],
            ["Average duration", pr["duration"]],
            ["Completion rate / evidence", pr["completion"]],
            ["Placement rate / evidence", pr["placement"]],
            ["Funding model", pr["funding"]],
            ["Source numbers", pr["refs"]],
        ], [124, 373]),
        sp(6),
        h2("Reading the evidence"),
        P(pr["note"]),
        h2("Relevance to 2024-2027"),
        P(("This programme is included because it shows one route from a logistics role to a more secure one. "
           "For HR teams, the useful question is not whether the headline is large, but whether the same "
           "definition was used at the start and the end. ") + pr["short"] +
          " gives a working example of " +
          ("employer design" if pr["kind"].startswith("Employer") else "public funding") +
          ". Pair it with a clear task map and a named destination job."),
        sp(3),
        callout("Plain-English warning",
                "The numbers in the table above come from the public sources listed as " + pr["refs"] +
                ". Where the cell says not published, no public rate was found; that is not a zero."),
    ]

# 24
story += [PageBreak(), h1("9. What the 12 programmes show together"), rule(),
    h2("9.1 Completion is not the same as placement"),
    P("A high completion rate can sit beside a weak job result. Germany's warehouse apprenticeship passes more than 90% of exam takers, but BIBB does not publish where they work afterwards. India's national scheme trains at huge scale, yet the public NSDC Academy dashboard showed roughly one in four enrolled candidates placed. Conversely, a lower completion rate can still produce useful outcomes: England's HGV bootcamps completed 69.5% of starts in 2023-24 but 60.4% of all starters reached a positive outcome."),
    h2("9.2 Paid study time changes behaviour"),
    P("The DfE data is the clearest evidence in this review. Learners whose employer co-funded their bootcamp had completion 16 percentage points higher and outcome rates 40 points higher than independent learners. The reason is practical: the employer has a stake, the worker keeps earning, and the training connects to a real job. HR teams can copy that without waiting for a new government scheme."),
    h2("9.3 Funding source shapes what gets measured"),
    tbl([
        ["Funding source", "What it tends to report", "Blind spot"],
        ["Employer tuition benefit", "Participation, spend, internal moves", "Completion and placement by course"],
        ["Employer-built academy", "Cohorts, participants, planned graduates", "Actual completions and external jobs"],
        ["Government bootcamp", "Starts, completions, defined outcomes", "Whether the outcome is a new job or new duties"],
        ["National vocational system", "Exam passes, qualifications awarded", "Work after qualification"],
        ["Public-private fund", "Targets and counts across all sectors", "Sector-level results"],
    ], [110, 193, 194]),
    h2("9.4 The missing middle: mid-career workers"),
    P("Most public schemes focus on young entrants or unemployed jobseekers. Fewer target the incumbent warehouse worker or driver whose tasks will change before 2027. DHL's supervisor academy and Singapore's mid-career SCTP are the closest matches. This is the largest design gap in the evidence base."),
]

# 25
story += [PageBreak(), h1("10. Limits, estimates and how not to misuse this report"), rule(),
    h2("10.1 No 2027-only official statistics"),
    P("Briefs often ask for a neat 2027 number. The public forecasts behind this report use 2023-2027, 2025-2030 or 2030 horizons. Where this report assigns a HIGH, MEDIUM or LOW 2027 level, that is a labelled estimate. It is not a source statistic and should not be copied into a claim such as 'WEF says X% of drivers will lose jobs by 2027'."),
    h2("10.2 Counting problems"),
    bullets([
        "BIBB rounds absolute values to multiples of three for privacy, so totals may not add exactly.",
        "DfE revised its own 2023-24 HGV figures in 2026; this report uses the revised counts and notes the rounded headline.",
        "India's MSDE figure of 40% is a scheme-level rate, not a logistics-specific rate. The 23% placement figure covers all NSDC Academy sectors.",
        "Ontario's auditor found that the same programme met different KPI levels by round and by application rank. An average hides that spread.",
        "Partner-reported figures describe the partner's own students; they may use different intake standards.",
    ]),
    h2("10.3 Countries not covered in depth"),
    P("The brief asks for worldwide coverage but does not require every region. Japan's MLIT white paper and Korea's MOLIT smart-logistics plan are cited in the context section and reference list. They are not counted among the 12 full profiles because public outcome rates by cohort were not found on the named government pages. No China-based operator or government body is featured."),
    h2("10.4 Reproducibility"),
    P("The generator script for this PDF is stored in the same working folder. It builds the document from written content and the numbered reference list; the script also counts the recommendation words. To check the page count and text layer, use pypdf after generation."),
    callout("A fair summary",
            "Public evidence supports action on reskilling now, but it does not support precise job-loss claims for 2027. The honest position is: tasks are changing, some roles are clearly exposed, and only a few programmes publish results good enough to copy."),
]

# 26-27 recommendations
story += [PageBreak(), h1(REC_TITLE), rule(),
    P("Word count: %d. Guidance below is for HR leaders designing in-house upskilling tracks in logistics and freight. It is written for a mid-sized operator with 500 to 5,000 front-line workers." % REC_WORDS, CAP),
]
for para in REC.split("\n\n"):
    story.append(P(para, BODY_TIGHT))
    story.append(sp(3.2))

story.append(PageBreak())
story += [h1("11. Implementation checklist and closing note"), rule(),
    P("Use this checklist in the first 90 days. It turns the recommendations above into a short plan with owners and dates."),
    tbl([
        ["Step", "Owner", "By when", "Evidence to keep"],
        ["Map tasks for the top 8 logistics roles and mark automation pressure", "Operations + HR", "Day 30", "Task map signed by site managers"],
        ["Name two destination jobs for each HIGH-risk role", "HR business partners", "Day 45", "Role card with skills and pay band"],
        ["Agree completion and placement definitions over all starters", "HR analytics", "Day 45", "One-page definitions note"],
        ["Pilot one paid 'stay and adapt' cohort of 12-20 workers", "Site manager", "Day 90", "Timetable, attendance, assessment results"],
        ["Pilot one 'move and grow' cohort with a named provider", "Learning lead", "Day 90", "Provider contract and placement target"],
        ["Publish the first 60-day skill-use report", "Learning lead", "Day 150", "Manager feedback and skill-use log"],
        ["Review the risk table against your automation rollout dates", "Operations + HR", "Every 6 months", "Versioned risk table"],
    ], [168, 105, 78, 146]),
    h2("The one thing not to do"),
    P("Do not buy a large generic catalogue of online courses and call it a reskilling strategy. The public evidence reviewed here points the other way: short, job-linked training with paid time, a named destination and measured outcomes. Three programmes in this report publish job or outcome rates. Most do not. Your company can be the one that does."),
    h2("Closing note"),
    P("The logistics workforce will not be replaced in a single year. It will be rebuilt task by task. The companies that handle 2027 well will be the ones that tell workers early what is changing, fund the route to the next job, and report the result honestly."),
]

REFS = [
    ("1", "World Economic Forum, Future of Jobs Report 2025 (January 2025)", "https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf"),
    ("2", "World Economic Forum, Future of Jobs 2025: Jobs outlook", "https://www.weforum.org/publications/the-future-of-jobs-report-2025/2-jobs-outlook"),
    ("3", "World Economic Forum, Jobs of Tomorrow: Technology and the Future of the World's Largest Workforces (2025)", "https://reports.weforum.org/docs/WEF_Jobs_of_Tomorrow_Technology_and_the_Future_of_the_Worlds_Largest_Workforces_2025.pdf"),
    ("4", "World Economic Forum, Future of Jobs Report 2023: Jobs Outlook (2023-2027)", "https://www.weforum.org/publications/the-future-of-jobs-report-2023/3-jobs-outlook"),
    ("5", "World Economic Forum, Future of Jobs 2023 press release (23% job change by 2027)", "https://www.weforum.org/media/future-of-jobs-report-2023-up-to-a-quarter-of-jobs-expected-to-change-in-next-five-years"),
    ("6", "McKinsey & Company, Automation in logistics: Big opportunity, bigger uncertainty", "https://www.mckinsey.com/industries/logistics/our-insights/automation-in-logistics-big-opportunity-bigger-uncertainty"),
    ("7", "McKinsey Global Institute, Workforce transitions in a time of automation (2017)", "https://www.mckinsey.com/~/media/mckinsey/featured%20insights/future%20of%20organizations/what%20the%20future%20of%20work%20will%20mean%20for%20jobs%20skills%20and%20wages/mgi-jobs-lost-jobs-gained-report-december-6-2017.pdf"),
    ("8", "McKinsey & Company, The future of work in America", "https://www.mckinsey.com/~/media/mckinsey/featured%20insights/future%20of%20organizations/the%20future%20of%20work%20in%20america%20people%20and%20places%20today%20and%20tomorrow/the-future-of-work-in-america-full-report.pdf"),
    ("9", "ITF / OECD, Managing the Transition to Driverless Road Freight Transport (2017)", "https://www.oecd.org/content/dam/oecd/en/publications/reports/2017/05/managing-the-transition-to-driverless-road-freight-transport_b618e446/0f240722-en.pdf"),
    ("10", "ITF, Driverless Trucks: New Report Maps Out Global Action on Driver Jobs", "https://www.itf-oecd.org/driverless-trucks-new-report-maps-out-global-action-driver-jobs-and-legal-issues"),
    ("11", "OECD, Employment Outlook 2023: Artificial intelligence and jobs", "https://www.oecd.org/en/publications/oecd-employment-outlook-2023_08785bba-en/full-report/artificial-intelligence-and-jobs-no-signs-of-slowing-labour-demand-yet_5aebe670.html"),
    ("12", "OECD, Adapting (to) Automation - Transport Workforce in Transition (2023)", "https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/09/adapting-to-automation_fd689cc9/905fdc2c-en.pdf"),
    ("13", "US Bureau of Labor Statistics, Occupational projections overview, 2024-34", "https://www.bls.gov/opub/mlr/2026/article/industry-and-occupational-employment-projections-overview.htm"),
    ("14", "US Bureau of Labor Statistics, Occupational Outlook Handbook: heavy and tractor-trailer truck drivers", "https://www.bls.gov/ooh/transportation-and-material-moving/heavy-and-tractor-trailer-truck-drivers.htm"),
    ("15", "Correlation One, Amazon Career Choice case study", "https://www.correlation-one.com/case-study-amazon-career-choice"),
    ("16", "Correlation One, Amazon Case Study 2024 (PDF)", "https://www.correlation-one.com/hubfs/Content/Case%20Studies/Amazon%20Case%20Study%202024.pdf"),
    ("17", "Yahoo Finance, Amazon's 750,000 frontline-worker upskilling push (completion segments)", "https://finance.yahoo.com/news/300-colleges-400-courses-1-100000795.html"),
    ("18", "UPS, Jobs and Opportunity Report (Earn and Learn figures)", "https://about.ups.com/gb/en/our-company/great-employer/jobs-and-opportunity-report.html"),
    ("19", "UPS Careers, Earn & Learn programme page", "https://www.jobs-ups.com/us/en/earn-and-learn"),
    ("20", "International Youth Foundation and FedEx, Jóvenes con Entrega case study (2025)", "https://www.3blmedia.com/sites/default/files/other/IYF_FedEx_Case_Study_2025_Logistics_Training_Program.pdf"),
    ("21", "FedEx, 2026 Corporate Responsibility Report", "https://www.fedex.com/content/dam/fedex/us-united-states/sustainability/gcrs/FedEx_2026_CR_Report.pdf"),
    ("22", "DHL Group, 2024 Progress Report on Sustainability", "https://reporting-hub.group.dhl.com/ecomaXL/files/DHL-Group_2024-Progress-Report-on-Sustainability.pdf"),
    ("23", "DHL Supply Chain, Supervisory Academy case study", "https://www.dhl.com/content/dam/dhl/global/dhl-supply-chain/documents/pdf/SC_GLB%20-%20HR%20Modern%20Leader%20article%20+%20Supervisory%20Academy%20case%20study_EN_Final.pdf"),
    ("24", "DHL Group, GROW graduate programme (18 months; retention figure)", "https://careers.dhl.com/eu/tr/grow"),
    ("25", "UK Department for Education, Skills Bootcamps starts, completions and outcomes 2023-24", "https://explore-education-statistics.service.gov.uk/find-statistics/skills-bootcamps-starts-completions-and-outcomes/2023-24"),
    ("26", "UK Department for Education, HGV Skills Bootcamps data catalogue 2023-24", "https://explore-education-statistics.service.gov.uk/data-catalogue/data-set/b442b284-adbc-47f8-a92c-3dad5237e379"),
    ("27", "UK Department for Education, Evaluation of Skills Bootcamps 2022-23 (Wave 3)", "https://assets.publishing.service.gov.uk/media/683729a7dc6ebc5eca0cbb29/Evaluation_of_skills_bootcamps_-_2022_to_2023_-_completions_and_outcomes_report.pdf"),
    ("28", "Singapore Ministry of Education, Reporting CET Employment Outcomes (25 Sep 2025)", "https://www.moe.gov.sg/news/parliamentary-replies/20250925-reporting-cet-employment-outcomes"),
    ("29", "Singapore Ministry of Education, Career Impact of SkillsFuture Credits (25 Sep 2025)", "https://www.moe.gov.sg/news/parliamentary-replies/20250925-career-impact-of-skillsfuture-credits-mid-career-training-allowance-and-level-up-programme"),
    ("30", "Singapore EDB / SSG / WSG, new supply-chain management talent initiatives", "https://www.edb.gov.sg/en/news-and-insights/singapore-launches-new-talent-initiatives-to-grow-its-supply-chain-management-workforce"),
    ("31", "The Business Times, over half of SCTP trainees land jobs within six months", "https://www.businesstimes.com.sg/singapore/economy-policy/Over-half-of-SkillsFuture-Career-Transition-trainees-land-jobs-within-six-months"),
    ("32", "BIBB DAZUBI data sheet, Fachkraft für Lagerlogistik (2024)", "https://www.bibb.de/dienst/dazubi/dazubi/datasheet/download/30-7252.pdf"),
    ("33", "BIBB, Berufsbildung 4.0 - Fachkräftequalifikationen", "https://www.bibb.de/dienst/publikationen/download/9981"),
    ("34", "SBB, certificate supplement: Logistiek supervisor", "https://www.s-bb.nl/media/wuca450v/logistiek-supervisor-90217-1112-en.pdf"),
    ("35", "SBB, certificate supplement: Medewerker logistiek management", "https://www.s-bb.nl/media/2omn3ejv/medewerker-logistiek-management-material-management-10034-en-maart2014.pdf"),
    ("36", "UK government briefing paper, Vocational education and training in the Netherlands", "https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/303481/briefing-paper-vocational-education-system-netherlands.pdf"),
    ("37", "NCVER, VET qualification completion rates 2025", "https://www.ncver.edu.au/research-and-statistics/publications/all-publications/vet-qualification-completion-rates-2025"),
    ("38", "NCVER, VET student outcomes 2024", "https://ncver.edu.au/__data/assets/pdf_file/0038/9692804/VET_student_outcomes_2024.pdf"),
    ("39", "Jobs and Skills Australia, Diploma of Logistics (student outcomes)", "https://www.jobsandskills.gov.au/jobs-and-skills-atlas/training/full-qualification/TLI50224-diploma-of-logistics/student-outcomes"),
    ("40", "ILO / NSDC, Revolutionizing Skill Development: India's Sector Skills Councils", "https://www.ilo.org/sites/default/files/2024-05/Skills%20Bridge%20Masterclass_NSDC_Episode%207.pdf"),
    ("41", "India MSDE, Annual Report 2023-24 (skill mission statistics)", "https://www.msde.gov.in/static/uploads/2024/02/a58c37c42f8511ec0cadde5f64b4cce0.pdf"),
    ("42", "NSDC, Annual Impact Report 2024-25", "https://nsearchives.nseindia.in/corporate/500002120_23022026150831_NSDC_AIR_24_25.pdf"),
    ("43", "Business Standard, NSDC Academy placement ladder (8 Jun 2026)", "https://www.business-standard.com/industry/news/less-than-a-quarter-of-nsdc-academy-candidates-secure-placements-126061501033_1.html"),
    ("44", "Office of the Auditor General of Ontario, Skills Development Fund audit 2025", "https://www.auditor.on.ca/en/content/specialreports/specialreports/en25/AR-PA_SDF-TS_en25.pdf"),
    ("45", "Ontario MLITSD, Skills Development Fund Training Stream guide 2024-25", "https://forms.mgcs.gov.on.ca/en/dataset/aebb928f-4688-4ddd-ae8c-ea634d1fe387/resource/9c930785-ac98-48e9-ae7d-c5f8b7a9e3b2/download/2024-2025-skills-development-fund-training-stream-application-guide-en.pdf"),
    ("46", "Government of Ontario, SDF investment announcement, Belleville (13 Sep 2024)", "https://news.ontario.ca/en/release/1005045/ontario-training-new-workers-for-careers-in-the-skilled-trades-and-other-sectors-in-belleville"),
    ("47", "Dubai Customs, Dubai Logistics Academy programme page", "https://www.dubaicustoms.gov.ae/en/Pages/DubaiLogisticsAcademy.aspx"),
    ("48", "Dubai Customs, Dubai Logistics Academy launch (21 Nov 2024)", "https://www.dubaicustoms.gov.ae/en/mobile/Pages/newsdetails.aspx?itemid=2075"),
    ("49", "Dubai Customs / Zawya, Masar33 and Certified Specialist in Customs and Trade Operations", "https://www.zawya.com/en/press-release/government-news/dubai-customs-launches-masar33-to-empower-emiratis-in-logistics-501055"),
    ("50", "DP World Media Office, Global Education Platform and $35m education commitment (2024)", "https://mediaoffice.ae/en/news/2024/January/25-01/DP-World--launches-global-platform"),
    ("51", "DP World, Annual Report 2024", "https://www.dpworld.com/angola/-/media/project/dpwg/dpwg-tenant/corporate/global/media-files/annual-report-2024/final-web---dp-world-ar-2024-eng.pdf?rev=34925372c61a4960961e79eec7be9bc7"),
    ("52", "Japan MLIT, White Paper on Land, Infrastructure, Transport and Tourism, English summary", "https://www.mlit.go.jp/hakusyo/mlit/r06/hakusho/r07/data/R7_English%20Summary.pdf"),
    ("53", "The Asia Business Daily, Korea MOLIT logistics competitiveness plan and 700 trainees (2024)", "https://view.asiae.co.kr/en/article/2024030709524561683"),
    ("54", "The 5% Club, Employer Audit Summary Report 2024", "https://www.5percentclub.org.uk/wp5pc/wp-content/uploads/2024/05/Audit-Summary-Report-2024-FINAL.pdf"),
    ("55", "Logistics UK, written evidence to UK Parliament (training participation)", "https://committees.parliament.uk/writtenevidence/141167/pdf/"),
]

story += [h1("References"), rule(),
    P("All sources are public employer, government, intergovernmental or research pages. Numbering matches the in-text citations. Partner-reported sources are identified in the text.", CAP)]
ref_rows = [[P("#", CELLH), P("Source", CELLH), P("Public URL", CELLH)]]
for n, name, url in REFS:
    ref_rows.append([P(n, REFC), P(name, REFC), P(url, REFC)])
ref_tbl = Table(ref_rows, colWidths=[22, 235, 240], repeatRows=1, hAlign="LEFT")
ref_tbl.setStyle(TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.3, LINE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 1.2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1.2),
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
]))
story.append(ref_tbl)
story += [sp(5), P("End of report. Recommendation word count: %d. Reference count: %d." % (REC_WORDS, len(REFS)), CAP)]

print("Recommendation words:", REC_WORDS)
print("References:", len(REFS))
if not (780 <= REC_WORDS <= 830):
    print("WARNING: recommendation word count outside 780-830")
doc.build(story)
print("Built:", OUT, os.path.getsize(OUT), "bytes")
