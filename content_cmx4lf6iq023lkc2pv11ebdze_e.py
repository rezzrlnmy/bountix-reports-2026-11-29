from report_kit import P, B, N, C, TBL, h1, h2, h3, ref_style, body_small

SOURCES = [
"USDA National Agricultural Statistics Service (2014). 2012 Census of Agriculture: selected practices, CSA items. USDA NASS.",
"USDA National Agricultural Statistics Service (2015). Direct farm sales of food: results of the 2015 Local Food Marketing Practices Survey. USDA NASS.",
"USDA National Agricultural Statistics Service (2020). Direct farm sales of food: results of the 2020 Local Food Marketing Practices Survey. USDA NASS.",
"USDA National Agricultural Statistics Service (2024). 2022 Census of Agriculture: direct-to-consumer and CSA items. USDA NASS.",
"USDA Economic Research Service (2024). 2022 Census of Agriculture: direct sales chart. USDA ERS.",
"European CSA Research Group / Urgenci (2016). Overview of Community Supported Agriculture in Europe. CSA for Europe project.",
"Wilkes, B. (2019). A snapshot of Community Supported Agriculture in Australia and Aotearoa New Zealand 2018. Australian National University.",
"ABC News (2023). Community-supported agriculture helping first-generation farmers heal their land. ABC News (Australia), 6 November.",
"Morgan, E. H., Severs, M. M., Hanson, K. L., McGuirt, J., Becot, F., Wang, W., Kolodinsky, J., Sitaker, M., Jilcott Pitts, S. B., Ammerman, A. and Seguin, R. A. (2018). Gaining and maintaining a competitive edge: evidence from CSA members and farmers on local food marketing strategies. Sustainability, 10(7), 2177.",
"Sproul, T., Kropp, J. and Barr, K. (2015). The pricing of community supported agriculture shares: evidence from New England. Agricultural Finance Review, 75(3), 313-329.",
"Star Tribune (2024). Want to try a CSA this summer? These Minnesota farmers say come prepared to cook. Star Tribune, 1 April.",
"FairShare CSA Coalition and University of Wisconsin-Madison (2018). Marketing recommendations for community supported agriculture: member recruitment and retention. UW-Madison Local Food Marketing.",
"Practical Farmers of Iowa (2013, 2018). CSA retention reports and member retention survey results.",
"Kane, E. and Lohr, V. (1997). Membership retention in community-supported agriculture. In: CSA research literature; cited as a historical benchmark.",
"Galt, R. E., Bradley, K., Christensen, L. O. and Munden-Dixon, K. (2019). The (un)making of 'CSA people': member retention and the customization paradox in Community Supported Agriculture (CSA) in California. Journal of Rural Studies, 65, 172-185.",
"Galt, R. E. et al. (2017). What difference does income make for Community Supported Agriculture (CSA) members in California? Agricultural and Human Values.",
"Egli, L., Rüschhoff, J. and Priess, J. (2023). A systematic review of the ecological, social and economic sustainability effects of community-supported agriculture. Frontiers in Sustainable Food Systems, 7, 1136866.",
"Hanson, K. L., Xu, L., Marshall, G. A., Sitaker, M., Jilcott Pitts, S. B., Kolodinsky, J., Bennett, A., Carriker, S., Smith, D. and Ammerman, A. S. et al. (2022). Participation in cost-offset community supported agriculture by low-income households in the U.S. is associated with community characteristics and operational practices. Public Health Nutrition, 25, 1-25.",
"Pitt, S. B. J., Volpe, L. C., Sitaker, M., Belarmino, E. H., Sealey, A., Wang, W., Becot, F., McGuirt, J. T. and Ammerman, A. S. (2022). Offsetting the cost of community-supported agriculture (CSA) for low-income families: perceptions and experiences of CSA farmers and members. Renewable Agriculture and Food Systems, 37, 206-216.",
"Sulistyowati, C. A., Afiff, S. A., Baiquni, M. and Siscawati, M. (2023). Challenges and potential solutions in developing community supported agriculture: a literature review. Agroecology and Sustainable Food Systems, 47(6), 834-856.",
"Bonfert, B. (2022). Community-supported agriculture networks in Wales and central Germany: scaling up, out, and deep through local collaboration. Sustainability, 14(12), 7419.",
"de Cler, A.-P. (2026). Digital community supported agriculture? Exploring a cooperative platform model for fair work and governance. Internet Policy Review, 15(1).",
"Maye, D., Gorton, M., Morse, A., Tocco, B. and Steytler, M. (2025). Infrastructure support for short food supply chains: the current state of play in England and towards a research agenda. Agricultural and Food Economics, 13, 88.",
"City of Boston and Massachusetts Clean Energy Center (2024). Boston Delivers: e-bike logistics and CSA delivery pilot report. City of Boston.",
"Carmarthenshire County Council (2023). Feasibility study on sustainable logistic models of food distribution: final report.",
"Pahl Farms (2024). Corporate CSA program. Pahl Farms, Apple Valley, Minnesota.",
"CooperHealth (2024). Introducing Cooper's new Farm Fresh Produce program. CooperHealth blog, 18 June.",
"Penn State Extension (n.d.). Community Supported Agriculture (CSA). Penn State Extension.",
"Buecheler, L. and Bosch, G. (2023). Is community-supported agriculture a case of real utopia? The case of Germany. Hohenheim working paper 18.",
]

