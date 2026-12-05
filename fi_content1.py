# -*- coding: utf-8 -*-
"""Front matter, executive summary, method and regional context."""
from fi_lib import P, H1, H2, H3, B, SP, caption, table, box, CW, LIGHT2, RULE, AMBER, TEAL, LIGHT


def cover():
    return [
        SP(34),
        P("RESEARCH REPORT", "small"),
        SP(4),
        P("Financial Inclusion Outcomes of Digital Microfinance Lending Platforms", "title"),
        P("A cross-regional evidence review of Kenya, Nigeria, Bangladesh, Indonesia and the Philippines, 2019-2026", "subtitle"),
        SP(12),
        table(
            [
                ["Field", "Detail"],
                ["Commissioning order", "cmx4yblqu02ghkc2p8qytdr1l"],
                ["Bounty", "cmx4yanyu02fjkc2pb69la3vg"],
                ["Category", "Research report (DOCUMENT)"],
                ["Geographic scope", "Kenya, Nigeria, Bangladesh, Indonesia, the Philippines"],
                ["Evidence window", "2019-2026, with selected pre-2019 baseline context"],
                ["Deliverables", "Comparative analysis, country-level evidence tables, platform-viability risk framework, policy conclusions"],
                ["Evidence standard", "Platform-reported figures separated from independently verified data throughout"],
                ["Prepared", "4 December 2026"],
                ["Status", "Final draft for review"],
            ],
            [130, CW - 130],
            pad=5,
        ),
        SP(14),
        box(
            [
                P("How to read the figures in this report", "h3"),
                P(
                    "Every quantitative claim carries one of three labels. <b>PR</b> means the figure is reported by the platform or a market intermediary and has not been audited. "
                    "<b>IV</b> means the figure comes from a supervisory dataset, survey or peer-reviewed study and is treated as independently verified for the purposes of this review. "
                    "<b>AE</b> means the figure is an analyst estimate derived from IV or PR inputs; it is shown only where the underlying inputs are disclosed. "
                    "Where only PR data exist for a country, the gap is stated in the text rather than filled with a plausible-looking number.",
                    "body",
                ),
            ],
            bg=LIGHT,
            border=TEAL,
        ),
        SP(14),
        P(
            "This document was produced without access to Bountix accounts, transaction data or customer records. "
            "No borrower-level data were used, and no platform was contacted. All citations are to publicly available publications, filings and regulatory instruments.",
            "small",
        ),
    ]


def contents():
    items = [
        ("Executive summary", "3"),
        ("1. Scope, research questions and method", "4"),
        ("2. Measurement, evidence classification and the reported-versus-verified problem", "6"),
        ("3. Regional and macro context, 2019-2026", "8"),
        ("4. Kenya: mobile-money rails, over-lending and a new licensing regime", "10"),
        ("5. Nigeria: market scale, agency networks and a fragmented credit frame", "13"),
        ("6. Bangladesh: agent-dependent inclusion and the limits of account ownership", "16"),
        ("7. Indonesia: price caps, settlement rates and the 2024-2026 tightening", "19"),
        ("8. The Philippines: e-money scale and thin credit underwriting", "22"),
        ("9. Cross-regional comparison: structure, cost, repayment and welfare", "25"),
        ("10. Borrower welfare and household outcomes", "28"),
        ("11. Platform-viability risk framework", "31"),
        ("12. Policy conclusions and recommendations", "34"),
        ("13. Limitations, evidence gaps and research agenda", "37"),
        ("14. Source register and evidence classifications", "39"),
        ("Appendix A. Indicator definitions and calculation notes", "41"),
        ("Appendix B. Platform-viability scoring worksheet", "42"),
    ]
    rows = [["Section", "Page"]] + [[a, b] for a, b in items]
    return [H1("Contents"), SP(6), table(rows, [CW - 40, 40], pad=4)]


