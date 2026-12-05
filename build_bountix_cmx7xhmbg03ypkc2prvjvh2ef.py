#!/usr/bin/env python3
"""Build the DePIN residential P2P energy research report (PDF + Markdown companion)."""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)

OUT = Path("/root/.hermes/cache/scratch/bountix-reports")
OUT.mkdir(parents=True, exist_ok=True)
PDF_PATH = OUT / "bountix_cmx7xhmbg03ypkc2prvjvh2ef.pdf"
MD_PATH = OUT / "bountix_cmx7xhmbg03ypkc2prvjvh2ef.md"
ACCESS = "Accessed 4 December 2026"

# -----------------------------------------------------------------------------
# Content
# -----------------------------------------------------------------------------

TITLE = "Decentralized Physical Infrastructure Networks (DePIN) for Residential Peer-to-Peer Renewable-Energy Trading"
SUBTITLE = "Viability, adoption barriers, and near-term scaling prospects"
META = [
    "Order ID: cmx7xhmbg03ypkc2prvjvh2ef",
    "Category: research-report | Level: junior",
    "Date: 4 December 2026",
    "Evidence base: public primary reports, regulator and EU publications, peer-reviewed reviews, and project case studies.",
    f"All web sources were accessed on 4 December 2026. {ACCESS}",
]

INTRO_NOTE = (
    "Note on evidence: figures are attributed to the cited source. Vendor-reported figures are labeled as reported. "
    "No figure in this report is an estimate presented as an observed outcome. Where a source does not report a metric, "
    "the report says so rather than filling the gap."
)

EXEC_SUMMARY = [
    "Peer-to-peer (P2P) renewable-energy trading lets households with solar or wind generation sell surplus power to neighbours through a digital platform while the physical electricity still flows over the distribution network. DePIN, or decentralized physical-infrastructure networks, is the broader category in which such platforms combine real-world energy assets with a distributed ledger or cooperative coordination layer. The evidence reviewed here suggests a clear split: the technical and settlement layer can work at pilot scale, but residential P2P trading has not yet demonstrated a general, bankable business model. The binding constraints are tariff and cost-allocation design, metering and billing integration, licensing, and liquidity, not the existence of a blockchain.",
    "Table 1 summarizes the main findings. In the projects reviewed, blockchain-enabled platforms completed real trades and, in several cases, produced measurable consumer savings. Australia's Freo 48 trial moved 19.3% of participant energy through peer trades in phase one and 38% in phase two, but 17 of 18 phase-one households were worse off than the retailer tariff; only 18 of 29 phase-two households were better off. India's CESC pilot involved 1,001 participants and reported a 10% average reduction in consumer energy rates, yet average savings were small (about INR 40 per month) and prosumer gains depended on comparison with gross metering rather than the status quo. Brooklyn's TransActive Grid completed the first paid P2P trade in 2016, but it was a virtual marketplace; no completed islanded microgrid was documented, and the project had ceased by 2025. The two active EU demonstrations, in the Netherlands and Italy, are research pilots, not evidence of residential scale.",
    "The regulatory picture is fragmented. The European Union now gives households a statutory right to energy sharing under the amended Electricity Directive, subject to national transposition and network-charge rules. The United Kingdom and Australia have used sandboxes and waivers rather than dedicated P2P licences. India's state-level pilot relied on a distribution licensee's billing and settlement. These arrangements lower some barriers but do not create a single cross-border market. The most plausible near-term path is hybrid: community or aggregator-led trading inside existing retail and network arrangements, with blockchain or a shared ledger where auditability justifies the cost. Token-driven expansion should not be assumed; this report contains no token-price forecasts, and token prices are not evidence of energy-trading value.",
]

