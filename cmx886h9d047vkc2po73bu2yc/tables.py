# -*- coding: utf-8 -*-
"""Evidence tables for the Bountix circular-economy food-retail report."""

TABLES = {}

TABLES['t1'] = {
    'caption': 'Table 1. Case selection and disclosure base',
    'header': ['Operator (market)', 'Operating scale', 'Reporting year', 'Disclosure used', 'Evidence quality and qualification'],
    'widths': [3.0, 3.0, 2.1, 5.2, 4.1],
    'rows': [
        ['Tesco PLC (UK, Ireland)', 'National grocer; 4,000+ stores and supply chain', 'FY2025/26 (food factsheet Jan 2024)', 'Food-waste factsheet; sustainability report', 'Company-reported; detailed mass balance; unaudited; residual split limited'],
        ['J Sainsbury\'s (UK)', 'Over 1,400 stores', 'FY2025/26 and FY2024/25', 'Annual report; food-waste summary', 'Company-reported; meal and tonnage figures; no total intensity series'],
        ['Carrefour (France and international)', 'Global food retailer and wholesaler', 'FY2024 and FY2025/26', 'Sustainability statement; food-waste disclosure', 'Company-reported; meal-equivalent convention; target outcome not met'],
        ['Ahold Delhaize (Netherlands, US, Europe)', 'International retail and food service', 'FY2025 (2025 report)', 'Annual report; food-waste intensity', 'Company-reported; sales-adjusted intensity; no absolute group tonnage'],
        ['The Kroger Co. (US)', 'US grocery and fuel; thousands of stores', 'FY2024 (2024 ESG report)', 'ESG report; food-waste series', 'Company-reported; generation and diversion totals; strong arithmetic'],
        ['Walmart (US and international)', 'Global retail, membership and wholesale', 'FY2025/26 (FY2026 ESG)', 'ESG report; food-loss and waste intensity', 'Company-reported; large absolute volumes; intensity progress small'],
        ['Woolworths Group (Australia, New Zealand)', 'Large grocery group; food and general merchandise', 'FY2025 and FY2026', 'Sustainability report; impact report', 'Company-reported; strong diversion and upstream data; loop tonnages thin'],
        ['Aeon Co., Ltd. (Japan, Asia)', 'Large retail and franchise group', 'FY2022-FY2024', 'Sustainability data; food-waste series', 'Company-reported; consistent intensity and implementation series; loop tonnages absent'],
        ['Aldi UK and Ocado Retail (UK)', 'Refill trial at two stores; 16 months', '2024-2025 trial', 'Refill Coalition final reporting and independent coverage', 'Independent trial; high-quality evidence; single site; grant-funded; ended 2025'],
        ['Too Good To Go (international)', 'Marketplace; 19 markets; 175,000 food businesses', '2024', 'Impact report and public disclosures', 'Company-reported; self-reported impact; substitution and repeat use not disclosed'],
    ],
    'source': 'Sources: operator reports listed in the reference list; Circular Online coverage of the Refill Coalition. Aldi and Ocado are treated as one evidence case because the only evaluated reuse trial covering both is the joint Refill Coalition study.',
    'note': 'The case set is purposive and favours operators with quantified disclosure. It is not representative of the retail sector, and the absence of a score for a large retailer is a disclosure gap, not a performance judgement.',
}

TABLES['t2'] = {
    'caption': 'Table 2. Maturity rubric',
    'header': ['Score', 'Definition', 'Minimum evidence required', 'The score is not met if'],
    'widths': [1.6, 4.6, 5.6, 5.6],
    'rows': [
        ['4', 'Closed loop with system-level outcome', 'Measured material entering and leaving the loop, recipient or output tonnages, counterfactual and no residual hotspot', 'Any material hotspot remains undisclosed or unassessed'],
        ['3', 'Scaled operation with disclosed mass balance or outcome', 'Beyond pilot; named baseline; annual series or mass balance; tonnage or outcome disclosed', 'Only activity metrics (donations, meals, store counts) or only a single-year total'],
        ['2', 'Piloted or partial operation with some quantification', 'Pilot or limited rollout; at least one disclosed metric; baseline or comparator stated', 'No metric, or a metric with no baseline'],
        ['1', 'Announced, designed or trial-stage', 'Design, pilot plan or early signal; no sustained measured result', 'Aspiration only, with no activity evidence'],
        ['NR', 'Not rated', 'No comparable public disclosure', 'Never scored on narrative or aspiration alone'],
    ],
    'source': 'Source: author\'s coding rubric, applied to the disclosures in Table 1. Ratings assess documented progress, not commercial importance or environmental optimality.',
    'note': 'Activity and outcome metrics are treated separately. A large donation total can support 3 for the donation activity without supporting a 4 for loop closure.',
}

