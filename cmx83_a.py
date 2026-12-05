# -*- coding: utf-8 -*-
"""Part A: executive summary, introduction, methodology, market size, drivers."""

from cmx83_lib import (P, B, tbl, chart_bars, chart_grouped, Spacer, KeepTogether, mm,
                      h1, caption, source)


def part_a():
    s = []

    # ------------------------------------------------------------------ exec summary
    s.append(P("Executive summary", h1))
    s.append(P("The adult digital detox retreat sector sells a narrow, high-trust product: a fixed period in which "
               "smartphones and other connected devices are surrendered, and a structured programme of nature, "
               "rest, reflection and guided activity replaces them. Demand has grown because device use has become "
               "both heavier and more emotionally loaded. UK adults spent 4 hours 30 minutes online per day in "
               "May 2025, 10 minutes more than a year earlier, with 18-24-year-olds online for 6 hours 20 minutes "
               "[32]. The 2026 US census of 1,211 tweens and teens found a typical teen spending about eight hours "
               "a day on entertainment screen media, with more than four in ten teenagers at ten hours or more "
               "[33]. In parallel, a 2025 meta-analysis of 61 studies found small-to-moderate reductions in "
               "depression and anxiety from digital lifestyle interventions, but no reliable effect on "
               "well-being [29]; a separate meta-analysis of ten studies found no significant effect of social "
               "media abstinence on positive affect, negative affect or life satisfaction [26]. The commercial "
               "case therefore rests less on a proven clinical outcome than on the customer's stated desire for "
               "attention, rest and a bounded break from work and feeds."))

    s.append(P("Market size is the least reliable part of the evidence. Published estimates for 2025 range from "
               "US$1.47 billion for narrowly defined digital detox retreat packages to US$2.80 billion for a broader "
               "digital detox tourism market, a difference of almost 1.9x that reflects scope as much as disagreement "
               "about demand [19][21][22]. Treating the midpoint as the market would be misleading; this report uses "
               "the range and states which definition each figure uses. Adjacent, better-measured markets are "
               "larger and growing faster: Global Wellness Institute puts global wellness tourism at US$982.4 billion "
               "in 2025, rising at 7.1 per cent a year to US$1,383.9 billion by 2030 [1]. Retreats sit inside that "
               "economy as a small, high-yield segment rather than as a standalone mass market."))

    s.append(P("Pricing is where the segment becomes legible. Published 2026 listings show a clear ladder. "
               "Unplugged's UK off-grid cabins run from about GBP 390 to GBP 620 for a three-night stay, or roughly "
               "GBP 130-207 per person per night, with a lockbox, no Wi-Fi and a three-night minimum [6][7][8][9][10]. "
               "The Offline Club's five-day French programme is priced at EUR 895-1,125 with no fixed schedule "
               "[12]. In Australia, a three-night women's retreat at Zensi in Mudgee was priced at AUD 2,518 per "
               "person on triple share, about AUD 839 per person per night, with devices surrendered in a lockbox "
               "[15]. At the top of the market, a 2023 listing for Chiva-Som was GBP 1,689 for a three-night stay "
               "and The Ranch La Puerta was GBP 3,200 per week [11]. The spread is not only quality: it reflects "
               "whether the product is a cabin with food, a guided residential programme, or a medical-adjacent "
               "wellness stay with clinical staff."))

    s.append(P("The recommendations are deliberately unglamorous. New entrants should sell a defined three-to-five "
               "night product at a transparent per-night price, publish a device and liability policy, and build "
               "a measured rebooking offer from the first season rather than assuming return demand. Existing "
               "operators should separate revenue from clinical or therapeutic claims, because the evidence does "
               "not support strong medical claims and overclaiming creates regulatory exposure. Investors should "
               "treat published operator prices as a floor on price positioning and ask for occupancy, cost per "
               "guest and cohort retention before committing capital. The sector is viable at the boutique and "
               "guided-retreat end; it is not a reliable mass-market category on current public evidence."))

    # ------------------------------------------------------------------ 1 intro
    s.append(P("1. Introduction and scope", h1))
    s.append(P("Burnout and screen fatigue have become ordinary features of work life, and the travel industry has "
               "responded with a product that promises to remove the cause for a fixed period. The result is a "
               "sector that is easy to describe and hard to size: it includes rural cabins, residential retreat "
               "centres, guided wilderness programmes, wellness hotels with device policies and corporate "
               "offsites, all sold under a similar brand vocabulary. This report maps that landscape for adult "
               "offerings in North America, Europe, Australia and New Zealand from 2019 onward, with emphasis on "
               "the period after the pandemic accelerated both screen use and demand for restorative travel."))

    s.append(P("The scope has four limbs. The first is market size: what third-party studies claim, how those "
               "claims differ, and what a defensible central estimate would be. The second is segment typology and "
               "the operator landscape, including pricing tiers, programme length and amenity bundles. The third is "
               "demand and commercial viability: customer profiles, repeat-booking behaviour where evidence exists, "
               "cost structures and break-even indicators. The fourth is risk, with particular attention to what a "
               "new entrant would need to document before opening a site or signing a corporate contract. The report "
               "is a market and business analysis, not a clinical trial and not a financial audit."))

            # ------------------------------------------------------------------ 2 methodology
    s.append(P("2. Methodology and evidence rules", h1))
    s.append(P("This is a desk-based secondary research report. No primary survey, operator interview or site visit "
               "was conducted. The method has four stages: define the category, collect named sources, extract and "
               "normalise evidence, and build transparent estimates only where the public record is silent."))

    s.append(P("The category definition was fixed before searching. A digital detox retreat is an accommodation-led "
               "programme, typically two to fourteen nights, in which participants are asked or required to limit "
               "or surrender personal devices for a substantial part of the stay, and in which the programme "
               "includes restorative or guided activity rather than being a room rental with a policy note. "
               "Programmes that merely advertise nature or wellness without a device component were excluded. "
               "Corporate offsites were included only where they were sold as discrete retreat products. The "
               "period starts in 2019 because that is the first year for which several demand indicators show a "
               "clear post-pandemic break in device use and in wellness travel recovery."))

    s.append(P("Sources were selected from four tiers. Tier 1 is official statistics and regulator data, including "
               "Ofcom's media literacy and online-nations reports and the Common Sense Media censuses. Tier 2 is "
               "peer-reviewed research and established industry measurement, including meta-analyses and the "
               "Global Wellness Institute's economy monitor. Tier 3 is market research and trade press, including "
               "specialist retreat directories and national tourism trade reports. Tier 4 is operator and listing "
               "material: published price pages, booking directories and reputable travel journalism that quotes "
               "operator pricing. Tier 1 and Tier 2 evidence is used for magnitudes and trends; Tier 3 is used for "
               "market-size estimates with explicit scope warnings; Tier 4 is used only for price points and "
               "product features, never for market size."))

    s.append(P("Table 1. Evidence tiers and use in this report", caption))
    s.append(tbl([
        ["Tier", "Source type", "Use in this report", "Evidentiary weight"],
        ["1", "Official statistics, regulator reports, national censuses", "Device use, online time, public attitudes", "High for the population measured; not for commercial outcomes"],
        ["2", "Peer-reviewed studies, meta-analyses, industry economy monitors", "Effect sizes, market context, theory", "High for evidence direction; moderate for market size"],
        ["3", "Market research reports, trade press, directories", "Order-of-magnitude market size, segment shares", "Low to moderate; scope-sensitive"],
        ["4", "Operator pages, booking directories, travel journalism", "Price points, amenities, device policies", "High for the listing itself; low for representativeness"],
    ], [14 * mm, 48 * mm, 60 * mm, 48 * mm], font=7.2))

    s.append(P("Source: compiled by the author from the Reference list.", source))

    s.append(P("The analysis was constrained by three gaps. First, operator financials are not public, so no "
               "segment-level margin can be stated. Second, repeat-booking rates are almost never disclosed; "
               "Section 8 therefore presents a bounded model with explicit assumptions rather than a claimed "
               "observed rate. Third, certification bodies do not share enrolment or pass-rate data, so the "
               "certification analysis compares programmes and accreditation status rather than graduate outcomes. "
               "These gaps are treated as findings about the evidence base, not as limitations disguised as "
               "caveats."))

    s.append(P("The report also follows a simple rule for claims that are widely repeated but weakly sourced. The "
               "figure that a typical adult spends 11 hours a day behind a screen is repeated by Unplugged in 2023, "
               "but it is a company statement and is not used as a market fact here; the report uses official "
               "measured time online instead [11][32]. Similarly, the claim that three days is the optimum detox "
               "duration is a brand position, not a finding; the evidence base is dominated by two-week "
               "interventions, so the report treats three nights as a product design choice with limited direct "
               "experimental support [24][25]."))

    # ------------------------------------------------------------------ 3 market size
    s.append(P("3. Market size: a definition problem", h1))
    s.append(P("Any estimate of the digital detox retreat market begins with a definition, and the public estimates "
               "disagree because they define the category differently. The Business Research Company defines a "
               "digital detox retreat as a wellness programme or getaway designed to help people disconnect from "
               "digital devices, and segments it by product type, booking channel, age group, duration and end-user "
               "[19]. Growth Market Reports uses a narrower product set: wellness, nature, meditation, yoga and "
               "other retreats [20]. DataIntelo defines the market by accommodation type and explicitly excludes "
               "general wellness travel without device restriction, detox apps and food or juice detox products "
               "[21]. HTF Market Intelligence includes retreats, apps, offline vacation packages, digital-free "
               "zones and mindfulness training under a single digital detox market [22]. Those are not the same "
               "market, and their 2025 values should not be compared as if they were."))

    s.append(P("Table 2 sets out the estimates. The narrow retreat-only estimates cluster between US$1.47 billion and "
               "US$2.80 billion for 2024-2025, with the highest figure from the broadest tourism definition. Growth "
               "rates are similar at the midpoint, between 8.7 per cent and 12.8 per cent a year, although the "
               "forecast horizons differ from five to nine years. The Polaris estimate of US$65.02 billion for "
               "digital detox tourism services in 2025 is an outlier because it aggregates a much wider service "
               "set, including adventure and nature-based programmes and luxury detox resorts, and is not directly "
               "comparable to retreat-only studies [23]."))

    s.append(P("The adjacent macro market is better measured. Global Wellness Institute estimates global wellness "
               "tourism at US$982.4 billion in 2025, up 11.4 per cent on 2024, and projects US$1,383.9 billion "
               "in 2030 at 7.1 per cent annual growth [1]. The 2024 edition put 2023 wellness tourism at "
               "US$830.2 billion [2]. Even a very small share of that economy, at 0.15-0.30 per cent, implies "
               "US$1.5-2.9 billion for device-led retreat travel, which brackets the narrow estimates without "
               "pretending to precision. That cross-check is a reasonableness test, not a market forecast."))

    s.append(P("Figure 1. Three 2025 estimates for device-led retreat tourism, US$ billion", caption))
    s.append(chart_bars([1.47, 2.70, 2.80],
                       ["Business\nResearch\nCompany", "HTF Market\nIntelligence", "DataIntelo"],
                       "2025 estimates for device-led retreat tourism, US$ billion",
                       xmax=3.4, fmt="{:.2f}", sub="Source: Table 2. Estimates use different scopes; not additive."))

    s.append(P("Table 2. Competing 2025 market estimates for digital detox retreats and related tourism", caption))
    s.append(tbl([
        ["Source and year", "Base year", "Estimate", "Scope", "Forecast", "Regional note"],
        ["The Business Research Company (2026)", "2025", "US$1.47bn", "Retreat packages plus wellness, mindfulness, meditation, yoga, nature and stress-management programmes", "US$2.61bn by 2030, 12.2% a year", "North America largest; Asia-Pacific fastest"],
        ["Growth Market Reports (2025)", "2024", "US$1.85bn", "Wellness, nature, meditation and yoga retreats", "US$3.90bn by 2033, 8.7% a year", "North America 37% share, about US$684m"],
        ["DataIntelo (2026)", "2025", "US$2.80bn", "Device-free accommodation and retreat products; excludes general wellness travel without device restriction", "US$7.58bn by 2034, 11.7% a year", "North America 37% of revenue"],
        ["HTF Market Intelligence (2025)", "2025", "US$2.70bn", "Retreats plus apps, offline packages, digital-free zones and mindfulness training", "US$5.40bn by 2033, 12.8% a year", "Not stated"],
        ["Polaris Market Research (2026)", "2025", "US$65.02bn", "Broad digital detox tourism services including adventure, nature-based, meditation and luxury resorts", "US$466.58bn by 2034, 24.5% a year", "Not stated; scope outlier"],
    ], [32 * mm, 14 * mm, 19 * mm, 43 * mm, 33 * mm, 29 * mm], font=6.9))
    s.append(P("Source: [19][20][21][22][23]. Estimates are third-party and scope-sensitive; they are not additive "
               "and should not be averaged without re-basing. The Polaris figure covers a materially wider service set.", source))

    # ------------------------------------------------------------------ 4 drivers
    s.append(P("4. Growth drivers and demand-side evidence", h1))
    s.append(P("Four drivers explain demand. The first is volume and intimacy of device use. Ofcom reports that UK "
               "adults spent 4 hours 30 minutes online per day in May 2025, up 10 minutes year on year, with "
               "smartphones accounting for 77 per cent of time online and 18-24-year-olds at 6 hours 20 minutes "
               "[32]. The same survey found that 67 per cent of adults said their screen time was too high at "
               "least occasionally, and that younger adults were more likely to report this: 85 per cent of "
               "16-24-year-olds versus 29 per cent of those aged 75 and over [31]. This is a broad, measured "
               "phenomenon, not a niche complaint."))

    s.append(P("The second driver is the desire to protect attention in work and relationships. Ofcom found that "
               "65 per cent of UK adults felt they had a good balance between online and offline life, but only "
               "58 per cent of 18-34-year-olds agreed, with one in five in that group actively disagreeing "
               "[32]. A quarter of adult internet users had disabled notifications or used do-not-disturb settings "
               "in the previous year, 23 per cent had taken a break from a social media app, 19 per cent had "
               "deleted an app because they felt they spent too much time on it, and 22 per cent had chosen not "
               "to take devices to bed [32]. These are small behavioural changes, but they indicate a market for "
               "structured help rather than willpower alone."))

    s.append(P("The third driver is the wellness travel recovery. Global Wellness Institute's 2026 monitor reports "
               "wellness tourism at US$982.4 billion in 2025 and a 7.1 per cent growth path to 2030, with mental "
               "wellness growing faster at 12.6 per cent a year [1]. That matters because a detox retreat is "
               "usually sold as a wellness trip, not as a therapy. The booking evidence points the same way: "
               "Booking.com's 2025 predictions survey of more than 27,000 travellers across 33 countries, fielded "
               "in July-August 2024, found that 44 per cent would refrain from tagging locations on social media "
               "to avoid overcrowding and that 67 per cent hoped to use technology to find less crowded areas "
               "[3]. The same research found that 54 per cent would book accommodation without lights to reduce "
               "light pollution, suggesting that travellers are willing to trade convenience for a deliberate "
               "experience [3]. The Stressor-Strain-Outcome framework used in the literature treats device-driven stress "
               "as the input, recovery as the process and well-being as the outcome [28], which explains why the "
               "product is usually positioned around relief rather than measurement."))

    s.append(P("The fourth driver is supply experimentation. Unplugged opened in the UK in 2020 with off-grid cabins "
               "and, according to Tourism NI's 2025 travel trends review, recorded 97 per cent occupancy for summer "
               "2024 before expanding into Europe [5]. That is an operator claim about a season, not an audited "
               "occupancy rate, and it should be read as evidence that the product can sell at scale in a favourable "
               "window. The same review notes that 'brainrot' was Oxford University Press's word of the year in "
               "2024 and that 46 per cent of Gen Z respondents in an ExpressVPN survey were taking action to limit "
               "screen time, against 33 per cent of millennials [5]. Cultural salience therefore supports demand, "
               "though cultural salience is not the same as willingness to pay a premium."))

    s.append(P("The evidence on outcomes is more mixed than marketing implies. A 2025 systematic review and "
               "meta-analysis in the Journal of Medical Internet Research, covering 14,356 studies and 61 included "
               "studies, found small-to-moderate effects on depression (standardised mean difference -0.37), "
               "anxiety (-0.29) and stress (-0.17), and no significant effect on well-being (+0.14) [29]. A "
               "2025 meta-analysis in Scientific Reports, with ten studies and 4,674 participants, found no "
               "significant effects of social media abstinence on positive affect, negative affect or life "
               "satisfaction, and no significant relationship between abstinence duration and outcomes [26]. A "
               "third meta-analysis of ten studies found a significant effect on depression (SMD -0.29) but no "
               "significant effects on life satisfaction, stress or overall mental well-being [27][30]. The pattern "
               "is consistent: short, voluntary reductions may ease some symptoms, but they do not deliver the "
               "transformational benefits often claimed."))

    s.append(P("The 2025 randomised study in BMC Medical Education is more encouraging on physiological measures. "
               "It assigned medical students to three groups, including an 80-participant group that completed a "
               "two-week detox with alternative activities, and reported reductions in perceived stress and "
               "anxiety alongside changes in cortisol, C-reactive protein, interleukin-6 and heart-rate variability "
               "[24]. A separate Behavioural Sciences study of 31 young adults found that limiting social media to "
               "30 minutes a day for two weeks reduced social media use by 77.7 per cent, with improvements in "
               "some health-related outcomes but no significant effects on physical activity, sedentary behaviour "
               "or mindful eating [25]. The tourism-specific quasi-experiment in PMC13581809 is the closest "
               "design to a retreat product: 300 participants in a digital detox camp of at least three days, "
               "with daily screen use restricted to about one hour and devices stored centrally, compared with "
               "200 ordinary leisure travellers; screen time fell from 8.59 to 3.36 hours a day in the treatment "
               "group, and the study reports gains in attention restoration and well-being mediated by perceived "
               "restorativeness and mindfulness [39]. Retention to the third wave was 50 per cent, a reminder that "
               "even well-designed studies lose half their sample."))

    s.append(P("The trend is not new. The 2022 Common Sense census had already documented a long rise in teen "
               "entertainment screen use before the pandemic, which is why the 2026 figures should be read as a "
               "continuation rather than a shock [34]."))

    s.append(P("For the industry, the implication is to price the experience, not the cure. A retreat can credibly "
               "offer a protected period, structured rest, nature, social contact and a re-entry plan. It should "
               "not claim to treat anxiety, depression or digital addiction. Claims that cross that line create "
               "regulatory and reputational exposure in multiple jurisdictions and are not supported by the "
               "evidence reviewed here."))
    return s