TABLE1_HEAD = ["Dimension", "Finding", "Evidence and confidence"]
TABLE1_ROWS = [
    [
        "Technical feasibility",
        "Interval metering, automated settlement, and retailer billing integration can work at pilot scale. CESC and Freo 48 both integrated platform output with billing or settlement processes.",
        "High for pilot scale; limited public evidence at production scale.",
    ],
    [
        "Economics",
        "P2P value depends on the gap between retail supply cost and export revenue. Tariff design, not ledger technology, is the main determinant. Freo phase one lost money for most households; phase two produced gains for a majority.",
        "High for the direction; project-specific. Reported figures are not audited.",
    ],
    [
        "Regulation",
        "The EU recognizes energy sharing; the UK and Australia use sandboxes; India relies on distribution-licensee settlement. No single model dominates.",
        "High on the direction; national implementation and transposition vary.",
    ],
    [
        "Adoption",
        "Liquidity, trust, digital complexity, and equity limit participation. Engagement decays without automation.",
        "Moderate to high; one Swiss field study and pilot surveys support the pattern.",
    ],
    [
        "Scaling",
        "Hybrid community and aggregator models are the most plausible near-term path. Token-based mass adoption is not demonstrated.",
        "Author judgment; not an observed outcome.",
    ],
]

SCOPE = [
    "Scope. The report surveys pilot and production projects that enable residential or household renewable-energy P2P trading. It examines technical feasibility, economic viability, regulatory status, and adoption barriers. It covers six jurisdictions: Australia, the United States, India, the United Kingdom, the Netherlands, and Italy. It is a desk review, not a meta-analysis; project sizes and durations are not standardized.",
    "Definitions. P2P trading is defined here as the sale of renewable energy between market participants under a contract with pre-determined conditions governing automated execution and settlement, directly or through a certified third party such as an aggregator (Directive (EU) 2018/2001, Article 2(18)). DePIN is used in its common industry sense: a network of physical infrastructure, in this case generation, storage, meters, and grid connections, coordinated by decentralized software, often a permissioned or public ledger. The term is an analytic category, not a claim that every P2P energy platform is a DePIN project. Many use a centralized database or a permissioned ledger; the value can be settlement and auditability rather than a token.",
    "Method and limitations. Sources were selected for recency and primary status: regulator and EU instruments, project reports, vendor case studies, and peer-reviewed reviews. Vendor case studies are useful for scale and design but are marketing documents; their figures are labeled reported. Pilot results are not directly comparable because definitions of participants, trading share, and savings differ. No independent audit of billing or metering was available. The report does not estimate market size, adoption rates, or returns; such estimates would require primary data that are not public.",
]

TECH = [
    "Metering and measurement. Residential P2P trading requires interval data that can attribute generation and consumption to specific households. Existing advanced metering infrastructure can provide this, but data latency, meter coverage, and data-sharing arrangements vary. The CESC pilot used communicable-type meters and downloaded metering data for customers; the Freo 48 trial integrated platform output with the retailer's billing system and reported that consumption and trading data matched 100% after minor modifications. These are meaningful results: they show that settlement can be reconciled with existing retail processes. They also show the cost. Data must be accurate, timely, and protected, and the platform must handle exceptions such as meter faults, missing data, and boundary changes. Blockchain does not solve these data problems; it records claims about data that must still be collected and trusted.",
    "Smart-contract settlement. Smart contracts can automate clearing, netting, and payment between parties once prices and volumes are agreed. In a physical electricity system, however, the electrons are delivered over the grid; the ledger typically records a financial or renewable-attribute claim. That design works only if the contract logic reflects the real settlement rule, if oracles or market operators supply trustworthy prices, and if the law gives the settlement record finality. The Freo 48 report and the CESC case study both emphasize integration with existing billing systems rather than a fully disintermediated process. This is a mature engineering finding: the hard parts are reconciliation, customer billing, and dispute resolution, not consensus alone. Permissioned ledgers may be more appropriate than public chains for residential settlement because they offer privacy, throughput, and predictable governance; the evidence does not show that a public token is necessary for a working local market.",
    "Grid compliance and market integration. P2P trading does not remove the distribution network's responsibilities. The network operator still manages voltage, hosting capacity, balancing, and safety. Local trading can reduce peak imports or defer upgrades, but it can also shift constraints and create settlement obligations. The EU framework is relevant because it distinguishes energy sharing from supplier obligations and requires network charges to remain fair and non-discriminatory; the consolidated Electricity Directive includes a right to energy sharing (Article 15a), with limited exemptions from supplier obligations for small shares, subject to national transposition. In practice, projects need a clear settlement agent, a metering responsibility, and a licensing route. Where those are missing, a pilot can succeed technically but cannot scale commercially. The evidence therefore supports a conditional conclusion: technical feasibility is demonstrated, grid and market integration is the binding constraint.",
]

