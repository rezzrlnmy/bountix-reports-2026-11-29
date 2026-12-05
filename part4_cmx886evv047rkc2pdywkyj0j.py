"""Chapters 5 and 6: comparative methodology and risk environment."""
from build_cmx886evv047rkc2pdywkyj0j import E
from matrix_cmx886evv047rkc2pdywkyj0j import matrix, W_BASE, W_EQUAL, W_MARGIN, RATINGS, ORDER


def ch5(e):
    e.h1("5. Comparative assessment and methodology")
    e.h2("5.1 Why a rubric is needed, and what it is not")
    e.p("A comparison without a stated method is an opinion with a table attached. The six pathways "
        "differ on too many dimensions for a casual ranking, and the reader is entitled to know how "
        "the judgement was made. This report therefore uses a rubric with three criteria, explicit "
        "anchors, stated weights and sensitivity tests. The rubric is a decision aid, not a measurement. "
        "It does not predict any individual's income, and it should not be quoted as a market statistic. "
        "Its value is that it forces the analyst to separate stability, margin and accessibility, and "
        "to show how the conclusion changes when the weights change.")
    e.p("The criteria are deliberately limited. A full appraisal would include capital intensity, "
        "time to first revenue, legal exposure, platform lock-in, audience ownership and tax "
        "treatment. Including all of them would require data the report does not have and would "
        "produce an unwieldy score. The three chosen criteria are the ones the brief requires and "
        "the ones most likely to change a producer's decision. The limitations are stated in "
        "Section 5.4 and Annex A.")

    e.h2("5.2 Anchors for the five-point scale")
    e.p("Each criterion is rated from 1 to 5. The anchors are written so that a rater can apply them "
        "consistently, but they remain judgements: a 4 is better than a 3, not a measured 4.0. "
        "Stability assesses the variability of income from the pathway over time, including seasonality, "
        "contract length and policy risk. Margin assesses contribution after direct costs, payment "
        "fees, fulfilment and platform or agency charges, before overhead and tax. Accessibility "
        "assesses the fixed cost, skills, audience requirement and legal burden needed to start, "
        "not the ceiling. Table 6 gives the anchors for the middle and extreme points.")
    e.table(
        "Table 6. Rubric anchors for stability, margin and accessibility",
        "Source: author's rubric, applied to the evidence in Sections 2-4. Ratings are ordinal judgements, "
        "not measurements. A score of 5 is the best in the set for the criterion; it is not an absolute standard.",
        [
            ["Criterion", "1", "3", "5"],
            ["Stability", "Income is highly variable: project-based, seasonal or dependent on a single policy change; a single failure can remove most of the line", "Mixed: some recurring or contractual elements, but exposure to campaigns, seasons or platform terms", "Highly stable: recurring, contracted or multi-year revenue with predictable renewal, and limited exposure to a single decision-maker"],
            ["Margin", "Low contribution after direct costs, fees and fulfilment; cost rises with volume", "Moderate: meaningful contribution but material variable costs, fees or production load", "High: low marginal cost, ownership or subscription economics, and fees that do not scale linearly with effort"],
            ["Accessibility", "High fixed cost, specialist skills, legal clearance or significant audience requirement before first revenue", "Moderate: some capability or audience evidence is needed, but no substantial inventory or infrastructure", "Low barrier: can start with existing skills, a small audience and minimal fixed cost, with a clear path to the first sale"],
        ],
        [2.6, 4.9, 4.9, 4.6], font=7.0)

    e.h2("5.3 Weighting and sensitivity")
    e.p("The base weights are 45% stability, 30% margin and 25% accessibility. The rationale is that "
        "income variability is the binding constraint for most producers, especially at micro scale, "
        "followed by unit economics, followed by ease of entry. That is a normative choice. A producer "
        "funded by savings may weight margin more heavily; a producer with a short cash runway may "
        "weight accessibility more heavily. The report therefore reports three scenarios: base, equal "
        "weights and a margin-heavy case. A fourth stability-heavy scenario is reported in the table "
        "but not discussed in the text, to show that the ranking does not depend on the middle case.")
    e.p("Table 7 reports the results. The base score is the weighted sum of the three ratings. The "
        "equal-weight score uses one third per criterion. The margin-heavy score uses 30% stability, "
        "50% margin and 20% accessibility. The stability-heavy score uses 60%, 20% and 20%. The "
        "ranking is identical in all four scenarios: education and professional services first, "
        "direct membership second, brand advertising third, direct licensing fourth, live experiences "
        "fifth and merchandise sixth. The scores move, but the order does not. That is the meaningful "
        "result of a sensitivity test: it shows which conclusions are robust to the weighting choice "
        "and which are not. Here, the ordering is robust, although the distance between adjacent "
        "pathways is small for some pairs, so the order should be read as tiers rather than as precise ranks.")
    rows = [["Pathway", "Stability", "Margin", "Accessibility", "Base", "Equal", "Margin-heavy", "Stability-heavy"]]
    from matrix_cmx886evv047rkc2pdywkyj0j import score
    for name in ORDER:
        r = RATINGS[name]
        rows.append([name, r[0], r[1], r[2], f"{score(r, W_BASE):.2f}", f"{score(r, W_EQUAL):.2f}",
                     f"{score(r, W_MARGIN):.2f}", f"{score(r, {'stability': 0.60, 'margin': 0.20, 'accessibility': 0.20}):.2f}"])
    e.table("Table 7. Sensitivity of the pathway scores to weighting",
            "Source: author's calculation from the ratings in Table 6. Base weights: 45/30/25. Equal: 33.3 each. "
            "Margin-heavy: 30/50/20. Stability-heavy: 60/20/20. Scores are composite indices on a 1-5 scale; "
            "the ranking is unchanged across scenarios, but the gaps between adjacent pathways are small.",
            rows, [4.1, 1.8, 1.6, 2.2, 1.9, 1.9, 2.4, 2.8], font=7.0)

    e.fig("fig3_scores.png",
          "Figure 2. Pathway scores under base and equal weights",
          "Source: author's calculation from Table 6. The figure shows that the base weighting widens the "
          "advantage of high-stability pathways; the equal-weighting scenario narrows it but does not reverse the order.",
          width_cm=12.8)

    e.h2("5.4 Interpretation and limits")
    e.p("Education, training and professional services score highest because it combines high margin, "
        "relative stability and reasonable accessibility for producers who already hold the expertise. "
        "The score is not a recommendation that every producer should abandon content for services: it "
        "reflects the fact that the marginal cost of expertise is low and the buyer is accustomed to "
        "paying. Direct membership scores second because recurring revenue is more stable than campaign "
        "work and has low marginal cost, but its accessibility is limited by the need for an audience "
        "that values the offer and by churn. Brand advertising is third: accessible and moderately "
        "marginable, but project-based and exposed to discretionary budgets. Licensing is fourth: high "
        "margin when the rights are owned, but lumpy, legally demanding and dependent on a buyer "
        "pipeline. Live and merchandise score lowest on this rubric because they carry real delivery "
        "costs, seasonality and capacity constraints, even though they can be excellent for a producer "
        "with a dedicated fan base.")
    e.p("The limits matter more than the ranking. The rubric rates mechanisms in isolation; it does "
        "not model the interaction between pathways, the cost of the audience, or the producer's "
        "time. A producer can have a high-scoring pathway that is unaffordable because the fixed cost "
        "of entry exceeds their runway. The rubric also assumes a comparable starting point, which "
        "the segmentation in Section 4 explicitly rejects. Finally, the ratings are a single-rater "
        "appraisal. They are transparent and reproducible, but they are not independent judgements, "
        "and a different analyst with different evidence could shift a score by one point. The "
        "sensitivity analysis tests the weights, not the ratings. A robustness check with a second "
        "rater would strengthen the work; that is a natural next step.")

    e.h2("5.5 What would change the ranking")
    e.p("The ranking would change if churn were far higher than the network data suggest, if licensing "
        "were more predictable than the lumpy-pipeline description implies, or if brand retainers were "
        "longer than the project assumptions allow. None is likely to reverse the broad ordering, but "
        "any one could move a pathway by a tier. The matrix is a prior; the 12-cell matrix is the tool.")


