# -*- coding: utf-8 -*-
"""Build the Bountix research report PDF and Markdown companion."""

import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT_PDF = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7xhmd203ytkc2pkzdl9p7f.pdf"
OUT_MD = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7xhmd203ytkc2pkzdl9p7f.md"

BLOCKS = [
    ("title", "AI-Assisted Diagnostic Tools in Independent Dental-Practice Networks"),
    ("subtitle", "Drivers, workflow friction, and equity considerations worldwide"),
    ("meta", "Research report  |  4 December 2026  |  Category: research report  |  Prepared by the Bountix research desk"),
    ("rule", None),

    ("h1", "Abstract"),
    ("p", "Independent dental practices deliver much of routine dental care in many high-income systems, yet evidence on AI-assisted diagnostic adoption in this segment is thinner than the vendor literature suggests. This review synthesizes peer-reviewed studies, regulatory guidance, and industry surveys published between 2021 and 2026. Three findings dominate. First, measured adoption is real but narrow: in a July 2026 American Dental Association survey of 552 private-practice dentists, 43.3% used AI for at least one task and 26.4% planned to, but only 22.8% used it for imaging and diagnostics and fewer than 5% for treatment recommendations. Second, the binding constraints are economic and organizational rather than technical: in a 163-practice survey in Germany, 91 respondents cited additional costs and 68 feared added workload, and most practices were one- or two-dentist operations, 55% rural. Third, clinical evidence is stronger than deployment evidence: meta-analyses report pooled sensitivity of 0.85-0.87 and specificity of 0.89-0.90 for AI caries detection, yet most primary studies carry unclear or high risk of bias. Practice size alone does not explain adoption; digital maturity, capital tolerance, and local regulation appear more consequential. No representative global data on adoption by country income group were identified, so equity conclusions remain inferential. The report sets out a seven-category barrier taxonomy, separates what is measured from what is estimated, and gives practice-level implications that avoid vendor claims."),

    ("h1", "1. Scope, method, and framing"),
    ("p", "This report asks why AI-assisted diagnostic tools are adopted unevenly by independent dental practices, which organizational and economic factors explain the difference, and what the evidence implies for equity. It focuses on owner-operated and small-group practices: single-site offices, two-to-nine-location groups, and small multi-dentist practices. Hospital and integrated health-system deployment is outside the empirical scope because procurement, actuarial support, and informatics capacity differ systematically; those settings are referenced only where they supply regulatory context."),
    ("p", "The review is narrative, not systematic. Sources were identified through targeted searches of publisher, government, and regulatory websites in early December 2026 and verified at the source. Inclusion required a named, publicly accessible source with a stable URL or DOI, a stated sample or legal status, and a figure that could be attributed. The evidence base spans 2021-2026 and includes peer-reviewed reviews and surveys, European regulatory guidance, the EU Artificial Intelligence Act, a World Health Organization report, and one industry survey. No meta-analysis was performed and no primary data were collected."),
    ("p", "Three cautions frame the reading. First, most studies are cross-sectional and self-reported; they measure attitudes and current use, not patient outcomes. Second, samples are convenience-based and often over-represent digitally engaged practitioners, a bias the German study explicitly acknowledges. Third, the market changes faster than publication cycles, so 2023-2024 figures are a baseline rather than a current stock. Where this report derives a figure from two source figures, it is labeled an estimate and an upper bound."),

    ("h1", "2. Adoption: narrow, administrative, and unevenly measured"),
    ("p", "The most current nationally representative evidence comes from the American Dental Association's Health Policy Institute. A July 2026 HPI Perspectives report describing a quarterly panel of U.S. dentists found that 43.3% used AI for at least one practice task and another 26.4% planned to. The task mix is revealing. Imaging and diagnostics was the largest current use at 22.8%, followed by insurance verification (13.6%), explaining clinical findings to patients (13.2%), business analytics (10.1%), social media (10.7%), and reception or front-desk check-in (10.1%). Nearly a quarter of non-users (25.4%) planned to use AI for imaging, while 34.8% planned charting and note-taking and 32.6% insurance verification. Clinical decision-making remains at the margin: fewer than 5% currently use AI for treatment recommendations, and 82.6% do not plan to. Two-thirds (68.3%) do not plan to use AI to explain findings to patients. The survey covered 552 dentists in private practice; 32.4% reported being overworked."),
    ("p", "A geographically different picture emerges from a 2026 survey of 163 practice owners in Mecklenburg-Western Pomerania, Germany. Just over half (55%) were in rural areas, most practices were owned by one or two dentists, and 124 of 163 respondents were non-specialist dentists. Awareness was high: 114 respondents knew of AI applications in dentistry, yet 109 had had no prior contact with AI in their own practice. A minority had implemented AI for administrative or diagnostic tasks, documentation, or radiographic evaluation. The authors describe adoption as selective, with practitioners favoring tools that reduce administrative workload rather than those that affect clinical decision-making."),
    ("p", "An Indian cross-sectional survey of 256 dental professionals found a similar administrative-first pattern: 82.8% reported using AI for administrative tasks and 44.5% for diagnostic support, while 56.3% practiced in private settings. Attitudes were predominantly positive (70.3% agreed), yet perceived barriers remained substantial. Technical concerns scored highest (3.82 on the study's scale), ahead of organizational factors (3.67), financial considerations (3.45), and ethical and legal issues (3.21). Perceived utility and ease of use significantly predicted adoption."),
    ("p", "Industry survey data point in the same direction. Sunbit's 2024 report, based on 393 dental professionals surveyed in August-September 2023, found that 43% had not added new technology in the previous 12 months and only 8% used generative AI. Most respondents worked at single-point practices (76%), 20% at two-to-nine-location groups, and 4% at dental support organizations with ten or more locations. Sunbit is a patient-financing vendor, its sample is self-selected, and the fieldwork predates the 2026 national survey; the figures are useful for direction, not for prevalence."),
    ("p", "Two arithmetic illustrations, clearly labeled as estimates rather than forecasts: if the 43.3% current users and the 26.4% planners were mutually exclusive and all planners adopted, up to about 70% of dentists would use AI for at least one task within the survey window; and if imaging use remained at 22.8% current and all 25.4% planners adopted, up to about 48% would use AI for imaging. Both are upper bounds. They assume no overlap between current and planned users, no attrition, and no change in intent, none of which the survey establishes."),

    ("h1", "3. Why adoption stalls: a seven-category taxonomy"),
    ("p", "Adoption is constrained less by the existence of a model than by whether a practice can absorb it. Table 1 organizes the evidence into seven barrier categories. Each is supported by at least one named source; the practice-size column records what the evidence does and does not show about small practices."),
    ("table", {
        "header": ["Barrier category", "Description and cited evidence", "Practice-size relevance"],
        "widths": [1.15 * inch, 3.85 * inch, 2.0 * inch],
        "rows": [
            ["1. Cost and financial risk",
             "Perceived additional costs and uncertain return. In the German survey, 91 of 163 respondents selected additional costs; the authors read this as financial risk and implementation effort rather than technical skepticism (Retzlaff et al., 2026). Cost is a cross-cutting theme in a 50-study scoping review (Hassan et al., 2024).",
             "Highest in owner-operated single-site practices, where capital is scarce and there is no shared IT or finance function. No source prices the tool, so the direction is established, not the magnitude."],
            ["2. Workflow time and administrative displacement",
             "Fear of added workload, including maintenance, alongside interest in reducing documentation. German respondents named documentation (n=52), accounting or cost estimates (n=29), patient information (n=21), and appointment management (n=21), while 68 feared added workload (Retzlaff et al., 2026).",
             "Acute in one- to two-dentist practices where every staff member is a generalist and there is no back-office to absorb exceptions. Larger groups can separate the task, at the cost of coordination."],
            ["3. Training, familiarity, and trust in output",
             "Limited familiarity and technical concerns. In Germany, 109 of 163 owners had no prior AI contact, and limited familiarity was among the most frequent barriers. Technical concerns scored 3.82 in an Indian survey of 256 professionals, ahead of organizational (3.67), financial (3.45), and ethical (3.21) factors (Retzlaff et al., 2026; Parthasarathy et al., 2024).",
             "Scales with the number of users and staff turnover. A one-dentist practice can train intensively but has no cover; a group can train broadly but may standardise too narrowly."],
            ["4. Integration and interoperability",
             "The tool must exchange findings with practice management, imaging, and referral systems. In Germany, 115 practices used paper forms and 19 were fully analogue for patient management, although 147 used digital X-rays (Retzlaff et al., 2026). Integration is a recurring implementation risk in health-care AI reviews (Hassan et al., 2024).",
             "Small practices more often run bundled legacy systems with limited integration capacity, so a parallel record and a second queue are common. This is an assessment; no reviewed source measures integration cost by size."],
            ["5. Explainability, liability, and clinical accountability",
             "Over-reliance on AI, unclear responsibility when it is wrong, and inability to debug or explain a recommendation. Mueller et al. identified 36 barriers, conflicting themes, and enablers across nine of fourteen Theoretical Domains Framework domains and all three COM-B determinants. Fewer than 5% of U.S. dentists use AI for treatment recommendations and 82.6% do not plan to (Mueller et al., 2021; ADA HPI, 2026).",
             "Highest where the owner is also the sole accountable clinician and carries professional indemnity personally. Group practices can allocate review, but they do not dissolve accountability."],
            ["6. Regulatory, procurement, and post-market obligations",
             "The EU AI Act applies from 2 August 2026; high-risk obligations follow on 2 December 2027, and rules for AI embedded in products, including medical devices, on 2 August 2028. Medical-device AI is high-risk where subject to third-party conformity assessment under the MDR or IVDR; MDR Rule 11 places diagnostic/therapeutic decision software in class IIa, escalating for serious harm. MDCG 2025-6 describes simultaneous, complementary application (European Parliament and Council, 2024; European Commission, 2025).",
             "Fixed compliance and change-control costs do not scale down. A small practice faces the same documentation burden as a large one with a smaller volume of cases, so per-case cost is higher. This is an assessment, not a measured finding."],
            ["7. Infrastructure, geography, and access",
             "Connectivity, device maintenance, workforce density, and out-of-pocket costs. The German sample was 55% rural and included analogue practices. WHO reports that 45% of the world's population (3.5 billion people) lives with oral diseases, three in four affected people live in low- and middle-income countries, and only a small share is covered by essential oral health services (Retzlaff et al., 2026; WHO, 2022).",
             "Rural and low-resource settings face overlapping constraints that no single contract solves. Small practices there are both more likely to need the tool and less able to sustain it."],
        ],
    }),

    ("h2", "Cost and financial risk"),
    ("p", "Cost is the most frequently cited barrier. In the German survey, 91 of 163 respondents selected additional costs, and the authors interpret this as perceived financial risk, implementation effort, and uncertainty about technological maturity rather than fundamental skepticism. Cost weighs differently in a one-dentist practice than in a group: a license or per-seat fee may be trivial to a chain and material to an owner who also carries the building, the staff, and the indemnity exposure. The reviewed sources contain no reliable price data, so this report does not quantify return on investment. It records the perception and its consequences: a practice that cannot show a credible payback within its cash cycle will delay adoption."),

    ("h2", "Workflow friction and the displacement paradox"),
    ("p", "Workflow friction is the second cluster. German respondents who identified inefficient tasks named documentation (n=52), accounting or cost estimates (n=29), patient information (n=21), and appointment management (n=21). Yet 68 feared additional workload, including maintenance. The paradox is structural: the administrative burden that motivates purchase can be worsened by a tool that requires data entry, exception handling, and review. For a practice with two dentists and no dedicated IT staff, the question is not whether the model is accurate but whether the tool fits an existing day. Mueller et al. reached the same conclusion qualitatively, identifying workload reduction as an enabler while also flagging reliance on AI, responsibility for decisions, explainability, and the ability to debug failures (Mueller et al., 2021)."),

    ("h2", "Training, familiarity, and trust"),
    ("p", "Training and familiarity are closely tied to trust. In the German survey, 109 owners had no prior contact with AI in their practice, and the authors list limited familiarity among the most frequent barriers. Parthasarathy et al. found technical concerns to be the strongest barrier and showed that perceived utility and ease of use predicted adoption (Parthasarathy et al., 2024). Training is not a one-time event: it scales with the number of users, staff turnover, and the pace of model updates. A practice that trains one dentist may still fail if the hygienist, assistant, and front desk do not use the tool consistently, or if an update changes the interface after the training has been forgotten."),

    ("h2", "Integration and interoperability"),
    ("p", "Integration is under-studied but visible in the German data: 115 practices used paper forms and 19 were fully analogue for patient management, even though 147 used digital X-rays. A diagnostic tool that cannot exchange findings with the practice management system or the imaging workflow creates a second record and a second queue. Hassan et al.'s scoping review of 50 studies found approximately 18 categories of barriers and facilitators, with governance and trust as cross-cutting themes; integration failure is a recurring implementation risk even when the algorithm performs well (Hassan et al., 2024). For a small practice, integration often determines whether the tool changes the day."),

    ("h2", "Explainability, liability, and clinical accountability"),
    ("p", "Explainability, liability, and clinical accountability are distinct from accuracy. Mueller et al. identified 36 barriers, conflicting themes, and enablers across nine of fourteen Theoretical Domains Framework domains and all three COM-B determinants. Concerns included over-reliance on AI, unclear responsibility when the tool is wrong, and inability to debug or explain a recommendation. The ADA survey shows the practical consequence: fewer than 5% of dentists use AI for treatment recommendations, and 82.6% do not plan to (Mueller et al., 2021; ADA HPI, 2026). An independent practitioner remains the accountable clinician; a tool that cannot show its reasoning or be audited shifts risk to the person who signs the chart."),

    ("h2", "Regulatory and post-market obligations"),
    ("p", "Regulatory and post-market obligations create fixed costs that do not shrink with practice size. In the EU, the AI Act applies from 2 August 2026, with high-risk obligations from 2 December 2027 and rules for AI embedded in products, including medical devices, from 2 August 2028. Medical-device AI is treated as high-risk where it is subject to third-party conformity assessment under the Medical Device Regulation or the In Vitro Diagnostic Regulation. MDR classification rules place software that informs diagnostic or therapeutic decisions in class IIa, escalating to IIb for serious deterioration or surgical intervention and III for death or irreversible harm. The Medical Device Coordination Group's 2025 guidance emphasizes simultaneous, complementary application of MDR/IVDR and AI Act obligations. For a small practice, the procurement question is not only whether a product is CE-marked but who owns change control, post-market surveillance, and the documentation needed to demonstrate conformity (European Parliament and Council, 2024; European Commission, 2025)."),

    ("h2", "Infrastructure, geography, and access"),
    ("p", "Infrastructure, geography, and access complete the taxonomy. The German sample was 55% rural and included practices with analogue records; the World Health Organization reports that 45% of the world's population, or 3.5 billion people, live with oral diseases, that three in four affected people live in low- and middle-income countries, and that only a small share of the global population is covered by essential oral health services. Rural and low-resource settings face overlapping constraints: connectivity, device maintenance, workforce density, and out-of-pocket costs. These are not merely implementation details; they determine whether a tool can be deployed and sustained (Retzlaff et al., 2026; WHO, 2022)."),

    ("h1", "4. Practice size: what the evidence supports"),
    ("p", "The brief asks whether practice size or geographic location correlates with adoption likelihood. The honest answer is that the reviewed evidence does not support a clean practice-size gradient. No source in this review reports AI adoption by practice size with a design capable of isolating size from ownership, revenue, or digital maturity."),
    ("p", "The German survey is the closest to a small-practice sample: 163 owners, most one or two dentists, 55% rural, and a 21% response rate. AI use was a minority activity, and the authors did not conduct subgroup analyses, so they cannot say whether rural or smaller practices adopted less than urban or larger ones. The study's contribution is descriptive: low adoption coexists with high digital infrastructure (147 digital X-rays, 57 intraoral scanners) and high awareness (114 owners), which argues against a simple capability deficit (Retzlaff et al., 2026)."),
    ("p", "The ADA survey is large and national but reports data for 552 dentists in private practice without a published size breakdown in the HPI Perspectives article. Sunbit's 2024 survey reports organizational mix, 76% single-site, 20% two-to-nine locations, and 4% ten-plus, but not AI adoption by size; its generative-AI figure is 8% overall. Parthasarathy et al. report that 56.3% of Indian respondents were in private practice, but not the distribution of practice size within that group (ADA HPI, 2026; Sunbit, 2024; Parthasarathy et al., 2024)."),
    ("p", "Two inferences are defensible, and both are assessments rather than findings. First, size is probably a proxy for absorptive capacity: capital, IT support, staffing redundancy, and willingness to absorb downtime. A two-dentist practice and a twelve-dentist practice may differ less in headcount than in whether the practice can run a parallel workflow during a pilot. Second, fixed compliance and integration costs are inversely related to volume, which disadvantages small practices even when per-patient value is similar. The practical implication is to avoid treating 'small' as a single category; a two-dentist owner-operated practice and a nine-location group with a shared service line face different constraints."),

    ("h1", "5. Geography and equity"),
    ("p", "Global burden and access are well documented, but AI-specific adoption by country income group is not. WHO's 2022 Global Oral Health Status Report is the most authoritative anchor: 45% of the world's population, or 3.5 billion people, live with oral diseases; cases have risen by about one billion in 30 years; three in four affected people live in low- and middle-income countries; and only a small percentage of the global population is covered by essential oral health services. The report also notes overconcentration of services in affluent urban areas and high out-of-pocket expenditure (WHO, 2022)."),
    ("p", "Direct evidence on AI in a lower-middle-income setting comes from Parthasarathy et al.'s survey of 256 professionals in India. It is a single-country, online, convenience sample, and 56.3% practiced privately. It shows that diagnostic support and administrative AI are known and used, but it cannot establish national prevalence or compare India with high-income countries. No representative, cross-national survey of AI diagnostic adoption by World Bank income group was identified in this review (Parthasarathy et al., 2024)."),
    ("p", "The equity argument therefore has to be mechanistic. Three mechanisms are plausible, and each is supported by adjacent evidence. First, training-data bias: models validated on high-income imaging protocols may underperform on different equipment, exposure, and disease prevalence, so a tool that works in one practice may not transfer unchanged. Second, infrastructure and maintenance: a model that depends on cloud connectivity, GPU capacity, or vendor support can fail where those are unreliable; the German analogue practices show that analogue workflows persist even where digital records exist. Third, financing: high out-of-pocket spending and limited public coverage mean that a practice's willingness to pay for an unproven tool is constrained by the same affordability problems its patients face (Retzlaff et al., 2026; WHO, 2022)."),
    ("p", "Equity also runs the other way. Where dental workforces are scarce, AI triage or second-read support could extend limited expertise, particularly for radiographic screening. That is a hypothesis, not a finding from this review; the included studies do not measure workforce substitution or cost-effectiveness in low-resource settings. A responsible posture is to require local validation, disaggregated reporting, and a maintenance plan before scaling, and to ask who the tool actually serves."),

    ("h1", "6. Regulatory and procurement implications"),
    ("p", "Regulatory regimes are becoming more demanding, and the timeline matters for procurement planning. The EU AI Act entered into force on 1 August 2024 and applies from 2 August 2026, except for specified provisions. High-risk AI system obligations apply from 2 December 2027; rules for AI systems embedded in products, including medical devices, apply from 2 August 2028. Medical-device AI is high-risk when it is a safety component or is itself a medical device and is subject to third-party conformity assessment under the MDR or IVDR. The MDCG's 2025 guidance describes MDR/IVDR and AI Act requirements as simultaneous and complementary, and notes that significant design changes to high-risk systems placed on the market before 2 August 2027 must meet the new rules from 2 August 2026 (European Parliament and Council, 2024; European Commission, 2025)."),
    ("p", "For an independent practice, the practical regulatory exposure is mostly contractual and professional rather than direct. A practice rarely registers a device; it purchases a service and remains responsible for clinical use, documentation, and consent. The questions that reduce downstream risk are: What is the intended use and the clinical population on which the tool was validated? What happens when the model is wrong, and who is liable? How are updates validated, and is there a version history? Does the tool integrate with the practice management system, or does it create a parallel record? Where is patient data stored, and can it be exported on exit? What is the downtime plan? These are procurement controls, not regulatory advice, and they should be adapted to local law."),
    ("p", "Procurement should also price the total cost of ownership, including training, integration, storage, support, and the staff time required to review outputs. The reviewed sources do not contain reliable price data; treating a license fee as the full cost would repeat the error the German respondents described when they cited additional costs (Retzlaff et al., 2026)."),

    ("h1", "7. Implications for independent practices"),
    ("p", "Five implications follow for independent and small-practice networks. They are practical judgments built from the evidence, not findings of a trial."),
    ("p", "Start with administrative and documentation use. The strongest adoption signal is for charting, note-taking, insurance verification, and patient communication, where the clinical consequence of a wrong suggestion is lower and the workflow is more bounded. A practice that begins there can build a review habit before touching radiographic diagnosis (ADA HPI, 2026)."),
    ("p", "Validate locally, not just on published accuracy. Meta-analyses report pooled sensitivity of 0.85-0.87 and specificity of 0.89-0.90 for AI caries detection, but most primary studies have unclear or high risk of bias and few are externally validated (Ammar & Kühnisch, 2024; Arzani et al., 2025). A practice should test the tool on its own imaging, with its own prevalence and its own reference standard, and report sensitivity, specificity, and the rate at which clinicians override or modify the output. A single accuracy figure is not a deployment decision."),
    ("p", "Run a time-boxed pilot with a stopping rule. Define the metric in advance: chair time, recall rate, referral rate, modification rate, or patient experience. Set the threshold at which the practice will stop. Include the people who will use the tool daily, not only the owner. Track a parallel control period if possible, and be explicit that a small pilot cannot prove cost-effectiveness."),
    ("p", "Contract for the lifecycle. Require update notification, change control, downtime and data-export terms, and a clear statement of who is responsible for reviewing outputs. Avoid contracts that make the practice responsible for validating a model it cannot inspect. Invest in training and a named champion; the German survey's 109 owners with no prior AI contact and Parthasarathy et al.'s finding that technical concerns dominate both point to structured, role-specific training and a clinician who can answer questions (Retzlaff et al., 2026; Parthasarathy et al., 2024). Training should cover failure modes, not just the interface."),
    ("p", "For equity, ask who benefits. A tool deployed only in well-connected, well-funded clinics may widen the gap it promises to close. Procurement that includes maintenance, language and protocol diversity, and a plan for lower-resource sites can reduce that risk, but only if the evidence supports it locally (WHO, 2022)."),

    ("h1", "8. Limitations"),
    ("p", "This is a narrative review, not a systematic review; it did not use dual screening, a registered protocol, or formal risk-of-bias assessment. Sources were identified through targeted searches and may miss relevant work, especially non-English and grey literature. The evidence base is dominated by cross-sectional self-report, convenience sampling, and descriptive analysis. Several studies have small or non-representative samples, and the German survey's 21% response rate and single-coder qualitative analysis limit inference. The industry survey is vendor-sponsored and older than the peer-reviewed data. Publication and vendor bias likely favor positive findings. The review excludes hospital systems and therefore under-represents the resources available for integration. Finally, the market changes quickly; adoption figures from 2023-2026 should not be extrapolated without re-measurement. No cost, outcome, or equity data were synthesized quantitatively."),

    ("h1", "9. Conclusion"),
    ("p", "AI-assisted diagnostic tools are no longer hypothetical in independent dentistry, but adoption is selective and concentrated in administrative and imaging-support tasks rather than autonomous decision-making. The evidence points to a consistent pattern: awareness is high, infrastructure is often present, and implementation is constrained by perceived cost, workflow disruption, training gaps, integration friction, and unresolved accountability. Clinical performance evidence for caries detection is promising but methodologically uneven. Practice size alone does not explain adoption; digital maturity, ownership structure, and local regulatory and financing conditions do. For independent practices, the defensible strategy is a narrow, locally validated pilot in a bounded workflow, with lifecycle contracting and clear human oversight. For policymakers and vendors, the gap is not a lack of models but a lack of implementation evidence, interoperability, and disaggregated reporting, especially for rural and lower-resource settings that the global burden data show are most exposed."),

    ("h1", "References"),
    ("ref", "American Dental Association, Health Policy Institute. (2026, July). Dentists use AI to make appointments more efficient, but draw the line at clinical decision making (HPI Perspectives). https://www.ada.org/resources/research/health-policy-institute/dental-practice-research/dentists-ai-usage-and-attitudes"),
    ("ref", "Ammar, N., & Kühnisch, J. (2024). Diagnostic performance of artificial intelligence-aided caries detection on bitewing radiographs: A systematic review and meta-analysis. Japanese Dental Science Review, 60, 128-136. https://doi.org/10.1016/j.jdsr.2024.02.001"),
    ("ref", "Arzani, S., Karimi, A., Iranmanesh, P., Yazdi, M., Sabeti, M. A., Nekoofar, M. H., Kolahi, J., Bang, H., & Dummer, P. M. H. (2025). Examining the diagnostic accuracy of artificial intelligence for detecting dental caries across a range of imaging modalities: An umbrella review with meta-analysis. PLoS ONE, 20, e0329986. https://doi.org/10.1371/journal.pone.0329986"),
    ("ref", "European Commission, Medical Device Coordination Group. (2025). Medical devices and artificial intelligence: MDCG 2025-6 guidance document. https://health.ec.europa.eu/system/files/2025-06/mdcg_2025-6_en.pdf"),
    ("ref", "European Parliament and Council of the European Union. (2024). Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). Official Journal of the European Union, L 2024/1689. https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
    ("ref", "Hassan, M., Kushniruk, A., & Borycki, E. (2024). Barriers to and facilitators of artificial intelligence adoption in health care: Scoping review. JMIR Human Factors, 11, e48633. https://doi.org/10.2196/48633"),
    ("ref", "Mueller, A., Mertens, S. M., Göstemeyer, G., Krois, J., & Schwendicke, F. (2021). Barriers and enablers for artificial intelligence in dental diagnostics: A qualitative study. Journal of Clinical Medicine, 10(8), 1612. https://doi.org/10.3390/jcm10081612"),
    ("ref", "Parthasarathy, P. R., Patil, S. R., Dawasaz, A. A., Baig, F. A. H., & Karobari, M. I. (2024). Unlocking the potential: Investigating dental practitioners' willingness to embrace artificial intelligence in dental practice. Cureus, 16(2), e55107. https://doi.org/10.7759/cureus.55107"),
    ("ref", "Retzlaff, M., Hollborn, H., Omara, M., & Schierz, O. (2026). An exploratory survey of barriers and enablers of AI adoption in rural and urban dental practices in Mecklenburg-Western Pomerania, Germany. Scientific Reports, 16, 24705. https://doi.org/10.1038/s41598-026-59505-8"),
    ("ref", "Sunbit. (2024). The state of dental (2024 ed.). https://sunbit.com/wp-content/uploads/2024/01/The-State-of-Dental-Report-2024-4.pdf"),
    ("ref", "World Health Organization. (2022). Global oral health status report: Towards universal health coverage for oral health by 2030. https://www.who.int/publications/i/item/9789240061484"),
]

TABLE_BLOCKS = [b for b in BLOCKS if b[0] == "table"]
TABLE = TABLE_BLOCKS[0][1]


def body_words():
    total = 0
    for kind, payload in BLOCKS:
        if kind == "p":
            total += len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—/.]*", payload))
        elif kind == "bullet":
            for item in payload:
                total += len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—/.]*", item))
    return total


