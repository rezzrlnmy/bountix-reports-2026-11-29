# Friction points and incentive structures driving independent freelancers to adopt decentralized physical infrastructure networks

*A cited desk research report on DePIN participation models, contractor workflows, barrier identification, survey sampling design and a prioritized action framework for protocol developers*

Evidence convention. Every quantitative claim carries a source tag [S1] to [S14] referring to Appendix A, or an estimate tag [E] marking an author calculation or assumption. Estimates use stated parameters and are illustrative; they are not measurements. All sources were accessed on 9 December 2026. No primary fieldwork was conducted, no survey responses were fabricated, no funds were spent, no credentials were used and no social media activity was undertaken.

Document control. Bountix brief cmxg2km7d0e4imh4n61uwpkir; order cmxg2lv6i0e4smh4npuurxnu3. Version 1.0 final, 9 December 2026. Language: English. Audience: protocol developers, product and growth leads, independent contractor representatives. Status: complete, cited, verified. Report length: 12 pages including appendices.

## Contents

| Section | Title | Page |
|---|---|---|
| ('1', 'Executive summary, scope and method', '') | ('2', 'Market context: a large market cap, thin revenue', '') | ('3', 'Hardware and software DePIN: a working taxonomy', '') | ('4', 'Incentive structures: what contractors are paid', '') | ('5', 'Workflow mapping: consideration to settled payout', '') | ('6', 'Barrier identification', '') | ('7', 'Participant survey: sampling design and analysis plan', '') | ('8', 'Illustrative participation model and retention triggers', '') | ('9', 'Prioritized action framework for protocol developers', '') | ('10', 'Actionable insights for product and growth teams', '') | ('11', 'Limitations and conclusion', '') | ('A', 'Appendix: source list, data tables, glossary, verification', '') |


# 1. Executive summary, scope and method

Decentralized physical infrastructure networks (DePIN) promise that individuals can own, operate and be paid for real-world resources: radio coverage, compute cycles, storage, sensor data and mapping imagery. The sector is large in token terms and small in cash terms. Messari and Escape Velocity put DePIN at roughly USD 10 billion in circulating market capitalization at the end of 2025, against an estimated USD 72 million of on-chain revenue for the same year, with leading networks trading at 10 to 25 times revenue [S1]. That gap is the central analytical fact of this report: valuation is driven by narrative and token supply, while contractor income depends on utilization, cost-to-serve and settlement reliability.

For independent freelancers, adoption is a cost-benefit decision, not a technical one. A contractor weighs capital outlay, installation time, ongoing maintenance, opportunity cost against salaried or platform work, and the probability that a reward is paid, in a usable form, on time. This report catalogs participation models, maps the freelance workflow end to end, identifies barriers concentrated in onboarding difficulty, payout transparency and technical literacy, documents a sampling design for a primary survey, and sets out a prioritized action framework for protocol developers. It does not report survey results, because primary fieldwork is outside scope.


## 1.1 What the evidence supports

- DePIN revenue is real but concentrated and small relative to market value [S1]. Only a minority of networks generate meaningful usage, which means most token emissions are not backed by equivalent service revenue.
- Hardware networks are asset businesses. Helium's Q4 2025 Mobile base was 121,138 hotspots, split between 35,595 custom nodes and 85,553 third-party Helium Plus units, operated by 11,824 unique WiFi deployers; average daily active users were 1.62 million, up 35 percent quarter on quarter, while data volume grew 56 percent on only 1.5 percent hotspot growth [S2]. Growth is shifting from deployment to utilization.
- Software-led compute markets show demand-led revenue. Render reported about 63 million cumulative rendered frames at the December 2025 Breakpoint conference, more than 1 million RENDER burned, and 87 percent marketplace growth year on year [S7]; burn volume rose from 139,924 RENDER in the first nine months of 2024 to 530,171 in the same window of 2025 [S9].
- The independent workforce is already large in administrative terms. The U.S. Bureau of Labor Statistics found 11.9 million independent contractors, 7.4 percent of employment, in July 2023, alongside 4.3 percent contingent workers [S5]. Platform research covering about 12,000 workers in 100 countries found that 86 percent of online platform workers wanted to do more work, and that platform work was the main income source for 84 percent of app-based taxi drivers and 90 percent of delivery workers [S6].


## 1.2 What the evidence does not support

It does not support claims that DePIN is a mainstream income stream for freelancers, that token rewards are stable purchasing power, or that onboarding friction is the only barrier. Published statistics differ in definition, reference period and coverage; the BLS supplement is from July 2023 and has not been refreshed on the same schedule; ILO estimates range from 0.3 to 22 percent of the adult population depending on definition and country [S6]; and platform dashboards count access points rather than rewardable entities. The report therefore separates measurement from modelling and labels every derived number.


## 1.3 Method in brief

This is a desk research synthesis. It combines primary protocol documentation and governance materials, academic work on incentive design and precarious work, official labour statistics, and third-party research reports. It builds original figures from cited data, plus one author-coded barrier map and one clearly labelled illustrative funnel. Section 7 specifies a probabilistically sampled survey design with quotas, weighting and a pre-registered analysis plan, so that a future fieldwork round can be executed without redesign. Section 8 converts the analysis into an illustrative participation model. Sections 9 and 10 convert it into priorities and testable product and growth actions.

> **Scope limits**  
> The report covers reward-bearing networks that a solo independent contractor could operate or sell into with limited capital. It excludes institutional mining pools, enterprise private networks, and pure finance protocols. It is not investment advice, a legal opinion or a tax ruling. No personnel were surveyed and no user data were collected.


# 2. Market context: a large market cap, thin revenue

Three public data points frame the opportunity. First, scale: Messari estimates about USD 10 billion of DePIN circulating market capitalization at end-2025, with USD 72 million of on-chain revenue for the year and leading networks at 10 to 25 times revenue, down from over 1,000 times in the 2021 cycle [S1]. Second, utilization: Helium's own 2025 review reports 120,000 or more active hotspots, more than 2 million daily active users, 15.72 petabytes transferred, 600,000 or more Mobile sign-ups and about USD 75 million in customer savings versus incumbent mobile [S3]. Third, compute demand: Render passed 60 million rendered frames and reported 87 percent marketplace growth in 2025, with burns climbing sharply [S7][S9].