PROJECT_INTRO = (
    "Table 2 lists six projects across six jurisdictions. The status column uses the brief's three categories. "
    "Concluded includes completed pilots and discontinued projects; active means a current demonstration or regulatory "
    "process with public evidence of ongoing work. The table deliberately distinguishes project scale from commercial "
    "maturity: a 1,001-participant pilot is large for the field but is not a production market."
)

TABLE2_HEAD = ["Project and region", "Technology approach", "Status", "Key evidence and interpretation"]
TABLE2_ROWS = [
    [
        "Freo 48 / RENeW Nexus, Fremantle, Western Australia, Australia",
        "Power Ledger blockchain platform integrated with the retailer's billing system; rooftop solar and household loads; 48 households in two phases.",
        "Concluded (2018-2020)",
        "Phase 1: 18 households, 19.3% of energy from peers, 17 of 18 worse off than the retailer tariff. Phase 2: 29 households, 38% peer share, 18 of 29 better off. Technically feasible; tariff design decisive.",
    ],
    [
        "Brooklyn Microgrid / TransActive Grid, Brooklyn, New York, United States",
        "LO3 Energy and ConsenSys TransActive Grid using an Ethereum-based ledger and custom meters; virtual marketplace; physical delivery over Con Edison's network.",
        "Concluded (first trade 2016; ceased by 2025)",
        "First paid P2P trade on 11 April 2016; about 60 meters and 350 sign-ups. No completed islanded microgrid documented; site activity stopped in 2019.",
    ],
    [
        "CESC/ISGF/Power Ledger, Kolkata, West Bengal, India",
        "Power Ledger blockchain platform with AMR and smart meters; fixed, preferential, and dynamic price scenarios; shadow billing integrated with CESC's billing system.",
        "Concluded (2022-2023)",
        "1,001 participants (213 prosumers, 788 consumers); about 8 MW of rooftop PV; 10% average consumer rate reduction reported; about INR 40 per month average participant saving; prosumers reported about INR 900 per month versus gross metering. Vendor and industry-reported.",
    ],
    [
        "EDF/Repowering London/Electron CommUNITY, Brixton, London, United Kingdom",
        "Blockchain P2P platform (Electron) at an apartment complex; EDF, Repowering London, and academic partners; Ofgem regulatory sandbox.",
        "Concluded (Ofgem sandbox, completed by 2020)",
        "Tested local trading and billing among residents in a regulated sandbox. The evidence supports feasibility and regulatory learning, not residential scale; no public operational outcome is reported here.",
    ],
    [
        "U2Demo, Scheveningen and The Hague, Netherlands",
        "Open-source P2P trading and energy-sharing platform; privacy-preserving design; grid-constraint and flexibility coordination; digital twin and pilot data.",
        "Active (launched 2024)",
        "Horizon Europe demonstration in four European sites. Periodic reporting shows algorithms and proof-of-concepts developed and pilot preparation advancing; no final residential outcome is available.",
    ],
    [
        "U2Demo, Vallevignale, Italy",
        "Open-source P2P and energy-sharing platform across multiple buildings; existing PV, battery storage, and EV charging; community governance and benefit-sharing.",
        "Active (launched 2024)",
        "Same Horizon Europe programme; focuses on multi-building sharing, flexibility, and fairness. Research-stage; no commercial-scale results.",
    ],
]

PROJECT_PATTERN = (
    "Pattern. The concluded projects are mostly single-city pilots with a single utility or community. The active projects "
    "are European research demonstrations with public funding. None of the reviewed cases shows a large residential P2P "
    "market operating at scale without a utility, aggregator, or community intermediary. That is not evidence that such "
    "a market is impossible; it is evidence that the field has not yet moved from demonstration to replication."
)

