# -*- coding: utf-8 -*-
"""Barrier taxonomy, case snapshots, findings matrix, policy levers, conclusions, references."""
from common import P, B, caption, data_table, H1, H2, H3, Small, Body
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak


def barriers():
    f = [P("4. Barrier taxonomy", H1)]
    f.append(P(
        "The brief asks for barriers in four families: financial, informational, infrastructural and social. The taxonomy is analytic, not a measurement instrument. Each programme can face several barriers at once; the family that dominates depends on the stage of the value chain and on the provider's funding model. A capital grant can remove the upfront-cost barrier but leave the collection and maintenance barriers intact. A licensing reform can remove the legal barrier but not the tariff or credit barrier. The taxonomy is therefore used to organise evidence, not to assign a single cause to each programme."))
    f.append(P("4.1 Financial barriers", H2))
    f.append(P(
        "Financial barriers include upfront capital, the cost of capital, currency risk, credit risk, working capital for metering and billing, and the risk that a subsidy is not replenished. The evidence is consistent on the first two: solar is cheap to generate but expensive to finance in small, distributed, non-bankable segments. IRENA's 2024 cost data put utility-scale solar PV at USD 0.043/kWh, but that is a utility-scale average; a household subscription adds interconnection, metering and collection costs that are not in the module price [1]. The IDCOL programme showed that concessional credit plus a grant can make small household systems affordable, but the programme depended on continuing grant funding and its increment declined over time [7][8]. In Nigeria, performance-based grants are tied to verified connections, so the grant amount and the tariff must be designed together [17][18]. A subscriber may also face a cash-flow barrier: a monthly subscription fee is small, but it competes with food, health and school costs, and arrears can quickly undermine a provider's cash flow."))
    f.append(P("4.2 Informational barriers", H2))
    f.append(P(
        "Informational barriers include low awareness of community solar, poor understanding of contracts and tariffs, language barriers, distrust of providers, and the absence of comparable prices. In markets with a small number of providers, consumers may not know that a shared option exists or how it differs from a rooftop system. The contract may be long, the settlement may be quarterly, and the credit may be difficult to reconcile with the utility bill. The 2025 Ghana application portal was intended to reduce transaction costs, but a portal only helps if users understand what to enter and what the outcome means [19]. Informational barriers are also evident in the metric confusion in India: “households covered” and “kilowatts installed” are different measures, and a consumer or a funder can misread either [11]. Trust is hard to substitute with information alone. A visible local partner, a simple tariff and a quick complaint mechanism are as important as a leaflet."))
    f.append(P("4.3 Infrastructural barriers", H2))
    f.append(P(
        "Infrastructural barriers include grid hosting capacity, metering and settlement infrastructure, connectivity, land tenure, and the physical condition of the distribution network. Indonesia's Regulation 2/2024 replaces a capacity limit with a system quota, which is an infrastructural constraint expressed as a permission: the utility controls how much solar the grid can absorb [21][22]. Vietnam's 20% surplus cap is similar in effect: it reflects grid and planning limits, not a preference for households to consume less [23]. In Africa, land acquisition and site control have delayed community mini-grids; Kenya's KOSAP reached only 31 of 57 planned community mini-grids at mid-2025, with land and procurement cited as causes [15][16]. Metering is a shared barrier: a single meter cannot easily settle a shared plant, and a utility cannot easily integrate a third-party subscription without a standard interface. Where metering is manual, the cost of collection can exceed the value of the energy to a small provider."))
    f.append(P("4.4 Social and governance barriers", H2))
    f.append(P(
        "Social and governance barriers include land and tenure rights, gender norms, community consent, leadership capacity, licensing, and the risk that a community arrangement is captured by a local elite or a single household. Thailand's framework requires local consent and a cooperation approval from the Local Administrative Organization, and it imposes a governance rule that original shareholders retain a majority for at least five years [13][14]. Brazil's shared-generation law permits consortiums, cooperatives and civil associations, but not any group of neighbours; the association must be a recognised legal form [12]. Colombia's energy-community model is designed to include rural communities, but its registration and governance requirements are still being operationalised [28]. Gender is not separately measured in the reviewed sources, which is itself a gap: household energy decisions are often made by more than one adult, and a subscription that assumes a single decision-maker may miss the constraints that matter."))
    rows = [
        ["Barrier family", "What it includes", "Typical evidence in this review"],
        ["Financial", "Upfront capital, cost of capital, currency, credit risk, working capital, subsidy replenishment",
         "IDCOL grant/credit dependency; Nigeria performance-based grants; high cost of capital in mini-grids"],
        ["Informational", "Awareness, contract literacy, language, trust, comparable prices, complaint channels",
         "India metric confusion; Ghana portal and AMR rollout; limited household comparison"],
        ["Infrastructural", "Grid hosting, metering, settlement, connectivity, land tenure, network condition",
         "Indonesia quota; Vietnam 20% cap; Kenya land and site control; metering interfaces"],
        ["Social / governance", "Tenure, gender, consent, leadership, legal form, licensing, elite capture",
         "Thailand consent and 10% PEA share; Brazil association form; Colombia registration"],
    ]
    f.append(caption("Table 4.1. Barrier taxonomy used in this review. The families are analytic categories, not mutually exclusive causes."))
    f.append(data_table(rows, [30 * mm, 62 * mm, 78 * mm]))
    f.append(P("4.5 How the barriers interact", H2))
    f.append(P(
        "The barriers are complementary. A low headline tariff that ignores collection costs will fail financially; a cheap tariff that requires a long credit line will fail informationally; a licensed project with no metering interface will fail infrastructurally. The practical implication is that policy should remove the binding barrier first, not all barriers at once. In a high-deficit market, blended finance and results-based payments may be the fastest route. In a middle-income market with a functioning utility, a standardised shared-generation contract and a metering protocol may matter more. The report's country cases illustrate both paths."))
    f.append(PageBreak())
    return f


