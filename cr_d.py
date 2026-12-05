"""Sections 6-9 and references."""
from reportlab.platypus import PageBreak, Spacer
from report_lib import H1, H2, H3, P, make_table, caption, SP
from figures import figure_3


def synthesis():
    out: list = [H1("6. Cross-case synthesis")]
    out.append(H2("6.1 The stage pattern"))
    out.append(P(
        "The thirteen entries do not form a continuum of success. One is national in scope (Georgia); three are "
        "bounded pilots (Rwanda, Telangana and Zambia); six are prototypes or proofs of concept (Andhra Pradesh "
        "and Haryana, Colombia, Brazil, the Andean technical cooperation, Fiji and Sri Lanka); one is an "
        "announcement-only agreement (Papua New Guinea); and two were never delivered (Honduras and Ghana). "
        "The distribution is the headline: the field is dominated by pre-deployment work, and the number of "
        "cases with an independent outcome evaluation is zero. That is not a reason to dismiss the technology. "
        "It is a reason to change how success is measured and reported."))
    out.append(H2("6.2 What separates advancement"))
    out.append(P(
        "Four conditions recur among the projects that reached a pilot or national scale. First, a functioning "
        "records or identity base: data exist, even if imperfect, and someone is accountable for them. Second, "
        "legal authority: a law or regulation recognises the electronic record, the signature and the registry's "
        "authoritative role. Third, an operational owner: a named institution with a service model, staffing "
        "and a budget beyond the pilot. Fourth, procurement and evaluation discipline: a specification that "
        "requires an operable system, a baseline, and published results."))
    out.append(P(
        "Rwanda has the first, a credible version of the second and a partial version of the third, with "
        "evaluation still weak. Telangana has the first and a narrow version of the second. Georgia has all "
        "four at scale, supported by a national legal and administrative reform programme. Honduras and Ghana "
        "had announcements but weak authority, ownership and evaluation. Papua New Guinea had a mandate-shaped "
        "document but not a registry. The pattern is consistent with the literature's emphasis on non-"
        "technological barriers (Allessie and Sobolewski, 2020; Graglia and Mellon, 2018)."))
    out.append(H2("6.3 What does not predict advancement"))
    out.append(P(
        "Technology novelty, the number of stakeholders, the size of an announcement, donor interest and the "
        "use of the word 'decentralised' do not predict advancement. Some projects with strong technical "
        "designs stalled (Fiji and Sri Lanka); some with comparatively modest designs scaled (Georgia). The "
        "difference is institutional: who is accountable, who pays, who can correct an error, and who measures "
        "the result. A useful corollary is that 'blockchain' is a poor predictor of success and a poor "
        "substitute for a delivery plan."))
    out.append(H2("6.4 Implications for policy and practice"))
    out.append(P(
        "For policy, the evidence base cannot support nationwide claims about blockchain land registries. It "
        "can support a narrower claim: a ledger can be a useful audit and sharing layer where the surrounding "
        "registry is capable, legally recognised and funded. For practice, the four gates in Section 7 convert "
        "this into stop rules. For research, the priority is not another proof of concept but independent "
        "evaluation with a baseline, a comparison group, cost accounting and disaggregated inclusion data. A "
        "shared evaluation protocol would do more for the field than another announcement."))
    out.append(PageBreak())
    return out


