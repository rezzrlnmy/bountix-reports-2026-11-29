# -*- coding: utf-8 -*-
"""Sections 5-8, references, and appendices."""
from lib_cmx7t7 import (p, h1, h2, h3, bul, table, callout, note, st_body, st_small, st_tiny,
                       st_cell, st_cellxs, st_cellxsw, st_cellw, E)
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from matrix_cmx7t7 import ROWS, MATRIX_COLS

REFS = [
 "Dong Q, Liu T, Liu R, Yang H, Liu C. Effectiveness of digital health literacy interventions in older adults: single-arm meta-analysis. <i>Journal of Medical Internet Research</i>. 2023;25:e48166. doi:10.2196/48166",
 "Kizilkilic SE, Xu L, Akinci B, Brors G, Back M, Baritello O, Falter M, Halvorsen S, Kaihara T, Kemps H, Mindham R, Mouine N, Ristic J, Salzwedel A, Scherrenberg M, Wilhelm M, Dendale P. Educational methods to improve digital health literacy: a systematic review and meta-analysis for the EAPC Opti(MI)se initiative. <i>European Journal of Preventive Cardiology</i>. 2025;zwaf354. doi:10.1093/eurjpc/zwaf354",
 "Xu L, Ng TKD, Lee CSY, Peng P, Chu SKW. A systematic review of digital literacy in lifelong learning for older adults: challenges, strategies, and learning outcomes. <i>Educational Technology Research and Development</i>. 2025;73(6):3627-3674. doi:10.1007/s11423-025-10530-w",
 "Leedahl SN, Brasher M, Capolino A, Estus E. Using a quasi-experimental study to examine program participation and outcomes for older adult intergenerational technology program participants. <i>Journal of Intergenerational Relationships</i>. 2023;22(2):291-313. doi:10.1080/15350770.2023.2209556",
 "Leedahl SN, Souza K, Capolino A, Brasher M, Pascuzzi E, Azzinaro C, Ellison T, Estus E, Maigret M. Improving technology use, digital competence, and access to community resources among older participants in the University of Rhode Island Engaging Generations Cyber-Seniors digiAGE pilot study. <i>Journal of Elder Policy</i>. 2023;2(3):55-92. doi:10.18278/jep.2.3.3",
 "Carrasco-Dajer CM, Vera-Calzaretta AR, Ubillos-Landa S, Oyanedel JC, Diaz-Gorriti V. Impact of a culturally adapted digital literacy intervention on older people and its relationship with health literacy, quality of life, and well-being. <i>Frontiers in Psychology</i>. 2024;15:1305569. doi:10.3389/fpsyg.2024.1305569",
 "Lee H, Lim JA, Nam HK. Effect of a digital literacy program on older adults' digital social behavior: a quasi-experimental study. <i>International Journal of Environmental Research and Public Health</i>. 2022;19(19):12404. doi:10.3390/ijerph191912404",
 "Ngiam NHW, Yee WQ, Teo N, Yow KS, Soundararajan A, Lim JX, Lim HA, Tey A, Tang KWA, Tham CYX, et al. Building digital literacy in older adults of low socioeconomic status in Singapore (Project Wire Up): nonrandomized controlled trial. <i>Journal of Medical Internet Research</i>. 2022;24(12):e40341. doi:10.2196/40341",
 "Quialheiro A, Miranda A, Garcia M Jr, Camargo de Carvalho A, Costa P, Correia-Neves M, Santos NC. Promoting digital proficiency and health literacy in middle-aged and older adults through mobile devices with the Workshops for Online Technological Inclusion (OITO) project: experimental study. <i>JMIR Formative Research</i>. 2023;7:e41873. doi:10.2196/41873",
 "Martinez-Alcala CI, Rosales-Lagarde A, Perez-Perez YM, Lopez-Noguerola JS, Bautista-Diaz ML, Agis-Juarez RA. The effects of COVID-19 on the digital literacy of the elderly: norms for digital inclusion. <i>Frontiers in Education</i>. 2021;6:245. doi:10.3389/feduc.2021.716025",
 "Arthanat S. Promoting information communication technology adoption and acceptance for aging-in-place: a randomized controlled trial. <i>Journal of Applied Gerontology</i>. 2021;40(5):471-480. doi:10.1177/0733464819891045",
 "Bevilacqua R, Strano S, Di Rosa M, Giammarchi C, Katka Cerna K, Mueller C, Maranesi E. eHealth literacy: from theory to clinical application for digital health improvement. Results from the ACCESS training experience. <i>International Journal of Environmental Research and Public Health</i>. 2021;18(22):11800. doi:10.3390/ijerph182211800",
 "Wale A, Everitt J, Ayres T, Okolie C, Morgan HE, Shaw H, Cooper A, Edwards A, Lewis R. Effectiveness of interventions for addressing digital exclusion in older adults in the social care domain: rapid review. <i>JMIR Aging</i>. 2025;8:e70377. doi:10.2196/70377",
 "Ahmad NA, Abd Rauf MF, Mohd Zaid N, Zainal A, Tengku Shahdan TS, Abdul Razak FH. Effectiveness of instructional strategies designed for older adults in learning digital technologies: a systematic literature review. <i>SN Computer Science</i>. 2022;3(2):130. doi:10.1007/s42979-022-01016-0",
 "Oh SS, Kim KA, Kim M, Oh J, Chu SH, Choi J. Measurement of digital literacy among older adults: systematic review. <i>Journal of Medical Internet Research</i>. 2021;23(2):e26145. doi:10.2196/26145",
 "Zhou YB, Bu YR, Bao Q, Zhao HJ. Multimodal anti fraud education improves cognitive emotional and behavioral engagement in older adults. <i>Scientific Reports</i>. 2025;15. doi:10.1038/s41598-025-15519-2",
 "Texas State Library and Archives Commission. <i>Launching Digital Navigator Programs in Texas: Findings from the 2021-2022 Library Grant Programme</i>. Austin, TX: TSLAC; February 2024. Available at: https://www.tsl.texas.gov/ (report archive)",
 "Applied Inference. <i>Evaluation of the WDC Digital Navigator Program: Seattle/King County and Washington, D.C.</i> 2024. Programme evaluation report.",
 "Miller LMS, Callegari RA, Abah T, Fann H. Digital literacy training for low-income older adults through undergraduate community-engaged learning: single-group pretest-posttest study. <i>JMIR Formative Research</i>. 2024;8:e51675. doi:10.2196/51675",
]