def md_escape(text):
    return text.replace("|", "\\|")


def write_markdown(path):
    lines = []
    for kind, payload in BLOCKS:
        if kind == "title":
            lines.append(f"# {payload}\n")
        elif kind == "subtitle":
            lines.append(f"*{payload}*\n")
        elif kind == "meta":
            lines.append(f"{payload}\n")
        elif kind == "rule":
            lines.append("---\n")
        elif kind == "h1":
            lines.append(f"\n## {payload}\n")
        elif kind == "h2":
            lines.append(f"\n### {payload}\n")
        elif kind == "p":
            lines.append(f"{payload}\n")
        elif kind == "ref":
            lines.append(f"- {payload}\n")
        elif kind == "table":
            lines.append("**Table 1. Adoption-barrier taxonomy for independent and small dental practices.**\n")
            lines.append("| " + " | ".join(payload["header"]) + " |")
            lines.append("|" + "|".join(["---"] * len(payload["header"])) + "|")
            for row in payload["rows"]:
                lines.append("| " + " | ".join(md_escape(c) for c in row) + " |")
            lines.append("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines).strip() + "\n")


# ---------- PDF styles ----------

styles = getSampleStyleSheet()

DARK = colors.HexColor("#12324f")
ACCENT = colors.HexColor("#1f5f8b")
LIGHT = colors.HexColor("#eaf1f7")
GREY = colors.HexColor("#5b6770")

title_style = ParagraphStyle(
    "TitleX", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=19,
    leading=23, textColor=DARK, alignment=TA_LEFT, spaceAfter=4, borderPadding=0,
)
subtitle_style = ParagraphStyle(
    "SubtitleX", parent=styles["Normal"], fontName="Helvetica-Oblique", fontSize=11.5,
    leading=14.5, textColor=ACCENT, alignment=TA_LEFT, spaceAfter=6,
)
meta_style = ParagraphStyle(
    "MetaX", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2,
    leading=10.5, textColor=GREY, alignment=TA_LEFT, spaceAfter=2,
)
h1_style = ParagraphStyle(
    "H1X", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=13.2,
    leading=16, textColor=DARK, spaceBefore=12, spaceAfter=5, keepWithNext=True,
)
h2_style = ParagraphStyle(
    "H2X", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10.6,
    leading=13, textColor=ACCENT, spaceBefore=8, spaceAfter=3, keepWithNext=True,
)
p_style = ParagraphStyle(
    "BodyX", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.4,
    leading=12.4, alignment=TA_JUSTIFY, spaceAfter=5.5,
)
ref_style = ParagraphStyle(
    "RefX", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.4,
    leading=10.8, alignment=TA_LEFT, spaceAfter=4, leftIndent=12, firstLineIndent=-12,
)
table_cell = ParagraphStyle(
    "CellX", parent=styles["BodyText"], fontName="Helvetica", fontSize=7.05,
    leading=8.7, alignment=TA_LEFT, spaceAfter=0,
)
table_header = ParagraphStyle(
    "HeadX", parent=table_cell, fontName="Helvetica-Bold", textColor=colors.white,
)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#c9d4dc"))
    canvas.setLineWidth(0.5)
    canvas.line(doc.leftMargin, 0.62 * inch, letter[0] - doc.rightMargin, 0.62 * inch)
    canvas.setFont("Helvetica", 7.4)
    canvas.setFillColor(GREY)
    canvas.drawString(doc.leftMargin, 0.45 * inch, "AI-assisted diagnostic tools in independent dental-practice networks  |  Research report  |  4 December 2026")
    canvas.drawRightString(letter[0] - doc.rightMargin, 0.45 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf(path):
    doc = SimpleDocTemplate(
        path, pagesize=letter,
        leftMargin=0.72 * inch, rightMargin=0.72 * inch,
        topMargin=0.68 * inch, bottomMargin=0.82 * inch,
        title="AI-Assisted Diagnostic Tools in Independent Dental-Practice Networks",
        author="Bountix research desk",
        subject="Research report on AI diagnostic-tool adoption in independent dental practices",
    )
    story = []

    for kind, payload in BLOCKS:
        if kind == "title":
            story.append(Paragraph(payload, title_style))
        elif kind == "subtitle":
            story.append(Paragraph(payload, subtitle_style))
        elif kind == "meta":
            story.append(Paragraph(payload, meta_style))
        elif kind == "rule":
            story.append(Spacer(1, 4))
            story.append(Table([[""]], colWidths=[7.06 * inch], rowHeights=[2],
                              style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCENT)])))
            story.append(Spacer(1, 6))
        elif kind == "h1":
            story.append(Paragraph(payload, h1_style))
        elif kind == "h2":
            story.append(Paragraph(payload, h2_style))
        elif kind == "p":
            story.append(Paragraph(payload, p_style))
        elif kind == "ref":
            story.append(Paragraph(payload, ref_style))
        elif kind == "table":
            header = [Paragraph(c, table_header) for c in payload["header"]]
            rows = [[Paragraph(c, table_cell) for c in row] for row in payload["rows"]]
            data = [header] + rows
            tbl = Table(data, colWidths=payload["widths"], repeatRows=1, hAlign="LEFT")
            tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), DARK),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#aebec9")),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 3.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
            ]))
            story.append(Spacer(1, 4))
            story.append(tbl)
            story.append(Spacer(1, 6))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
    write_markdown(OUT_MD)
    build_pdf(OUT_PDF)
    print("markdown words:", len(re.findall(r"\S+", open(OUT_MD, encoding="utf-8").read())))
    print("body words:", body_words())
    print("pdf:", OUT_PDF)