ECON = [
    "The core arithmetic. A peer price must clear between the buyer's retail cost and the seller's alternative revenue. If the seller faces a feed-in tariff, the peer price must exceed it; if the buyer faces a retail tariff that includes network charges, margins, and taxes, the peer price must be below it. The size of that spread determines the surplus. Network charges are the critical omitted variable. In one IRENA illustration, network costs account for about 41% of electricity cost; if peer trades avoid those charges while the network operator still provides the service, the incumbent and the network lose revenue unless a separate charge is applied. If the full network cost is loaded into the peer price, the buyer's advantage shrinks. This is a cost-allocation problem, not a technology problem.",
    "Australia. Freo 48 is the clearest natural experiment. In phase one, 17 of 18 households (94%) were worse off than the retailer's A1 tariff, and peer trading supplied 19.3% of energy. In phase two, 18 of 29 households (62%) were better off and 38% of energy was peer-traded. The report attributes the change to tariff design and the role of the retailer's billing, not to a sudden improvement in the ledger. The lesson is that P2P can work economically when the surrounding tariff and settlement rules create a viable spread; under a fixed, low-value energy component, it often does not.",
    "India. The CESC pilot reports a 10% average reduction in consumer energy rates and about INR 40 per month average savings for participants. Prosumers reported about INR 900 per month compared with gross metering. The scale, 1,001 participants and about 8 MW of rooftop PV, is notable. But the averages conceal dispersion, and the comparison matters: a prosumer may gain against gross metering while losing against a feed-in tariff or net metering. The pilot was also a shadow-billing exercise, not a fully commercial retail offering. It is best read as evidence that P2P can reduce consumer bills in a high-retail-price, distributed-generation setting, not as evidence of universal profitability.",
    "What the numbers do not show. The reviewed cases do not provide a consistent basis for calculating internal rates of return, customer acquisition costs, or network-cost savings. Vendor figures are not audited, and pilot incentives may have been subsidized. The report therefore treats the economic evidence as directional: P2P can create value at the margin for selected participants in selected tariff environments, but the evidence does not support a claim that residential P2P is a generally profitable business model today.",
]

REG = [
    "Australia. The Freo 48 trial operated within the National Electricity Market and the retail framework, with the retailer involved in billing. The trial's recommendations focused on tariff reform and a dynamic feed-in tariff rather than a new P2P licence. This is a common pattern: regulators allowed a limited experiment but left the underlying market design intact.",
    "United States. Brooklyn was an independent microgrid demonstration, not a change to state retail regulation. The platform traded renewable-energy attributes and financial claims while electricity continued to flow through the existing distribution system. The absence of a completed islanded microgrid is important: the project did not need to create a separate grid, which lowered regulatory risk but also limited the claim that P2P can operate outside the utility's system.",
    "India. The CESC/ISGF pilot used a distribution licensee's billing and settlement functions and presented findings to the West Bengal State Electricity Regulatory Commission. This is a pragmatic route: the licensee remains the regulated interface, and the platform coordinates transactions. It avoids creating a new retail market but also means the utility's incentives and rules determine the outcome.",
    "United Kingdom. CommUNITY was an Ofgem sandbox project. The sandbox provided time-limited regulatory relief; it did not create a permanent P2P licence. The completed trial is evidence that regulators can host experimentation, not that the market has been liberalized.",
    "European Union. The EU is the most developed statutory environment. The Renewable Energy Directive defines P2P trading and requires an enabling framework for renewable energy communities; the Electricity Directive, as amended, includes a right to energy sharing (Article 15a) and addresses network charges and metering. The Dutch and Italian U2Demo pilots sit in this framework. The main gap is implementation: transposition, tariff design, and network-charge rules remain national, and the right is not the same as a guarantee of profitable trading.",
    "Cross-cutting regulatory finding. The jurisdictions reviewed use four routes: statutory frameworks (EU), sandboxes (UK, Australia), state licensing (India), and utility-led demonstrations (US). None has produced a dominant residential P2P market. The regulatory barrier is less the absence of permission than the absence of a stable cost-allocation rule that makes peer trading better for all parties.",
]

