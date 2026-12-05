"""Front matter, executive summary and Sections 1-3."""
from reportlab.platypus import PageBreak
from report_lib import H1, H2, H3, P, SP, caption, make_table
from figures import figure_1


def title_page():
    return [
        SP(60),
        P("Research Report", "small"),
        SP(8),
        P("Blockchain-Based Land Registry Adoption Barriers and Enablers in Developing Economies", "title"),
        SP(10),
        P("Why some pilots advance and most do not: evidence from 2018 to 2026, with a four-gate decision framework for practitioners", "subtitle"),
        SP(40),
        P("Prepared for Bountix", "small"),
        P("A cited review of documented pilots and deployments in sub-Saharan Africa, Latin America, South and Southeast Asia and Pacific island nations", "small"),
        SP(80),
        P("Report date: 4 December 2026", "small"),
        P("Research question: under what conditions do land registry pilots with blockchain components move from announcement to an audited service?", "small"),
        PageBreak(),
    ]


def executive_summary():
    out: list = [H1("Executive summary")]
    out.append(P(
        "Land is the asset whose value depends most directly on records that others can verify. When a title "
        "is unclear, collateralising, inherited or disputed, the cost is paid in credit, investment and "
        "certainty. Governments and NGOs have therefore experimented with blockchain for land registry since at "
        "least 2016, hoping that a distributed ledger could make ownership records tamper-evident, faster to "
        "update and easier to reconcile across agencies. The results are uneven. One reviewed case advanced to "
        "national implementation; several reached bounded pilots; many remain prototypes, announcements or "
        "unresolved designs."))
    out.append(P(
        "This report reviews thirteen documented cases across sub-Saharan Africa, Latin America, South and "
        "Southeast Asia and Pacific island nations, with evidence mostly from 2018 to 2026. It distinguishes "
        "what was built from what was claimed, scores each case against a transparent evidence framework, and "
        "identifies the barriers and enablers that recur. The central finding is that blockchain is rarely the "
        "binding constraint. Projects that advanced tended to have a functioning records or identity base, "
        "legal recognition of the electronic record, an operational owner with a service model and a budget "
        "beyond the pilot, and a willingness to measure outcomes. Projects that stalled were held back by one "
        "of those foundations, or by political continuity, or by a service that was not ready for routine use."))
    out.append(P(
        "The evidence is thin at the top end. No reviewed case met the highest evidence grade: no case was "
        "evaluated independently with a baseline and a comparison group, and cost per transaction and cost "
        "efficiency were rarely reported. Claims of faster registration, fewer disputes and lower cost are "
        "often project claims rather than audited results. Georgia is the strongest national example, but its "
        "ledger was an add-on to a modernised registry and its reported speed gains come from that modernisation "
        "as much as from the chain. Rwanda's national rollout is real, but its public figures are programme "
        "targets and administrative reports, not independent evaluations. Zambia has a documented state-owned "
        "platform with a credible delivery model, but not an independent outcome assessment."))
    out.append(P(
        "Three design lessons follow. First, data before ledger: identity, parcel geometry, ownership history "
        "and correction rules must be workable before a consensus mechanism is added. Second, legal recognition "
        "before scale: a law or regulation must decide which registry is authoritative, how errors are corrected "
        "and who bears liability. Third, fund the lifecycle, not the pilot: hosting, support, security, staff, "
        "legal updating and user assistance are recurring costs that determine whether a pilot becomes a service."))
    out.append(P(
        "The report also warns about inclusion. Customary and communal land, female tenure, informal settlements "
        "and data sovereignty require explicit social and legal design. A ledger can formalise some rights and "
        "erase others; a public key can exclude the person who does not have one. The report recommends a four-"
        "gate decision framework for practitioners and a scoring instrument for comparing proposals. The gates "
        "ask whether the problem and the existing registry are understood, whether the trust problem is real, "
        "whether law and data are ready, and whether delivery is funded, skilled and independently evaluated. "
        "The message is conditional: blockchain can improve the integrity and auditability of land records where "
        "institutions are already capable, and it is unlikely to compensate for their absence. That is a less "
        "exciting conclusion than the pilots' headlines, but it is the one the evidence supports."))
    out.append(PageBreak())
    return out


