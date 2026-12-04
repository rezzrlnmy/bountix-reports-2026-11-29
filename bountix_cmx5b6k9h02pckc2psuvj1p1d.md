# Research Report: Decentralized Renewable Microgrids for Remote and Off-Grid Communities — Technology Pathways, Financing Models, and Deployment Case Studies Worldwide

**Order reference:** cmx5b6k9h02pckc2psuvj1p1d  
**Bounty reference:** cmx5b5rba02owkc2prwkojsg8  
**Date:** 4 December 2026  
**Domain:** research report

---

Decentralized renewable microgrids — islanded or undergrid systems that generate, store and distribute power to a cluster of households, businesses and public facilities — have moved from demonstration to a material share of the off-grid electricity mix. In 2024, off-grid renewable technologies served 86.0 million people worldwide, including 31.4 million beneficiaries of solar home systems and 3.9 million people served by solar mini-grids, alongside 9.9 million by hydropower. [1][2] The distribution is uneven: IRENA's 2025 statistics record 1.09 million Tier-1 solar mini-grid connections and 2.76 million Tier-2+ connections at end-2024, with Africa accounting for 719,000 Tier-1 connections and Asia for 364,000, while Oceania is recorded at zero in that table even though island programmes are active. ESMAP and IRENA use different definitions, so the two aggregates should not be added: ESMAP's 2024 assessment puts mini-grids at nearly 48 million people at a Tier-4-or-better level of service, and counts 29,400 additional planned mini-grids projected to connect over 35 million people. [3]

Three findings organise this report. First, technology choice is a reliability and logistics decision before it is a cost decision: the cheapest LCOE on paper is worthless if the fuel truck does not arrive or the battery cannot be replaced. Second, financing, not generation, is the binding constraint — for mini-grids, about half of the levelised cost of delivered electricity comes from financing costs, and the cost of capital for access projects in Africa is roughly three to four times that of transmission and distribution in advanced economies. [4] Third, the most consistent lesson across cases is that operations and maintenance, and the commercial relationship with customers, determine whether a system is still running in year five. [5][6]

The report covers four technology families (solar–diesel hybrids, all-renewable solar-plus-storage, wind-plus-battery, and mini-hydro), five financing and ownership models, and ten case studies across sub-Saharan Africa, South and Southeast Asia, Latin America and the Pacific. Sources are field evaluations, development-agency and donor reports, and peer-reviewed technical assessments published between 2018 and 2026; every figure is attributed to its source, and where sources disagree or a figure is not reported, the text says so rather than interpolating.


# Executive summary

- Scale. In 2024 off-grid renewables served 86.0 million people; solar mini-grids served 3.9 million and hydropower 9.9 million. ESMAP's more conservative mini-grid estimate is about 48 million people at Tier 4+ service, with 29,400 planned mini-grids projected to add over 35 million connections.

- Technology. Solar dominates new capacity; diesel remains the firm backup in most hybrids. IRENA's 2023 guidebook gives investment of USD 4,000–7,000/kW for solar-battery and USD 4,500–13,000/kW for wind-battery, against USD 300–800/kW for diesel, with LCOE ranges of 30–100 and 35–120 US cents/kWh respectively. A global review of 161 case studies finds decentralized off-grid LCOEs from 0.03 to 1.00 US$/kWh (2021), with 100% renewable systems averaging 0.29 US$/kWh and being about 24% more costly than hybrids where both were assessed.

- Cost of electrification. Least-cost electrification at Tier 3 across 40 Sub-Saharan African countries is about US$0.14/kWh, or US$0.07 per person per day, with Tier 2 at about US$0.20/kWh.

- Financing. USD 425 million was invested in mini-grids in 2023, 66% of it debt, 30% equity and 4% grants. Results-based financing had disbursed about USD 350 million since 2018, with a further USD 733 million committed.

- Reliability and maintenance. The recurring failure is operational, not technical: a Mozambican utility mini-grid suffered two months of outage tied to Cyclone Idai and scored 1/5 on reliability, while an Ugandan study documented failures and customer discomfort in otherwise well-sized systems.

- Affordability. Tariffs cluster between roughly US$0.28 and US$0.53/kWh for the cases that report a volumetric rate, plus connection fees of US$39 to more than US$50 that are often the real barrier for poor households. Tonga's outer-island tariff has stayed near TOP 91.86/kWh despite large solar additions.

- Case evidence. Ten cases show outcomes from 100% household connection with 24/7 supply on three Tongan islands to 80% household connectivity in rural Jharkhand, with capacities from 13.5 kW to 178 kWp and from 63 households to about 700.

- Implication. Mini-grids are best treated as a portfolio of assets with differentiated tariff, O&M and grid-interaction strategies, not as a single product to be replicated.


# 1. Scope, method and evidence base

The brief asks for an assessment of technology pathways, financing models and deployment outcomes for decentralized renewable microgrids serving remote, rural and island communities. This report covers systems from a few kilowatts to a few hundred kilowatts, excluding large centralized plants and, with one exception, solar home systems sold to individual households. Where a case includes both a mini-grid and a household-level product, the mini-grid is the subject and the household product is noted only where it explains the economics.

The method is a structured documentary review rather than primary data collection. Sources were selected to cover three evidence types: peer-reviewed technical and socio-economic assessments (for example HOMER-based sizing studies and impact evaluations), development-agency and donor material (IRENA, ESMAP/World Bank, IEA, ADB, DFAT, UNDP), and project or programme documents (utility and fund reports). Currency and cost years differ across sources; costs are presented in the source's own year and, where the source gives a conversion, in US dollars. No new modelling was performed, and no figure has been re-estimated.

Three limitations matter for interpretation. Case studies are typically small, single-village and monitored for short periods, so they rarely establish durability beyond five years. Tariff data are rarely comparable because connection fees, block structures, subsidies and the counterfactual (kerosene, diesel, or a weak grid) differ. And the evidence base is biased toward projects that were evaluated for funding or academic purposes, which tends to favour systems that worked. Accordingly, cost and reliability statements in this report are ranges with source qualifiers, and the word 'reported' is used deliberately where a figure comes from a single case rather than a systematic sample.


# 2. Technology pathways


## 2.1 Architecture and the three archetypes

