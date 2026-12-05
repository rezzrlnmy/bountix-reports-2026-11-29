# -*- coding: utf-8 -*-
"""Chapters 11-15: evaluation, case studies, outlook, conclusions, limitations."""

CH11 = [
("h1", "11. Evaluating policy effectiveness"),
("h2", "11.1 Criteria for judgement"),
("p", "Policy effectiveness should be judged by whether it changes investment decisions, not by whether it announces support. Four criteria are useful. First, additionality: does the support cause projects that would not otherwise happen? Second, durability: can investors plan over the asset's life? Third, cost-effectiveness: how much public support is required per tonne of durable removal? Fourth, learning and scale: does the instrument build supply chains, standards and infrastructure that outlast the subsidy? A scheme can score well on one criterion and poorly on another. A grant may add a demonstration but not scale; a tax credit may scale finance but not infrastructure."),
("h2", "11.2 Comparing the main instruments"),
("p", "The US 45Q credit is the largest and most durable per-tonne support available, but it is tied to tax capacity and a 12-year window. It is strong on additionality for projects with storage access, weaker for developers without tax appetite, and limited in its ability to fund transport and storage. The DOE hub programme is strong on infrastructure and coordination, but it is finite, competitive and slow. UK and Australian grants are excellent for learning and de-risking, but too small to deploy at scale. The EU framework creates enabling conditions but lacks a direct per-tonne payment. The most effective portfolio combines a stable per-tonne payment, funded shared infrastructure and a procurement pipeline."),
("table", {
 "caption": "Table 7. Comparison of DAC policy instruments",
 "header": ["Instrument", "Primary objective", "Strength", "Limitation", "Overall assessment"],
 "widths": [1.3, 1.5, 1.8, 1.9, 1.7],
 "rows": [
  ["45Q tax credit (US)", "Revenue support for stored CO2", "Large, per-tonne, storage-aligned, transferable", "Tax capacity, 12-year term, admin complexity", "Strong for finance; needs infrastructure policy"],
  ["DOE DAC Hubs (US)", "Build shared capture/transport/storage", "Infrastructure, coordination, large scale", "Finite, competitive, slow", "High leverage; implementation risk"],
  ["UK GGR Innovation Programme", "Demonstrate and de-risk", "Targeted, learning-rich, UK-based", "Small relative to deployment", "Good for Phase 1/2; not scale finance"],
  ["Australia CCTP", "Portfolio industrial decarbonisation", "Leverages storage and industry", "Small; not DAC-specific", "Useful seed funding"],
  ["EU NZIA / Innovation Fund", "Enabling conditions and innovation", "Storage target, procurement, permitting", "No direct DAC per-tonne payment", "Enabling; needs national/ETS support"],
  ["Voluntary markets", "Private demand for credits", "Flexible, global, price discovery", "Quality and permanence risk", "Important but not sufficient"],
 ],
 "source": "Author's synthesis of CRS (2024), U.S. Department of Energy (2024), GOV.UK (2024), DCCEEW (2024) and European Union (2024).",
}),
("h2", "11.3 Design lessons"),
("p", "First, pay for storage, not just capture. Removal is not real if the CO2 is not permanently stored. Second, make support multi-decade but reviewable; investors need revenue certainty, while governments need flexibility to correct design flaws. Third, fund the shared infrastructure early. A credit for a plant with no permitted storage is a promise without a project. Fourth, use competitive allocation for demonstration and stable contracts for deployment. Fifth, standardise MRV and liability so that projects can compare costs and lenders can underwrite risk."),
("p", "Sixth, measure outcomes. Policy should report tonnes actually injected and verified, not just tonnes announced or funded. Seventh, design for equity and local consent: benefit-sharing and community engagement are not add-ons; they reduce delay. Eighth, avoid picking winners too narrowly. A portfolio of technologies, scales and locations is more robust than a single bet on one sorbent or one geology."),
("h2", "11.4 Implementing a policy package"),
("p", "A coherent package would have four parts. The first is a durable revenue instrument: a per-tonne payment or credit for verified, stored removal, with a predictable schedule and a clear quality standard. The second is an infrastructure programme: funded appraisal, drilling and operation of shared storage and transport, with open access and transparent pricing. The third is a procurement mechanism: governments or large buyers commit to purchase removal at a published price, creating demand that de-risks construction. The fourth is a delivery apparatus: a single agency or programme office that manages permitting, community engagement and performance reporting."),
("p", "The sequencing matters. Infrastructure appraisal and permitting should begin before the first plant is financed, because a plant without a storage route is a stranded asset. Offtake agreements should be signed before final investment decision, but they need standard contracts and credible arbitration to avoid hold-up problems. Public support should be structured so that it does not become a permanent subsidy: performance payments that decline as costs fall, with a floor for reliability, are more likely to produce a self-sustaining market than open-ended grants."),
("p", "Governance is part of design. A programme office with technical staff, a neutral standard-setter and a public reporting obligation can reduce the information asymmetry that currently benefits large incumbents. It should publish the assumptions behind any cost estimate it cites, because the spread in DAC cost projections is itself a policy problem: contradictory numbers weaken the case for long-term investment."),
]