BARRIERS = [
    "Economics and tariff design. The most frequently reported barrier is the spread between retail and export prices. If network charges and fixed costs are recovered through volumetric retail tariffs, P2P can look like double payment: the buyer still pays network charges, and the seller may not capture the full retail margin. Regulators must decide whether to exempt peer trades from network charges, impose a separate charge, or use a different cost-allocation mechanism. Each choice has distributional effects. This barrier is consistent across the case studies and the reviews.",
    "Metering, data, and cyber risk. Settlement requires reliable interval data and a reconciliation process. Metering costs, data ownership, privacy, and cybersecurity are material. A smart contract can automate payment, but it cannot verify the physical flow of electricity. If the price or quantity is supplied by a centralized oracle, the decentralization claim is partly nominal. The evidence from CESC and Freo 48 shows that integration, not consensus, is the practical bottleneck.",
    "Trust, engagement, and complexity. A one-year field study of a Swiss P2P market found that of 37 households, nine never registered for the web app; only 20 changed bids more than ten times, and one participant changed bids 142 times. Stated willingness to pay a premium for local solar was not fully reflected in bids. This is a useful caution: enthusiasm at launch is not sustained engagement. Surveys also show that complexity, trust, and benefit-sharing fairness matter, especially for renters and households without capital.",
    "Liquidity and scale. P2P markets need enough participants and enough complementary load to create matches. A small island or apartment block can work as a closed system; a diffuse residential market needs liquidity across neighborhoods and seasons. The reviewed projects are small by power-system standards. Low liquidity raises settlement costs and reduces the number of trades, which undermines the case for specialized platforms.",
    "Equity and access. Benefits accrue first to households with roofs, capital, and digital access. Renters, low-income households, and those without solar may be excluded or face higher costs. The EU framework requires non-discriminatory access and attention to vulnerable customers, but the pilot evidence is thin. A market that improves outcomes for early adopters while leaving others worse off is not a wholesale solution.",
    "Technical specificity. Blockchain is often presented as the enabling technology, but the reviewed cases use permissioned or hybrid architectures. The relevant technical requirements are data quality, settlement finality, interoperability, and cybersecurity. Public-chain throughput and energy use are less important for small residential settlements than privacy, governance, and integration with existing billing. The report therefore treats blockchain as one possible implementation, not as a necessary condition.",
]

SCALING = [
    "Three scenarios can be distinguished, without assigning probabilities. The most likely near-term path is continued pilot-to-pilot activity: community energy projects, aggregators, and utility-led marketplaces use P2P or energy-sharing tools where they fit, while regulators publish cost-allocation rules. A second path is targeted reform: the EU implementation of energy-sharing rights, state-level Indian rules, and sandbox evaluations lead to more replicated commercial models in a few jurisdictions. A third, less likely path is rapid token-driven mass adoption, which would require cost reductions, consumer demand, and regulatory permission that the evidence does not yet show.",
    "The strongest signals for scaling are regulatory clarity in the EU, the demonstrated ability of platforms to integrate with retail billing, and the potential for local trading to reduce congestion or defer network upgrades. The strongest signals against are thin retail spreads, network-charge leakage, limited liquidity, and the difficulty of engaging households beyond early adopters. A reasonable assessment is that residential P2P trading will grow as a niche within community, commercial, and aggregator-led markets before it becomes a mass residential alternative to retail supply. The decisive variables are tariff design, metering cost, and the willingness of incumbents to participate, not the price of a token.",
]

CONCLUSION = (
    "On the evidence reviewed, DePIN-based residential P2P renewable-energy trading is technically feasible in controlled "
    "settings and can produce measurable consumer or prosumer benefits, but it is not yet a proven mass-market business "
    "model: the concluded projects were pilots, the active projects are funded demonstrations, and the economic results "
    "depend heavily on tariff design, network-cost allocation, metering integration, and liquidity rather than on the "
    "distributed ledger itself. The near-term outlook is therefore moderate and conditional: expect continued experimentation "
    "and hybrid community and aggregator models, with scaling concentrated where regulators provide stable cost-allocation "
    "rules and incumbents participate; do not expect rapid token-driven replacement of retail supply, and treat "
    "vendor-reported savings as hypotheses to be independently tested. The main risks are regulatory reversal or delay, "
    "network-cost disputes, weak engagement, and overinvestment in ledger infrastructure that does not solve metering or "
    "billing; the main opportunity is a lower-cost, more transparent local market that can complement, rather than displace, "
    "existing retail and network services."
)