Almost every microgrid is the same system with different ratios: generation (solar PV, wind, hydro, diesel), storage (lead-acid, lithium-ion, occasionally flow or hydrogen), a controller or energy management system, distribution and metering, and a customer interface (prepaid meter, smart card, mobile money). Three archetypes recur. Diesel-dominated hybrids use a small PV array and battery to cut fuel, with the generator as the capacity anchor. Solar-dominant hybrids run on PV and batteries most hours and start the diesel only on extended cloudy periods or for peak loads. All-renewable systems size storage and curtailment to cover the worst credible period, which is expensive but removes fuel logistics. The useful metrics are renewable energy share, diesel litres per kWh, autonomy hours, and the cost of the last kilowatt-hour at the meter — not the cost of the panel.

Islanded operation changes the design problem. Without a neighbouring grid to absorb surplus, the controller must curtail generation or dump load, and a single failed diesel unit or battery bank can end supply. A 2020 study of Easter Island found that a conventional PV/battery combination could meet demand only by being oversized, producing 73% energy loss; adding wind, pyrolysis and alternative storage divided that loss by about five. [7] The implication is architectural: resource diversity and a small amount of firm capacity often beat a larger single-technology plant, even when the single technology has the lower headline LCOE.


## 2.2 Solar–diesel hybrids

Solar–diesel hybrids are the most common configuration in the global stock. The World Bank's 2022 estimate of 21,500 mini-grids and about 48 million people found roughly half solar or solar-hybrid, 35% hydro, 10% fossil-only and 5% other technologies. [3] IRENA's guidebook puts hybrid investment at USD 3,000–6,000/kW including battery, with LCOE of 50–100 US cents/kWh and O&M of 10–20% of investment per year once battery replacement and generator maintenance are included. [8] A review of hybrid mini-grids finds LCOE ranges of US$0.54–0.77/kWh for PV/diesel hybrids, against US$0.40–0.61 for solar PV and US$0.92–1.30 for diesel alone — hybrids sit between their two parents and are usually the least-cost option where fuel is expensive but not absent. [9] The design question is the diesel runtime target. A generator that runs two hours a day for cold start and peak shaving is worth keeping; one that runs because the controller lacks adequate forecasting is an expensive liability, and fuel logistics, spare parts and technician skills become the real constraints. In practice the best hybrids are those where the diesel is genuinely rare and the community accepts that outages are possible during multi-day cloud or flood events.


## 2.3 All-renewable solar-plus-storage

All-renewable solar-plus-storage removes fuel entirely and is the reference design for islands and high-diesel-cost settings. IRENA's guidebook gives investment of USD 4,000–7,000/kW and LCOE of 30–100 US cents/kWh, with O&M of 10–15% per year because battery replacement dominates. [8] The global LCOE review is more encouraging on trend: average LCOE for 100% renewable systems fell about 9% a year between 2016 and 2021, from 0.54 to 0.29 US$/kWh, and the median across 161 cases was 0.29 US$/kWh. [10] The same review finds 100% renewable systems about 24% more costly than hybrids where both were assessed, which is consistent with the capital-intensive nature of long-duration storage.

Battery chemistry and duration drive the outcome. Lithium-ion is now the default for daily cycling; lead-acid is cheaper at the point of purchase but has shorter life and lower usable depth of discharge, which changes the effective cost per delivered kWh. In the Brazilian Amazon case, a 178 kWp PV plant with 100 kW diesel and a battery bank was re-sized with three storage scenarios and the choice between them turned on lifecycle cost rather than headline capital cost. [11] For practitioners, the practical rule is to size storage to the evening and overnight load plus a defined reserve for the worst week, then accept a modest amount of curtailment or load shedding rather than over-insuring against a rare event that has not occurred in the monitoring period.


## 2.4 Wind-plus-battery

Wind is a resource, not a technology choice: the same turbine can be marginal or excellent depending on wind speed, shear, turbulence and access. IRENA's guidebook gives wind-battery investment of USD 4,500–13,000/kW, the widest band in the comparison, reflecting site quality and balance-of-plant costs, with LCOE of 30–100 US cents/kWh and O&M of 5–15% per year for turbine servicing. [8] Wind is most valuable where it produces when PV does not — often at night or in the monsoon — which can cut storage requirements, but only if the site is genuinely windy and the community will accept turbines, cabling and visual change. The Rapa Nui/Easter Island assessment recorded community resistance to wind projects as a significant barrier despite good resource, which is a reminder that social licence is a technical input. [12] Wind also raises maintenance complexity: a remote site without a local technician may face months of downtime for a yaw or blade issue that a solar array would not suffer.


## 2.5 Mini-hydro and pico-hydro

Mini-hydro has the lowest LCOE range in the IRENA guidebook: 5–30 US cents/kWh, investment of USD 500–10,000/kW and O&M of only 2–5% of investment per year, assuming about a 20-year life. [8] Those figures hold only where head and flow are adequate and the conveyance is protected; Nepal's fleet of more than 1,800 micro-hydro plants serving over 340,000 households by 2021, with about 38 MW installed against a potential of more than 50 MW, shows both the potential and the limits. [13][14] The constraint is not the turbine but the surrounding system: catchment and sediment management, seasonal flow, the cost of conveying power to dispersed loads, and single-point failure at one turbine. A 40 kW plant that serves 124 households plus mills and pumps behaves very differently from a 40 kW plant that serves a single enterprise, and the latter is a private mini-grid rather than a public service.


## 2.6 Cross-cutting design issues

Three cross-cutting issues recur across the technology comparison. Storage duration should be matched to the load shape, not to a generic 24-hour assumption; a two-hour battery may be sufficient for a village with evening lighting and phone charging and insufficient for a clinic with refrigeration. Metering and telemetry determine whether tariffs can be cost-reflective and whether failures are detected before customers notice them. And the asset base includes non-generation items — poles, cables, meters, controls, spare parts and training — that are often underestimated in early designs and that dominate the cost of keeping the system alive. Table 1 consolidates the technology comparison, with the caveat that the cost bands are order-of-magnitude and strongly dependent on diesel price, fuel distance, labour and subsidy.


**Table 1. Comparison of technology stacks for decentralized renewable microgrids**

