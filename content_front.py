# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak, NextPageTemplate, Spacer
from reportlab.platypus.tableofcontents import TableOfContents


def title_page():
    s = []
    s.append(Spacer(1, 42 * mm))
    s.append(P("BOUNTIX RESEARCH SERIES", S("kicker", fontName="Helvetica-Bold", fontSize=9,
             leading=12, alignment=TA_CENTER, textColor=TEAL, spaceAfter=14)))
    s.append(Rule(120 * mm, color=TEAL, thickness=1.4, space=8))
    s.append(Spacer(1, 8 * mm))
    s.append(P("Remote-Work Adoption Patterns and<br/>Productivity Outcomes Among<br/>Knowledge-Worker Companies<br/>Worldwide Post-Pandemic", title_style))
    s.append(Spacer(1, 6 * mm))
    s.append(P("A synthesis of peer-reviewed evidence, official statistical series and "
               "industry survey data published 2020-2026", subtitle))
    s.append(Spacer(1, 5 * mm))
    s.append(P("Research report, 25 pages", S("meta", fontSize=9.5, leading=13,
             alignment=TA_CENTER, textColor=GREY, spaceAfter=2)))
    s.append(Spacer(1, 28 * mm))
    s.append(Rule(120 * mm, color=RULE, thickness=0.7, space=6))
    s.append(Spacer(1, 6 * mm))
    s.append(P("Prepared for: Bountix Admin Publisher", S("meta2", fontSize=9, leading=13,
             alignment=TA_CENTER, textColor=colors.HexColor("#333333"), spaceAfter=1)))
    s.append(P("Order reference: cmx8867gj047fkc2p7xcoei2r", S("meta3", fontSize=9, leading=13,
             alignment=TA_CENTER, textColor=GREY, spaceAfter=1)))
    s.append(P("Compiled: 4 December 2026", S("meta4", fontSize=9, leading=13,
             alignment=TA_CENTER, textColor=GREY, spaceAfter=1)))
    s.append(Spacer(1, 18 * mm))
    s.append(P("This report synthesises published evidence only. Every figure is attributed to a "
               "named source and year in the text or in a table source line. Estimates are labelled "
               "as estimates. No primary survey data were collected by the author, and no proprietary "
               "dataset was accessed. The review deliberately excludes China-based case studies and "
               "operators as primary evidence, consistent with the order scope.",
               S("disc", fontSize=8, leading=11.2, alignment=TA_CENTER, textColor=GREY, spaceAfter=0)))
    s.append(NextPageTemplate("body"))
    s.append(PageBreak())
    return s


def toc_page():
    s = []
    s.append(P("Contents", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.2, space=4))
    s.append(Spacer(1, 4 * mm))
    toc = TableOfContents()
    toc.levelStyles = [
        S("t1", fontName="Helvetica-Bold", fontSize=9.8, leading=15, textColor=NAVY, spaceBefore=5),
        S("t2", fontSize=8.9, leading=12.5, leftIndent=14, textColor=colors.HexColor("#222222")),
    ]
    s.append(toc)
    s.append(Spacer(1, 10 * mm))
    s.append(P("Tables and figures", h2))
    s.append(P("Eight original tables and three original figures are included. Tables 1-8 are "
               "summarisations of published data and are accompanied by source lines identifying the "
               "underlying study, agency or survey. Figures 1-3 are drawn by the author from the same "
               "published values and are original visualisations; they add no data beyond those values.",
               small))
    s.append(Spacer(1, 6 * mm))
    s.append(P("How to read this report", h2))
    s.append(P("Section 3 documents adoption intensity by region. Section 4 separates the four "
               "distinct outcomes that are routinely conflated in public debate: individual output "
               "per hour, firm-level productivity, innovation quality, and long-run human capital. "
               "Section 5 presents the required findings matrix, which classifies each region-by-model "
               "cell as increased, unchanged, decreased or conditional, and states the confidence level "
               "behind each classification. Section 9 sets out the methodological limits that constrain "
               "any causal reading of the evidence, including the contradiction between short-run "
               "output measures and long-run learning effects.", body))
    s.append(PageBreak())
    return s