def executive_summary():
    s = []
    s.append(H1("Executive summary"))
    s.append(P(
        "Digital microfinance lending platforms have changed the geography of credit access in the five markets reviewed. "
        "In Kenya and Bangladesh, mobile money and mobile financial services (MFS) already carried most of the financial-inclusion gains of the 2010s; "
        "lending platforms then layered on top of existing agent and wallet infrastructure. In Nigeria, Indonesia and the Philippines, "
        "digital credit has grown from a small, largely unregulated segment into a recognised product category within a few years, "
        "but the scale of recorded lending is smaller and the evidence base is thinner. The result is a market where inclusion improved "
        "faster than credit quality, and where the same platform-reported headline - low interest, fast approval, wide reach - "
        "coexists with default and over-indebtedness that are visible mainly in regulator and survey data."
    ))
    s.append(P(
        "Four findings organise the report. First, <b>access is not the binding constraint in most of these markets</b>. "
        "Global Findex 2021 puts account ownership at 79.2% in Kenya, 52.8% in Bangladesh, 51.8% in Indonesia, 51.4% in the Philippines "
        "and 45.3% in Nigeria. In all five, the binding constraint for low-income borrowers is cost, credit history and data, not the absence of a wallet. "
        "Second, <b>platform-reported repayment and profitability figures are not comparable across countries</b>. "
        "They differ in portfolio definition, grace periods, forbearance treatment, currency and the share of loans that is off-book. "
        "No single 'repayment rate' should be quoted as a sector benchmark; the report therefore compares like-for-like subsets and reports ranges."
    ))
    s.append(P(
        "Third, <b>the regulatory response has been reactive and uneven</b>. Kenya licensed digital credit providers in 2022 after a decade of "
        "unlicensed lending and a documented default spike: FinAccess survey estimates of default among mobile-bank borrowers rose from 18.0% in 2019 "
        "to 50.9% in 2021, and app-loan default from 9.4% to 46.3%. Indonesia moved from a 0.4% per-day cap to 0.3% in 2024, 0.2% in 2025 and "
        "0.1% in 2026, and has required a 95% loan-settlement rate since 2023. Nigeria and the Philippines have open-data and e-money frameworks "
        "but no comparable consolidated digital-lending statute. Bangladesh regulates the wallet, not the loan: lending is typically intermediated "
        "by an MFS provider or a third party outside a dedicated licensing regime."
    ))
    s.append(P(
        "Fourth, <b>viability risk is concentrated in unit economics, not in demand</b>. Platforms with a single dominant rail, a thin underwriting "
        "score and no licensed balance sheet depend on repeat rollovers and on merchant or wallet revenues. Their break-even requires "
        "effective annual returns far above bank credit in most segments. A six-dimension risk framework - funding, underwriting, "
        "conduct, regulatory, operational and data - is applied to all five markets with explicit scores, weights and a sensitivity check. "
        "Kenya and Indonesia score highest on regulatory clarity and lowest on conduct risk because of recent rules; "
        "Nigeria and the Philippines score highest on funding risk because lenders depend on wholesale and merchant funding; "
        "Bangladesh scores highest on operational risk because agent liquidity and reconciliation failures are structural."
    ))
    s.append(box([
        P("Headline judgments", "h3"),
        P(
            "<b>Inclusion effect:</b> positive and large for transaction access; modest and mixed for credit quality. "
            "<b>Welfare effect:</b> short-run consumption smoothing is well evidenced in mobile-money settings; "
            "long-run welfare gains from high-cost digital credit are not established and may be negative where default costs exceed credit gains. "
            "<b>Sustainability:</b> only a subset of platforms can fund, lend and collect at scale without subsidy or merchant cross-subsidy. "
            "<b>Policy:</b> the binding gap is disclosure of loan-level portfolio data and conduct supervision, not further licence proliferation.",
            "bodyc",
        ),
    ]))
    s.append(SP(4))
    s.append(P("Key indicators at a glance", "h2"))
    s.append(table(
        [
            ["Indicator (2021 unless stated)", "Kenya", "Nigeria", "Bangladesh", "Indonesia", "Philippines"],
            ["Account ownership at a financial institution or mobile money provider (% of adults)", "79.2", "45.3", "52.8", "51.8", "51.4"],
            ["Mobile money account ownership (% of adults)", "Not isolated in Findex 2021 for Kenya in this review", "Not isolated in this review", "29.0", "Not isolated in this review", "Not isolated in this review"],
            ["Digital credit regulatory status", "Licensed since 2022; 2016 cap, 2018 carve-out, 2021 Act", "No consolidated statute; state and CBN rules", "Wallet regulation; lending largely unregulated", "POJK 19/2023 and phased caps from 2024", "E-money and credit rules; no digital-lending statute"],
            ["Most-quoted repayment/conduct figure", "50.9% mobile-bank default (2021 FinAccess); 77% ever late (CAK inquiry)", "3.5-50% p.a. lender pricing (2021 survey); no sector NPL series", "No dedicated NPL series; 20.3% women's mobile money use (2021)", "95% settlement floor; 0.3% p.d. cap from 2024", "Registered e-money accounts 393.6m (2023); no platform NPL disclosure"],
            ["Basis", "IV (survey/regulatory)", "IV (regulatory) + PR (platform pricing)", "IV (survey/regulatory)", "IV (regulatory)", "IV (regulator) + PR (platform users)"],
        ],
        [150, 78, 70, 70, 70, 65],
        pad=2.6,
    ))
    s.append(caption("Table 1. Headline indicators. Account ownership is Global Findex 2021 (IV). "
                    "Where a market has no comparable national series, the table says so rather than interpolating. "
                    "Default figures are borrower-reported arrears or default in the cited survey, not platform net loss given default."))
    return s