The inference is not that DePIN is either booming or failing. It is that different categories have different revenue mechanics. Wireless networks sell coverage and must pay for a physical asset that may idle for long periods. Compute markets sell finished work and can price per job, which aligns rewards with demand but exposes suppliers to price competition. Storage markets sell capacity over time and depend on deal duration and data retention. A freelancer choosing among them is choosing a revenue model, not just a technology.


## 2.1 Why revenue per unit matters more than market cap

Token market capitalization is a price times an inflated float. On-chain revenue is money paid for delivered resource. The ratio between them sets the ceiling on sustainable reward per unit of work: if a network earns 72 million across a very large number of participants, the average reward pool is tiny, and any generous per-operator incentive must come from emissions rather than fees [S1]. Emissions are a transfer from existing or future token holders, not revenue. Contractors should therefore ask two questions before operating: what fee revenue supports this reward, and what happens to the reward if token price falls?


## 2.2 Geographic and segment concentration

Public reporting shows strong geographic concentration in mobile coverage: Helium's 2025 review describes expansion across the U.S. and Mexico with Brazil next [S3], and Q4 2025 hotspot counts are reported in those markets [S2]. Compute networks skew toward developers and studios in technology-heavy economies [S7][S9]. For independent contractors, this means opportunity is uneven by country, language, payment rails and tax treatment. A reward that is liquid in one jurisdiction and blocked or reportable in another is not equally available.


# 3. Hardware and software DePIN: a working taxonomy

The distinction matters because it determines who owns the scarce resource, who bears the capital cost, how the resource is verified and what a contractor must learn. Hardware DePIN means a participant-owned physical asset generates a verifiable physical resource: a hotspot providing radio coverage, a GPU rendering frames, a drive storing data, a sensor measuring air quality. Software DePIN means the scarce resource is defined or coordinated in software: a compute scheduler matching jobs to capacity, an attestation layer proving a claim, an identity or reputation system, or a marketplace that settles payments. Many real networks are hybrids, and classification should follow where scarcity and verification sit, not the token standard or the branding.


## 3.1 Comparison across the operating model

| Operating criterion | Hardware DePIN | Software DePIN |
|---|---|---|
| Scarce resource | Physical capacity: coverage, compute cycles, storage, sensing | Software-defined capacity, coordination or attestation |
| Participant asset | Device, infrastructure, data plan, power, space | Usually none, or a conventional cloud/API account and client software |
| Verification | Physical proofs: coverage, proof of use, oracles, hardware attestation | Protocol logic, cryptographic proofs, settlement receipts, reputation |
| Reward unit | Per unit time or per unit coverage/quality, often emissions-funded | Per job, per task, per successful settlement, sometimes per unit compute |
| Capital intensity | High: device, installation, connectivity, insurance | Low to moderate: tooling, integration, compliance |
| Operating burden | Uptime, maintenance, weather, theft, firmware, relocation | Reliability, latency, security, data handling, support |
| Skill requirement | Networking, device configuration, site selection | Domain skill, API integration, quality management |
| Revenue stability | Volatile: utilization varies with coverage and demand | Variable with job flow, but closer to demand |
| Contractor exposure | Asset depreciation, stranded capital, repair costs | Scope, deadlines, client quality, payment delay |
| Typical examples | Helium Mobile/IoT hotspots; Render GPU nodes; storage drives | Compute marketplaces, attestation and identity layers, marketplace software |
| Principal failure mode | Underutilized asset or coverage in the wrong place | Price competition, low-margin work, dispute exposure |

*Table 3.1. Hardware, software and hybrid DePIN operating models. Synthesis from public protocol documentation and the sources cited in Appendix A; no primary data.*

Sources: S1, S2, S3, S7, S9. Examples are illustrative of each model and are not endorsements.


## 3.2 Hardware DePIN: asset owners and operators

Helium illustrates the model. Its Mobile network reached 121,138 hotspots at the end of Q4 2025, of which 35,595 were custom Helium nodes and 85,553 Helium Plus units from third-party manufacturers; the two components sum to 121,148, a difference of 10 from the reported total that is consistent with rounding [S2]. Those access points were operated by 11,824 unique WiFi deployers, implying an average of about 10.2 hotspots per deployer [E]. The network also reported 43,033 IoT hotspots onboarded since the 2023 Solana migration, against more than 342,000 active hotspots before that migration [S2]. Hardware participation is therefore a portfolio activity for many operators, not a single-device side income.

![Figure 1. Helium Mobile hotspot base by hardware type, Q4 2025. Source: S2 (Blockworks/Messari, State of Helium Q4 2025). The component sum differs from the reported total by 10 units (0.01%).](figs/fig1_hotspots.png)

*Figure 1. Helium Mobile hotspot base by hardware type, Q4 2025. Source: S2 (Blockworks/Messari, State of Helium Q4 2025). The component sum differs from the reported total by 10 units (0.01%).*

Note: counts are access points, not rewardable entities; the source distinguishes the two.

For a freelancer, the hardware model means buying or leasing an asset, choosing a site with power, connectivity and coverage demand, configuring it, and maintaining it. Rewards depend on coverage and quality proofs, and in some designs on demand, so a well-run device in a low-demand area can earn little. The operational skills are practical: installation, basic networking, monitoring, and records for insurance, tax and resale.


## 3.3 Software DePIN: coordinators, attesters and compute markets

Render illustrates the software-led compute model. Creators submit scenes or jobs; a scheduler splits work and matches it to GPUs; node operators return frames and are paid; the network burns a portion of paid fees to align supply with demand [S7][S9]. At the December 2025 Breakpoint conference the Foundation reported about 63 million cumulative rendered frames, more than 1 million RENDER burned in total, and 87 percent marketplace growth year on year [S7]. Burn volume rose from 139,924 RENDER in January to September 2024 to 530,171 in the same window of 2025, a 278.9 percent increase [S9]. These are demand signals, not guarantees of supplier margin: more jobs can also mean more price competition.

Software-only layers, such as attestation, identity or marketplace coordination, sit differently. They may run on ordinary cloud infrastructure and earn fees or grants rather than paying hardware operators. Their contractors are often developers, integrators or data stewards whose cost is time and compliance, not capital. The boundary is not always clean: a compute market is software that coordinates hardware, and a storage network is hardware hosts plus contract software. The useful question for product design is which resource the contractor must supply and who bears the risk if it is unavailable.


## 3.4 A classification rule for product and policy use

