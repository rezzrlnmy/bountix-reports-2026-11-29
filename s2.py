"""Sections 3-6: price sensitivity, content library shifts, bundling, technical friction."""
from bx_streaming_kit import P, B, N, C, TBL, fig, body, small, h1, h2, h3, CW, INK, GREY
from reportlab.platypus import Spacer, PageBreak, Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm

def H1(t):
    return Paragraph(t, ParagraphStyle("h1x", parent=h1, spaceBefore=0))

def H2(t):
    return Paragraph(t, ParagraphStyle("h2x", parent=h2, spaceBefore=8))

def H3(t):
    return Paragraph(t, ParagraphStyle("h3x", parent=h3, spaceBefore=6))


def price():
    el = [H1("3. Price sensitivity: stated thresholds, observed actions, and elasticity")]
    el.append(H2("3.1 What consumers say they will do"))
    el.append(Paragraph(
        "The most direct evidence on price tolerance comes from Deloitte's 2024 Digital Media Trends "
        "survey of US consumers. 48% said they would cancel their favourite paid SVOD service if monthly "
        "prices rose by US$5. In the same survey, 40% had cancelled at least one paid SVOD service in "
        "the previous six months, down from 44% a year earlier, and 48% said they would cancel if the "
        "price rose by that amount \u2014 a stated tolerance that is both high and unstable. Deloitte "
        "also reported that 66% were frustrated when content they wanted had been removed, and 53% were "
        "frustrated by having to subscribe to multiple services to access what they wanted [9].",
        body))
    el.append(Paragraph(
        "The gap between stated and observed behaviour is the central measurement problem. A 48% "
        "intention to cancel a US$5 increase, applied to a base of, say, 240 million US subscriptions, "
        "implies 115 million cancellations if literally true \u2014 an implausible outcome that no platform "
        "experienced. The intention is best read as a statement of price sensitivity in the tail, not as a "
        "predicted cancellation count. It is also a point-in-time answer: respondents were not asked to "
        "distinguish a one-off increase from a permanent one, or a $5 increase on a $10 plan from the "
        "same increase on a $25 plan. Relative increase, not absolute increase, is the economically "
        "relevant variable.",
        body))
    el.append(H2("3.2 What price actions actually did"))
    el.append(Paragraph(
        "Across 2022\u20132024, major platforms raised prices at the same time as they were restructuring "
        "their offerings. Netflix raised its US Basic plan from US$9.99 to US$11.99 (about 20%) and Premium "
        "from US$19.99 to US$22.99 (about 15%) in October 2023, leaving the ad-supported plan at US$6.99 "
        "and Standard at US$15.49; Basic was closed to new subscribers [21]. Disney raised ad-free "
        "Disney+ from US$10.99 to US$13.99 and Hulu from US$14.99 to US$17.99 on 12 October 2024, its "
        "second increase in under a year, after losing about 12 million streaming subscribers in the "
        "quarter [22]. Spotify raised individual Premium from US$9.99 to US$10.99 in July 2023 and to "
        "US$11.99 in July 2024, a cumulative 20% increase, with Duo and Family rises that varied by plan "
        "[34][35].",
        body))
    el += TBL(
        "Table 3. Selected price actions, subscriber context and observed outcome",
        ["Action (market, date)", "Price change", "Subscriber context", "Observed outcome"],
        [
            ["Netflix US, Oct 2023", "Basic $9.99\u2192$11.99 (+20%); Premium $19.99\u2192$22.99 (+15%)",
             "247M subscribers; 8.8M net adds in Q3 2023 vs 2.4M a year earlier",
             "Adds rose sharply; ad-tier membership +70% in the quarter [21][40]"],
            ["Disney+ / Hulu US, 12 Oct 2024", "Disney+ ad-free $10.99\u2192$13.99 (+27%); Hulu $14.99\u2192$17.99 (+20%)",
             "~12M streaming subscribers lost in the quarter; 146.1M Disney+ paid subs in Q3 FY2024",
             "DTC loss narrowed to -$19M in Q3; further 0.7M Disney+ loss in Q1 2025 [22][23]"],
            ["Spotify US, Jul 2023 / Jul 2024", "Individual $9.99\u2192$10.99\u2192$11.99 (+20% cumulative)",
             "236M premium subs end-2023; 263M end-Q4 2024",
             "11M net adds in Q4 2024; ~2% monthly churn reported by Antenna [34]"],
            ["Disney+ UK, Mar 2024", "Premium \u00a3109.90/year (about £9.16/month)",
             "Price rise after Q4 2023 loss of 1.3M subscribers",
             "No public subscriber break-out; treated as inconclusive [22]"],
        ],
        [32 * mm, 42 * mm, 45 * mm, 47 * mm],
        note="Source: platform filings and press reporting as cited. 'Observed outcome' is not a causal estimate; "
             "other changes (ad tier, password-sharing rules, sport rights) moved simultaneously.",
        first_col_bold=True)
    el.append(Paragraph(
        "The pattern in Table 3 is not 'price hikes cause churn'. It is that price increases are absorbed "
        "when they are accompanied by a visible change in the offer \u2014 an ad tier, a bundled service, "
        "or a content promise \u2014 and are resisted when they are not. Netflix's October 2023 increase "
        "followed a quarter of unusually strong adds and a paid-sharing rollout; Disney's followed a loss "
        "of 12 million subscribers, which made the increase look defensive. Same mechanism, opposite "
        "framing, different elasticity.",
        body))
    el.append(H2("3.3 Elasticity estimates and what they imply"))
    el.append(Paragraph(
        "Two peer-reviewed or working-paper estimates provide the strongest quantitative anchors. A "
        "structural study using variation in tax treatment of subscriptions estimates a mean own-price "
        "elasticity of service subscriptions at -1.45, with Netflix at -0.94, and a willingness to pay "
        "for an individual title ranging from less than $0.01 to $7.81 per year [36]. A separate "
        "household-level study of online video and ISP bundles estimates television elasticities between "
        "-6.45 and -3.13, an internet-access elasticity of -0.99, and a 20% (US$38) fall in willingness "
        "to pay when online video is removed from a household's preferred bundle [37].",
        body))
    el.append(Paragraph(
        "These estimates differ by an order of magnitude because they measure different things. The first "
        "is a service-level elasticity across a market with substitutes and differentiated content; the "
        "second is a household-level elasticity that captures the value of the bundle as a whole. The "
        "practical reading for a platform is that a 10% price increase reduces demand by roughly 9\u201315% "
        "in the service-level case, but by much more when the service is a complement to a larger bundle "
        "or when the household's only video option. That is why the same increase produces different "
        "churn in a standalone service and in a carrier bundle.",
        body))
    el.append(Paragraph(
        "Switching costs sit underneath both estimates. Structural estimates for paid television put "
        "consumer switching costs at about $190 for cable and $240 for satellite in 1997 dollars, with "
        "roughly 80% of that value attributed to unobserved hassle costs rather than installation fees "
        "[38]. In streaming, the switching cost is lower in money but higher in attention: the cost is "
        "rebuilding a watchlist, re-downloading, and re-establishing a habit. That explains why "
        "low-price entry does not automatically produce high retention and why churn often peaks at the "
        "point where a household's content need is satisfied rather than when its budget is exhausted.",
        body))
    el.append(C(
        "Interpretation guardrail",
        "Elasticity is not a constant. Estimates from a period of rapid switching (2020\u20132021) will "
        "overstate short-run responsiveness in a saturated market, and estimates from a period of scarce "
        "content will understate the effect of a price rise when no substitute exists. Any single number "
        "should be quoted with its period, market and definition."))
    el.append(PageBreak())
    return el