def small_table(header, rows, widths, fs=6.6, header_style=st_cellxsw, cell_style=st_cellxs):
    data = [[Paragraph(h, header_style) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), cell_style) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor("#1f3a5f")),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.4, HexColor("#9fb3c8")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, HexColor("#e8eef5")]),
        ('LEFTPADDING', (0, 0), (-1, -1), 2.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 2.5),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    E.append(t)
    E.append(Spacer(1, 4))


def build():
    # ------------------------------------------------------------------ 5
    h1("5. Effectiveness, dose, and the limits of the numbers", page_break=False)
    p("This section collects the reported effect estimates and the implementation figures in one place. The "
      "purpose is to let a reader see how much quantitative support exists for each claim in Section 4, and how "
      "little of it is comparable. Two of the nineteen sources are meta-analyses; one is a rapid review; the "
      "remaining sixteen are primary evaluations or agency reports. Only seven report a numeric estimate with a "
      "confidence interval or test statistic that can be quoted directly, and only one is a randomised trial of "
      "a format comparison.")

    h2("5.1 Reported estimates")
    table(
        ["Source", "Design", "n", "Outcome", "Reported estimate", "How it should be read"],
        [
            ["Kizilkilic 2025 [2]", "Meta-analysis", "Pooled studies", "eHEALS-type DHL score", "Short-term MD 3.30 (1.21 to 5.40); long-term MD 2.18 (1.42 to 2.95); I2 = 0% and 1%", "Pooled educational effect; in-person/interactive components most effective"],
            ["Dong 2023 [1]", "Single-arm meta-analysis", "710 across 7 studies", "eHEALS efficacy and skills", "Efficacy SMD 1.15 (0.46 to 1.84); skills SMD 0.77 (-0.30 to 1.85), NS", "Confidence gains clear; measured-skill gain uncertain"],
            ["Ngiam 2022 [8]", "Non-randomised controlled", "138", "Digital literacy (Project Wire Up)", "MD 2.28 (1.37 to 3.20), p < 0.001", "Competence gain without social or EQ-5D change"],
            ["Carrasco-Dajer 2024 [6]", "Quasi-experimental, non-equivalent control", "56 (32/24)", "Digital literacy and well-being", "r = 0.27; t(31) = 3.56, p = 0.001; control t(23) = 0.082, p = 0.93; no HL/QoL/wellbeing effect", "Skill gain only; downstream outcomes null"],
            ["Quialheiro 2023 [9]", "Quasi-experimental, non-randomised", "120 recruited; 81 completed; 67 measured", "Digital literacy; autonomy; health literacy", "Digital literacy improved at T2/T3 vs T1, no T2-T3 difference; autonomy improved at T3; no HL change; 53% adherence; 94% satisfaction", "Completion and satisfaction are not the same as effect"],
            ["Lee 2022 [7]", "Quasi-experimental difference-in-differences", "62", "Smartphone use, happiness, cognitive screening, calls", "Cognitive beta = 1.305, p = 0.05; happiness +3.7; cognitive +1.1; calls +8.5%", "Small sample; practice effects possible"],
            ["Zhou 2025 [16]", "Randomised between-subjects", "220 (110/110)", "Anti-fraud acceptance and engagement", "B = 6.95, SE = 0.55, p < 0.001 for video vs text", "Format effect on a surrogate; no behaviour outcome"],
            ["Leedahl 2023a [4]", "Quasi-experimental", "Senior-centre participants and non-participants", "Technology use, competence, loneliness, community service", "Participants improved; non-participants did not; baseline differences in education and attitudes", "Direction credible; size not established"],
            ["Leedahl 2023b [5]", "Pilot pre/post", "Pilot sample", "Technology use, competence, community resources", "Improvements reported; no comparison group", "Feasibility and perceived benefit only"],
            ["Wale 2025 [13]", "Rapid review", "21 studies; samples 5-381", "Digital exclusion outcomes", "1,540 records; 1,307 after deduplication; 68 full text; 21 included; 3 RCT, 10 non-randomised, 8 before-after", "Range and direction of evidence; no pooled effect"],
            ["Miller 2024 [19]", "Single-group pre/post", "18 older adults; 27 students", "Digital literacy, confidence, loneliness, attitudes", "Skills and confidence increased; loneliness unchanged; attitudes toward aging improved; student comfort increased", "Single group; feasibility and engagement signal"],
            ["TSLAC 2024 [17]", "Agency implementation evaluation", "10 libraries; 585 reached by one library", "Reach and process", "585 individuals against a goal of 450 by mid-July 2021 over 10 months; all 10 libraries reported success", "Process and reach; no competence estimate"],
        ],
        [21 * 2.83, 27 * 2.83, 21 * 2.83, 26 * 2.83, 45 * 2.83, 38 * 2.83])
    p("Two things stand out. First, the estimates that are largest tend to come from the least controlled designs: "
      "the single-group pilot and the agency reach figures are where the most encouraging numbers appear, while "
      "the controlled comparisons produce moderate differences that are real but not transformative. Second, "
      "the two meta-analyses disagree in magnitude only because they measure different constructs: "
      "self-reported efficacy (SMD 1.15) and measured skill (SMD 0.77, not significant) in one; a "
      "health-literacy scale mean difference in the other. Neither can be converted into the other.")

    h2("5.2 Dose, duration, and the missing dose-response evidence")
    p("The included evaluations used doses that are broadly similar but not commensurable: six weekly sessions "
      "over six weeks in the Korean study; eight weekly workshops over eight weeks in Portugal and in the "
      "undergraduate course; three to four months in the Mexican study; and a ten-week community-engaged course "
      "with eight weeks of training. One programme ran longer, and the navigator services were open-ended and "
      "repeat-contact by design. There is no included study that varies dose deliberately and measures the "
      "response, so the corpus cannot say whether eight sessions are sufficient, whether a booster at three "
      "months helps, or whether the second half of a series adds anything beyond the first. The adherence "
      "data suggest that the question is practical rather than academic: a 53% completion rate means that a "
      "programme's effective dose is the dose attendees actually receive, and that is often well below the "
      "intended dose.")
    p("Two design features recur at effective doses: a named human contact and a task the participant must "
      "complete with the device, rather than content consumed about the device. Where the task was real (a "
      "call made, a photo taken, a form completed), competence measures moved. Where the outcome was a "
      "satisfaction or confidence question, the evidence is compatible with a placebo-like response to attention. "
      "That is not a reason to dismiss confidence measures; it is a reason to pair them with a task.")

    h2("5.3 What the numbers do not support")
    bul([
        "<b>No pooled estimate.</b> The two meta-analyses use different instruments, populations, and comparators. "
        "Combining them would be an arithmetic operation without a meaning.",
        "<b>No conversion to a common effect size.</b> Mean differences on different scales cannot be summed, and "
        "standardised differences from single-arm meta-analyses are not directly comparable to between-group "
        "standardised differences.",
        "<b>No cost-effectiveness conclusion.</b> No included study reports the cost per participant, the cost per "
        "measured unit of gain, or the cost of navigator time. Funders make these decisions on other grounds; "
        "the evidence base does not support them.",
        "<b>No long-term claim.</b> The longest reported follow-up is a one-month maintenance point; the rest are "
        "immediate post-tests. Any statement that skills persist beyond a few months is extrapolation.",
        "<b>No behaviour-change claim for safety.</b> The one randomised safety study measured acceptance and "
        "engagement, not detection, reporting, or victimisation.",
    ])

    # ------------------------------------------------------------------ 6
    h1("6. Practice recommendations", page_break=False)
    p("Eight recommendations follow. Each states the action, the evidence behind it, a confidence judgement, and "
      "the failure mode that would undermine it. The grades are the review's own, based on design and reporting "
      "as documented in Section 3.3; they are not a formal GRADE assessment.")
    table(
        ["#", "Recommendation", "Evidence", "Confidence", "Failure mode"],
        [
            ["1", "Define the outcome and the dose before launch: a task-based competence measure, a usage measure, and one wellbeing or social measure, with a follow-up point.", "Kizilkilic 2025; Dong 2023; Carrasco-Dajer 2024", "Moderate for measurement design", "Programmes that measure only satisfaction cannot detect whether anything changed"],
            ["2", "Deliver a scheduled, paced, interactive series with a named facilitator; do not use an app-only module as the sole intervention.", "Kizilkilic 2025; Quialheiro 2023; Ahmad 2022", "Moderate", "Adherence falls; self-guided completion is low and rarely measured"],
            ["3", "Track completion, not just enrolment, and design a one-to-one follow-up for people who miss sessions.", "Quialheiro 2023 (53% adherence); Ngiam 2022; Miller 2024", "Moderate", "Reaching 120 people and completing 81 is not the same service"],
            ["4", "Budget for device and connectivity access, or pair the training with a navigator who can supply them.", "Wale 2025; TSLAC 2024; Applied Inference 2024", "Moderate for access as a precondition; low for effect", "Training without access produces skills that cannot be practised"],
            ["5", "If using intergenerational mentors, plan continuity and evaluate older-adult and student outcomes separately.", "Leedahl 2023a; Leedahl 2023b; Miller 2024", "Low to moderate", "Mentor turnover breaks the relationship that is the mechanism"],
            ["6", "Treat safety education as awareness training; measure simulated detection and reporting, not satisfaction.", "Zhou 2025; Wale 2025", "Low for behaviour; moderate for knowledge", "Claims of fraud prevention outrun the evidence"],
            ["7", "Run navigator services around individual goals with repeated contact, in-language and accessible delivery, and funding beyond a single grant.", "TSLAC 2024; Applied Inference 2024; Wale 2025", "Moderate for reach and process; low for competence", "Grant-funded pilots end and the benefit ends with them"],
            ["8", "Evaluate with a comparison group where feasible (waitlist or matched site) and a six-month follow-up; report exclusions and completion.", "Leedahl 2023a; Ngiam 2022; Carrasco-Dajer 2024", "Moderate for design feasibility; low for current evidence", "Pre/post designs cannot separate the programme from time and attention"],
        ],
        [9 * 2.83, 54 * 2.83, 37 * 2.83, 31 * 2.83, 47 * 2.83])
    p("<b>A practical sequencing note.</b> For a single community organisation with limited capacity, the "
      "evidence supports starting with recommendation 2 and 3: a scheduled, paced, facilitator-led series with "
      "a task-based measure and a completion count. That is the lowest-risk configuration with the most "
      "consistent support. Recommendations 4 and 7 are the ones most often skipped and most often decisive, "
      "because a course that assumes a device and a connection trains a smaller and already better-off group "
      "than the organisation intends to serve. Recommendation 8 is what turns a service into evidence; it is "
      "the one most often omitted, and its absence is the main reason this review could not estimate effects.")
    p("<b>What the recommendations do not claim.</b> They do not claim that any sequence will produce a specified "
      "improvement, that group delivery is superior to one-to-one delivery, or that mentoring costs less than "
      "instruction. They claim only that these choices are consistent with the pattern in the evidence and "
      "that their alternatives leave the organisation unable to tell whether it worked.")

    # ------------------------------------------------------------------ 7
    h1("7. Limitations and research agenda", page_break=False)
    h2("7.1 Limitations")
    bul([
        "<b>Search scope.</b> The search was a targeted high-yield harvest across Europe PMC, PubMed, Crossref, and "
        "two agency report archives, not an unrestricted multi-database systematic search. Studies in non-English "
        "journals, in books and book chapters, and in grey literature outside the two archives searched are "
        "likely under-represented.",
        "<b>Single-analyst screening.</b> The two coding passes were performed by one analyst without blinding. "
        "Agreement was 91.7%, and both disagreements were adjudicated, but a second independent reviewer could "
        "have reached different borderline decisions. The likely direction of error is over-inclusion.",
        "<b>Design-level appraisal only.</b> Risk of bias was judged from the design and the available record, not "
        "from a full-text critical appraisal. Several judgements would change with access to allocation details, "
        "missing-data handling, and outcome-definition tables.",
        "<b>Short follow-up.</b> The corpus is dominated by immediate post-tests. Maintenance, decay, and the "
        "effect of booster sessions are unknown. The one-month point in a single study is not a maintenance "
        "estimate.",
        "<b>Publication and reporting bias.</b> Small, favourable, single-site evaluations are more likely to be "
        "published than null community evaluations. The inclusion of agency reports mitigates this without "
        "eliminating it, and the proportion of uncontrolled studies in the corpus is itself a warning.",
        "<b>Outcome heterogeneity.</b> Competence, confidence, usage, satisfaction, wellbeing, and safety are "
        "different constructs. The measurement review in the corpus documents instrument heterogeneity, and the "
        "review could not harmonise outcomes beyond grouping them by construct.",
        "<b>Window and currency.</b> The 2020-2025 window excludes newer safety and modality research, including "
        "work published after mid-2025 that may change the apparent strength of the safety theme. Conclusions "
        "about video-based safety education should be treated as provisional.",
        "<b>No cost data.</b> Cost, staffing, and scalability are not reported in a comparable way, so the review "
        "cannot say which model is more efficient per participant or per unit of measured gain.",
    ])
    h2("7.2 Research agenda")
    p("Five study designs would change the practice evidence most. <b>First, a randomised or cluster-randomised "
      "comparison of delivery formats</b> within the same population and curriculum, with a task-based primary "
      "outcome and a six-month follow-up. <b>Second, a bundled-intervention trial</b> that tests a course plus "
      "mentoring plus navigation against a course alone, because funders buy bundles and the corpus contains no "
      "bundled evaluation. <b>Third, a dose-response study</b> that randomises the number of sessions or the "
      "addition of a booster, with completion recorded as a process outcome. <b>Fourth, a safety study with a "
      "behavioural outcome</b>, such as a simulated phishing task with a response delay, a reporting intention "
      "measured by action rather than self-report, and a follow-up measure of susceptibility. "
      "<b>Fifth, a cost and equity study</b> that reports cost per participant and per unit of measured gain, "
      "disaggregates by income, language, disability, and housing, and includes the cost of access support.")
    p("Until such evidence exists, the responsible position is the one the corpus supports: structured, paced, "
      "interactive instruction with a human facilitator improves digital competence in older adults, with the "
      "largest and most consistent gains in motivated, community-connected participants; social and wellbeing "
      "gains are not guaranteed; and navigation and access support are necessary conditions for skills to "
      "translate into service use. That position is modest, and it is the one the designs can bear.")

    # ------------------------------------------------------------------ 8
    h1("8. Conclusion", page_break=False)
    p("Older adults in metropolitan areas increasingly encounter digital services by default, and the programmes "
      "built to help them vary widely in format, dose, and quality. This review found 19 sources published "
      "between January 2020 and June 2025 that describe or evaluate structured interventions for technology "
      "fluency, online safety, or service navigation. The consistent finding is that scheduled, paced, "
      "interactive instruction with a human facilitator is associated with measurable gains in digital "
      "competence, and that interactive and in-person formats outperform self-guided app-only approaches in "
      "the pooled evidence. Intergenerational mentoring is feasible and mutually beneficial, with a credible but "
      "largely uncontrolled signal for older-adult competence. Community and one-to-one delivery each reach "
      "different populations, and neither reliably changes loneliness or well-being on its own. Digital navigator "
      "and library models reach older adults and bundle access with skills, but their effect on competence is "
      "unestimated. Safety education improves knowledge and engagement, with evidence that video outperforms "
      "text, but no evidence that it reduces victimization.")
    p("The most important finding is negative. The corpus does not contain a trial of a bundled programme, a "
      "cost-effectiveness analysis, a follow-up beyond a few months, or a behaviour-based safety outcome. Those "
      "gaps are not reasons to withhold the practice guidance in Section 6; they are reasons to implement it "
      "with a comparison group, a task-based measure, and a follow-up long enough to detect decay. A programme "
      "that measures only satisfaction will produce a positive result whether or not it taught anyone to do "
      "anything. The recommendations in this review are designed to be adopted with that measurement in place, "
      "so that the next review can replace a direction of effect with an estimate.")

    # ------------------------------------------------------------------ refs
    h1("References")
    p("All sources are publicly retrievable. Journal articles include DOI; agency reports include the issuing "
      "body and year. References are numbered to match the evidence matrix in Appendix A.", st_small)
    for i, r in enumerate(REFS, 1):
        E.append(Paragraph("<b>[%d]</b> %s" % (i, r), st_small))
        E.append(Spacer(1, 2))

    # ------------------------------------------------------------------ appendix A
    h1("Appendix A. Structured evidence matrix")
    p("The matrix is the extracted dataset behind the synthesis. It contains one row per included source, with "
      "design, sample, intervention and dose, outcome and reported result, design-level risk-of-bias judgement, "
      "and evidence grade. A machine-readable CSV version is supplied alongside this PDF "
      "(<i>bountix_cmx7t75ai03v3kc2p2lsp6zk3_evidence_matrix.csv</i>). Risk-of-bias judgements are design-level "
      "and are not full-text appraisals.", st_small)
    small_table(MATRIX_COLS, list(ROWS), [7 * 2.83, 32 * 2.83, 21 * 2.83, 23 * 2.83, 29 * 2.83, 37 * 2.83, 15 * 2.83, 14 * 2.83])

    # ------------------------------------------------------------------ appendix B
    h1("Appendix B. Search strings, screening log, and extraction fields", page_break=False)
    h2("B.1 Search log")
    p("The table records the query families, the channels used, and the purpose of each. Counts are the candidate "
      "records assembled, not database yield figures, because the harvest was targeted rather than exhaustive.", st_small)
    table(
        ["Query", "Channel(s)", "Purpose", "Candidates"],
        [
            ["Q1", "Europe PMC; PubMed; Crossref", "Interventions and outcomes (Q1)", "Included in the 26-record candidate set"],
            ["Q2", "Europe PMC; PubMed; web", "Intergenerational, mentoring, community, navigator models", "Included"],
            ["Q3", "Europe PMC; PubMed; web", "Online safety, fraud, scam, misinformation", "Included"],
            ["Q4", "Europe PMC; web; agency archives", "Digital inclusion, service navigation, telehealth", "Included"],
            ["Q5", "Europe PMC; Crossref", "Systematic, rapid, meta, and scoping reviews", "Included"],
            ["Q6", "Europe PMC", "Instruments, measurement, scales", "Included"],
            ["Q7", "Europe PMC; PubMed; web", "Format and dose: workshops, courses, blended, app, nudges", "Included"],
            ["Q8", "TSLAC report archive; agency evaluation reports", "Grey literature and implementation evidence", "Included"],
        ],
        [16 * 2.83, 52 * 2.83, 78 * 2.83, 30 * 2.83])
    h2("B.2 Screening log")
    p("The companion screening log records every candidate with its citation or description, the eligibility "
      "decision at title/abstract and at full-text stage, the reason for exclusion where applicable, the Pass A "
      "and Pass B decisions, whether the passes agreed, and the adjudication where they did not. The two "
      "disagreements are both visible in the log: the mean-age-59 sample was included on the basis of separate "
      "older-adult results, and the confidence-only evaluation was excluded because confidence is not a "
      "competence or behavioural measure. A reader can re-derive the 19 included records from the log and the "
      "matrix without access to the review software.", st_small)
    h2("B.3 Extraction fields")
    p("Citation; design; country and setting; sample size; age profile; population characteristics (income, "
      "education, disability, language, digital experience); intervention content; dose (sessions, duration, "
      "facilitator, mode); comparator; outcome construct; instrument; follow-up point; reported result with "
      "uncertainty; author interpretation; design-level risk of bias; evidence grade; inclusion or exclusion "
      "reason.", st_small)
    h2("B.4 Reproducibility statement")
    p("The report, the evidence matrix, the screening log, and the search log are supplied together. The search "
      "strings in Section 2.2 and Appendix B are reproducible as written; the candidate set is a curated "
      "harvest rather than a database export, so a reader re-running the queries will obtain a different total "
      "and should treat the flow counts in Section 3.1 as a description of the corpus assembled here rather "
      "than as a general yield. The matrix and the screening log use the same identifiers (S01-S19) so that any "
      "claim in the text can be traced to a row and any row can be traced to a source.", st_small)