REFERENCES = [
    "Bukar, A. L., Hamza, M. F., Ayub, S., Abobaker, A. K., Modu, B., Mohseni, S., Brent, A. C., Ogbonnaya, C., Mustapha, K., and Idakwo, H. O. (2023). Peer-to-peer electricity trading: A systematic review on current developments and perspectives. Renewable Energy Focus, 44, 317-333. https://doi.org/10.1016/j.ref.2023.01.008",
    "ESMAP and India Smart Grid Forum. (2023). P2P trading of green energy on blockchain platforms [Presentation]. https://www.esmap.org/sites/default/files/2022/Presentations/ESMAP-ISGF%20Webinar%20on%2025%20October%202023%20-%20P2P%20Trading%20of%20Green%20Energy%20on%20Blockchain%20Platforms%20-%20FINAL%20-%2025%20October%202023.pdf",
    "European Commission. (2018). Directive (EU) 2018/2001 of the European Parliament and of the Council of 11 December 2018 on the promotion of the use of energy from renewable sources (recast). https://eur-lex.europa.eu/eli/dir/2018/2001/oj",
    "European Commission. (2019). Directive (EU) 2019/944 of the European Parliament and of the Council of 5 July 2019 on common rules for the internal market in electricity. https://eur-lex.europa.eu/eli/dir/2019/944/oj",
    "IRENA. (2020). Peer-to-peer electricity trading: Innovation landscape brief. International Renewable Energy Agency. https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2020/Jul/IRENA_Peer-to-peer_electricity_trading_2020",
    "Mengelkamp, E., Gärttner, J., Rock, K., Kessler, S., Orsini, L., and Weinhardt, C. (2018). Designing microgrid energy markets: A case study: The Brooklyn Microgrid. Applied Energy, 210, 870-880. https://doi.org/10.1016/j.apenergy.2017.06.054",
    "Ofgem. (2018). Outcome of sandbox window 1. https://www.ofgem.gov.uk/sites/default/files/docs/2018/09/outcome_of_sandbox_window_1.pdf",
    "Ofgem. (2019). Enabling trials through the regulatory sandbox. https://www.ofgem.gov.uk/sites/default/files/docs/2019/02/enabling_trials_through_the_regulatory_sandbox.pdf",
    "Power Ledger. (2020). RENeW Nexus [Case study]. https://powerledger.io/case-studies/renew-nexus/",
    "Power Ledger. (2023). CESC and ISGF: Peer-to-peer trading in India [Case study]. https://powerledger.io/case-studies/cesc-india/",
    "RENeW Nexus Project. (2020). RENeW Nexus project report. https://uploads-ssl.webflow.com/5fc9b61246966c23f17d2601/607e724f8dfb1a2d5928bbc0_renew-nexus-project-report.pdf",
    "Soto, E. A., Bosman, L., Wollega, E., and Leon-Salas, W. D. (2021). Peer-to-peer energy trading: A review of the literature. Applied Energy, 283, 116268. https://doi.org/10.1016/j.apenergy.2020.116268",
    "Sun, Z., Tavakoli, S., Khalilpour, K., Voinov, A., and Marshall, J. P. (2024). Barriers to peer-to-peer energy trading networks: A multi-dimensional PESTLE analysis. Sustainability, 16(4), 1517. https://doi.org/10.3390/su16041517",
    "U2Demo. (2024). What do citizens really want from energy sharing? [Deliverable D1.2]. https://u2demo.eu/what-do-citizens-really-want-from-energy-sharing/",
    "Wörner, A., Tiefenbeck, V., Wortmann, F., Meeuw, A., Ableitner, L., Fleisch, E., and Azevedo, I. (2022). Bidding on a peer-to-peer energy market: An exploratory field study. Information Systems Research, 33(3), 794-808. https://doi.org/10.1287/isre.2021.1098",
]

# Add access dates to reference URLs without making the text unreadable.
REFERENCES_WITH_ACCESS = []
for ref in REFERENCES:
    if ref.rstrip().endswith(".pdf") or ref.rstrip().endswith("/") or "doi.org" in ref:
        REFERENCES_WITH_ACCESS.append(ref.rstrip() + f". {ACCESS}")
    else:
        REFERENCES_WITH_ACCESS.append(ref.rstrip() + f". {ACCESS}")