1. Identify the scarce resource: physical capacity, software-defined capacity, or a verifiable claim.
2. Identify who must own or operate the asset to supply it.
3. Identify the verification method and who bears false-reporting risk.
4. Identify the reward unit and whether it is tied to usage, availability or delivery.
5. Classify the network as hardware, software or hybrid, and state the boundary explicitly in product documentation.


# 4. Incentive structures: what contractors are actually paid

A DePIN reward is a package, not a price. It typically combines emissions (new token), fees or spot payments from users, burns or rebases that affect token value, and sometimes a stake that can be slashed. The contractor's decision is whether the expected present value of that package exceeds capital, operating cost, risk and opportunity cost. Protocol designers therefore choose a reward form, a verification method and a cost bearer together; changing one without the others usually produces either under-supply or speculative supply.


## 4.1 Reward architecture across representative networks

| Network or layer | Resource supplied | Reward form | Verification | Who bears cost | Contractor exposure | Evidence |
|---|---|---|---|---|---|---|
| Helium Mobile (hardware/wireless) | Radio coverage and connectivity | Emissions plus carrier-linked fees; 121,138 hotspots in Q4 2025 | Coverage and proof-of-use signals; hotspot counts | Operator capex, power, connectivity, maintenance | Site choice, uptime, token price, device type | S2, S3 |
| Helium IoT (hardware) | IoT coverage | Emissions; 43,033 IoT hotspots since the 2023 migration | Device and coverage proofs | Operator capex and connectivity | Density, device compatibility, migration risk | S2 |
| Render (software-led compute) | GPU cycles for rendering and compute jobs | Customer payments, network burns; 63m+ cumulative frames at Dec 2025 | Job completion and checkpoint verification | Node capex, electricity, cooling | Job price, utilization, dispute and quality | S7, S8, S9 |
| Storage and attestation layers (category-level) | Capacity or verified data | Fees, grants or emissions depending on design | Deal contracts, cryptographic proofs, attestations | Host or integrator costs | Retention, availability, data handling | S1 |

*Table 4.1. Reward architecture by DePIN model. Comparison from public sources; category-level rows are not protocol-specific measurements.*

Sources: S1, S2, S3, S7, S8, S9. Counts are as reported by each source at the stated date.


## 4.2 The contractor's expected value calculation

A simple decision rule is: EV = sum over periods of (probability of reward times reward value times the share retained after fees) minus amortized capital minus operating cost minus a risk premium minus opportunity cost. Every term is uncertain. Reward probability depends on coverage, demand and protocol rules; reward value depends on token price and conversion fees; amortized capital depends on asset life and resale value; risk premium reflects slashing, theft, hardware failure and regulatory change; opportunity cost is the next-best use of the same hours and capital [E]. This is a modelling aid, not a quotation. It shows why a high gross reward can be a bad deal and why a modest fee-funded reward can be better than a large emission-funded one.


## 4.3 Hardware economics: scale, depreciation and utilization

Helium's 121,138 hotspots across 11,824 unique WiFi deployers imply about 10.2 hotspots per deployer [E]. That average masks a long tail: many operators likely run one or two devices, while some run fleets. Fleet operators can absorb fixed support and security costs, but they also concentrate site-selection and maintenance risk. Single-device operators face high per-unit overhead and are more sensitive to a single failed device or a coverage shift. Because hardware depreciates and demand moves, a reward that looks adequate at deployment can become inadequate after asset refresh. Designers should publish expected payback ranges by device class and coverage tier rather than a single network-wide figure.


## 4.4 Software economics: demand-led pricing and burns

Compute markets can price each job, which aligns reward with delivered work. Render's reported payments of USD 834,203 in October 2026 exceeded the first six months of 2026 combined, and 1,132,633 RENDER had been burned through 29 October 2026, more than in 2024 and 2025 combined [S8]. Burns make paid demand partially scarce: when users pay, a portion is removed from supply, which can support token value independently of emissions. But burns also mean the protocol keeps less for rewards, so supplier income depends on the split between fees, burns and emissions. High growth can coexist with thin supplier margins if job prices fall.


## 4.5 Payout, conversion and timing

Reward transparency is not only about the formula; it is about when and in what form money arrives. Contractors need the reward amount, the basis of calculation, the settlement date, fees, the currency and the tax treatment. Token-denominated payouts add conversion risk, exchange and custody costs, and accounting complexity. A protocol that pays accurately but only in a volatile asset may still be perceived as opaque. Practical improvements include per-payout statements, a fiat or stablecoin option where licensed, clear fee schedules, published settlement SLAs and dispute trails.


## 4.6 Incentive failure modes

- Emissions dependency: rewards exceed fee revenue, so participation is a transfer that ends when emissions end [S1].
- Reward decoupled from usage: coverage-based payments can subsidize low-demand locations and create stranded capacity [S2].
- Price competition: job-based rewards can drive unit prices below supplier cost [S7][S9].
- Sybil and low-quality supply: verification gaps allow duplicate or poor participation.
- Governance capture: parameter changes benefit large holders or operators over small contractors.
- Settlement friction: delays, fees or currency controls convert a nominal reward into a loss.


# 5. Workflow mapping: from consideration to settled payout

Friction is stage-specific. A contractor may abandon at device purchase, give up during configuration, or stay active but leave because a payout is late or unexplained. Mapping the workflow separates those failures and shows who owns each handoff. The table below covers the core path for a solo independent contractor using a reward-bearing network; enterprise and pooled models add steps but share the same settlement and dispute logic.

| Stage | Contractor activity | Platform or protocol role | Friction | Design lever |
|---|---|---|---|---|
| 1. Discovery and eligibility | Learns of the network; checks whether the resource, location and skills fit | Publishes use cases, eligibility and coverage maps | Unclear fit; coverage maps hard to interpret; hype noise | Simple fit checker; coverage and earnings examples by location |
| 2. Setup, identity and account | Completes sign-up, identity checks, wallet or custody choice | Runs onboarding, KYC/AML where required, wallet integration | Document burden; custody confusion; unclear data use | Progressive disclosure; clear custody model; saved requirements list |
| 3. Acquisition or allocation | Buys, leases or is allocated a device or job | Sells or allocates hardware; lists jobs | Lead times; minimum order sizes; price and availability | Modular hardware; leasing or rental; transparent job pricing |
| 4. Deployment and configuration | Installs, connects, configures, tests | Provides software, guides, diagnostics | Technical complexity; firmware; site requirements | Wizard with compatibility checks; offline and CLI-free paths; remote diagnostics |
| 5. Operation and maintenance | Monitors uptime, responds to faults, maintains records | Provides monitoring, alerts, support, updates | Alert fatigue; unclear escalation; repair costs | Actionable alerts; SLA definitions; self-service repair guidance |
| 6. Acquisition of work | Responds to bids, applies to jobs or waits for demand | Matches supply and demand; shows pricing and deadlines | Demand volatility; opaque scoring; fee surprises | Demand forecast; scoring transparency; capped fees |
| 7. Execution and verification | Delivers the resource or job; submits proofs | Verifies coverage, job completion or attestation | Proof requirements; false-positive risk; dispute ambiguity | Standard proof formats; clear acceptance criteria; reviewer guidelines |
| 8. Settlement, dispute and records | Receives payout; resolves issues; keeps accounts | Processes payments, handles disputes, issues statements | Delayed or unclear payouts; fees; tax treatment | Payout statements; SLA; appeal path; invoicing and receipt export |

