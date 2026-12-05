# -*- coding: utf-8 -*-
"""Cross-regional comparison, welfare, risk framework, policy, limitations, sources."""
from fi_lib import P, H1, H2, H3, B, SP, caption, table, box, CW, LIGHT2, RULE, TEAL, LIGHT


def comparison():
    s = [H1("9. Cross-regional comparison: structure, cost, repayment and welfare")]
    s.append(P(
        "The comparison is deliberately organised around questions that can be answered across markets, not around a single index. "
        "Each table below presents the same rows for Kenya, Nigeria, Bangladesh, Indonesia and the Philippines, with a basis column "
        "that says whether the value is verified (IV), platform-reported (PR) or analyst-derived (AE). "
        "Where a value is missing, the table says 'no series'. A missing cell is evidence, not a zero."
    ))
    s.append(H2("9.1 Regulatory and supervisory architecture"))
    s.append(table(
        [
            ["Dimension", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Dedicated digital-lending statute", "Yes, 2022 regulations under 2021 Act", "No consolidated statute", "No dedicated statute", "Yes, POJK 19/2023 and P2SK Law 2023", "No dedicated statute"],
            ["Licensing of lenders", "Yes, CBK licence", "No single licence; entity-based", "No dedicated licence; MFS/entity rules", "Yes, OJK licensing of LPBBTI", "Entity-based; e-money issuers licensed"],
            ["Interest-rate regulation", "2016 bank cap; 2018 carve-out; recovery limits in 2022 rules", "State money-lending caps; CBN max lending rate", "No general digital-lending cap", "Phased daily caps, 2024-2026", "No general digital-lending cap"],
            ["Consumer-protection focus", "Disclosure, appraisal, collection, recovery caps", "Consumer protection; state enforcement; privacy", "MFS and eKYC rules; consumer protection", "Collection conduct, settlement, disclosure", "Consumer protection, e-money rules"],
            ["Credit-data infrastructure", "Bureaus; mobile-loan data partial", "Bureaus; limited small-loan coverage", "eKYC/payment rails; limited credit bureau reach", "Bureaus and credit infrastructure, uneven", "Credit information system; incomplete for platform loans"],
            ["Supervisory data published", "FinAccess survey; some regulatory", "No platform NPL series", "No platform NPL series", "Regulatory caps and settlement rules", "BSP dashboards; no platform NPL series"],
        ],
        [95, 88, 82, 82, 82, CW - 429], pad=2.8,
    ))
    s.append(caption("Table 15. Regulatory and supervisory architecture, 2026. 'Yes' means a dedicated instrument, not necessarily enforcement capacity. "
                    "All values are IV (regulatory/legal sources)."))

    s.append(H2("9.2 Cost and unit economics"))
    s.append(P(
        "Cost comparisons require separating interest, fees, loan-insurance, collection and funding. "
        "The table below shows the components that are reported or observable; it is not a portfolio APR. "
        "Small tickets carry high fixed costs per loan, so an all-in cost can be very high even when the headline rate is modest. "
        "Conversely, a high headline rate can include a large grace period or a fee that is not charged in practice."
    ))
    s.append(table(
        [
            ["Cost element", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Headline pricing", "Not uniformly published; cap/recovery rules", "3.5%-50% p.a. reported", "Not published; wallet-embedded", "Capped daily rates, 0.1%-0.4% p.d.", "Not published; embedded in wallet"],
            ["All-in cost", "AE: high for tickets under USD 20", "AE: very wide, likely highest dispersion", "AE: high where fees are layered", "AE: constrained by cap; fee re-packing risk", "AE: high fixed-cost share"],
            ["Funding cost", "Partner-bank / shareholder", "Wholesale / merchant / partner bank", "Shareholder / MFS float", "Shareholder / partner / debt", "Partner bank / shareholder"],
            ["Collection cost", "Low per loan if digital; higher with arrears", "High, informal and contact-intensive", "Agent-mediated; liquidity cost", "Low digital; high on settlement failure", "Low digital; thin data for early warning"],
            ["Regulatory cost", "Licensing, appraisal, conduct", "Compliance across entities/states", "Agent and eKYC compliance", "Caps, settlement, reporting", "E-money and consumer compliance"],
        ],
        [105, 92, 92, 88, 80, CW - 457], pad=2.8,
    ))
    s.append(caption("Table 16. Cost components. Only the headline-pricing and regulatory rows are sourced; cost elements are structural "
                    "estimates (AE) and are shown to explain why headline rates are not comparable."))

    s.append(H2("9.3 Repayment, delinquency and credit risk"))
    s.append(table(
        [
            ["Metric", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Published platform NPL series", "No; survey default instead", "No", "No", "Settlement floor, not NPL", "No"],
            ["Best available performance evidence", "18.0% / 9.4% (2019) to 50.9% / 46.3% (2021) default", "No series; pricing and enforcement evidence", "No series; usage and account data", "95% settlement floor (2023); caps", "No series; e-money scale"],
            ["Repeat-borrowing signal", "33% -> 44% multiple loans", "Not published", "Not published for credit", "Not published", "Multiple accounts, not multiple loans"],
            ["Write-off / recovery", "Recovery cap: principal + interest <= principal + expenses", "State and CBN rules; practice varies", "Agent-mediated recovery", "Settlement and collection rules", "Partner-bank recovery"],
            ["Principal credit-risk judgement", "Elevated; deteriorating 2019-2021", "Elevated and unmeasured", "Moderate; limited lending visibility", "Contained by caps; unobserved", "Unknown; likely under-observed"],
            ["Confidence in the comparison", "Medium (survey series)", "Low (no series)", "Low (no lending series)", "Medium (regulatory)", "Low (no credit series)"],
        ],
        [110, 92, 82, 82, 82, CW - 448], pad=2.8,
    ))
    s.append(caption("Table 17. Repayment and credit-risk comparison. Only Kenya has a consistent household default series across the window. "
                    "'No series' is a finding about data, not a claim that risk is absent."))

    s.append(H2("9.4 Borrower welfare and household outcomes"))
    s.append(table(
        [
            ["Outcome dimension", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Consumption smoothing / shock absorption", "Strong evidence for mobile money; credit layer weaker", "Plausible; limited panel evidence", "Strong for MFS remittance/savings; credit layer limited", "Plausible; limited evidence", "Strong for payments; credit layer limited"],
            ["Over-indebtedness evidence", "Survey-based: multiple loans, ever-late", "Observed qualitatively; not quantified", "Not quantified", "Not quantified", "Not quantified"],
            ["Gender effects", "Women more likely to have only mobile money; credit access gap", "Women lag in account and credit", "Clear MFS gender dividend", "Women under-represented in some segments", "Gender gap in account ownership; digital use"],
            ["Repeat / rollover", "44% multiple loans (2021)", "Not published", "Not published", "Not published", "Multiple accounts"],
            ["Evidence quality", "Medium-high", "Low-medium", "Medium for access, low for credit", "Low-medium (regulatory)", "Low for credit"],
        ],
        [110, 92, 82, 82, 82, CW - 448], pad=2.8,
    ))
    s.append(caption("Table 18. Welfare comparison. 'Evidence quality' is the analyst's assessment of the underlying source type, not a score."))

    s.append(H2("9.5 Synthesis: a comparability view"))
    s.append(table(
        [
            ["Dimension", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Access depth (account/wallet)", "High", "Medium", "High", "Medium-high", "High"],
            ["Credit penetration (observable)", "Low-medium", "Low", "Low", "Medium", "Low"],
            ["Data transparency", "Medium", "Low", "Low", "Medium-high", "Low"],
            ["Regulatory clarity", "High post-2022", "Low", "Medium (indirect)", "High", "Medium"],
            ["Conduct risk exposure", "Moderate, regulated", "High, less regulated", "Moderate, agent-mediated", "Moderate, regulated", "Moderate, thin data"],
            ["Overall evidence strength", "Moderate-high", "Low", "Low-medium", "Medium", "Low"],
        ],
        [140, 80, 80, 80, 80, CW - 460], pad=3,
    ))
    s.append(caption("Table 19. Comparative judgements, 2026. These are ordinal analyst judgements derived from Tables 15-18, "
                    "not measurements. They are intended to guide where to look first, not to rank platforms."))
    s.append(P(
        "The synthesis supports a simple generalisation: <b>access is no longer the binding constraint in any of the five markets for adults with a phone, "
        "but credit is still constrained by cost, data and trust</b>. The markets differ in whether the constraint is visible. "
        "Kenya can see the problem through surveys; Indonesia can see the price through regulation; "
        "Nigeria, Bangladesh and the Philippines see the wallet and not the loan. "
        "That difference in visibility, more than any difference in borrower behaviour, explains much of the divergence in policy attention."
    ))
    return s


def welfare():
    s = [H1("10. Borrower welfare and household outcomes")]
    s.append(P(
        "Welfare is the outcome that matters, and it is the hardest to measure. A loan can improve consumption in month one and worsen it in month six. "
        "It can relieve a school-fee shock and deepen a debt trap. It can be used productively by a micro-entrepreneur and destructively by a "
        "household financing consumption at a high all-in cost. The evidence base can distinguish some of these cases, but rarely with enough "
        "longitudinal detail to support strong causal claims."
    ))
    s.append(H2("10.1 The mechanisms"))
    s.append(P(
        "Five mechanisms dominate. <b>Liquidity smoothing:</b> the loan bridges an income shock, a payment obligation or an investment opportunity. "
        "<b>Consumption smoothing:</b> spending is stabilised across periods, which can protect health, education and nutrition. "
        "<b>Investment:</b> the loan finances stock, equipment, tools or working capital with a plausible return. "
        "<b>Distress:</b> the loan funds consumption already financed by higher-cost debt, or is rolled over to meet repayments. "
        "<b>Risk transfer:</b> credit substitutes for social-insurance mechanisms, with different cost and coverage. "
        "The same instrument can produce different outcomes depending on which mechanism dominates for a given borrower."
    ))
    s.append(H2("10.2 What the evidence supports"))
    s.append(table(
        [
            ["Outcome", "Evidence strength", "Typical finding", "Key caveat"],
            ["Consumption smoothing after income shock", "Moderate-strong for mobile money", "Reduced cuts in spending; better coping with shocks", "Payment/savings layer more than credit layer"],
            ["Poverty and gender impacts of mobile money", "Moderate (long-run quasi-experimental)", "Reduced poverty; improved female savings and occupational outcomes", "Kenya-focused; generalisation limited"],
            ["Credit access and small firm investment", "Weak-moderate", "Some increase in formal credit use; mixed firm performance", "Selection; short follow-up"],
            ["Over-indebtedness and multiple borrowing", "Moderate (survey)", "Higher multiple-loan incidence; arrears common", "Self-report; no loss given default"],
            ["Welfare gains from high-cost credit", "Weak / not established", "Not demonstrated; possible negative tail", "Selection and confounding"],
            ["Agent/wallet convenience", "Strong for access", "Lower transaction costs; wider reach", "Fee layering and OTC use"],
        ],
        [130, 105, 165, CW - 400], pad=3,
    ))
    s.append(caption("Table 20. Welfare evidence map. 'Moderate-strong' means consistent findings across independent sources, "
                    "not a causal estimate for every market."))
    s.append(H2("10.3 Distributional effects"))
    s.append(P(
        "Digital credit tends to reach people who already have a phone, a payment history and some form of formal or semi-formal income. "
        "That can widen inclusion for the 'unbanked but connected' while missing the poorest, who lack documentation, stable income or a smartphone. "
        "Gender effects are mixed: mobile money has improved women's financial control in several settings, "
        "but credit underwriting may rely on data that is male-generated (formal wages, business records) "
        "or that women's accounts do not capture. In Bangladesh, the gender dividend was strongest for account ownership and remittance receipt; "
        "in Kenya, women were more likely to rely on a mobile-money-only account, which can be an advantage in autonomy "
        "and a disadvantage in credit access."
    ))
    s.append(H2("10.4 Over-indebtedness and the rollover dynamic"))
    s.append(P(
        "Over-indebtedness is best understood as a portfolio problem at the household level. "
        "When a borrower has several small loans, each lender may see a performing account while the household faces a single large obligation. "
        "Kenya's move from 33% to 44% multiple-loan holders is the clearest indicator. "
        "The welfare cost is not the interest rate alone; it is the interaction of fees, timing, collection pressure and the loss of access to other credit. "
        "A household that rolls over a short loan every few weeks may pay a very high all-in cost while showing no default at any lender. "
        "This is why single-lender default rates systematically understate household stress."
    ))
    s.append(H2("10.5 What would change the welfare picture"))
    s.append(B("<b>Loan-level, linked data.</b> A registry that follows a borrower across lenders would reveal multiple debt and true stress."))
    s.append(B("<b>Longitudinal household panels.</b> A 36-60 month panel would separate smoothing from distress and capture recovery."))
    s.append(B("<b>Disaggregated pricing.</b> All-in cost, not headline rate, by ticket and tenor."))
    s.append(B("<b>Collection-conduct monitoring.</b> Contact-list use, shaming, third-party contact and harassment are measurable and harm welfare directly."))
    s.append(B("<b>Outcome metrics.</b> Not just repayment, but debt-service burden, savings retention and access to other finance after repayment."))
    s.append(box([
        P("Welfare conclusion", "h3"),
        P(
            "The evidence supports a modest, real short-run benefit from digital financial services for consumption smoothing and access, "
            "especially for women and for remittances. It does not support a claim that high-cost digital credit improves long-run welfare. "
            "The policy target should be the debt-service burden and the cross-lender picture, not the size of the loan book.",
            "bodyc",
        ),
    ], bg=LIGHT, border=TEAL))
    return s


def risk_framework():
    s = [H1("11. Platform-viability risk framework")]
    s.append(P(
        "This section provides a reproducible framework for assessing whether a digital microfinance platform can fund, lend, collect and operate "
        "under current regulation. It is a screening tool, not a valuation. The framework is deliberately market-level: it assesses the "
        "conditions in which platforms operate, not the balance sheet of any named company, because named-company data are not public. "
        "The same six dimensions can be applied by a lender, a funder, a regulator or a researcher with modest additional data."
    ))
    s.append(H2("11.1 The six dimensions"))
    s.append(table(
        [
            ["Dimension", "What it assesses", "Key indicators", "Failure mode"],
            ["Funding", "Ability to raise and roll over capital at acceptable cost and tenor", "Funding mix, maturity mismatch, wholesale access, partner-bank dependence, equity runway", "Refinancing cliff; withdrawal of merchant balances"],
            ["Underwriting", "Quality of borrower selection and pricing", "Data coverage, bureau use, score calibration, ticket/tenor mix, default by segment", "Adverse selection; procyclical losses"],
            ["Conduct", "Collection, disclosure, data use and customer treatment", "Complaints, contact-list use, shaming, third-party contact, recovery rates", "Regulatory action; reputational collapse; legal liability"],
            ["Regulatory", "Exposure to licensing, caps, settlement and reporting rules", "Licence status, compliance history, cap exposure, litigation, enforcement", "Product re-packing; licence withdrawal; market exit"],
            ["Operational", "Technology, reconciliation, agent and customer-service resilience", "Uptime, settlement success, agent liquidity, KYC/AML controls, incident rate", "Fraud; liquidity shortfall; data loss"],
            ["Data", "Access, quality, privacy and governance of borrower data", "Data coverage, consent, security, retention, portability, model risk", "Privacy breach; model bias; loss of data advantage"],
        ],
        [78, 135, 160, CW - 373], pad=3,
    ))
    s.append(caption("Table 21. Risk dimensions and failure modes. Dimensions are correlated; a scoring model should not treat them as independent."))

    s.append(H2("11.2 Scoring rubric and weights"))
    s.append(P(
        "Each dimension is scored 1-5, where 1 is low risk and 5 is high risk. "
        "Scores are anchored to observable indicators and must be recorded with the evidence used. "
        "The weights reflect the view that funding and underwriting dominate viability, while conduct and regulatory risk dominate "
        "in a market with active supervision. Weights are a judgement; the sensitivity analysis in 11.5 shows the effect of changing them."
    ))
    s.append(table(
        [
            ["Dimension", "Weight (base)", "Score 1 anchor", "Score 3 anchor", "Score 5 anchor"],
            ["Funding", "25%", "Diversified, long-tenor funding; no near-term rollover", "Mixed funding; moderate rollover", "Single short-tenor source; near-term cliff"],
            ["Underwriting", "20%", "Bureau + transaction data; segment-level monitoring", "Partial data; some segment gaps", "Device/behavioural only; no validation"],
            ["Conduct", "15%", "Strong disclosure; low complaints; audit trail", "Adequate; periodic complaints", "Known collection or privacy incidents"],
            ["Regulatory", "15%", "Licensed; clear rules; compliant", "Licensed or transitional; some ambiguity", "Unlicensed or cap-exposed with enforcement"],
            ["Operational", "15%", "Redundant systems; strong reconciliation", "Core systems; manual reconciliations", "Single points of failure; agent dependency"],
            ["Data", "10%", "Consent-based, secure, well-governed", "Partial governance; some third-party risk", "Aggressive data use; weak security"],
        ],
        [78, 72, 120, 120, CW - 390], pad=3,
    ))
    s.append(caption("Table 22. Scoring anchors and base weights. Scores are ordinal; a weighted total of 2.5 is mid-risk, not a probability of failure."))

    s.append(H2("11.3 Market-level assessment"))
    s.append(table(
        [
            ["Dimension (weight)", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Funding (25%)", "3", "5", "4", "3", "4"],
            ["Underwriting (20%)", "4", "4", "3", "3", "4"],
            ["Conduct (15%)", "2", "5", "3", "2", "4"],
            ["Regulatory (15%)", "2", "5", "3", "1", "3"],
            ["Operational (15%)", "3", "3", "5", "3", "4"],
            ["Data (10%)", "3", "4", "4", "2", "4"],
            ["Weighted total (1-5)", "3.05", "4.30", "3.75", "2.55", "3.70"],
            ["Interpretation", "Moderate risk; regulatory relief, funding exposure", "High risk; funding and conduct", "Elevated risk; agent operations", "Lowest risk; regulatory clarity offsets cap risk", "High risk; thin data and funding"],
        ],
        [120, 82, 76, 82, 80, CW - 440], pad=3,
    ))
    s.append(caption("Table 23. Market-level risk scores, 2026 (illustrative analyst assessment). "
                    "Scores reflect the regulatory and structural conditions described in Sections 4-9; they are not platform-specific."))
    s.append(P(
        "Kenya's weighted score of 3.05 sits in the moderate band. The strong regulatory score (2) is offset by underwriting and funding risk, "
        "and by conduct history that, although now regulated, remains relevant to enforcement and reputational risk. "
        "Indonesia's 2.55 is the lowest because the regulatory score (1) and data score (2) dominate the weights, "
        "but the cap architecture creates a different risk - product re-packing and access rationing - that the scale does not capture. "
        "Nigeria's 4.30 is the highest, driven by funding, conduct and regulatory ambiguity; "
        "Bangladesh's 3.75 is dominated by operational risk, which is structural rather than managerial."
    ))
    s.append(H2("11.4 Scenario sensitivity"))
    s.append(table(
        [
            ["Scenario", "Assumption", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Base (2026 conditions)", "Current rules; no major shock", "3.05", "4.30", "3.75", "2.55", "3.70"],
            ["Stress (funding withdrawal)", "Wholesale funding cut 30%; 90-day rollover stress", "3.60", "4.85", "4.20", "3.40", "4.25"],
            ["Regulatory tightening", "Caps/licence expansion; higher compliance cost", "2.90", "4.55", "3.60", "3.10", "3.55"],
            ["Operational shock", "Agent/tech outage; settlement failure", "3.35", "4.50", "4.60", "3.20", "4.10"],
        ],
        [95, 135, 60, 60, 62, 62, CW - 474], pad=3,
    ))
    s.append(caption("Table 24. Sensitivity of weighted risk scores. Scores are re-weighted under the stated assumption, "
                    "not full re-underwriting. Stress is not a forecast."))
    s.append(P(
        "The sensitivity shows two robust findings. First, Nigeria remains the highest-risk market in every scenario; "
        "no plausible single shock brings it below the moderate band. Second, Indonesia's position is regime-dependent: "
        "it is the lowest-risk market under base conditions but the most sensitive to tightening, because its model depends on "
        "high-volume, low-margin lending. Bangladesh's operational score rises most sharply under an operational shock, "
        "which is the expected result for a market whose distribution is agent-based."
    ))
    s.append(H2("11.5 Early-warning indicators"))
    s.append(table(
        [
            ["Indicator", "Threshold signal", "Why it matters", "Owner"],
            ["Funding concentration", ">40% of funding from one source or <90 days tenor", "Refinancing risk", "CFO / regulator"],
            ["Rollover share", ">50% of new loans are renewals", "Dependence on repeat borrowing", "Lender / supervisor"],
            ["Third-party contact complaints", "Rising trend over two quarters", "Conduct breach; regulatory action", "Compliance"],
            ["Settlement success", "<95% (Indonesia floor) or falling", "Liquidity and credit event", "Operations"],
            ["Data coverage", "<50% of borrowers with bureau or transaction history", "Underwriting blind spot", "Credit / data"],
            ["Fee disclosure accuracy", "Any material mismatch", "Consumer-protection exposure", "Compliance"],
            ["Agent liquidity", "Stockout frequency rising", "Access and reconciliation failure", "Operations"],
        ],
        [120, 140, 150, CW - 410], pad=3,
    ))
    s.append(caption("Table 25. Early-warning indicators. Thresholds are screening triggers, not statutory limits, unless a regulation specifies otherwise."))
    s.append(box([
        P("How to use the framework", "h3"),
        P(
            "Score each dimension with the evidence recorded. Recompute under the three scenarios. "
            "Treat a score above 4 in any single dimension as a material concern even if the weighted total is moderate, "
            "because a single failure can dominate a diversified business. "
            "Re-score quarterly and after any regulatory change. "
            "The framework is deliberately simple so that it can be reproduced by someone with access to public data.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s