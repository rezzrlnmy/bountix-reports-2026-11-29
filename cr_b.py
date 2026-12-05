"""Section 4 thematic findings and Section 5 case inventory tables."""
from reportlab.platypus import PageBreak, Spacer
from report_lib import P, H1, H2, H3, SP, make_table, caption
from content_lib import STYLES
from figures import figure_2


def themes():
    out = [H1("4. Thematic findings")]
    out.append(P(
        "The cases are not independent observations of a single intervention; they are readings of different "
        "politics, laws and bureaucracies. Cross-cutting patterns are therefore tendencies, not causal effects. "
        "This section groups the evidence by function, from architecture to measurement."))

    out.append(H2("4.1 Architecture, data models and the limits of the ledger"))
    out.append(P(
        "The reviewed applications fall into three technical patterns. The first anchors hashes or document "
        "fingerprints on a permissioned ledger while the authoritative record remains in a conventional registry "
        "database. The second replicates records across a small consortium of known institutions. The third uses "
        "smart contracts to automate a workflow, such as a transfer condition or a payment release, while a "
        "separate registry maintains legal effect. Saari et al. (2022) reviewed 26 real-estate blockchain "
        "applications, 25 of them land administration, and found most to be hybrid, small-scale and designed "
        "for a specific function rather than for an end-to-end registry. This is consistent with the operational "
        "accounts in the cases: the ledger is a trust layer, not the registry."))
    out.append(P(
        "The distinction between anchoring and full replication matters for cost and privacy. Anchoring stores a "
        "short cryptographic digest and leaves personal data, parcel geometry and transaction details in a "
        "controlled database. Full replication puts more data on the network, which raises data-protection, "
        "bandwidth and retention problems. Public or permissionless ledgers add independent verification but "
        "are generally poor fits for high-volume, low-value transactions and for data that must be corrected or "
        "deleted. In a land registry, errors must be correctable and rights may be renegotiated; immutability "
        "is a feature only for the audit trail, not for the underlying fact."))
    out.append(P(
        "Performance claims in the literature are often about a single transaction, not a registry. Lazuashvili "
        "et al. (2019) report that a permissioned ledger reduced the time for a digital signature from four days "
        "to about ten minutes in the Georgia context, but that this was one component of a wider process. The "
        "same study finds no cost-efficiency metrics and no evidence that the ledger displaced the existing "
        "system. A ten-minute signature is not a one-day title transfer unless every preceding and following step "
        "is also fast. This distinction between a component and an end-to-end outcome recurs in every case."))

    out.append(H2("4.2 Legal recognition: the precondition that is usually ignored"))
    out.append(P(
        "A land record has legal effect only if the law gives it effect. Electronic-signature and "
        "electronic-records statutes can make a digital document admissible and give it presumption of "
        "authenticity, but they rarely settle what a registry must prove, who bears the burden in a dispute, or "
        "what happens when two records conflict. Turkey's conceptual model made the state's responsibility for "
        "data accuracy and the consequences of error central; without that allocation, a blockchain registry "
        "shifts risk to citizens rather than removing it (Gedik and Ercan, 2026). Sri Lanka's study likewise "
        "concluded that a distributed ledger could support coordination among regional land registries, but that "
        "legal recognition and data standards had to come first (Fernando and Ranasinghe, 2019)."))
    out.append(P(
        "Smart contracts introduce a further gap. A contract can execute a payment or transfer a hash when a "
        "condition is met, but it cannot determine whether the underlying transfer was lawful, whether the "
        "seller had capacity, or whether a customary or informal interest was respected. In Latin American "
        "contexts, post-conflict and informal formalization involve legitimacy, gender and community consent, "
        "not just data entry. The Andean examples and Colombia's National Land Agency work are therefore better "
        "understood as formalization and identity projects with a ledger component than as blockchain "
        "projects that might formalize land."))
    out.append(P(
        "The practical rule is that legal recognition must be specified before procurement: which registry is "
        "authoritative; how e-signatures are verified; how errors are corrected and who bears cost; how "
        "third parties can rely on the record; and how disputes reach a court or tribunal. If those questions "
        "are unanswered, a technically successful pilot can produce a system that is operationally impressive "
        "and legally inert."))

    out.append(H2("4.3 Governance, procurement and institutional mandate"))
    out.append(P(
        "Most pilots are sponsored by a ministry, an agency or an international organization. Sponsorship "
        "matters because it determines who can mandate data sharing, who can fund operation, and who can "
        "declare the pilot successful. The cases show a recurring handover problem: the project is funded to "
        "pilot, but the operating institution is not funded or mandated to run the service. Rwanda's "
        "arrangement with Medici Land Governance was structured as a one-year memorandum with six-month "
        "extensions, which is appropriate for a proof of concept but leaves long-term ownership to "
        "renegotiation (Medici, 2018a). Zambia's Lusaka arrangement included a revenue-share mechanism, which "
        "can align incentives but also creates a dependency on transaction volume (Medici, 2019)."))
    out.append(P(
        "Procurement is where many pilots fail quietly. A procurement designed for a pilot can reward a "
        "demonstration rather than an operable system; a specification that does not name the legal authority "
        "can produce a tool that no one is obliged to use; and a single-vendor solution can create a lock-in "
        "that makes the ledger, let alone the registry, difficult to replace. The cases with the clearest "
        "operational progress - Rwanda, Telangana and Georgia - combined a named institutional mandate with a "
        "defined service model. The cases that stopped often had a mandate on paper but no operational owner."))
    out.append(P(
        "Political economy is part of the same problem. A new registry can reduce the discretion of officials "
        "who benefit from the status quo, and it can create new opportunities for rent-seeking at the interface "
        "between digital and paper records. Transparency tools do not eliminate that risk; they relocate it. "
        "Independent audit, published procurement criteria and a credible correction process are therefore "
        "governance requirements, not add-ons."))

    out.append(H2("4.4 Trust, inclusion and data sovereignty"))
    out.append(P(
        "Land records are not neutral descriptions of space; they are instruments of legitimacy. In contexts "
        "with customary tenure, informal settlements, communal grazing or high female landlessness, a digital "
        "registry can formalize some rights and erase others. FIAN's (2020) case studies in Brazil, Indonesia, "
        "Georgia, India and Rwanda argue that digital land tools can bypass or override local claims and "
        "must be assessed against the right to land and food, not only against efficiency. Jutel (2021) makes "
        "a related point for the Pacific: centralized ledgers in small island states can concentrate data "
        "control and create new dependencies, and the benefits of a shared ledger must be weighed against "
        "local governance and data sovereignty."))
    out.append(P(
        "Identity is the hinge. Biometric and digital-identity systems can reduce impersonation and duplicate "
        "records, but they also create exclusion for people whose documents, bodies or locations do not fit "
        "the enrolment standard, and they raise privacy and surveillance questions. Rwanda's use of biodata "
        "and public key infrastructure is a design strength for fraud reduction and a design risk for "
        "exclusion and data security. The cases that made progress generally paired identity with an "
        "exception-handling process and a channel for correcting errors."))
    out.append(P(
        "Immutability cuts both ways. It strengthens audit trails and makes retroactive alteration harder, but "
        "it complicates correction of factual errors, de-duplication and the removal of data that the law says "
        "must be deleted. A well-designed system therefore separates the immutable hash or log from the mutable "
        "record, with a governed process for the latter. Designs that store everything immutably, or that treat "
        "correction as an exception, tend to create trust problems later."))

    out.append(H2("4.5 Financing, maintenance and the lifecycle gap"))
    out.append(P(
        "Most land-registry projects in the review were funded for a defined pilot period, not for the decades "
        "required to maintain a cadastre. Development finance can cover design, pilot and training, but the "
        "recurring costs of hosting, security, identity integration, support, staff and legal updating are "
        "often outside the pilot budget. The World Bank's Digital Progress and Trends Report 2023 provides "
        "context on the connectivity inequality that shapes operating costs: fixed broadband access was "
        "estimated at about 38% of the population in high-income economies, 31% in upper-middle-income "
        "economies, 4% in lower-middle-income economies and close to zero in low-income economies in 2022 "
        "(World Bank, 2023). A registry that assumes reliable connectivity, modern devices and continuous "
        "power must either fund those inputs or design for offline and shared-device use."))
    out.append(P(
        "Cost claims in the cases are not comparable. Georgia's reported registry cost of about 0.1% of property "
        "value (Faku and Amadi-Echendu, 2026, citing Shang and Price, 2019) is a cost of registration, not "
        "the cost of the blockchain layer, and it should not be read as a transaction-cost benchmark. Most "
        "projects do not publish a cost per transaction, a cost per record or a total cost of ownership. That "
        "absence is itself a finding: without lifecycle costing, governments cannot compare a blockchain "
        "approach with a conventional modernisation programme, and donors cannot judge whether a pilot has "
        "created an asset or a liability."))
    out.append(P(
        "The financing lesson is to fund the registry, not the ledger. A defensible budget separates one-off "
        "costs (design, survey, legal reform, procurement), recurrent costs (hosting, security, support, staff) "
        "and transaction costs (devices, connectivity, fees). If the recurring and transaction costs are not "
        "covered by a named budget line, the project should be scaled only to the service that can be "
        "maintained."))

    out.append(H2("4.6 Measuring outcomes: from outputs to results"))
    out.append(P(
        "The literature frequently reports outputs: records anchored, users registered, transactions processed, "
        "features demonstrated. These are necessary but they do not answer whether land access, transactions "
        "or disputes improved. A credible evaluation needs a baseline before the intervention, a comparison "
        "group or a credible counterfactual, and pre-specified measures of time, cost, accuracy, disputes and "
        "inclusion. Without those elements, a short registration time may reflect a simpler transaction, a "
        "different population or a process change that would have occurred anyway."))
    out.append(P(
        "The cases illustrate the attribution problem. Georgia's four-day end-to-end registration and ten-minute "
        "signature are real reported figures, but the system combined a new ledger with digital workflows, "
        "online applications and a revised legal process; the ten-minute figure covers only the signature step "
        "(Lazuashvili et al., 2019; Shang and Price, 2019). Rwanda's reported growth in registered parcels and "
        "titles describes a broader titling and records modernisation programme, not the blockchain pilot alone; "
        "the MediC case reports a pilot of 50,000 properties out of a larger national programme, and the "
        "programme's headline figures should not be attributed to the ledger (Hughes, 2022). Zambia's target of "
        "250,000 titles and its initial survey of 50,000 properties are planning and pilot numbers, not "
        "national results (Medici, 2019)."))
    out.append(P(
        "Table 2 sets out an indicator set that is simple enough for a pilot and rigorous enough to support a "
        "scale decision. The key discipline is to define the measure before the pilot, collect it in the same "
        "way in the comparison area, and publish it whether the result is positive or negative."))
    out.append(make_table([
        ["Indicator", "What it measures", "Data source", "Common pitfall"],
        ["Median time, contract to title", "End-to-end process speed", "Registry system logs; independent observation", "Selecting simple transactions or excluding office hours"],
        ["Citizen-borne cost per transaction", "Who pays for the service", "Fee schedules; field payment data", "Counting only official fees, not devices or travel"],
        ["Data accuracy after correction", "Quality of the underlying record", "Audit sample; correction logs", "Measuring entries at input, not verified accuracy"],
        ["Time to resolve a dispute", "Effectiveness of the legal route", "Court or tribunal records; case notes", "Excluding informal or customary dispute resolution"],
        ["Adoption and retention", "Whether people use and keep the service", "Service analytics; user panel", "Counting registrations, not active use"],
        ["Inclusion disaggregation", "Who is excluded", "Enrolment and transaction data by sex, geography, tenure type", "Reporting averages that hide the excluded group"],
    ], [96, 118, 130, 146]))
    out.append(caption("Table 2. Proposed outcome-indicator set for a land-registry pilot. Author's construction; indicators are proposed, not a standard used by any single case."))
    out.append(PageBreak())
    return out