TABLES['t3'] = {
    'caption': 'Table 3. Packaging circularity: initiatives, evidence and maturity',
    'header': ['Initiative (market)', 'Practice', 'Evidence disclosed', 'Maturity', 'Qualification'],
    'widths': [3.3, 3.0, 4.4, 1.6, 5.1],
    'rows': [
        ['Aldi UK and Ocado Refill Coalition (UK)', 'In-store refill with reusable supply-chain vessels', 'Peak 57% refill rate; 30% average sales share; 86% return rate; 24 single-use packs replaced per vessel; LCA benefit after two cycles', '3', '16-month, two-store trial; ended March 2025 when grant funding expired; not a national system'],
        ['Mechelen mushroom pilot (Belgium)', 'Cross-chain reusable containers with deposit', 'Six rival chains, including Aldi and Lidl; EUR 0.30 deposit; began April 2026', '1', 'Too recent for outcomes; no return or cost data'],
        ['Woolworths reusable transport crates (Australia, New Zealand)', 'Reusable crates in produce supply chain', 'Avoids more than 58 million single-use cardboard boxes a year; 24,000 t CO2e and 244 million litres saved', '3', 'Relative savings against previous packaging; depends on service life and return rates; no absolute crate stock disclosed'],
        ['Lidl GB packaging reduction (UK)', 'Material reduction and recyclability', '29% own-brand plastic reduction since 2017 against a 40% target; recyclability 93% to 95%', '2', 'Target missed; no absolute plastic tonnage or baseline mass balance'],
        ['Walmart private-brand packaging (US and global)', 'Design for recycling; recycled content; virgin plastic', '81.1% designed for recycling; 64.3% recyclable, reusable or compostable; recycled content 12.0% NA and 10.7% global; virgin plastic 4.12% above FY2021 baseline', '2', 'Composition metrics only; absolute virgin plastic rose; design share is not a reduction'],
        ['Carrefour packaging', 'Not disclosed in the material reviewed', 'No comparable packaging series in the extracts used', 'NR', 'Disclosure gap, not a performance finding'],
        ['Tesco packaging', 'Not disclosed in the material reviewed', 'No comparable packaging series in the extracts used', 'NR', 'Disclosure gap; food-waste reporting is detailed but packaging KPIs were unavailable'],
        ['Sainsbury\'s packaging', 'Not disclosed in the material reviewed', 'No comparable packaging series in the extracts used', 'NR', 'Disclosure gap'],
    ],
    'source': 'Sources: Refill Coalition reporting and Circular Online; Woolworths Group 2025 sustainability and 2026 impact reports; Lidl GB Beyond the Basket FY2023/24; Walmart FY2026 ESG report; Regulation (EU) 2025/40 for the policy context.',
    'note': 'Maturity reflects documented progress. The three unrated operators show a disclosure gap rather than a finding of poor performance.',
}

