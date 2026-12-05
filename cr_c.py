"""Section 5.2-5.13 case readings."""
from reportlab.platypus import PageBreak
from report_lib import H1, H2, P, SP


def cases():
    out: list = []
    out.append(H2("5.2 Rwanda: Ubutaka (Gasabo District and national rollout)"))
    out.append(P(
        "<b>What was built.</b> Ubutaka is the most complete service-oriented example in the review. It was "
        "launched in April 2021 and piloted in Gasabo District across 15 sectors, developed by the Rwanda Land "
        "Management and Use Authority (RLMUA), the Rwanda Information Society Authority (RISA) and Medici Land "
        "Governance. The application uses biodata and public key infrastructure, a public blockchain as described "
        "in project accounts, and integration with Irembo, the Land Administration Information System (LAIS) and "
        "the national identity agency (NIDA). Its design goal is a single visit to a notary for a voluntary sale "
        "of land. An earlier Medici Land Governance arrangement dated 1 November 2018 was structured as a "
        "one-year memorandum with six-month extensions, consistent with a staged pilot rather than a national "
        "service from the outset (Medici, 2018a; Hughes, 2022)."))
    out.append(P(
        "<b>Confirmed.</b> The application was built, launched and operated as a pilot; the institutional "
        "partnership and integrations are documented; the service is aimed at a real transaction type. The "
        "widely cited figures of 11 million parcels and 7 million titles belong to Rwanda's broader land tenure "
        "reform programme, not to Ubutaka's blockchain (Hughes, 2022)."))
    out.append(P(
        "<b>Critical reading.</b> The sources reviewed do not publish dispute rates, registration times or cost "
        "per transaction attributable to the blockchain, and the claim that the pilot produced positive outcomes "
        "is not quantified. The pilot covered 50,000 properties, a small fraction of the national caseload, and "
        "voluntary sales only. Biodata-based enrolment creates exclusion risks for people who lack documents or "
        "fit the enrolment standard, and immutability complicates correction. The case is operationally real "
        "but outcome-unproven."))

    out.append(H2("5.3 Telangana: Shamshabad land records pilot, India"))
    out.append(P(
        "<b>What was built.</b> Telangana's Shamshabad land records pilot began in 2016 with the state's digital "
        "land records programme and the Centre for Development of Advanced Computing (C-DAC). The pilot used a "
        "permissioned ledger and smart-contract workflows to record land records and transfer transactions in a "
        "defined mandal, linked to the state's broader digital records infrastructure. The state continued to "
        "develop integrated land records systems, including Dharani, which is a records and service platform "
        "rather than a blockchain. A 2021-2022 report proposed extending the approach to additional districts; "
        "it did not become a national programme. A 5 August 2025 Lok Sabha answer stated that blockchain-based "
        "digital land records are not being implemented under the Digital India Land Records Modernisation "
        "Programme (DILRMP), including in Warangal district (Government of India, 2025)."))
    out.append(P(
        "<b>Confirmed.</b> A pilot and subsequent state-level digital records work existed; the 2025 answer "
        "confirms that the national programme does not use blockchain. These are operational facts, not claims."))
    out.append(P(
        "<b>Critical reading.</b> The pilot was geographically small, and the reviewed sources contain no "
        "independent evaluation of fraud, time or cost. Dharani's success is a records-digitisation achievement, "
        "not evidence for the ledger. The 2025 answer exposes the gap between pilot announcements and national "
        "policy: a successful pilot in one mandal does not become a national system without a legal, budgetary "
        "and institutional route."))

    out.append(H2("5.4 Andhra Pradesh and Haryana, India"))
    out.append(P(
        "<b>What was built.</b> Andhra Pradesh and Haryana proposed or piloted permissioned-ledger approaches for "
        "document anchoring and transfer workflows between 2016 and 2019, alongside state-level electronic land "
        "records systems. The reviewed sources describe pilots, proposals and demonstrations rather than a "
        "national deployment. They do not provide a common baseline, a comparison group or published outcome "
        "measures. The states were part of a wider Indian push to digitise land records under DILRMP, which was "
        "fully centrally funded from 1 April 2016 and covered numerous districts (Government of India, 2016, "
        "2025)."))
    out.append(P(
        "<b>Confirmed.</b> Pilot activity and proposals are documented; state digital records infrastructure is "
        "real."))
    out.append(P(
        "<b>Critical reading.</b> The ledger layer is a thin slice of a much larger digitisation effort. Without "
        "independent evaluation, the pilots cannot show that blockchain improved outcomes over the underlying "
        "records system. Vendor-led demonstrations and the absence of cost data limit the evidence. The 2025 "
        "national answer also confirms that the flagship programme is not blockchain-based, which makes the "
        "pilots' provenance and scale harder to establish."))

    out.append(H2("5.5 Colombia: National Land Agency (ANT) prototype"))
    out.append(P(
        "<b>What was built.</b> Colombia's National Land Agency (ANT) ran an Ethereum-based prototype around "
        "2018 to record land transactions and document transfers with smart contracts, developed with a Bogotá "
        "technology team. Colombia has a large informal land sector; the commonly cited figure is that about half "
        "of the country's land is unrecorded, and the formalization agenda has covered millions of hectares over "
        "roughly a decade. New America's 2019 work on blockchain and social innovation visited the prototype, "
        "giving it international visibility (New America, 2019; ANT, 2018)."))
    out.append(P(
        "<b>Confirmed.</b> A prototype was built and demonstrated; the informality and formalization context is "
        "well documented."))
    out.append(P(
        "<b>Critical reading.</b> A prototype is not a registry. The reviewed sources contain no evidence of "
        "operational use, legal effect or measured outcomes. The 50% unrecorded figure is an estimate, not a "
        "registry count, and the multi-decade formalization target is a policy goal. Smart-contract transfer "
        "logic would still need legal recognition, capacity checks and dispute handling; a ledger cannot resolve "
        "competing customary and formal claims."))

    out.append(H2("5.6 Brazil: municipal property-registration pilots"))
    out.append(P(
        "<b>What was built.</b> Brazil's property-registration activity includes a Ubitquity LLC pilot with the "
        "Cartório de Registro de Imóveis in the Pelotas and Morro regions of southern Brazil, aimed at recording "
        "land title records on a blockchain. The pilot was presented as a way to make ownership and title "
        "disputes more transparent and to provide a backup if an original record is destroyed or misplaced "
        "(Hübner, 2018). The reviewed sources describe pilot development, not an operational municipal registry."))
    out.append(P(
        "<b>Confirmed.</b> The pilot and the cartório partnership are documented; the problems of fragmented "
        "title records and notarial cost are real."))
    out.append(P(
        "<b>Critical reading.</b> The evidence is thin. Brazilian notarial and registry practice is complex, and "
        "municipal and cartorial governments often lack the data, staff and legal authority to run a registry. "
        "A blockchain layer can hide weak data governance rather than fix it. No cost, adoption or fraud results "
        "are published. The case illustrates how a useful idea can outrun its evidence, and how a pilot can be "
        "documented without being evaluated."))

    out.append(H2("5.7 Andean region: Peru, Paraguay and Bolivia (IDB technical cooperation)"))
    out.append(P(
        "<b>What was built.</b> The Inter-American Development Bank approved technical cooperation RG-T3356 on "
        "19 July 2019 to implement three blockchain pilot projects in Bolivia, Paraguay and Peru, linked to "
        "existing rural land titling and regularization programmes. The stated objectives were to test whether "
        "blockchain is fit for land titling and registry work, clarify legal issues, identify information-"
        "technology requirements, understand integration with existing systems, understand governance, and "
        "estimate costs and benefits (Inter-American Development Bank, 2019)."))
    out.append(P(
        "<b>Confirmed.</b> The technical cooperation project and its pilot objectives are documented; the "
        "three countries have diverse formalization status and registry capacity."))
    out.append(P(
        "<b>Critical reading.</b> A technical cooperation project with pilot objectives is not an evaluation. "
        "The reviewed record does not report results, adoption or cost-benefit outcomes. Each country has "
        "different formalization status, customary tenure and registry capacity; a shared ledger design may "
        "not fit all. The value is diagnostic: it shows how legal and institutional differences shape "
        "technical choices, and it makes cost-benefit analysis an explicit requirement rather than an "
        "afterthought."))

    out.append(H2("5.8 Honduras: national land registry project (announced 2015)"))
    out.append(P(
        "<b>What was built.</b> Honduras announced a national land registry project using a permissioned ledger "
        "around 2015, with donor and technical support. The project did not deliver a working state-level system. "
        "News reporting in 2018 described the project as not having started or not having reached an operational "
        "stage, and the wider political transition disrupted institutional continuity. No public documentation of "
        "a functioning registry or outcome evaluation was found in the review."))
    out.append(P(
        "<b>Confirmed.</b> The announcement and the absence of a delivered system are the reliable findings."))
    out.append(P(
        "<b>Critical reading.</b> This is a negative case, and negative cases are valuable. The failure was not "
        "a cryptographic failure. It points to problem definition, legal authority, donor dependence and "
        "political continuity. Treating a press release as a project is a risk other pilots also face; Honduras "
        "left no operational record."))

    out.append(H2("5.9 Ghana: Bitland"))
    out.append(P(
        "<b>What was built.</b> Ghana's Bitland project was reported in technology and development media from "
        "the 2010s as a permissioned-ledger effort for titling and land-use records, including community and "
        "village-level pilots. The project did not deliver the objectives originally described, and no working "
        "state land registry or independent outcome evaluation was found. Konashevych (2020), reviewing the wider "
        "real-estate registry literature, finds no outstanding cases of successful deployment and notes that most "
        "pilots stalled at the idea or prototype stage."))
    out.append(P(
        "<b>Confirmed.</b> Pilot activity and media attention are documented; delivery of the stated objectives "
        "is not."))
    out.append(P(
        "<b>Critical reading.</b> The 'first blockchain land registry' framing was a media and promotional "
        "narrative. The substantive issues were data quality, community consent, financing and institutional "
        "ownership. The case is a warning about success metrics based on announcements rather than service use, "
        "and about the difficulty of tracing a project that becomes hard to define after the press coverage."))

    out.append(H2("5.10 Fiji: customary land and the TLTB prototype"))
    out.append(P(
        "<b>What was built.</b> Fiji's customary land system covers the large majority of land, and the Land "
        "Tribunal of Fiji is the main institution for reserving and administering it. An ADB-supported KPMG "
        "prototype around 2017-2020 tested a permissioned ledger for customary-land records and boundary "
        "coordination, with policy attention from the Asian Development Bank's 2018 workshop. KPMG's own review "
        "was sceptical: a centralized database, it argued, could achieve much of the same function without the "
        "complexity (Asian Development Bank, 2018; Jutel, 2021). Jutel (2021) situates the case within Pacific "
        "debates about data sovereignty and centralized ledgers. The project moved through phases: a 2019 "
        "technical completion report records an extension to 31 December 2019 to develop a minimum viable "
        "product, and later financing to define pilot implementation, user consultations and an operating-cost "
        "estimate (Asian Development Bank, 2020)."))
    out.append(P(
        "<b>Confirmed.</b> Prototype activity and policy discussion are documented; the figure that customary "
        "land covers about 90% of Fiji is a widely cited estimate, not a registry measurement."))
    out.append(P(
        "<b>Critical reading.</b> A prototype that remains a prototype cannot show outcomes. Customary land's "
        "legitimacy depends on village and clan consent, not just a ledger; data sovereignty and the risk of a "
        "centralized archive are serious. KPMG's skepticism is itself a finding: the technical advantage over a "
        "well-governed database was not demonstrated."))

    out.append(H2("5.11 Papua New Guinea: Finschhafen special economic zone"))
    out.append(P(
        "<b>What was built.</b> Papua New Guinea announced a ledger-based land-record arrangement for the "
        "Finschhafen special economic zone in 2018, under a memorandum of understanding. The arrangement "
        "concerned land within an economic-zone authority, not the national cadastre, and no registry deployment "
        "is documented in the review."))
    out.append(P(
        "<b>Confirmed.</b> The MOU and the economic-zone context are documented."))
    out.append(P(
        "<b>Critical reading.</b> An MOU is a commitment, not a system. The scope is narrow, the legal recognition "
        "of the records is unclear, and the financing and operating model are not described. Special-economic-zone "
        "branding can attach advanced technology to a small land pool without solving national titling. The entry "
        "is Grade D."))

    out.append(H2("5.12 Sri Lanka: Hyperledger land-records study"))
    out.append(P(
        "<b>What was built.</b> Sri Lanka's 2018-2019 study used Hyperledger Fabric v1.2 to design a prototype "
        "for integrating regional land registries. Fernando and Ranasinghe (2019) argue that a distributed ledger "
        "could support coordination among registries with different systems, but that legal recognition, data "
        "standards and institutional agreements had to precede implementation. The work is a design study and "
        "prototype, not a deployed service."))
    out.append(P(
        "<b>Confirmed.</b> The study and prototype design are documented; the technical feasibility argument is "
        "coherent."))
    out.append(P(
        "<b>Critical reading.</b> The design does not show that a ledger beats a conventional inter-registry data "
        "exchange. Sri Lanka's legal and administrative context requires recognition of electronic records and "
        "clear authority for the regional registries. The study's value is diagnostic, not evaluative; no outcome "
        "data or implementation is reported."))

    out.append(H2("5.13 Zambia: Lusaka titling and registry work"))
    out.append(P(
        "<b>What was built.</b> Zambia's Lusaka arrangement, dated 22 May 2019, between the national government "
        "and Medici Land Governance planned a blockchain-based titling and registry project for Lusaka, with a "
        "target of at least 250,000 titles, an initial survey of 50,000 properties, a revenue-share mechanism and "
        "the posting of land data on a blockchain. The arrangement was a pilot-scale agreement, not a national "
        "programme (Medici, 2019)."))
    out.append(P(
        "<b>Confirmed.</b> The MOU and its stated targets are documented; a pilot-level effort followed."))
    out.append(P(
        "<b>Critical reading.</b> The 250,000-title target is a target, not a result. The reviewed sources do not "
        "report titles issued, transactions processed, disputes or costs. The revenue-share model creates an "
        "incentive tied to volume, which can conflict with accuracy and inclusion. Data posting raises privacy "
        "and data-sovereignty questions. The case is a serious pilot design with an unverified outcome."))
    out.append(H2("5.14 Georgia: National Agency for Public Registry (NAPR)"))
    out.append(P(
        "<b>What was built.</b> Georgia's National Agency for Public Registry (NAPR), under the Ministry of "
        "Justice, introduced a permissioned blockchain pilot in 2017 to anchor cryptographic hashes of land "
        "title records and support a digital-signature workflow. The pilot was an add-on to NAPR's existing "
        "registry, not a replacement for it. The widely cited result is that a digital signature that had "
        "taken about four days could be completed in about ten minutes (Lazuashvili et al., 2019; Shang and "
        "Price, 2019). By 2019 the system was reported to anchor 1.5 million land titles and to sit within a "
        "broader modernisation programme that included online registration and a single window for services."))
    out.append(P(
        "<b>Confirmed.</b> The pilot, the hash-anchoring design, the reported signature-time reduction and the "
        "1.5 million titles figure are documented in peer-reviewed and independent case studies. Georgia is the "
        "only reviewed case with national-scale deployment."))
    out.append(P(
        "<b>Critical reading.</b> The reported speed gain belongs to a component, not an end-to-end title "
        "transfer. The ledger stored hashes; the authoritative record remained in the registry; and the "
        "four-day-to-ten-minute comparison was one step in a wider process that also involved online "
        "services, training and legal reform. The reviewed studies report no cost-efficiency metrics and no "
        "independent evaluation. The 1.5 million figure is a scale indicator, not an outcome. Georgia shows "
        "that a ledger can be integrated into a capable registry, but it does not show that the ledger caused "
        "the improvement."))
    out.append(PageBreak())
    return out