def case_inventory():
    out: list = [H1("5. Case summaries and evidence")]
    out.append(H2("5.1 How to read the cases"))
    out.append(P(
        "Table 3 inventories the thirteen case entries and their evidence grade. Table 4 maps each case to the "
        "barrier and enabler codes used in Section 4 and identifies the primary barrier and enabler. The "
        "codes are applied to the documentary record, not to the project's own description: an announcement "
        "that a ledger will improve transparency earns E2 but not E7, because no independent evaluation exists. "
        "The case readings that follow give the evidence behind each row and the strongest critical objection "
        "to the project's account."))
    out.append(make_table([
        ["#", "Case and place", "Phase / date", "Architecture and function", "Grade"],
        ["1", "Rwanda Ubutaka; Gasabo District and national rollout", "Launched April 2021; pilot in 15 sectors", "Permissioned/hybrid public ledger; biodata and PKI; integrated with Irembo, LAIS and NIDA; voluntary sale workflow", "B"],
        ["2", "Telangana, India: Shamshabad land records pilot", "2016-2018 pilot; state programme continues", "Permissioned ledger pilot; smart-contract workflow; linked to state land records", "B"],
        ["3", "Andhra Pradesh and Haryana, India", "2016-2019 proposals and pilots", "Permissioned ledger pilots; document anchoring and transfer workflows", "C/D"],
        ["4", "Colombia: National Land Agency (ANT) prototype", "2018-2020", "Ethereum-based smart-contract prototype; document and transaction recording", "C"],
        ["5", "Brazil: municipal property-registration pilots", "2018-2020", "Permissioned/hybrid pilots; object-storage protocol and smart contracts", "C/D"],
        ["6", "Andean region: Peru, Paraguay, Bolivia (IDB technical cooperation)", "2019", "Proof-of-concept portfolio; document anchoring and transfer recording", "D"],
        ["7", "Honduras: national land registry project", "Announced 2015; not delivered", "Proposed permissioned ledger for land records; no operating system", "D"],
        ["8", "Ghana: Bitland", "2010s-2010s; objectives never delivered", "Permissioned ledger pilots; titling and land use", "D"],
        ["9", "Fiji: customary land and TLTB prototype", "2017-2020", "Permissioned ledger prototype; customary-land records and boundary coordination", "C/D"],
        ["10", "Papua New Guinea: Finschhafen special economic zone", "2018 MOU; no registry deployment", "Proposed ledger for land records within an economic-zone authority", "D"],
        ["11", "Sri Lanka: Hyperledger land-records study", "2018-2019", "Design study and prototype; Hyperledger Fabric v1.2; regional registry integration", "C/D"],
        ["12", "Zambia: Lusaka titling and registry work", "MOU 22 May 2019; pilot from 2019", "Permissioned ledger; title verification and posting; planned 250,000 titles", "C"],
        ["13", "Georgia: National Agency for Public Registry (NAPR)", "2016-2018; national scale by 2019", "Permissioned ledger; 1.5 million titles anchored; end-to-end registration; add-on layer", "B/C"],
    ], [22, 104, 82, 210, 34], pad=2.6))
    out.append(caption("Table 3. Case inventory and evidence grades. Grades follow Table 1. B = official deployment or scale record; C = project/vendor/media claim; D = announcement, MOU, proposal or design. Combined grades reflect mixed evidence within a case."))
    out.append(make_table([
        ["#", "Case", "B codes", "E codes", "Primary barrier(s)", "Primary enabler(s)"],
        ["1", "Rwanda Ubutaka", "B2, B5, B6, B7", "E1, E2, E3, E4, E5, E6", "Data quality and inclusion; multi-stakeholder governance", "Identity and digital records; legal authority"],
        ["2", "Telangana", "B2, B4, B5, B6", "E1, E2, E4, E5", "Data quality; interoperability with state systems", "Problem definition; procurement and governance"],
        ["3", "Andhra Pradesh / Haryana", "B2, B4, B5, B6", "E1, E2, E4", "Data quality; standards and interoperability", "Identity and records; problem definition"],
        ["4", "Colombia ANT", "B2, B3, B5, B6", "E1, E2, E4", "Data quality; financing and formalization legitimacy", "Identity and records; problem definition"],
        ["5", "Brazil", "B2, B3, B4, B6", "E1, E2, E4, E5", "Data quality; cost and municipal capacity", "Identity and records; procurement and governance"],
        ["6", "Andean portfolio", "B2, B4, B5, B6", "E1, E2, E4", "Data quality; governance and formalization legitimacy", "Problem definition; identity and records"],
        ["7", "Honduras", "B1, B2, B3, B6", "E1, E2", "Political economy and procurement; data quality", "Problem definition; identity and records"],
        ["8", "Ghana Bitland", "B3, B5, B6", "E2", "Financing and delivery capacity; political economy", "Problem definition only"],
        ["9", "Fiji", "B2, B3, B5, B6", "E1, E2, E3, E4, E5", "Data quality; cost and customary-legitimacy complexity", "Identity and records; legal authority"],
        ["10", "Papua New Guinea", "B1, B2, B3, B6", "E2, E3", "Legal recognition; financing and scope", "Problem definition; legal authority on paper"],
        ["11", "Sri Lanka", "B1, B2, B4, B6", "E1, E2, E4", "Legal recognition; data quality and standards", "Problem definition; procurement and governance"],
        ["12", "Zambia", "B2, B3, B6, B7", "E1, E2, E4, E6", "Data quality; financing and vendor dependency", "Identity and records; procurement and governance"],
        ["13", "Georgia", "B1, B4, B7", "E1, E2, E3, E4, E6", "Legal integration of the ledger; interoperability and privacy", "Identity and records; procurement and governance"],
    ], [20, 78, 70, 88, 126, 118], pad=2.6))
    out.append(caption("Table 4. Original case-to-code matrix. Codes: B1 legal recognition; B2 institutional capacity and data quality; B3 cost and financing; B4 interoperability and standards; B5 skills, literacy and inclusion; B6 governance, procurement and political economy; B7 trust, privacy and data ownership. E1 identity and records; E2 problem definition and scope; E3 legal authority; E4 procurement and governance; E5 skills, connectivity and inclusion; E6 sustainable financing and maintenance; E7 independent monitoring and evaluation. Author's coding from the sources cited in Sections 5 and 6."))
    out.append(figure_2())
    out.append(PageBreak())
    return out