TABLES['t4'] = {
    'caption': 'Table 4. Food-waste diversion: activity, basis and limits',
    'header': ['Operator / model (market)', 'Activity and volume', 'Basis and year', 'Outcome or limit', 'Maturity'],
    'widths': [3.1, 4.0, 3.0, 5.0, 2.3],
    'rows': [
        ['Tesco (UK, Ireland)', '53,747 t to people or animals; 5,388 t to animal feed; 73,390 t residual; 142,503 t surplus handled', 'Company mass balance, FY2025/26', '87% of surplus-safe food redistributed or fed, above 85% target; 45% reduction vs 2016/17 in 2021/22; residual exceeds redistribution to people', '3'],
        ['J Sainsbury\'s (UK)', '26.3 million meals; 11,030 t edible surplus prevented; prior year 18.3 million meals and 7,386 t', 'Annual report, FY2025/26 and FY2024/25', '49.3% tonnage increase; 373% vs 2019/20; no total food-waste intensity; no landfill since 2013', '3'],
        ['Carrefour (France and international)', 'About 61 million meal equivalents; 48.7 million in 2023; 45.6 million in 2022', 'Sustainability statement, 2024; 1 meal = 500 g', 'Significant improvement but 50% reduction by 2025 not demonstrated; meal convention may overstate equivalent meals', '3'],
        ['Ahold Delhaize (NL, US, Europe)', '74,900 t donated; food waste per euro of food sales down 39.1% vs 2016', 'Annual report, FY2025; constant exchange rates', 'Missed more-than-40% target for 2025; 50% by 2030; intensity can mask absolute growth', '3'],
        ['The Kroger Co. (US)', '186,090 t diverted from 319,720 t generated; 119 million lb donated; 3.9 billion meals to date', 'ESG report, FY2024; 2017 baseline', 'Diversion 58.2%; generation up 20.3%; cumulative 20.0% reduction; 50% goal 3.8% achieved', '3'],
        ['Walmart (US and international)', '878 million lb donated; 225 million lb to animal feed; 669 million lb composted; 247 million lb digested; 54.2 million lb biochemically processed', 'FY2026 ESG report; FY2025 data', '84.0% diversion globally; FLW intensity only 3.45% below 2016 baseline; intensity rose as business grew', '3'],
        ['Woolworths Group (Australia, New Zealand)', '43 million meals in FY2025 and 44 million in FY2026; 165 million meals since 2015; 7.7 million kg to Foodbank', 'Sustainability and impact reports', '84% diversion in FY2025 and 87.5% in FY2026; 2025 ambition not met; cyclone disrupted collection', '3'],
        ['Too Good To Go (19 markets)', '135.5 million meals saved, including 115.6 million surprise bags; 100 million registered users; 175,000 businesses', '2024 impact report; 115.6 million bags up 13% from 102.3 million', '366,000 t CO2e avoided reported; self-reported; substitution and repeat use not disclosed', '3'],
        ['Dynamic pricing (grocery bread)', 'Structural model on sales, perishability and marginal cost', 'Sanders (2024), Marketing Science 43(2)', 'About 21% waste reduction; gross margin +3%; consumer surplus +0.3%; organic waste ban about 4% and lower welfare', 'Evidence study'],
        ['Markdown information (European supermarket)', 'Centralized discounting versus dynamic-pricing systems', 'Field experiment reported in the same evidence base', 'Centralized discounting cut waste without extra margin sacrifice; only expanded markdown coverage reduced total loss', 'Evidence study'],
    ],
    'source': 'Sources: Tesco 2026 and 2024 reports; J Sainsbury\'s 2026 annual report; Carrefour 2025 sustainability statement; Ahold Delhaize 2025 annual report; Kroger 2025 ESG report; Walmart 2026 ESG report; Woolworths Group 2025 and 2026 reports; Too Good To Go 2025 impact report; Sanders (2024) and the markdown field experiment.',
    'note': 'Donation and diversion totals are activity or destination metrics. The arithmetic in the last column is the point: a rising diversion rate can coexist with rising total waste.',
}

