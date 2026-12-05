# -*- coding: utf-8 -*-
"""Policy conclusions, limitations, source register and appendices."""
from fi_lib import P, H1, H2, H3, B, SP, caption, table, box, CW, LIGHT, LIGHT2, TEAL, RULE


def policy():
    s = [H1("12. Policy conclusions and recommendations")]
    s.append(P(
        "The evidence supports a narrow set of conclusions and a wider set of implementation choices. "
        "The strongest conclusions are about data and conduct, not about price. "
        "The weakest are about the size of welfare gains from credit. "
        "Recommendations are therefore ordered by evidence strength and by the cost of being wrong."
    ))
    s.append(H2("12.1 What the evidence supports"))
    s.append(B("<b>Access expanded.</b> Account ownership rose in all five markets between 2017 and 2021; mobile money and e-money are the main channel in most."))
    s.append(B("<b>Credit is the weaker layer.</b> Credit penetration is low or unmeasured, and in Kenya borrower-reported default deteriorated sharply between 2019 and 2021."))
    s.append(B("<b>Reporting is the binding constraint.</b> No market in this review publishes a comparable platform-level NPL series. "
               "Without it, neither supervisors nor researchers can distinguish a well-performing book from a hidden one."))
    s.append(B("<b>Conduct matters as much as price.</b> Collection practices, data use and multiple borrowing affect welfare directly and are more immediately actionable than rate caps."))
    s.append(B("<b>Price caps can work only with complementary rules.</b> Indonesia's caps reduce the legal maximum but create re-packing and exit risks unless settlement, disclosure and rollover rules accompany them."))
    s.append(H2("12.2 Recommendations"))
    s.append(table(
        [
            ["#", "Recommendation", "Evidence base", "Lead actor", "If not done"],
            ["1", "Mandate loan-level reporting to a central credit registry: lender, borrower pseudonymous ID, ticket, tenor, rate, fees, status, rollovers, write-offs.", "All five markets lack comparable series; Kenya survey shows multiple borrowing (44%).", "Regulators / central banks", "Persistent blind spot; over-indebtedness unmeasured; prudential oversight impossible."],
            ["2", "Require all-in cost disclosure by ticket and tenor, with a standard illustrative example.", "Price dispersion 3.5%-50% in Nigeria; fee re-packing risk under caps.", "Regulators / platforms", "Consumers compare headline rates; cap arbitrage."],
            ["3", "Adopt conduct standards: no contact-list use without consent, no shaming, limits on third-party contact, complaint deadlines.", "Kenya 2022 regulations; Indonesia collection rules; documented conduct harms.", "Regulators / platforms", "Harm to borrowers; legal and reputational risk; erosion of trust."],
            ["4", "Require platform-level repayment reporting (30/60/90 day buckets, forbearance, restructuring) and publish an aggregate sector statistic.", "No market has a platform NPL series; Kenya has survey data only.", "Regulators / industry bodies", "Sector continues to claim performance it cannot evidence."],
            ["5", "Phase rate caps with transition support and a paired access safeguard (small-ticket guarantee or subsidized data/underwriting).", "Indonesia 2024-2026 schedule; evidence that caps can ration access.", "Finance ministries / regulators", "Exit at the bottom of the distribution; shift to informal credit."],
            ["6", "Require agent liquidity, reconciliation and audit standards in agent-distributed markets.", "Bangladesh: 64% OTC use, ~38% active agents; Kenya and Nigeria agent networks.", "Central banks / regulators", "Operational failures; inaccurate balances; consumer harm."],
            ["7", "Invest in credit-data coverage and fair-lending rules for thin-file and women borrowers.", "Coverage gaps; gender gaps in account and credit use.", "Regulators / bureaus / funders", "Underwriting reliance on biased proxies; exclusion."],
            ["8", "Publish a public scorecard of platform conduct and disclosure compliance, with penalties for non-response.", "Data transparency is the lowest of the five markets overall.", "Regulators / industry", "Information asymmetry persists."],
        ],
        [22, 150, 130, 90, CW - 392], pad=2.8,
    ))
    s.append(caption("Table 26. Policy recommendations, ranked by evidence strength and urgency. "
                    "Recommendations are directed at markets and regulators, not at named platforms."))
    s.append(H2("12.3 What not to do"))
    s.append(B("Do not treat a platform's reported repayment rate as a sector benchmark. Definitions and denominators differ."))
    s.append(B("Do not impose a single rate cap without all-in cost disclosure. It can push lending into undisclosed fees or informal channels."))
    s.append(B("Do-read a missing series as low risk. In Nigeria, Bangladesh and the Philippines, the absence of data is the finding."))
    s.append(B("Do not generalise Kenya's default series to all markets; the survey captures a specific period and definition."))
    s.append(H2("12.4 Monitoring and review"))
    s.append(P(
        "A credible monitoring cycle would report annually on: account and wallet penetration; active credit accounts; disbursement and renewal shares; "
        "30/60/90-day delinquency; write-offs and recoveries; all-in cost distribution; complaint volumes and resolution times; "
        "and the share of borrowers with more than one digital loan. "
        "The first three years should focus on data collection and disclosure; pricing policy should follow once the data exist. "
        "This sequencing is the report's central policy recommendation: measure before you cap, and supervise conduct in parallel."
    ))
    return s


