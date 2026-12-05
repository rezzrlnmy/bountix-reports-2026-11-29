from report_kit import P, B, N, C, TBL, h1, h2, h3

BLOCKS = [
P("3. The scale baseline and the measurement problem", h1),

P("3.1 What the counts show", h2),

P("The first task is to establish how large CSA is in the relevant high-income markets. The honest answer is that there is no single count. Official statistics use different questions, different reference years and different respondent bases, and the differences are large enough to change the story. Table 1 sets the main counts side by side and flags the definitional issues."),

TBL(
"Table 1. Selected CSA scale counts, 2012-2022. Sources are not directly comparable; see the notes below the table.",
["Geography and source", "Count", "Economic indicator", "Definition and caveat"],
[
["United States, 2012 Census of Agriculture", "12,617 farms", "Not reported here", "Operations marketing through a CSA arrangement; census reference year 2012."],
["United States, 2015 Local Food Marketing Practices Survey", "7,398 farms", "USD 226 million; about 7 percent of USD 3 billion in direct-to-consumer sales", "CSA-arranged direct sales; survey of direct-to-consumer farms."],
["United States, 2020 Local Food Marketing Practices Survey", "7,244 farms", "USD 225 million; 7.75 percent of USD 2.9 billion", "Same survey series; slightly fewer operations and similar revenue."],
["United States, 2022 Census of Agriculture", "30,332 farms reporting a CSA arrangement; 116,617 direct-to-consumer farms", "USD 17.5 billion in direct-marketing food sales; DTC CSA sales remained broadly flat after inflation from 2017", "Broader census item covering CSA arrangements; not comparable with the survey counts."],
["Europe, 2015 CSA for Europe census (Urgenci)", "2,776 CSAs", "472,055 people fed", "Narrow definition of CSA across 22 countries; including closely related initiatives raises the estimate to about 6,300 initiatives and one million eaters."],
["Australia and Aotearoa New Zealand, 2018 survey", "28 responding CSAs of 36 identified", "Median 26 members; range 3-135", "Self-described CSAs that exchange produce directly with eaters; preliminary descriptive results."],
],
[42 * 28.35, 30 * 28.35, 45 * 28.35, 53 * 28.35],
font=7.4,
),

P("The US counts are the clearest illustration of the problem. The 2012 census counted 12,617 farms marketing through CSA. The 2015 and 2020 surveys counted 7,398 and 7,244 farms respectively, with revenue essentially unchanged at about USD 225-226 million (USDA NASS, 2014, 2015, 2020). Then the 2022 census reported 30,332 farms marketing through a CSA arrangement, alongside 116,617 direct-to-consumer farms and USD 17.5 billion in direct-marketing food sales (USDA NASS, 2024). The USDA Economic Research Service notes that direct-to-consumer sales through farmers markets, on-farm stores and stands, u-pick operations, CSA and online marketplaces remained consistent with 2017 after adjusting for inflation, while the number of operations selling directly to consumers fell by 10.3 percent (USDA ERS, 2024). In other words, the 2022 CSA count is not evidence of a tripling of CSA farms; it is evidence of a different measurement instrument covering a wider set of operations."),

P("The Europe-wide figure is older but structurally similar. The 2015 CSA for Europe census counted 2,776 CSAs feeding 472,055 people across 22 countries, using a narrow definition (European CSA Research Group, 2016). Adding closely related initiatives such as French Jardins de Cocagne and Italian GAS produces about 6,300 initiatives and one million eaters. The spread between the narrow and broad counts is a reminder that 'CSA' is a family of practices, not a single institutional form. It also means that any claim about European CSA growth needs to state which count is being used."),

P("The Australia and New Zealand survey is the smallest and most detailed local picture. Thirty-six CSAs were identified from the national network and internet searches; 28 responded, a 78 percent response rate. Members ranged from 3 to 135, with a median of 26 (Wilkes, 2019). That distribution is central to the scalability argument: the typical operation in this sample is a small, single-farm or small-group venture, not a regional network. Growth from 26 to 100 members is a fourfold increase in member commitment, not a marginal expansion."),

P("3.2 Why the counts disagree", h2),

P("Four factors explain most of the divergence. The first is the unit of analysis: a farm, a marketing arrangement, a membership household or a consumer. The second is the reference period: a season, a calendar year or a point in time. The third is the respondent base: a census of all farms, a survey of direct-to-consumer farms, or a network membership list. The fourth is the definition of CSA itself, especially whether advance payment is required and whether shared risk is explicit."),

P("These are not minor technicalities. A farm that offers a weekly box at the farmers market without advance payment is a direct-marketing operation, not a CSA under most definitions. A platform that pre-sells shares across several farms is a CSA under a platform definition but may not appear in a farm census. A cooperative that aggregates shares from 20 growers may count as one CSA, twenty CSAs or one member network depending on the source. When comparing countries, the report therefore uses counts only as orders of magnitude and focuses on structure - member counts, season length, delivery density and revenue per operation - where the evidence is more comparable."),

P("3.3 The shape of the affluent market", h2),

P("The brief's focus on high-income urban and suburban markets is not incidental. CSA is often assumed to be a rural or peri-urban model, but its customers are disproportionately urban and suburban, and its farms are often close enough to support drop-off points. The English survey evidence shows that short food supply chains are no longer confined to rural areas; they include urban and peri-urban operations (Maye et al., 2025). The Australian case shows small farms serving families in regional and suburban locations, with subscriptions of six to 12 months (ABC News, 2023). The US cost-offset study drew participants from rural and micropolitan communities as well as urban ones (Hanson et al., 2022)."),

P("Three features shape the affluent-market version of CSA. First, land is scarce and expensive near dense populations, so farms rely on adjacent leases, rooftop or peri-urban sites, and partnerships with other producers. Second, labour is scarce and expensive, which favours mechanisation, pre-chopped shares and efficient packing lines - all of which raise fixed costs. Third, consumers are mobile and time-poor, so delivery and drop-off convenience are part of the product, not an add-on. These features do not make CSA unviable in cities; they change the cost structure and the scale threshold."),

P("3.4 The scale ceiling and the density problem", h2),

P("A useful way to think about the ceiling is the route, not the farm. If an operation serves 26 members across a single drop-off point, the fixed cost of that point is spread over 26 households. If it adds a second point, it must either add members there or accept a lower contribution per member. If it adds a third, the fixed costs compound. The evidence from a Boston e-bike pilot is instructive: the pilot served a cost-offset CSA of about 10 to 15 households, and operating costs were higher than car-based delivery even when scaled to six to eight routes; the full subsidy was critical (City of Boston and MassCEC, 2024). That is not an argument against delivery; it is an argument for density. A route with too few stops cannot carry its own cost, regardless of how good the vehicle is."),

P("The same logic applies to crop diversity. A CSA that promises a full vegetable box must grow, pack and deliver a range of crops with different harvest windows. That variety is valuable to members but expensive for the farm, because it complicates planting schedules, irrigation, labour allocation and equipment use. A farm that specialises in a narrower range can be more productive per hectare and per hour, but it may lose the members who value variety. The scalability question is therefore partly a question about the optimal breadth of the share: enough variety to justify commitment, not so much that the farm becomes a small-scale diversified processor."),

P("4. Demand-side analysis", h1),

P("4.1 Price sensitivity: the 20 percent premium and the risk premium", h2),

P("Price is the most studied demand variable and the least well understood in practice. Surveys of stated willingness to pay tend to produce high values because respondents imagine a purchase rather than a commitment. A mixed-methods study of 20 CSA members and 24 farmers in Vermont used a stated-preference exercise and found that the largest price premium most members were willing to accept over supermarket prices was 20 percent. When CSA travel time was the same or five minutes closer, significantly more members were willing to pay a 5, 10 or 20 percent premium than a 30 percent premium. Seven members indicated a willingness to purchase under every price and travel-time scenario (Morgan et al., 2018). The authors conclude that small price changes are unlikely to dissuade current members, which is consistent with the idea that habit and commitment matter more than marginal price for the installed base."),

P("The risk premium is different. A CSA share can transfer either the yield risk or a fixed portion of it to the consumer. Sproul, Kropp and Barr examined 226 New England farms and found that full-yield-risk shares cost USD 11.93 more per delivery, or 38 percent, than limited-risk shares (Sproul et al., 2015). That premium is not a markup; it is compensation for the producer's exposure to crop failure, and it reflects the value of the insurance-like arrangement to the consumer. It also creates a pricing puzzle: a risk-sharing share is more expensive per delivery but may cost the consumer less over a bad season. Operators who present only the per-delivery price may make the risk premium look like inefficiency."),

P("Absolute price also matters. A Minnesota subscription of about USD 400 to 500 for roughly four months is a meaningful annual commitment for a household, even if the weekly equivalent is modest (Star Tribune, 2024). The perception study of 1,149 respondents across 41 California CSAs found that members thought their share was worth about 12 percent more than they paid, with lower-income households in the lowest income band valuing it at 23 percent more; the differences were not always statistically significant (Galt et al., 2017). The key point is that members often perceive value above price, but that perception does not eliminate the cash-flow barrier of paying before harvest."),

P("4.2 Commitment length and the retention curve", h2),

P("CSA commitment is annual or seasonal, which means the business faces recurring re-acquisition costs. The Wisconsin survey is the most useful recent estimate. Of 3,227 respondents, about 19 percent of membership was expected to leave annually: roughly 5 percent stop doing CSA altogether and about 14 percent switch farms. A third of current members were new to their current farm that year, and only 18 percent had been with their current farm for six years or more; by contrast, a third had been a CSA member at any farm for six years or more (FairShare CSA Coalition and University of Wisconsin-Madison, 2018). The interpretation is that many loyal CSA consumers are loyal to the practice, not to a particular farm. Retention therefore has two components: farm-specific service and broader practice-specific switching."),

P("The Practical Farmers of Iowa retention work points in the same direction. Lapsed members had been members of previous CSAs for an average of 3.25 years, with a range of one to 16 years. When asked why they had not renewed, the most commonly selected reasons included the CSA not meeting expectations, inability to choose what they would receive, not enough variety, quality concerns, quantity concerns, dislike of items in the share, poor communication or customer service, inconvenient pickup time, and joining a different CSA. A large majority reported that they had joined a different CSA rather than simply stopping (Practical Farmers of Iowa, 2013, 2018). These are service and fit failures, not necessarily price failures."),

P("The older Kane and Lohr (1997) benchmark remains relevant as a range: 30 to 50 percent turnover is not uncommon for many CSAs. That figure is now more than two decades old and comes from a different era, but it is a useful reminder that the Wisconsin 19 percent annual figure and the Kane and Lohr range are not contradictory. An annual 19 percent loss over several years compounds to a large cumulative loss; a one-year turnover rate can coexist with a population that is stable because replacements arrive. The practical implication is that operators should track both annual attrition and the share of new members who are replacing departed ones."),

P("4.3 The customization paradox and the fit problem", h2),

P("One of the most cited findings in recent retention research is that customization does not work as expected. Galt, Bradley, Christensen and Munden-Dixon combined surveys of 409 former members, 1,149 current members and 111 CSA farmers, with 80 usable farmer responses on retention, and found that former members most often said the share did not meet their needs. Yet the farm-level analysis found no statistical association between offering share customization and retention rates (Galt et al., 2019). The authors call this the customization paradox. Their interpretation is that former members may be rationalising a decision that was driven by timing, logistics or life circumstances, or that customization is too coarse to address the real mismatch."),

P("The finding challenges a common operator assumption: that offering different share sizes, mixes or payment schedules will retain more members. It may help at the point of entry, when a prospective member is choosing a lower-commitment option. It may matter less at the point of renewal, when the member's needs have changed for reasons that a menu of options cannot solve. The more promising levers are likely to be those that change the service itself: delivery timing, pickup convenience, recipe support, crop selection within the farm's constraints, and clear communication about what will and will not be in the share."),

P("4.4 Trust, community and the limits of the social dimension", h2),

P("CSA is often justified as a social relationship, not just a supply contract. That is true, but the social dimension is double-edged. It can create switching costs, because members value the people and the place. It can also create burden, because participation may require volunteering, attending events, cooking unfamiliar vegetables or conforming to a group norm. The literature on 'CSA people' suggests that the model selects for individuals willing and able to subject themselves to its requirements, and that structural processes can erode that population over time (Galt et al., 2019). A model that depends on a particular kind of conscientious consumer is not easily scaled by simply adding more members; it may need to change what it asks of them."),

P("Equity evidence sharpens the point. A systematic review of 39 studies found that CSA membership generally fails to reach low-income households, so members do not represent the average population, even though membership is associated with improved health and sustainability behaviours (Egli et al., 2023). Cost-offset experiments show that price is a binding constraint for lower-income households: a 50 percent subsidy produced mean payments of about USD 13 per week over 21 weeks (Hanson et al., 2022), and full-pay members were willing to donate a maximum of about USD 4.22 per week or USD 50 per season to support others (Pitt et al., 2022). These are not large sums in absolute terms, but they are meaningful relative to discretionary spending, and they illustrate that the affluent-market model has a built-in limit: it can serve the committed affluent, but it does not by itself create a broad-based movement."),

P("4.5 What demand-side evidence implies for scaling", h2),

P("The demand literature supports four propositions. First, price is real but not uniformly binding: current members tolerate premiums, while non-participants and lower-income households are more price-sensitive. Second, retention is the main recurring cost, and it is driven by fit, service and timing more than by choice architecture. Third, commitment is to a practice as much as to a farm, so switching is normal and should be planned for. Fourth, the social and ethical dimensions of CSA are part of the value proposition, but they also raise the cost of participation and the risk of exclusion."),

P("For scaling, this means demand strategy should be less about acquiring ever more members at the top of the market and more about retaining the members it has, reducing the friction of renewal, and designing lower-commitment entry options that convert into full-season participation. It also means being honest that a CSA model based on advance payments and fixed shares is not a universal solution to local food access. It can be one component of a broader local food system, alongside farmers markets, food hubs, cooperatives and institutional procurement."),

TBL(
"Table 2. Demand-side evidence and scaling implications.",
["Demand factor", "Evidence", "Source", "Implication for scaling"],
[
["Price premium tolerance", "Largest premium most members would accept over supermarket prices: 20 percent; 7 of 20 members willing under every scenario.", "Morgan et al., 2018", "Price increases above the low-20s are risky for the installed base; use value and service to justify, not discount-led growth."],
["Risk-sharing premium", "Full-yield-risk shares cost USD 11.93 (38 percent) more per delivery than limited-risk shares across 226 farms.", "Sproul et al., 2015", "Separate risk and service in pricing; do not present the risk premium as a markup."],
["Absolute commitment", "About USD 400-500 for a roughly four-month summer subscription in Minnesota.", "Star Tribune, 2024", "Compare annual totals and weekly equivalents; offer smaller or seasonal entry shares."],
["Annual attrition", "About 19 percent of membership expected to leave annually: 5 percent stop CSA, 14 percent switch farms (3,227 respondents).", "FairShare CSA Coalition and UW-Madison, 2018", "Retention is a recurring acquisition cost; measure attrition by reason, not only rate."],
["Turnover history", "Lapsed members had been members for an average of 3.25 years; 30-50 percent turnover is not uncommon.", "Practical Farmers of Iowa, 2013, 2018; Kane and Lohr, 1997", "Plan for replacement demand and multi-farm switching; do not assume one-farm loyalty."],
["Customization", "Former members cite unmet needs, but share customization has no measurable effect on retention (409 former, 1,149 current, 111 farmers).", "Galt et al., 2019", "Focus on service, timing and fit; test customization at entry, not as a retention cure."],
["Equity", "CSA membership generally does not reach low-income households; 50 percent cost-offset CSA involved mean payments of about USD 13 per week.", "Egli et al., 2023; Hanson et al., 2022", "Affluent-market growth and equitable access are different strategies; do not conflate them."],
],
[30 * 28.35, 50 * 28.35, 38 * 28.35, 52 * 28.35],
font=7.4,
),
]