def introduction():
    out: list = [H1("1. Introduction and context")]
    out.append(H2("1.1 The problem"))
    out.append(P(
        "Land is the asset on which much of the world's rural and urban economy depends. It secures tenure, "
        "collateral and inheritance, and it is the object of some of the most consequential disputes. Where "
        "records are inaccurate, unmaintained or open to manipulation, the cost is not only individual: it can "
        "deter credit, discourage investment, entrench disputes and make public spending harder to audit. "
        "Governments have responded with modernisation programmes, and a newer strand of experimentation asks "
        "whether a distributed ledger can improve the integrity of those records at scale."))
    out.append(P(
        "The appeal is intuitive. A ledger can be append-only, shared across agencies and cryptographically "
        "verifiable; it can show that a record has not been altered; and it can give multiple institutions a "
        "single source of truth. If land administration is fragmented across survey, tax, cadastre and courts, "
        "a shared ledger might reduce reconciliation, duplicate work and discretionary manipulation. The "
        "technology is also a convenient answer to a governance question: 'how do we know the record is real?' "
        "The question is legitimate. The answer may be a ledger, or a better database with access control, audit "
        "trails, digital signatures and clear legal authority."))
    out.append(H2("1.2 Why pilot results are mixed"))
    out.append(P(
        "Pilot results are mixed for reasons that have little to do with consensus algorithms. Many pilots "
        "start with a narrow, well-defined transaction in a jurisdiction that already has a functioning registry "
        "and a political sponsor. That is a sensible way to test a technical question, but it is not the same "
        "as a national land system. When the same design is scaled, it meets different users, different legal "
        "regimes, different data quality and different budget cycles. A successful pilot can therefore be "
        "realistic and a national rollout can still fail."))
    out.append(P(
        "There are also reporting problems. Pilots are often announced before they are built, evaluated after "
        "they succeed and rarely evaluated when they fail. Success is measured by records anchored or transactions "
        "processed; failure is measured by nothing. The resulting literature is a collection of project claims "
        "with few independent evaluations. This report's method is partly a response to that gap: it separates "
        "what was confirmed, what was claimed and what remains unverified, and it treats the absence of an "
        "independent evaluation as a finding rather than a detail."))
    out.append(H2("1.3 Analytical framework"))
    out.append(P(
        "The report uses a readiness lens rather than a technology lens. It asks whether the registry's data, "
        "identity, legal status, governance, financing and evaluation capacity are sufficient for the proposed "
        "transaction. Blockchain is treated as one possible component of that readiness, not as the cause of it. "
        "The framework draws on the technical literature on permissioned ledgers and on the policy literature "
        "on digital government and land administration. A permissioned ledger run by known institutions can "
        "provide a shared, append-only record with audit trails, digital signatures and smart-contract workflows. "
        "A public or partially public ledger adds independent verification but also privacy, governance and "
        "incentive problems. The underlying design line runs from Nakamoto's (2008) peer-to-peer electronic "
        "cash system through Buterin's (2014) general-purpose smart contracts to the surveys of blockchain "
        "architectures by Zheng et al. (2018). The technical literature is blunt that permissioned or private "
        "ledgers are often centralised systems with extra complexity: they do not remove the need for a trusted "
        "operator, and they can be less efficient than a well-designed conventional database (Konashevych, 2020). "
        "Empirical reviews of real-estate applications find that most blockchain deployments are small, hybrid "
        "and add-on layers, and that many claimed benefits remain unconfirmed (Saari et al., 2022)."))
    out.append(figure_1())
    out.append(PageBreak())
    return out


def context_section():
    out: list = [H1("2. Context and policy landscape")]
    out.append(H2("2.1 Why land administration attracts blockchain interest"))
    out.append(P(
        "Land administration is a natural candidate for experimentation because the data are sensitive, the "
        "stakeholders are numerous and the benefits of accuracy are large. Surveyors, cadastral agencies, "
        "municipalities, tax offices, courts and financial institutions all touch the same parcel. A "
        "disagreement about boundary or ownership can stall construction, mortgage, inheritance and dispute "
        "resolution. In many countries, title records are paper-based or partially digitised, and the same "
        "land may appear in several registers with different details. A shared ledger could, in principle, "
        "reduce that duplication and provide a verifiable history of transactions."))
    out.append(P(
        "The interest is also symbolic. 'Blockchain' signals innovation, international alignment and a break "
        "with paper processes. Donors and development banks have funded blockchain pilots as part of broader "
        "digital transformation agendas, and national governments have signed agreements and prepared roadmaps. "
        "That attention can bring resources and political momentum. It can also produce announcement-driven "
        "projects whose real work begins after the press release. The balance matters: a pilot may succeed as "
        "a political and diplomatic instrument even when its technical contribution is modest."))
    out.append(H2("2.2 The policy environment: land tenure, formalisation and custom"))
    out.append(P(
        "Land systems are not uniform. In many sub-Saharan African countries, formal and customary tenure coexist, "
        "and a large share of land is held through communities, families or traditional authorities. Formal "
        "cadastral systems may cover only a small fraction of the land base. In South and Southeast Asia, "
        "farmland, forest land and urban land have different administrative rules; in Latin America, "
        "formalisation often follows titling programmes that have their own histories of success and failure. "
        "A blockchain ledger records a state of affairs; it does not create a legal relationship. If the law "
        "does not recognise the registry's output, or if customary rights are not represented in the data "
        "model, the ledger can produce a precise record of an incomplete or contested picture."))
    out.append(P(
        "Formalisation is not an unqualified good. Titles can displace occupants, raise land prices and "
        "exclude people who rely on customary use. They can also reduce conflict, improve access to credit and "
        "make planning possible. The policy literature therefore distinguishes between cadastral mapping, "
        "registration, titling and formalisation, and warns that conflating them can produce unintended "
        "consequences. For blockchain, the practical implication is that the data model must decide whose rights "
        "are recorded, at what level of detail, and with what correction mechanism. A ledger that records only "
        "formal titles may deepen existing exclusions."))
    out.append(H2("2.3 The digital public infrastructure context"))
    out.append(P(
        "Land registry is part of a wider digital public infrastructure: identity, payments, data exchange and "
        "registry systems. Blockchain pilots often sit at the intersection of these layers. A land registry "
        "needs identity to know who is transacting, payments to understand transaction costs, and data exchange "
        "to reconcile with tax and other agencies. If identity is weak or exclusionary, a ledger can make the "
        "exclusion more efficient. If data exchange is poor, a shared ledger may simply move the reconciliation "
        "burden to a new interface. The practical lesson is to map the surrounding system before choosing a "
        "consensus mechanism, and to test the whole service, not only the record."))
    out.append(H2("2.4 What is known and what is not"))
    out.append(P(
        "The research base has grown, but it remains uneven. There are numerous implementation reports, "
        "donor evaluations and academic case studies, plus a smaller body of independent research. Common "
        "findings are that technical barriers are real but often secondary to legal, institutional and "
        "political ones; that data quality and identity are central; and that successful projects are usually "
        "embedded in a broader modernisation programme. Less well understood is causal impact: how much of a "
        "measured improvement is attributable to the ledger rather than to the broader reform, and who benefits "
        "and who bears the costs. This report is explicit about that gap."))
    out.append(PageBreak())
    return out