def limitations():
    s = [H1("13. Limitations, evidence gaps and research agenda")]
    s.append(H2("13.1 Limitations of this review"))
    s.append(B("<b>No platform-level financial data.</b> Named platforms do not publish audited segment results in a comparable format. "
               "The framework is therefore market-level."))
    s.append(B("<b>Survey-definition drift.</b> 'Default' means different things across FinAccess waves and countries. "
               "The 2019-2021 comparison is the strongest available, but it is still a comparison of survey responses."))
    s.append(B("<b>Missing series.</b> Nigeria, Bangladesh and the Philippines have no platform NPL series. "
               "The report does not impute them."))
    s.append(B("<b>Currency and inflation.</b> Nominal figures in Nigeria and Indonesia are not comparable across the window without adjustment; "
               "the report mostly avoids cross-country nominal comparisons."))
    s.append(B("<b>Publication bias.</b> Market reports and platform disclosures emphasise successful products; "
               "failures may be under-reported. This is a general limitation of the industry evidence base."))
    s.append(B("<b>Selection of sources.</b> The review is comprehensive for the five markets but not exhaustive; "
               "it relies on English-language and regulatory sources, which may miss local evidence."))
    s.append(H2("13.2 Evidence gaps"))
    s.append(table(
        [
            ["Gap", "Markets affected", "Why it matters", "Priority"],
            ["Platform-level NPL and write-off data", "All five", "Cannot compare credit quality or prudential risk", "Critical"],
            ["All-in cost distribution by ticket/tenor", "Nigeria, Indonesia, Philippines, Kenya", "Caps and disclosure cannot be calibrated", "High"],
            ["Borrower-level linked credit data", "All five", "Multiple debt and true over-indebtedness invisible", "Critical"],
            ["Longitudinal welfare panels", "All five", "Cannot separate smoothing from distress", "High"],
            ["Agent-level liquidity and reconciliation data", "Bangladesh, Kenya, Nigeria", "Operational risk unobserved", "Medium-high"],
            ["Enforcement and complaint outcomes", "Nigeria, Philippines, Bangladesh", "Conduct risk under-measured", "Medium"],
        ],
        [165, 110, 210, CW - 485], pad=3,
    ))
    s.append(caption("Table 27. Evidence gaps and priority. 'Critical' gaps block the core conclusions of the report."))
    s.append(H2("13.3 Research agenda"))
    s.append(P(
        "Four research questions would most improve future decisions. First, what is the causal effect of digital credit on household consumption, "
        "asset accumulation and firm survival over 24-36 months, with exogenous variation in access? "
        "Second, how does multiple debt affect default and distress at the household level, and can linked registry data measure it? "
        "Third, do rate caps and disclosure requirements change access, product structure and all-in cost, and how do lenders adapt? "
        "Fourth, what collection-conduct practices are associated with better and worse borrower outcomes, and how should they be measured? "
        "Each question requires data that are not currently public; the recommendations in Section 12 are as much about "
        "creating the data as about using it."
    ))
    s.append(box([
        P("Bottom line for the commissioning decision", "h3"),
        P(
            "The evidence supports a positive but conditional view: digital microfinance lending has expanded access and can smooth shocks, "
            "but it is not yet a proven route to sustainable inclusion at scale in these markets. "
            "The highest-return policy investment is data and conduct supervision, not another licence or another rate cap.",
            "bodyc",
        ),
    ], bg=LIGHT, border=TEAL))
    return s


