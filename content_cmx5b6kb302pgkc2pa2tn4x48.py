# -*- coding: utf-8 -*-
"""Build report for order cmx5b6kb302pgkc2pa2tn4x48 (PDF + markdown companion)."""

import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak,
)

ORDER = "cmx5b6kb302pgkc2pa2tn4x48"
BOUNTY = "cmx5b5mtk02ookc2plv5lj813"
OUT_PDF = "/root/.hermes/cache/scratch/bountix-reports/bountix_%s.pdf" % ORDER
OUT_MD = "/root/.hermes/cache/scratch/bountix-reports/bountix_%s.md" % ORDER

NAVY = colors.HexColor("#17324d")
TEAL = colors.HexColor("#0f6b6b")
LIGHT2 = colors.HexColor("#f2f6f8")
RULE = colors.HexColor("#b9c6d0")
GREY = colors.HexColor("#4a4a4a")

BODY = ParagraphStyle("body", fontName="Times-Roman", fontSize=10.1, leading=14.0,
                     alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#111111"))
BODY_S = ParagraphStyle("body_s", parent=BODY, fontSize=9.3, leading=12.4, spaceAfter=4)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15.5, leading=19, textColor=NAVY,
                   spaceBefore=14, spaceAfter=6, keepWithNext=1)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.6, leading=14.6, textColor=TEAL,
                   spaceBefore=10, spaceAfter=4, keepWithNext=1)
H3 = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=10.2, leading=13.4,
                   textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=1)
CAP = ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=8.6, leading=11, textColor=NAVY,
                    spaceBefore=8, spaceAfter=3, keepWithNext=1)
NOTE = ParagraphStyle("note", fontName="Times-Italic", fontSize=8.4, leading=11, textColor=GREY,
                     spaceBefore=3, spaceAfter=10, alignment=TA_LEFT)
CELL = ParagraphStyle("cell", fontName="Times-Roman", fontSize=7.2, leading=9.0,
                     alignment=TA_LEFT, spaceAfter=0)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Times-Bold")
CELLH = ParagraphStyle("cellh", fontName="Helvetica-Bold", fontSize=7.2, leading=9.0,
                      alignment=TA_LEFT, textColor=colors.white, spaceAfter=0)
QUOTE = ParagraphStyle("quote", parent=BODY, fontSize=9.6, leading=12.6, leftIndent=14,
                      rightIndent=14, textColor=colors.HexColor("#222222"), spaceBefore=3, spaceAfter=9)


def P(t, style=BODY):
    return Paragraph(t, style)


def tbl(caption, header, rows, widths):
    data = [[Paragraph(h, CELLH) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), CELL) for c in r])
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return [Paragraph(caption, CAP), t, NOTE("Source: as cited in the table; see the source register for full references.")]


COVER = [
    ("spacer", 24 * mm),
    ("kicker", "RESEARCH REPORT  |  CITED SYNTHESIS"),
    ("title", "Digital Detox and Screen-Time Reduction Among Gen-Z Consumers"),
    ("subtitle", "Behavioural drivers, the product market for digital wellbeing, and the global wellbeing evidence, 2018-2026"),
    ("spacer", 10 * mm),
]

COVER_META = [
    ["Order reference", "cmx5b6kb302pgkc2pa2tn4x48"],
    ["Bounty ID", "cmx5b5mtk02ookc2plv5lj813"],
    ["Category", "research-report (junior)"],
    ["Deliverable", "Cited research report with comparison table, evidence matrix and source register"],
    ["Evidence base", "17 public sources, 2016-2026: peer-reviewed psychology and medical journals, HCI-adjacent research, and public product or institutional documentation"],
    ["Prepared", "4 December 2026"],
    ["Status", "Final delivery for commission"],
]

COVER_NOTE = (
    "How to read this report. Figures are attributed to a named source in square brackets. "
    "Estimates, derived comparisons and interpretive judgements are labelled as such. "
    "The evidence matrix in Section 5 marks each finding as correlational, experimental, or "
    "expert consensus, and no section treats a correlation as a cause. "
    "This is a desk-based synthesis of public evidence: no primary data were collected, no "
    "products were purchased for testing, and no clinical or medical advice is given. "
    "Product descriptions reflect public documentation and store listings at the time of writing."
)