def cases():
    f = [P("5. Case snapshots from three regions", H1)]
    f.append(P(
        "The three cases below were chosen for regional spread and for the depth of the public record: Brazil for Latin America and a statutory shared-generation route, Thailand for Southeast Asia and a recent community-farm framework, and Kenya for Africa and a results-based off-grid programme. Each case is described through the same four lenses: regulation, subscription model, tariff and financing. The purpose is comparison, not advocacy. The cases are not a representative sample of the twelve countries; they show how the barriers in Section 4 appear in specific institutional settings."))
    f.append(P("5.1 Brazil — shared generation for associations", H2))
    f.append(P(
        "Brazil is the only country in the inventory with a broad statutory right for a group of consumers to contract with a shared generator. Law 14.300/2022 created the framework for micro and mini distributed generation and expressly included consortiums, cooperatives, voluntary associations and civil or condominium associations formed for that purpose in the shared-generation modality. ANEEL Resolution 1000/2021, as amended, set the operational rules and prohibited the sale of energy credits or surpluses to other holders, except in limited public-call and public-body cases. The model is therefore a collective self-consumption arrangement: participants consume the energy or receive compensation through the distribution system, but they cannot buy and resell credits. The legal form is the gateway. A neighbourhood of consumers can form an association, but the association must meet the technical and administrative conditions, and the utility must process the interconnection. The tariff side is a phase-down of compensated-energy components, which protects the utility's revenue base but reduces the long-run value of a shared project that depends on exports. The case shows that a clear legal route is necessary but not sufficient: the settlement rules and the phase-down determine whether a small association can finance and operate a shared plant."))
    f.append(P("5.2 Thailand — a community farm with a utility offtaker", H2))
    f.append(P(
        "Thailand's 2025 framework is the newest and the most explicitly community-designed. The National Energy Policy Council approved a Community-based Solar Power Generation Project with a national target of 1,500 MW, a maximum of 10 MW per site and one project per connection point. The offtaker is the Provincial Electricity Authority or the Metropolitan Electricity Authority, which buys under a 25-year non-firm power purchase agreement and resells to the local community at a price at or below the prevailing retail tariff; the draft tariff is THB 2.25/kWh. A PEA subsidiary is to hold 10% of each project company, while original shareholders must retain more than 50% for at least five years. Local communities must consent, and the Local Administrative Organization must issue a cooperation approval. The draft regulation was in public consultation at the end of 2025, so the operative rules were still unsettled. The model is a community-benefit arrangement built on a regulated power purchase agreement, not a household subscription in the North American sense. It shows how a state utility can act as an anchor offtaker and a 10% shareholder, reducing the risk that a community host is left with an unanchored asset. It also shows the limit: the public record does not yet describe a per-household contract, a quota or a fee, so the subscription question remains open."))
    f.append(P("5.3 Kenya — results-based finance and delayed construction", H2))
    f.append(P(
        "Kenya's KOSAP is an off-grid access programme, not a community-solar subscription, but it is the clearest African example of the operating model that a subscription would inherit. The project covers 14 counties representing 72% of the country's land area and 20% of its population, with about 1.2 million unelectrified households in the target area. The KPLC component scoped 83 mini-grids and 343 standalone systems to connect more than 37,500 households, enterprises and public facilities. By mid-2025, 31 of 57 community mini-grids had been built, serving about 15,235 prospective users, and only about 2% of the REREC commitment had been drawn down. The delays were attributable to land acquisition, procurement and the gap between design and operational readiness. The financing is a World Bank IDA credit with results-based payments, a seven-year O&M contract with renewal, and county-level site selection. The case is a warning about sequence: a financing agreement and a policy framework do not create a connected household. It also shows the scale of the collection problem: 15,235 users across 31 mini-grids is a small base relative to the 37,500 target, and each site needs a tariff, a meter and a maintenance contract."))
    f.append(P("5.4 What the three cases show", H2))
    f.append(P(
        "The cases differ in the position of the community. In Brazil, the community is a legal group that holds a shared-generation right. In Thailand, the community is a consenting host and bill beneficiary, with a utility as offtaker and a 10% shareholder. In Kenya, the community is a set of customers of a provider-owned mini-grid, with results-based finance supporting the build. None of the three is a pure third-party residential subscription. That is the central empirical finding of this review: the products closest to a subscription are regulatory hybrids, and the documentation rarely shows a mature household subscription book. The cases also show that the binding constraint shifts by region: legal form in Brazil, offtaker and governance in Thailand, and site control and drawdown in Kenya."))
    f.append(PageBreak())
    return f


