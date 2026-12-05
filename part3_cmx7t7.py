# -*- coding: utf-8 -*-
"""Section 4: thematic synthesis."""
from lib_cmx7t7 import p, h1, h2, h3, bul, table, callout, note, st_body, st_small

def build():
    h1("4. Thematic synthesis")

    p("Six themes organise the evidence. They are analytic categories, not a taxonomy of programmes: a single "
      "study can contribute to more than one. Each theme states the claim the sources support, the strength of "
      "that support, and the main reason the claim should be held loosely.")

    h2("4.1 Theme 1: Paced, interactive, instructor-led instruction is associated with competence gains; "
       "self-guided and app-only delivery shows weaker and less consistent evidence")
    p("The most consistent finding across the corpus concerns the shape of instruction rather than the device "
      "being taught. The EAPC Opti(MI)se meta-analysis of educational methods for digital health literacy "
      "reported short-term mean improvements of 3.30 points (95% CI 1.21 to 5.40) and long-term improvements "
      "of 2.18 points (1.42 to 2.95) on the eHEALS-type measure, with negligible heterogeneity (I&sup2; = 0% and "
      "1%, respectively). Its component analysis is the important part: in-person and interactive interventions "
      "were the most effective, while app-based and online-only approaches showed limited benefit. That is a "
      "statement about the comparative value of human facilitation, not about the value of technology, and it "
      "is the finding most likely to generalise across programmes because it appears in a pooled analysis of "
      "both healthy older adults and people with chronic disease.")
    p("The single-arm meta-analysis by Dong and colleagues reaches a similar conclusion about the value of "
      "structured training but adds a crucial distinction. Across seven studies and 710 older adults (two "
      "randomised trials and five quasi-experimental studies), pooled digital health literacy interventions "
      "produced a standardized mean difference of 1.15 (95% CI 0.46 to 1.84) for eHealth literacy efficacy, "
      "but the corresponding effect on skills was 0.77 (95% CI &minus;0.30 to 1.85) and was not statistically "
      "significant. In plain terms, participants came to feel more confident in managing their health online, "
      "and the evidence for a measurable gain in demonstrated skill was weaker and more uncertain. That gap "
      "between perceived efficacy and measured skill is a recurring feature of this literature and should be "
      "reported explicitly whenever a programme claims a skills outcome from a self-report scale.")
    p("The primary studies are consistent with the pooled picture. The OITO project in northern Portugal ran "
      "eight workshops for adults aged 55 and older in three cities; 120 people were recruited, 81 completed the "
      "full programme, and 67 completed the post-programme measurement. Digital literacy improved at the second "
      "and third time points relative to baseline, with no significant difference between the two post-programme "
      "points, and self-reported autonomy improved at the later time point. Health literacy did not change "
      "significantly. The pattern is a clean demonstration that a structured series can move a competence "
      "measure while leaving a neighbouring construct untouched, and that adherence is part of the intervention's "
      "real-world dose rather than an incidental detail.")
    p("Two smaller studies point in the same direction. In Mexico, a blended, transition, or fully digital "
      "delivery of a digital literacy programme to about 20 adults in their sixties produced statistically "
      "significant increases regardless of delivery model over three to four months, which suggests that the "
      "format was not the binding constraint in that sample. In the United States, an undergraduate "
      "community-engaged course paired 27 students with 18 low-income older adults for eight weekly sessions at "
      "a senior centre; older adults showed increased digital literacy skills and confidence, while loneliness "
      "did not change and attitudes toward their own aging improved. A systematic review of instructional "
      "strategies reaches the same conclusion from the opposite direction: step-by-step instructions and careful "
      "pacing were the features most consistently associated with effective learning, alongside intergenerational "
      "learning, personal tutoring, game-based learning, dialogic learning, and peer learning as complementary "
      "approaches. A measurement review of older-adult digital literacy instruments warns that the field's "
      "constructs, item content, and self-report dependence vary enough that scores are not directly comparable "
      "across studies.")
    table(
        ["Instructional feature", "What the sources report", "Strength", "Main caveat"],
        [
            ["Scheduled multi-session series with a facilitator", "Improved competence scores in OITO, the Mexican study, and the undergraduate course; pooled effects in two meta-analyses", "Moderate", "Mostly single-group or non-randomised; dose varies"],
            ["Interactive, in-person delivery", "Most effective in the EAPC component analysis; app/online-only limited", "Moderate (pooled)", "Component analysis across mixed populations; not a head-to-head trial"],
            ["Step-by-step instruction and pacing", "Consistently recommended in the instructional-strategies review", "Moderate (synthesis)", "Recommendations derived from heterogeneous primary studies"],
            ["Self-guided app-only practice", "Limited benefit in the EAPC analysis; not the main format in the corpus", "Limited", "Few direct comparisons; adherence likely lower"],
            ["Short task-based assessment", "Distinguishes skill from perceived efficacy in Dong 2023", "Moderate (meta-analysis)", "Only two studies contributed to the skills analysis"],
        ],
        [46 * 2.83, 62 * 2.83, 30 * 2.83, 38 * 2.83])
    p("<b>Claim.</b> Structured, paced, interactive instruction with a human facilitator is associated with "
      "gains in older adults' digital competence, and the association is stronger for interactive and in-person "
      "formats than for self-guided app-only use. <b>Confidence.</b> Moderate for the direction of effect; "
      "low for the size of any format comparison, because no included study randomises format within a "
      "population.")

    h2("4.2 Theme 2: Intergenerational mentoring is feasible and mutually beneficial, but the competence evidence "
       "is largely uncontrolled")
    p("Intergenerational programmes pair older adults with student or volunteer mentors and are attractive "
      "because they address two problems at once: skills support for the older adult and communication, teaching, "
      "and patience experience for the younger participant. The quasi-experimental evaluation of the University "
      "of Rhode Island Cyber-Seniors programme is the strongest design in this theme. Half of a sample of senior "
      "centre participants took part in the programme and half did not. Participants improved on technology use, "
      "digital competence, loneliness, and unpaid community service, while non-participants did not. The groups "
      "were similar on most variables at baseline, but participants had higher education levels and more positive "
      "attitudes toward younger people, which is exactly the selection pattern that a volunteer recruitment "
      "channel produces. The direction of the association is therefore credible; the size is not.")
    p("The related digiAGE pilot report from the same programme describes improvements in technology use, digital "
      "competence, and access to community resources among older participants, and it is useful for what it "
      "documents about implementation: the programme is delivered through a university–community partnership, "
      "with student mentors and a curriculum that is adapted to the older adult rather than the reverse. The "
      "evidence is a pilot, without a comparison group, so it supports feasibility and perceived benefit rather "
      "than effect.")
    p("The undergraduate community-engaged study adds a second direction of benefit. Older adults showed "
      "increased digital literacy skills and confidence; loneliness did not change from pre to post; attitudes "
      "toward their own aging improved. On the student side, comfort in working with older adults increased "
      "while fear of older adults did not change. That asymmetry is worth noting for programme design: the "
      "intervention appears to reduce anxiety about working with older adults only partially, and the older "
      "adult's social outcome was not improved by eight weeks of one-to-one tutoring even though their skills "
      "were. Skills and loneliness are different targets requiring different doses of social contact.")
    p("The lifelong-learning systematic review identifies intergenerational learning as one of the approaches "
      "that can address the cognitive, social, attitudinal, and health-related needs of older adults, alongside "
      "personal tutoring, game-based learning, dialogic learning, and peer learning. That is a synthesis of "
      "strategies, not a trial of mentoring, and it does not quantify the mentoring effect. What the corpus "
      "supports is therefore a claim about feasibility, acceptability, and bidirectional benefit, with a "
      "suggestive but uncontrolled signal for older-adult competence. It does not support a claim that mentoring "
      "is superior to instructor-led instruction; the two are rarely compared, and mentoring usually includes "
      "instruction as a component.")
    callout("Design implication",
            "If a programme uses student mentors, evaluate the older-adult and student outcomes separately, and "
            "record mentor continuity. The most common implementation failure in the corpus is not a bad "
            "curriculum but a broken relationship: a volunteer or student who stops attending after three weeks "
            "undermines the mechanism that made the programme different from a class.")

    h2("4.3 Theme 3: Community settings and group delivery build social contact, but participation and adherence "
       "are the binding constraints")
    p("Group-based community programmes are the modal delivery model in the corpus, and their appeal is "
      "social as well as instructional. The Portuguese OITO study is the clearest illustration of the gap between "
      "recruitment and completion: 81% recruitment, 53% adherence to the eight-workshop series, and 94% "
      "satisfaction among those who completed. A 53% completion rate means that the programme reached a "
      "substantial number of people but that nearly half of those who started did not finish, and the satisfaction "
      "figure describes completers only. For a planning audience, the relevant number is the product of "
      "recruitment, completion, and measured change, not the satisfaction rate.")
    p("The Korean quasi-experiment provides a complementary picture. Sixty-two older adults attended a weekly "
      "programme across five locations over six weeks; the experimental group showed significant increases in "
      "smartphone use, video-recording capacity, happiness, and cognitive screening scores, with a difference of "
      "1.305 points on cognitive function (p = 0.05) and an 8.5% increase in the frequency of smartphone calls. "
      "The study used a difference-in-differences design with a comparison group, which is stronger than a "
      "single group, but the sample is small, the follow-up is short, and the outcomes include a cognitive "
      "screening score that is sensitive to practice effects. The positive results should be read as consistent "
      "with a real effect on daily use and well-being, not as a precise estimate.")
    p("The home-based volunteer study in Singapore shows a different trade-off. A volunteer-led, one-to-one, "
      "home-based programme for 138 digitally excluded adults aged 55 and older of lower socioeconomic status "
      "produced a mean difference of 2.28 (95% CI 1.37 to 3.20) in digital literacy favouring the intervention, "
      "with no statistically significant difference in loneliness, social network size, personal well-being, or "
      "EQ-5D utility and visual analogue scores. This is an important result for equity: one-to-one home support "
      "can reach adults who would not attend a centre, and it can raise competence, but competence alone did not "
      "translate into measurable social or health-related quality-of-life change in that study. The programme's "
      "model was goal-directed, which may explain the competence gain; its social model may have been too thin "
      "to change loneliness.")
    p("The rapid review of digital exclusion in social care synthesises 21 studies with sample sizes from 5 to "
      "381 and concludes that a range of multicomponent interventions can reduce physical, personal, and "
      "perceptual barriers and improve skills, knowledge, digital literacy, and self-efficacy, reduce "
      "technophobia, and increase technology use, including among people living in rural areas, at risk of social "
      "isolation, homebound, of lower socioeconomic status, and with visual impairment. It also concludes that "
      "structural barriers such as internet access and device affordability must be removed for improved and "
      "sustained inclusion. That conclusion reframes the delivery question: a well-designed workshop cannot "
      "compensate for the absence of a device or an affordable connection, and programmes that do not address "
      "access will show participation gains that do not persist.")
    table(
        ["Delivery model", "Reaches", "Reported outcome pattern", "Adherence / completion", "Main limitation"],
        [
            ["Group workshops in a community centre", "Older adults already connected to community life", "Competence gains; mixed social/wellbeing effects", "53% adherence in OITO; 81% recruitment", "Selection; transport; timing"],
            ["One-to-one home-based volunteer support", "Homebound, low-SES, isolated adults", "Competence gain (MD 2.28); no social/quality-of-life change", "Not reported as a series completion rate", "Volunteer capacity; no peer contact"],
            ["Intergenerational mentoring", "Older adults open to student contact", "Competence and confidence gains; loneliness mixed", "Pilot-scale; not reported as completion", "Mentor continuity; selection"],
            ["Digital navigator / library service", "Low-income and senior library users", "Reach and satisfaction; process outcomes", "Repeated contact by design", "No comparison group; funding dependence"],
            ["App-based or self-guided modules", "Self-directed learners", "Limited benefit in pooled analysis", "Adherence likely low, rarely reported", "No facilitator; few comparisons"],
        ],
        [38 * 2.83, 35 * 2.83, 42 * 2.83, 33 * 2.83, 30 * 2.83])
    p("<b>Claim.</b> Community-based group delivery and one-to-one home support both raise competence, but they "
      "serve different populations and neither reliably changes social connection or well-being on its own. "
      "<b>Confidence.</b> Moderate for reach and competence direction; low for adherence effects, because "
      "completion is reported inconsistently and is rarely the primary outcome.")

    h2("4.4 Theme 4: Digital navigator and library-based models bundle access, devices, skills, and trust, but "
       "the evidence documents implementation rather than effect")
    p("Digital navigator programmes differ from classes in that the support is personalised, repeated, and "
      "coordinated across connectivity, devices, and skills. The Texas State Library and Archives Commission "
      "evaluation of one-year grants to ten Texas libraries is the most systematic implementation account in "
      "the corpus. It reports that senior adults were a common user group, that one library's direct service "
      "reached 585 individuals by mid-July 2021 across a ten-month programme, exceeding its goal of 450 "
      "low-income or senior residents, and that all ten libraries described their programme as a success. The "
      "report is explicit that the libraries located success differently and that quantitative counts miss "
      "less tangible accomplishments, which is an honest admission about the limits of process data.")
    p("The evaluation of the Washington, D.C. and King County digital navigator programmes adds a service-"
      "navigation lens. It used pre- and post-surveys with a subset of participants, interviews with navigators "
      "and supervisors, focus groups with participants, and intake data. The programme offered laptops and "
      "low-cost internet together with skills support, and the report describes a shift from drop-in device "
      "lending toward holistic, goal-directed assistance: a library that began with a laptop and hotspot for "
      "older adults developed an elder technology class focused on smartphones and camera use, with navigators "
      "drawing on existing curricula such as NorthStar and adapting content in-language. The evaluation's own "
      "summary is that the combination of devices, affordable connectivity, and in-language instruction "
      "addressed an important need, particularly for community elders.")
    p("What the navigator literature does not provide is a competence estimate with a comparison group. The "
      "outcomes are reach, intake, satisfaction, and reported progress toward a goal. That is appropriate for "
      "an implementation question and insufficient for an effectiveness question. The rapid review's finding "
      "that structural barriers must be removed for sustained inclusion supports the navigator model's logic, "
      "because a navigator can address access and trust in a way that a classroom cannot, but it does not "
      "substitute for a trial of navigation itself. A defensible reading is that navigator services are a "
      "plausible delivery channel with documented reach and high acceptability, and that their effect on "
      "competence is unestimated rather than demonstrated.")
    p("<b>Claim.</b> Navigator and library models can reach older adults, including low-income and senior users, "
      "and bundle access with skills in a way that class-based programmes struggle to do. "
      "<b>Confidence.</b> Moderate for reach and acceptability; low for competence and service-use effects. "
      "The main risk is that navigation is funded as a short grant, leaves when the grant ends, and is "
      "mistaken for a substitute for sustained skills support.")

    h2("4.5 Theme 5: Online safety education can improve knowledge, caution, and engagement, but the evidence "
       "does not show reduced victimization")
    p("Safety education is the smallest and least mature theme. The strongest quantitative source is a "
      "randomised comparison of video-based and text-based anti-fraud education among 220 adults aged 60 and "
      "older, allocated 110 to each condition. The video group reported significantly higher total acceptance "
      "scores (B = 6.95, SE = 0.55, p &lt; 0.001), and the study reports gains in cognitive comprehension, "
      "emotional engagement, and behavioural intention related to fraud prevention. That is a meaningful result "
      "about format: for the same content, a video modality was more engaging and better understood than text. "
      "It is not a result about behaviour. Acceptance and intention are not scam avoidance, and the study "
      "reports no victimization or response-time outcome.")
    p("The broader review evidence points in the same direction at a lower resolution. The rapid review of "
      "digital exclusion reports that interventions can reduce technophobia and increase skills, knowledge, "
      "and self-efficacy, and that improvements were observed across subpopulations including people with "
      "visual impairment. Safety is one component of those skills rather than a separate outcome, and the "
      "corpus contains very few studies that measure scam detection, reporting behaviour, or actual "
      "victimization. Two recent studies published after the review window would have been directly relevant "
      "to that question, which is itself a reason to treat the safety theme as provisional: the literature is "
      "moving faster than the evidence base can absorb, and the window exclusion is a real limitation rather "
      "than a neutral filter.")
    p("The practical reading is that safety education should be judged on what it can plausibly change: "
      "knowledge of common fraud cues, confidence in pausing and verifying, and a willingness to report. "
      "Claims that a course prevents fraud are not supported by the corpus. Programmes should therefore "
      "measure behaviour or at least a simulated detection task, and should not use satisfaction with a "
      "safety video as evidence of safety.")
    callout("Measurement note",
            "A single post-test fraud-awareness task measures recognition immediately after training. It does "
            "not measure whether a person pauses before transferring money, verifies a request through a "
            "second channel, or reports a scam. Any evaluation that reports only the first should describe "
            "itself as an awareness study, not a safety intervention evaluation.")

    h2("4.6 Theme 6: Equity: skill gains are more consistent than gains in well-being, and structural barriers "
       "condition every outcome")
    p("The corpus includes several studies deliberately designed for groups that are usually under-represented: "
      "low-income older adults in Singapore, low-income older adults in a US community-engaged course, a "
      "culturally adapted Chilean programme, a rural Korean multi-site programme, and a rapid review that "
      "reports gains among people living in rural areas, at risk of social isolation, homebound, of lower "
      "socioeconomic status, and with visual impairment. The common pattern is that competence improves more "
      "readily than the wider outcomes that matter most to older adults.")
    p("The Singapore study is the clearest example. A volunteer-led, one-to-one, home-based programme for 138 "
      "digitally excluded adults aged 55 and older of lower socioeconomic status produced a significant "
      "digital literacy difference of 2.28 (95% CI 1.37 to 3.20) but no significant difference in loneliness, "
      "social network size, personal well-being, or EQ-5D. The Chilean culturally adapted study found a "
      "medium direct effect on digital literacy (r = 0.27) with a significant within-group change in the "
      "experimental group (t(31) = 3.56, p = 0.001) and no change in the control group (t(23) = 0.082, "
      "p = 0.93), but no direct impact on health literacy, health-related quality of life, or hedonic "
      "well-being. The US low-income course improved skills, confidence, and attitudes toward one's own aging "
      "but not loneliness. Three studies, three different countries, and the same dissociation: skills and "
      "self-perception move; social connection and health-related quality of life do not, at least over the "
      "doses studied.")
    p("The Korean study is a partial counterpoint: it reported increases in happiness and cognitive screening "
      "scores alongside smartphone use, which suggests that well-being outcomes are not invariably null, but "
      "the follow-up is short and the cognitive measure is vulnerable to practice effects. The rapid review's "
      "conclusion that structural barriers such as access and affordability must be removed is the strongest "
      "equity statement in the corpus: without device and connectivity access, skills training addresses only "
      "the second of three barriers, and the third is the benefit of using the service. Cultural adaptation "
      "and language are likewise necessary but under-evaluated; the Chilean programme is one of the few that "
      "describes adaptation explicitly, and it still found no downstream wellbeing effect.")
    p("<b>Claim.</b> Digital literacy interventions can reach and improve the skills of low-income, "
      "homebound, and otherwise excluded older adults, and cultural and language adaptation is part of what "
      "makes delivery acceptable. <b>Confidence.</b> Moderate for skill gains in targeted populations; low "
      "for downstream social, health, or wellbeing effects, which are mostly null or unmeasured. The "
      "equity implication is not that these programmes fail but that they are being asked to do work that "
      "requires income support, accessible design, and sustained social contact.")

    h2("4.7 Cross-cutting summary and what the evidence does not show")
    table(
        ["Theme", "Core claim", "Principal sources", "Design strength", "Main caveat"],
        [
            ["1. Paced interactive instruction", "Scheduled, facilitator-led, paced teaching is associated with competence gains; app-only use is weaker", "Kizilkilic 2025; Dong 2023; Quialheiro 2023; Miller 2024; Ahmad 2022", "Moderate (two meta-analyses; small primary studies)", "No head-to-head format trial; self-report and task measures mixed"],
            ["2. Intergenerational mentoring", "Feasible, acceptable, mutually beneficial; competence signal uncontrolled", "Leedahl 2023a; Leedahl 2023b; Miller 2024; Xu 2025", "Low to moderate (one quasi-experiment; pilots)", "Selection on education and attitudes; mentor continuity"],
            ["3. Community and one-to-one delivery", "Both raise competence; adherence and social outcomes are inconsistent", "Quialheiro 2023; Lee 2022; Ngiam 2022; Wale 2025", "Low to moderate", "Completion inconsistently reported; short follow-up"],
            ["4. Digital navigation", "Reaches older adults and bundles access with skills; effect unestimated", "TSLAC 2024; Applied Inference 2024; Wale 2025", "Low for effect; moderate for process", "No comparison group; funder-reported"],
            ["5. Online safety education", "Format matters (video > text) and knowledge improves; victimization not measured", "Zhou 2025; Wale 2025", "Low to moderate (one RCT of a surrogate)", "No behavioural or victimisation outcome; window excludes newer work"],
            ["6. Equity and the last mile", "Skills improve more reliably than social, health, or wellbeing outcomes", "Ngiam 2022; Carrasco-Dajer 2024; Miller 2024; Lee 2022; Wale 2025", "Low to moderate", "Downstream outcomes often null; structural barriers unaddressed by training"],
        ],
        [28 * 2.83, 46 * 2.83, 38 * 2.83, 26 * 2.83, 40 * 2.83])
    p("The evidence does not show that any single model is best. It does not show that training produces sustained "
      "changes in service use, fraud avoidance, or health behaviour. It does not provide cost estimates, and "
      "it contains no study of a bundled course-plus-mentor-plus-navigator programme, which is the model most "
      "funders actually buy. It does not include a trial longer than twelve months, a study with a formal "
      "cost-effectiveness analysis, or a head-to-head comparison of delivery formats. Those absences are the "
      "research agenda in Section 7, and they are more decision-relevant than any single effect size in the "
      "matrix.")