def methodology():
    out: list = [H1("3. Methodology")]
    out.append(H2("3.1 Research questions and scope"))
    out.append(P(
        "The review addresses four questions: What documented land-registry projects use a blockchain or "
        "distributed-ledger component? What barriers and enablers explain variation in progress? What outcomes "
        "have been reported, and how reliable are they? And what framework can help practitioners decide whether "
        "to pursue, redesign or decline a project? The scope covers sub-Saharan Africa, Latin America, South "
        "and Southeast Asia and Pacific island nations from 2016 onward. The focus is land and property "
        "registry, titling and related administration, not cryptocurrency, tokenisation of other assets or "
        "purely academic systems."))
    out.append(H2("3.2 Case selection and data collection"))
    out.append(P(
        "The case set was built from documentary sources: government and development-bank reports, project "
        "documents, press releases, academic articles and reputable reporting. Cases were included when a "
        "public source described a land-registry or property-titling initiative with a blockchain or "
        "distributed-ledger component, or a decision to adopt one. Thirteen cases were retained: Rwanda, "
        "Zambia, Georgia, Telangana and Andhra Pradesh/Haryana in India, Colombia, Brazil, the Andean technical "
        "cooperation, Fiji, Sri Lanka, Papua New Guinea, Ghana and Honduras. The set is purposive, not a "
        "statistical sample: it seeks variation in geography, scale and stage, not a representative estimate."))
    out.append(P(
        "Sources were read for what was actually done: the legal or institutional basis, the data model, the "
        "partners, the pilot period, the reported results and any evaluation. Project claims were recorded "
        "separately from confirmed facts. Where a source reported an outcome without a method, it was labelled "
        "as a claim. Where a source was itself a promotional material, it was used only for context and "
        "clearly attributed. The review is English-language and therefore under-represents projects documented "
        "only in other languages."))
    out.append(H2("3.3 Analytical approach and evidence grading"))
    out.append(P(
        "Cases were coded for architecture (public, permissioned, hybrid, blockchain-enabled or unclear), "
        "scope, legal basis, governance, data and identity design, financing, and reported outcomes. Barriers "
        "and enablers were coded into the categories in Table 1, with a critical perspective recorded for each "
        "case. The coding is analytical: a code records that a factor was present or relevant, not that it "
        "caused the outcome. The review then maps each case to barrier and enabler codes, following the "
        "acceptance requirement for an original summary table."))
    out.append(P(
        "Evidence grades were assigned using a simple scale. A: independent evaluation with baseline and "
        "comparison, or audited official statistics. B: official implementation report or evaluation by a "
        "credible institution. C: independent peer-reviewed or reputable study. D: project or government "
        "claim, press release, announcement or prototype documentation. E: unverified or conflicting. The "
        "grade describes the strength of the evidence for the project's core claims, not the quality of the "
        "project's technology. No case in this review reached A for a blockchain-specific outcome."))
    out.append(H2("3.4 Limitations and ethics"))
    out.append(P(
        "This is a documentary review, not primary research. It cannot verify procurement files, internal "
        "evaluations or unpublished data, and it relies on public sources. Publication bias favours pilots and "
        "positive findings; cancelled projects are often documented only in news reports. The coding of barriers "
        "and enablers is interpretive. The report does not endorse any project or vendor, and it does not use "
        "confidential or non-public data. Where a figure is an estimate or a projection, it is labelled as such. "
        "The report is intended for policy and implementation audiences and should be read with its evidence "
        "grades in mind."))
    return out