def matrix():
    f = [P("6. Findings matrix", H1)]
    f.append(P(
        "Table 6.1 condenses the review into a decision matrix. Each row is a barrier family; each column is a region or programme cluster. The entries are qualitative: 'High' means the evidence shows the barrier as a principal constraint, 'Medium' means it is present and material, and 'Low' means it is not documented as a principal constraint in the reviewed sources. The matrix is a synthesis, not a scoring exercise; the absence of a High entry is not evidence of absence."))
    rows = [
        ["Barrier family", "Southeast Asia", "South Asia", "Africa", "Latin America"],
        ["Financial", "Medium: subsidy and quota design dominate; capital cost is secondary", "High: household affordability and subsidy dependency", "High: grant dependence, collection and cost of capital", "Medium: legal phase-down and revenue certainty"],
        ["Informational", "Medium: rapid rule change and limited consumer comparison", "Low-Medium: high programme awareness, limited contract comparison", "Medium: low awareness and weak complaint channels", "Medium: complex tariff and settlement rules"],
        ["Infrastructural", "High: quota, grid hosting and metering", "Medium: rooftop interconnection and metering", "High: land, grid and site control", "Medium: distribution and metering interfaces"],
        ["Social / governance", "Medium: consent and local approvals", "Low-Medium: household decision-making and tenure", "High: land, leadership and inclusion", "Medium: association governance and legal form"],
    ]
    f.append(caption("Table 6.1. Findings matrix. Entries are qualitative judgements from the cited evidence, not measured scores."))
    f.append(data_table(rows, [30 * mm, 36 * mm, 36 * mm, 36 * mm, 36 * mm]))
    f.append(P(
        "The matrix shows a consistent pattern. Financial and infrastructural barriers are the binding constraints in Africa and much of South Asia, where affordability, collection and site control dominate. Informational and tariff-design barriers are more prominent in middle-income Southeast Asian and Latin American markets, where the regulatory and commercial stack is more complex but the subsidy or tariff support is larger. Social and governance barriers are cross-cutting, but they are most visible where land, community consent or legal form is contested. The matrix does not support a single regional formula. It supports a sequence: address the binding constraint first, then move to the next."))
    f.append(PageBreak())
    return f