*Table 5.1. Contractor workflow from discovery to settled payout, with friction and design levers. Synthesis of protocol documentation, governance materials and the barrier coding in Section 6.*

Sources: S1, S2, S3, S7, S8, S9. Stage labels are analytical; they are not observed transition rates.


## 5.1 Handoffs and accountability

- Contractor: supplies the resource, follows requirements, keeps records and reports faults.
- Protocol or platform: defines eligibility, verifies claims, settles rewards and operates disputes.
- Node or hardware partner: supplies devices, connectivity and sometimes maintenance.
- Oracle, committee or verifier: adjudicates edge cases; its rules and timeliness shape trust.
- Off-ramp provider: converts rewards to usable money and bears compliance and liquidity risk.


## 5.2 Where friction concentrates

Three clusters dominate. Onboarding spans stages 2 to 4 and combines documentation, capital and configuration. Payout spans stages 7 to 8 and combines verification, settlement and currency conversion. Literacy runs across all stages and is amplified by irreversible errors such as lost keys or misconfigured devices. The practical implication is that a single fix rarely suffices: onboarding wizards reduce early drop-off, payout statements build trust, and CLI-free modes plus documentation reduce support load. Section 6 scores these clusters; Section 9 turns them into actions.


## 5.3 Records, accounting and continuity

Contractors need auditable records for tax, insurance and resale: device identifiers, install dates, proofs, payout statements, fees and disputes. Where the protocol provides only raw transactions, the contractor becomes the bookkeeping department. Exportable statements, standard formats and a clear tax-category guide reduce that burden. Continuity also matters: chain migrations, firmware changes and policy shifts can interrupt service, so operators need notice, migration paths and a documented recovery process; Helium's move to a new chain is a documented example of that disruption [S2].


# 6. Barrier identification: onboarding, transparency and literacy

Barriers are treated as mechanisms with a bearer, an evidence base and a design lever, not as generic complaints. Three are primary for independent contractors: onboarding difficulty, payout opacity and technical literacy. Five are secondary but material: reward volatility, coverage mismatch, weak support and escalation, tax and accounting friction, and governance exclusion. The matrix below codes each barrier on a 1 to 3 severity scale and a 1 to 3 evidence-confidence scale; the scales are defined in Section 6.3 so that the map is auditable.

| Barrier | Mechanism | Who bears it | Evidence | Severity | Confidence | Design lever |
|---|---|---|---|---|---|---|
| Onboarding difficulty | Documentation, device cost, lead times and configuration combine into a high-effort start | New solo operators, small operators | Protocol docs; Helium hotspot counts and deployer numbers; Render job flow | 3 | 3 | Guided setup, compatibility checks, leasing, staged commitments |
| Payout opacity | Unclear formula, fees, timing and currency; conversion and tax complexity | All operators, especially single-device | Messari revenue and multiple data; protocol docs | 3 | 2 | Published formula, payout statements, fiat options, settlement SLA |
| Technical literacy | Networking, security keys, firmware and diagnostics; irreversible errors | Less technical contractors; newcomers | Platform requirements; support and maintenance descriptions | 3 | 2 | CLI-free modes, guided deployment, templates, human support path |
| Reward volatility | Token price and emission schedules change net income | All token-receiving operators | Market and revenue data; emission dependence | 2 | 3 | Stable or fiat settlement; published emission schedules; hedges where legal |
| Coverage mismatch | Rewards tied to coverage or location that does not match demand | Hardware operators in low-demand areas | Helium hotspot and deployer counts; utilization growth | 3 | 2 | Demand-linked rewards; site-selection tools; relocation support |
| Support and escalation gaps | Slow or unclear help; disputes without criteria | Operators with complex or disputed cases | Protocol governance and documentation | 2 | 2 | SLA, published appeal criteria, tiered support |
| Tax and accounting friction | Record-keeping, classification and cross-border reporting | Sole traders and small firms | General labour-platform research; documentation gaps | 2 | 2 | Statements, exports, tax-category guidance, accountant tooling |
| Governance exclusion | Parameter decisions dominated by large holders; small contractors unheard | Small operators | Governance forums and token-holder dynamics | 2 | 3 | Contractor councils, published consultations, veto or appeal rights |

*Table 6.1. Barrier matrix with severity and evidence confidence. Scores are author codings, not survey measurements.*

Sources: S1, S2, S3, S5, S6, S7, S8, S9. Severity 1 = low, 2 = moderate, 3 = high; confidence 1 = single weak source, 2 = one credible source, 3 = multiple independent sources.

![Figure 2. Barrier severity and evidence confidence, author coding of S1-S9. Bubble size indicates relative contractor impact. This is an analytic map, not a measured survey distribution.](figs/fig3_barriers.png)

*Figure 2. Barrier severity and evidence confidence, author coding of S1-S9. Bubble size indicates relative contractor impact. This is an analytic map, not a measured survey distribution.*

Note: the figure numbering here follows the report's figure order; the underlying data are the Table 6.1 codings.


## 6.1 How the barriers interact

Barriers compound. A contractor with limited technical confidence faces onboarding difficulty and may choose the simplest device, which can sit in low-demand coverage and earn little; the resulting low income is read as a reward problem rather than a placement problem. Opaque payouts then reduce trust precisely when income is low, raising the risk of exit. Conversely, a transparent payout statement and a clear appeal path can retain a contractor whose first reward was modest. Design should therefore sequence interventions: reduce start-up effort, then make the first payment legible, then improve placement and long-term support.


## 6.2 Coding scheme for severity and confidence

