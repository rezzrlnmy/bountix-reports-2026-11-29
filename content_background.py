# content_background.py — Background and context
CONTENT = [
    ("h1", "2. Background and Context"),
    ("h2", "2.1 The evolution of carbon markets"),
    ("p", """Carbon markets emerged in the early 1990s as a policy instrument for climate
change mitigation, rooted in the logic of the 1992 United Nations Framework Convention
on Climate Change (UNFCCC) and operationalized through the 1997 Kyoto Protocol. The
Kyoto Protocol created three market-based mechanisms—the Clean Development Mechanism
(CDM), Joint Implementation (JI), and Emissions Trading—that allowed countries and
entities to meet their quantified emissions-reduction commitments through tradable
instruments: Assigned Amount Units (AAUs), Certified Emission Reductions (CERs), and
Emission Reduction Units (ERUs). These instruments made emissions reductions tradeable,
so that a reduction achieved in one jurisdiction could be counted toward a target in
another, provided the transaction was verified and registered."""),
    ("p", """The Kyoto Protocol entered into force in 2005, but it was the CDM that became the
largest and most consequential of the three mechanisms. The CDM allowed Annex I countries
(a set of industrialized countries with quantified emissions targets) to invest in
projects in non-Annex I (developing) countries and to count the resulting CERs toward
their own targets. The CDM embodied a key insight of market-based environmental policy:
that emissions reductions are a fungible resource, and that the most cost-effective
place to achieve them may be outside the jurisdiction with the regulatory obligation.
This insight, however, also planted the seeds of the double-counting problem. If the
developer of a project in a developing country counts the same reduction toward its own
national target (if any), and the investor in a developed country also counts it toward
its own target, the same tonne has been counted twice—once by the host, once by the
investor—even though only one tonne was actually reduced."""),
    ("p", """The European Union Emissions Trading System (EU ETS), launched in 2005, was the
world's first and largest compliance carbon market. It established a cap-and-trade
architecture in which a limit on total emissions was set and permits were traded among
covered installations. The EU ETS created a template for compliance markets that has
been replicated, in adapted form, by dozens of national and regional schemes around the
world. The Chinese national Emissions Trading System (ETS), launched in 2021, is the
largest by volume of covered emissions, covering more than 4.5 billion tonnes of CO2e
annually from the power sector alone. These compliance markets, in aggregate, cover
roughly 20–25% of global greenhouse-gas emissions, according to the World Bank's annual
State and Trends of Carbon Pricing report (World Bank, 2023)."""),
    ("h2", "2.2 The rise of the voluntary market"),
    ("p", """The voluntary carbon market (VCM) emerged alongside—and in a sense as a shadow of—the
compliance market. Where a compliance market is defined by regulatory obligation, the
VCM is defined by voluntary purchase: corporations, financial institutions, and
individuals buy carbon credits to compensate for their own emissions, typically to
support claims of carbon neutrality, net-zero, or broader sustainability commitments.
The VCM was historically fragmented, with multiple private standards, multiple registries,
and multiple methodologies, and it lacked a single authoritative figure for total volume.
Recent industry analyses (in particular, the annual reports of Ecosystem Marketplace and
its successor, the Supply Demand Institute, and data compiled by the IVM and the
Voluntary Carbon Markets Initiative) suggest annual VCM transactions of roughly 300–400
million tCO2e in 2023–2024, with gross issuance of untold millions more."""),
    ("p", """Two features distinguish the VCM from compliance markets. First, there is no single
authority that defines what counts as a credit; the market is governed by a diverse set
of private standards, each with its own methodology, governance, and registry. Second,
the demand side is driven by corporate reputation and net-zero commitments rather than
by regulatory compliance, which means that the quality of verification is often
secondary to the marketing of the underlying credit. These features make the VCM
particularly susceptible to verification failures and double-counting, and they explain
why the past few years have seen a surge of public scrutiny, including well-publicized
critiques by news organisations, academic researchers, and civil-society organisations
about the credibility of voluntary carbon markets."""),
    ("h2", "2.3 Double-counting: definition and taxonomy"),
    ("p", """Double-counting is the accounting error in which the same physical emission
reduction or removal is counted, in whole or in part, by more than one party. The
phenomenon can occur at several levels, and it is important to be precise about the
levels because they are not equally easy to prevent, detect, or remedy."""),
    ("p", """The three principal forms are as follows. First, host-country double counting
arises when a sovereign jurisdiction counts the same mitigation outcome both through its
own national inventory and through the transfer of internationally traded credits.
Under the Kyoto Protocol, this was a particular risk under the CDM: a project in a
developing country could generate CERs that were used by an Annex I country to meet its
target, while the host country also counted the same reduction through its own national
accounting. The Paris Agreement attempted to address this through Article 6, which
establishes a framework for international mitigation outcomes (IMOs) and requires
"corresponding adjustments" to the host country's national inventory to prevent
double-counting (UNFCCC, 2015)."""),
    ("p", """Second, purchaser double counting arises when a credit purchaser retires credits
for its own net-zero or carbon-neutrality claim while the same credits remain active in
another balance sheet. In the voluntary market, this is a more subtle and more common
form of double-counting: the credit has been both retired (by the purchaser) and, in the
eyes of the market, still available (because retirement has not been registered, or
because the credit has been resold or reused in another account). The problem is
exacerbated by the fact that the voluntary market has historically had weak registry
transparency, and that purchasers have often claimed the credits they have retired
without clearly disclosing that the underlying reduction or removal may be counted by
others."""),
    ("p", """Third, sectoral or methodological double counting arises when overlapping baseline
assumptions, double-claimed benefit-sharing, or the same mitigation activity counted
under two different standards produce redundant credits. For example, a reforestation
project might be registered under both a national and a subnational REDD+ programme,
or a renewable-energy project might be eligible under two different methodologies in
the same standard. In such cases, the same tonnes of emissions reduction are
simultaneously issued as credits under two different accounting frameworks. This form of
double-counting is particularly difficult to prevent because the standards governing
the two activities may be unaware of each other, and the registries may not interoperate.
"""),
    ("h2", "2.4 The post-Paris architecture"),
    ("p", """The Paris Agreement, adopted in 2015 and entered into force in 2016, created a new
international architecture for carbon markets. Article 6 of the Agreement is the
regulatory centre piece for international carbon markets. Article 6.2 establishes a
framework for "cooperative approaches" through which Parties may voluntarily pursue
mitigation outcomes through internationally transferred mitigation outcomes (ITMOs), with
a requirement that corresponding adjustments be applied to the host country's national
inventory. Article 6.4 establishes a United Nations-supervised mechanism for the
issuance of credits (the "United Nations Reduction Finance Framework", or US MBM), and
Article 6.8 provides for non-market approaches to support mitigation and adaptation."""),
    ("p", """The Paris Agreement's Article 6 architecture represents the most substantial attempt
to address double-counting at the international level. The requirement that "corresponding
adjustments" be made—the host country's national inventory is reduced by the amount of
credits transferred—provides a bookkeeping mechanism to prevent host-country
double-counting. But the Article 6 architecture applies only to compliance-level
transactions between Parties, and its implementation has been slow and incomplete.
The rules for Article 6.2 and 6.4 were agreed at COP26 (2021) and implemented in
2024, but the operational details—especially the treatment of credits issued before the
rules took effect—are still the subject of negotiation and controversy."""),
    ("p", """Alongside the Article 6 architecture, the voluntary market has seen the emergence of
a parallel set of governance structures. The Integrity Council for the Voluntary Carbon
Market (IC-VCM), launched in 2022, is a multi-stakeholder body that has developed the
Core Carbon Principles (CCPs), a set of integrity criteria for carbon credits, and a
surveillance and certification process for carbon-credit jurisdictions and methodologies.
The IC-VCM's CCP framework is the most ambitious attempt to date to create a single,
transparent standard for voluntary-credit integrity, and its governance council has
begun to certify jurisdictions and methodologies in 2023–2024. Other governance
structures include the Voluntary Carbon Markets Integrity Initiative (VCMI), which sets
out a framework for corporate claims, and the Carbon Credits Integrity Initiative (CCII),
which develops technical standards for credit issuance and retirement."""),
]