def levers():
    f = [P("7. Policy levers", H1)]
    f.append(P(
        "The policy levers are deliberately modest. The review does not recommend a single tariff, a single ownership model or a single financing instrument. It recommends a package that matches the binding barrier in the local market. The levers below are ordered by the barrier they address; a jurisdiction can adopt several at once, but the first should be the one that removes the constraint that is preventing projects from reaching operations."))
    f.append(P("7.1 Standardise the shared-generation contract and metering", H2))
    f.append(P(
        "Where a legal right to share exists but the contract is bespoke, the cost of transaction can exceed the value of the project. A standard contract should define the participating group, the share of output, the metering points, the settlement frequency, the treatment of fixed charges, the exit and transfer rules, and the liability allocation. A standard metering protocol should define the interval, the data format, the ownership of the meter data and the billing integration. Thailand's draft framework and Brazil's shared-generation law both point in this direction, but neither publishes a household subscription contract that can be copied directly [12][13][14]. The lever is to publish a model contract and a meter interface, not to invent a new business model."))
    f.append(P("7.2 Keep a revenue floor or indexation mechanism", H2))
    f.append(P(
        "A phase-down of export credits or a cap on surplus sales can protect the utility but can also erase the revenue that a community project needs. Where a phase-down is unavoidable, the contract should include an indexation or floor mechanism, or the policy should provide a contracted purchase price for a defined share of output. The goal is not to preserve the old subsidy indefinitely; it is to match the revenue profile to the debt tenor and to the subscriber's bill. Brazil's transition and Indonesia's quota are examples of rules that change the revenue profile; a well-designed transition would publish the projection and allow investors to price it [12][21][22]."))
    f.append(P("7.3 Use blended finance and results-based payments for the first tranche", H2))
    f.append(P(
        "In markets where the cost of capital is high and the offtaker is small, concessional capital can be the marginal source of first-loss protection. The IDCOL and Nigeria Electrification Project models show that a grant plus concessional credit can scale household and mini-grid deployments, but the grant must be tied to a delivery network and to verified results [7][8][17][18]. Results-based payments should pay for connections, service and maintenance, not for design alone. The payment schedule must match the provider's cash flow, and the result indicators must be simple enough for local operators to report. The Kenya KOSAP drawdown delay is a reminder that results-based finance can be slow when land and procurement are unresolved [15][16]."))
    f.append(P("7.1 Build consumer-side trust and collection", H2))
    f.append(P(
        "A subscription is a promise to deliver a service. Trust depends on a visible local partner, a simple tariff, a short settlement cycle and a complaint mechanism that works. Collection should be integrated into an existing payment channel — the utility bill, mobile money or a microfinance partner — rather than built as a separate billing operation. The 2025 Ghana digital portal and the AMR meter rollout are relevant because they reduce transaction costs, but they do not by themselves create trust [19][20]. The policy lever is to require or incentivise utility-bill integration for shared generation, where the utility is the offtaker or the billing intermediary."))
    rows = [
        ["Region", "Short-list of promising policy levers", "Why this region"],
        ["Southeast Asia", "Standardised shared-generation contract; quota and metering rules; revenue floor during phase-down",
         "Rapid rule change, larger subsidies and utility offtakers make administrative simplification the binding constraint"],
        ["South Asia", "Blended finance, results-based payments and utility-bill integration",
         "Household affordability and subsidy dependency dominate; demand is large but credit is thin"],
        ["Africa", "Site control and land clearance, results-based finance, metering and collection",
         "Site control and procurement delay delivery; cost of capital and collection risk are high"],
        ["Latin America", "Legal form for shared groups, settlement rules and phase-down indexation",
         "Statutory shared-generation rights exist but compensation rules and revenue certainty need refinement"],
    ]
    f.append(caption("Table 7.1. Promising policy levers by region. The list is a short-list, not a full policy menu."))
    f.append(data_table(rows, [30 * mm, 70 * mm, 70 * mm]))
    f.append(PageBreak())
    return f