TABLES['t5'] = {
    'caption': 'Table 5. Supply-chain loop closure: what is measured',
    'header': ['Initiative (market)', 'Loop described', 'Evidence disclosed', 'Maturity', 'Limitation'],
    'widths': [3.2, 3.4, 4.6, 1.7, 4.5],
    'rows': [
        ['Woolworths Refresh:Food / Primary Connect (Australia, New Zealand)', 'Imperfect produce sale; pro bono transport; Foodbank rescue; depackaging; insect-protein loop', '162,000 t Odd Bunch since 2022; 7.7 million kg to Foodbank; 2,990 pallets and 414,000 km; 770 t from 94 regional stores; 6,000 t/yr capacity', '3', 'Sales and capacity, not loop throughput; counterfactual and recipient tonnages limited; facility throughput not stated'],
        ['Aeon food-recycling loops (Japan, Asia)', 'Industrial food-recycling loops with animal feed, composting and energy recovery', '14 loop locations; 64.3% implementation rate in FY2024, down from 72.8%; 121,469 t waste in FY2024', '2', 'No recipient tonnages or split; flat loop count; implementation rate can reflect mix or coverage changes'],
        ['Carrefour upcycled jam (Spain)', 'Overripe fruit processed with Helios into jam', 'Product and partnership described; no tonnage or sales figure', '2', 'Proof of concept, not a measured loop'],
        ['Sainsbury\'s Surplus with Purpose (UK)', 'Farm-level rescue funding before food reaches store', '271 t of surplus fruit and vegetables rescued in 2024', '2', 'Grant-supported; small relative to network; no total surplus avoided'],
        ['Japan delivery-deadline reform (Japan)', 'Supply-chain scheduling and demand forecasting', 'Ministry review; one-third rule mitigation; AI pilots; 2019 survey of 75 companies from 7 organisations', '2', 'Policy and industry practice, not a named retailer outcome; effect not isolated'],
        ['Tesco animal feed and colleague shops (UK)', 'Surplus to animal feed and internal colleague recovery', '5,388 t to animal feed in FY2025/26; colleague shops receiving undonatable food', '2', 'Feed ranks below donation; internal channel not a system-level loop'],
        ['Carrefour by-product exchange (France and international)', 'Surplus and by-product exchange network', 'Described at a high level only', 'NR', 'No tonnage, counterparties or boundary'],
    ],
    'source': 'Sources: Woolworths Group 2025 and 2026 reports; Aeon 2025 sustainability data; Carrefour 2025 sustainability statement; J Sainsbury\'s 2026 annual report; Japan Ministry of Agriculture, Forestry and Fisheries material; Tesco 2026 report.',
    'note': 'A loop is rated on measured material flow, not on the existence of a partnership. Capacity is not throughput, and a product partnership is not a closed loop.',
}

TABLES['t6'] = {
    'caption': 'Table 6. Scaling barriers: where they appear and what they imply',
    'header': ['Barrier', 'Where it appears', 'Evidence in this review', 'Implication for scaling'],
    'widths': [3.0, 3.4, 5.2, 5.8],
    'rows': [
        ['Cost and pilot funding', 'Aldi-Ocado refill; Woolworths farm rescue; Too Good To Go model', 'Refill trial ended March 2025 when grant funding expired; farm rescue is grant-supported', 'Pilots prove feasibility, not commercial viability; funding must be tied to return and life-cycle performance'],
        ['Governance and ownership', 'Mechelen pilot; shared container pools; cross-chain standards', 'Six rival chains; deposit; too early for outcomes', 'Coordination, not technology, is the binding constraint for shared systems'],
        ['Data and measurement', 'All operator cases', 'Different mass balances, boundaries, meal conventions and assurance levels', 'A common template and baseline are prerequisites for targets and audit'],
        ['Infrastructure and logistics', 'Refill return networks; depackaging; app catchments', '6,000 t/yr facility capacity, not throughput; 770 t from 94 stores; dense UK donation network', 'Capacity is local and capital-intensive; proximity and utilization determine benefit'],
        ['Consumer behaviour and convenience', 'WRAP survey; reusable packaging; GS1 Japan pilot', '21% self-reported waste; perceived gap; initial loss-rate rise with unclear labels', 'Design and clarity matter more than awareness; behaviour is context-dependent'],
        ['Supplier coordination', 'Japan delivery-deadline reform; date labelling; procurement', 'One-third rule and mitigation; date rules; 75-company survey', 'Over-ordering and short shelf life are upstream causes; retailers need supplier agreement'],
        ['Fragmented systems and standards', 'Packaging reuse; measurement; member-state implementation', 'EU regulation phase-in; differing designs and definitions', 'Harmonisation lowers coordination cost but does not guarantee compliance'],
        ['Skills and store workload', 'Refill fixtures; dynamic pricing; depackaging; labelling', '6.42 hours saved by automated discounting; consumer-education cost; store task addition', 'Pilot success may depend on motivated staff; total workload, not labour saving, must be measured'],
    ],
    'source': 'Source: author\'s coding of the cases in Tables 1, 3 to 7 and the policy sources. Counts in Figure 4 are case appearances, not weighted impacts.',
    'note': 'The barriers interact. A pilot without data cannot prove scale; a shared system without governance cannot attract investment; data without infrastructure cannot be actioned.',
}

