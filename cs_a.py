# -*- coding: utf-8 -*-
"""Front matter, executive summary, scope, method and programme landscape."""
from common import P, B, caption, data_table, Small, H1, H2, H3, Body, Bullet, TableHead, TableCell, Title, Subtitle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors


def title_page():
    f = []
    f.append(Spacer(1, 30 * mm))
    f.append(P("Community solar outside the North Atlantic", Title))
    f.append(P("Viability and adoption barriers of community-solar subscription programmes for residential consumers in Africa, South Asia, Southeast Asia and Latin America", Subtitle))
    f.append(Spacer(1, 7 * mm))
    f.append(P("A cited research report with a programme inventory, barrier taxonomy, regional case snapshots and policy levers", Small))
    f.append(Spacer(1, 14 * mm))
    rows = [
        ["Report type", "Research report (desk synthesis, no primary fieldwork)"],
        ["Coverage", "12 countries across 4 regions: Southeast Asia, South Asia, Africa and Latin America"],
        ["Sources", "28 named public sources with URLs; figures attributed to publisher and year"],
        ["Evidence base", "National regulations and tariff rules, regulator and utility filings, development-agency evaluations, project monitoring reports, law-firm regulatory analyses"],
        ["Date", "4 December 2026"],
        ["Status", "Final. Estimates are labelled; figures are attributed."],
    ]
    t = Table([[Paragraph(a, Small), Paragraph(b, Small)] for a, b in rows], colWidths=[38 * mm, 127 * mm])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9fb3c0")),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eef3f7")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]))
    f.append(t)
    f.append(Spacer(1, 10 * mm))
    f.append(P("This report synthesises published evidence only. It does not interview developers, regulators or households, and it does not provide a business case for any named investor. Where a figure is an author's estimate or an analytical projection, it is marked as such.", Small))
    f.append(PageBreak())
    return f


def executive_summary():
    f = [P("Executive summary", H1)]
    f.append(P(
        "Community solar — shared renewable generation that a household can subscribe to without owning or leasing rooftop capacity — is often described as a mature model in the United States and parts of Europe. Outside those markets it is fragmented, experimental and, in most countries, not yet a distinct legal category. This report inventories 12 active or planned programmes in Southeast Asia, South Asia, Africa and Latin America, maps their regulatory, subscription, tariff and financing arrangements, and uses a four-category barrier taxonomy to explain why household uptake remains thin. The evidence does not support a single regional answer. It supports a narrower, more useful conclusion: the binding constraints are usually the contract architecture, the tariff treatment of exported or shared energy, and the credibility of the offtaker — not the cost of the panels. IRENA's 2025 assessment put the global weighted-average levelised cost of utility-scale solar PV at USD 0.043/kWh in 2024, 90% below its 2010 level, and total installed cost at USD 691/kW [1]. Capital is no longer the main obstacle at utility scale. It remains one at household scale, because a subscription has to cover interconnection, metering, billing, credit risk and a return to the developer or utility."))
    f.append(P(
        "Four findings recur across the inventory. First, regulation is catching up slowly and unevenly. Thailand's 1,500 MW community-solar framework, approved by the National Energy Policy Council in October 2025, caps each site at 10 MW, sets a feed-in tariff of THB 2.25/kWh and gives a Provincial or Metropolitan Electricity Authority a 10% share in each project company; the draft procurement regulation was still in public consultation at the end of 2025 [13][14]. Indonesia abolished net metering for new rooftop customers through MEMR Regulation 2/2024 and replaced capacity caps with a system quota, leaving households with on-site consumption only [21][22]. Vietnam capped surplus sales at 20% of generation under Decree 58/2025, and a 2026 decree extended the option to detached houses [24][25]. Brazil created a shared-generation route for civil associations under Law 14.300/2022 and ANEEL Resolution 1000/2021, but prohibits the sale of energy credits to third parties [12]."))
    f.append(P(
        "Second, the dominant delivery model is not subscription. It is ownership financed by microfinance, or a regulated utility-offtake deal. IDCOL's Bangladesh programme had installed about 4.13 million solar home systems and reached about 18 million people by the time of its published account, using 56 partner organisations and blended finance of USD 504.5 million in credit plus USD 96.62 million in grants [7][8]. Nigeria's Nigeria Electrification Project had commissioned 173 mini-grids serving more than 100,000 connections and had 215 more in the pipeline as of late 2024; the systems average about 475 consumers, or roughly 2,375 people, and more than 95% run on renewable energy [17][18]. India's PM Surya Ghar is a household rooftop subsidy, not a shared scheme, yet it shows how large a subscription-like demand response a simple, tariff-linked subsidy can create: 6.91 million households were covered by 26 November 2025, with USD 2.25 billion released in subsidies, against a target of one crore households by March 2027 [9][10][11]."))
    f.append(P(
        "Third, tariff design determines whether a shared scheme is bankable. Thailand's THB 2.25/kWh is a capped purchase price, not a retail markup; Brazil's Law 14.300/2022 phases down compensated-energy components; Indonesia's abolition of net metering removes the revenue stream that justified a rooftop system for an evening-peaking household; Vietnam's 20% export cap limits the upside of a partially self-consumed system; and Ghana's 2023 net-metering code permits up to 500 kW per installation, with the PURC setting the credit rate [12][19][21][22][23][24]. A scheme that lets a household subscribe to a neighbour's array but cannot settle a monthly credit at the margin will not scale, regardless of how attractive the headline price is."))
    f.append(P(
        "Fourth, implementation friction is measurable and often larger than design. Kenya's KOSAP had reached only 31 of 57 planned community mini-grids, serving about 15,235 prospective users, with EUR 33.4 million of a EUR 34.2 million commitment undrawn at mid-2025, after land-acquisition and procurement delays [16]. That is not a failure of the community-solar idea. It is a failure of site control, environmental clearance, funding drawdown and operating-model design — the same risks that any subscription programme must price."))
    f.append(P(
        "The report's findings matrix distinguishes four barrier families: financial (upfront cost, financing cost, currency, credit risk), informational (awareness, contract literacy, trust, language), infrastructural (grid hosting, metering, connectivity, land) and social/regulatory (tenure, gender, community consent, licensing, tariff eligibility). The cross-region pattern is that financial and infrastructural barriers dominate in Africa and South Asia, while informational and tariff-design barriers dominate in middle-income Southeast Asian and Latin American markets where subsidies are larger but rules change quickly. The policy levers are correspondingly different: standardised shared-generation contracts and metering in the middle-income markets; blended finance, off-take guarantees and results-based payments in the high-deficit markets."))
    f.append(P(
        "The short answer to the viability question is conditional. Community solar is technically and economically viable where (i) a legal entity can hold a shared-generation right, (ii) a regulated counterparty can settle monthly credits without a retail-rate subsidy, (iii) metering is automated and the settlement period is short, and (iv) the subscriber's credit risk is either collected through the utility bill or funded by a results-based mechanism. It is not viable as a generic label applied to any shared solar array. The rest of this report explains why, with country evidence and explicit estimates."))
    f.append(PageBreak())
    return f