def content():
    el = [H1("4. Content library shifts: cost avoidance, low demand, high sentiment")]
    el.append(H2("4.1 The economics of removing titles"))
    el.append(Paragraph(
        "Between 2022 and 2023, major services removed large numbers of titles to reduce amortization "
        "and impairment charges. Disney disclosed a US$1.5 billion impairment for content removed from "
        "its streaming platforms in 2023, within a range of $1.5\u20131.8 billion, and said about $400 "
        "million of further impairment was expected [24]. The removals included 76 titles across Disney+ "
        "and Hulu, including Willow, The Mysterious Benedict Society and Pistol, while Hulu sidelined "
        "Y: The Last Man and Dollface [26][27]. Across the industry, Disney recorded $3.84 billion in "
        "restructuring and impairment charges in 2023, including $2.58 billion in content impairments "
        "and $357 million in severance [25].",
        body))
    el.append(Paragraph(
        "The demand data are more reassuring to platforms than to viewers. Parrot Analytics found that "
        "the dozens of titles removed from Disney+ in the first quarter of 2023 represented only 1.9% "
        "of total Disney+ demand, against 1.3% for The Mandalorian; the corresponding Hulu removals "
        "accounted for 0.4% of Hulu demand [28]. Reelgood's comparison of the seven largest SVOD "
        "services found that only Amazon Prime Video's catalogue shrank between January 2021 and October "
        "2023, while Netflix, Peacock, Hulu, Max, Disney+ and Paramount+ had net library gains [27].",
        body))
    el += fig("figs_stream/fig4_content.png",
              "Figure 3. Share of platform demand represented by titles removed in Q1 2023, compared with a "
              "high-demand title in the same quarter. Demand index, not hours or revenue.")
    el.append(Paragraph(
        "A second data source quantifies the long tail. Of the more than 18,000 Netflix titles for which "
        "the company provided data in 2023, more than 3,800 (about 21%) recorded fewer than 150,000 hours "
        "of viewing over six months, against a global subscriber base of 238 million at the end of Q2 "
        "2023 [27]. Licensed series and films accounted for 45% of time spent on the service in the first "
        "half of 2023. Together these figures describe a library that is large, expensive and highly "
        "unevenly used: a small number of titles carry engagement, while a long tail carries cost.",
        body))
    el.append(H2("4.2 What consumers actually feel"))
    el.append(Paragraph(
        "Survey evidence points the other way. 44% of US streamers in one 2023 survey said they were "
        "cancelling because of a lack of interesting content, and 25% or more planned to cancel at least "
        "one subscription that year [17]. Deloitte reported that 66% of respondents were frustrated when "
        "content they wanted was removed from a service, and 53% were frustrated by having to subscribe "
        "to multiple services to access it [9]. Ofcom found that 22% agreed they spent too much money "
        "subscribing to video-on-demand services, and that among those who had unsubscribed, 24% cited "
        "price increases at Netflix and 27% cited the service being too expensive [12].",
        body))
    el.append(Paragraph(
        "The reconciliation is that content removal rarely removes the titles a household watches most. "
        "It removes titles that are salient in marketing, in awards conversation, or in a subscriber's "
        "memory of why they joined. The measured effect on demand is small; the measured effect on "
        "perceived value is not. This is why the same content decision can be efficient for the platform's "
        "cost base and corrosive for its retention rate over a longer horizon, and why the two should be "
        "modelled separately rather than netted out.",
        body))
    el.append(H2("4.3 Content, sport and the substitution effect"))
    el.append(Paragraph(
        "Live sport is the exception that proves the rule. In Germany, 1 in 4 new SVoD subscriptions in "
        "Q1 2023 was attributed to sport, with football the driver, and the average household needed "
        "multiple services to access all top-tier football content [30]. Sport content therefore raises "
        "both subscription and stacking, but it also raises the price of the bundle and the likelihood "
        "that a household will pay for a service it uses only on match days. For churn analysis, sport "
        "is a seasonal retention shock: it can mask a weak catalogue for two months and then expose it "
        "in the off-season.",
        body))
    el.append(PageBreak())
    return el