SECTIONS = [
    ("h1", "1. Introduction and scope"),
    ("p", "Gen-Z consumers are the cohort most often credited with turning screen time from a private habit into a public complaint. "
          "They are also the cohort most often described in terms of a single behavioural variable: hours on a screen. This report "
          "takes the complaint seriously and the variable sceptically. Its three questions are: why do Gen-Z consumers pursue "
          "reduced screen time; what does the market for reducing it look like, and how do its products differ in design; and what "
          "does the research literature actually show about wellbeing outcomes after voluntary reduction?"),
    ("p", "The argument developed here is deliberately uncomfortable for both the market and the moral-panic versions of the story. "
          "The demand for change is real and commercially substantive, and the best-evidenced pathway from screen use to worse "
          "outcomes runs through sleep and through specific design features such as interruptions and bedtime use, not through raw "
          "hours alone. At the same time, the causal evidence that a few weeks of abstinence produces large wellbeing gains is thin, "
          "single-platform, and short. Most of what the public calls 'the science of digital detox' is either correlational, "
          "observational meta-analysis, or vendor argument."),
    ("p", "The evidence base comprises seventeen public sources published between 2016 and 2026: peer-reviewed studies in psychology, "
          "medical and human-factors journals; two policy or professional-guidance documents; consumer and social research from a "
          "major polling organisation and a digital-culture observatory; and documentation from platform vendors and app providers. "
          "The brief requires at least twelve sources spanning psychology journals, human-computer-interaction-adjacent research and "
          "consumer-technology reports; this report exceeds that floor and states the gap that remains, which is independent retention "
          "and satisfaction data for commercial wellbeing products."),
    ("p", "Two boundaries are set in advance. First, this is not a clinical document: it does not assess individuals, diagnose "
          "behavioural addiction, or recommend treatment. Second, no product is endorsed. Where a vendor's own description is used, "
          "it is identified as a vendor claim rather than as independent evidence. The report distinguishes what is measured, what is "
          "inferred, and what is assumed."),

    ("h1", "2. Defining the cohort and the construct"),
    ("p", "The term Gen-Z is used loosely in marketing and tightly in nothing. Pew Research Centre's conventional definition places "
          "the cohort between 1997 and 2012, which spans people who experienced pre-smartphone childhoods and people who never will. "
          "That span is analytically important: the behavioural differences inside the cohort are at least as large as the differences "
          "between cohort averages and older groups. Global income, gender, rural-urban location and care responsibilities shape "
          "screen access and screen meaning far more than birth year. Any statement of the form 'Gen-Z does X' should therefore be read "
          "as a statement about a heavily studied, mostly English-speaking, mostly younger-adult slice of the cohort."),
    ("p", "The construct 'screen time' is equally blunt. It aggregates messaging, video, gaming, learning, creating, shopping and "
          "doomscrolling into one number that behaves like a dose. Orben and Przybylski (2019) show that the choice of exposure "
          "measure, outcome measure and control variables changes the estimated association materially, and that the residual "
          "association is small. Przybylski and Weinstein (2017) make the related point that the shape of the relationship may be "
          "curvilinear: moderate use can sit in a range associated with no harm, while very high use and very low use can both sit "
          "at unfavourable points. If the relationship is curvilinear and activity-specific, a single daily-hour target is a poor "
          "instrument for policy or product design."),
    ("p", "The behavioural literature is also better at describing what people do than why. 'Digital detox' itself names at least six "
          "different practices: temporary abstinence from a platform, scheduled restrictions, device-free time, replacement activity, "
          "physical removal of the device, and place-based disconnection. These have different mechanisms and different expected "
          "durations. A report that evaluates them as one intervention will produce an average effect that describes none of them. "
          "This report therefore treats 'detox' as a family of designs and asks, for each, what evidence exists."),

    ("h1", "3. Behavioural drivers"),
    ("h2", "3.1 Social coordination fatigue"),
    ("p", "The first driver is relational rather than hedonic. Messaging is not only entertainment; it is infrastructure. Group chats, "
          "read receipts, work channels and family threads create an expectation of response that is social, not technical. "
          "Kushlev, Proulx and Dunn (2016) tested a deliberately simple intervention: participants who silenced phone notifications "
          "reported more in-person social interaction and more positive affect than participants who kept default settings. The "
          "design implication is that the cost of a notification is often the interruption of a conversation, not the message itself."),
    ("p", "This is consistent with the activity-displacement pattern in large survey data. Twenge and colleagues (2018), analysing "
          "506,820 US adolescents in grades 8 through 12 across two nationally representative surveys for 2010-2015, found that "
          "adolescents who spent more time on new media were more likely to report depressive symptoms or suicide-related outcomes, "
          "while those who spent more time on non-screen activities, including in-person interaction, were less likely. The same "
          "data show that the association is strongest for electronic-device use and weakest for some older media. That pattern is "
          "hard to reconcile with a simple 'screens are toxic' model and easier to reconcile with a displacement-and-arousal model: "
          "what is displaced or disrupted matters more than the aggregate minutes."),
    ("h2", "3.2 Algorithmic overload and the attention economy"),
    ("p", "The second driver is the structure of feed-based products. Infinite scroll, personalised ranking and autoplay are chosen "
          "because they increase engagement, and engagement is typically monetised through advertising or through time-based pricing "
          "models. For a user who wants to stop, the relevant design fact is not that the app is interesting but that the cost of "
          "leaving is low and the cost of continuing is zero at the margin: there is no natural stopping point. The HCI literature on "
          "notifications is consistent with this. Interruption is not merely a lost minute; it imposes a resumption cost, and "
          "notification-batching and silencing interventions are designed to trade a small delay in response for a large reduction in "
          "fragmentation."),
    ("p", "It is tempting to describe this as a dopamine problem. The popular framing is not well supported as a mechanistic claim: "
          "the evidence base for a simple reward-loop explanation of general phone use is much weaker than the media narrative "
          "suggests, and laboratory reward paradigms do not map cleanly onto a year of feed use. A more defensible description is "
          "architectural: products optimise for continuation, and continuation is selected for by whoever measures engagement. "
          "That is a design and business-model claim, and it is the claim the product market in Section 4 has to answer."),
    ("h2", "3.3 Academic and performance demands"),
    ("p", "The third driver is compulsory use. Students use learning platforms, group chats for coursework, calendar tools and "
          "submission systems; these are not optional leisure and cannot be detoxed in the way a social feed can. This asymmetry "
          "explains a pattern visible in product design: most consumer screen-time tools target discretionary use, while institutional "
          "and school interventions target device access during defined periods. A student who cuts two hours of video may still spend "
          "five hours on a laptop for study, so an individual 'screen-time' goal can be technically met while the underlying academic "
          "load is unchanged. For product designers this means segmentation by activity type, not just by device, and for researchers "
          "it means that self-reported leisure screen time is a poor proxy for total digital demand."),
    ("h2", "3.4 Sleep as the strongest-evidenced pathway"),
    ("p", "The most consistent empirical signal in the literature concerns sleep. Carter and colleagues (2016) pooled twenty studies "
          "with 125,198 children and adolescents (mean age 14.5 years) and found that access to or use of a portable screen-based "
          "device in the sleep environment was associated with inadequate sleep quantity (odds ratio 2.17, 95% CI 1.42-3.32), poor "
          "sleep quality (OR 1.46, 95% CI 1.14-1.88) and excessive daytime sleepiness (OR 2.72, 95% CI 1.32-5.61). Hale and Guan's "
          "(2015) systematic review reached the same qualitative conclusion for screen time and sleep duration across younger "
          "populations. These are associations from largely cross-sectional and longitudinal observational studies, with substantial "
          "heterogeneity (Carter et al. report I-squared of 90% for sleep quantity), so they cannot establish that a device causes "
          "lost sleep. They do establish that bedtime device use is a robust, repeatedly observed correlate, and the mechanisms are "
          "plausible and partly experimental: arousing content delays sleep onset, light exposure can suppress melatonin, and "
          "displacement pushes sleep later."),
    ("p", "For a consumer trying to reduce screen time, this is the most actionable finding in the report. The sleep window is a "
          "bounded, high-salience target, it is measurable by the user, and the outcome is immediate and observable. That is why "
          "sleep-focused features in wellbeing products tend to outperform generic 'screen time' dashboards as behaviour-change "
          "tools, whatever the total-hours story."),
    ("h2", "3.5 Meaning, identity and the moral economy of attention"),
    ("p", "A fourth driver is cultural. Haidt's (2024) argument that childhood was restructured by smartphone-based social life has "
          "reached a mass audience and has reshaped how parents, teachers and young people talk about phones. The argument is "
          "influential and partly supported by the correlational literature, but it is also a narrative with a strong thesis and a "
          "long temporal claim, and it is not a substitute for the experimental evidence reviewed in Section 5. The commercial "
          "upshot is real regardless: a moral framing of attention makes restriction feel legitimate and makes wellbeing products "
          "feel like self-care rather than productivity tools. That framing drives adoption, and it also raises expectations that "
          "the evidence does not fully meet."),

    ("h1", "4. The digital-wellbeing product market"),
    ("p", "The market has four distinguishable design families, and they are often marketed as one category. Family one measures: "
          "platform dashboards and third-party time trackers. Family two restricts: OS-level app limits, scheduled downtime and "
          "third-party blockers. Family three adds friction or meaning: a pause before an app opens, a gamified focus session, or a "
          "physical device that simply cannot run the apps. Family four substitutes context: a lightweight handset, a residential "
          "retreat, or a shared device-free period. Retention and satisfaction are not equally available across these families, and "
          "that asymmetry is itself a finding."),
    ("p", "Platform-native tools have a structural advantage: they are pre-installed, free, and know the device. Apple's Screen Time "
          "provides app limits, Downtime, communication limits and Focus modes, with Screen Time data available across a family's "
          "devices; Android's Digital Wellbeing provides app timers, bedtime mode and focus modes, with parental controls through "
          "Family Link. Both are sufficient for the common case, which is a self-imposed limit on a known set of apps. Their "
          "limitation is equally clear: a user who wants to bypass a limit can often do so by reinstalling an app, changing a "
          "setting, or simply using the device in a way the limit does not cover. Third-party products compete precisely on that "
          "gap, using stricter enforcement, added friction, or social and gamified accountability."),
    ("p", "Two design choices deserve separate comment. First, friction rather than prohibition. Products that insert a delay or a "
          "confirmation step before a habitual app opens assume that a meaningful share of use is automatic rather than chosen; "
          "if that share is large, small friction produces large reductions in time spent with small reductions in satisfaction. "
          "Second, the compliance paradox: a restriction tool that works reduces the very usage its publisher may monetise through "
          "attention-based advertising, so freemium and subscription models pull in different directions. Products that also "
          "sell coaching, community or hardware can resolve the tension, but that changes the category."),
    ("p", "On the market-size question, no single defensible global figure is available. Published estimates diverge sharply with "
          "scope, whether hardware and retreats are included, and whether adjacent wellbeing categories are counted. Treating any "
          "single market-size number as a fact would be false precision. What can be said with confidence is structural: the market "
          "is bifurcating between free OS utilities that set a baseline and paid products that add enforcement, coaching, or a "
          "different device form factor."),
    ("table", {
        "caption": "Table 1. Comparison of digital-wellbeing product families by design, target user and evidence availability",
        "header": ["Product or family", "Platform and design philosophy", "Core mechanics", "Target demographic as positioned", "Retention or satisfaction evidence available"],
        "widths": [26, 34, 34, 30, 34],
        "rows": [
            ["iOS Screen Time (Apple)", "iOS/iPadOS/macOS; integrated, opt-in, system-level. Visibility and self-set limits.",
             "App limits, Downtime, communication limits, Focus modes, weekly reports, family sharing.",
             "General consumers and households; a settings feature, not a brand.",
             "Retention and satisfaction data not publicly reported."],
            ["Android Digital Wellbeing (Google)", "Android/Wear OS; integrated, opt-in. Awareness, timers and wind-down.",
             "App timers, bedtime mode, focus mode, daily dashboard, Family Link controls.",
             "General Android users, families, younger users; a built-in utility.",
             "No public retention reporting."],
            ["Forest (SEEPAW)", "iOS/Android; third-party, gamified. Focus as a game with a growing tree.",
             "Timed sessions, tree dies if the phone is used, coins and planting, friend sessions.",
             "Students and casual users drawn to gamification; study and focus sessions.",
             "App-store ratings only; not retention data, with no public cohort or churn data."],
            ["Opal (Opal Labs)", "iOS/Android; third-party, strict. Blocking with friction and accountability.",
             "App/site blocking, scheduled sessions, strict mode, local VPN filtering, insights, accountability partners.",
             "Heavy social-media and short-video users seeking enforceable limits; adults and teens.",
             "Vendor claims only; no independent retention or outcome study identified."],
            ["one sec (one sec)", "iOS/Android; third-party, friction. A pause before habitual opening.",
             "Pre-open delay, micro-interventions, habit-aware triggers, journaling, app-specific rules.",
             "Users with compulsive-feeling checking habits; aimed at automatic use, not total use.",
             "Not publicly identified; would need a controlled trial."],
            ["Freedom (Freedom)", "Cross-platform (macOS, Windows, iOS, Android, Chrome). Block everywhere, on a schedule.",
             "Session blocklists, recurring blocks, locked mode, cross-device sync.",
             "Distracted professionals, students and families; deep work and multi-device compliance.",
             "Vendor case studies only; no independent retention or outcome data."],
            ["Light Phone (Light Phone, Inc.)", "Hardware minimalist handset; category substitution. Remove capabilities, not apps.",
             "Calls, texts, maps, camera and limited tools; no social feed or app store.",
             "Digital-minimalist consumers and those seeking a long-form break; often a secondary device.",
             "No public retention data; unpublished and hard to observe across hardware cycles."],
            ["Place-based retreats and programmes", "Off-platform services. Environmental change and social accountability.",
             "Multi-day device-free stays, structured schedules, facilitation, group norms.",
             "Burned-out professionals and parents wanting a bounded, high-support break; positioned as retreat, not product.",
             "Operator-reported satisfaction and anecdote only; no independent published evaluation."],
        ],
    }),
    ("p", "Read across Table 1, three patterns stand out. Platform tools are cheapest and widest but softest on enforcement. Third-party "
          "tools buy strictness or friction at the cost of installation, permissions and trust. Hardware and retreats change the "
          "environment rather than the interface, which is often more effective but far less scalable. The absence of public "
          "retention data is not a neutral gap: without cohort data, buyers cannot distinguish a product that changes habits from "
          "one that generates usage of the product itself."),

    ("h1", "5. What the evidence says about outcomes"),
    ("h2", "5.1 The correlational literature and its limits"),
    ("p", "Twenge and colleagues (2018) is the most cited large-sample study and the most contested. Using 506,820 adolescents, it "
          "reports that those using electronic devices three or more hours daily were 34% more likely to report at least one "
          "suicide-related outcome than those using them two hours or less, and that daily social-media users were 13% more likely "
          "to report high depressive symptoms. These are relative risks from cross-sectional survey data with a very large sample, "
          "which makes small differences statistically clear and practically small. Ophir, Lipshits-Braziler and Rosenberg (2020) "
          "comment that the underlying correlations between screen activities and depressive symptoms are around r = .05 or lower, "
          "with near-zero values for some activities, and that social-media use was not associated with depressive symptoms among "
          "boys. Their critique is not that the association is zero; it is that a correlation of that size, in cross-sectional data "
          "with shared causes, cannot support a causal claim about screens."),
    ("p", "Orben and Przybylski (2019) address the same problem with a different method. Using specification curve analysis across "
          "three large datasets totalling 355,358 adolescents in the US and the UK, surveyed between 2007 and 2016, they found a "
          "negative but very small association, explaining at most 0.4% of the variation in wellbeing. Their conclusion was that the "
          "effects are too small to warrant policy change on their own. That conclusion is contested by researchers who argue that "
          "small average effects can still matter at scale or for vulnerable subgroups, and the disagreement is legitimate. But the "
          "methodological point is not: the headline 'screens harm teenagers' claim is not what these datasets show when the "
          "analysis space is specified honestly."),
    ("h2", "5.2 Experimental evidence: what abstinence does"),
    ("p", "The strongest causal evidence comes from a randomized deactivation experiment. Allcott, Braghieri, Eichmeyer and Gentzkow "
          "(2020) recruited 2,743 US Facebook users before the 2018 midterm election, randomly assigned them to deactivate for four "
          "weeks, and verified compliance. Deactivation reduced online activity and increased offline activities such as watching "
          "television alone and socialising with family and friends; it reduced both factual news knowledge and political "
          "polarisation; it improved subjective wellbeing; and it produced a large, persistent reduction in post-experiment Facebook "
          "use. The wellbeing effect was small but significant: the overall subjective-wellbeing index improved by 0.09 standard "
          "deviations, with life satisfaction at 0.12, anxiety at 0.10, depression at 0.09 and happiness at 0.08. About 80% of the "
          "treatment group said deactivation had been good for them."),
    ("p", "Four features of this result must travel with the number. It is one platform, one population, one four-week window, and "
          "a self-selected sample of people willing to deactivate. The outcome measures are self-reported. The effect on wellbeing "
          "is smaller than the effect on demand: post-experiment valuations of Facebook fell, but remained substantial, which is "
          "the authors' own evidence that traditional usage metrics overstate consumer surplus. And the study cannot tell us which "
          "component of Facebook use drove the change, because the intervention removed the whole product. A four-week abstinence "
          "result is not a dose-response curve for 'screen time', and it should not be extrapolated to a two-week app limit."),
    ("h2", "5.3 Sleep, dose and duration"),
    ("p", "The sleep literature is where the evidence is most consistent and where the mechanism is most plausible. Carter et al. "
          "(2016) report odds ratios above one for all three outcomes, but the heterogeneity statistics are high (I-squared of 90%, "
          "76% and 50%), indicating that the pooled estimate conceals considerable variation across studies, populations and "
          "measurement approaches. Duration of exposure in most included studies is not well characterised, and bedtime use is "
          "usually self-reported. The appropriate inference is directional and practical: keeping a screen out of the sleep window is "
          "a low-cost, low-risk change with a plausible and repeatedly observed association with better sleep. It is not evidence "
          "that eliminating screens improves clinical wellbeing."),
    ("h2", "5.4 What the evidence matrix can and cannot support"),
    ("p", "The distinction that matters for a reader is between design, association and manipulation. Correlational studies describe "
          "co-occurrence and cannot rule out reverse causation (distressed adolescents may use screens more) or confounding "
          "(parenting, sleep, socioeconomic stress, pre-existing mental health). Experiments with random assignment can support a "
          "causal claim for the specific manipulation, population and period studied. Expert guidance, such as WHO (2019) "
          "recommendations on screen time for young children and AAP (2016) media guidance for young children, is consensus based "
          "on the totality of evidence and is appropriate for policy, but it is not itself an experimental estimate."),
    ("table", {
        "caption": "Table 2. Evidence-summary matrix: study characteristics, claimed outcomes and causal status",
        "header": ["Study and design", "Sample and period", "Exposure and duration", "Outcome measured", "Claimed result", "Causal status"],
        "widths": [26, 24, 26, 26, 34, 26],
        "rows": [
            ["Twenge et al. (2018), cross-sectional and trend analysis of two national surveys",
             "506,820 US adolescents, grades 8-12; 2010-2015",
             "Self-reported new-media and non-screen activity; daily hours; not manipulated",
             "Depressive symptoms, suicide-related outcomes, suicide rates",
             "More new-media use linked to higher likelihood of symptoms; 34% higher likelihood of at least one suicide-related outcome at 3+ hours versus 2 or fewer; daily social media 13% more likely to report high depressive symptoms",
             "Correlational with trend context; reverse causation and confounding plausible."],
            ["Ophir et al. (2020), critical commentary on the same dataset",
             "506,820 US adolescents; re-analysis",
             "Same self-report measures",
             "Correlations between screen activities and depressive symptoms",
             "Correlations around r = .05 or lower for several activities, near zero for others; social media not linked to symptoms among boys",
             "Methodological critique; no new causal estimate."],
            ["Orben & Przybylski (2019), specification curve analysis",
             "355,358 adolescents, US and UK, 2007-2016",
             "Multiple digital-use measures; not manipulated",
             "Psychological well-being",
             "Negative but very small association, at most 0.4% of variation; authors argue too small to warrant policy change alone",
             "Correlational, pre-specified analysis space; not causal."],
            ["Przybylski & Weinstein (2017), preregistered cross-sectional analysis",
             "120,115 English adolescents",
             "Self-reported screen use; weekday and weekend patterns",
             "Mental well-being",
             "Quadratic relations fit better; moderate use not intrinsically harmful and possibly advantageous; inflection points vary by day type and activity",
             "Correlational and preregistered; supports moderation, not causal dose-response."],
            ["Allcott et al. (2020), randomized field experiment",
             "2,743 US Facebook users; four weeks before the 2018 midterms, with follow-up",
             "Verified deactivation for four weeks versus continued use",
             "Subjective well-being (life satisfaction, happiness, depression, anxiety), news knowledge, polarisation, offline activity, post-experiment use",
             "Well-being index +0.09 SD; life satisfaction +0.12, anxiety +0.10, depression +0.09, happiness +0.08; reduced news knowledge and polarisation; persistent fall in use",
             "Experimental for that four-week manipulation and population; not generalisable to all screen use."],
            ["Carter et al. (2016), systematic review and meta-analysis",
             "20 studies, 125,198 children and adolescents, mean age 14.5",
             "Bedtime access to or use of portable devices; mostly observational",
             "Sleep quantity, sleep quality, daytime sleepiness",
             "Inadequate sleep OR 2.17 (1.42-3.32); poor quality OR 1.46 (1.14-1.88); daytime sleepiness OR 2.72 (1.32-5.61); high heterogeneity (I-squared 90%, 76%, 50%)",
             "Meta-analysis of observational associations; correlation, not causation."],
            ["WHO (2019) and AAP (2016) guidance documents",
             "Policy documents synthesising existing evidence",
             "Not applicable; normative recommendations",
             "Sedentary screen time, sleep and physical activity in early childhood",
             "Recommendations to limit or avoid sedentary screen time for very young children and protect sleep",
             "Expert consensus; appropriate for policy, not an experimental effect size."],
        ],
    }),
    ("p", "The matrix supports a narrow, defensible summary: there is reliable evidence that certain screen practices, especially "
          "bedtime use and interruption-heavy use, co-occur with worse sleep and weaker in-person interaction; there is one good "
          "randomized experiment showing a small short-term wellbeing benefit from deactivating one platform; and there is not "
          "adequate evidence that a general reduction in daily screen hours, sustained over months, produces large wellbeing gains "
          "in the general population. Claims in either direction beyond that point are exceeding the data."),

    ("h1", "6. Market signals, retention and the evidence gap"),
    ("p", "A product category's commercial health and its behavioural effect are different questions, and the second is much harder "
          "to observe. Digital-wellbeing apps live in a retention paradox: the better they work, the less time the user spends in "
          "the app, which reduces the natural surface for engagement-based revenue. Subscriptions can survive that tension if the "
          "value is enforcement, coaching or accountability rather than feeds, but only if users are willing to pay for a product "
          "that is designed to be used less. The strongest commercial signal is not a churn rate; it is the fact that platform "
          "vendors have absorbed the measurement and basic-restriction functions into the operating system at zero marginal cost. "
          "That moves paid differentiation toward enforcement strength, cross-device compliance, hardware, or human support."),
    ("p", "What is actually observable is thin. App-store ratings and reviews are self-selected and confounded by price and timing. "
          "Vendor case studies describe customers, not cohorts. Third-party analytics firms report app usage, not wellbeing outcomes, "
          "and their estimates are methodologically opaque. No public dataset links a specific wellbeing-product subscription to "
          "measured sleep or wellbeing outcomes at population scale. This report therefore marks retention and satisfaction cells "
          "in Table 1 as unavailable rather than estimating them. An estimate would look precise and would be worthless."),
    ("p", "For buyers, the practical implication is to run a short, pre-specified pilot on a defined population: state the target "
          "behaviour (for example, device out of the bedroom for seven nights), measure the outcome objectively where possible "
          "(device logs, sleep duration if a wearable is used), and set a decision rule in advance. For researchers, the gap is "
          "not a lack of interest but a lack of funded, preregistered, sufficiently long trials with objective outcomes and active "
          "control conditions. A credible evidence hierarchy would place a twelve-week randomized trial with objective sleep and "
          "wellbeing measures and an active control above any number of cross-sectional surveys, however large."),

    ("h1", "7. Implications"),
    ("h2", "7.1 For product design"),
    ("p", "Design for the sleep window and for automatic behaviour first, because those are the highest-salience, most measurable "
          "targets and the best-evidenced ones. Prefer friction over prohibition where the goal is a reduction in habitual use; "
          "prefer defaults over dashboards, because a dashboard measures and a default changes. Be explicit about what the product "
          "can and cannot prove: an app that reports a lower daily total is not evidence of improved wellbeing, and marketing that "
          "implies otherwise repeats the causal error the literature warns about. Measure sleep, mood and satisfaction, not only "
          "minutes, and report the outcome you actually randomised."),
    ("h2", "7.2 For parents, educators and policymakers"),
    ("p", "Guidance should distinguish device access from content, context and timing. The WHO (2019) and AAP (2016) recommendations "
          "for very young children are reasonably clear because the developmental case for limiting sedentary screen time and "
          "protecting sleep is strongest early. For adolescents, the evidence supports protecting sleep, protecting in-person "
          "interaction and addressing specific coercive design features more strongly than it supports a universal hourly cap. "
          "Orben and Przybylski's (2019) caution against policy change based on effects explaining at most 0.4% of variation does "
          "not mean no action; it means action should target mechanisms with stronger evidence, such as bedtime device use and "
          "notification design, rather than a single screen-time number."),


    ("h1", "7. Limitations"),
    ("p", "This is a desk-based synthesis, not a systematic review: no search protocol, risk-of-bias scoring or meta-analysis was "
          "performed, and source selection is purposive. Most studies rely on self-reported screen time and self-reported wellbeing, "
          "both of which are susceptible to recall error and shared-method bias. Samples skew toward adolescents in the US and UK, "
          "so global claims are weaker than they appear. The experimental literature is dominated by one platform and short "
          "interventions. Vendor information is not independently audited, and retention and satisfaction data are largely "
          "unavailable. Product descriptions reflect public documentation at the time of writing and may change. Finally, "
          "wellbeing is multidimensional; a study that measures a single index may miss the outcome a given intervention actually "
          "targets. These limitations cut in both directions: they caution against strong causal claims, but they also mean that "
          "absence of evidence is not evidence that detox does nothing."),

    ("h1", "Source register"),
    ("small", "Sources are listed in order of first citation. All are publicly available. Vendor descriptions are vendor claims, "
              "not independent evaluations."),
    ("small", "[1] Orben, A., & Przybylski, A. K. (2019). The association between adolescent well-being and digital technology "
              "use. Nature Human Behaviour, 3(2), 173-182."),
    ("small", "[2] Przybylski, A. K., & Weinstein, N. (2017). A large-scale test of the Goldilocks hypothesis: Quantifying the "
              "relations between digital-screen use and the mental well-being of adolescents. Psychological Science, 28(2), 204-215."),
    ("small", "[3] Twenge, J. M., Joiner, T. E., Rogers, M. L., & Martin, G. N. (2018). Increases in depressive symptoms, "
              "suicide-related outcomes, and suicide rates among US adolescents after 2010 and links to increased new media screen "
              "time. Clinical Psychological Science, 6(1), 3-17."),
    ("small", "[4] Ophir, Y., Lipshits-Braziler, Y., & Rosenberg, H. (2020). New-media screen time is not (necessarily) linked to "
              "depression: Comments on Twenge, Joiner, Rogers, and Martin (2018). Clinical Psychological Science."),
    ("small", "[5] Allcott, H., Braghieri, L., Eichmeyer, S., & Gentzkow, M. (2020). The welfare effects of social media. "
              "American Economic Review, 110(3), 629-676."),
    ("small", "[6] Carter, B., Rees, P., Hale, L., Bhattacharjee, D., & Paradkar, M. S. (2016). Association between portable "
              "screen-based media device access or use and sleep outcomes: A systematic review and meta-analysis. JAMA Pediatrics, "
              "170(12), 1202-1208."),
    ("small", "[7] Hale, L., & Guan, S. (2015). Screen time and sleep among school-aged children and adolescents: A systematic "
              "literature review. Sleep Medicine Reviews, 21, 50-58."),
    ("small", "[8] Kushlev, K., Proulx, J., & Dunn, E. W. (2016). Silence your phones: Adjusting alarms and notifications increases "
              "in-person social engagement, interaction quality, and positive social affect. Journal of Experimental Social Psychology, 65, 1-11."),
    ("small", "[9] World Health Organization (2019). Guidelines on physical activity, sedentary behaviour and sleep for children "
              "under 5 years of age. Geneva: WHO."),
    ("small", "[10] American Academy of Pediatrics (2016). Media and young minds. Pediatrics, 138(5), e20162591."),
    ("small", "[11] Pew Research Center (2024). Teens, social media and technology. Washington, DC: Pew Research Center."),
    ("small", "[12] DataReportal (2024). Digital 2024: Global overview report. DataReportal, Lisbon."),
    ("small", "[13] Apple Inc. (n.d.). Use Screen Time on your iPhone, iPad, and iPod touch. Apple Support documentation."),
    ("small", "[14] Google (n.d.). Digital Wellbeing. Google product documentation."),
    ("small", "[15] SEEPAW (n.d.). Forest: Stay focused, be present. App store listing and product documentation."),
    ("small", "[16] Opal Labs (n.d.). Opal: screen time and app blocking. Product documentation and store listing."),
    ("small", "[17] Haidt, J. (2024). The Anxious Generation: How the great rewiring of childhood is causing an epidemic of "
              "anxiety and depression. New York: Penguin Press."),
]