def scope_method():
    f = [P("1. Scope, definitions and method", H1)]
    f.append(P("1.1 What is being studied", H2))
    f.append(P(
        "The brief asks for an inventory of active and planned community-solar or shared-solar subscription programmes in non-North-American, non-European markets, and for an assessment of regulatory structures, subscription models, tariff designs and financing arrangements. For this report, a community-solar programme is one in which a group of households or a community obtains electricity from a shared generation asset, and in which at least some participants do not own the asset. A subscription programme is a narrower case: the participant pays a recurring fee or receives a recurring credit for a defined share of output or delivered energy, and the provider retains ownership or operation. The distinction matters because many programmes in scope are ownership-based solar home systems, mini-grids or community-owned projects. They are included where they illustrate the subscription value chain — aggregation, metering, billing, tariff settlement and last-mile distribution — and are labelled as such in the inventory."))
    f.append(P(
        "The report covers Africa, South Asia, Southeast Asia and Latin America. It excludes North America and Europe, including transatlantic projects and European-owned developments outside their home markets, because the brief treats those markets as the mature baseline rather than the object of study. It also excludes utility-scale generation sold only to wholesale markets, unless a residential or community subscription element is visible. Programme scale is recorded as reported by the publisher; where sources give a target rather than an operating figure, the table says so. The evidence cut-off is December 2026. Publication dates range from 2014 to 2026, with priority given to documents published or updated after 2023."))
    f.append(P("1.2 Method", H2))
    f.append(P(
        "This is a desk-based synthesis. The method had four stages. First, a source screen: official regulations and regulator decisions, ministry and utility documents, development-agency evaluations and project documents, peer-reviewed and practitioner analyses, and law-firm regulatory notes. Second, a data extraction: for each programme, record the legal basis, the legal form of the shared entity, the subscription or ownership basis, the tariff or compensation rule, the financing mix, the operating counterparty, the reported scale, and the status (pilot, active, expansion, stalled or pending). Third, a coding exercise: assign each programme to one of four barrier categories and to one of four model archetypes — collective ownership, third-party subscription, utility-offtake with community benefit, and household ownership with a shared-output incentive. Fourth, a synthesis: compare countries within and across regions, extract best practices, and derive policy levers. The analysis is qualitative; no statistical inference is claimed."))
    f.append(P(
        "Sources were weighted by proximity to the decision. A regulation or regulator decision outranks a law-firm summary; a regulator summary outranks a project announcement; an announcement outranks a commentary. Where sources conflict, the report states the conflict rather than choosing silently. Figures are attributed in the text or table to the publisher and year. Estimates are labelled 'estimate' or 'author's estimate'. Projections are labelled 'target' or 'projection'. No figure has been converted between currencies without stating the source's own conversion, and no source has been replaced by a plausible number when it was unavailable."))
    f.append(P("1.3 What the report does not do", H2))
    f.append(P(
        "It does not conduct primary interviews, site visits or household surveys. It does not model subscriber willingness to pay, because the published evidence does not support a credible common price across the twelve countries. It does not recommend a single tariff, technology mix or financing structure. It does not assess corporate PPAs, data-centre demand or industrial offtake, which are outside the residential subscription question. Finally, it does not claim that the absence of a documented subscription programme means absence of demand; it may mean absence of disclosure."))
    f.append(PageBreak())
    return f