CH12 = [
("h1", "12. Four project cases"),
("h2", "12.1 Climeworks Mammoth, Iceland"),
("p", "Mammoth is the clearest example of scaling a geothermal-and-basalt DAC model. It tripled Orca's capacity to 36,000 tonnes per year and uses 72 fans, with CO2 mineralised in basalt. Its significance is proof of integration: renewable power, heat, capture, compression, injection and monitoring in one location. Its limitation is scale and cost: 36,000 tonnes is a demonstration of industrial operations, not a climate-grade removal programme, and the project's economics depend on high removal prices and public support."),
("h2", "12.2 1PointFive Stratos, Texas"),
("p", "Stratos is the largest announced DAC project in the world, with a capacity of up to 500,000 tonnes per year. It uses a liquid solvent process and is designed for storage or enhanced oil recovery. Its importance is financial and infrastructural: it has attracted DOE funding, BlackRock investment and corporate offtake, and it sits in a region with extensive hydrocarbon infrastructure. Its risk is execution: a plant of this size requires a storage hub, pipeline access and a reliable power supply, and the 2025 commissioning timeline is ambitious."),
("h2", "12.3 Project Cypress, Louisiana"),
("p", "Project Cypress is a hub-led project led by Battelle with Climeworks and Heirloom, targeting more than one million tonnes per year. It is designed around Gulf Coast sequestration and includes multiple capture technologies. Its importance is that it treats DAC as a system: capture, transport, storage, community engagement and regulatory coordination. Its risk is complexity and cost, and the initial funding is only a fraction of the total project cost."),
("h2", "12.4 Project Hajar, Oman"),
("p", "Project Hajar is a 1,000-tonne-per-year integrated DAC and mineralisation project using electrochemical capture and peridotite storage. It is small, but it demonstrates a different pathway from saline-aquifer storage and could be replicated in other peridotite-rich regions. Its importance is conceptual: it shows that DAC can be designed around local geology and energy, not just around a global supply chain. Its limitation is that it is a demonstration, and the economics of replication are unproven."),
("p", "Taken together, the four cases show a consistent pattern: projects that integrate capture with a favourable energy and storage site have the clearest pathway; projects that depend on a single, uncommitted storage route are more fragile; and policy support is most effective when it is tied to a credible storage operator and a long-term offtake."),
]

CH13 = [
("h1", "13. Outlook to 2050"),
("h2", "13.1 The scale gap"),
("p", "The IEA's Net Zero Emissions by 2050 scenario requires about 85 Mt CO2 per year of DAC in 2030 and around 980 Mt in 2050, from almost 0.01 Mt in 2022 (IEA, 2022). That is a growth trajectory of many orders of magnitude. The IEA's earlier CCUS scenario envisaged about 11 Mt of DAC capture in 2030 and 117 Mt in 2050, with seven 1 Mt-per-year DAC plants needed annually (IEA, 2020). Even the more ambitious NZE number implies that DAC must become a large industrial activity, not a niche."),
("figure", {"path": "/root/.hermes/cache/scratch/bountix-reports/figs/fig3_trajectory.png", "caption": "Figure 4. Global DAC capture capacity, actual 2021 and IEA NZE scenario 2030-2050", "source": "IEA (2022), Direct Air Capture: A Key Technology for Net Zero. The 2030-2050 values are scenario projections, not forecasts."}),
("h2", "13.2 Scenarios"),
("p", "Three scenarios are useful. In a delayed scenario, policy support remains fragmented, storage permitting is slow and costs fall only modestly; DAC remains a niche procurement market, with capacity in the low single-digit megatonnes by 2030 and a few tens of megatonnes by 2040. In a moderate scenario, stable per-tonne support, funded hubs and corporate offtake drive deployment to tens of megatonnes by 2030 and a few hundred by 2040, with costs in the low hundreds of dollars per tonne. In an accelerated scenario, standardized hubs, low-cost renewable energy and a removal market create scale, with costs approaching US$100-200 per tonne in favourable locations by 2050."),
("p", "These are scenarios, not forecasts. The determinant is policy credibility and infrastructure. If governments treat DAC as a permanent part of the climate and industrial infrastructure, deployment can be rapid. If they treat it as a series of one-off demonstrations, the sector will remain small and expensive."),
("h2", "13.3 Watch indicators"),
("p", "Five indicators should be tracked. First, the number of projects with final investment decision and permitted storage, not just announcements. Second, the share of DAC capacity with offtake contracts. Third, the cost per tonne of projects actually commissioned. Fourth, the volume of CO2 injected and monitored. Fifth, the availability of shared transport and storage capacity. These indicators separate real progress from publicity and give policymakers an early warning of bottlenecks."),
]