TABLES['t7'] = {
    'caption': 'Table 7. Consumer engagement: reach, outcome and evidence quality',
    'header': ['Initiative (market)', 'Reach metric', 'Outcome disclosed', 'Evidence quality', 'Maturity'],
    'widths': [3.6, 3.2, 4.4, 4.0, 2.2],
    'rows': [
        ['Too Good To Go (19 markets)', '100 million registered users; 175,000 businesses', '135.5 million meals saved; 366,000 t CO2e avoided reported', 'Self-reported; no substitution or repeat-use data', '3'],
        ['Lidl too-good-to-waste box (UK)', 'Boxes sold across stores', '8,039 t surplus avoided; 19 million meals equivalent', 'Company-reported; no repeat purchase or basket data', '3'],
        ['WRAP Household Food Management Survey (UK)', '4,740 interviews; 4 key products', '21% self-reported waste; 27% high wasters; 22% waste 30% or more', 'Survey evidence, not an intervention; self-report bias', 'Evidence study'],
        ['Reusable packaging studies (Europe)', 'Survey and literature review', 'Hygiene, preservation, effort and cost concerns; acceptance and retention key', 'Academic; product- and context-specific', 'Evidence study'],
        ['Dynamic pricing and markdown pilots (grocery)', 'Products and stores in pilot', 'About 21% waste reduction in the model; two-thirds of the savings in the field experiment', 'Academic; category-specific', 'Evidence study'],
        ['GS1 Japan expiry-date pilot (Japan)', '1,682 discounted products over 34 days', '6.42 hours saved; loss rate rose then returned to baseline', 'Pilot; consumer comprehension limited', '2'],
    ],
    'source': 'Sources: Too Good To Go 2025 impact report; Lidl GB 2024 report; WRAP 2024 Household Food Management Survey; Bradley and Corsini (2023) and the reusable-packaging survey; Sanders (2024) and the markdown field experiment; GS1 Japan (2023).',
    'note': 'Reach metrics are not outcome metrics. The strongest consumer claims in the case set are volumes and user counts; net behaviour change is rarely measured.',
}

TABLES['t8'] = {
    'caption': 'Table 8. Policy and infrastructure enablers',
    'header': ['Instrument', 'Scope and status', 'Mechanism', 'Evidence of effect', 'Caveat'],
    'widths': [3.1, 3.4, 3.8, 3.8, 3.3],
    'rows': [
        ['France, loi n° 2016-138 (in force since 2017)', 'Retailers above 400 m2; ban on destroying edible unsold food; convention with charity or authority', 'Makes rescue the default; creates a recipient and legal basis', 'Design and compliance described; national reduction not isolated', 'Regulates rescue, not prevention; compliance does not reduce orders'],
        ['Japan, Act No. 19 of 2019 (in force 2020)', 'Businesses above 100 t/yr must report and verify; national plan', 'Data, verification and public accountability', 'National baseline and verification channel; FY2023 4.64 Mt', 'Data improvement is not waste reduction; no hard business target'],
        ['Australia, National Food Waste Strategy (2017)', 'National chain; halve loss and waste by 2030 against 2017', 'Target-setting and coordination', 'Baseline 7.6 Mt in 2021; progress dependent on voluntary action', 'No mandatory reporting or assurance framework'],
        ['EU Regulation (EU) 2025/40 (applies 2026)', 'All packaging; final distributors; reuse, recycled content and recyclability', 'Design obligations, reuse targets and deposit-return from 2029', 'Future-dated; implementation and enforcement uncertain', 'Most reuse targets bind in the 2030s; member-state variation'],
        ['United States: USDA 2030 goal, EPA guidance, liability protection', 'National goal and voluntary programs; donor liability protection', 'Goal-setting, guidance and legal risk reduction', 'No federal mandate; adoption voluntary', 'No comprehensive federal requirement; state variation'],
        ['Japan delivery-deadline mitigation', 'Retailers, manufacturers and producers; pilots and expansion', 'Reduces over-ordering and short shelf life', 'Industry practice and policy review; not a named-retailer outcome', 'Effect on retail tonnage not isolated from demand and logistics'],
    ],
    'source': 'Sources: Loi n° 2016-138; Japan Act No. 19 of 2019 and Ministry of the Environment data; Australian Government National Food Waste Strategy; Regulation (EU) 2025/40; USDA 2030 Champions and EPA guidance; Japanese Ministry of Agriculture, Forestry and Fisheries material.',
    'note': 'Policy is assessed by mechanism and status. The evidence does not support a claim that a specific law caused a specific retailer tonnage reduction.',
}