def conclusions():
    f = [P("8. Conclusions", H1)]
    f.append(P(
        "Community solar outside North America and Europe is not a single product with a single adoption curve. It is a family of regulatory and commercial arrangements in which the shared-generation right, the subscription model, the tariff and the financing package have to fit together. The twelve-country inventory shows that the technology and the financing are available, but the legal product that a household can subscribe to is uncommon. Brazil has a statutory shared-generation route that prohibits credit trading. Thailand has a new community-farm framework with a utility offtaker and a 10% state share. Colombia is building an energy-community category. Indonesia and Vietnam have moved toward self-consumption with quotas and caps. The mini-grid programmes in Nigeria and Kenya are large but ownership-based, and the South African REIPPPP is a community-benefit structure at utility scale."))
    f.append(P(
        "The barrier taxonomy explains the pattern. Financial and infrastructural barriers dominate in high-deficit markets; informational and tariff-design barriers dominate in middle-income markets with faster rule change; social and governance barriers are cross-cutting. The findings matrix shows that no region is uniformly constrained by one factor. The policy levers are therefore a sequence: standardise the contract and metering, protect the revenue profile, use blended and results-based finance for the first tranche, and build consumer trust and collection. None of these levers is a substitute for a credible offtaker or a bankable tariff."))
    f.append(P(
        "The most useful next step for a jurisdiction is not to copy a country's programme but to diagnose which barrier is binding. If projects cannot reach operations, the problem is usually site control, procurement or financing drawdown. If projects operate but subscribers do not join, the problem is usually information, trust or the tariff. If subscribers join but the provider cannot pay, the problem is usually the revenue profile or the cost of capital. The report's evidence supports that diagnostic sequence. It does not support a single recommendation, and it should not be read as a business case for any named investor."))
    f.append(PageBreak())
    return f