def landscape():
    f = [P("2. Programme and instrument landscape", H1)]
    f.append(P(
        "The inventory distinguishes four instrument families. The first is a shared-generation right: a legal route by which multiple consumers can contract with one generator and settle through a single connection. Brazil's shared generation and Colombia's energy communities are examples. The second is a community-farm or community-solar programme with a local community as the participating group, as in Thailand's proposed 10 MW projects. The third is a household or small-customer rooftop scheme with net metering or net billing, which creates a prosumer but not necessarily a shared asset. The fourth is an off-grid or mini-grid subscription, where a provider owns the asset and the household pays a recurring connection or usage charge. Most real programmes combine two or more families; the inventory records the primary legal mechanism and notes the others."))
    f.append(P(
        "Table 2.1 is a programme inventory. It is deliberately compact: the analytical detail is in the thematic sections, and the country cases in Section 5. The status column reflects public information at the cut-off. 'Pending' means the framework has been approved but procurement or final regulation is incomplete; 'active' means operating or delivering; 'expansion' means a funded scale-up."))
    data_rows = [
        ["Country / region", "Programme and instrument", "Model and scale", "Tariff or compensation", "Status"],
        ["Thailand — Southeast Asia",
         "Community-based Solar Power Generation Project; National Energy Policy Council framework; draft ERC procurement regulation",
         "Ground-mounted VSPP, max 10 MW per site; national target 1,500 MW; PEA/MEA offtaker; PEA subsidiary to hold 10% of project company",
         "Feed-in tariff THB 2.25/kWh; 25-year non-firm PPA; community bill discounts for eligible residential users",
         "Framework approved 27 Oct 2025; draft regulation in consultation; not yet issued"],
        ["Indonesia — Southeast Asia",
         "MEMR Regulation 2/2024 on rooftop solar connected to the grid",
         "Household and small commercial customer; on-site use only; system quota per grid; 10-year grandfathering for existing systems",
         "Net metering abolished; no export credit; advanced meter provided by the utility; parallel-operation charges waived",
         "In force 31 Jan 2024; implemented"],
        ["Vietnam — Southeast Asia",
         "Decree 58/2025/ND-CP on self-production and self-consumption; Decree 243/2026/ND-CP amendment",
         "Rooftop self-consumption, under 100 kW for individual houses; surplus sale to EVN",
         "Surplus capped at 20% of generation (2025); amendment extends eligibility to detached houses; earlier 8.38 US cents/kWh FIT closed 31 Dec 2020",
         "In force from 3 Mar 2025; amendment 26 Jun 2026"],
        ["Philippines — Southeast Asia",
         "Republic Act 9513 (Renewable Energy Act of 2008); net-metering and feed-in-tariff rules",
         "End-user systems up to 100 kW; 11,707 registered end-users, 101.469 MWp at 31 Dec 2023; 82 FIT projects, 1,369.945 MW endorsed in Jan 2024",
         "Net metering at the distribution utility's blended generation cost; FIT at a fixed rate for at least 12 years",
         "Active; net metering and FIT both operating"],
        ["India — South Asia",
         "PM Surya Ghar: Muft Bijli Yojana; residential rooftop subsidy",
         "Household rooftop, not shared generation; 1 crore households targeted by Mar 2027; 6.91 million covered by 26 Nov 2025; 4.9 GW across about 1.6 million households by Jul 2025",
         "Subsidy up to 40%; outlay INR 75,021 crore; INR 37,989 crore released by Nov 2025; estimated 1,000 BU and 720 Mt CO2 avoided over 25 years",
         "Active; on track but below the 2025 trajectory"],
        ["Bangladesh — South Asia",
         "IDCOL Solar Home System programme; 56 participating organisations",
         "Household SHS, ownership financed through microfinance or cash; about 4.13 million systems; about 18 million people; 15-year programme from 2003",
         "Subsidy and concessional credit; USD 504.5 million credit and USD 96.62 million grant disbursed to partners to Dec 2020",
         "Active and mature; declining increment"],
        ["Nigeria — Africa",
         "Nigeria Electrification Project; DARES scale-up; NERC mini-grid permits",
         "Privately owned solar-hybrid mini-grids and standalone solar; 173 commissioned mini-grids, 215 in pipeline, about 21.5 MW; average 475 consumers per site; DARES target 4.05 million people through mini-grids",
         "Performance-based grants; tariff regulated; interconnection mini-grids up to 10 MW and isolated up to 5 MW after the 2025 NERC change",
         "Active; pipeline depends on grant replenishment"],
        ["Kenya — Africa",
         "Kenya Off-Grid Solar Access Project (KOSAP); World Bank IDA credit",
         "14 counties; 83 mini-grids and 343 standalone systems in the KPLC scope; 31 of 57 community mini-grids built, about 15,235 users; USD 150 million mobilised",
         "Results-based finance and tariff-regulated mini-grid tariffs; O&M for seven years with renewal option",
         "Active but behind schedule; 98% of the REREC commitment undrawn at Jun 2025"],
        ["South Africa — Africa",
         "Renewable Energy Independent Power Producer Procurement Programme (REIPPPP)",
         "Utility-scale wind and solar, not residential subscription; 2.5% minimum local-community shareholding, up to 5%; 40% South African entity participation; 12–30% black ownership; 20-year PPAs",
         "Competitive tender with a price cap; community trusts receive dividends; R29 billion forecast community income; more than 31,000 jobs",
         "Active across multiple bid windows"],
        ["Brazil — Latin America",
         "Law 14.300/2022; ANEEL Resolution 1000/2021, as amended",
         "Shared generation for consortiums, cooperatives, civil associations and condominium associations; no sale of credits to third parties",
         "Compensation under the Electricity Compensation System; phase-down of tariff components; no credit trade",
         "In force; implementing regulation amended through 2024"],
        ["Colombia — Latin America",
         "Ley 2294 of 2023; Decreto 2236 of 2023; CREG Resolution 101 of 2025; National Development Plan energy-communities programme",
         "Energy communities and collective self-generation; registration with the Ministry of Mines and Energy; 1.9 million people without reliable electricity in rural areas as of 2020",
         "Public funding for installation, operation and maintenance; tax incentives; CREG rules for collective generators and settlement",
         "Framework in force; programme deployment at early stage"],
        ["Ghana — Africa",
         "Energy Commission Net Metering Code 2023; PURC rate-setting guidelines 2022; SREP programme",
         "Customer-generators up to 500 kW per installation; residential, non-residential and industrial categories; 37 electromechanical and 350 bidirectional AMR meters deployed in pilots",
         "Credit at a PURC-approved rate; annual or quarterly settlement; credits cannot cover fixed charges, levies or taxes",
         "Active; digital application portal launched Dec 2025"],
    ]
    f.append(caption("Table 2.1. Inventory of active or planned community-solar, shared-generation and household subscription-adjacent programmes. Sources are cited in the text and listed in the Source list. 'Target' means an approved or stated objective, not a delivered result."))
    f.append(data_table(data_rows, [21 * mm, 38 * mm, 42 * mm, 43 * mm, 23 * mm]))
    f.append(P(
        "Twelve countries are represented: Thailand, Indonesia, Vietnam and the Philippines in Southeast Asia; India and Bangladesh in South Asia; Nigeria, Kenya, South Africa and Ghana in Africa; and Brazil and Colombia in Latin America. The brief's minimum of eight countries across three regions is therefore met with a margin, and the four-region structure is represented. The inventory is not a census. It is a purposive sample of programmes that are either explicitly community-shared or are the nearest documented substitute for a residential subscription. The sampling frame is the set of programmes that appeared in official, regulatory or development-agency sources consulted for this review; absence from the table is not evidence of absence in the market."))
    f.append(P(
        "The instrument landscape has a clear imbalance. Shared-generation rights are rare and mostly recent: Brazil 2022, Colombia 2023, Thailand 2025. Household net-metering rules are older and more widespread, but they govern a single customer's own system rather than a shared one. Mini-grid and solar-home programmes are numerous and often large, but they are ownership or connection models, not subscriptions to a shared solar plant. This imbalance is the central puzzle of the report. The technology is available, the financing is sometimes available, and the policy interest is visible. The legal product that a household can actually subscribe to is still uncommon."))
    f.append(PageBreak())
    return f