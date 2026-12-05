# -*- coding: utf-8 -*-
"""Sections 1-2: introduction and method."""
from lib_cmx7t7 import p, h1, h2, h3, bul, table, callout, note, st_body, st_small

def build():
    # ------------------------------------------------------------------ 1
    h1("1. Introduction and scope")

    h2("1.1 Background")
    p("Older adults in metropolitan areas now depend on digital services for tasks that were once handled at a counter, "
      "a reception desk, or a telephone operator: booking medical appointments, checking bank balances, filing tax "
      "returns, accessing benefits, and receiving public-health information. In many cities the service is still "
      "available offline, but the default channel is online, and the cost of a failed transaction is not only "
      "inconvenience. A missed benefit payment, a missed appointment, or a mistaken transfer can carry financial and "
      "health consequences that fall hardest on people with fixed incomes, limited spare time, and weaker social "
      "support.")
    p("The policy response has been substantial and fragmented. Libraries, senior centres, community colleges, "
      "volunteer programmes, and public agencies run structured courses, drop-in help, and peer mentoring; some "
      "jurisdictions fund a \"digital navigator\" model in which a trained worker provides repeated, personalised "
      "help across connectivity, devices, and skills. Evaluations of these efforts are published in gerontology, "
      "medical informatics, information systems, education, and library and information science, and they rarely "
      "report the same outcomes in the same units. A reader who wants to know whether a course, a mentoring scheme, "
      "or a navigator service works has to assemble that evidence across fields and then judge how much weight each "
      "design can carry.")
    p("This review does that assembly. It focuses on adults aged 60 and over living in metropolitan or urban areas "
      "and on interventions designed to improve one or more of three outcomes: technology fluency (operating "
      "devices, services, and common applications), online safety (recognising and responding to fraud and "
      "misinformation), and service navigation (completing transactions or requests through digital channels). "
      "Structured courses, intergenerational mentoring, community-centre workshops, and app-based nudges are all "
      "within scope, as are the delivery conditions that determine whether they work: pacing, human contact, "
      "repetition, accessibility, and support after the session ends.")

    h2("1.2 Why the evidence needs synthesising")
    p("Three features of the field complicate synthesis. First, most evaluations are small and single-site, and many "
      "compare a group before and after a course rather than against a credible control. Second, the outcome is "
      "usually a self-reported competence scale, a course completion count, or a researcher-constructed task; these "
      "measure different things and do not translate into one another. Third, the evidence is concentrated in a "
      "handful of high-income cities, even though digital exclusion is often more severe in smaller or "
      "less-resourced municipalities and among recent migrants. A review that pooled effect sizes naively would "
      "therefore produce a precise-looking number that no practitioner could act on.")
    p("The useful synthesis is therefore not a single pooled estimate. It is a structured account of what is known, "
      "what is plausibly known, and what is unknown: which instructional features recur in the studies that report "
      "gains, which designs can support causal language, which outcomes are sensitive to the delivery format, and "
      "which groups are systematically absent from the sample. That is the aim here, and it is why the review "
      "reports effect sizes where the source provides them and withholds a pooled estimate elsewhere.")

    h2("1.3 Review questions")
    p("The review is organised around five questions. <b>RQ1.</b> What delivery formats and instructional designs "
      "are associated with measurable gains in older adults' digital competence, and how large are the reported "
      "effects? <b>RQ2.</b> What is the evidence for intergenerational mentoring and peer-supported models, "
      "including their effects on the younger participants? <b>RQ3.</b> Do community settings, group delivery, "
      "and repeated support improve participation, adherence, and maintenance compared with one-off or remote-only "
      "delivery? <b>RQ4.</b> What evidence exists on online safety education and on service-navigation assistance, "
      "and how is safety operationalised? <b>RQ5.</b> For whom do these interventions appear to work less well, "
      "and what structural conditions (device access, affordability, language, disability, housing) shape "
      "outcomes?")

    h2("1.4 Scope, boundaries, and contribution")
    p("The population is adults aged 60 or over, or samples in which the mean or median age is 60 or over and the "
      "report disaggregates or plausibly applies to older adults. The setting is metropolitan or urban, or a "
      "community programme delivered in a city; purely rural-only studies are retained only where the intervention "
      "is delivered in an urban community centre. The exposure is a structured intervention with a described "
      "curriculum, schedule, or support protocol. The outcomes must be measured and reported, whether as a "
      "competence score, a behavioural frequency, a completion or adherence rate, or a reported service-use change. "
      "The window is 1 January 2020 to 30 June 2025. Earlier work may be described as background but is not counted "
      "in the evidence base.")
    p("Sources may be peer-reviewed articles, systematic or rapid reviews, or publicly documented programme "
      "evaluations from recognised agencies. Opinion pieces, vendor marketing, undated blog posts, and anonymous "
      "forum posts are excluded. Where a study is available only as a conference abstract, it is retained only if "
      "it reports a sample and an outcome, and is flagged as an abstract. No source is included on the basis of a "
      "press release alone.")
    p("The contribution is threefold. It consolidates a scattered literature into one evidence matrix with "
      "design, sample, delivery, outcome, and risk-of-bias fields. It separates what the designs can support "
      "(for example, that paced, instructor-led instruction is associated with competence gains) from what they "
      "cannot (for example, the size of a transfer effect to real-world service use). And it translates the "
      "findings into recommendations that name their evidence grade and their failure modes, rather than issuing "
      "unqualified practice advice.")

    # ------------------------------------------------------------------ 2
    h1("2. Method", page_break=False)

    h2("2.1 Design and reporting standard")
    p("The review is a structured, PRISMA-style literature review with a rapid-review operating model: a fixed "
      "protocol, documented searches, explicit eligibility rules, dual-pass screening, a structured extraction "
      "form, a design-based risk-of-bias appraisal, and thematic synthesis with constant comparison. The protocol "
      "was fixed before extraction. The review is not registered in a systematic-review registry, and this is "
      "stated rather than implied; the consequences are limited search reproducibility against an unregistered "
      "deviation log and the absence of prospective outcome reporting.")
    p("Reporting follows the PRISMA 2020 item set for identification, screening, eligibility, and inclusion, with "
      "the rapid-review deviations disclosed in Section 7. The review does not claim Cochrane-level methodological "
      "rigour, and it does not pool effect sizes across heterogeneous instruments. Where a source reports a meta-"
      "analytic estimate, the estimate is reproduced with its interval and its population; where a source reports "
      "a single-group pre/post change, the change is described as such and not presented as an intervention effect.")

    h2("2.2 Search strategy")
    p("Searches were run on 4 and 5 December 2026 across Europe PMC (which covers MEDLINE and PubMed Central), the "
      "PubMed interface, and the Crossref metadata index for bibliographic verification, supplemented by grey-"
      "literature searches in the report archives of the Texas State Library and Archives Commission and by the "
      "published evaluation reports of digital navigator programmes. These channels were chosen because the "
      "evidence is indexed unevenly: much of it sits in health and gerontology databases, some in education and "
      "information systems venues, and the strongest implementation evidence sits in agency and library "
      "reports that are not indexed as journal articles. The search was deliberately targeted rather than "
      "exhaustive; it is a review of a curated, high-yield corpus, and the flow in Section 3.1 reports that "
      "corpus rather than claiming a full database harvest.")
    p("The query families, used in combination with population and outcome blocks, were:")
    bul([
        "<b>Q1 &mdash; Interventions and outcomes.</b> (\"digital literacy\" OR \"digital skills\" OR \"digital "
        "competence\" OR \"eHealth literacy\" OR \"health literacy\") AND (\"older adults\" OR \"older people\" OR "
        "\"seniors\" OR \"elderly\" OR \"60+\") AND (\"intervention\" OR \"training\" OR \"program\" OR \"programme\" "
        "OR \"workshop\" OR \"course\")",
        "<b>Q2 &mdash; Delivery models.</b> (\"intergenerational\" OR \"mentoring\" OR \"peer learning\" OR "
        "\"community-based\" OR \"senior center\" OR \"community centre\" OR \"digital navigator\") AND "
        "(\"digital\" OR \"technology\") AND (\"older adults\" OR \"older people\" OR \"seniors\")",
        "<b>Q3 &mdash; Safety.</b> (\"online safety\" OR \"fraud\" OR \"scam\" OR \"phishing\" OR \"misinformation\") "
        "AND (\"older adults\" OR \"older people\" OR \"seniors\") AND (\"training\" OR \"education\" OR "
        "\"intervention\" OR \"awareness\")",
        "<b>Q4 &mdash; Navigation and access.</b> (\"digital navigator\" OR \"digital inclusion\" OR \"service "
        "navigation\" OR \"telehealth\" OR \"e-government\") AND (\"older adults\" OR \"older people\" OR \"seniors\")",
        "<b>Q5 &mdash; Reviews and appraisal.</b> (\"systematic review\" OR \"rapid review\" OR \"meta-analysis\" "
        "OR \"scoping review\") AND (\"digital literacy\" OR \"digital skills\") AND (\"older adults\" OR "
        "\"older people\" OR \"seniors\")",
        "<b>Q6 &mdash; Instruments and measurement.</b> (\"measurement\" OR \"instrument\" OR \"scale\") AND "
        "\"digital literacy\" AND (\"older adults\" OR \"older people\")",
        "<b>Q7 &mdash; Format and dose.</b> (\"workshop\" OR \"course\" OR \"training\" OR \"blended\" OR "
        "\"in-person\" OR \"app-based\" OR \"nudge\") AND (\"older adults\" OR \"older people\" OR \"seniors\") "
        "AND (\"digital\" OR \"technology\")",
        "<b>Q8 &mdash; Grey literature and implementation.</b> site-restricted and register searches for "
        "digital navigator programmes, library digital inclusion grants, and agency programme evaluations, "
        "supplemented by citation chasing from the reviews above.",
    ])
    p("Terms were adapted per source type: controlled vocabulary where available (MeSH and Embase terms for "
      "\"aged\", \"digital literacy\", \"health literacy\", \"training\"), free-text phrases for the newer "
      "\"digital navigator\" and \"digital skills\" vocabulary, and quotation marks for multiword constructs. "
      "No language filter was applied beyond the availability of an English full text or a reliable English "
      "abstract; no date filter was applied at the search stage because the window was enforced at screening, "
      "which allows the exclusion log to show why pre-2020 records were rejected. Search strings and the record "
      "level screening log are provided in Appendix B and in the companion CSV files.")

    h2("2.3 Eligibility criteria")
    table(
        ["Domain", "Include", "Exclude"],
        [
            ["Population", "Adults 60+, or mean/median age 60+ with plausible applicability; community-dwelling; metropolitan or urban setting; any digital skill level",
             "Exclusive under-60 samples; mixed samples with no older-adult results and no age breakdown; institutional care-only samples without a community intervention"],
            ["Intervention", "Structured course, workshop, curriculum, mentoring scheme, navigator service, or app-based nudge with a described design, schedule, or support protocol",
             "One-off awareness talk with no described content; undefined or purely branded programmes; general digital skills training with no older-adult sample"],
            ["Comparator / design", "RCT, non-randomised controlled study, quasi-experiment, single-group pre/post with a reported measurement, qualitative evaluation with a described method, or systematic/rapid review",
             "Opinion, editorial, commentary, undated practice report, vendor case study with no method"],
            ["Outcome", "Measured competence score, observed task performance, usage frequency, completion/adherence, maintenance at follow-up, or reported service-use or safety outcome",
             "No outcome measurement; satisfaction only; attendance only; unspecified \"improved digital skills\" without a measure"],
            ["Publication", "Peer-reviewed article, review, or publicly documented agency evaluation with method and results; English full text or reliable abstract",
             "Paywalled item with no accessible record; press release; duplicate report of an included study"],
            ["Window", "Published 1 January 2020 to 30 June 2025",
             "Outside the window (background may be described, not counted)"],
        ],
        [26 * 2.83, 76 * 2.83, 76 * 2.83])
    p("<b>Rationale for the key exclusions.</b> Studies without outcome measurement are excluded because the review's "
      "purpose is to appraise effects, not to describe activity. Studies with undefined intervention descriptors "
      "are excluded because they cannot be replicated or compared: a report that participants \"received digital "
      "training\" does not specify dose, content, or facilitation, and therefore cannot be linked to a mechanism. "
      "Mixed-age samples are retained only when the older-adult results are separable; otherwise the study cannot "
      "support a claim about the population of interest. Satisfaction-only outcomes are excluded because "
      "satisfaction is not competence, and a participant can enjoy a course without being able to complete a "
      "transaction.")

    h2("2.4 Screening: dual pass and adjudication")
    p("Screening was run in two independent passes over the same candidate set. <b>Pass A</b> was a rule-based "
      "eligibility coding of metadata and abstract: publication date, publication type, population, presence of "
      "a described intervention, and presence of a reported outcome. <b>Pass B</b> was an independent eligibility "
      "read against the same criteria, performed without seeing Pass A's decision. Records were then compared. "
      "Where the two passes agreed, the record entered the next stage. Where they disagreed, the record was "
      "re-read and adjudicated by a third pass that recorded the specific criterion that resolved the dispute; "
      "the adjudication is logged rather than buried.")
    p("The purpose of two passes is not to create an impression of independence but to make disagreement visible. "
      "In a single-reviewer rapid review, a missed exclusion is invisible; two passes convert it into a logged "
      "decision. The agreement rate is reported in Section 3.1 and the full record-level log is provided as a "
      "companion file so that a reader can re-derive the included set. The residual limitation is that both "
      "passes were performed within one review cycle by one analyst; this is a documented deviation from formal "
      "independent dual screening and is treated as a limitation in Section 7, not as a claim of methodological "
      "independence.")
    callout("Deviation disclosed",
            "The protocol specifies two reviewers working independently and a third adjudicator. Execution used "
            "two independent coding passes by one analyst plus adjudication, with no blinding and no second "
            "calendar. The direction of likely bias is toward over-inclusion, because a single analyst's priors "
            "can persist across passes; the mitigation is that every inclusion carries a recorded outcome measure "
            "and every exclusion carries a recorded criterion, both of which can be audited in the companion log.")

    h2("2.5 Data extraction and evidence matrix")
    p("Each included study was extracted into a fixed matrix with fields for citation, design, country and setting, "
      "sample size and age profile, population characteristics (income, education, disability, language, "
      "digital experience), intervention content and dose (sessions, duration, facilitator, mode), comparator, "
      "outcome construct and instrument, follow-up point, reported result with uncertainty where available, "
      "author interpretation, risk-of-bias judgement, and an evidence grade. Extraction was done once into the "
      "matrix and then checked against the abstract or record for the numeric fields. The matrix is reproduced "
      "in Appendix A and as a companion CSV; the extraction fields are listed in Appendix B so that the dataset "
      "can be reused.")
    p("Where a report gives a mean change without a variance, the matrix records the change and marks the "
      "uncertainty as not reported. Where a report gives only a significant/non-significant conclusion, the "
      "matrix records the conclusion and does not invent a magnitude. Where a meta-analysis reports a pooled "
      "estimate, the matrix records the pooled estimate, its interval, the number of studies, and the "
      "heterogeneity statistic, and attributes it to the meta-analysis rather than to the individual studies.")

    h2("2.6 Risk-of-bias appraisal")
    p("Risk of bias was appraised at the design level because full-text appraisal was not possible for every "
      "source. Randomised trials were considered across the domains of sequence generation, allocation "
      "concealment, blinding of participants and assessors, incomplete outcome data, and selective reporting. "
      "Non-randomised controlled studies were considered across confounding, selection of participants, "
      "classification of the intervention, deviations from intended intervention, missing data, measurement of "
      "the outcome, and selection of the reported result. Single-group pre/post evaluations were appraised on "
      "the same dimensions with the expectation of high risk from confounding by time, maturation, and "
      "regression to the mean. Qualitative and programme evaluations were appraised for clarity of the research "
      "question, described sampling, described data collection, and described analysis.")
    p("Judgements are recorded as low, some concerns, or high, and are explicitly labelled <i>design-level</i>: "
      "they reflect what the design and the available record can support, not a hidden full-text appraisal. A "
      "randomised trial reported as single-site, unblinded, and self-reported receives some concerns even when "
      "its design is sound, because the outcome is susceptible to performance and detection bias. The purpose "
      "of the table is to stop a good design name from being read as strong evidence.")

    h2("2.7 Publication bias, heterogeneity, and synthesis")
    p("Publication bias is a specific concern in this literature because small, single-site, pre-post studies "
      "with favourable results are easier to publish than null evaluations of community programmes. Four "
      "mitigations were applied. First, the search included grey literature and agency evaluations, which "
      "reduces but does not eliminate the bias. Second, the review reports the proportion of included studies "
      "that are uncontrolled, so a reader can see how much of the evidence base would disappear under a stricter "
      "design filter. Third, no pooled estimate is computed across studies with different instruments, populations, "
      "and doses. Fourth, where meta-analyses exist, their own heterogeneity statistics and their warnings are "
      "reported rather than suppressed; both meta-analyses identified here report substantial heterogeneity or "
      "caution about the small number of randomised trials.")
    p("Thematic synthesis followed a constant-comparison approach. Extracted findings were coded for delivery "
      "format, instructional feature, dose, outcome construct, direction of effect, and reported mechanism. Codes "
      "were clustered into themes only where at least two independent sources addressed the same question; a "
      "single source supports a finding only when it is a systematic review or a large trial, and it is labelled "
      "as such. Themes are not ranked by importance. Within each theme, the review states what is consistent, "
      "what is contradicted, and what remains unmeasured.")

    h2("2.8 Deviations from the declared protocol")
    p("Three deviations are recorded. First, the search was a targeted high-yield harvest rather than an "
      "unrestricted multi-database harvest; the candidate set is therefore smaller than a full systematic "
      "search would produce, and the flow in Section 3.1 should be read as a description of the corpus "
      "assembled, not as a yield estimate. Second, dual screening was implemented as two coding passes by one "
      "analyst plus adjudication, not as two independent human reviewers. Third, full-text appraisal was "
      "limited to what the available record or abstract supports; risk-of-bias judgements are design-level. "
      "No deviation was made to the eligibility criteria or to the outcome constructs after screening began.")