| Technology stack | Typical project capacity | Investment cost (USD/kW) | LCOE range (US cents/kWh) | Reliability profile | Suitable geographic / social context |
|---|---|---|---|---|---|
| Solar–diesel hybrid | 10–1,000 kWp PV; cases span 23.5 kW (India) to 178 kWp (Brazil); diesel 100–1,000 kW | 3,000–6,000 (with battery) | 50–100 | High availability if fuel logistics are secured; diesel runtime often a minority of hours but a large share of fuel cost | Dense rural loads, existing fuel supply chains, grid connection that may fail |
| All-renewable solar + battery | 5–500 kWp; 2–4 h storage typical; 178 kWp in one Amazon case | 4,000–7,000 | 30–100 | 95–99% availability with 2–4 h autonomy; seasonal and multi-day cloud risk | Low load density, islands, high diesel or fuel-import cost, strong policy support |
| Wind + battery | 10–500 kW; site-dependent | 4,500–13,000 | 30–100 | Capacity factor varies from poor to strong; 5–15% O&M (turbine servicing) | Strong and consistent wind, accessible site, community consent to wind structures |
| Mini / micro-hydro | 10–5,000 kW; Nepal fleet about 38 MW across 1,800+ plants | 500–10,000 | 5–30 | High where flow is perennial; single-point failure at the turbine; sedimentation risk | Hilly terrain, perennial stream, load within reach of the conveyance line |
| Diesel only (reference) | 10–1,000 kW | 300–800 | 35–120 | High availability; O&M at least 10% of investment per year; fuel is the cost driver | Reference benchmark and transitional backup only |

*Sources: IRENA (2023) guidebook investment and O&M ranges; hybrid-system LCOE review (2023); global LCOE review (2023); project cases cited in Section 4. Costs are order-of-magnitude and depend on diesel price, fuel distance, labour and subsidy. Capacity ranges reflect project cases, not a market distribution.*


# 3. Cost, financing and ownership


## 3.1 What LCOE does and does not capture

Levelised cost of electricity compares the lifetime cost of a system with its lifetime output. It excludes connection costs, collection losses, subsidy, and the value of reliability to the customer. For off-grid planning, the more relevant metric is the levelised cost of delivered electricity, which includes the cost of connecting each household and the cost of serving load that is low or seasonal. The distinction is large: least-cost electrification at Tier 3 across 40 Sub-Saharan African countries is about US$0.14/kWh, or US$0.07 per person per day, while Tier 2 is about US$0.20/kWh. [15] Those figures are least-cost averages, not tariffs, and they assume a technology choice that may not be available locally. They are nevertheless useful as a sanity check: if a project's all-in cost per kWh is far above the least-cost range for its tier, the gap is usually connection, financing or low load factor rather than panel price.


## 3.2 Capital cost and the cost of capital

Mini-grid capital is front-loaded, in hard currency, and spread over a long amortization period, while revenues are in local currency and depend on household willingness to pay. The result is that financing cost dominates. For mini-grids, about half of the levelised cost of delivered electricity comes from financing costs; bringing the cost of capital to advanced-economy levels would reduce project costs by up to 25%, making basic electricity services affordable for about 40 million more people. [4] The IEA's 2023 analysis adds that reducing the cost of financing for mini-grid projects by up to 40% would cut overall project costs by about 25%, allowing an additional 35 million people to afford a basic bundle and 5 million an essential one. [4] This is why blended finance and guarantees are not technicalities: they change the discount rate more than they change the hardware.

The investment pipeline is small relative to need. ESMAP reports USD 425 million invested in mini-grids in 2023 (excluding results-based financing), of which 66% was debt, 30% equity and 4% grants, and notes USD 350 million of results-based financing disbursed since 2018 plus USD 733 million committed under newly approved projects. [3] Practitioner accounts add that mini-grids need long-term patient capital with low return expectations, and that lengthy procurement exposes developers to bridge finance at punitive rates. [16] Concessional first-loss tranches and blended structures can crowd in commercial capital: a DFI report describes a EUR 19 million investment by EDFI ElectriFI with the EIB and Triodos supporting WeLight's solar mini-grids in more than 120 Malagasy villages, with USD 20 million of SEFA concessional funds blended with USD 50 million of commercial capital into a USD 70 million project. [17] The pattern is consistent: concessional money is used to de-risk early construction, not to subsidise consumption forever.


## 3.3 Ownership and tariff models

Five models recur, and they differ less in technology than in who bears demand risk, who sets the tariff, and who maintains the asset.

Pay-as-you-go. Mobile-money installment payment with remote top-up and disconnection has transformed household solar and is now spreading to mini-grids. Kenya is the strongest market in East Africa for PAYGo, accounting for nearly 60% of the region's market, and by February 2023 the government had 62 fully operational mini-grids with 28 more under construction, with a regulatory cap of 1 MW per project. [18] The model improves cash flow and affordability for the household, but it creates dependence on payment agents, consumer-protection rules and data, and it works best where the customer base is numerous and similar. For low-consumption, high-connection-fee settings, PAYGo on the connection itself matters more than PAYGo on the energy.

Community cooperatives and community ownership. Nepal's micro-hydro schemes are typically community- or ward-owned with public support, and the model aligns maintenance incentives with the beneficiaries. The trade-off is governance: collection discipline, tariff approval and conflict resolution can be slower than in a commercial operator, and a poorly governed cooperative can under-collect precisely when the battery needs replacing. Community ownership is strongest where the community has the technical capacity or a credible training pathway to run the plant.

Utility concessions and utility-owned systems. Where a national utility owns or operates mini-grids, the advantage is regulatory continuity and existing distribution skills; the risk is that the utility treats the mini-grid as a social service and under-recovers costs. Mozambique's FUNAE has developed 98 mini-grids, 99% of them exclusively, with about 11.6 MW and around 11,000 connections. [19] (The same source documents Nigeria's market: 11 isolated renewable mini-grids serving about 9,100 people with about 236 kW, of which GVE and Nayo account for about 92 kW and 99 kW respectively, and a Bisanti tariff of NGN 208/kWh, about US$0.58.) [19][20] Concessions can work where the contract specifies capacity, connections, reliability and tariff review, and where the utility has the balance sheet to finance the distribution asset separately from generation.

Donor-funded pilots. Grants are effective at proving models and covering connection costs that households cannot pay, but pilots often end at the point of generous subsidy. The Lamwo experience in northern Uganda is a caution: 25 solar-hybrid mini-grids serving more than 2,500 households and 150 businesses became operational only in June 2022, about six years after the project began, after initial bids of US$0.52/kWh were judged politically unacceptable and subsidies covering 65–75% of capital cost lowered the price to about US$0.30/kWh. [19] The delay is the finding: procurement, financing and community agreements can take longer than construction, and a pilot that depends on a grant can leave no operator with an incentive to hold the tariff at the subsidised level afterwards.