BLOCKS = [
P("7. A scaling-readiness framework", h1),

P("This section presents the CSA Scaling-Readiness Framework, an original diagnostic for comparing CSA operations and deciding whether to grow, densify, specialise, stabilise or partner. It is not a certification and it is not a prediction. It is a structured way to turn scattered evidence into a decision. The framework assumes that scaling is a portfolio of choices, not a single target: a farm may scale members while staying geographically fixed, or scale geography while keeping member numbers flat."),

P("The framework uses six dimensions, each rated from 1 (very weak) to 5 (very strong) with explicit anchors. The scores should be based on evidence the operator can document - retention data, route economics, harvest plans, staff time - not on impressions. A dimension rated 5 because it is politically important but operationally weak should be rated lower and flagged."),

TBL(
"Table 5. The CSA Scaling-Readiness Framework: six dimensions, evidence and scoring anchors.",
["Dimension", "Question it answers", "Evidence to collect", "1 / 3 / 5 anchors"],
[
["Demand durability", "Will members renew, and why do they leave?", "Renewal rates, churn reasons, share of new members replacing departed ones, switching behaviour.", "1: high unexplained churn, no data; 3: 15-20 percent annual loss with some reasons; 5: low churn, documented fit and reliable service."],
["Supply elasticity", "Can the farm add volume without new land or disproportionate labour?", "Yield per hectare, harvest calendar, labour hours per share, lease terms, equipment utilisation.", "1: fixed land and labour; 3: modest seasonal flexibility; 5: demonstrated ability to add volume with existing or leased resources."],
["Unit economics", "Does each member contribute after allocated costs?", "Price, share size, delivery cost, packing labour, payment terms, gross margin per member and per route.", "1: negative contribution; 3: positive but thin; 5: strong contribution after all allocated costs and a cash buffer."],
["Logistics density", "How many members can each drop-off or route serve at acceptable cost?", "Stops per route, members per stop, delivery cost per stop, cold-chain requirements, host reliability.", "1: fewer than 10 members per stop; 3: 20-30; 5: 40+ with stable hosts and predictable volumes."],
["Managerial capacity", "Can the operation coordinate more members without losing quality?", "Management hours per member, software use, compliance workload, staff skills, succession risk.", "1: owner does everything; 3: part-time coordination; 5: dedicated coordination, documented processes and backup."],
["Governance fit", "Do decision-making, risk-sharing and member voice match the growth model?", "Member agreement, governance documents, partner roles, data ownership, dispute resolution.", "1: informal and contested; 3: clear but untested; 5: written governance, shared risk and member voice in key decisions."],
],
[30 * 28.35, 38 * 28.35, 50 * 28.35, 52 * 28.35],
font=7.3,
),

P("The six dimensions produce a profile, not a single score. Two operations can both average 3.0 but require different responses: one may have strong logistics and weak supply elasticity, the other strong supply and weak logistics. Averaging hides the bottleneck. The report therefore recommends reading the profile as a set of constraints and asking which constraint, if relaxed, would most change the scaling decision."),

P("Five archetypes follow from the profile. Grow applies when demand durability, supply elasticity, unit economics and logistics density are all at least 3, and managerial capacity is adequate. The operation should add members or routes in a controlled sequence, with a pilot before full rollout. Densify applies when demand and unit economics are adequate but logistics density is low: the answer is more drop-off points, shared routes or larger shares, not more farms. Specialise applies when unit economics are strong but supply elasticity or crop diversity is weak: narrow the share, focus on a reliable core range and use add-ons or partners for breadth. Stabilise applies when unit economics or managerial capacity is below 3: pause expansion, fix the cost base and the operating system, and only then consider growth. Partner applies when the farm is strong in production or member relationships but weak in coordination, logistics or governance: work through an aggregator, platform or network rather than building the missing capability alone."),

P("Decision rules make the framework operational. If demand durability is below 3, do not increase acquisition spend; diagnose retention first. If unit economics are below 3, fix price, cost allocation or share design before adding routes. If logistics density is below 3, consolidate stops and measure cost per stop. If supply elasticity is below 3, pilot a second growing site or a supplier partnership before promising more members. If managerial capacity is below 3, invest in coordination, documentation or a coordinator before adding complexity. If governance fit is weak, choose a structure that distributes decision rights and risk explicitly, or use a partner with clear governance."),

P("The framework is intentionally simple enough for a farmer to use in a workshop and rigorous enough for an analyst to interrogate. Its limitations are discussed in Section 9. The most important is that the scores are judgement-based unless the operator has data. A workshop that produces a neat number but no evidence is less useful than one that produces a clear list of what to measure."),

P("8. A prioritised roadmap for operators", h1),

P("The roadmap translates the framework into a sequence of actions. It is prioritised by risk and time, not by ambition. The near term stabilises the operation and builds the data needed for later decisions. The middle term densifies existing routes and supply. The longer term uses hybrid models only when the earlier phases have produced evidence that the operation can absorb the added complexity."),

TBL(
"Table 6. Prioritised scaling roadmap, gates and indicators.",
["Phase", "Priority actions", "Indicators", "Go / no-go gate"],
[
["Phase 0: stabilise (0-6 months)", "Audit retention and churn; map all routes and stops; calculate contribution per member; document seasons and crop plans; appoint or designate a coordinator.", "Annual attrition and churn reasons; contribution per member; members per stop; management hours per member.", "Proceed only if contribution is positive and attrition reasons are documented. If not, fix price, cost or service before any expansion."],
["Phase 1: densify (6-18 months)", "Consolidate stops; pilot a second drop-off or route; test a smaller or seasonal share; improve scheduling and communication; negotiate a second growing site or supplier partnership.", "Stops per route; delivery cost per stop; new-member conversion; share size mix; yield and harvest reliability.", "Expand the next stop only if the pilot meets minimum volume and contribution targets. Do not add a second route at a loss."],
["Phase 2: diversify or partner (18-36 months)", "Add crop or product range through partners; test corporate or workplace demand; evaluate a platform or aggregator; formalise governance and data rules.", "Revenue mix; partner margins; platform or hub fees; member satisfaction; compliance workload.", "Use a hybrid model only if it improves total contribution and does not compromise quality or member trust."],
["Phase 3: institutionalise (36+ months)", "Scale through proven channels; build succession and systems; pursue institutional anchors; publish performance data.", "Sustained growth in members or routes; cost per member; resilience to shocks; staff and member retention.", "Scale only with a cash buffer, documented processes and a plan for the next constraint. Avoid channel expansion that outruns management capacity."],
],
[32 * 28.35, 46 * 28.35, 46 * 28.35, 46 * 28.35],
font=7.3,
),

P("Phase 0 is the most neglected and the most important. Most scaling failures are not caused by a lack of demand; they are caused by weak retention data, unclear cost allocation and unmanaged coordination. An operator that cannot state its contribution per member after delivery costs should not add a route. An operator that cannot explain why members left cannot fix the reason. The first six months should produce a simple operating model: who the members are, why they stay, what it costs to serve them, and what would have to be true for another member to be profitable."),

P("Phase 1 is where density is created. The cheapest route to more members is often not a new farm or a new customer segment but a new drop-off point or a better schedule at an existing one. The pilot should have a minimum volume, a maximum cost per stop and a defined end date. If the pilot fails, the learning is still useful: it identifies the missing demand, the missing host or the missing logistics partner. Success should be measured by contribution after all allocated costs, not by the number of boxes delivered."),

P("Phase 2 is where hybrid models enter. Corporate CSA, platforms and aggregators can each improve access to demand or coordination, but they also introduce new parties with their own goals. The test is whether the partnership increases total contribution and preserves member trust. A corporate programme that subsidises price may look attractive while reducing the farm's margin; a platform that lowers acquisition costs may increase coordination costs; an aggregator may improve logistics while compressing farm prices. Each should be piloted with clear exit criteria and a written data-sharing agreement."),

P("Phase 3 is about institutionalisation, not just growth. A scaling operation needs documented processes, backup management, a cash buffer and a view of the next constraint. Institutional anchors such as school, hospital or public procurement can provide stable demand, but they bring procurement rules, payment delays and nutrition standards. The operation should diversify its customer base enough to avoid dependence on a single anchor, while retaining enough volume per route to keep unit economics viable."),

P("9. Limitations and research gaps", h1),

P("This report is a synthesis of secondary evidence, not a primary study. It does not collect new data, interview operators or audit financial statements. The findings are therefore only as strong as the underlying sources, and several sources are small or geographically narrow. The Australian and New Zealand survey has 28 respondents; the Vermont study has 20 members and 24 farmers; the Boston pilot serves a few dozen households. These are useful for mechanisms and ranges, not for precise national estimates."),

P("Definitional variation remains the biggest threat to comparison. Different sources count farms, operations, members or consumers, and they use different reference periods. The US 2020 and 2022 figures are not directly comparable, and the European narrow and broad counts differ by a factor of more than two. The report flags these issues but cannot fully resolve them. Future work should adopt a common minimum dataset: CSA definition, advance-payment rule, share size, season length, price, delivery points, members per point, attrition reasons and contribution per member after allocated costs."),

P("The evidence on hybrid models is particularly thin. Corporate CSA programmes are often described in press releases without retention or unit-cost data. Platform cases are few and may be unusual. Aggregator studies focus on food hubs in one country. The report therefore treats the hybrid section as a set of design lessons rather than a ranking of models. More research is needed on failure and exit, not only success: how many CSA farms close, why, and what happens to members. That literature would do more to inform scaling decisions than another round of case studies of surviving operations."),

P("10. Conclusion", h1),

P("CSA is a resilient but modest model. It has persisted across high-income markets because it offers consumers a defined share of local produce, a direct relationship with a farm and a shared-risk arrangement that conventional retail does not. It has not become a mass model because its economics depend on a combination of advance payments, seasonal production, local logistics and committed members that is difficult to replicate at scale. The evidence does not support a simple claim that CSA is about to scale, nor one that it is inherently limited. It supports a more conditional conclusion: CSA can scale where demand is dense, retention is understood, unit economics are positive and the operation has the managerial capacity to coordinate growth."),

P("The practical message for operators is to sequence decisions. Stabilise retention and cost allocation first; densify routes and shares second; add hybrid models only when they improve total contribution; and use the six-dimension framework to decide whether the next step is growth, densification, specialisation, stabilisation or partnership. For policymakers and funders, the evidence suggests that support is most useful when it lowers the fixed costs of coordination, logistics and data, and when it requires operators to publish the metrics that make scaling decisions credible. For researchers, the gap is in failure, exit and unit economics, not in more descriptions of successful farms."),

P("Sources", h1),

P("The report uses 29 named sources, listed below. Peer-reviewed studies, official statistics, agency reports and operator disclosures are all included. Where a source is a case study or a pilot, that is noted in the text. The source list is also provided as a companion CSV file for reuse.", body_small),

P("USDA NASS (2014). 2012 Census of Agriculture: selected practices, CSA items.", ref_style),
P("USDA NASS (2015). Direct farm sales of food: 2015 Local Food Marketing Practices Survey.", ref_style),
P("USDA NASS (2020). Direct farm sales of food: 2020 Local Food Marketing Practices Survey.", ref_style),
P("USDA NASS (2024). 2022 Census of Agriculture: direct-to-consumer and CSA items.", ref_style),
P("USDA ERS (2024). 2022 Census of Agriculture: direct sales chart.", ref_style),
P("European CSA Research Group / Urgenci (2016). Overview of Community Supported Agriculture in Europe.", ref_style),
P("Wilkes, B. (2019). A snapshot of Community Supported Agriculture in Australia and Aotearoa New Zealand 2018. ANU.", ref_style),
P("ABC News (2023). Community-supported agriculture helping first-generation farmers heal their land.", ref_style),
P("Morgan, E. H. et al. (2018). Gaining and maintaining a competitive edge. Sustainability, 10(7), 2177.", ref_style),
P("Sproul, T., Kropp, J. and Barr, K. (2015). The pricing of community supported agriculture shares. Agricultural Finance Review, 75(3), 313-329.", ref_style),
P("Star Tribune (2024). Want to try a CSA this summer? Minnesota farmers on cooking what they receive.", ref_style),
P("FairShare CSA Coalition and University of Wisconsin-Madison (2018). Marketing recommendations for CSA: member recruitment and retention.", ref_style),
P("Practical Farmers of Iowa (2013, 2018). CSA retention reports and member retention survey results.", ref_style),
P("Kane, E. and Lohr, V. (1997). Membership retention in community-supported agriculture (historical benchmark).", ref_style),
P("Galt, R. E., Bradley, K., Christensen, L. O. and Munden-Dixon, K. (2019). The (un)making of 'CSA people'. Journal of Rural Studies, 65, 172-185.", ref_style),
P("Galt, R. E. et al. (2017). What difference does income make for CSA members in California? Agricultural and Human Values.", ref_style),
P("Egli, L., Rüschhoff, J. and Priess, J. (2023). A systematic review of the sustainability effects of CSA. Frontiers in Sustainable Food Systems, 7, 1136866.", ref_style),
P("Hanson, K. L. et al. (2022). Participation in cost-offset CSA by low-income households. Public Health Nutrition, 25, 1-25.", ref_style),
P("Pitt, S. B. J. et al. (2022). Offsetting the cost of CSA for low-income families. Renewable Agriculture and Food Systems, 37, 206-216.", ref_style),
P("Sulistyowati, C. A. et al. (2023). Challenges and potential solutions in developing CSA. Agroecology and Sustainable Food Systems, 47(6), 834-856.", ref_style),
P("Bonfert, B. (2022). Community-supported agriculture networks in Wales and central Germany. Sustainability, 14(12), 7419.", ref_style),
P("de Cler, A.-P. (2026). Digital community supported agriculture? Internet Policy Review, 15(1).", ref_style),
P("Maye, D. et al. (2025). Infrastructure support for short food supply chains in England. Agricultural and Food Economics, 13, 88.", ref_style),
P("City of Boston and MassCEC (2024). Boston Delivers: e-bike logistics and CSA delivery pilot report.", ref_style),
P("Carmarthenshire County Council (2023). Feasibility study on sustainable logistic models of food distribution: final report.", ref_style),
P("Pahl Farms (2024). Corporate CSA program.", ref_style),
P("CooperHealth (2024). Introducing Cooper's new Farm Fresh Produce program.", ref_style),
P("Penn State Extension (n.d.). Community Supported Agriculture (CSA).", ref_style),
P("Buecheler, L. and Bosch, G. (2023). Is community-supported agriculture a case of real utopia? The case of Germany. Hohenheim working paper 18.", ref_style),

P("Companion files", h2),
P("A companion CSV source register (bountix_cmx4lf6iq023lkc2pv11ebdze_sources.csv) is provided in the same folder as this PDF. It contains the same 29 sources with type, year, geography and the section where each is used. The CSV is a working file for reuse; the PDF is the authoritative narrative. No other companion files are required by the brief.", body_small),
]