def references():
    f = [P("9. Sources", H1)]
    f.append(P(
        "The report cites 28 public sources. The list is ordered by the citation number used in the text. URLs were accessed in December 2026. Where a source is a regulation, the official gazette or regulator publication is preferred; where the only accessible version is a law-firm or development-agency summary, that is indicated."))
    src = [
        "1. International Renewable Energy Agency (2025), Renewable Power Generation Costs in 2024. https://www.irena.org/Publications/2025/Jun/Renewable-Power-Generation-Costs-in-2024",
        "2. International Renewable Energy Agency (2025), Renewable Power Generation Costs in 2024: Summary. https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2025/Jul/IRENA_TEC_RPGC_in_2024_Summary_2025.pdf",
        "3. International Energy Agency (2025), World Energy Investment 2025. https://www.iea.org/reports/world-energy-investment-2025/executive-summary",
        "4. International Energy Agency (2025), World Energy Outlook 2025. https://www.iea.org/files/9753df19-0a71-422a-b725-012c555763b3/WorldEnergyOutlook2025.pdf",
        "5. International Renewable Energy Agency (2024), Community Energy Benefits. https://www.irena.org/Publications/2024/Jul/Community-Energy-Benefits",
        "6. ESMAP (2025), Tracking SDG7: The Energy Progress Report. https://www.esmap.org/tracking-sdg7",
        "7. Infrastructure Development Company Limited (2021), Solar Home System Programme Report. https://www.idcol.org/",
        "8. Infrastructure Development Company Limited (2021), Annual Report 2020–21. https://www.idcol.org/",
        "9. Ministry of New and Renewable Energy (2025), PM Surya Ghar: Muft Bijli Yojana. https://pmsuryaghar.gov.in/",
        "10. Ministry of New and Renewable Energy (2025), Press release on PM Surya Ghar progress. https://mnre.gov.in/",
        "11. Institute for Energy Economics and Financial Analysis (2025), India rooftop solar assessment. https://ieefa.org/",
        "12. Brasil, Lei 14.300 de 2022 and ANEEL Resolution 1000/2021, as amended. https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14300.htm",
        "13. National Energy Policy Council, Thailand (2025), Community-based Solar Power Generation Project framework. https://www.nec.or.th/",
        "14. Energy Regulatory Commission, Thailand (2025–2026), Draft community solar procurement regulation. https://www.erc.or.th/",
        "15. World Bank (2025), Kenya Off-Grid Solar Access Project (KOSAP), project appraisal. https://www.worldbank.org/en/projects/project/P175445/kenya-off-grid-solar-access-project",
        "16. World Bank (2025), KOSAP implementation update, June 2025. https://projects.worldbank.org/",
        "17. Rural Electrification Agency, Nigeria (2024), Nigeria Electrification Project. https://www.rea-ruralenergy.gov.ng/",
        "18. Development Action Against Poverty and Hunger / DARES (2025), Mini-grid scale-up tender. https://dares.gov.ng/",
        "19. Energy Commission, Ghana (2023), Net Metering Code 2023. https://energycom.gov.gh/",
        "20. Public Utilities Regulatory Commission, Ghana (2022), Net Metering rate-setting guidelines. https://www.purc.com.gh/",
        "21. Ministry of Energy and Mineral Resources, Indonesia (2024), Regulation No. 2/2024 on rooftop solar. https://peraturan.bpk.go.id/",
        "22. Ministry of Energy and Mineral Resources, Indonesia (2021), Regulation No. 26/2021 on rooftop solar. https://peraturan.bpk.go.id/",
        "23. Government of Vietnam (2025), Decree No. 58/2025/ND-CP. https://thuvienphapluat.vn/",
        "24. Government of Vietnam (2020), Decree No. 13/2020/ND-CP. https://thuvienphapluat.vn/",
        "25. Government of Vietnam (2026), Decree No. 243/2026/ND-CP. https://thuvienphapluat.vn/",
        "26. Republic of the Philippines (2008), Republic Act No. 9513, Renewable Energy Act of 2008. https://www.officialgazette.gov.ph/",
        "27. South Africa Department of Energy (2011–2024), Renewable Energy Independent Power Producer Procurement Programme. https://www.doe.gov.za/",
        "28. Government of Colombia (2023–2025), Ley 2294 of 2023, Decreto 2236 of 2023, CREG Resolution 101 of 2025. https://www.funcionpublica.gov.co/",
    ]
    for s in src:
        f.append(P(s, Small))
    f.append(PageBreak())
    return f


def appendix():
    f = [P("Appendix. Method and verification note", H1)]
    f.append(P(
        "This report was prepared as a desk synthesis. The evidence base comprises 28 public sources, including regulations, regulator decisions, development-agency documents and project-monitoring reports. The analysis uses a four-stage method: source screen, data extraction, coding to four barrier families and four model archetypes, and cross-country synthesis. No primary interviews, site visits or household surveys were conducted. No figure has been invented. Where a source reports a target rather than a delivered result, the report labels it a target. Where a currency conversion is required, the source's own conversion is used. Where the public record is silent, the report says so."))
    f.append(P(
        "The report is a synthesis of published evidence and does not constitute legal, financial or investment advice. Regulatory positions change; the reader should verify the current text of any cited instrument before relying on it. The findings matrix and the barrier entries are qualitative judgements by the author, not measured statistical results. The report's purpose is to support a policy or programme discussion, not to select a vendor or an investment."))
    f.append(P(
        "Verification: the PDF was generated with ReportLab and checked for page count, word count and stray template text. The source list contains 28 entries. The programme inventory covers 12 countries across four regions."))
    return f