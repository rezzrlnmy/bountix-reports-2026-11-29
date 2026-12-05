# -*- coding: utf-8 -*-
"""Part C: cost and break-even, positioning, risk, conclusions, limitations, references."""

from reportlab.lib import colors
from cmx83_lib import P, B, tbl, mm, h1, h2, caption, source, chart_grouped, S, TA_LEFT, TEAL, NAVY


def part_c():
    s = []

    # ------------------------------------------------------------------ 9 cost
    s.append(P("9. Cost structure and break-even indicators", h1))
    s.append(P("There is no public cost data for this sector, so any break-even statement is a model. The model "
               "here is deliberately simple and is built around the most common unit: a single off-grid cabin "
               "sold on a three-night package. It is not a forecast for a specific property and it is not an "
               "operator account. Its purpose is to show which variables decide viability: occupancy, average "
               "package price, the share of revenue lost to distribution and payment fees, and the fixed cost "
               "base that must be covered before any profit appears."))

    s.append(P("Cost structures differ by segment. An off-grid cabin has low labour but real property and energy "
               "costs: land or lease, solar or generator power, water and waste, insulation, heating, fire safety, "
               "maintenance and periodic replacement of furniture and solar equipment. It also has a cleaning and "
               "consumables cost per stay and a distribution cost if the booking goes through an online travel "
               "marketplace, which may take a mid-teens commission, plus payment processing. A guided residential "
               "retreat swaps much of the property cost for labour: facilitator fees, chef or catering, activity "
               "providers, transport and a larger group of participants per venue. A wellness hotel has the "
               "highest fixed base because the building, kitchen and spa already exist, but the incremental cost "
               "of a device policy is small; the risk is that the retreat competes for capacity that could be "
               "sold at a higher room rate."))

    s.append(P("The model assumes a GBP 450 average three-night package, a 45 per cent contribution margin before "
               "fixed costs, variable costs of GBP 55 per stay for cleaning and consumables, a 12 per cent "
               "distribution commission and a 2 per cent payment fee, and fixed costs of GBP 20,900 a year. "
               "Those assumptions produce 121 possible three-night cycles per year. At 55 per cent occupancy, "
               "about 66 stays are sold. Revenue is GBP 29,700; variable costs are GBP 7,788; contribution is "
               "GBP 21,912; fixed costs are GBP 20,900; and EBITDA is GBP 1,012, or 3.4 per cent of revenue. "
               "That is a viable but fragile business: a fall in occupancy to 45 per cent, or a fall in average "
               "price to GBP 400, turns the same cabin loss-making."))

    s.append(P("Break-even is 63 stays a year, or about 52 per cent occupancy, at the assumed price and variable "
               "cost. The important insight is not the exact number but the shape of the curve. Because fixed costs "
               "are high relative to a single cabin, the business has a narrow operating range. Small changes in "
               "seasonality, commission rates or cleaning costs can move the result from profit to loss. A "
               "multi-cabin site spreads the management, marketing and insurance base but does not remove the "
               "need for occupancy; it only reduces the fixed cost per cabin. A corporate or group business can "
               "improve occupancy without raising the headline price, which is why group sales are strategically "
               "valuable even when the per-head rate is lower."))

    s.append(P("Table 8 sets out the annual unit economics at 55 per cent occupancy. Table 9 tests the model "
               "against occupancy and package price. Figure 2 plots the same sensitivity as a bar chart, with "
               "negative EBITDA shown below the zero line. All figures are model outputs and should be replaced "
               "with operator-specific data before a capital decision."))

    s.append(P("Table 8. Illustrative annual unit economics for one off-grid cabin", caption))
    s.append(tbl([
        ["Line", "Assumption", "Amount (GBP)"],
        ["Stays sold", "55% occupancy of 121 possible three-night cycles", "66"],
        ["Revenue", "GBP 450 average package", "29,700"],
        ["Cleaning and consumables", "GBP 55 per stay", "3,630"],
        ["Distribution commission", "12% of revenue", "3,564"],
        ["Payment processing", "2% of revenue", "594"],
        ["Total variable costs", "Sum of the three lines", "7,788"],
        ["Contribution", "Revenue less variable costs", "21,912"],
        ["Site lease or rent", "Annual", "6,000"],
        ["Insurance", "Annual", "1,200"],
        ["Maintenance and capital replacement reserve", "Annual", "2,500"],
        ["Power and solar operating costs", "Annual", "900"],
        ["Water and waste", "Annual", "300"],
        ["Management allocation", "Annual", "6,000"],
        ["Marketing", "Annual", "3,000"],
        ["Permits and licensing", "Annual", "400"],
        ["Accounting", "Annual", "600"],
        ["Total fixed costs", "Sum of the nine lines", "20,900"],
        ["EBITDA", "Contribution less fixed costs", "1,012"],
        ["EBITDA margin", "EBITDA divided by revenue", "3.4%"],
        ["Break-even stays", "Fixed costs divided by contribution per stay (GBP 332)", "63 (about 52% occupancy)"],
    ], [72 * mm, 72 * mm, 30 * mm], font=7.4, center_cols={2}))
    s.append(P("Source: author's model. Assumptions are stated in the text and are not operator data. EBITDA excludes "
               "depreciation, debt service and tax.", source))

    s.append(P("Table 9. Sensitivity of annual EBITDA to occupancy and average package price", caption))
    s.append(tbl([
        ["Average package (GBP)", "45% occupancy", "55% occupancy", "65% occupancy", "75% occupancy"],
        ["400", "-5,294", "-1,826", "1,642", "5,110"],
        ["450", "-2,972", "1,012", "4,996", "8,980"],
        ["500", "-650", "3,850", "8,350", "12,850"],
    ], [48 * mm, 31 * mm, 31 * mm, 31 * mm, 31 * mm], font=8.0, center_cols={0, 1, 2, 3, 4}))
    s.append(P("Source: author's model using the assumptions in Table 8. Negative values are losses. Stays are "
               "rounded to whole bookings; 45% is 54 stays, 55% is 66, 65% is 78 and 75% is 90.", source))

    s.append(P("Figure 2 shows the same three price points across the occupancy range. The chart makes the strategic "
               "point visible: price and occupancy interact, and a 25 per cent price increase is worth more than a "
               "ten-point occupancy gain at the lower end of the range. That is an argument for protecting "
               "disponibility and selling longer or group stays rather than racing to the bottom on price."))

    s.append(P("Figure 2. EBITDA by occupancy and average package price", caption))
    s.append(chart_grouped(
        [("GBP 400", [-5294, -1826, 1642, 5110], colors.HexColor("#9db4c0")),
         ("GBP 450", [-2972, 1012, 4996, 8980], TEAL),
         ("GBP 500", [-650, 3850, 8350, 12850], NAVY)],
        ["45%", "55%", "65%", "75%"],
        "Annual EBITDA, one cabin (GBP)",
        width=470, height=230, xmax=14000, value_min=-8000))
    s.append(P("Source: author's model using Table 8 assumptions. Negative bars are losses.", source))

    

    # ------------------------------------------------------------------ 10 positioning
    s.append(P("10. Competitive positioning and viability", h1))
    s.append(P("Competition in this sector is asymmetric. Cabin operators compete on location, cleanliness, "
               "price and the authenticity of the device-free promise. Guided retreats compete on facilitator "
               "quality, programme design and group chemistry. Wellness hotels compete on existing brand, spa "
               "offerings and convenience. Corporate buyers compare suppliers on compliance, risk management and "
               "reported outcomes, which is a different buying process from a leisure booking. A new entrant "
               "should therefore choose a segment before choosing a name; the marketing vocabulary is similar "
               "across all of them, but the operating model is not."))

    s.append(P("Table 10 scores the segments on qualitative criteria. The scores are the author's judgments based "
               "on the published evidence, not measured market shares. 'High' means favourable for the operator; "
               "where the criterion is a burden, the table states the burden rather than pretending it is demand."))

    s.append(P("Table 10. Segment attractiveness and positioning", caption))
    s.append(tbl([
        ["Segment", "Demand", "Price realisation", "Capital intensity", "Regulatory burden", "Competitive intensity", "Repeat potential", "Overall"],
        ["Off-grid cabin", "High", "Medium", "High", "Low to medium", "High", "Medium", "Viable but thin"],
        ["Guided residential", "High", "High", "Medium", "Medium", "Medium", "High", "Strongest"],
        ["Wellness hotel with policy", "Medium", "High", "Low if owned", "Medium", "Medium", "Medium", "Attractive with existing asset"],
        ["Nature/adventure", "Medium to high", "High", "Medium", "High", "Medium", "Low", "Niche, high operational risk"],
        ["Medical/wellness", "Medium", "High", "High", "High", "Low to medium", "Medium", "High barrier, high margin"],
        ["Corporate offsite", "Medium", "Medium to high", "Low", "Medium to high", "High", "Medium", "Useful cash flow, concentration risk"],
    ], [30 * mm, 22 * mm, 24 * mm, 24 * mm, 24 * mm, 26 * mm, 22 * mm, 30 * mm], font=7.0))
    s.append(P("Source: author's qualitative assessment based on [6][10][11][15][17][18] and the pricing evidence in "
               "Table 4. Ratings are not measured data.", source))

    # ------------------------------------------------------------------ 11 risk
    s.append(P("11. Risk assessment for new entrants", h1))
    s.append(P("The most serious risk is not that guests dislike the product; it is that the product creates a "
               "liability the operator did not price. Device surrender creates a risk of loss, theft or damage, "
               "and a guest who relies on a phone for medical or family reasons may have a legitimate expectation "
               "of access in an emergency. The operator needs a written consent process, a clear storage and "
               "return procedure, a named responsible person, an emergency-access protocol, insurance that "
               "actually covers the risk, and a deposit or value threshold where appropriate. A vague promise "
               "that devices are 'safely stored' is not sufficient."))

    s.append(P("The second risk is health and safeguarding. A detox product attracts people who are stressed, "
               "sleep-deprived or in treatment, and it may attract minors. Operators need screening, exclusion "
               "criteria, first-aid and mental-health first aid, a clinician contact pathway, incident reporting "
               "and, where children are involved, safeguarding leads, ratios and background checks. Making "
               "therapeutic claims without clinical oversight is both an evidence problem and a regulatory one. "
               "The meta-analytic evidence reviewed here does not support strong claims about well-being, and the "
               "legal consequences of an unsupported claim can exceed the commercial benefit [26][27][29]."))

    s.append(P("The third risk is facilitator dependency. A small team is efficient but fragile: one experienced "
               "guide leaving a five-person operation can remove most of the product's value. Operators should "
               "document programmes, cross-train, maintain a bench, and avoid a model in which the founder is "
               "the only person who can deliver the core experience. The fourth is demand and seasonality. Many "
               "locations depend on a short summer window; a bad season can wipe out the year. Corporate and "
               "shoulder-season programmes, midweek groups and longer stays are mitigations, but they change the "
               "operating model and require different sales capabilities."))

    s.append(P("Table 11 is a risk register for a new entrant. Likelihood and impact are qualitative. The register "
               "is a starting point for due diligence, not a substitute for insurance advice or legal review in "
               "each jurisdiction."))

    s.append(P("Table 11. Risk register for a new entrant", caption))
    s.append(tbl([
        ["Risk", "Likelihood", "Impact", "Mitigation", "Owner"],
        ["Device loss, damage or theft", "Medium", "High", "Written consent, secure storage, insurance, value threshold, emergency access", "Operations"],
        ["Guest medical or psychological incident", "Medium", "High", "Screening, first aid, clinician pathway, incident reporting, evacuation plan", "Clinical lead"],
        ["Safeguarding failure with minors", "Low", "High", "Ratios, background checks, safeguarding lead, parental consent", "Safeguarding lead"],
        ["Facilitator dependency or departure", "High", "Medium", "Documented programme, cross-training, successor plan", "Managing director"],
        ["Seasonality or weak demand", "High", "High", "Group and corporate sales, shoulder-season programmes, flexible pricing", "Commercial lead"],
        ["Price compression from generic competitors", "High", "Medium", "Distinct location or programme, group offers, loyalty and referral", "Marketing"],
        ["Misleading certification or health claims", "Medium", "High", "Named accreditation, clinician review, compliant advertising", "Compliance"],
        ["Environmental and travel emissions", "Medium", "Medium", "Footprint estimate, local sourcing, transport options, honest disclosure", "Sustainability lead"],
        ["Food, transport or partner failure", "Medium", "Medium", "Multiple suppliers, contingency plans, clear contracts", "Operations"],
        ["Currency or cost inflation", "Medium", "Medium", "Price reviews, local cost base, hedging where material", "Finance"],
    ], [42 * mm, 22 * mm, 18 * mm, 70 * mm, 26 * mm], font=7.0))
    s.append(P("Source: author's risk assessment based on the evidence in Sections 4 to 10. Likelihood and impact "
               "are qualitative judgments, not probabilities.", source))

    # ------------------------------------------------------------------ 12 conclusions
    s.append(P("12. Conclusions and recommendations", h1))
    s.append(P("The digital detox retreat category is real, growing and commercially attractive at the boutique end, "
               "but it is not a large or well-measured market on the public evidence. The narrow 2025 estimates "
               "cluster between US$1.47 billion and US$2.80 billion, with growth of roughly 9 to 13 per cent a "
               "year depending on scope and horizon. That is small next to US$982.4 billion of global wellness "
               "tourism, which grows at 7.1 per cent a year to 2030 [1][19][21][22]. The strategic implication "
               "is that a retreat business should not try to capture a share of a mass market. It should sell a "
               "defined, high-trust experience to a relatively small number of customers at a price that covers "
               "fixed costs with a reasonable occupancy buffer."))

    s.append(P("Demand is supported by measured device use, public concern about screen time and a broader "
               "shift toward restorative travel. UK adults spent 4 hours 30 minutes online a day in May 2025, "
               "and 67 per cent said their screen time was too high at least occasionally [31][32]. The 2026 US "
               "census found a typical teen at about eight hours of entertainment screen media a day, with more "
               "than four in ten at ten hours or more [33]. But the clinical evidence is modest: small effects "
               "on depression and anxiety, no reliable effect on well-being in one meta-analysis, and no "
               "significant effects of social media abstinence on affect or life satisfaction in another "
               "[26][27][29]. Operators that sell transformation rather than rest will overpromise."))

    s.append(P("The recommendations follow from those findings. For a new entrant, the first move is to define a "
               "narrow product: a three- to five-night stay with a clear device policy, a published per-night "
               "price and a written list of what is included. The second is to document the guest experience "
               "before marketing it: consent and liability for devices, emergency access, safeguarding, health "
               "screening and an insurance schedule. The third is to build the unit-economics model with real "
               "local costs, set a break-even occupancy above 55 per cent, and refuse discounts that push the "
               "average package below the level needed to cover fixed costs. The fourth is to measure the right "
               "things from day one: occupancy, average spend, cost per guest, direct-booking share, twelve-month "
               "rebooking rate and referral share."))

    s.append(P("For an existing operator, the priorities are different. If occupancy is above 65 per cent and "
               "EBITDA is positive, the opportunity is price discipline, longer stays and group or corporate "
               "business rather than discounting. If occupancy is between 50 and 65 per cent, the operator should "
               "test shoulder-season programming, midweek groups and add-on services before cutting price. If "
               "EBITDA is below break-even, the operator should treat the site as a pilot and either raise the "
               "average package, reduce fixed costs or exit the format. In all cases, the operator should separate "
               "the accommodation business from any clinical or therapeutic offering, and should not use the "
               "language of treatment without qualified clinical oversight."))

    s.append(P("For investors, the relevant due-diligence questions are occupancy history, average package price, "
               "distribution commission, cost per guest, fixed-cost coverage, facilitator retention and "
               "rebooking rate. A single strong season is not evidence; three seasons with a stable or improving "
               "occupancy and a clear path to 60 per cent break-even headroom are. Capital should be sized to "
               "the fixed-cost base, not to the aspiration, and should include a working-capital reserve for a "
               "weak winter. For policymakers and trade bodies, the useful interventions are transparency: "
               "standardized disclosure of device policies, price inclusions and accreditation status would help "
               "customers compare offers and would raise the credibility of the certification market."))

    s.append(P("The sector's long-term viability depends on resisting the temptation to blur the product. A retreat "
               "that is really a wellness holiday with a phone policy is competing with hotels and will win on "
               "price or lose on differentiation. A retreat that is genuinely structured, well-facilitated and "
               "honest about what it can and cannot do can build a reputation that is difficult to copy. The "
               "evidence supports that narrower claim, and it is the only claim the market can safely make."))

    # ------------------------------------------------------------------ 13 limitations
    s.append(P("13. Limitations and research gaps", h1))
    s.append(P("This is a desk-based report and its central limitation is the absence of primary data. No operator "
               "interviews, guest surveys or site visits were conducted. Operator financials, occupancy, retention "
               "and cost structures are not public, so the commercial analysis is a model built on stated "
               "assumptions rather than a measurement of actual businesses. Published prices are listings, not "
               "transacted prices, and they exclude taxes, transfers, supplements and season-specific discounts. "
               "The market-size estimates come from commercial research firms with different scopes and methodologies; "
               "they are useful for order of magnitude and dispersion, not for precise market value."))

    s.append(P("The academic evidence has its own limits. Most studies are short, often two weeks, and many use "
               "voluntary or self-selected samples rather than representative populations. Effect sizes are "
               "small-to-moderate and heterogeneity is high. The tourism-specific study reports 50 per cent "
               "retention to its third wave, which limits what can be concluded about durable benefits [39]. "
               "There is very little research on the retreat product itself as distinct from a short residential "
               "intervention, and almost none on repeat behaviour or long-term digital habits. Certification "
               "claims are self-reported and were not independently verified beyond the providers' own pages."))

    s.append(P("The report also cannot resolve currency, seasonality or regional differences. Prices are shown in "
               "local currencies and are not converted, so cross-border comparisons are indicative only. The "
               "evidence base is weighted toward the UK, the United States and Australia, with fewer sources for "
               "continental Europe and New Zealand. Future research should collect operator-level cost and occupancy "
               "data, run a longitudinal cohort of retreat guests, test three-night against five-night designs, "
               "and audit the environmental footprint of device-free travel. Those gaps are the reason the "
               "recommendations are deliberately conservative."))

    # ------------------------------------------------------------------ references
    s.append(P("References", h1))
    refs = [
        "Global Wellness Institute. (2026). Global Wellness Economy Monitor 2026. November 2026. https://globalwellnessinstitute.org/wp-content/uploads/2026/11/2026_GWI_Wellness-Economy-Monitor_v5.pdf",
        "Global Wellness Institute. (2024). Global Wellness Economy Monitor 2024. November 2024. https://globalwellnessinstitute.org/wp-content/uploads/2024/11/WellnessEconMonitor2024PDF.pdf",
        "Booking.com. (2024, 16 October). Defying Convention to Deepen Connections: Booking.com's Nine Predictions for Travel in 2025. https://news.booking.com/defying-convention-to-deepen-connections-bookingcoms-nine-predictions-for-travel-in-2025/",
        "Booking.com. (n.d.). Spotlight on: digital detox hotels. Partner Click Magazine. https://partner.booking.com/en-us/click-magazine/trends-insights/spotlight-digital-detox-hotels",
        "Tourism NI. (2025). 2025 Travel Trends. https://www.tourismni.com/globalassets/industry-insights/tourism-360/se-2025-travel-trends/tourism-360-se---2025-trends.pdf",
        "Keenan, S. (2026, 20 February). I spent 48 hours in a digital detox cabin. Here's what happened. The Independent. https://www.independent.co.uk/travel/news-and-advice/unplugged-cabins-hertfordshire-digital-detox-b2924308.html",
        "Wallpaper*. (2026, 6 August). Unplugged's first coastal cabins make going offline even more desirable. https://www.wallpaper.com/travel/unplugged-wilfred-barclay-somertset-cabins",
        "The Daily Post. (2026, 24 November). No TV, no Wi-Fi, no oven - what redeemed my stay in an off-grid cabin near Eryri. https://www.dailypost.co.uk/news/north-wales-news/no-tv-no-wi-fi-34956931",
        "The Capturist. (2026, 29 July). Unplugged launches new foodies' digital detox cabin. https://www.thecapturist.com/post/unplugged-launches-new-foodies-digital-detox-cabin",
        "Unplugged. (n.d.). Digital detox and off-grid cabins in UK nature. https://unplugged.rest/ (accessed 4 December 2026).",
        "Loffhagen, E. (2023, 1 October). 10 of the best digital detox retreats from around the world. The Standard. https://www.standard.co.uk/lifestyle/best-digital-detox-retreat-wellness-yoga-b1109792.html",
        "The Offline Club. (n.d.). 5-day retreat in France. https://www.theoffline-club.com/retreat-locations/5-day-retreat-in-france (accessed 4 December 2026).",
        "Retreat Vacation. (n.d.). Digital detox vacation. https://www.retreat-vacation.com/all/c/digital-detox (accessed 4 December 2026).",
        "BookYogaRetreats. (n.d.). Top 10 yoga and digital detox holidays in Europe for 2027. https://www.bookyogaretreats.com/all/c/digital-detox-yoga/d/europe (accessed 4 December 2026).",
        "Wright-Moore, A. (2026). Zensi Retreat, November 2026. https://www.alexwrightmoore.com/zensi-retreat-nov-2026 (accessed 4 December 2026).",
        "Lon Retreat. (n.d.). Digital Cleanse wellness retreat. https://lonretreat.com.au/wellness/digital-cleanse (accessed 4 December 2026).",
        "Kokoda Youth Foundation. (n.d.). Digital Detox Program. https://kokodayouthfoundation.com/youth-programs/digital-detox-program/ (accessed 4 December 2026).",
        "retreat.guru. (n.d.). Best digital detox retreats in Australia: 2027 prices. https://retreat.guru/be/digital-detox-retreats-in-australia (accessed 4 December 2026).",
        "The Business Research Company. (2026, 30 September). Digital Detox Retreat Market Report 2026. https://www.thebusinessresearchcompany.com/report/digital-detox-retreat-market-report",
        "Growth Market Reports. (2025, October). Digital Detox Retreat Market Size, Share & Growth Analysis, 2025-2033. https://growthmarketreports.com/report/digital-detox-retreat-market",
        "DataIntelo. (2026, 29 September). Digital Detox Tourism Market Size, Share & Forecast Report 2025 to 2034. https://dataintelo.com/report/digital-detox-tourism-market",
        "HTF Market Intelligence. (2025, 10 October). Digital Detox Market Is Approaching New Stage of Growth. https://www.htfmarketinsights.com/report/4383888-digital-detox-market",
        "Polaris Market Research. (2026). Digital Detox Tourism Services Market Growth, Trends, Forecast, 2026-2034. https://www.polarismarketresearch.com/industry-analysis/digital-detox-tourism-services-market",
        "Farrukh, S., Reza, S., Babar, S., et al. (2025). From screens to serenity: evaluating the effect of digital detox on mental and physiological health. BMC Medical Education. https://link.springer.com/article/10.1186/s12909-025-08267-4",
        "Taking a Break: The Effects of Partaking in a Two-Week Social Media Digital Detox on Problematic Smartphone and Social Media Use, and Other Health-Related Outcomes among Young Adults. (2023). Behavioural Sciences, 13(10), 1004. https://pmc.ncbi.nlm.nih.gov/articles/PMC10740995/",
        "Lemahieu, L., Vander Zwalmen, Y., Mennes, M., et al. (2025). The effects of social media abstinence on affective well-being and life satisfaction: a systematic review and meta-analysis. Scientific Reports, 15, 7581. https://www.nature.com/articles/s41598-025-90984-3",
        "Ramadhan, R. N., et al. (2025). Impacts of digital social media detox for mental health: A systematic review and meta-analysis. Narra Journal, 4(2). https://europepmc.org/article/MED/39280291",
        "Gursoy, D., Rawal, Y., Soni, H., Sinha, R., & Batabyal, D. (2026). From digital strain to detox travel: explaining digital detox-oriented travel behavior using the Stressor-Strain-Outcome framework. Tourism Recreation Research.",
        "Journal of Medical Internet Research. (2025). Effectiveness of Digital Lifestyle Interventions on Depression, Anxiety, Stress, and Well-Being: Systematic Review and Meta-Analysis, 27, e56975. https://pubmed.ncbi.nlm.nih.gov/40112295/",
        "JMIR Mental Health. (2026). Therapeutic Interventions Targeted at Problematic Use of Digital Technology: Systematic Review and Meta-Analysis of Evidence, 13, e89280. https://pmc.ncbi.nlm.nih.gov/articles/13167059/",
        "Ofcom. (2025). Adults' Media Use and Attitudes 2025. https://www.ofcom.org.uk/media-use-and-attitudes/media-habits-adults/adults-media-use-and-attitudes-2025",
        "Ofcom. (2025). Online Nations Report 2025. https://www.ofcom.org.uk/siteassets/resources/documents/research-and-data/online-research/online-nation/2025/online-nations-report-2025.pdf",
        "Common Sense Media. (2026). The 2026 Common Sense Media Census: Tech and Media Use by Tweens and Teens. https://about.commonsensemedia.org/research/reports/2026-common-sense-media-census-tech-and-media-use-tweens-and-teens",
        "Common Sense Media. (2022). The Common Sense Census: Media Use by Tweens and Teens, 2021. https://www.commonsensemedia.org/sites/default/files/research/report/8-18-census-integrated-report-final-web.pdf",
        "Consciously Digital Institute. (n.d.). Certification in Digital Wellbeing. https://www.consciously-digital.com/certification-digital-wellbeing (accessed 4 December 2026).",
        "Digital Resilience Lab. (n.d.). Get Digital Resilience Certified. https://www.digitalresiliencelab.com/get-certified (accessed 4 December 2026).",
        "Treeming. (n.d.). Shinrin-Yoku Guide Certification. https://treeming.org/certification-shinrin-yoku-programm-landing/ (accessed 4 December 2026).",
        "Global Leadership Institute. (n.d.). Certified Digital Detox Coach (CDDC). https://www.leadership.rw/certifications/certified-digital-detox-coach/ (accessed 4 December 2026).",
        "Disconnecting to recover: how digital detox tourism shapes attention restoration and psychological well-being through perceived environmental restorativeness and mindfulness. (2026). PMC13581809. https://pmc.ncbi.nlm.nih.gov/articles/PMC13581809/",
    ]
    for i, r in enumerate(refs, 1):
        s.append(P(f"[{i}] {r}", S("ref", fontSize=7.6, leading=10.2, alignment=TA_LEFT, spaceAfter=3.2,
                                  leftIndent=12, firstLineIndent=-12)))
    s.append(P("Note: URLs were accessed in December 2026. Operator and directory pages can change; prices and "
               "accreditation claims should be re-verified before contractual use.", source))

    return s