def executive_summary():
    s = []
    s.append(P("Executive summary", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.2, space=4))
    s.append(Spacer(1, 2 * mm))

    txt = [
        "Remote and hybrid work stopped being an emergency measure in 2021 and became a structural "
        "feature of knowledge-intensive employment. This report synthesises evidence published between "
        "2020 and 2026 to answer three questions: how widely and in what form organizations work "
        "remotely; what measurable productivity consequences attach to fully remote, hybrid and "
        "co-located arrangements; and what those consequences imply for satisfaction, cost and "
        "management practice. The evidence base covers North America, Europe, Oceania and Southeast "
        "Asia, with attention to firms of 50 to 2,000 employees.",

        "<b>Adoption is uneven but converging.</b> In the United States, 13.8 percent of workers usually "
        "worked from home in 2023, roughly double the 2019 rate, and 54 percent of workers in "
        "remote-capable jobs were hybrid and 25 percent exclusively remote as of 2026 (U.S. Census "
        "Bureau 2025; Gallup 2026). In the European Union, 22.7 percent of employed persons worked "
        "from home at least sometimes in 2024, from 9.7 percent in Italy to 52.6 percent in the "
        "Netherlands (Eurostat 2024). Australia has been flat at 36.2 percent since 2023 (Australian "
        "Bureau of Statistics 2025), while Singapore offered scheduled teleworking in 38.4 percent of "
        "establishments in 2024 against 6.9 percent in 2019 (Ministry of Manpower 2024). Canada fell "
        "to 17.4 percent in May 2025 (Statistics Canada 2025); Great Britain ran at 39 percent at "
        "least sometimes, comprising 26 percent hybrid and 13 percent fully remote (Office for "
        "National Statistics 2025); and New Zealand recorded 33.2 percent in the September 2024 "
        "quarter, of whom 240,000 were fully remote and 651,800 hybrid (Statistics New Zealand 2024).",

        "<b>The productivity literature is small in its effects, not absent.</b> Gibbs, Mengel and "
        "Siemroth (2023) estimate an 8 to 19 percent decline in output per hour when skilled staff at "
        "an Indian IT services firm moved to full remote work, with hours up, including an 18 percent "
        "increase outside normal business hours. Choudhury, Foroughi and Larson find a 4.4 percent "
        "output increase at the US Patent and Trademark Office when examiners gained geographic and "
        "schedule flexibility, with no increase in rework. Yang et al. (2022), using metadata on "
        "61,182 Microsoft employees, document a fall of about 25 percent in cross-group collaboration "
        "and a 5 percent reduction in meetings and call hours. Emanuel, Harrington and Pallais (2026) "
        "find that sitting near teammates raised coding feedback by 18.3 percent, concentrated among "
        "less-tenured engineers.",

        "<b>Hybrid is the modal arrangement and the most defensible default.</b> Meta-analytic work "
        "finds small beneficial average effects of remote work on satisfaction, commitment and "
        "supervisor-rated performance (Gajendran et al. 2024), and a meta-analysis of 3,574 estimates "
        "from 82 studies finds a small but significant positive post-pandemic effect on productivity "
        "that the authors caution is economically modest (Mang and Anwar 2026). The contrast with the "
        "negative firm-level estimates is not a contradiction: different outcome variables. Output per "
        "hour can fall while retention, effort and cost per unit of output improve.",

        "<b>Satisfaction does not track productivity.</b> Globally, 23 percent of employees were "
        "engaged in 2024, but exclusively remote workers were the most engaged at 31 percent, against "
        "23 percent for hybrid and 19 percent for on-site non-remote-capable workers; the same survey "
        "finds fully remote workers least likely to be thriving, at 36 percent against 42 percent "
        "(Gallup 2025). Burnout is not systematically higher when remote: in a 2025 McKinsey survey "
        "of 8,426 employees and 3,531 executives, 36 percent of remote, 35 percent of in-person and "
        "28 percent of hybrid employees reported burnout (De Smet et al. 2025).",

        "<b>Costs are real but concentrated in space, and savings depend on utilization.</b> Colliers "
        "(2023) put European office occupancy at EUR 9,529 per full-time equivalent per year in 2023, "
        "but occupancy below 40 percent in many buildings raises the effective cost per resident FTE "
        "to EUR 23,823 and implies that better utilization could reduce costs by up to 28 percent. "
        "Savings come from right-sizing space and consolidating services, not from the existence of a "
        "remote policy alone.",

        "<b>Small and mid-market firms face a different constraint set.</b> A July 2025 survey of 801 "
        "UK firms found that 65 percent of firms that had discontinued remote work reported negative "
        "productivity effects, against 39 percent that reduced it, 23 percent that increased it and "
        "18 percent that maintained it (Crescenzi 2025). Early adopters were more likely to report "
        "gains, and firms investing in training or formal remote-management practices were more than "
        "twice as likely to report positive effects. The binding constraint in smaller firms is "
        "managerial capability and connectivity, not the technology of remote work.",

        "<b>The central contradiction is temporal.</b> Short-run output measures capture individual "
        "throughput and often penalise remote work; long-run measures capture onboarding, mentoring "
        "and weak-tie knowledge transfer, and usually reward proximity, especially for juniors "
        "(Emanuel, Harrington and Pallais 2026; Yang et al. 2022). A report that stops at the first "
        "measurement concludes that remote work costs output; one that includes the second concludes "
        "that it defers and redistributes it.",

        "<b>Recommendation in brief.</b> Firms should adopt hybrid as the default for roles that can "
        "be separated, anchor it in role-critical collaboration rather than a fixed day count, invest "
        "in the managerial practices the evidence identifies as the real lever, and measure at two "
        "horizons: quarterly per-hour productivity for throughput and annual onboarding and weak-tie "
        "indicators for capability. Fixed return-to-office mandates are the least efficient available "
        "instrument, because they change location without changing the practices that determine "
        "outcomes.",
    ]
    for t in txt:
        s.append(P(t, body))
    s.append(PageBreak())
    return s