Blended finance. Blended structures combine concessional or grant capital with commercial debt or equity to improve the risk-adjusted return, usually through a first-loss tranche, a guarantee, a concessional loan or results-based payments. They are most useful at the early stage, when a single project is too small for a commercial bank and too large for a grant. The REPP/AMDA roundtable emphasizes portfolio-level blending — a concessional tranche combined with diversification across instruments and geographies — rather than project-by-project subsidies. [16] Results-based financing adds a performance link: payment after verified connections, uptime or consumption, which aligns money with outcomes but requires credible measurement and can be slow to disburse. [4]


## 3.4 Tariff affordability and the household

Affordability has two parts: the connection cost and the recurring charge. Connection fees are often the binding constraint because they are paid once, up front, by households with no savings. Uganda's UGX 140,000 (about US$39) connection fee includes wiring, bulbs, meters and sockets; India's Jargatoli fee of Rs 1,700–2,700 is a similar barrier. [6][21] Recurring charges vary widely with block structure: Jargatoli prices a 0.5 HP pump at Rs 20 per hour and a 5 HP pump at Rs 78 per hour, which is defensible for commercial users but opaque for households. [21] The benchmark matters more than the number: a tariff is affordable relative to what the household was paying for kerosene, phone charging and diesel, and relative to the value of the services it enables. That is why Fiji's claim that solar costs about eight times less than its grid tariffs is a useful comparison in one direction but not a household affordability measure. [22] Tonga's experience shows the opposite risk: after large solar additions, the outer-island tariff remained about TOP 91.86/kWh, close to the 2013 design level, because subsidies and O&M are still recovered through the price. [23][24] Table 3 sets out the price signals reported in each case, with the benchmark and the main qualifier.


**Table 3. Tariff and affordability indicators by case**

