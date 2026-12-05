# -*- coding: utf-8 -*-
"""Country chapters: Kenya, Nigeria, Bangladesh, Indonesia, Philippines."""
from fi_lib import P, H1, H2, H3, B, SP, caption, table, box, CW, LIGHT2, RULE, AMBER


def _profile(rows):
    return table(rows, [150, CW - 150], pad=4)


def kenya():
    s = [H1("4. Kenya: mobile-money rails, over-lending and a new licensing regime")]
    s.append(P(
        "Kenya is the reference case for digital microcredit in Africa. It combined early mobile money (M-PESA), "
        "a dense agent network, a strong central bank and a consumer survey - FinAccess - that has tracked borrower behaviour for years. "
        "The sequence matters: access scaled first, credit quality was not supervised, and the policy response arrived only after visible harm. "
        "By 2026 Kenya has a licensing regime, a conduct rulebook and a more cautious public narrative, but the underlying unit-economics "
        "problem of very small tickets and short tenors is unchanged."
    ))
    s.append(H2("4.1 Market profile"))
    s.append(_profile([
        ["Dimension", "Position and evidence"],
        ["Population / adults", "Approx. 54m people, 27.5m adults (2021 scale estimate)"],
        ["Account ownership", "79.2% of adults in 2021, up from 73.8% in 2017 (Findex 2021, IV)"],
        ["Payment rail", "M-PESA and interoperable mobile money; wallet-to-wallet transfers, merchant payments and savings"],
        ["Lender models", "Bank-owned digital loans (M-Shwari, KCB M-PESA), fintech lenders, SACCO and microfinance digitalisation, and overdraft products linked to mobile money (Fuliza)"],
        ["Typical ticket / tenor", "Small-ticket, days-to-90-days core; some products up to 12 months"],
        ["Regulatory status", "CBK (Digital Credit Providers) Regulations, 2022; CBK (Amendment) Act 2021; 2016 bank rate cap, 2018 carve-out for non-bank products"],
        ["Principal risks", "Over-indebtedness, multiple borrowing, aggressive collection, negative credit-bureau listing, funding dependence"],
    ]))
    s.append(caption("Table 5. Kenya profile. Population is an approximate scale figure; account ownership is Findex 2021 (IV)."))

    s.append(H2("4.2 Access and usage: the wallet came first"))
    s.append(P(
        "Kenya's account ownership is among the highest in Sub-Saharan Africa, and the marginal value of a new account is therefore lower than in markets "
        "where access is the constraint. The more relevant question is what borrowers do with credit once a wallet exists. FinAccess data show that "
        "mobile-money users use the account for a range of functions, and that an unexpected income drop can be absorbed through a geographically "
        "dispersed social network rather than by cutting consumption (Suri & Jack, 2016). That social-network insurance is the same mechanism that "
        "digital lenders now try to automate - and the same mechanism that makes repeat borrowing rational in the short run."
    ))
    s.append(P(
        "By 2019 the digital credit market was already large relative to formal bank lending in small-ticket segments. MicroSave (2019) estimated "
        "2.2 million non-performing digital credit loans, half of them for amounts below USD 10. That figure is a PR/industry estimate, "
        "not a supervisory NPL series; it should be read as evidence of a structural ticket-size problem rather than as a precise loss estimate. "
        "A USD 10 loan with a short tenor and fixed fees can have a very high effective annual cost while producing a small absolute loss, "
        "and a lender must volume its way to meaningful revenue."
    ))
    s.append(H2("4.3 Repayment and default: the 2019-2021 break"))
    s.append(P(
        "The most important evidence in this report is a change in the direction of the default series. FinAccess household survey estimates, "
        "as summarised in the Oxford Review of Economic Policy review of the Kenyan decade, put default among mobile-bank borrowers at 18.0% in 2019 "
        "and app-loan borrowers at 9.4%; by 2021 the corresponding figures were 50.9% and 46.3%. "
        "These are IV survey estimates of borrower experience of default, not platform loss rates. They nevertheless indicate a market-level shift "
        "during the pandemic period, consistent with emergency borrowing, income shock, rollover dependence and weak underwriting."
    ))
    s.append(P(
        "A second survey - the CAK Digital Credit Market Inquiry - found that 77% of borrowers had ever been late repaying a loan, "
        "and that 33% had held multiple mobile loans before the pandemic, rising to 44% afterwards (Putman et al., 2021; IV). "
        "Multiple borrowing is the key multiplier: it raises the probability that any one lender's portfolio is performing well while "
        "household stress accumulates across loans. A lender can report strong portfolio performance and still sit inside a deteriorating borrower base."
    ))
    s.append(table(
        [
            ["Indicator", "2019", "2021", "Basis", "Reading"],
            ["Mobile-bank loan default (borrower-reported)", "18.0%", "50.9%", "IV, FinAccess", "Tripled; pandemic and rollover effect"],
            ["App-loan default (borrower-reported)", "9.4%", "46.3%", "IV, FinAccess", "Fivefold; fastest deterioration"],
            ["Ever late on a digital loan", "-", "77%", "IV, CAK inquiry", "Behavioural norm, not a default rate"],
            ["Multiple mobile loans (pre / post COVID)", "33%", "44%", "IV, CAK inquiry", "Portfolio concentration in borrower stress"],
            ["Financially healthy adults", "39% (2016)", "17% (2021)", "IV, FinAccess summaries", "Broader financial-wellbeing decline"],
            ["Non-performing digital credit loans", "2.2m (half under USD 10)", "Not published", "PR/industry estimate", "Ticket-size problem, not loss rate"],
        ],
        [150, 80, 80, 95, CW - 405], pad=3,
    ))
    s.append(caption("Table 6. Kenya repayment and borrower-stress indicators. Survey definitions differ; figures are not pooled. "
                    "The 2.2m estimate is an industry estimate of NPL count, not a rate or a loss figure."))

    s.append(H2("4.4 Pricing, regulation and the 2016-2022 cycle"))
    s.append(P(
        "Kenya's price-control history is instructive. A 2016 Banking (Amendment) Act capped bank lending rates; a 2018 court ruling held that "
        "M-Shwari's charges were fees rather than interest and that the cap did not apply. That carve-out allowed bank-owned digital products "
        "to price outside the cap, and it is a textbook example of regulation targeting the wrong legal form. "
        "The CBK (Amendment) Act 2021 and the 2022 Digital Credit Providers Regulations replaced form-based caps with licensing, "
        "credit-appraisal duties, collection conduct rules and a cap on recovery (principal plus contractual interest not exceeding principal, "
        "plus reasonable expenses). The provisions on contact lists, shaming and unsolicited contact directly address the conduct risks "
        "that plagued the early market."
    ))
    s.append(P(
        "The effect on pricing is likely to be higher disclosed spreads and lower appetite for the riskiest segment, not a collapse in access. "
        "Where a lender cannot recover its fixed costs from a USD 10 loan, it must either raise the ticket, shorten the tenor, "
        "use data to shrink default, or exit. The 2022 regime changed the cost of misconduct; it did not change the cost of a short, "
        "unsecured, high-velocity loan."
    ))
    s.append(H2("4.5 Borrower welfare"))
    s.append(P(
        "The welfare evidence is mixed but not negative on access. Mobile money has been shown to reduce poverty and improve gender outcomes "
        "in long-run studies (Suri & Jack, 2016), and to support risk sharing and consumption smoothing (Jack & Suri, 2014). "
        "Those findings concern the payment and savings layer. Digital credit adds a borrowing layer with far weaker evidence. "
        "The plausible welfare pattern is: smooth consumption during shocks, with a tail of households that roll over, lose access to the bureau, "
        "and pay a rising cost of liquidity. The 2021 drop in the 'financially healthy' share from 39% to 17% is consistent with that pattern, "
        "though it reflects the whole financial ecosystem and cannot be attributed to credit alone."
    ))
    s.append(box([
        P("What can and cannot be concluded for Kenya", "h3"),
        P(
            "<b>Can conclude:</b> access is high; default experience deteriorated sharply between 2019 and 2021; multiple borrowing increased; "
            "a licensing regime now exists with conduct and recovery limits. "
            "<b>Cannot conclude:</b> the size of platform net losses, the share of borrowers who would have been worse off without credit, "
            "or a causal effect of licensing on welfare. No such figures are published.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s


def nigeria():
    s = [H1("5. Nigeria: market scale, agency networks and a fragmented credit frame")]
    s.append(P(
        "Nigeria is the largest market in this review by adult population and one of the most fragmented in regulatory terms. "
        "It has a sophisticated payments and agent-banking infrastructure, a large informal credit economy, and a digital-lending segment "
        "that has grown quickly but without a single licensing statute. That combination produces high nominal access, "
        "wide price dispersion and weak consolidated data."
    ))
    s.append(H2("5.1 Market profile"))
    s.append(_profile([
        ["Dimension", "Position and evidence"],
        ["Population / adults", "Approx. 212m people, 61.0m adults (2021 scale estimate)"],
        ["Account ownership", "45.3% of adults in 2021, up from 41.1% in 2017 (Findex 2021, IV)"],
        ["Payment and agency layer", "Mobile money operators, agent banking, POS and card rails; BVN and NIBSS infrastructure"],
        ["Lender models", "Digital lenders, fintech app lenders, bank and microfinance-bank channels, loan-deposit aggregators, merchant cash-advance products"],
        ["Typical ticket / tenor", "Small to medium ticket, days to 12 months; high share of unsecured, short-tenor credit"],
        ["Regulatory status", "No consolidated digital-lending statute; CBN consumer-protection and mobile-money frameworks; state money-lending laws; 2021 open-banking framework"],
        ["Principal risks", "Price dispersion, opaque all-in cost, credit-bureau gaps, funding reliance, collection and privacy conduct"],
    ]))
    s.append(caption("Table 7. Nigeria profile. Account ownership is Findex 2021 (IV)."))
    s.append(H2("5.2 Access and the agency dimension"))
    s.append(P(
        "Nigeria's account ownership rose from 30% in 2011 to 45.3% in 2021, a slower percentage-point gain than Bangladesh's but from a larger base. "
        "The gaps are distributional: rural adults, women and the poorest quintiles lag, and the 2021 survey found an urban-rural gap of about 20 percentage points. "
        "Agent networks are the practical access point outside cities, and they also create a channel for fee layering and inaccurate balances. "
        "The mobile-money framework of July 2021 clarified wallet roles and agent responsibilities but did not create a lending licence category."
    ))
    s.append(H2("5.3 Credit markets and pricing dispersion"))
    s.append(P(
        "Digital lending in Nigeria is a price-contest market. Published and reported pricing ranges from roughly 3.5% to 50% per year, "
        "depending on lender, product and segment (2021 industry survey; PR/industry). At the state level, the Lagos Money Lenders Law caps "
        "simple interest at 15% for secured loans above N1,000 and 12.5% for secured loans of N1,000 and below, while unsecured lending "
        "can carry rates up to about 48%. The CBN's maximum lending rate at end-2021 was 28.06%, with a prime rate of 11.48%. "
        "These are different legal quantities - a statutory cap on money lending, a maximum banking rate and an all-in consumer price - "
        "and they should not be conflated."
    ))
    s.append(table(
        [
            ["Pricing measure", "Value", "Scope / caveat", "Basis"],
            ["CBN maximum lending rate, end-2021", "28.06%", "Banking sector ceiling, not all lenders", "IV, CBN"],
            ["CBN prime rate, end-2021", "11.48%", "Benchmark, not a consumer price", "IV, CBN"],
            ["Reported digital-lender pricing range", "3.5%-50% p.a.", "2021 industry survey; definition-dependent", "PR/industry"],
            ["Lagos Money Lenders Law, secured > N1,000", "15% simple", "State law; secured only", "IV, statute"],
            ["Lagos Money Lenders Law, secured <= N1,000", "12.5% simple", "State law", "IV, statute"],
            ["Unsecured lending ceiling in Lagos practice", "~48%", "Reported maximum; not a uniform statutory rate", "PR/industry"],
        ],
        [170, 90, 175, CW - 435], pad=3.2,
    ))
    s.append(caption("Table 8. Nigeria pricing measures. The range is not a market average and cannot be used to compute a portfolio cost."))
    s.append(H2("5.4 Credit infrastructure and the absence of a series"))
    s.append(P(
        "Nigeria has credit bureaus and a functional payments system, but no published platform-level digital-credit NPL series. "
        "That absence is a material finding. It means policymakers cannot observe the joint distribution of loan size, default and "
        "collection cost, and lenders cannot benchmark themselves against peers. "
        "The practical consequence is a market in which conduct risk is policed through consumer complaints and state enforcement, "
        "while credit risk is managed through internal models with limited external validation. "
        "The 2021 open-banking framework is relevant because it could later give lenders and regulators better data flows, "
        "but it does not by itself create a credit register for small digital loans."
    ))
    s.append(H2("5.5 Welfare and over-indebtedness"))
    s.append(P(
        "Evidence on welfare is thinner than in Kenya. The plausible mechanisms are the same - liquidity smoothing, emergency consumption, "
        "school fees and business stock - but the absence of a sustained household credit panel makes it hard to distinguish smoothing "
        "from distress. Repeat borrowing is the observable indicator of stress, and price dispersion makes it difficult to identify "
        "which borrowers are credit-constrained rather than over-indebted. "
        "The policy implication is that Nigeria's priority is disclosure and registry infrastructure before tighter price caps: "
        "a cap applied to a market with no comparable cost data can ration access while leaving the real cost of credit opaque."
    ))
    s.append(box([
        P("Nigeria-specific judgment", "h3"),
        P(
            "<b>Highest funding risk of the five markets</b> because most lenders are balance-sheet-light and depend on wholesale and merchant funding. "
            "<b>Highest price dispersion,</b> which makes cross-platform comparisons unreliable. "
            "<b>Lowest data transparency,</b> which is the main constraint on evidence-based policy. "
            "Access is not the constraint; cost transparency and registry coverage are.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s


def bangladesh():
    s = [H1("6. Bangladesh: agent-dependent inclusion and the limits of account ownership")]
    s.append(P(
        "Bangladesh shows how far financial inclusion can advance when distribution is through agents rather than branches. "
        "Mobile financial services (MFS) built a dense agent network, brought remittances and savings into the formal system, "
        "and substantially raised women's account ownership. But most accounts are used for payments and receipt, "
        "not credit. Digital lending in Bangladesh is often intermediated by an MFS provider or a third party, "
        "and the absence of a dedicated digital-lending licensing regime makes the credit layer harder to see than the wallet layer."
    ))
    s.append(H2("6.1 Market profile"))
    s.append(_profile([
        ["Dimension", "Position and evidence"],
        ["Population / adults", "Approx. 170m people, 72.0m adults (2021 scale estimate)"],
        ["Account ownership", "52.8% of adults in 2021, up from 32.0% in 2017 (Findex 2021, IV)"],
        ["Payment and agency layer", "MFS providers (bKash dominant, ~80% of MFS market), bank mobile banking, agent banking; agents as the physical access point"],
        ["Lender models", "MFS-integrated credit, microfinance institutions, bank digital loans, nonbank lenders; often wallet-led"],
        ["Typical ticket / tenor", "Small ticket, days to 12 months; high share of consumer and remittance-linked credit"],
        ["Regulatory status", "Central bank regulation of MFS and eKYC; agent-banking rules; no dedicated digital-lending statute"],
        ["Principal risks", "Agent liquidity and reconciliation, over-the-counter use by unregistered clients, limited credit history, gender gaps in digital use"],
    ]))
    s.append(caption("Table 9. Bangladesh profile. Account ownership is Findex 2021 (IV). bKash share is an industry estimate."))
    s.append(H2("6.2 The agent network and the gender dividend"))
    s.append(P(
        "Bangladesh's inclusion story is an agent-network story. With more than a million mobile money agents, of whom about 38% were active, "
        "the network provided a physical point for cash-in, cash-out and account opening in areas without branches (AFI, 2024; IV/industry). "
        "The dividend was largest for women: 20% of women held a mobile money account in 2021, up from 2% in 2011, and the gender gap in "
        "mobile-money account ownership narrowed over the decade even though the overall gap remained substantial. "
        "About 48 million female MFS accounts were reported in 2021, of which roughly one third were active - "
        "a reminder that account registration and account use are different achievements."
    ))
    s.append(P(
        "Usage is also distinctive. In Bangladesh, a large share of transactions occur over the counter, including by clients who are not registered "
        "on the account; one 2021 analysis found 64% of bKash users using over-the-counter services. "
        "This expands access but complicates audit: the person transacting may not be the account holder, and the agent becomes a node of "
        "both financial service and informal credit intermediation."
    ))
    s.append(H2("6.3 What the data do and do not show about lending"))
    s.append(P(
        "Global Findex 2021 shows 29% of adults with a mobile money account, up from 3% in 2014, and about half of mobile-money users "
        "using it as their only financial account. Those are strong access findings. They are not lending findings. "
        "Bangladesh has no published platform-level digital-credit NPL series, and MFS credit is often intermediated rather than originated, "
        "so the lender of record, the data owner and the funder may all differ. "
        "This is the clearest example in this report of a market where the wallet is measurable and the loan is not."
    ))
    s.append(table(
        [
            ["Indicator", "Value", "Year", "Basis", "Interpretation"],
            ["Adults with an account", "52.8%", "2021", "IV, Findex", "Access broad; gaps by income and geography remain"],
            ["Adults with a mobile money account", "29.0%", "2021", "IV, Findex", "Up from 3% in 2014"],
            ["Women with a mobile money account", "20.0%", "2021", "IV, Findex", "Up from 2% in 2011"],
            ["Female MFS accounts, share active", "About 48m accounts; ~1/3 active", "2021", "IV/industry", "Registration exceeds use"],
            ["MFS market share, bKash", "~80%", "2021-24", "Industry estimate", "Concentration risk in the wallet layer"],
            ["Over-the-counter share, bKash users", "64%", "2021", "IV/industry", "Agent-mediated use; audit complexity"],
        ],
        [145, 105, 60, 95, CW - 405], pad=3,
    ))
    s.append(caption("Table 10. Bangladesh access and usage indicators. Accounts are registered accounts; active means used in the reference period. "
                    "Shares are from different sources and are not additive."))
    s.append(H2("6.4 Credit quality and the policy question"))
    s.append(P(
        "The policy question is not whether to allow digital lending - it is already embedded in MFS and bank apps - "
        "but whether the credit layer is supervised at the point where risk is created. "
        "Options include licensing the lender, requiring loan-level reporting to a credit registry, mandating disclosure of all-in cost, "
        "and requiring agent reconciliation and liquidity standards. "
        "The evidence does not support a blanket ban or a blanket liberalisation. "
        "A registry-and-disclosure approach is more likely to improve welfare than a price cap, because the binding problem in Bangladesh "
        "is visibility across intermediaries rather than the nominal interest rate."
    ))
    s.append(box([
        P("Bangladesh-specific judgment", "h3"),
        P(
            "<b>Highest operational risk</b> because agent liquidity, reconciliation and OTC use are structural. "
            "<b>Strongest gender-access dividend</b> among the five markets, but concentrated in registration rather than credit use. "
            "<b>Lowest lending transparency,</b> since the wallet and the loan are often separate legal entities. "
            "Policy should target the intermediary chain, not just the app.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s


def indonesia():
    s = [H1("7. Indonesia: price caps, settlement rates and the 2024-2026 tightening")]
    s.append(P(
        "Indonesia is the most explicitly price-regulated market in the review. Between 2023 and 2026 the Financial Services Authority (OJK) "
        "moved from a 0.4% per-day cap on consumptive digital lending to 0.3%, then 0.2%, then 0.1%, and introduced a 95% loan-settlement floor. "
        "The policy is ambitious and its effects are not yet observable in published portfolio data. "
        "Indonesia therefore offers the cleanest test of whether price regulation can be designed without destroying access."
    ))
    s.append(H2("7.1 Market profile"))
    s.append(_profile([
        ["Dimension", "Position and evidence"],
        ["Population / adults", "Approx. 278m people, 179.0m adults (2021 scale estimate)"],
        ["Account ownership", "51.8% of adults in 2021, up from 45.0% in 2017 (Findex 2021, IV)"],
        ["Payment and digital layer", "E-money, digital banks, QRIS interoperability, mobile apps; large unbanked adult population with mobile phones"],
        ["Lender models", "LPBBTI (technology-based joint financing), P2P lending, digital banks, fintech lenders, microfinance digitalisation"],
        ["Typical ticket / tenor", "Small to medium ticket, weeks to 12 months; consumptive and productive (MSME) segments"],
        ["Regulatory status", "POJK 19/2023 on LPBBTI; phased daily interest/fee caps from 2024; 95% settlement requirement; P2SK Law 2023"],
        ["Principal risks", "Cap-induced exit or re-packing, short-tenor rollover, settlement/liquidity, weak bureau coverage, collection conduct"],
    ]))
    s.append(caption("Table 11. Indonesia profile. Account ownership is Findex 2021 (IV). LPBBTI = lending based on technology-based information services."))
    s.append(H2("7.2 The cap architecture"))
    s.append(P(
        "OJK's regulation is expressed as a maximum daily combined interest and fee rate, which is more transparent than an all-in annual figure "
        "but easy to game through tenor and fee structure. The reported path is: 0.4% per day before 2024; 0.3% for consumptive loans and "
        "0.1% for productive micro/ultra-micro loans from 2024; 0.2% consumptive and 0.067% productive by 2026. "
        "For a 30-day loan, 0.3% per day is roughly 9% interest before fees; 0.1% per day is roughly 3%. "
        "These are illustrative arithmetic conversions, not OJK-announced effective annual rates."
    ))
    s.append(table(
        [
            ["Period", "Consumptive cap (per day)", "Productive micro/ultra-micro", "Productive SME"],
            ["Before 2024", "0.40%", "Not separately reported in the same schedule", "0.10%"],
            ["2024", "0.30%", "0.275%", "0.10%"],
            ["2025", "0.20%", "0.275% (reported schedule; verify)", "0.10%"],
            ["2026", "0.10%", "0.067%", "0.10%"],
        ],
        [100, 140, 170, CW - 410], pad=3.2,
    ))
    s.append(caption("Table 12. Indonesia cap schedule as reported by OJK and secondary reporting (IV/regulatory, with one 2025 cell flagged for verification). "
                    "A daily cap is not an APR; tenor and fees change the all-in cost materially."))
    s.append(H2("7.3 Settlement, liquidity and the 95% floor"))
    s.append(P(
        "The 95% loan-settlement requirement is a liquidity and conduct rule disguised as a performance metric. "
        "A platform must settle at least 95% of loans on time; non-performance is treated as non-repayment after 90 days on a month-long loan. "
        "That definition is unusually narrow: it can allow high 30-day delinquency if it is cured before 90 days, "
        "and it does not capture rollover. The rule therefore needs to be read alongside underwriting and rollover data, "
        "not as a standalone default rate. "
        "For a lender funded on short tenors, a settlement shortfall is a funding event before it is a credit event."
    ))
    s.append(H2("7.4 Evidence on outcomes"))
    s.append(P(
        "There is no published platform-level NPL series for Indonesia comparable to Kenya's FinAccess work. "
        "What exists is regulatory, legal and industry evidence: the cap rules themselves, enforcement action and reporting, "
        "and academic analysis of Indonesia's fintech lending caps that examines the trade-off between consumer protection "
        "and credit supply. That analysis is the appropriate anchor for the argument that caps can ration access, "
        "particularly for the smallest tickets where fixed compliance and collection costs dominate. "
        "The 2025-2026 tightening is recent enough that welfare effects cannot yet be estimated; the report therefore treats 2026 "
        "as a forward-looking regulatory scenario, not as observed evidence."
    ))
    s.append(box([
        P("Indonesia-specific judgment", "h3"),
        P(
            "<b>Highest regulatory clarity,</b> with a phased schedule and a settlement floor. "
            "<b>Highest risk of regulatory arbitrage</b> through product re-packing and tenor choice. "
            "<b>Weakest outcome evidence,</b> because the tightening post-dates most data. "
            "The correct verdict is conditional: the cap regime can work if settlement, rollover and all-in cost are published; "
            "it is likely to reduce access at the bottom of the distribution if it is not.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s


def philippines():
    s = [H1("8. The Philippines: e-money scale and thin credit underwriting")]
    s.append(P(
        "The Philippines offers the clearest example of scale without credit depth. E-money accounts grew from tens of millions in 2019 "
        "to hundreds of millions by 2023, driven by digital payments, remittances and the pandemic. "
        "That created a large transaction base and a new source of behavioural data, but credit underwriting remains thin: "
        "many e-money users have no formal credit history, and platform lending is often a small share of the wallet economy. "
        "The result is high access, low measured credit penetration and a regulatory framework that is strong on payments, "
        "emerging on conduct and still developing on small-ticket credit."
    ))
    s.append(H2("8.1 Market profile"))
    s.append(_profile([
        ["Dimension", "Position and evidence"],
        ["Population / adults", "Approx. 110m people, 59.0m adults (2021 scale estimate)"],
        ["Account ownership", "51.4% of adults in 2021, up from 45.2% in 2017 (Findex 2021, IV)"],
        ["Payment and e-money layer", "E-money issuers (GCash, Maya and others), bank apps, QR and card rails; 73 e-money issuers by Q4 2023"],
        ["Lender models", "E-wallet credit, bank digital loans, app lenders, leasing and SME financing; often embedded in wallets"],
        ["Typical ticket / tenor", "Small ticket, days to 12 months; high share of consumer and micro-business"],
        ["Regulatory status", "BSP e-money and consumer-protection rules, credit-information system; no dedicated digital-lending statute"],
        ["Principal risks", "Multiple accounts, thin credit files, collection conduct, data privacy, reliance on partner banks"],
    ]))
    s.append(caption("Table 13. Philippines profile. Account ownership is Findex 2021 (IV). E-money account counts are BSP registrations."))
    s.append(H2("8.2 E-money scale and the registered-versus-active gap"))
    s.append(P(
        "Registered e-money accounts rose from about 63 million in 2019 to 138.8 million in 2020, 257.5 million in 2022 and "
        "393.6 million in 2023; active accounts went from 17.9 million to 34.7 million, then 46.6 million and 70.1 million over the same period "
        "(BSP, 2023-2024; IV). The registered-active gap is the single most important fact in this chapter. "
        "Registered accounts exceed the adult population by a large multiple, which is possible only with multiple accounts per person, "
        "family or duplicate registration, and dormant balances. "
        "Payments volume is therefore a better scale indicator than account counts, and account counts should not be used as a measure of inclusion."
    ))
    s.append(table(
        [
            ["Year", "Registered e-money accounts (m)", "Active e-money accounts (m)", "Registered growth", "Active growth"],
            ["2019", "63.0", "17.9", "-", "-"],
            ["2020", "138.8", "34.7", "+120.3%", "+93.9%"],
            ["2022", "257.5", "46.6", "+85.5%", "+34.3%"],
            ["2023", "393.6", "70.1", "+52.9%", "+50.4%"],
        ],
        [70, 150, 140, 100, CW - 460], pad=3.2,
    ))
    s.append(caption("Table 14. Philippines e-money account growth (BSP, 2023-2024; IV). "
                    "Registered accounts are not persons; the 2023 registered count is roughly 6.7 times the adult population."))
    s.append(H2("8.3 Credit underwriting and the evidence gap"))
    s.append(P(
        "The Findex 2021 data show that 51.4% of adults had an account, and that digital payments reached 43.5% of adults, "
        "up 18.4 percentage points since 2017. That is a payments story. Credit penetration is not published at comparable precision. "
        "The BSP's financial inclusion dashboard captures MSME borrowing and bank lending, not platform consumer credit. "
        "The practical result is a market where lenders can observe transaction behaviour at scale but cannot observe "
        "the joint distribution of borrower repayment and household stress, and where regulators can see payments but not loans."
    ))
    s.append(P(
        "The 2023 PIDS review of the Philippine digital-payments case documents the growth of GCash and Maya and the shift of "
        "household credit toward digital channels, but it too stops short of a platform credit-loss series. "
        "The report therefore treats Philippines credit performance as an evidence gap, not as a negative finding. "
        "What can be said is structural: with multiple e-wallets per person and thin bureau coverage, "
        "over-indebtedness is likely to be under-observed unless lenders share data or regulators mandate loan-level reporting."
    ))
    s.append(box([
        P("Philippines-specific judgment", "h3"),
        P(
            "<b>Highest access scale,</b> with the largest registered-account base. "
            "<b>Lowest measured credit penetration</b> among the five markets on a comparable basis. "
            "<b>High multiple-account and dormancy risk,</b> which complicates both risk models and policy metrics. "
            "The priority is loan-level disclosure and credit-registry coverage, not further account-digitisation.",
            "bodyc",
        ),
    ], bg=LIGHT2, border=RULE))
    return s