def framework_section():
    out: list = [H1("7. A decision framework for practitioners")]
    out.append(H2("7.1 Design principles"))
    for txt in [
        "<b>Start with the problem and the existing registry.</b> Describe the transaction, the failure and the "
        "stakeholders before choosing a technology. If the current system can deliver the service with process "
        "reform, that may be the better investment.",
        "<b>Use the least trust-requiring technology that solves the trust problem.</b> A permissioned ledger, "
        "a conventional database with audit trails and digital signatures, or a hybrid may each be sufficient. "
        "The question is not 'blockchain or not' but 'what must be tamper-evident, shared or verifiable?'",
        "<b>Data before ledger.</b> Identity, parcel geometry, ownership history and correction rules come first. "
        "A ledger of bad data is a reliable record of a bad answer.",
        "<b>Legal recognition before scale.</b> Settle which registry is authoritative, how errors are corrected, "
        "who bears liability and how third parties rely on the record.",
        "<b>Fund the lifecycle, not the pilot.</b> Budget for hosting, security, support, staff, legal updating "
        "and user assistance from the first year.",
        "<b>Evaluate with a baseline and publish the result.</b> Include a comparison group where feasible, "
        "pre-specify indicators, and report negative or null findings.",
        "<b>Design for exit.</b> The ledger should be replaceable; the service should not become a hostage to a "
        "vendor or a consensus rule.",
    ]:
        out.append(P(txt, "bullet"))
    out.append(H2("7.2 The four gates"))
    out.append(P(
        "The gates are sequential and each has a stop rule. A project that fails a gate should either fix the "
        "precondition or use a conventional approach. The gates are deliberately conservative: their purpose "
        "is to prevent scale before readiness, not to block all experimentation."))
    out.append(make_table([
        ["Gate", "Key question", "Evidence required", "Stop rule"],
        ["1. Problem and registry", "Is the problem documented, and is the existing registry functional?", "Transaction analysis; baseline data; process map; user interviews", "No: fix the registry and the process first."],
        ["2. Trust problem", "Would a conventional database plus governance reform fail?", "Comparison of trust failures; threat model; cost comparison", "No: use the conventional system with stronger audit and access control."],
        ["3. Legal and data readiness", "Is legal recognition and data quality ready?", "Legal opinion; e-signature and evidence rules; correction policy; data-quality audit", "No: settle law and data before procurement."],
        ["4. Delivery and evaluation", "Is delivery funded, skilled and independently evaluated?", "Operating budget; staffing plan; procurement terms; evaluation protocol; exit plan", "No: do not scale. Fund maintenance and a baseline evaluation."],
    ], [70, 120, 160, 140], pad=3))
    out.append(caption("Table 5. Four-gate decision framework. Author's construction; the gates draw on the readiness model in Section 3 and the case evidence in Section 5."))
    out.append(Spacer(1, 4))
    out.append(figure_3())
    out.append(caption("Figure 3. Decision flow. Each gate has a stop rule; the final box describes the scaled pilot condition. Author's construction."))
    out.append(H2("7.3 Scoring instrument"))
    out.append(P(
        "The gates can be made comparative with a six-criterion score. Each criterion is rated 1-5, multiplied "
        "by its weight, and summed to a score out of 100. The weights reflect the evidence: data and legal "
        "authority carry the most weight, because they are the preconditions most often missing."))
    out.append(make_table([
        ["Criterion", "Weight", "What a 5 looks like", "What a 1 looks like"],
        ["Problem definition", "15%", "Documented transaction, failure and user needs; baseline agreed", "No clear problem; technology-led brief"],
        ["Identity and data quality", "20%", "Verified identities; accurate, complete parcel and ownership data; correction process", "Unknown data quality; no correction route"],
        ["Legal authority", "20%", "Statute or regulation recognises the record, signature and registry", "Legal effect unresolved"],
        ["Delivery and procurement", "20%", "Named operator; open specification; funded operations; exit plan", "Pilot-only contract; no operating owner"],
        ["Financing and maintenance", "15%", "Multi-year budget for hosting, support, staff and security", "One-off donor funding only"],
        ["Evaluation and inclusion", "10%", "Pre-registered baseline, comparison, disaggregated results", "No evaluation or disaggregation"],
    ], [110, 46, 176, 158], pad=3))
    out.append(caption("Table 6. Scoring instrument for comparing land-registry proposals. Weights and anchors are the author's design, not a standard issued by any agency."))
    out.append(P(
        "A weighted score below 3.5 is a signal to stop or redesign, not necessarily a prohibition. The score "
        "should be reviewed after the baseline, not only at the start. In the cases reviewed, Rwanda would "
        "score relatively well on identity and data, legal authority and problem definition, but lower on "
        "evaluation and lifecycle clarity. Honduras would score low across most criteria. Papua New Guinea "
        "would score low on legal authority and financing. These are illustrative applications of the "
        "instrument, not official assessments."))
    out.append(H2("7.4 Implementation sequence and indicators"))
    out.append(P(
        "A defensible sequence runs in three phases. Phase one (zero to six months) establishes the baseline, "
        "the legal position, the data audit and the service model; it may produce no blockchain work at all. "
        "Phase two (six to eighteen months) runs a bounded pilot with a comparison area, a pre-registered "
        "evaluation and an operating budget. Phase three (eighteen months and beyond) scales by service, not "
        "by geography, and ties each expansion to measured results. Indicators should include median time from "
        "contract to title, citizen-borne cost per transaction, data accuracy after correction, dispute "
        "resolution time, adoption and retention, and disaggregated inclusion by sex, geography and tenure "
        "type. Outputs such as records anchored are reported alongside, not instead of, these measures."))
    out.append(PageBreak())
    return out