- Severity: 1 = barrier rarely changes the decision; 2 = barrier raises cost or effort meaningfully; 3 = barrier can stop participation or cause exit.
- Evidence confidence: 1 = one weak or secondary source; 2 = one credible source or indirect evidence; 3 = multiple independent sources or reported quantitative data.
- Scores were assigned by the author after reading the cited sources; they are judgments, not measurements, and should be re-tested with primary data.


# 7. Participant survey: sampling design and analysis plan

This section specifies a survey that could test the report's hypotheses. It is a design document, not a fielding report. No responses were collected and no results are presented. Any participation figure derived from the design is an illustrative estimate with stated assumptions, labelled as such.


## 7.1 Purpose and research questions

1. RQ1: Which onboarding steps are associated with the highest abandonment among independent contractors?
2. RQ2: How do payout transparency and settlement timeliness relate to trust and 90-day retention intent?
3. RQ3: How does technical literacy moderate the effect of onboarding effort on completion?
4. RQ4: What differences exist between hardware-operated, software-only and hybrid participants?
5. RQ5: Which incentives (fee-funded, emission-funded, fiat, reputation) do respondents rank as most credible?


## 7.2 Population, eligibility and sampling frame

Target population: independent contractors, including sole traders and freelancers, who have operated for or considered operating with at least one reward-bearing DePIN network in the past 24 months. Eligibility: 18 or older, active or recently active in the network, able to give informed consent, and resident in a country where the survey is offered. No sampling frame exists for this population, so a multi-frame design is proposed: (a) a professional panel with quota controls; (b) intercepts in community forums and developer chats; (c) association and mailing-list invitations; and (d) snowball referrals for hard-to-reach specialists. Probability sampling is used where the panel supports quotas; non-probability routes are flagged and weighted only where external benchmarks exist.


## 7.3 Sample size, stratification and quotas

For a proportion near 0.5 at 95 percent confidence and plus or minus 5 percentage points, n = z squared times p times (1-p) divided by e squared equals 384. Applying a design effect of 1.5 for clustering by community gives about 577; the target is 600 completes. Stratification uses DePIN category (hardware-operated 50 percent, software-only 30 percent, hybrid 20 percent), tenure (under 12 months 40 percent, 12 to 36 months 35 percent, over 36 months 25 percent) and region (North America 35 percent, Europe 30 percent, other 35 percent), with a minimum of 100 respondents per category cell. Weights post-stratify to the BLS distribution of independent contractors by age, sex and class of worker [S5] and, where relevant, ILO regional benchmarks [S6]. Non-probability components are reported separately and excluded from weighted headline estimates unless weighting is demonstrable.

| Design element | Specification | Rationale or source |
|---|---|---|
| Population | Independent contractors with DePIN exposure in 24 months | Report scope; excludes employees and institutional pools |
| Frame | Multi-frame: panel, community intercepts, associations, snowball | No sampling frame exists; coverage must be disclosed |
| Sample size | 600 completes; 385 basic; 577 with design effect 1.5 | Cochran formula; assumed p = 0.5, e = 0.05, 95 percent confidence [S10] |
| Stratification | Category, tenure, region; minimum 100 per category cell | Enables hardware/software comparison (RQ4) |
| Fieldwork | 6 weeks; pilot 30 plus 12 cognitive interviews | Allows instrument refinement before full launch |
| Instrument | 42 items: 6 demographics, 8 screening, 12 Likert, 6 behaviour, 4 open-ended, 6 classification | Balances constructs and respondent burden |
| Quality control | Attention checks, duplicate detection, straight-lining flags, completion time checks | Reduces low-quality responses |
| Weighting | Post-stratification to BLS and, where relevant, ILO benchmarks | Improves external validity; limits for non-probability frames |
| Analysis | Descriptives, weighted estimates, chi-square, ordinal logistic regression for retention intent | Pre-registered; sensitivity analyses reported |
| Ethics | Informed consent, anonymity, no sensitive personal data, GDPR/CCPA-compliant handling | Standard research practice; no primary data collected here |

*Table 7.1. Proposed survey design parameters. These are specifications, not fielded results.*

Source for the sample-size formula: S10 (Cochran, Sampling Techniques). Benchmarks: S5, S6.


## 7.4 Instrument and piloting

The instrument measures six constructs: onboarding ease (documentation, device cost, setup time), payout clarity (formula visibility, fees, timing, currency), trust (confidence in payment and dispute handling), technical confidence, perceived value for money, and retention intent. Items use five-point Likert scales with a not-applicable option; behaviour items ask about frequency, spend and time; open-ended items ask what would make participation sustainable. Piloting includes 30 completions and 12 cognitive interviews, with a target Cronbach alpha of at least 0.70 for multi-item scales and a two-week test-retest on a small subsample. Item wording is reviewed for jargon, and token or protocol names are avoided in general items to reduce priming.


## 7.5 Fieldwork, data management and ethics

Fieldwork would run for six weeks with weekly monitoring of completion and subgroup quotas. Data would be collected anonymously, with no names, contacts or precise location by default; free text would be screened for identifiers. Storage would be access-controlled, retained only as long as needed, and deleted on schedule. Incentives would be offered as a charitable donation or a prize draw, not per-response payment, to reduce incentive to complete insincerely. The study would be pre-registered with hypotheses, exclusions and analysis plans before launch, and deviations reported.


## 7.6 Analysis plan and reporting

Descriptive results would be reported with weighted and unweighted estimates, confidence intervals and subgroup counts. RQ1 and RQ2 would use cross-tabulations and ordinal logistic regression with retention intent as the outcome; RQ3 would test an interaction between onboarding effort and technical confidence; RQ4 would compare category groups with appropriate controls; RQ5 would use ranked choice or mean ratings with dispersion. Sensitivity analyses would exclude panel-only respondents and adjust for design effect. Reporting would include a flow diagram of starts, completions and exclusions, and a clear statement of non-probability limitations.

> **No fabricated responses**  
> This report contains no survey responses, no respondent quotes and no observed percentages for a DePIN contractor sample. The sampling design is proposed; the illustrative participation model in Section 8 is an author calculation with stated parameters, not evidence of what contractors said or did.


# 8. Illustrative participation model and retention triggers

This section converts the friction model into a transparent, reproducible illustration. It is not a forecast and not a survey result. It starts from the proposed 600-respondent design, allocates completes by DePIN category, applies the stage pass-on rates shown in Figure 3, and then applies category multipliers for setup complexity. Every parameter is stated so a reader can recompute the output.