| Case | Price signal reported | Benchmark and qualifier |
|---|---|---|
| 1. Nigeria | NGN 160 → NGN 190/kWh (≈US$0.45–0.53 at the source's own conversion) | Above national grid tariffs; below the informal 'pass the neighbour' generator, per the market review |
| 2. Uganda | UGX 1,000/kWh (≈US$0.28) plus UGX 140,000 connection (≈US$39) | Connection fee is a large up-front barrier; volumetric rate is low but thin |
| 3. Mozambique | Expected tariff US$0.37/kWh; optimized system 1.3× that (≈US$0.48) | Already near the assumed affordability ceiling; improves only with lower capex or higher load |
| 4. India | ₹100 per 28 days for two LEDs and a charger; ₹20/h for 0.5 HP; ₹78/h for 5 HP; ₹1,700–2,700 connection | Use-based pricing protects revenue but is unintuitive; blocks obscure the effective per-kWh cost |
| 5. Nepal | Community-set; not quantified in the summary sources | Comparability is limited by heterogeneous scheme sizes and subsidy levels |
| 6. Indonesia | Not reported; savings expressed as fuel (Rp1.17 bn/yr) and emissions | No household price signal, so affordability cannot be assessed from the source |
| 7. Mexico | 1.5 kWh/household/day included in an isolated system; tariff not reported | Demand cap keeps unit cost low; affordability is inferred, not measured |
| 8. Brazil | Not reported in the techno-economic study | Cost conclusions are scenario-based, not tariff observations |
| 9. Fiji | Solar about 8× below current grid tariffs (ratio only) | Compares solar with the grid, not with the displaced diesel; absolute household tariff not given |
| 10. Tonga | TOP 91.86/kWh, close to the 2013 design level (USD 0.52/kWh on three islands) | Project reduced fuel exposure, not the headline tariff; subsidies and O&M still recovered through tariff |

*Sources: the case studies in Section 4.*


# 4. Deployment case studies

The ten cases below are grouped by region and chosen to cover the technology and financing range rather than to maximise count. Each states its jurisdiction, capacity, population or customers, the price or reliability evidence that was reported, and the engagement or ownership arrangement. Table 2 consolidates the matrix required by the brief; the narrative then adds what the numbers do not show.


## 4.1 Sub-Saharan Africa

Nigeria — Gbamu Gbamu, Ogun State. Gbamu Gbamu is a trading village in Ogun State that grew around agriculture and commerce. A solar-hybrid mini-grid commissioned with 85 kWp of PV (more than 300 panels) and about 275,000 kWh of annual output now serves roughly 700 households, above the 500 originally expected, including 36 mid-scale commercial users and 100 small commercial and social users. Tariffs began at an average of NGN 160/kWh (about US$0.45 at the time) and were reviewed to NGN 190/kWh, a move toward cost recovery. The commercial share is the economic story: lighting and phone charging cover household demand, but pumps, mills and shops provide a disproportionate share of revenue. The source does not publish a continuous availability figure; the evidence is capacity, consumer counts and tariff history. Engagement was driven by developer community agreements and a tariff review rather than a formal cooperative, and the lesson is that a small number of commercial customers can determine whether a connection package is solvent. [25] At national scale, the World Bank's market assessment found 11 isolated renewable mini-grids serving about 9,100 people with about 236 kW, with GVE and Nayo accounting for about 92 kW and 99 kW. [19]

Uganda — Kyamugarura and Kanyegaramire, Kyenjojo District. Two solar PV mini-grids, each with 13.5 kW of panels (54 modules at 250 Wp), serve two villages in western Uganda. A connection fee of UGX 140,000 (about US$39) is charged per customer and includes house wiring, bulbs, meters and sockets; customers then pay UGX 1,000/kWh (about US$0.28) in cash, receiving a token for a prepaid smart card. The study is diagnostic rather than promotional: it assesses operation, the causes of failures, the causes of customer discomfort and customer behaviour, and concludes that the systems are reliable, cost-effective alternatives to the generators they displace while documenting specific weaknesses that need attention. [6] The affordability lesson is that the volumetric rate is low enough to be usable but thin enough that losses and demand growth determine viability, and that a US$39 connection fee is a serious barrier for the poorest households. Engagement centred on the connection process and consumer communication rather than joint ownership.

Mozambique — Mavumira, Sofala Province. Since 2019, part of Mavumira has been connected through a 30 kW solar PV mini-grid providing 130 kWh/day to 63 households, plus one school, one health centre, one administrative office, 41 small shops, 19 residences and one carpentry business. Reliability is the weak point: the provincial delegate reports two months of breakdown, associated with Cyclone Idai's impact on Sofala in March 2019. The authors rate economic activities and safety highly (5 and 4 on a 1–5 scale) but reliability of supply and effectiveness of local governance at 1 and 2, and argue that local operations and maintenance skills must be built or the system will fail. In scaling scenarios the optimised future system is 1.3 times more expensive than the expected tariff of US$0.37/kWh, so the business case improves only with lower capital cost or higher load. [5] The case is a public-utility model delivering access, with a tariff already close to the assumed affordability ceiling, and it shows why a technically adequate plant can still be a fragile one.


## 4.2 South and Southeast Asia

India — Jargatoli, Gumla, Jharkhand. Jargatoli is served by a 23.5 kW solar PV-with-storage system installed in 2016 and completed by 2018, serving 124 households plus 19 small pumps, three rice hullers, two flour mills and two shops; more than 80% of households are now connected. The commercial block is the point: pumping and processing loads are worth more per connection than lighting. Tariffs are prepaid blocks — Rs 100 buys two LED bulbs and a phone charger for 28 days, a 0.5 HP pump costs Rs 20 per hour and a 5 HP pump Rs 78 per hour — with a connection fee of Rs 1,700–2,700. [21] Use-based pricing protects revenue from under-consumption but makes the tariff unintuitive, and the effective per-kWh cost depends on consumption. The case sits against a national backdrop in which 1,467 MW of mini-grid capacity had been installed by January 2022 and all villages were declared electrified, so mini-grids now serve the hardest-to-reach pockets rather than a clear frontier.

Nepal — national micro-hydro programme. Nepal is the clearest example of mini-hydro as a mainstream pathway: more than 1,800 micro-hydro plants supplied over 340,000 households in remote rural areas by 2021, with about 38 MW installed against a potential of more than 50 MW; a 2023 inventory puts mini and micro-hydro at 38.8 MW plus 2.7 MW of local hybrid grids. [13][14] Most schemes are community- or ward-owned, with public support or subsidy covering capital and local tariff-setting. Where head and flow are adequate, mini-hydro has the lowest LCOE in the IRENA guidebook (5–30 US cents/kWh) and the lowest O&M intensity (2–5% of investment per year). [8] The constraints are catchment and sediment management, seasonal flow, the cost of conveying power to dispersed loads, and single-point failure at one turbine. The national programme also illustrates the difference between installed capacity and reliable service: a fleet is not the same as a maintained fleet.

Indonesia — Semau Island, East Nusa Tenggara, with Sumba context. Semau operates a hybrid of 450 kWp of solar PV and a 1,380 kW diesel generator. The province reports fuel savings of up to Rp1.17 billion a year and 180 tonnes of CO2 avoided in 2024, but renewable output is still only 10–12% of supply — a reminder that a large PV addition can coexist with a renewable share target being missed while diesel capacity is retained for stability. The Sumba Iconic Island programme targeted 95% renewable generation by 2020; PLN has closed some small diesel units (a 44 kW plant serving 413 customers was shut in 2024 with reported savings of Rp548 million a year), yet Waingapu still runs 9,450 kW of diesel alongside 2,000 kWp of solar, and one techno-economic study finds a 100% renewable PV-wind-battery configuration for Waingapu would have an LCOE of about US$0.22/kWh. [26][27] The engagement lesson is that diesel capacity is often kept as insurance, so fuel savings lag renewable share, and that tariff and reliability outcomes must be reported separately from generation mix.


## 4.3 Latin America

Mexico — Oaxaca. Iberdrola's 'Lights of Hope' programme, delivered with the social enterprise Iluméxico, brought isolated solar to communities that cannot be interconnected economically. In Río del Sol, 100 homes were powered in August 2021. A second phase reached 195 homes and about 800 people across San Pedro Pochutla, Matías Romero and San Juan Guichicovi, with isolated systems providing 1.5 kWh per household per day — enough for a few low-consumption lights, a small refrigerator or television and phone charging, not for productive machinery. [28][29] The model is corporate social investment co-financed with a local implementer, which lowers household capital cost but raises questions about maintenance and replacement after the programme ends. The 1.5 kWh/day envelope is the key design lesson: sizing to actual evening demand keeps unit costs low, and the reach of such programmes is limited by the fact that they are philanthro-capital interventions rather than regulated tariffs.

Brazil — Tunui-Cachoeira, Amazonas. An isolated solar-diesel microgrid near Tunui-Cachoeira in the municipality of São Gabriel da Cachoeira serves about 260 people — 200 from the Baniwa community and 60 from a military platoon — through 178 kWp of PV, a 100 kW diesel generator and a battery bank, supplying load 24 hours a day. Using load data collected from 28 June to 13 July 2022, a 2025 HOMER-based study compared three storage configurations (no battery, lithium-ion and lead-acid) and found that storage changes the economic balance between PV generation and diesel run-hours. [11] The case is instructive because it is a genuine isolated grid with a mixed customer base, including state security customers, rather than a household system. The co-design literature from the same region shows that communities often prefer a shared community microgrid with batteries to serve a school and internet connectivity over rooftop panels, which changes both the load profile and the business model. [30][31]


## 4.4 Pacific islands

Fiji — Fiji Rural Electrification Fund, Stage 1. The FREF is a public-private delivery model in which the government finances and an energy service company delivers solar mini-grids with battery storage, underground cabling, smart meters and remote monitoring. The first three Stage 1 sites — Yadrana on Lakeba (78.4 kW, 350 people, 78 households, four buildings), Salia on Kioa (118 kW, 411 people, 110 households, 26 buildings) and Yacata (78.4 kW, 270 people, 61 households, seven buildings) — total about 274.8 kW and serve 1,031 people in 249 households and 286 buildings, with indicative abatement of about 308 tonnes of CO2-equivalent a year. UNDP reports that solar generation costs in Fiji are around eight times lower than current grid tariffs, and the programme is designed to replace diesel generation that ran three to four hours a day. [22] A parallel International Solar Alliance programme has installed 73 kWp of PV with 68 kWh of storage across health and nursing facilities, including 8 kWp and 20 kWh at two rural health centres completed in November 2023. [22] The case shows a fund architecture that can absorb capital at scale, but also the dependency on a single delivery partner and on continued public finance for the next stages.

Tonga — Outer Islands Renewable Energy Project. The multi-donor project is adding 100 kWp of solar with 210 kWh of storage across '‘Uiha, Nomuka and Ha'ano, 60 kWp with 110 kWh at Ha'afeva, and 150 kWp with 295 kWh at Niuatoputapu, all with diesel backup and prepaid dual-tariff metering, plus rehabilitation of four existing 2013 mini-grids. The design team assessed annual diesel savings of about 0.48 million litres. [32] The critical finding is on tariffs: the average charge on the outer islands has sat at about TOP 91.86/kWh, close to the 2013 design level of USD 0.52/kWh on Vava'u, Ha'apai and '‘Eua (and USD 0.76 on the Niuas). The project reduces fuel exposure and CO2 but has not delivered a large tariff reduction, because subsidies and O&M are still recovered through the price. Tonga remained 85.56% diesel-fired in 2023, and on three islands the project moved household connection from 0% to 100% with 24/7 supply. [23][24][18] The case is the clearest illustration in this report that a project can achieve its engineering objectives and still leave the tariff where it was, which is a policy outcome as much as a technical one.


**Table 2. Case-study summary matrix**

| # | Location (jurisdiction) | Population served | Capacity | Primary technology | Financing model | Key outcome indicator |
|---|---|---|---|---|---|---|
| 1 | Gbamu Gbamu, Ogun State, Nigeria (SSA) | About 700 households | 85 kWp PV; 275,000 kWh/yr | Solar + diesel hybrid | Private developer with state partnership; grant and equity | 36 mid-scale and 100 small commercial/social customers; tariff NGN 160→190/kWh |
| 2 | Kyamugarura and Kanyegaramire, Kyenjojo, Uganda (SSA) | Two villages (customer count not published) | 13.5 kW PV each (54 × 250 Wp) | Solar PV mini-grid | Operator-financed; connection fee plus volumetric tariff | UGX 1,000/kWh (≈US$0.28) and UGX 140,000 (≈US$39) connection; failures and discomfort documented |
| 3 | Mavumira, Sofala, Mozambique (SSA) | 63 households plus school, health centre, office, 41 shops, 19 residences, 1 carpentry | 30 kW PV since 2019; 130 kWh/day | Solar PV mini-grid (FUNAE) | Public utility, national resources | Two months' breakdown (Cyclone Idai); reliability scored 1/5; optimized system 1.3× expected US$0.37/kWh tariff |
| 4 | Jargatoli, Gumla, Jharkhand, India (South Asia) | 124 households plus 19 pumps, 3 rice hullers, 2 mills, 2 shops | 23.5 kW PV + storage | Solar PV with storage | Private enterprise; grant/CSR support; prepaid tariff | Over 80% of households connected; blocks: ₹100/28 days (2 LEDs + charger), ₹20/h (0.5 HP pump) |
| 5 | Nepal (national rural programme, South Asia) | More than 340,000 households (2021) | About 38 MW micro-hydro; 38.8 MW mini/micro-hydro plus 2.7 MW hybrid grids | Mini/micro-hydro and local hybrid grids | Community/ward ownership with public subsidy and utility support | 1,800+ MHPs; low LCOE 5–30 ¢/kWh where resource is adequate |
| 6 | Semau Island, East Nusa Tenggara, Indonesia (Southeast Asia); Sumba context | Sumba: about 660,000 residents, 36,000 off-grid households (programme baseline) | 450 kWp PV + 1,380 kW diesel (Semau); Waingapu 9,450 kW diesel + 2,000 kWp solar | Solar–diesel hybrid, island grid | State utility (PLN) with private IPP/co-investment; utility-set tariffs | Rp1.17 bn fuel saving and 180 t CO2 avoided in 2024; RE share still 10–12% |
| 7 | Río del Sol and three municipalities, Oaxaca, Mexico (Latin America) | 100 homes (phase 1); 195 homes / about 800 people (phase 2) | Isolated PV systems; 1.5 kWh per household per day | Standalone solar (isolated microgrid) | Corporate social investment with a social enterprise implementer | 100 homes (2021) and 195 homes in phase 2; demand capped at 1.5 kWh/day per household |
| 8 | Tunui-Cachoeira, Amazonas, Brazil (Latin America) | About 260 (200 Baniwa, 60 military) | 178 kWp PV + 100 kW diesel + battery | Solar–diesel microgrid with storage | Operator-owned isolated grid; mixed community/state customers | 24 h/day operation designed; three storage scenarios compared (no battery, Li-ion, lead-acid) |
| 9 | Yadrana, Salia and Yacata, Fiji (Pacific) | 1,031 people; 249 households; 286 buildings | 274.8 kW PV across three sites (78.4 / 118 / 78.4 kW) | Solar PV + battery mini-grid | Public–private: government finance, private delivery, UNDP support | About 308 t CO2e/yr abatement; solar about 8× below current grid tariffs (ratio) |
| 10 | Outer islands ('Uiha, Nomuka, Ha'ano, Ha'afeva, Niuatoputapu), Tonga (Pacific) | 100% of households on three project islands (before: 0%) | 100 kWp/210 kWh; 60 kWp/110 kWh; 150 kWp/295 kWh; plus 2013 grid rehabilitation | Solar PV + storage with diesel backup | Multi-donor (Australia, ADB) with the utility concession | About 0.48 million litres diesel/yr avoided; tariff TOP 91.86/kWh, roughly flat since 2013 |

*All figures as reported in the cited source; capacities are installed or planned as stated. SSA = sub-Saharan Africa. Population and capacity figures are not directly comparable across cases because they measure households, connections or people differently.*


# 5. Cross-case synthesis

Scale and structure. The cases span three orders of magnitude in capacity, from 13.5 kW to 178 kWp, and from 63 households to about 700. The smallest systems are often the most cost-effective per connection because the load is concentrated; the largest are more plausible as public services but depend on a utility or fund that can absorb the distribution cost. The pattern across regions is that solar plus a modest battery is the default, diesel remains the firm anchor where load is continuous or the resource is variable, and mini-hydro is dominant only where a suitable catchment exists.

Reliability is an operations outcome. The two cases with the most detailed reliability evidence both point the same way: Mavumira scored 1/5 on reliability after a cyclone-related outage, and the Ugandan study documented failures and customer discomfort in otherwise sound systems. [5][6] Generation sizing is rarely the binding constraint; fuel and spare-parts logistics, battery replacement planning, metering and a trained local technician are. Projects that plan only for commissioning should expect a decline in service quality in years three to seven, which is also when battery replacement falls due.

Community engagement shapes the load, not just the consent. The Brazilian co-design work found that communities often choose a shared microgrid to serve a school and internet connectivity instead of rooftop panels, and the Amazon impact evaluation found that some houses raised electricity demand by 300% after one year while about half improved income. [30][31] Demand growth is good for viability but can outpace the original design, which is why export limits, expansion paths and tariff review clauses matter at commissioning. The Mexican 1.5 kWh/day cap shows the opposite strategy: deliberate demand limits to keep unit costs low, at the price of constraining productive use.

Tariffs and subsidies. Reported tariffs cluster in a narrow band for volumetric charges (roughly US$0.28 to US$0.53/kWh) but differ enormously in connection fees, block structures and subsidy treatment. Tonga's flat tariff after a large solar build-out and Fiji's ratio-to-grid comparison both show that a low generation cost does not automatically become a low bill. [23][22] For practitioners, the defensible approach is to report a tariff bundle: connection fee, volumetric rate, block structure, subsidy per connection, and the counterfactual the household was using.

Data gaps. Very few cases publish continuous availability, fuel use per kWh and replacement costs over a full battery cycle. Where those data exist, they are usually in monitoring reports that are not peer-reviewed. This is the single biggest evidence gap for a sector that is being scaled by public money: the sector knows how to build systems and is still learning how to keep them running and how to price them.


# 6. Gaps, risks and recommendations

Six recommendations follow from the evidence. They are ordered by impact on cost recovery and service continuity, not by political ease.

- Price the whole bundle, not just the kWh. Require connection-fee affordability assessments (installments, subsidies or community funds) alongside volumetric tariffs, and report the effective monthly cost for a defined household and a defined commercial load. Without this, low per-kWh tariffs can coexist with low take-up.

- Use results-based and blended capital for the early stage, but plan the transition. Concessional first-loss tranches and guarantees can lower the cost of capital by enough to change project economics, but a pilot that ends with a grant leaves no operator incentive to hold the subsidised tariff. Contract for operation, maintenance and a path to cost recovery from day one.

- Treat battery replacement as a budgeted capital event. Include a replacement reserve or a replacement bond in the project financials, and specify chemistry and warranty in the tender. The 10–20% O&M bands in the IRENA guidebook exist precisely because batteries and generators fail on a different cycle from panels.

- Invest in local operations before scaling. A trained technician, a spare-parts kit and a service contract with a response-time commitment are cheaper than a second rollout of a failed system. The Mozambican and Ugandan cases both show that reliability scores are driven by local governance and skills as much as by hardware.

- Design for grid interaction and demand growth. Specify export or curtailment rules, expansion headroom and a tariff review mechanism at commissioning, especially where national grids are approaching. The Amazon cases show demand can triple quickly, while the Indian cases show grid arrival can change the value of a mini-grid overnight.

- Report comparable outcomes. Availability hours per year, litres of diesel per kWh, connection fees, monthly bill for a stated load, and replacement costs should be standard fields in every project report. The current evidence base is too case-specific to support sector-level cost claims.

The main risks are straightforward: fuel-price and currency exposure, tariff resistance when subsidies end, battery degradation outpacing revenue, and the administrative burden of multi-donor procurement that can delay commissioning by years as Lamwo illustrates. None is unique to renewables, but all are more costly in small, remote systems where the operator's margin is thin.


# 7. Conclusion

Decentralized renewable microgrids are technically mature and financially feasible in a growing set of contexts, but they are not a single product. Solar-diesel hybrids remain the pragmatic default where fuel is available; all-renewable solar-plus-storage wins where fuel is expensive or logistics are weak; mini-hydro is the lowest-cost option where a catchment exists; and wind is a site-specific supplement rather than a default. Across ten cases, the systems that performed best were those with a clear operating model, a tariff that covered the full cost bundle including replacement, and a local technician or cooperative with real authority. The systems that struggled were not under-equipped; they were under-financed for the operational phase and under-designed for the demand and maintenance that follow commissioning. The policy implication is to treat the connection and the first five years of operation as one investment, and to judge projects on delivered, affordable reliable service rather than on installed capacity alone.


# References

Sources are numbered in order of first citation. All were published between 2018 and 2026. Figures are reported as published; where a source gives a conversion or a range, that range is retained rather than converted to a single point.

1. IRENA (2025), Off-grid renewable energy statistics 2025, International Renewable Energy Agency, Abu Dhabi.

2. IRENA (2025), Off-grid renewable energy highlights 2025, International Renewable Energy Agency, Abu Dhabi.

3. ESMAP / World Bank (2024), Progress toward sustainable development goal 7: The Energy Progress Report 2024, chapter 1 (access to electricity).

4. IEA (2023), Financing Electricity Access in Africa, International Energy Agency, Paris.

5. Zebra, E.I.C. et al. (2023), Scaling up the electricity access and best strategies for a sustainable operation of an existing solar PV mini-grid: Mavumira village, Mozambique, Energy for Sustainable Development 72, 58–82.

6. Oguche, D. et al. (2022), Socio-economic analysis of solar photovoltaic-based mini-grids in rural communities: A Ugandan case study, Journal of Energy in Southern Africa 33(3).

7. Frontiers in Energy Research (2020), Benefits of a diversified energy mix for islanded systems, 8, 147.

8. IRENA (2023), Renewable energy for remote communities: A guidebook for off-grid solutions, International Renewable Energy Agency, Abu Dhabi.

9. A review of hybrid renewable energy systems in mini-grids for off-grid electrification in developing countries, Renewable and Sustainable Energy Reviews (2023).

10. Global LCOEs of decentralized off-grid renewable energy systems, Journal of Cleaner Production (2023), 1364-0321(23)00335-0.

11. Energies (2025), Techno-Economic Optimization of an Isolated Solar Microgrid: A Case Study in a Brazilian Amazon Community, MDPI 18(12), 133.

12. SD Strategies (2020), Easter Island: Transport and electricity profile, APEC workshop paper.

13. Government of Nepal / AEPC (2022), Nepal Energy Sector Synopsis Report 2022.

14. Energy Catalyst (2024), Country Guide: Nepal, UKRI Energy Catalyst.

15. Masoum, B. et al. (2023), The cost of electrifying all households in 40 Sub-Saharan African countries, Nature Communications 14, 5115.

16. REPP and AMDA (2023), How to unlock financing for mini-grids in Africa at scale through multi-stakeholder collaboration, Nairobi.

17. ADB (2023), DFI Working Group on Blended Concessional Finance for Private Sector Projects: Joint Report, March 2023 update.

18. IEA (2024), Kenya 2024, International Energy Agency, Paris.

19. World Bank, Mini Grids in Nigeria: A Case Study of a Promising Market, World Bank Group, Washington DC (2020).

20. STeARS (2022), How mini-grids can light up Nigeria's rural areas.

21. Centre for Science and Environment, Mini-grids in India: status, costs and lessons (2021 case-study update).

22. UNDP Pacific (2026), Illuminating maritime islands in Fiji: the Fiji Rural Electrification Fund (FREF) rollout.

23. DFAT (2024), Independent Completion Review: Australia's contribution to the multi-donor Tonga Outer Islands Renewable Energy Project.

24. Tonga Solar Demand Study (2023), Market Development Facility.

25. PeopleSuN / energypedia case study, Gbamu Gbamu mini-grid, Ogun State, Nigeria (drawing on Sesan et al., 2022).

26. Antara News (2025), Solar power becomes pillar of renewable energy transition in NTT.

27. OECD / Clean Energy Operations and Governance (2024), Sumba Island, Indonesia: firm power and hydrogen case study.

28. La Prensa Latina (2022), Solar energy empowers community in remote Mexican hamlet.

29. Mexico Business News, Iberdrola brings electricity to vulnerable communities in Oaxaca.

30. PNAS (2022), 119(49), e2207754119: co-designing hybrid renewable energy systems for off-grid communities in the Brazilian Amazon.

31. Trindade, A. et al. (2022), Impact evaluation of solar photovoltaic electrification: indigenous community case study in Brazilian Amazon, Environmental Sciences Proceedings 15(1), 16.

32. ADB (2023), Outer Island Renewable Energy Project: Environmental and Social Monitoring Report, January–June 2023.


## References

1. IRENA (2025), Off-grid renewable energy statistics 2025, International Renewable Energy Agency, Abu Dhabi.
2. IRENA (2025), Off-grid renewable energy highlights 2025, International Renewable Energy Agency, Abu Dhabi.
3. ESMAP / World Bank (2024), Progress toward sustainable development goal 7: The Energy Progress Report 2024, chapter 1 (access to electricity).
4. IEA (2023), Financing Electricity Access in Africa, International Energy Agency, Paris.
5. Zebra, E.I.C. et al. (2023), Scaling up the electricity access and best strategies for a sustainable operation of an existing solar PV mini-grid: Mavumira village, Mozambique, Energy for Sustainable Development 72, 58–82.
6. Oguche, D. et al. (2022), Socio-economic analysis of solar photovoltaic-based mini-grids in rural communities: A Ugandan case study, Journal of Energy in Southern Africa 33(3).
7. Frontiers in Energy Research (2020), Benefits of a diversified energy mix for islanded systems, 8, 147.
8. IRENA (2023), Renewable energy for remote communities: A guidebook for off-grid solutions, International Renewable Energy Agency, Abu Dhabi.
9. A review of hybrid renewable energy systems in mini-grids for off-grid electrification in developing countries, Renewable and Sustainable Energy Reviews (2023).
10. Global LCOEs of decentralized off-grid renewable energy systems, Journal of Cleaner Production (2023), 1364-0321(23)00335-0.
11. Energies (2025), Techno-Economic Optimization of an Isolated Solar Microgrid: A Case Study in a Brazilian Amazon Community, MDPI 18(12), 133.
12. SD Strategies (2020), Easter Island: Transport and electricity profile, APEC workshop paper.
13. Government of Nepal / AEPC (2022), Nepal Energy Sector Synopsis Report 2022.
14. Energy Catalyst (2024), Country Guide: Nepal, UKRI Energy Catalyst.
15. Masoum, B. et al. (2023), The cost of electrifying all households in 40 Sub-Saharan African countries, Nature Communications 14, 5115.
16. REPP and AMDA (2023), How to unlock financing for mini-grids in Africa at scale through multi-stakeholder collaboration, Nairobi.
17. ADB (2023), DFI Working Group on Blended Concessional Finance for Private Sector Projects: Joint Report, March 2023 update.
18. IEA (2024), Kenya 2024, International Energy Agency, Paris.
19. World Bank, Mini Grids in Nigeria: A Case Study of a Promising Market, World Bank Group, Washington DC (2020).
20. STeARS (2022), How mini-grids can light up Nigeria's rural areas.
21. Centre for Science and Environment, Mini-grids in India: status, costs and lessons (2021 case-study update).
22. UNDP Pacific (2026), Illuminating maritime islands in Fiji: the Fiji Rural Electrification Fund (FREF) rollout.
23. DFAT (2024), Independent Completion Review: Australia's contribution to the multi-donor Tonga Outer Islands Renewable Energy Project.
24. Tonga Solar Demand Study (2023), Market Development Facility.
25. PeopleSuN / energypedia case study, Gbamu Gbamu mini-grid, Ogun State, Nigeria (drawing on Sesan et al., 2022).
26. Antara News (2025), Solar power becomes pillar of renewable energy transition in NTT.
27. OECD / Clean Energy Operations and Governance (2024), Sumba Island, Indonesia: firm power and hydrogen case study.
28. La Prensa Latina (2022), Solar energy empowers community in remote Mexican hamlet.
29. Mexico Business News, Iberdrola brings electricity to vulnerable communities in Oaxaca.
30. PNAS (2022), 119(49), e2207754119: co-designing hybrid renewable energy systems for off-grid communities in the Brazilian Amazon.
31. Trindade, A. et al. (2022), Impact evaluation of solar photovoltaic electrification: indigenous community case study in Brazilian Amazon, Environmental Sciences Proceedings 15(1), 16.
32. ADB (2023), Outer Island Renewable Energy Project: Environmental and Social Monitoring Report, January–June 2023.