def limitations():
    out: list = [H1("8. Limitations and research agenda")]
    out.append(P(
        "This review has four main limitations. It is English-language, so projects documented only in other "
        "languages are under-represented. It relies on public sources and cannot verify procurement files, "
        "internal evaluations or unpublished data. Publication bias favours pilots and positive findings; "
        "cancelled projects are often documented only in news reports. And the coding of barriers and "
        "enablers is analytical: a code records that a factor was present or relevant, not that it caused the "
        "outcome."))
    out.append(P(
        "The research agenda should therefore prioritise independent, pre-registered evaluations with baselines, "
        "comparison groups and lifecycle costing; longitudinal studies of adoption, dispute and inclusion; "
        "legal research on the enforceability of smart contracts and electronic records in specific "
        "jurisdictions; and disaggregated evidence on women, informal and communal landholders. Comparative "
        "studies of conventional modernisation programmes without a ledger are needed as well, because the "
        "relevant question is not whether blockchain works in the abstract but whether it outperforms the "
        "best available alternative."))
    out.append(PageBreak())
    return out


def conclusions():
    out: list = [H1("9. Conclusions and recommendations")]
    out.append(H2("9.1 Conclusions"))
    for txt in [
        "Blockchain land registry activity is real but mostly pre-deployment. One case is national, three are "
        "bounded pilots, six are prototypes or proofs of concept, one is an announcement-only agreement, and "
        "two were never delivered. No case met the highest evidence grade.",
        "The technology is rarely the binding constraint. Projects that advanced had functioning records or "
        "identity, legal recognition, an operational owner and funded maintenance. Projects that stalled were "
        "held back by one of those foundations, or by political continuity.",
        "Claims of speed and cost are real in some cases but are not independent evaluations. Georgia's "
        "four-day registration and ten-minute signature are useful reported figures, but the ledger was an "
        "add-on and no cost-efficiency metrics were identified. Rwanda's and Zambia's figures are programme "
        "targets or broader records modernisation results, not pilot outcomes.",
        "Inclusion, legality and data quality are design issues, not implementation details. Customary land, "
        "female tenure, informal settlements and data sovereignty require explicit legal and social design; a "
        "ledger can formalise some rights and erase others.",
        "The evidence base is too thin for nationwide claims. It is too thin, rather than negative, to rule "
        "out useful applications. The correct conclusion is conditional and narrow: blockchain can improve "
        "the integrity and auditability of land records where institutions are already capable, and it is "
        "unlikely to compensate for their absence.",
    ]:
        out.append(P(txt, "bullet"))
    out.append(H2("9.2 Recommendations"))
    out.append(P("<b>For governments.</b> (1) Treat blockchain as one component of a registry modernisation "
                 "programme, with a published baseline and a comparison area. (2) Settle legal recognition for "
                 "electronic records, signatures and correction before procurement. (3) Require a lifecycle "
                 "budget and an operating owner, and phase scale by service. (4) Publish results, including "
                 "null findings, and retain an exit option."))
    out.append(P("<b>For donors and development agencies.</b> (5) Fund independent evaluation, data protection "
                 "and maintenance, not only pilots; require cost accounting and a baseline as conditions of "
                 "support. (6) Support shared evaluation protocols and comparative studies of conventional "
                 "alternatives, so that the field can learn from failures as well as successes."))
    out.append(P("<b>For implementers and vendors.</b> (7) Be explicit about what the ledger does and does not "
                 "do; separate the immutable log from the mutable record; document data quality and legal "
                 "dependencies; and design for interoperability and exit. (8) Avoid success metrics based on "
                 "announcements, records anchored or users trained; measure time, cost, accuracy, disputes, "
                 "adoption and inclusion."))
    out.append(P("<b>For researchers.</b> (9) Conduct independent evaluations with pre-registered indicators, "
                 "longitudinal follow-up and disaggregated inclusion data. (10) Study the counterfactual: "
                 "conventional modernisation without a ledger, and simpler audit or database designs."))
    out.append(H2("9.3 Closing assessment"))
    out.append(P(
        "The interest in blockchain for land registry is understandable: land is where trust is most "
        "consequential, and records are where corruption is easiest. But trust is produced by institutions "
        "before it is produced by ledgers. A distributed ledger can make a good record harder to tamper with "
        "and easier to verify across institutions. It cannot make a bad record good, a disputed right clear, "
        "or an unfunded agency capable. The evidence supports a disciplined, conditional use: start with a "
        "documented problem, prove the trust problem, settle the law, fund the lifecycle, evaluate honestly, "
        "and scale only what works. That is a less exciting conclusion than the pilots' headlines, but it is "
        "the one the evidence supports."))
    out.append(PageBreak())
    return out