def ch6(e):
    e.h1("6. Platform dependence, churn and the legal environment")
    e.h2("6.1 What platform dependence means")
    e.p("Platform dependence is the risk that a producer's ability to reach, monetise or administer "
        "their audience is controlled by a third party whose terms can change. The risk takes five "
        "forms: algorithmic distribution, revenue-share rules, programme eligibility, data and "
        "API access, and contractual lock-in. Each is distinct. A producer can keep their audience "
        "but lose distribution, or keep distribution but lose a revenue share. The strategic response "
        "is to own at least one direct channel and to avoid exclusive deals that prevent it. The "
        "response is not to abandon platforms, which remain essential discovery tools, but to treat "
        "them as rented infrastructure with a service charge.")
    e.p("The evidence in this report shows that platform terms do change. YouTube's Partner Program "
        "has evolved over two decades, with cumulative creator payments now reported above $100 billion "
        "over four years and more than 3 million channels. TikTok replaced its Creator Fund with a "
        "Creativity Program that pays differently for longer videos and has different eligibility "
        "rules. Twitch changed its revenue-share structure in 2023 and 2024, including a 60/40 split "
        "for streams with 100 or more active subscribers. These are examples of terms being adjusted "
        "in response to policy, competition and creator pressure. For a producer, the lesson is not "
        "that any one platform is unreliable but that any single-platform revenue plan has a policy "
        "horizon measured in months or years, not decades.")
    e.p("Data access is the underappreciated part of dependence. A producer who has never exported "
        "their audience data cannot easily migrate, and a producer who has no email list or community "
        "outside the platform is dependent in a way that is invisible in revenue reports. The "
        "practical test is simple: if the platform vanished tomorrow, what would the producer have? "
        "An answer of 'an audience I can contact' is a business; an answer of 'views' is a rent.")

    e.h2("6.2 Churn, payments and the cost of retention")
    e.p("Recurring revenue is not the same as stable revenue. Churn is the mechanism by which a "
        "subscription base erodes, and it has two components: voluntary cancellation and involuntary "
        "failure. Recurly's July 2026 network data report a median annual churn of 4.14% for digital "
        "media and entertainment, with 2.55% voluntary and 1.59% involuntary, so failed payments "
        "account for about 38.4% of churn in that vertical. Education subscriptions show the highest "
        "total churn at 4.99%, with 3.30% voluntary and 1.69% involuntary. Across all industries, "
        "about 65% of churn is voluntary and 35% involuntary, but the mix varies: digital media has "
        "the highest involuntary share, which means payment recovery and dunning are the highest-value "
        "levers for a creator subscription business. A producer who treats failed payments as a "
        "billing nuisance is leaving revenue on the table; a producer who treats them as a retention "
        "metric is doing acquisition with a different budget line.")
    e.p("The implication for portfolio design is that recurring revenue needs operational support. "
        "Billing, retries, pause options and clear communication are part of the product. Pausing can "
        "preserve relationships: the Recurly data note that pause usage rose sharply at merchants "
        "that offer it and that most subscribers who pause return. For a creator, a pause option may "
        "be cheaper than a cancellation, especially at year-end or during a production lull. The "
        "strategic point is that retention is a revenue line, not a customer-service task.")

    e.h2("6.3 Rights, contracts and transparency")
    e.p("Rights are the legal foundation of the licensing and merchandise pathways and a relevant "
        "constraint on the others. A producer who owns the copyright, trademark or other rights in "
        "their work can license it; a producer who works under a platform agreement may have granted "
        "broad rights that complicate a separate deal. Contracts should define scope, term, territory, "
        "exclusivity, sublicensing, attribution, indemnity and payment. For live events, the contract "
        "must cover cancellation, refunds, force majeure and safety. For merchandise, it must cover "
        "design ownership, quality, fulfilment and returns. The legal cost of getting these terms "
        "wrong can exceed the profit of the deal.")
    e.p("Transparency rules are changing. The EU Digital Services Act establishes obligations for "
        "very large online platforms and search engines, including transparency and reporting duties "
        "and researcher access, and it sits within a broader framework that affects how platforms "
        "recommend and monetise content. The UK Parliament's Culture, Media and Sport Committee "
        "published an inquiry into creator remuneration in 2024, reflecting concern about how value "
        "is distributed across platforms. These developments matter because they can change the "
        "information a producer has about payment, recommendation and audit. They do not, by "
        "themselves, guarantee a fair share, but they create a basis for evidence and scrutiny.")

    e.h2("6.4 Tax and cross-border considerations")
    e.p("Tax is part of the economics. In the United States, information-return thresholds and "
        "self-employment tax affect how creator income is reported and withheld. The Internal Revenue "
        "Service's guidance distinguishes between third-party settlement organization reports, such "
        "as 1099-K, and non-employee compensation reports, such as 1099-NEC, and the thresholds and "
        "effective dates have changed in recent years; producers should confirm the current rules "
        "with a tax professional rather than relying on a summary. Cross-border payments add "
        "withholding, currency conversion and value-added tax or goods and services tax questions. "
        "This report does not provide tax advice. It observes that compliance costs are a real "
        "deduction from net income and that a producer who expands across borders must budget for "
        "them before scaling, not after.")

    e.h2("6.5 Risk register")
    e.p("Table 8 consolidates the main risks by pathway. The indicators are the signals a producer "
        "can monitor: concentration, churn, payment failure, rights disputes, platform-policy change "
        "and cash-cycle length. The mitigations are generic because the appropriate response depends "
        "on the producer's circumstances. The point of the register is to make risk explicit before "
        "it becomes a cash problem.")
    e.table(
        "Table 8. Risk register by pathway",
        "Source: author's synthesis of the evidence in Sections 3, 5 and 6. Indicators are monitoring "
        "suggestions, not statistical forecasts. Mitigations are general and should be adapted to legal and tax advice.",
        [
            ["Pathway", "Principal risks", "Monitoring indicators", "Mitigations"],
            ["Brand advertising", "Campaign cancellation, exclusivity limits, slow payment, dependence on one agency", "Revenue concentration by client, days sales outstanding, renewal rate", "Retainers and multi-client pipelines; deposits; contract terms; rate card"],
            ["Membership", "Churn, payment failure, content fatigue, pricing resistance", "Monthly churn, involuntary share, retention by cohort, pause rate", "Dunning and retries; pause options; onboarding; value communication; annual plans"],
            ["Merchandise", "Inventory or obsolescence, shipping and returns, seasonality, fees", "Sell-through, return rate, gross margin per unit, cash conversion", "Pre-orders; print-on-demand; small batches; clear sizing and returns policy"],
            ["Licensing", "Deal slippage, rights gaps, scope disputes, sublicensing", "Pipeline value, time to signature, dispute count, renewal rate", "Rights audit; standard terms; clear metadata; escrow or milestone payments"],
            ["Live", "Perishable inventory, venue or weather failure, safety, refunds", "Fill rate, cost per attendee, refund rate, cancellation exposure", "Insurance; deposits; cancellation clauses; multiple venues; capacity planning"],
            ["Education and services", "Time constraints, client concentration, liability, completion", "Hours per client, revenue per hour, client concentration, completion and renewal", "Productisation; delegation; scope limits; insurance; proof and case studies"],
        ],
        [2.8, 4.4, 4.6, 5.2], font=7.0)

    e.h2("6.6 What this means for the portfolio")
    e.p("The risk analysis reinforces the portfolio logic. A single high-margin, highly variable "
        "pathway is a bet, not a portfolio. At least one line should be recurring or contracted, one "
        "low-marginal-cost, and one built on owned assets rather than platform access. Proportions "
        "depend on cash position and risk tolerance; the principle is stable: diversify the sources "
        "of cash, not just the labels. Three brand deals and no direct relationship diversify the "
        "calendar, not the risk.")