def section1():
    s = []
    s.append(P("1. Introduction", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("1.1 The question", h2))
    s.append(P("Before 2020, working from home was a marginal arrangement concentrated among "
               "knowledge workers in a small number of high-income countries. The pandemic made it "
               "the default operating model for large parts of the knowledge economy for a period of "
               "several months, and then the question became one of design: which forms of remote and "
               "hybrid work should organizations keep, for which roles, and with what measurable "
               "consequences for output, satisfaction and cost. The question matters commercially "
               "because the answer determines where real estate is consumed, how pay is set, how "
               "talent is recruited and how much coordination cost is embedded in every workday."))
    s.append(P("The public debate is unusually polarised. Executives who cite facility consolidation "
               "and real estate release argue that remote work damages collaboration and retention. "
               "Employee-facing surveys and remote-first employers argue the opposite, that remote "
               "work is a non-negotiable benefit and a productivity multiplier. Both positions rely "
               "on a defensible reading of a much more conditional evidence base. The purpose of this "
               "report is to separate the conditional findings from the categorical claims and to "
               "state, for each regional and model combination, how strong the supporting evidence is."))

    s.append(P("1.2 Scope and definitions", h2))
    s.append(P("The scope covers knowledge-worker companies with salaried professional, technical, "
               "administrative and managerial roles, across North America, Europe, Oceania and "
               "Southeast Asia. It covers documented arrangements in three forms: fully remote, in "
               "which all work is performed outside a fixed employer premises; hybrid, in which "
               "employees split time between home and employer premises; and co-located or on-site "
               "work, in which employees are expected to be at a shared location. Where a source "
               "reports only a binary work-from-home category, the report treats it as a hybrid-capable "
               "category and says so, because a binary cannot distinguish a three-day hybrid from a "
               "fully remote arrangement."))
    s.append(P("The temporal scope is the period from 2020 to 2026, with pre-2020 baselines where "
               "available. The 2020-2021 period is treated as a distinct regime: it reflects "
               "crisis-implemented arrangements, often without the managerial and technological "
               "preparation that later arrangements assume. Several of the strongest productivity "
               "estimates come from that regime, and the report marks this explicitly rather than "
               "pooling the years."))
    s.append(P("The report does not attempt a systematic review with a pre-registered protocol. It is "
               "a structured synthesis: sources were identified through targeted searches of academic "
               "indexes, statistical agency releases and major industry reports, then screened for "
               "relevance, methodological quality and non-duplication of data. Section 2 documents "
               "this process and its limits. The report is not a substitute for an internal "
               "organization-specific evaluation, because no organization-specific data were used."))

    s.append(P("1.3 Research questions", h2))
    s.extend(B([
        "<b>RQ1.</b> What share of employment is organized remotely or hybrid in the four target "
        "regions, how has that changed since 2019, and how does the form of arrangement differ "
        "between regions?",
        "<b>RQ2.</b> What do the strongest available designs report about productivity, innovation "
        "and retention under fully remote, hybrid and co-located work, and how much do the answers "
        "depend on the outcome measured and the time horizon?",
        "<b>RQ3.</b> What do employee-level engagement, wellbeing and satisfaction data show, and "
        "do those outcomes align with the productivity findings?",
        "<b>RQ4.</b> What are the principal operational cost channels, and under what utilization "
        "conditions do space savings materialize?",
        "<b>RQ5.</b> What do small and mid-market firms in the 50 to 2,000 employee band report, "
        "and how do their constraints differ from those of large firms?",
        "<b>RQ6.</b> What are the methodological limitations and contradictions in the literature, "
        "and what design features would resolve them?",
    ]))

    s.append(P("1.4 How the evidence is organised", h2))
    s.append(P("Section 2 sets out the method. Section 3 reports adoption. Section 4 is the core "
               "evidence chapter, separating output per hour, firm productivity, innovation and "
               "human capital. Section 5 contains the findings matrix required by the order. Section 6 "
               "covers satisfaction and engagement. Section 7 covers cost. Section 8 addresses small "
               "and mid-market firms. Section 9 is dedicated to limitations and contradictions. "
               "Section 10 synthesises, Section 11 gives conclusions and recommendations, and "
               "The bibliography contains 45 sources."))
    s.append(PageBreak())
    return s