def bundling():
    el = [H1("5. Bundling: the strongest measured retention lever")]
    el.append(H2("5.1 The bundle effect in six months"))
    el.append(Paragraph(
        "Ampere's analysis of US sign-ups in the first half of 2024 found a six-month churn rate of "
        "43% for households taking standalone Disney+ and 19% for those taking the Disney+/Hulu/ESPN+ "
        "bundle \u2014 a 59% relative reduction in churn within twelve months for bundle subscribers "
        "[5][6]. The comparison is observational and confounded by who chooses a bundle, but the size "
        "of the difference is large enough to be operationally meaningful, and it is consistent with "
        "the broader finding that bundle subscribers are less likely to cancel than standalone subscribers.",
        body))
    el += fig("figs_stream/fig3_bundle.png",
              "Figure 4. Six-month churn by subscription configuration, US sign-ups in H1 2024. Observational "
              "comparison; selection into bundling is not controlled.")
    el.append(Paragraph(
        "Bundling works through three channels. It raises the cost of leaving, because cancelling one "
        "service would forfeit access to the others. It increases usage, because more content is "
        "available without an additional decision. And it changes the reference price: a household "
        "paying a combined amount for three services perceives each as cheaper than a standalone service "
        "at the same total cost. The third channel is the one that matters most for price sensitivity, "
        "because it lowers the perceived marginal price of the content a household already watches.",
        body))
    el.append(H2("5.2 Stacking, returners and the new customer illusion"))
    el.append(Paragraph(
        "The bundling effect is occurring inside a market that is already heavily stacked. Ampere reports "
        "US subscription over-the-top stacking rising from 4.3 services per heavy user in 2022 to 4.4 in "
        "2023 and 4.5 in both 2024 and 2025, while in the UK about half of new Netflix sign-ups in 2024 "
        "were re-subscribers [6]. In the first half of 2024, 38% of Netflix UK sign-ups were "
        "re-subscribers, and 57% of that group churned and resubscribed again by the end of the year [6]. "
        "About 32% of Hulu subscribers had bundled with Disney+ [7].",
        body))
    el += fig("figs_stream/fig5_stack.png",
              "Figure 5. Average number of subscription services per heavy user, 2022\u20132025. "
              "Heavy-user average, not market mean; estimates from Ampere Analysis.")
    el.append(Paragraph(
        "The 'new customer' framing is therefore misleading for forecasting. If half of gross additions "
        "are returners, then a marketing programme that counts them as new will overstate growth and "
        "understate the cost of re-acquisition. It also means that the relevant question for retention "
        "is not 'how do we stop the first cancellation' but 'how do we stop the second and third', "
        "because the second cancellation is where the lifetime value is lost.",
        body))
    el.append(H2("5.3 Ad-supported tiers and hybrid bundles"))
    el.append(Paragraph(
        "Ad-supported tiers function as a retention instrument as well as a revenue one. Netflix's "
        "ad-supported membership grew 70% in Q3 2023, below the prior estimate of 150%, and the tier "
        "was used to absorb price-sensitive households after the October 2023 increases [40]. In "
        "Australia, 22% of those who accessed Netflix or Binge at home used an ad-supported subscription "
        "in 2023, rising to 29% among those over 55 [32]. The ad tier is not a pure substitute for "
        "subscription revenue: it lowers the effective price per hour of viewing and may increase total "
        "usage, which is why its effect on churn depends on whether the household was previously a "
        "light or heavy viewer.",
        body))
    el.append(Paragraph(
        "Carrier and broadband bundles are the other major channel. A service included with internet or "
        "mobile reduces churn because cancellation requires a second decision and often a renegotiation "
        "of the primary contract. The trade-off is that the platform then has less direct visibility of "
        "churn, weaker pricing power, and a partner who may prioritise the bundle's aggregate margin "
        "over the service's. For a report on churn drivers, carrier bundles are best treated as a "
        "structural confounder: they lower observed churn and simultaneously make the observed churn "
        "less informative about the service itself.",
        body))
    el.append(PageBreak())
    return el