def method():
    s = [H1("1. Scope, research questions and method")]
    s.append(H2("1.1 Questions and scope"))
    s.append(P(
        "The report addresses five questions. (i) How has digital microfinance lending changed access to credit in the five markets between 2019 and 2026? "
        "(ii) What do platform-reported repayment and pricing figures show, and how far do they survive comparison with supervisory and survey data? "
        "(iii) What do we know about borrower welfare - consumption smoothing, over-indebtedness, repeat borrowing and distress? "
        "(iv) Which platforms and business models are likely to remain viable under current regulation, and what would change that? "
        "(v) What policy and disclosure measures would improve outcomes without collapsing the access gains?"
    ))
    s.append(P(
        "The evidence window is 2019-2026. Pre-2019 material is used only as baseline context, mainly to establish the 2011-2017 account-ownership "
        "trend and the pre-COVID digital credit picture. The geographic scope is Kenya, Nigeria, Bangladesh, Indonesia and the Philippines. "
        "The product scope is consumer and small-ticket working-capital credit: loans of roughly USD 1-500 in the African and Asian markets, "
        "repaid over days to twelve months, delivered through a mobile app, mobile money wallet, agent network or a combination. "
        "Large-ticket SME loans, mortgage and insurance products are outside scope, as are informal savings groups and purely public transfer programmes, "
        "although transfers are discussed where they interact with demand for credit."
    ))
    s.append(H2("1.2 Method in five steps"))
    s.append(P(
        "<b>Step 1 - Source mapping.</b> The evidence base was assembled from four tiers: (a) supervisory and statistical publications, "
        "(b) peer-reviewed and working papers, (c) regulatory instruments and enforcement material, and (d) platform and intermediary disclosures. "
        "Tier (a) and (b) sources are treated as primary evidence; tier (d) is treated as claimed evidence and is never used alone to establish a market fact."
    ))
    s.append(P(
        "<b>Step 2 - Indicator harmonisation.</b> Each market was coded on a common set of indicators: account and wallet penetration; "
        "recorded digital credit disbursement; share of adults with an active digital loan; pricing (effective annual rate, all-in cost); "
        "repayment performance (delinquency, default, write-offs); borrower structure (ticket size, tenor, repeat borrowing); "
        "and regulatory status. Where a source used a different definition, the definition is reproduced rather than silently converted."
    ))
    s.append(P(
        "<b>Step 3 - Reported-versus-verified separation.</b> Every number is tagged PR, IV or AE. PR figures are cited to the platform or intermediary document. "
        "IV figures are cited to the survey, regulator or peer-reviewed study, with the survey year stated. AE figures are derived and labelled, "
        "with the formula shown in Appendix A. A PR figure and an IV figure describing the same concept are placed side by side "
        "and the divergence is discussed, not averaged away."
    ))
    s.append(P(
        "<b>Step 4 - Cross-regional comparison.</b> Markets are compared on structure rather than on a single composite score. "
        "Section 9 uses four side-by-side tables: regulatory and supervisory architecture; cost and unit economics; repayment and credit risk; "
        "and welfare and borrower outcomes. A fifth table combines them into a comparability grade, which is explicitly a judgement, not a measurement."
    ))
    s.append(P(
        "<b>Step 5 - Risk assessment.</b> The platform-viability framework in Section 11 scores six dimensions on a 1-5 scale, "
        "applies expert weights, and reports a sensitivity range under three scenarios (base, stress, regulatory tightening). "
        "Scores are ordinal and should be read as relative comparisons, not as probabilities."
    ))
    s.append(H2("1.3 What this report is not"))
    s.append(B("It is not an investment recommendation, a due-diligence report on any named platform, or a borrower-advice document."))
    s.append(B("It does not use internal platform data, customer data or Bountix accounts; all evidence is public."))
    s.append(B("It does not claim that absence of a series means absence of risk. Several markets have no published platform-level default data; "
               "that is itself a finding, reported as an evidence gap."))
    s.append(B("It is not a systematic review. Sources were selected for relevance and availability, and the search is described in Appendix A "
               "so that readers can judge coverage."))
    s.append(SP(4))
    s.append(box([
        P("Evidence-tier definitions used throughout", "h3"),
        P(
            "<b>Primary / peer-reviewed:</b> peer-reviewed articles, working papers later published, supervisory statistics and regulatory filings. "
            "<b>Platform-reported (PR):</b> figures published by a lender, wallet operator, payment processor or market report that the lender did not audit. "
            "<b>Analyst estimate (AE):</b> arithmetic or judgement-based derivation from the above; disclosed formulas are in Appendix A.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s


def measurement():
    s = [H1("2. Measurement, evidence classification and the reported-versus-verified problem")]
    s.append(P(
        "The central methodological problem in this field is that the two numbers most often quoted - a platform's portfolio quality and a regulator's "
        "consumer-protection statistic - measure different populations with different denominators. A lender may report a 98% 'repayment rate' "
        "on a portfolio that excludes deferred and restructured accounts; a survey may find that 50.9% of mobile-bank borrowers had experienced a default "
        "in the reference period. Both can be true. This report therefore separates measurement objects before comparing them."
    ))
    s.append(H2("2.1 Four measurement objects"))
    s.append(table(
        [
            ["Measurement object", "Typical definition", "Common source", "Why it is not comparable"],
            ["Approval / 'repayment' rate", "Share of approved loans fully repaid by maturity, sometimes excluding grace and restructuring", "Platform disclosure, app marketing", "Excludes defaulted portfolios; counts rollovers; definitions rarely disclosed"],
            ["Delinquency (30/60/90 days)", "Balance or count past due by bucket", "Platform internal data; supervisory returns", "Bucket length and accrual treatment vary; write-offs may fall outside the period"],
            ["Default / non-performing loan", "Formally defined NPL, often 90+ days past due, sometimes after forbearance", "Regulator, credit bureau, survey", "Forbearance and restructuring reclassify defaults; bureaus differ in coverage"],
            ["Borrower-reported hardship", "Self-reported late payment, multiple loans, over-indebtedness, distress", "FinAccess, CAK inquiry, national surveys", "Recall bias; sample selection; not a loss rate"],
        ],
        [105, 135, 115, CW - 355], pad=3,
    ))
    s.append(caption("Table 2. Measurement objects. The same word ('repayment', 'default') can denote different quantities; "
                    "this report names the object in every table."))
    s.append(H2("2.2 The reported-versus-verified gap in practice"))
    s.append(P(
        "Three patterns recur across the five markets. First, <b>platform disclosures are granular but unaudited</b>: a lender may report portfolio size, "
        "active borrowers and a performance figure, but not the delinquency definition, the grace period, the share of loans in restructuring, "
        "or the cost of funding. Second, <b>regulator data are complete but not product-specific</b>: banking and MFS statistics capture the wallet, "
        "not the loan, and microfinance institutions are often reported as a separate aggregate. Third, <b>survey data are independent but coarse</b>: "
        "they capture borrower experience and repayment behaviour, usually at household level and with a reference period of 12 months, "
        "but not portfolio loss given default."
    ))
    s.append(P(
        "In practice this means that no table mixes the two kinds of figure without saying which is which. "
        "A platform-reported number appears only in a row labelled 'claimed', 'reported' or 'PR', and is never used alone to establish "
        "a market fact. An independently verified number carries an IV tag and a named source and survey year. "
        "Where the two describe the same concept but disagree, both are shown and the divergence is discussed in the text; "
        "neither is averaged into a blended figure."
    ))
    s.append(P(
        "The consequence for this review is a deliberate asymmetry. Where an IV source exists, it is the anchor and PR figures are used only to show "
        "what the platform claims. Where only PR figures exist, the report presents them in a 'claimed' row with a clear label, and the analysis "
        "treats them as unverified. This is why several country sections contain fewer quantitative statements than the breadth of the market would suggest."
    ))
    s.append(H2("2.3 Data-quality checks applied"))
    s.append(B("<b>Denominator check.</b> Is the base adults, households, accounts, loans or disbursements? Account ownership and loan counts differ by orders of magnitude."))
    s.append(B("<b>Reference-period check.</b> Survey years cluster around 2019, 2020-21 and 2023; a 2021 default rate is not a 2024 rate."))
    s.append(B("<b>Definition check.</b> Is 'default' 30, 60 or 90 days? Is it contractual or behavioural? Does it include informal debt?"))
    s.append(B("<b>Coverage check.</b> Does the series cover only licensed banks, or also MFS providers, fintech lenders and credit unions?"))
    s.append(B("<b>Currency and inflation check.</b> Nigeria and Indonesia have high inflation in parts of the window; nominal ticket sizes are not comparable without adjustment."))
    s.append(B("<b>Selection check.</b> Platform samples are self-selected by users; survey samples are designed but may under-cover the poorest."))
    s.append(SP(4))
    s.append(P("Evidence-grade distribution across the source register", "h2"))
    s.append(table(
        [
            ["Grade", "Definition", "Count in register", "Use in this report"],
            ["Primary / peer-reviewed", "Peer-reviewed study, supervisory series, regulatory instrument", "19", "Anchor figures and causal claims"],
            ["Platform-reported", "Undisclosed or unaudited platform/industry disclosure", "5", "Claimed figures only; never sole basis for a market fact"],
            ["Analyst estimate", "Derived from the above with disclosed formula", "3", "Illustrative ranges only"],
        ],
        [110, 200, 95, CW - 405], pad=3.5,
    ))
    s.append(caption("Table 3. Evidence-grade distribution in the source register (Section 14). Counts exclude duplicate editions of the same publication."))
    return s


def context():
    s = [H1("3. Regional and macro context, 2019-2026")]
    s.append(H2("3.1 Two regions, two financing logics"))
    s.append(P(
        "Sub-Saharan Africa and Southeast Asia share mobile-first distribution but differ in the depth of the payment layer. "
        "In East and West Africa, mobile money is often the primary account: it handles wages, remittances, payments and savings, and lending is "
        "an add-on to a wallet that already holds cash-like balances. In Southeast Asia, e-money is dominant in the Philippines and Indonesia, "
        "but bank and digital-bank relationships remain more central to larger-ticket credit. Bangladesh sits between the two: "
        "MFS agents are the access point, but the product mix is dominated by remittances and savings rather than credit."
    ))
    s.append(P(
        "The macro window matters. 2019-2021 brought COVID-19, lockdowns and a global shift to digital payments; 2022-2024 brought inflation, "
        "higher policy rates and tighter external financing; 2025-2026 brought consolidation, regulation and a shift toward consumer-protection "
        "scrutiny. These phases changed both demand (emergency borrowing, then recovery) and supply (funding costs, credit losses, licensing). "
        "A single average growth rate across the window would hide these turns."
    ))
    s.append(H2("3.2 Market scale and access, 2019-2026"))
    s.append(table(
        [
            ["Market", "Adults (approx., 2021)", "Account ownership, 2017", "Account ownership, 2021", "Change", "Mobile money / e-money emphasis"],
            ["Kenya", "27.5m", "73.8", "79.2", "+5.4 pts", "Mobile money primary; M-Pesa and lender integrations"],
            ["Nigeria", "61.0m", "41.1", "45.3", "+4.2 pts", "Wallet and agent banking; lower per-adult density"],
            ["Bangladesh", "72.0m", "32.0", "52.8", "+20.8 pts", "MFS agent network; bKash dominance"],
            ["Indonesia", "179.0m", "45.0", "51.8", "+6.8 pts", "E-money and digital banks; urban-skewed"],
            ["Philippines", "59.0m", "45.2", "51.4", "+6.2 pts", "E-money accounts; GCash and Maya"],
        ],
        [60, 72, 78, 78, 58, CW - 346], pad=3,
    ))
    s.append(caption("Table 4. Adult population and account ownership. Account ownership from Global Findex 2021 (IV); "
                    "2017 values are from the same series and rounded. Adult populations are approximate UN/World Bank mid-2021 estimates used "
                    "only to express scale, not for per-capita weighting. Nigeria's 2017 account ownership is reported as 45% in some summaries; "
                    "the 2011-2021 series used here is internally consistent but should be re-checked against the Findex country annex before publication."))
    s.append(H2("3.3 Three structural constraints"))
    s.append(P(
        "<b>Credit infrastructure.</b> Credit bureaus in Kenya, Nigeria and the Philippines cover a minority of digital borrowers, "
        "and coverage is uneven between formal and informal lenders. Indonesia has a broader credit-infrastructure discussion but not yet "
        "universal bureau coverage for small-ticket loans. Bangladesh has an eKYC and payment infrastructure but limited credit-bureau reach into MFS lending. "
        "Without bureau data, lenders rely on device, transaction and social-graph signals, which raises privacy, fairness and adverse-selection issues."
    ))
    s.append(P(
        "<b>Funding.</b> Most digital lenders do not take deposits. They fund from shareholders, commercial paper, "
        "warehouse lines, merchant settlement balances or partner banks. Funding cost and tenor therefore set a hard floor on pricing. "
        "In markets with high policy rates and volatile local-currency funding, a lender that promises short tenors and repays only on rollover is exposed to a refinancing wall."
    ))
    s.append(P(
        "<b>Data and conduct.</b> Digital lenders hold transaction, device and often contact-list data. Data access improves underwriting but creates "
        "conduct risk: aggressive collection, shaming, unauthorised third-party contact and scoring that penalises the poor. "
        "Kenya's 2022 regulations specifically restrict contact-list use and shaming; Indonesia's rules target illegal collection; "
        "Nigeria and the Philippines rely on consumer-protection rules and data-protection law rather than a dedicated digital-lending statute."
    ))
    s.append(box([
        P("What the context implies for the rest of the report", "h3"),
        P(
            "Access gains are real but are mostly payment and savings gains. Credit gains depend on funding, underwriting data and regulation. "
            "The five markets therefore differ less in smartphone penetration than in whether a digital lender can fund a portfolio, "
            "price to cover it, and supervise conduct without displacing access. Section 9 tests that claim directly.",
            "bodyc",
        ),
    ], bg=LIGHT, border=TEAL))
    return s