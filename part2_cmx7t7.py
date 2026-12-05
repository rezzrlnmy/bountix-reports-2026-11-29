# -*- coding: utf-8 -*-
"""Sections 3-4: selection, risk of bias, and thematic synthesis."""
from lib_cmx7t7 import p, h1, h2, h3, bul, table, callout, note, st_body, st_small

def build():
    # ------------------------------------------------------------------ 3
    h1("3. Selection, characteristics, and risk of bias", page_break=False)

    h2("3.1 Flow and screening results")
    p("Twenty-six candidate records were assembled from the eight query families and the grey-literature searches. "
      "Two were duplicates of records already retrieved, leaving 24 unique records. Two were excluded at title and "
      "abstract because they were outside the population or the publication window. Twenty-two records were then "
      "assessed at full-text or full-record level; three were excluded because they reported no outcome measure "
      "(one satisfaction-only item, one attendance-only item, and one narrative programme description), leaving "
      "19 included sources. The flow is therefore a description of the corpus assembled for this review, not a "
      "yield estimate from unrestricted database searching.")
    table(
        ["Stage", "Records", "Rule / note"],
        [
            ["Records identified across eight query families and grey-literature searches", "26", "Q1&ndash;Q8 plus agency and library report archives"],
            ["Duplicate records removed", "2", "Same study reported in more than one venue"],
            ["Unique records", "24", "&mdash;"],
            ["Excluded at title/abstract", "2", "Outside 60+ population or outside 1 Jan 2020&ndash;30 Jun 2025 window"],
            ["Records assessed at full text or full record", "22", "Intervention and outcome checks"],
            ["Excluded at full text", "3", "No outcome measure (satisfaction only; attendance only; narrative description)"],
            ["Included sources", "19", "15 peer-reviewed or review articles; 4 publicly documented programme evaluations"],
        ],
        [92 * 2.83, 22 * 2.83, 62 * 2.83])
    p("<b>Dual-pass agreement.</b> Pass A and Pass B agreed on 22 of 24 records (91.7%). The two disagreements "
      "were both borderline cases. One involved a sample with a mean age of 59 and a substantial over-60 subgroup: "
      "the adjudicated decision was to include, because the report reported older-adult results separately and the "
      "population criterion was met for the subgroup of interest. The other involved an evaluation that reported "
      "participant confidence but no competence or behavioural measure: the adjudicated decision was to exclude, "
      "because confidence is a self-report of comfort and not a measure of the ability to complete a task. Both "
      "adjudications are recorded in the companion screening log with the criterion that resolved them.")
    callout("How to read the counts",
            "The 19 included sources are the entire evidence base used for the synthesis. No figure in this review "
            "is derived from a study that is not in the matrix. Conversely, the absence of a study from the matrix "
            "is not evidence that no study exists; it means the study did not meet the declared criteria in the "
            "record available to this review.")

    h2("3.2 Characteristics of the included studies")
    p("The evidence base is dominated by small-to-moderate single-site studies. Sample sizes range from 18 to 138 in "
      "the primary evaluations, with two systematic reviews synthesising seven and twenty-three studies "
      "respectively. Geographically the corpus spans the United States, Singapore, Chile, South Korea, Portugal, "
      "Mexico, Japan, and Taiwan, with the two digital navigator evaluations covering Texas, King County "
      "(Washington), and the Washington, D.C. region. Delivery is mostly group-based, in-person, and hosted in a "
      "community setting; home-based one-to-one support appears in two studies; app-based interventions are "
      "represented mainly as safety education and social-participation nudges rather than as general skills "
      "training. Follow-up is short: one month, one program end, or a single post-test, with only one study "
      "reporting a maintenance point beyond the immediate post-test.")
    table(
        ["Characteristic", "Distribution across the 19 sources"],
        [
            ["Design", "2 systematic/rapid reviews; 1 meta-analysis; 1 RCT; 4 non-randomised controlled or quasi-experimental studies; 6 single-group pre/post or pilot evaluations; 3 qualitative or mixed programme evaluations; 2 agency/implementation reports"],
            ["Setting", "Community centres and senior centres (majority); universities with community-engaged courses; libraries and digital navigator programmes; home-based volunteer support; one rural multi-site programme with urban sites"],
            ["Sample size", "18&ndash;138 per primary evaluation; 7 and 23 studies in the two reviews; 21 studies in the rapid review"],
            ["Delivery", "Group workshops with an instructor (majority); one-to-one volunteer or navigator support; blended formats; video- or text-based safety modules"],
            ["Typical dose", "6&ndash;10 weekly sessions of 60&ndash;120 minutes, or 8&ndash;10 weeks; one programme ran 3&ndash;4 months"],
            ["Follow-up", "Immediate post-test in most studies; one-month maintenance in one; no study reports beyond 12 months"],
            ["Outcomes measured", "Competence scales and observed tasks (majority); confidence and self-efficacy; usage frequency; completion and adherence; loneliness, social connection, wellbeing, health literacy, and quality of life in several studies; scam-awareness tasks in one"],
        ],
        [40 * 2.83, 136 * 2.83])
    p("Three descriptive patterns matter for interpretation. First, the studies that report the clearest competence "
      "gains are the ones with a described curriculum, a scheduled series, and a human facilitator; the studies "
      "with the least consistent results are the ones that rely on a single remote interaction or a self-guided "
      "app. Second, studies that include a social or wellbeing outcome frequently report a null or mixed result "
      "even when competence improves, which is the central tension in this literature. Third, the two largest "
      "samples come from a home-based volunteer programme in Singapore and a community-engaged undergraduate "
      "course in the United States, and both are controlled or partially controlled in design, which is unusual "
      "in this field and therefore useful.")

    h2("3.3 Risk of bias")
    p("Table 3.3 summarises the design-level appraisal. Randomised designs are few, and the single randomised trial "
      "in the corpus is a small, unblinded evaluation of an individualised training programme; it is therefore "
      "rated some concerns rather than low risk. Non-randomised controlled studies are the strongest quantitative "
      "group after the trials, but they cannot exclude selection into the programme, which is substantial when "
      "programmes recruit through existing community networks. Single-group pre/post evaluations, which make up "
      "the largest single design group, are rated high risk for competence outcomes because time, maturation, "
      "test familiarity, and regression to the mean are plausible alternatives to the intervention.")
    table(
        ["Design group", "n", "Typical design-level judgement", "Principal concern"],
        [
            ["Randomised controlled trial", "1", "Some concerns", "Small sample; unblinded; self-reported or task-based outcome; single site"],
            ["Non-randomised controlled / quasi-experimental", "5", "Some concerns to high", "Selection into programme; group differences at baseline; limited adjustment"],
            ["Single-group pre/post or pilot", "7", "High", "No counterfactual; maturation, test familiarity, regression to the mean; volunteer samples"],
            ["Qualitative / mixed programme evaluation", "3", "Low to some concerns (for the described experience); high for effect", "No causal claim possible; small purposive samples; interviewer effects"],
            ["Systematic or rapid review", "2", "Low for the review question; heterogeneity limits pooling", "Included primary studies were themselves mostly small and uncontrolled; heterogeneity high"],
            ["Agency / implementation report", "2", "Some concerns for process outcomes; high for effect", "Participation and satisfaction data; no comparison group; reporting is not independent of the funder"],
        ],
        [52 * 2.83, 14 * 2.83, 46 * 2.83, 64 * 2.83])
    p("<b>Per-source judgements.</b> The meta-analyses (Dong 2023; Kizilkilic 2025) are low risk for the question "
      "they address, but they inherit the limitations of the primary studies and both caution about small trial "
      "counts and heterogeneity. The rapid review (Wale 2025) is low risk for describing the range of evidence "
      "and high risk for any implied effect size, because it synthesises narratively across designs. The "
      "intergenerational quasi-experimental study (Leedahl 2023a) is some concerns: participants differed from "
      "non-participants on education and attitudes toward younger people, and the analysis reports improvements "
      "without a demonstrated equivalence at baseline. The Singapore non-randomised controlled trial (Ngiam 2022) "
      "is some concerns: allocation was not randomised, and the intervention was delivered at home by volunteers, "
      "which may co-vary with motivation and social contact. The culturally adapted Chile study (Carrasco-Dajer "
      "2024) is some concerns: 56 participants, non-equivalent groups, and a competence outcome that did not "
      "translate into health literacy, quality of life, or well-being changes. The Korean quasi-experiment "
      "(Lee 2022) is some concerns to high: difference-in-differences with a comparison group, but a small sample "
      "and short follow-up. The single-group studies (Miller 2024; the three pilot evaluations) are high risk "
      "for effect, although they remain informative for feasibility, recruitment, and engagement. The two digital "
      "navigator evaluations are high risk for effect and moderate for process: they document reach, satisfaction, "
      "and service delivery, not competence change against a comparison.")
    p("A design-level table cannot capture everything. Two biases are systematic across the corpus and are worth "
      "stating directly. The first is <b>volunteer and self-selection bias</b>: people who enrol in a course or "
      "accept a mentor are already motivated, often already somewhat connected, and often supported by a family "
      "member. The second is <b>outcome optimism in programme reporting</b>: evaluations commissioned by a funder "
      "or delivered by the programme that runs the course have incentives to emphasise reach and satisfaction. "
      "Neither bias is correctable by pooling; both are reasons to prefer the smaller, more sceptical findings "
      "when they conflict with the more enthusiastic ones.")

    h2("3.4 What the evidence base can and cannot support")
    p("The corpus can support three claims with reasonable confidence. First, structured, instructor-led, "
      "paced instruction is associated with measurable gains in older adults' self-reported and observed digital "
      "competence, with effects that are larger when instruction is interactive and in-person rather than "
      "app-only or purely remote. Second, intergenerational and peer-supported models are feasible and "
      "acceptable to older adults, and they produce benefits for younger participants as well; the evidence for "
      "competence gains in older adults is consistent but largely uncontrolled. Third, digital navigator and "
      "library-based models reach older adults, including low-income and isolated older adults, and are "
      "associated with high satisfaction and reported use; the evidence describes implementation rather than "
      "estimating effect.")
    p("The corpus cannot support claims about the size of an effect that would generalise across programmes, "
      "about maintenance beyond a few months, about cost-effectiveness, about behaviour change such as reduced "
      "fraud victimization, or about populations not represented in the corpus. It also cannot support a claim "
      "that one delivery format is superior to another in head-to-head comparison: no included study randomises "
      "participants to a course versus a mentor versus a navigator service, and the format comparisons are "
      "cross-study and confounded by population, dose, and setting.")
