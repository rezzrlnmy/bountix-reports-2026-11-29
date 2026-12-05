"""Chapter 3: the monetisation pathway set."""
from build_cmx886evv047rkc2pdywkyj0j import E
from matrix_cmx886evv047rkc2pdywkyj0j import matrix, W_BASE, W_EQUAL, W_MARGIN


def ch3(e):
    e.h1("3. The monetisation pathway set")
    e.h2("3.1 Why six pathways and not one list")
    e.p("A usable pathway set must separate what is sold from how it is paid for. A producer can sell "
        "advertiser attention, a subscription, a physical object, a right, a seat at an event or an "
        "hour of expertise. These have different cost structures, different contract forms and "
        "different failure modes. Collapsing them into 'monetisation' obscures the only question that "
        "matters operationally: what must the producer build, and what must they risk, to make the "
        "revenue line work?")
    e.p("The six pathways below are exhaustive for practical purposes at the level of independent "
        "production. They overlap. A brand campaign can include merch; a live event can be ticketed "
        "and streamed; a course can include a community. Overlap is a feature, not a flaw, because "
        "portfolios are built by combining adjacent paths. The report therefore describes each path "
        "on its own and then shows how the paths interact in Section 4 and Section 7.")
    e.p("Table 2 is the descriptive matrix: what is sold, the pricing basis, the typical buyer, the "
        "dominant delivery cost and the main platform dependency. Table 3 is the comparative matrix "
        "with the rubric scores and the three weighting scenarios. The methodology for the scores, "
        "including the anchors and the sensitivity tests, is set out in Section 5 and Annex A. The "
        "scores are the author's structured appraisal of the evidence in this report; they are not "
        "measured earnings data and should not be quoted as such.")

    rows = [
        ["Pathway", "What is sold", "Pricing basis", "Typical buyer", "Dominant delivery cost", "Main platform dependency"],
        ["Brand advertising and sponsored content", "Attention, placement or a named association", "CPM, CPC, CPV, flat fee, retainer, performance bonus",
         "Brands, agencies, media buyers", "Production, talent, media or placement costs, agency commission", "Algorithmic distribution and platform ad rules"],
        ["Direct membership and subscriptions", "Ongoing access, community, content or support", "Monthly or annual subscription, tiers, paywall",
         "Existing audience, superfans, professionals", "Content production, community moderation, billing and customer support", "Payment processing and platform terms"],
        ["Merchandise and pre-sold goods", "Physical or digital goods, often tied to a theme or event", "Unit price, pre-order deposit, limited-edition pricing",
         "Fans, collectors, event attendees", "Product design, inventory or print-on-demand, shipping, returns, taxes", "Fulfilment partners and marketplace or platform rules"],
        ["Direct licensing and rights", "Use of footage, music, images, formats or characters in a defined context",
         "License fee, revenue share, buyout, territory or term limits", "Media, brands, publishers, platforms, education providers",
         "Rights clearance, legal review, metadata, distribution", "Rights-holder rules and platform licensing policies"],
        ["Live experiences and events", "A shared real-time or recorded experience, workshop, tour or performance",
         "Ticket price, pass, commission, sponsorship, VIP tiers", "Fans, local audiences, corporate clients, students",
         "Venue, production, travel, staffing, insurance, refunds", "Ticketing platforms and venue availability"],
        ["Education, training and professional services", "Instruction, certification, consulting, advice or curated expertise",
         "Course fee, cohort price, day rate, retainer, licence", "Learners, employers, professionals, institutions",
         "Preparation, delivery, assessment, accreditation, support", "Credentialing rules and platform or employer requirements"],
    ]
    e.table("Table 2. Pathway mechanics: what is sold and how it is paid for",
            "Sources: IAB (2025); Patreon (2024); Kickstarter PBC (2023); Strauss, Yang and Mazzucato (2025); "
            "Pollstar (2024); Live Nation Entertainment (2025); MBO Partners (2024). Cost descriptions are "
            "general structural categories, not quoted prices.",
            rows, [2.9, 3.0, 3.2, 2.8, 3.2, 3.9], font=6.9)

    e.h2("3.2 Brand advertising and sponsored content")
    e.p("Brand advertising is the oldest pathway and still the largest single source of cash for many "
        "mid-scale creators. The mechanism is straightforward: a producer sells access to an audience, "
        "a context or an association. The price can be set by the media (cost per mille, cost per click, "
        "cost per view), by the creator (flat fee, retainer, performance bonus) or by a mix. The "
        "IAB (2025) reports that US creator advertising spend reached about $29.5 billion in 2024 and is "
        "projected at $37.1 billion in 2025 and $43.9 billion in 2026, with 2021 spend at about $13.9 "
        "billion. The same report finds that nearly half of brand buyers consider a creator a must-buy "
        "and that identifying the right creator is a top challenge, while three in four say they are "
        "using or planning to use AI in creative work. Those findings matter for producers because they "
        "describe a buyer market that is growing but increasingly interested in measurement, fit and "
        "efficiency rather than raw reach alone.")
    e.p("The economics for the producer are usually less attractive than the headline fee suggests. "
        "A sponsored segment may be priced against a CPM that assumes a defined audience, but the "
        "producer bears production, editing, strategy and sometimes media or placement costs. Agencies "
        "often take a commission, and contracts may include exclusivity, approval rights, usage "
        "limitations and payment terms of 30 to 90 days. The pathway is therefore accessible in the "
        "sense that it requires no product and no inventory, but it is not low-effort: it requires a "
        "rate card, a media kit, case studies and the ability to sell. It is also cyclical. Brand "
        "budgets are discretionary and can be cut in a downturn; a single cancelled campaign can wipe "
        "out a quarter's income. The stability rating reflects that combination: moderate for "
        "retainers and multi-agency relationships, low for one-off project work.")
    e.p("The pathway rewards producers who can demonstrate audience quality rather than audience size. "
        "A creator with a narrow but high-intent professional audience can command a higher effective "
        "rate than a creator with a broad, low-intent audience, because the buyer is buying a "
        "decision, not an impression. This is one reason the report treats professional-knowledge "
        "creators differently from general-entertainment creators: the same fee can represent a very "
        "different cost of customer acquisition and a very different follow-on value.")

    e.h2("3.3 Direct membership and subscriptions")
    e.p("Membership converts a subset of the audience into recurring payers. The product is usually a "
        "bundle: access to content, a community, direct interaction, early release or a status signal. "
        "The platform or producer sets a monthly or annual price, often with tiers. Patreon reports "
        "more than 25 million paid memberships across more than 300,000 creators, more than 10 million "
        "paying fans and more than 100 million free memberships, with more than $2 billion flowing to "
        "creators annually and more than $10 billion cumulative since 2013. Those are company-reported "
        "figures and should be read as scale markers, not as a typical creator's income: the median "
        "membership is far below the average payout, and the platform's own counts mix free and paid "
        "relationships. Substack reports a different model around subscriptions to publications, with "
        "independent estimates of about $45 million in annual recurring revenue by mid-2025, about $37 "
        "million for 2024 and about $30 million for 2023, on a roughly 10% platform take. That is a "
        "small platform revenue base relative to the value of the writing it supports, which is why "
        "platform take is a negotiation rather than a market given.")
    e.p("The economics of membership are dominated by three variables: conversion rate, churn and price. "
        "Conversion is the share of the audience that pays; churn is the share of subscribers who stop "
        "in a period. Recurly's July 2026 network data put median annual churn at 4.14% for digital "
        "media and entertainment, split between 2.55% voluntary and 1.59% involuntary, meaning that "
        "failed payments account for about 38.4% of churn in that vertical. Education subscriptions "
        "showed the highest total churn at 4.99%, with 3.30% voluntary. These are median network "
        "figures, not creator-level data, and they exclude voluntary pauses; but they establish that "
        "even healthy subscription businesses lose a meaningful fraction of their base every year, "
        "and that payment recovery is a revenue issue, not a back-office detail. For a creator, a "
        "1,000-member paid community with a 4% monthly-ish attrition rate and a $5 price point is a "
        "different business from one with 1,000 members at 1% attrition, even though the top-line "
        "looks similar for a while.")
    e.p("Membership is relatively stable because revenue repeats and because the producer controls the "
        "offer. It is not fully stable: content fatigue, price increases and platform changes all "
        "affect retention. Accessibility is moderate because the producer needs an audience that "
        "already values the content and a billing and support process that can be run at small scale. "
        "The path is most attractive when the audience is close to the producer and the value is "
        "recognised without explanation: professional communities, hobbyist knowledge niches and "
        "serial creators with a clear promise. It is less attractive for broad-entertainment "
        "creators whose audience is casual and dispersed, where conversion is low and the cost of "
        "acquisition is high.")

    e.h2("3.4 Merchandise and pre-sold goods")
    e.p("Merchandise converts a fandom into a product. The model ranges from print-on-demand "
        "apparel and accessories, where the producer holds little or no inventory, to limited drops "
        "with pre-orders and controlled distribution. Pre-selling is the more useful evidence tool: "
        "it converts demand into cash before production and reduces the risk of unsold stock. "
        "Kickstarter's 2023 benefit statement reports 19,392 projects funded, 2,596,632 backers and "
        "$716,590,779 pledged, with a 54.9% success rate. That is a crowdfunding market, not a "
        "merchandise market, but it demonstrates both the scale of pre-sold creative demand and the "
        "base rate: a little under half of projects fail to fund. A producer treating a merch line "
        "as guaranteed demand should treat that failure rate as the relevant prior.")
    e.p("The cost structure is unforgiving. Direct costs include product, print, packaging, shipping, "
        "payment processing, returns, duties and platform or marketplace fees. Fulfilment is a "
        "fixed-or-variable hybrid: print-on-demand lowers inventory risk but raises unit cost and "
        "limits margin; bulk inventory improves unit cost but creates cash and obsolescence risk. "
        "Seasonality is real: gift and event periods can carry a large share of annual volume. The "
        "stability rating is therefore low, and accessibility is low at meaningful scale because "
        "design, production, logistics and customer service all require capability that a micro-"
        "creator may not have. The pathway can still be high-margin per unit if the producer owns "
        "the design and the audience is genuinely fan-motivated; the issue is the fixed and variable "
        "cost base, not the concept. It is also the pathway most exposed to platform or marketplace "
        "policy changes, because discovery and fulfilment often sit outside the producer's control.")

    e.h2("3.5 Direct licensing and rights")
    e.p("Licensing is the sale of permission to use an asset in a defined context: footage in a "
        "film, music in an advertisement, images in a textbook, a format in another market, a "
        "character in a product. The asset must be owned or controlled, and the contract must define "
        "territory, term, media, exclusivity, sublicensing and payment. When the producer owns the "
        "rights, margin can be high because the marginal cost of another license is low. When the "
        "producer does not own the rights, the pathway is a distribution of someone else's asset and "
        "the economics belong to the rights holder. The distinction is the single most important "
        "legal point in this chapter.")
    e.p("Licensing is lumpy. A single license can be large or small, and the pipeline is uncertain: "
        "negotiations take time, buyers are few and deals can fall through. The stability rating is "
        "low for individual deals, though a portfolio of licenses across media and territories can "
        "be more predictable. Accessibility is low because it requires rights clearance, legal "
        "review, metadata and a buyer pipeline; the fixed cost is professional and the error cost "
        "is high. The pathway is nonetheless strategically important because it is one of the few "
        "ways to convert an asset into revenue without consuming the producer's ongoing attention. "
        "For creators whose work is visual, musical or narrative, licensing can be the difference "
        "between a hobby and a business, but only if the rights are documented from the beginning. "
        "A contract signed after a product exists is a different instrument from one signed before.")

    e.h2("3.6 Live experiences and events")
    e.p("Live experiences sell a shared moment: a concert, a meetup, a workshop, a tour, a paid "
        "stream or an event with an audience. The demand is real and the price can be high. Pollstar's "
        "2024 year-end analysis reports that the top 100 worldwide tours grossed $9.5 billion, up "
        "3.62% on 2023, with 69.9 million tickets and an average ticket price of $135.92. Live "
        "Nation's 2024 Form 10-K reports $23.16 billion of consolidated revenue, 151 million fans, "
        "54,687 events and 637.7 million tickets sold through its systems. Those are large-scale "
        "figures dominated by established touring artists and corporate ticketing; they are not a "
        "snapshot of independent creators. A small producer's live event is a local, capacity-limited "
        "business with its own cost curve.")
    e.p("Live is perishable: an unsold seat is lost revenue, unlike inventory that can be stored. "
        "The cost base includes venue, production, travel, staffing, insurance, ticketing fees and "
        "refunds, and it can be dominated by fixed costs. That makes live high-risk at small scale "
        "and more efficient at scale, because the fixed cost is spread over more attendees. "
        "Accessibility is moderate for workshops and local shows and low for touring. Stability is "
        "low to moderate: a single event is a single point of failure, but a recurring event series "
        "can build a rhythm. The pathway also creates content and community value that can feed other "
        "pathways, which is why it often appears in portfolios even when its direct margin is thin.")

    e.h2("3.7 Education, training and professional services")
    e.p("Education and professional services sell knowledge and expertise. The product can be a self-paced "
        "course, a cohort programme, a workshop, a consultation, a retainer or a certification. The "
        "economics differ by form: courses have high development cost and near-zero marginal cost, "
        "while services have high time cost and near-zero marginal cost per additional client only if "
        "the producer can delegate or systematise. The World Economic Forum's Future of Jobs Report "
        "2025 frames the demand side: employers continue to invest in reskilling and in skills that "
        "are hard to automate, which supports demand for credible instruction and expert advice, "
        "though the report is about labour markets broadly and does not measure creator income.")
    e.p("This pathway scores highest on the rubric because it combines high margin, relative stability "
        "and reasonable accessibility for producers who already have the expertise. The caveats are "
        "serious. Time is the scarce input: a producer can only sell so many hours, and the revenue "
        "ceiling is close to the hourly rate multiplied by available capacity unless the offer is "
        "productised or delegated. Liability and credentialing vary by market and by field; advice "
        "in health, finance or law carries regulatory constraints that a general creative tutorial "
        "does not. Churn in education subscriptions is the highest of the verticals in Recurly's "
        "data at 4.99%, which suggests that learning products must demonstrate sustained value, not "
        "just initial interest. The pathway is also the most dependent on reputation: a strong "
        "portfolio of proof can support premium pricing, while a weak one pushes the producer into "
        "commodity pricing.")

    e.h2("3.8 Platform revenue sharing as distribution, not a business model")
    e.p("Platform revenue sharing deserves its own section because it is the arrangement most producers "
        "first encounter and the one most often mistaken for a complete business model. YouTube reports "
        "that it has paid more than $70 billion to creators, artists and media companies between 2021 "
        "and 2023, and that it has paid more than $100 billion over the last four years, with more "
        "than 3 million channels and 500,000 new channels created in three years. Those are "
        "platform-reported totals across a very large base; they say nothing about the median creator. "
        "The YouTube Partner Program's revenue pools are split among advertising, subscription and "
        "shopping revenue, and the share a creator receives depends on the revenue type, the audience "
        "location and the programme terms. TikTok moved from a Creator Fund to a Creativity Program "
        "in 2023, with eligibility thresholds and payout rules that reward longer videos and higher "
        "view counts; Twitch changed its rate structure in 2023 and 2024, including a 60/40 split "
        "for streams with 100 or more active subscribers. These are examples of how the platform sets "
        "the terms, not evidence that any one arrangement is suitable for any creator.")
    e.p("The strategic point is that platform revenue is a share of a platform-defined pool. It is "
        "useful for discovery and for early feedback, and it can be a meaningful line item at scale. "
        "It is a poor foundation for a producer who wants to control price, own the customer "
        "relationship or plan multi-year income. The remedy is not to leave the platform but to add "
        "a direct relationship and a diversified revenue base, so that the platform remains a "
        "distribution channel rather than the entire business.")

    e.h2("3.9 What determines which pathway fits")
    e.p("Five factors determine fit: the audience's existing intent (do they already pay for this "
        "outcome?), the asset's reproducibility (can it be sold again without the producer's time?), "
        "the cost to deliver (what must be built before the first sale?), the contract length (how "
        "much of the revenue is committed in advance?) and the producer's risk capacity (can they "
        "absorb a failed launch or a cancelled campaign?). These factors explain why the same pathway "
        "can be excellent for one creator and poor for another. They also explain why the report "
        "rates pathways rather than producers: the rating is a property of the mechanism, and the "
        "segment matrix is where the fit is assessed.")
    e.p("Table 3 sets out the comparative matrix. The base weights are 45% stability, 30% margin and "
        "25% accessibility. Education and professional services score 4.30, direct membership 3.75, "
        "brand advertising 2.80, direct licensing 2.60, live experiences 2.25 and merchandise 2.00. "
        "The equal-weight and margin-heavy scenarios preserve the order. That robustness is the "
        "main defence against the charge that the weights were chosen to produce a preferred answer. "
        "What the matrix does not do is tell a specific creator what to do; that requires the "
        "segment analysis and the documented cases that follow.")
    e.table(
        "Table 3. Comparative assessment of the six monetisation pathways",
        "Source: author's structured appraisal of the evidence in this report; ratings are 1 (weakest) to "
        "5 (strongest) on the anchors in Annex A. Base weights: stability 45%, margin 30%, accessibility 25%. "
        "Equal weights: 33.3% each. Margin-heavy weights: stability 30%, margin 50%, accessibility 20%. "
        "Scores are composite indices, not earnings predictions.",
        [["Pathway", "Stability", "Margin", "Accessibility", "Base score", "Equal-weight score", "Margin-heavy score"]]
        + [[r[0], r[1], r[2], r[3], f"{r[4]:.2f}", f"{r[5]:.2f}", f"{r[6]:.2f}"] for r in matrix()],
        [4.6, 2.1, 1.9, 2.4, 2.3, 2.8, 2.9], font=7.2)
    e.p("Two reading notes are essential. First, stability is rated for the revenue line in isolation, "
        "not for the producer's overall income; a volatile brand line can be a deliberate supplement "
        "to a stable membership base. Second, accessibility is rated for a producer starting from a "
        "small audience and no dedicated staff. A mid-scale producer may find merchandise easier to "
        "start than licensing, and a macro operator may find licensing easy because of legal and "
        "deal-flow capacity. The ratings are therefore starting points for a fit assessment, not "
        "universal ranks.")