def friction():
    el = [H1("6. Technical friction: a threshold effect disguised as a preference")]
    el.append(H2("6.1 What viewers report"))
    el.append(Paragraph(
        "In a 2026 viewer study of live sports streaming, slowness, buffering or delays were the most "
        "cited frustration (83%), ahead of poor video quality or glitches (82%), seeing the same ad too "
        "many times (77%), too many ads in general (71%) and abrupt cuts or choppy transitions around "
        "ad breaks (68%) [20]. The same study found that technical disruptions made three times as many "
        "viewers rate ads as intrusive, and that 7\u20138% more viewers fixated on ads when the stream "
        "was uninterrupted [20]. These are perceptions, not measured viewing loss, but they establish "
        "the direction and relative importance of the friction drivers.",
        body))
    el.append(H2("6.2 Measured loss and abandonment thresholds"))
    el.append(Paragraph(
        "Engineering and industry research gives the impact side of the equation. One widely cited "
        "analysis estimates that a rebuffering ratio below 1% (the percentage of viewing time spent "
        "waiting rather than watching) corresponds to about 2.9 billion viewing hours lost to buffering "
        "in a quarter; that 39.6% of streaming ads failed to load in a third quarter of 2019; and that "
        "a five-second pre-roll delay was associated with 13.6% of viewers abandoning the stream [19]. "
        "These figures are dated and based on different service categories, but they establish that "
        "friction has a measurable revenue cost and that the relationship is non-linear: small increases "
        "in rebuffering can produce disproportionate abandonment once a threshold is crossed.",
        body))
    el.append(Paragraph(
        "Ofcom's 2023 resilience research asked households how many failures per year they would accept "
        "for services including Netflix, and its complaints research recorded video buffering and bandwidth "
        "issues among the practical difficulties customers described when complaining to providers "
        "[15][16]. The regulatory relevance is that 'acceptable failure' is a policy variable, not only "
        "a product one: a service that meets an implicit expectation of reliability can still be perceived "
        "as failing if its failures are visible at moments of high engagement, such as live sport or "
        "season finales.",
        body))
    el.append(H2("6.3 Friction as trigger, not cause"))
    el.append(Paragraph(
        "The evidence does not support a simple causal story in which buffering causes cancellation. "
        "Most cancellations are planned or opportunistic: a household rotates services, waits for a "
        "season, or responds to a price change. Friction matters at the margins, in three specific ways. "
        "First, it lowers the perceived value of a service that is already marginal, making a price-based "
        "decision easier. Second, it converts a one-off problem into a credibility problem, because a "
        "consumer who has been burned once is more likely to cancel at the next renewal. Third, it "
        "interacts with payment: failed payments and card updates are a common, largely invisible source "
        "of involuntary churn that is routinely misclassified as voluntary.",
        body))
    el.append(Spacer(1, 2))
    el += TBL(
        "Table 4. Technical friction: mechanism, observed signal and plausible churn channel",
        ["Friction", "Observed signal", "Plausible churn channel", "Confidence"],
        [
            ["Buffering / slow start", "83% rank it top frustration; 2.9bn hours lost at <1% rebuffering per quarter",
             "Value perception; immediate abandonment during live content", "Moderate\u2013high"],
            ["Video quality / glitches", "82% cite poor quality or glitches; 3x ad-intrusiveness rating when faults occur",
             "Credibility; downgrade or switch to a simpler service", "Moderate"],
            ["Ad delivery failure", "39.6% of streaming ads failed to load in Q3 2019",
             "Revenue loss and advertiser pressure, indirect consumer effect", "Low\u2013moderate (dated)"],
            ["Payment / account failure", "Not quantified in the sources reviewed",
             "Involuntary churn; misclassified as voluntary exit", "Low (evidence gap)"],
            ["App / navigation difficulty", "Qualitative complaints about navigation and rewind/seek behaviour",
             "Lower discovery; reduced engagement; perceived poor value", "Low\u2013moderate"],
        ],
        [30 * mm, 48 * mm, 58 * mm, 30 * mm],
        note="Source: author's synthesis of [15][16][19][20]. Confidence is the author's judgement about the "
             "quality and recency of evidence, not a statistical interval.",
        first_col_bold=True))
    el.append(Paragraph(
        "The practical implication is that friction should be measured at the session level and linked to "
        "renewal decisions, not reported only as an app-store rating. A service can have a stable average "
        "buffering ratio and still lose a meaningful share of hours to a small number of very bad sessions. "
        "That distribution, rather than the mean, is the likely driver of the minority of consumers who "
        "say they will leave.",
        body))
    el.append(PageBreak())
    return el