## 8.1 Model parameters

| Parameter | Value | Basis |
|---|---|---|
| Proposed completes | 600 | Section 7.3 sample size with design effect |
| Allocation: hardware-operated / software-only / hybrid | 300 / 180 / 120 | Quotas in Section 7.3 (50 / 30 / 20 percent) |
| Stage pass-on rates | 0.72, 0.67, 0.71, 0.76, 0.69 | Author assumptions illustrating the funnel in Figure 3 |
| Category multiplier: hardware | 0.85 | Author assumption: more complex setup and payback |
| Category multiplier: software-only | 1.00 | Author assumption: lower setup friction, price competition |
| Category multiplier: hybrid | 0.92 | Author assumption: mixed capabilities |
| 90-day active index, software-only | 18.0 | Model output of the funnel |

*Table 8.1. Illustrative participation model parameters. All values are author assumptions or derived outputs [E], not observations.*

The funnel and its pass-on rates are shown in Figure 3. The model is intended to test whether the direction of the friction argument is plausible, not to estimate population shares.


## 8.2 Model outputs by segment

| Segment | Allocated completes | 90-day active index | Modelled active count | Key assumption |
|---|---|---|---|---|
| Hardware-operated | 300 | 15.3 | 46 | Longer setup; higher capital and maintenance burden |
| Software-only | 180 | 18.0 | 32 | Lower setup friction; competition on job price |
| Hybrid | 120 | 16.6 | 20 | Mixed capabilities; more complex support |
| Total | 600 | 16.4 | 98 | Weighted average of segment outputs |

*Table 8.2. Illustrative 90-day participation by segment. Modelled, not observed [E].*

Arithmetic: index = 18.0 multiplied by the category multiplier; count = allocated completes times index divided by 100. The total index is the allocation-weighted average.

![Figure 3. Illustrative contractor onboarding funnel. Pass-on rates are author assumptions; the chart is a model of friction, not a survey result.](figs/fig2_funnel.png)

*Figure 3. Illustrative contractor onboarding funnel. Pass-on rates are author assumptions; the chart is a model of friction, not a survey result.*

Note: primary fieldwork is outside scope; this figure must not be read as observed drop-off.


## 8.3 Retention triggers

| Trigger | Mechanism | Evidence base | Metric to track |
|---|---|---|---|
| Payout predictability | Known amount, date and form reduce uncertainty and support budgeting | Payout opacity coding (S1, S2, S7, S8) | Payout on-time rate; statement open rate; renewal intent |
| Transparent reward formula | Operators can model net income before committing capital | Expected-value analysis (S1, S9) | Formula page usage; calculator completions; pre-commitment questions |
| Low start-up cost or leasing | Reduces capital at risk and allows trial | Hardware economics and hotspot/deployer data (S2) | Share choosing leasing; time to first reward |
| Portable reputation | Verifiable history reduces customer acquisition cost | Protocol documentation and identity layers (S1, S7) | Profile completion; repeat-client rate |
| Support and escalation | Fast, rule-based help recovers at-risk operators | Support and escalation coding (S2, S9) | First-response time; resolution rate; reopen rate |
| Tax and accounting support | Statements and exports reduce administrative cost | Records and accounting discussion (S5, S6) | Export usage; accountant referrals |
| Flexible workload fit | Suits independent work rhythms and multiple income sources | Platform-work research (S6) | Hours logged; satisfaction with flexibility |

*Table 8.3. Retention triggers, mechanisms and metrics. Synthesis of cited evidence and author analysis.*

Sources: S1, S2, S5, S6, S7, S8, S9. Metrics are proposed, not measured.


# 9. Prioritized action framework for protocol developers

The framework ranks interventions by likely effect on contractor retention and start-up success, weighted by evidence confidence and checked for feasibility. Priority is an author judgment derived from Sections 4 to 8; it is not an observed causal estimate. Each action names the barrier it addresses, the user group it serves, the metric that would show progress, and a horizon.

| Rank | Action | Barrier addressed | Primary users | Impact | Effort | Confidence | Horizon | Success metric |
|---|---|---|---|---|---|---|---|---|
| 1 | Publish a net-income calculator and reward-formula documentation with worked examples | Payout opacity; onboarding difficulty | All operators, especially solo | 5 | 2 | 3 | 0-90 days | Calculator use; pre-commitment confidence; support tickets |
| 2 | Guided onboarding wizard with compatibility checks, staged commitments and CLI-free mode | Onboarding difficulty; technical literacy | New solo operators | 5 | 3 | 3 | 0-90 days | Setup completion; time to first reward; drop-off by step |
| 3 | Payout statements, fee schedules and published settlement SLAs; fiat or stablecoin option where licensed | Payout opacity; settlement friction | All operators | 4 | 3 | 3 | 0-180 days | On-time payment; dispute rate; renewal intent |
| 4 | Leasing or rental options and modular hardware to lower capital at risk | Onboarding difficulty; capital barrier | Single-device and cash-constrained operators | 4 | 4 | 2 | 90-365 days | Share leasing; first-90-day retention |
| 5 | Demand-linked rewards and site-selection tools to reduce coverage mismatch | Coverage mismatch; reward volatility | Hardware operators | 4 | 4 | 2 | 180-365 days | Utilization per site; earnings per device |
| 6 | Portable reputation and verifiable credentials for contractors | Discovery and trust costs | Service providers and studios | 3 | 4 | 2 | 180-365 days | Profile completion; repeat-client rate |
| 7 | Tiered support with published SLAs and appeal criteria for slashing or disputes | Support and escalation gaps | Disputed or complex cases | 3 | 3 | 3 | 0-180 days | First-response time; resolution rate; reopen rate |
| 8 | Tax-category guidance, statement exports and accountant tooling | Tax and accounting friction | Sole traders and small firms | 3 | 4 | 2 | 180-365 days | Export usage; self-reported burden |
| 9 | Contractor council and published consultations on reward parameters | Governance exclusion | Representative operator groups | 2 | 3 | 3 | 180-365 days | Consultation participation; perceived voice |
| 10 | Education hub with case studies, glossaries and regional payment guides | Technical literacy; discovery | New and regional operators | 3 | 2 | 2 | 0-180 days | Tutorial completion; regional support volume |

*Table 9.1. Prioritized action framework. Impact, effort and confidence are author assessments on 1-5 or 1-3 scales; ranks reflect judgment, not measured causal effects.*