CH14 = [
("h1", "14. Conclusions and recommendations"),
("h2", "14.1 Conclusions"),
("p", "DAC is technically ready for deployment but not yet economically self-sustaining at scale. Global operating capacity remains small, measured in kilotonnes to low megatonnes, while the policy targets and climate scenarios assume hundreds of megatonnes by mid-century. The gap is driven by cost, energy, storage, permitting and offtake, not by a lack of working technology."),
("p", "Policy has changed the investment landscape. The US 45Q credit and DOE hub programme are the most consequential interventions, creating a per-tonne revenue stream and funding shared infrastructure. The UK and Australia use competitive grants to build demonstration knowledge. The EU creates enabling conditions through storage targets, procurement and permitting reform. Each instrument has strengths and weaknesses, and none is sufficient alone."),
("p", "The regional pattern is clear: North America leads in announced capacity and policy scale; Iceland and the UK lead in demonstration and integration; Australia is building an industrial and storage-led pipeline; and the Middle East is advancing integrated mineralisation pilots. No region has yet demonstrated a large, self-sustaining DAC industry."),
("p", "The most effective policy package is a stable per-tonne payment for durable storage, funded transport and infrastructure, and a procurement pipeline that creates demand. The weakest approach is to fund capture in isolation and hope that storage follows. The most important metrics are commissioned capacity, injected tonnes, verified permanence and cost per tonne, not announcements."),
("h2", "14.2 Recommendations"),
("bullets", [
 "Governments: stabilise per-tonne support for at least 15-20 years, with a separate stream for shared transport and storage, and publish project-level commissioning and injection data.",
 "Governments: designate DAC storage as strategic infrastructure, stream-line permitting for wells and pipelines, and establish clear long-term liability and monitoring rules.",
 "Developers: standardise modular designs, bundle capture with storage and industrial heat, and sequence projects to build cost and operational learning.",
 "Developers: secure offtake before construction, with third-party verification and clear permanence accounting.",
 "Corporates and governments: procure verified removal at scale, publish specifications, and avoid using cheap, low-integrity credits to delay abatement.",
 "Investors: require storage permits, reservoir characterisation and MRV plans as conditions of finance, and support first-of-a-kind risk through guarantees or blended finance.",
 "Researchers: publish plant-level cost, energy and lifetime data to improve projections and reduce the spread in estimates.",
]),
]

CH15 = [
("h1", "15. Limitations and further work"),
("p", "This report is a desk review. It relies on public announcements, which may overstate progress, and on modelled cost estimates, which vary widely. It does not include plant-specific audits, interviews or a primary survey of developers. Project statuses change quickly; capacities and commissioning dates should be re-verified before use in investment or policy decisions. The report also excludes detailed accounting of alternative removals, life-cycle emissions and land-use trade-offs, although these are important for a full carbon-credit assessment."),
("p", "Further work should track a panel of projects over time, compare actual costs with models, and evaluate the empirical effect of 45Q, hub funding and GGR grants on investment. A longitudinal dataset of announced, permitted, financed and commissioned projects would be more valuable than another snapshot. Regional case studies of storage permitting and community engagement would also strengthen the policy analysis."),
]

CH16 = [
("h1", "Annex A. Data notes and definitions"),
("h2", "A.1 Definitions"),
("p", "DAC is the capture of CO2 from ambient air. DACCS adds durable geological storage. DACCU is capture followed by utilisation, where the carbon may be temporary. Nameplate capacity is the maximum design rate, not annual output; annual output depends on operating hours, utilisation and climate. A tonne of CO2 is a metric tonne (1,000 kg). Cost figures are in nominal US dollars unless stated, and are indicative estimates rather than quotations. TRL is the technology readiness level, a qualitative scale from 1 (basic principles) to 9 (system in operation)."),
("h2", "A.2 Data treatment"),
("p", "Operating capacity is distinguished from announced capacity throughout. Where a project has a nameplate capacity but has not commenced operation, it is labelled as planned, under construction or commissioning. Where capacity is not disclosed, the table says so rather than inferring it. Cost ranges are compiled from the sources cited; they are not a single dataset and may use different years, currencies and boundaries. The report does not annualise or extrapolate any figure. Tables and figures were produced for this report and are original; they do not reproduce another author's chart."),
("h2", "A.3 How to read the tables and figures"),
("p", "Table 2 lists selected projects and is not exhaustive; it includes operating, demonstration, construction and planned facilities that are relevant to the regional analysis. Table 3 compares cost parameters and is intended to show orders of magnitude, not to support a tender. Table 4 summarises public support instruments and does not list every grant, loan or procurement scheme. Table 5 is an infrastructure gap analysis. Table 6 is a barrier assessment and includes the author's severity judgements. Table 7 compares instruments. Figure 1 shows selected projects on a log scale; the visual comparison of pilot and large projects is intentional. Figure 2 shows cost ranges and policy references. Figure 3 is a qualitative barrier matrix. Figure 4 is the IEA scenario trajectory."),
("h2", "A.4 Verification note"),
("p", "All sources cited in the bibliography were checked for existence and relevance before inclusion. Where a source is a project announcement, it is treated as a statement by the sponsor rather than independent verification. Where a source is a model or review, it is treated as an estimate. No figure in this report should be attributed to a source that does not support it; where the evidence is thin, the text says so."),
]