# -----------------------------------------------------------------------------
# Markdown
# -----------------------------------------------------------------------------

def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(cell.replace("|", "/") for cell in row) + " |")
    return "\n".join(lines)

md = []
md.append(f"# {TITLE}")
md.append("")
md.append(f"*{SUBTITLE}*")
md.append("")
for m in META:
    md.append(f"- {m}")
md.append("")
md.append(INTRO_NOTE)
md.append("")
md.append("## 1. Executive summary")
md.append("")
for p in EXEC_SUMMARY:
    md.append(p)
    md.append("")
md.append("### Table 1. Cross-cutting findings and confidence")
md.append("")
md.append(md_table(TABLE1_HEAD, TABLE1_ROWS))
md.append("")
md.append("## 2. Scope, method, and definitions")
md.append("")
for p in SCOPE:
    md.append(p)
    md.append("")
md.append("## 3. Technical feasibility")
md.append("")
for p in TECH:
    md.append(p)
    md.append("")
md.append("## 4. Project catalogue")
md.append("")
md.append(PROJECT_INTRO)
md.append("")
md.append("### Table 2. Project catalogue and status by jurisdiction")
md.append("")
md.append(md_table(TABLE2_HEAD, TABLE2_ROWS))
md.append("")
md.append(PROJECT_PATTERN)
md.append("")
md.append("## 5. Economic viability")
md.append("")
for p in ECON:
    md.append(p)
    md.append("")
md.append("## 6. Regulatory status by jurisdiction")
md.append("")
for p in REG:
    md.append(p)
    md.append("")
md.append("## 7. Adoption barriers")
md.append("")
for p in BARRIERS:
    md.append(p)
    md.append("")
md.append("## 8. Near-term scaling prospects")
md.append("")
for p in SCALING:
    md.append(p)
    md.append("")
md.append("## 9. Risk and outlook conclusion")
md.append("")
md.append(CONCLUSION)
md.append("")
md.append("## References")
md.append("")
for i, ref in enumerate(REFERENCES_WITH_ACCESS, 1):
    md.append(f"{i}. {ref}")
    md.append("")

MD_PATH.write_text("\n".join(md), encoding="utf-8")

# -----------------------------------------------------------------------------
# PDF
# -----------------------------------------------------------------------------

PAGE_W, PAGE_H = A4
LM = RM = 17 * mm
TM = 18 * mm
BM = 18 * mm
CONTENT_W = PAGE_W - LM - RM

styles = getSampleStyleSheet()
body = ParagraphStyle(
    "Body", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.6,
    leading=12.8, alignment=TA_JUSTIFY, spaceAfter=6, splitLongWords=1,
)
body_small = ParagraphStyle(
    "BodySmall", parent=body, fontSize=8.8, leading=11.4, spaceAfter=4,
)
h1 = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=14,
    leading=17, spaceBefore=12, spaceAfter=6, textColor=colors.HexColor("#17324d"),
    keepWithNext=1,
)
h2 = ParagraphStyle(
    "H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11,
    leading=14, spaceBefore=8, spaceAfter=4, textColor=colors.HexColor("#1f4e79"),
    keepWithNext=1,
)
title = ParagraphStyle(
    "Title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=18,
    leading=21, alignment=TA_LEFT, spaceAfter=6, textColor=colors.HexColor("#10263a"),
)
subtitle = ParagraphStyle(
    "Subtitle", parent=body, fontName="Helvetica-Oblique", fontSize=11.5,
    leading=14.5, alignment=TA_LEFT, spaceAfter=8, textColor=colors.HexColor("#333333"),
)
meta = ParagraphStyle(
    "Meta", parent=body, fontSize=8.4, leading=11, alignment=TA_LEFT, spaceAfter=2,
    textColor=colors.HexColor("#333333"),
)
note = ParagraphStyle(
    "Note", parent=body, fontSize=8.6, leading=11.2, alignment=TA_JUSTIFY,
    backColor=colors.HexColor("#eef3f8"), borderColor=colors.HexColor("#9bb8cf"),
    borderWidth=0.5, borderPadding=5, spaceBefore=4, spaceAfter=8,
)
cell = ParagraphStyle(
    "Cell", parent=body, fontSize=7.7, leading=9.5, alignment=TA_LEFT, spaceAfter=0,
)
cell_head = ParagraphStyle(
    "CellHead", parent=cell, fontName="Helvetica-Bold", textColor=colors.white,
)
ref = ParagraphStyle(
    "Ref", parent=body, fontSize=8.2, leading=10.6, alignment=TA_LEFT,
    spaceAfter=4, wordWrap="CJK",
)