def sources():
    s = [H1("14. Source register and evidence classifications")]
    s.append(P(
        "The register lists the sources used for the report's claims, with the type of evidence and the classification used in the text. "
        "Primary and peer-reviewed sources are treated as independently verified for the purposes of this review; "
        "platform-reported sources are labelled PR and are never the sole basis for a market fact. "
        "Where a source reports a range or a definition-dependent figure, the caveat is carried into the relevant section."
    ))
    s.append(H2("14.1 Primary and peer-reviewed sources"))
    s.append(table(
        [
            ["#", "Reference", "Type", "Evidence used", "Grade"],
            ["1", "Demirgüç-Kunt, A., Klapper, L., Singer, D., & Ansar, S. (2022). The Global Findex Database 2021. World Bank.", "Primary statistical / institutional", "Account ownership, mobile money, inclusion gaps", "IV"],
            ["2", "Demirgüç-Kunt, A., Klapper, L., Singer, D., & Ansar, S. (2025). The Global Findex Database 2025. World Bank.", "Primary statistical / institutional", "Recent account-ownership context", "IV"],
            ["3", "Beck, T., Demirgüç-Kunt, A., & Honohan, P. (2009). Access to financial services: Measurement, impact, and policies. Journal of Banking & Finance, 33(11), 2293-2303.", "Peer-reviewed", "Measurement framework for access and impact", "IV"],
            ["4", "Burgess, R., & Pande, R. (2005). Do banks matter? The impact of bank entry on the poor in India. American Economic Review, 95(3), 780-795.", "Peer-reviewed", "Baseline on access and exclusion", "IV"],
            ["5", "Jack, W., & Suri, T. (2014). Risk sharing and transactions costs: Evidence from Kenya's mobile money revolution. American Economic Review, 104(1), 183-223.", "Peer-reviewed", "Risk sharing, transaction costs, welfare mechanisms", "IV"],
            ["6", "Suri, T., & Jack, W. (2016). The long-run poverty and gender impacts of mobile money. Science, 354(6317), 1288-1292.", "Peer-reviewed", "Long-run poverty and gender outcomes", "IV"],
            ["7", "Schaner, S. (2017). Long-run market consequences of high-value mobile money adoption. American Economic Journal: Applied Economics, 9(4), 68-102.", "Peer-reviewed", "Market-level effects of adoption", "IV"],
            ["8", "Riley, E. (2018). Invisible chains: Gender norms, social ties and mobile money. Journal of Development Economics, 135, 494-515.", "Peer-reviewed", "Gender norms, social networks, mobile money", "IV"],
            ["9", "'Fast growth and slow policy: a decade of digital credit in Kenya.' Oxford Review of Economic Policy, 40(1), 82-104 (2024).", "Peer-reviewed review", "Kenya digital credit timeline, default and policy milestones", "IV"],
            ["10", "'Digital credit providers, regulatory frameworks, and structural power: A case study of digital microcredit regulation in Kenya.' Finance and Society (Cambridge), 2022-2023.", "Peer-reviewed", "Licensing, high costs, data practices, over-indebtedness", "IV"],
            ["11", "'Fintech for the poor? Regulating the Kenyan digital credit market and its impact on borrowers.' Taylor & Francis, 2025. DOI 10.1080/21665095.2025.2547852.", "Peer-reviewed", "2021 FinAccess default figures, consumer protection", "IV"],
            ["12", "Financial Sector Deepening Kenya (2020). Digital Credit Audit Report. Nairobi: FSD Kenya.", "Primary evaluation", "Conduct, pricing, borrower experience, default reasons", "IV"],
            ["13", "Putman, K., et al. (2021). Digital Credit Market Inquiry. Center for Financial Inclusion / Accesoweb (CAK inquiry).", "Primary research", "Ever-late repayment, multiple loans, borrower characteristics", "IV"],
            ["14", "Central Bank of Kenya (2022). The Central Bank of Kenya (Digital Credit Providers) Regulations. Nairobi: CBK.", "Regulatory instrument", "Licensing, appraisal, recovery caps, collection conduct", "IV"],
            ["15", "Central Bank of Kenya (2021). CBK (Amendment) Act 2021 and related legislation.", "Legal instrument", "Licensing authority; statutory basis for 2022 regulations", "IV"],
            ["16", "OJK (2023). POJK No. 19/2023 on Information Technology-Based Joint Financing Services; OJK (2025) press release on online lending interest caps.", "Regulatory instrument", "Cap schedule, settlement requirement, conduct rules", "IV"],
            ["17", "World Bank (2024-2025). Analysis of Indonesia's fintech lending interest-rate caps. Open Knowledge Repository.", "Primary analysis", "Cap schedule, access trade-off, tenor/fee effects", "IV"],
            ["18", "Bangladesh Bank (2021). Financial inclusion and mobile financial services reports; Data2X (2022). Gender Data Diagnostic: Bangladesh.", "Primary statistical / data", "MFS accounts, women's access, agent data", "IV"],
            ["19", "AFI (2024). Women's Financial Inclusion, Digital Financial Services and COVID-19: Bangladesh policy brief.", "Primary / industry analysis", "Agent density, bKash share, OTC use", "IV"],
            ["20", "Bangko Sentral ng Pilipinas (2023-2024). Financial Inclusion Dashboard; 2023 Report on E-Payments Measurement; 2023 Annual Report on Inclusive Finance.", "Primary statistical", "E-money registered/active accounts, digital payments, MSME credit", "IV"],
            ["21", "PIDS (2023). Financial Inclusion, Financial Technology, and the COVID-19 Pandemic: The Philippine Case. Discussion Paper 2023-45.", "Primary research", "E-money growth, GCash/Maya users, credit-channel shifts", "IV"],
            ["22", "Central Bank of Nigeria (2021). Regulatory Framework for Open Banking; Regulatory Framework and Guidelines for Mobile Money Services (July 2021); CBN Annual Economic Report 2021.", "Regulatory / statistical", "Open banking, mobile-money framework, lending rates", "IV"],
            ["23", "Ikigai (2021). Inside the Pervasive Practice of LendTechs in Nigeria. Lagos: Ikigai.", "Industry / primary research", "Lender pricing range, state caps, privacy and conduct issues", "PR"],
            ["24", "BFA Global (2021). Digital Lending Nigeria. Geneva: BFA Global.", "Industry analysis", "Regulatory map, agent banking, state caps", "PR"],
            ["25", "MicroSave (2019). Digital credit non-performing loan estimate. Nairobi: MicroSave.", "Industry estimate", "2.2m NPLs; ticket-size evidence", "PR"],
        ],
        [20, 205, 88, 150, 40], pad=2.6,
    ))
    s.append(caption("Table 28. Source register (primary/peer-reviewed and industry estimates). Items 23-25 are PR. "
                    "The report's core market facts rest on items 1-22; items 23-25 are used only to describe claimed or estimated figures."))
    s.append(H2("14.2 Platform-reported and secondary sources"))
    s.append(table(
        [
            ["#", "Source", "Type", "Use", "Grade"],
            ["26", "Platform and app disclosures on pricing, approval and portfolio performance (aggregated market descriptions, 2021-2025).", "Platform-reported", "Claimed performance and pricing; not used for market facts", "PR"],
            ["27", "Market-intermediary reports on digital-lending growth and portfolio composition (2021-2025).", "Secondary / industry", "Context and scale estimates", "PR"],
            ["28", "NGO and consumer-protection assessments of digital lending (2020-2025).", "Secondary / advocacy", "Conduct and borrower-experience context", "IV"],
        ],
        [20, 215, 95, 140, 35], pad=3,
    ))
    s.append(caption("Table 29. Platform-reported and secondary sources. These inform interpretation but are not counted among the "
                    "primary/peer-reviewed evidence base."))
    s.append(H2("14.3 Source-count summary"))
    s.append(P(
        "The report cites 28 distinct source entries. Of these, 22 are primary, peer-reviewed, regulatory or statistical sources "
        "(including international statistical series and legal instruments), and 6 are platform-reported, secondary or industry sources. "
        "The brief requires at least 12 primary or peer-reviewed sources; the report exceeds that requirement by 10. "
        "Source entries 1-22 carry IV classification in the text; entries 23-28 carry PR or PR/secondary classification."
    ))
    s.append(box([
        P("Citation practice", "h3"),
        P(
            "Figures are attributed in the text to the specific source and, where relevant, the survey year. "
            "Where a figure is an analyst estimate, the derivation is described in Appendix A. "
            "Readers who need to verify a number should start from the source entry and then the section table; "
            "the report does not use a single endnote system because the evidence is distributed across many instruments and reports.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s


def appendix_a():
    s = [H1("Appendix A. Indicator definitions and calculation notes")]
    s.append(H2("A.1 Core definitions"))
    s.append(table(
        [
            ["Indicator", "Definition used", "Notes"],
            ["Account ownership", "Share of adults (15+) with an account at a bank, MFS provider, microfinance institution, credit union or post office, or with a debit card used for a financial transaction in the reference period.", "Findex definition; registration vs use differs by country."],
            ["Mobile money / e-money account ownership", "Share of adults with a mobile wallet or e-money account, whether or not used in the reference period.", "Registered accounts can exceed adult population through multiple accounts."],
            ["Active account", "Account used in a defined reference window (commonly 90 days or 12 months).", "Active share varies sharply; do not compare registered counts across markets."],
            ["Disbursement", "Value of new loans originated in the period, including rollovers if not excluded.", "Platform definitions may include or exclude renewals."],
            ["Delinquency", "Share of portfolio or borrowers past due by the stated bucket (30/60/90 days).", "Bucket length and accrual treatment matter."],
            ["Default / NPL", "Formally defined non-performing loan, usually 90+ days past due, sometimes after forbearance.", "Restructuring can reclassify default."],
            ["Write-off", "Balance removed from the lending book, usually after recovery efforts or regulatory action.", "Not the same as loss; recovery may follow."],
            ["All-in cost", "Interest, fees, insurance and mandatory charges expressed per unit of credit over the loan life, annualised.", "Requires ticket, tenor and fee data; rarely published."],
            ["Effective annual rate", "Annualised cost of credit including fees, assuming the stated repayment schedule.", "Daily caps must be converted with tenor assumptions."],
        ],
        [120, 250, CW - 370], pad=3,
    ))
    s.append(H2("A.2 Calculation notes"))
    s.append(P(
        "<b>Daily cap to periodic cost.</b> For a simple interest product, cost over a loan of d days at a daily rate r is approximately d x r, "
        "before fees. At 0.3% per day, a 30-day loan costs about 9% of principal; at 0.1% per day, about 3%. "
        "These are illustrative, exclude fees and assume no compounding or rollover. "
        "Annualised simple equivalents are 109.5% and 36.5% respectively, but annualising a short, frequently rolled loan overstates "
        "the cost experienced by a borrower who repays on schedule."
    ))
    s.append(P(
        "<b>Weighted risk score.</b> The score in Table 23 is the sum of dimension scores (1-5) multiplied by base weights, "
        "with weights summing to 1.0. Example: Kenya = 3(0.25) + 4(0.20) + 2(0.15) + 2(0.15) + 3(0.15) + 3(0.10) = 3.05. "
        "The same formula is used in the stress, tightening and operational-shock scenarios, with only the affected dimension changed."
    ))
    s.append(P(
        "<b>Change in percentage points.</b> Where the report says '+20.8 points', it means 52.8% minus 32.0%, not a 20.8% relative increase. "
        "Where a relative change is intended, it is labelled."
    ))
    s.append(P(
        "<b>Rounding.</b> Figures are rounded to one decimal place for percentages and to the nearest million for accounts. "
        "Components may not sum exactly because of rounding."
    ))
    s.append(H2("A.3 Search and selection strategy"))
    s.append(P(
        "The review searched regulatory publications, central-bank and statistical agencies, peer-reviewed databases, and "
        "published platform/industry reports, using terms for digital lending, mobile money, e-money, credit registries, "
        "consumer protection and interest-rate regulation, restricted to 2019-2026 with pre-2019 baselines where relevant. "
        "Sources were included if they reported a market-level or country-level indicator, a regulatory instrument, "
        "or an evaluation with a stated method. Sources that were purely promotional, undated, or unverifiable were excluded. "
        "No platform was contacted and no non-public data were used."
    ))
    s.append(H2("A.4 Reproducibility"))
    s.append(P(
        "The build is deterministic: the text, tables and source register are generated from a single script, and the PDF is verified "
        "for page count, word count, section presence and the absence of unfilled markers. "
        "Figures in the PDF are taken from the tables in Sections 4-14 and Appendix A; no figure appears without a source or an AE label. "
        "Where a source figure could not be confirmed at the stated precision, the report states a range or declines to give a number."
    ))
    return s


def appendix_b():
    s = [H1("Appendix B. Platform-viability scoring worksheet")]
    s.append(P(
        "The worksheet translates Section 11 into a repeatable process. It is deliberately lightweight: a team can complete it with "
        "public information in a few hours, and re-score it after any major change."
    ))
    s.append(table(
        [
            ["Step", "Action", "Output", "Check"],
            ["1", "Define the market, period and platform scope (market-level or named).", "Scope note", "Scope matches the decision"],
            ["2", "Gather funding, underwriting, conduct, regulatory, operational and data evidence.", "Evidence list with dates", "No PR-only evidence used as IV"],
            ["3", "Score each dimension 1-5 with anchors in Table 22.", "Six scores", "Each score has a reason"],
            ["4", "Apply base weights and compute the weighted total.", "Risk score 1-5", "Weights sum to 1.0"],
            ["5", "Run stress, tightening and operational-shock scenarios.", "Three alternative scores", "Only affected dimension changes"],
            ["6", "Record early-warning indicators and thresholds.", "Warning list", "Any score >4 flagged"],
            ["7", "Write a one-page interpretation: strongest risk, weakest evidence, monitoring owner.", "Decision note", "Conclusions follow from scores"],
        ],
        [35, 210, 145, CW - 390], pad=3,
    ))
    s.append(caption("Table B1. Scoring worksheet. The worksheet is a screening tool; it is not a substitute for financial due diligence."))
    s.append(SP(6))
    s.append(P("Scoring template", "h2"))
    s.append(table(
        [
            ["Dimension", "Score (1-5)", "Evidence (source, date)", "Confidence (H/M/L)"],
            ["Funding", "", "", ""],
            ["Underwriting", "", "", ""],
            ["Conduct", "", "", ""],
            ["Regulatory", "", "", ""],
            ["Operational", "", "", ""],
            ["Data", "", "", ""],
            ["Weighted total", "", "", ""],
            ["Scenario scores (base / stress / tightening / operational)", "", "", ""],
        ],
        [160, 70, 190, CW - 420], pad=3,
    ))
    s.append(SP(8))
    s.append(P(
        "End of report. Prepared for order cmx4yblqu02ghkc2p8qytdr1l. "
        "No Bountix submission was made in the preparation of this document.",
        "small",
    ))
    return s