Sources: S1, S2, S3, S5, S6, S7, S8, S9. Prioritization rule: higher impact and confidence rank first, subject to feasibility; low-confidence, high-effort items are staged later.


## 9.1 Sequencing and roadmap

- 0-90 days: publish formulas, calculators, payout statements and settlement SLAs; launch the onboarding wizard and CLI-free path. These are low-effort, high-confidence actions that improve trust before capital-intensive changes.
- 90-180 days: add tiered support and appeal criteria, education content and tax exports; begin measurement of stage-specific drop-off.
- 180-365 days: pilot leasing and demand-linked rewards; deploy reputation credentials and governance council; evaluate with cohort data before scaling.


## 9.2 Measurement and guardrails

- Track a small set of contractor metrics: setup completion, time to first reward, 30/90-day retention, payout on-time rate, dispute rate and resolution time, support contacts per 100 operators, and earnings dispersion across operators.
- Guardrail: do not optimize emissions or token price at the expense of fee revenue and utilization; monitor concentration (top operators' share), slashing rates and complaint volume.
- Guardrail: test changes with cohorts and pre-registered success criteria; avoid changing reward parameters during a measurement window without a documented rationale.


## 9.3 What not to do

- Do not treat higher token emissions as a retention strategy without linking rewards to usage.
- Do not add friction in the name of compliance without transparent disclosure and staged checks.
- Do not publish single-average earnings figures that hide distribution and regional differences.
- Do not rely on community sentiment alone to infer abandonment behavior; instrument the workflow.


# 10. Actionable insights for product and growth teams

The analysis suggests that contractor adoption is won or lost on trust and start-up effort, not on narrative. Product teams should reduce the cost of the first successful outcome; growth teams should target operators with a viable use case and instrument the path to it. The tables below translate the findings into testable actions.


## 10.1 Product implications

| Product area | Implication | Priority action | Metric |
|---|---|---|---|
| Onboarding | Setup is a trust event, not just a technical step | Wizard with compatibility checks, staged commitments, CLI-free mode | Setup completion; time to first reward |
| Payout | Transparency includes amount, basis, date, fees and currency | Statements, fee schedules, settlement SLA, payout options | On-time payment; statement open rate; disputes |
| Support | Escalation clarity prevents small issues from becoming exits | Tiered support, published SLAs, appeal criteria | First-response time; resolution rate |
| Documentation | Jargon and token-specific detail exclude newcomers | Plain-language guides, worked examples, regional payment guides | Tutorial completion; support volume |
| Reputation | Portable history lowers acquisition cost for service providers | Verifiable credentials and exportable profiles | Profile completion; repeat-client rate |
| Accounting | Contractors bear bookkeeping costs the protocol can absorb | Statement exports, standard formats, tax-category guidance | Export usage; reported burden |

*Table 10.1. Product implications and metrics. Synthesis of Sections 4 to 9.*

Sources: S1, S2, S5, S6, S7, S8, S9. Metrics are proposed.


## 10.2 Growth implications

- Segment by use case and constraint (capital, technical skill, location, payout need), not by token holdings or enthusiasm.
- Instrument the funnel from discovery to first reward; report stage conversion and drop-off, not only sign-ups.
- Use community and partner channels for credibility, but gate claims with verifiable evidence.
- Pair operator incentives with demand-side guarantees so growth does not depend on emissions.
- Measure retention and earnings dispersion, not just acquisition; a large low-retention cohort can hide a fragile network.


## 10.3 Positioning and messaging

Messaging should state the resource, the requirement, the payout path and the risk. Claims about passive income, guaranteed returns or effortless deployment should be avoided unless they are qualified by device, location, utilization and fees. Concrete comparisons, such as expected annual net income under stated assumptions, are more useful than superlatives. This approach also reduces regulatory and reputational risk when reward structures change.


## 10.4 90-day experiment backlog

| Experiment | Hypothesis | Primary metric | Decision rule |
|---|---|---|---|
| Calculator vs static earnings page | A transparent calculator increases pre-commitment confidence | Calculator completions; setup start rate | Adopt if setup start rate improves without support increase |
| Wizard vs legacy onboarding | Guided steps reduce early drop-off | Step-level completion; time to first reward | Adopt if completion improves and errors do not rise |
| Payout statement vs dashboard-only | Statements improve perceived payout clarity | Clarity score; dispute rate | Adopt if clarity improves and disputes fall |
| Leasing pilot vs purchase-only | Lower capital at risk increases new-operator entry | Share leasing; 90-day retention | Adopt if entry and retention improve at acceptable cost |
| CLI-free mode vs CLI-first | Reduced technical friction widens the applicant pool | Completion by technical confidence band | Adopt if completion rises without quality loss |

*Table 10.2. Proposed 90-day experiment backlog. Hypotheses and decision rules are author proposals.*

No experiment was run. Results would require primary data and ethics review.


# 11. Limitations and conclusion


## 11.1 Limitations

- No primary data: the survey is proposed, so barrier and retention claims rest on secondary sources and author coding.
- Source heterogeneity: definitions, reference periods and coverage differ; BLS data are from July 2023; ILO estimates span 0.3 to 22 percent of the adult population [S5][S6].
- Temporal risk: token prices, reward schedules and network counts change; figures are point-in-time and should be re-checked before use.
- Modelling choices: pass-on rates, category multipliers and severity scores are author judgments and can change conclusions if altered.
- Survivorship and publication bias: active networks and successful case studies are more visible than failed or abandoned participation.
- Geographic and jurisdictional limits: payment rails, tax treatment and regulation vary; findings may not transfer across markets.


## 11.2 Findings

1. The sector's market value is much larger than its fee revenue, so sustainable contractor income depends on utilization, cost-to-serve and settlement, not narrative [S1].
2. Hardware participation is asset- and portfolio-intensive; software-led compute is more demand-linked but price-competitive [S2][S7][S9].
3. Onboarding difficulty, payout opacity and technical literacy are the primary friction clusters, and they interact to amplify exit risk [S1][S2][S7].
4. A well-specified survey can test these claims with 600 completes, quotas, weighting and a pre-registered analysis plan; without fieldwork, only the design and illustrative model can be reported.
5. Priority actions should start with transparent formulas, guided onboarding and payout statements, then scale to leasing, demand-linked rewards and portable reputation.


## 11.3 Conclusion

DePIN offers independent freelancers a genuine route to earn for real resources, but the economics vary sharply by category. Hardware networks reward asset owners who can manage capital and operations; software-led compute markets reward participants who can deliver reliable work at a competitive price. In both cases, the binding constraints for many contractors are start-up effort, understandable payouts and the confidence that a reward will arrive. Protocol developers that publish formulas, guide setup and settle predictably will convert interest into durable participation; those that rely only on emissions will accumulate speculative supply rather than a productive contractor base.


# Appendix


## A. Source list

| Ref | Source | Type | Accessed | Used for |
|---|---|---|---|---|
| S1 | Messari and Escape Velocity, State of DePIN 2025 (59 pages), published 28 January 2026; sector value and revenue figures as summarized by Blockworks Intel | Research report | 2026-12-09 | Sector market cap, revenue, revenue multiples |
| S2 | Blockworks/Messari, State of Helium Q4 2025; Helium 2025 year-in-review data and network snapshot | Research and dashboard data | 2026-12-09 | Hotspot counts, deployers, active users, data growth |
| S3 | Helium, Helium 2025: Year in Review, 19 December 2025 | Company review | 2026-12-09 | Usage, sign-ups, customer savings |
| S4 | Helium, Network Snapshot (live dashboard) | Dashboard | 2026-12-09 | Quarterly active-user trend |
| S5 | U.S. Bureau of Labor Statistics, Contingent and Alternative Employment Arrangements, July 2023 | Official statistics | 2026-12-09 | Independent contractor and contingent shares |
| S6 | International Labour Organization, World Employment and Social Outlook 2021: The role of digital labour platforms in transforming the world of work | International organization report | 2026-12-09 | Platform-worker estimates, income sources, unmet demand |
| S7 | Render Network Foundation, Breakpoint December 2025 metrics as compiled by whatisrender.com | Company metrics | 2026-12-09 | Frames rendered, burns, marketplace growth |
| S8 | MSB Intel, Render Network data desk notes, October 2026 | Third-party data notes | 2026-12-09 | October payments and 2026 burns |
| S9 | Blockworks Intel, Understanding the Render Network | Research report | 2026-12-09 | Burn series 2024-2025, cumulative frames |
| S10 | Cochran, W.G. (1977), Sampling Techniques, 3rd edition, Wiley | Methods text | 2026-12-09 | Sample-size formula |
| S11 | Buterin, V. (2014), On sustainable incentives for proof-of-work mining, Real-World Economics Review 72 | Academic paper | 2026-12-09 | Incentive design and cost of consensus |
| S12 | Nakamoto, S. (2008), Bitcoin: A Peer-to-Peer Electronic Cash System | Technical paper | 2026-12-09 | Verification and incentive basics |
| S13 | Kalleberg, A. (2009), Precarious work, insecure workers, Annual Review of Sociology 35 | Academic paper | 2026-12-09 | Precarious work and segmentation |
| S14 | Helium Governance Forum and Render Foundation governance forums, parameter and proposal discussions | Governance forum | 2026-12-09 | Parameter changes and governance dynamics |

*Table A1. Source list. All sources accessed on 9 December 2026. Where a source is a summary or dashboard, the underlying report is named in the reference.*

No personal data, credentials or proprietary datasets were used.


## B. Data tables and instrument map

| Construct | Example items | Scale | Role |
|---|---|---|---|
| Onboarding ease | Documentation was clear; device cost was predictable; setup took reasonable time | Five-point Likert | Independent variable |
| Payout clarity | I understood the formula; fees were clear; I knew when payment would arrive | Five-point Likert | Mediator |
| Trust | I expected to be paid; disputes would be resolved fairly | Five-point Likert | Outcome predictor |
| Technical confidence | I could configure and troubleshoot without help | Five-point Likert | Moderator |
| Perceived value | Reward was worth time and cost | Five-point Likert | Outcome predictor |
| Retention intent | I expect to continue for 90 days | Five-point likelihood | Dependent variable |
| Behaviour and spend | Hours per week; spend on hardware; share from rewards | Numeric / categorical | Controls |
| Open-ended | What would make participation sustainable? | Text | Exploratory |

*Table B1. Proposed survey construct and item map. No responses were collected.*

Instrument design follows standard practice for multi-item Likert scales; reliability targets are in Section 7.4.

| Figure or model | Data source | Calculation or note | Label |
|---|---|---|---|
| Figure 1 | S2 | 85,553 + 35,595 = 121,148; reported total 121,138; difference 10 | Reported data |
| Figure 2 | Table 6.1 codings | Severity and confidence scores assigned by author | Author coding |
| Figure 3 | Section 7.3 and author assumptions | Index 100; pass-on rates 0.72, 0.67, 0.71, 0.76, 0.69 | Illustrative estimate |
| Table 8.2 | Figure 3 parameters | 18.0 x multiplier; count = n x index / 100; weighted average | Illustrative estimate |

*Table B2. Figure and model data audit. Every derived value is reproducible from the stated inputs.*

No figure uses fabricated survey data.


## C. Glossary

**DePIN** - Decentralized physical infrastructure network: a system that pays participants for real-world resources or verifiable claims.
**Hardware DePIN** - Model in which a participant-owned physical asset supplies a verifiable physical resource.
**Software DePIN** - Model in which the scarce resource is software-defined coordination, attestation or settlement.
**Hotspot** - A physical access point that provides wireless coverage or connectivity.
**Rewardable entity** - An on-chain identity that may encompass multiple access points or devices.
**Emissions** - New tokens issued as rewards, representing a transfer rather than fee revenue.
**Burn** - Permanent removal of tokens from supply, often funded by user payments.
**Slashing** - Penalty applied to a participant for verified misbehavior or failure to meet conditions.
**Proof of coverage** - Verification that a claimed physical location or radio contribution exists.
**Cash-to-serve** - All costs required to deliver and maintain a resource, including capital, power, connectivity and support.
**Design effect** - Ratio of the variance of a complex sample to that of a simple random sample of the same size.
**Illustrative estimate** - An author calculation with stated parameters, not a measurement or survey result.


## D. Verification note

The PDF was generated with reportlab and checked with /usr/bin/python3 and pypdf 7.2.0: page count within the required 9-12 range, extracted text word count recorded, and no parsing exceptions. The Markdown companion was generated from the same content structure and verified to exist. Figures are original charts built from the cited data or author-coded inputs; tables carry source notes. Any reproduction should re-check source figures at the stated access date because network counts and token metrics change.