def references():
    out: list = [H1("References")]
    items = [
        "Allessie, D., & Sobolewski, M. (2020). Blockchain for digital government: An assessment of pioneering implementations in public services (JRC Research Report JRC115049). European Commission, Joint Research Centre.",
        "Asian Development Bank (2018). Developing a blockchain-based land registry system for Fiji [presentation]. ADB Knowledge Events, 4 December 2018. https://events.development.asia/materials/20181204/developing-blockchain-based-land-registry-system-fiji",
        "Asian Development Bank (2020). Project 49049: Promoting Smart Systems in ADB's Future Cities Program - Technical Completion Report. Asian Development Bank. https://www.adb.org/sites/default/files/project-documents/49049/49049-001-tcr-en.pdf",
        "Buterin, V. (2014). Ethereum white paper. Ethereum Foundation.",
        "Carter, L., & Ubacht, J. (2018). Blockchain applications in government. Proceedings of the 19th Annual International Conference on Digital Government Research (dg.o '18), 1-4. Association for Computing Machinery.",
        "FIAN International (2020). Disruption or déjà vu? Digitalization and land governance (case studies: Brazil, Indonesia, Georgia, India and Rwanda). FIAN International.",
        "Faku, N., & Amadi-Echendu, A. (2026). The economic benefit of blockchain-based land registry for South Africa: A systematic literature review. South African Journal of Information Management, 28(1), a2002. https://doi.org/10.4102/sajim.v28i1.2002",
        "Fernando, D., & Ranasinghe, S. (2019). Permissioned distributed ledgers for land transactions: A case study. In C. Di Ciccio et al. (Eds.), Business Process Management: Blockchain and Central and Eastern Europe Forum (BPM 2019), Lecture Notes in Business Information Processing, vol. 361 (pp. 136-150). Springer. https://doi.org/10.1007/978-3-030-30429-4_10",
        "Gedik, Ü., & Ercan, O. (2026). Assessing blockchain integration in the Turkish land registry system: A conceptual model. Turkish Journal of Engineering, 10(3), 1034-1049. https://doi.org/10.31127/tuje.1895953",
        "Graglia, T., & Mellon, P. (2018). Opportunities for blockchain to support the delivery of development results. World Bank.",
        "Government of India (2016). Digital India Land Records Modernisation Programme (DILRMP): Guidelines and funding arrangement. Ministry of Rural Development, Government of India.",
        "Government of India (2025). Unstarred question No. 2572, Rajya Sabha, 5 August 2025: Whether blockchain-based digital land records are being implemented under DILRMP. Lok Sabha Secretariat, Sansad.in.",
        "Hübner, C. (2018). The digital future: More than just Bitcoin - The potential of blockchain technology, using the example of Latin America (KAS International Report 1/2018). Konrad-Adenauer-Stiftung.",
        "Hughes, A. K. (2022). Harnessing technology to advance citizen-centric land administration in Rwanda. African Journal on Land Policy and Geospatial Sciences, 5(2), 344-354. https://doi.org/10.48346/IMIST.PRSM/ajlp-gs.v5i2.31345",
        "Inter-American Development Bank (2019). Distributed ledger technology (blockchain): The future of land titling and registry (Technical Cooperation RG-T3356). Inter-American Development Bank. https://www.iadb.org/en/project/RG-T3356",
        "Jutel, A. (2021). Blockchain imperialism in the Pacific. Big Data & Society, 8(1). https://doi.org/10.1177/2053951720985249",
        "Katafono, F. (2019). Personal communication, 12 July, cited in Jutel (2021).",
        "Konashevych, O. (2020). Constraints and benefits of the blockchain use for real estate and property rights. Journal of Property, Planning and Environmental Law, 12(2), 109-127. https://doi.org/10.1108/JPPEL-12-2019-0061",
        "Lazuashvili, A., Norta, A., & Draheim, D. (2019). Integration of blockchain technology into a land registration system for immutable traceability: A case study of Georgia. In C. Di Ciccio et al. (Eds.), Business Process Management: Blockchain and Central and Eastern Europe Forum (BPM 2019), Lecture Notes in Business Information Processing, vol. 361 (pp. 219-233). Springer. https://doi.org/10.1007/978-3-030-30429-4_15",
        "Medici Land Governance (2018a). Memorandum of understanding with the Government of Rwanda, 1 November 2018 [press release].",
        "Medici Land Governance (2019). Memorandum of understanding with the Government of Zambia, 22 May 2019 [press release].",
        "Nakamoto, S. (2008). Bitcoin: A peer-to-peer electronic cash system.",
        "New America (2019). Evaluating the hype: The current potential of blockchain for land registries (T. Robustelli). New America.",
        "Paavo, J., Rodríguez-Puentes, R., & Chigbu, U. E. (2025). Practicality of blockchain technology for land registration: A Namibian case study. Land, 14(8), 1626. https://doi.org/10.3390/land14081626",
        "Roño, C. A. (2018). Digital land registry: A smart initiative for Suva, Fiji [presentation]. Asian Development Bank, 25 January 2018.",
        "Saari, A., Vimpari, J., & Junnila, S. (2022). Blockchain in real estate: Recent developments and empirical applications. Land Use Policy, 121, 106334. https://doi.org/10.1016/j.landusepol.2022.106334",
        "Shang, Q., & Price, A. (2019). A blockchain-based land titling project in the Republic of Georgia: Rebuilding public trust and lessons for future pilot projects. Innovations: Technology, Governance, Globalization, 12(3-4), 72-78. https://doi.org/10.1162/inov_a_00276",
        "Silvia, H. (2024). From Torrens to tokenization: The evolving role of blockchain in real estate. UCLA Journal of Law & Technology, 29(2), 55-133.",
        "Tillemann, T., Price, A., Tillemann-Dick, G., & Knight, A. (2019). The blueprint for blockchain and social innovation. Blockchain Trust Accelerator, New America.",
        "World Bank (2023). Digital progress and trends report 2023: Expanding digital opportunities. World Bank.",
        "Yli-Huumo, J., Ko, D., Choi, S., Park, S., & Sköld, M. (2016). Where are current blockchain research? A systematic literature review and future research agenda. PLOS ONE, 11(10), e0163477.",
        "Zheng, Z., Xie, S., Dai, H., Chen, X., & Wang, H. (2018). An overview of blockchain technology: Architecture, consensus, and future trends. 2017 IEEE International Congress on Big Data, 557-564.",
    ]
    for i, item in enumerate(items, 1):
        out.append(P(f"{i}. {item}", "small"))
    return out