def P(text, style=body):
    return Paragraph(text, style)


def make_table(headers, rows, widths, header_bg="#1f4e79"):
    data = [[Paragraph(h, cell_head) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), cell) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(header_bg)),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#8ea9bd")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7fa")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#b9c7d2"))
    canvas.setLineWidth(0.4)
    canvas.line(LM, PAGE_H - 13 * mm, PAGE_W - RM, PAGE_H - 13 * mm)
    canvas.setFont("Helvetica", 7.2)
    canvas.setFillColor(colors.HexColor("#445566"))
    canvas.drawString(LM, PAGE_H - 11.5 * mm, "DePIN residential P2P renewable-energy trading | Order cmx7xhmbg03ypkc2prvjvh2ef")
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 11.5 * mm, f"Page {doc.page}")
    canvas.line(LM, 14 * mm, PAGE_W - RM, 14 * mm)
    canvas.drawString(LM, 10.5 * mm, "Research report | 4 December 2026 | Public sources only")
    canvas.restoreState()


doc = SimpleDocTemplate(
    str(PDF_PATH), pagesize=A4, leftMargin=LM, rightMargin=RM,
    topMargin=TM, bottomMargin=BM,
    title=TITLE, author="Research report", subject="DePIN residential P2P renewable-energy trading",
)

story = []
story.append(P(TITLE, title))
story.append(P(SUBTITLE, subtitle))
story.append(Spacer(1, 4))
for m in META:
    story.append(P(m, meta))
story.append(Spacer(1, 4))
story.append(P(INTRO_NOTE, note))
story.append(Spacer(1, 2))

story.append(P("1. Executive summary", h1))
for p in EXEC_SUMMARY:
    story.append(P(p))
story.append(Spacer(1, 3))
story.append(P("Table 1. Cross-cutting findings and confidence", h2))
story.append(make_table(TABLE1_HEAD, TABLE1_ROWS, [32 * mm, 95 * mm, 55 * mm]))
story.append(Spacer(1, 4))

story.append(P("2. Scope, method, and definitions", h1))
for p in SCOPE:
    story.append(P(p))

story.append(P("3. Technical feasibility", h1))
for p in TECH:
    story.append(P(p))

story.append(P("4. Project catalogue", h1))
story.append(P(PROJECT_INTRO))
story.append(Spacer(1, 3))
story.append(P("Table 2. Project catalogue and status by jurisdiction", h2))
story.append(make_table(TABLE2_HEAD, TABLE2_ROWS, [42 * mm, 55 * mm, 27 * mm, 58 * mm]))
story.append(Spacer(1, 4))
story.append(P(PROJECT_PATTERN))

story.append(P("5. Economic viability", h1))
for p in ECON:
    story.append(P(p))

story.append(P("6. Regulatory status by jurisdiction", h1))
for p in REG:
    story.append(P(p))

story.append(P("7. Adoption barriers", h1))
for p in BARRIERS:
    story.append(P(p))

story.append(P("8. Near-term scaling prospects", h1))
for p in SCALING:
    story.append(P(p))

story.append(PageBreak())
story.append(P("9. Risk and outlook conclusion", h1))
story.append(P(CONCLUSION))
story.append(Spacer(1, 8))
story.append(P("References", h1))
for i, ref_text in enumerate(REFERENCES_WITH_ACCESS, 1):
    story.append(P(f"{i}. {ref_text}", ref))

doc.build(story, onFirstPage=on_page, onLaterPages=on_page)

print(f"PDF written: {PDF_PATH}")
print(f"Markdown written: {MD_PATH}")
print(f"References: {len(REFERENCES_WITH_ACCESS)}")