TABLES['t9'] = {
    'caption': 'Table 9. Data gaps, affected claims and what would close them',
    'header': ['Gap', 'Claims affected', 'Why it matters', 'What would close it'],
    'widths': [3.2, 4.0, 4.6, 5.6],
    'rows': [
        ['Definitions and boundaries', 'All diversion, recycling and loop-closure totals', 'A tonne can be counted differently by destination and by boundary', 'Common mass-balance template with explicit boundary and baseline'],
        ['No independent assurance', 'Operator totals and intensities', 'Self-reporting may contain errors or selective presentation', 'Standardized third-party review of the mass-balance equation'],
        ['Residual composition', 'Prevention and circularity conclusions', 'A large residual may be inedible, contaminated or recoverable', 'Residual split by inedible, contaminated and potentially recoverable material'],
        ['Meal-equivalent conventions', 'Donation comparisons across operators', 'Meal counts ignore weight, nutrition and the surplus/waste distinction', 'Report tonnage alongside meal equivalents and state the convention'],
        ['No counterfactuals', 'Programme benefits and consumer claims', 'Displacement, substitution and added purchases are not observed', 'Control-group or difference-in-differences designs with purchase and waste data'],
        ['Missing costs', 'Scaling and business-case claims', 'Cost per tonne, meal or container determines viability', 'Standardized cost disclosure per tonne and per programme'],
        ['Recipient and partner data', 'Donation and loop-closure claims', 'Partner tonnage and outcomes are often aggregated or withheld', 'Publish partner-level ranges and outcome measures where permissible'],
        ['Short series', 'Trends and target progress', 'One to three years cannot separate structure from cycle', 'Longer consistent series with restated baselines'],
    ],
    'source': 'Source: author\'s assessment of the disclosure gaps in the cited reports. The gaps are structural and affect every claim, including the positive ones.',
    'note': 'The central conclusion is robust to these gaps because it depends on mass balances and intensity series that are disclosed with reasonable consistency, not on the weakest claims.',
}

TABLES['t10'] = {
    'caption': 'Table 10. Recommendations, evidence basis and horizon',
    'header': ['#', 'Recommendation', 'Evidence basis', 'Horizon', 'Lead'],
    'widths': [1.0, 6.4, 5.2, 2.4, 2.4],
    'rows': [
        ['1', 'Adopt a common mass-balance template with boundary, baseline and residual split', 'Tables 1, 4, 9; definitional gaps across all cases', '2027', 'Operators, standard-setters, regulators'],
        ['2', 'Report absolute and intensity figures together, with residual composition', 'Tesco residual; Kroger generation; Walmart intensity', 'Immediate', 'Operators'],
        ['3', 'Convert refill pilots into funded shared systems with published business cases', 'Aldi-Ocado 57% refill and 86% return; grant expiry', '2027-2030', 'Retailer consortia'],
        ['4', 'Use dynamic pricing and markdown design with total-loss and substitution measurement', 'Sanders (2024); field experiment; GS1 Japan', 'Immediate', 'Operators'],
        ['5', 'Separate prevention, rescue and diversion targets against a common baseline', 'Tesco, Kroger, Walmart and Ahold Delhaize target patterns', 'Next planning cycle', 'Operators and policymakers'],
        ['6', 'Fund independent assurance and publish methodology', 'No assurance in most disclosures; data gaps in Table 9', '2027', 'Operators, standard-setters'],
        ['7', 'Address upstream causes through date labelling, delivery deadlines and procurement', 'Japan reform; date rules; supplier coordination evidence', '2027-2030', 'Policymakers and retailers'],
        ['8', 'Treat consumer engagement as a reach metric until repeat use and substitution are evaluated', 'Too Good To Go, Lidl and WRAP evidence', 'Next reporting cycle', 'Operators and platforms'],
    ],
    'source': 'Source: author\'s synthesis of the evidence in this report. Horizons are recommendations, not commitments.',
    'note': 'Recommendations are sequenced: measurement and common definitions come first because later recommendations depend on comparable data.',
}
