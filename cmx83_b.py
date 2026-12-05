# -*- coding: utf-8 -*-
"""Part B: segments, pricing, certification, personas and repeat booking."""

from cmx83_lib import P, B, tbl, mm, h1, h2, caption, source


def part_b():
    s = []

    # ------------------------------------------------------------------ 5 segments
    s.append(P("5. Segment typology and the operator landscape", h1))
    s.append(P("The sector is best understood as six segments that overlap in marketing but differ in cost, "
               "regulation and customer. The first is the off-grid cabin or glamping product: a small, often "
               "self-contained unit with a lockbox or device policy, basic kitchen and bathroom, and a three- or "
               "four-night minimum. Unplugged is the clearest Western example, with more than 50 UK locations and "
               "three in Spain, fixed three- or four-night stays and a designed-around-phone-lockout experience "
               "[6][10]. The unit is cheap to price per night but capital-intensive per seat and highly dependent "
               "on location, seasonality and maintenance."))

    s.append(P("The second is the guided residential retreat: a centre or group of rooms with a scheduled programme "
               "of workshops, movement, meditation, journaling and meals, usually led by a facilitator or small "
               "team. Zensi in Mudgee, New South Wales, sold a three-night women's programme at AUD 2,518 per "
               "person on triple share, with personal devices voluntarily surrendered in a lockbox at the opening "
               "circle [15]. Misty Mountain Lifestyle Retreat in Bellbrook was listed from AUD 3,650 for an eight-day "
               "programme [18]. These products carry higher labour costs and a stronger facilitator dependency, "
               "but they can command a higher price per guest and support repeat and group business."))

    s.append(P("The third is the wellness hotel or large property with a device policy rather than a device-free "
               "building. Villa Stéphanie in Baden-Baden, part of the Oetker Collection, was described in a 2023 "
               "roundup as having a bedside switch in each room that shuts off Wi-Fi and electronics, with rooms "
               "from GBP 520 a night [11]. Loire Valley Lodges in France offers 18 adults-only treehouses, each "
               "with a hot tub and terrace, Wi-Fi and TV-free, with radios for staff contact and an iPad loaded "
               "with a playlist, from GBP 343 a night [11]. This segment is operationally attractive because the "
               "accommodation and food operations already exist; the device policy is a differentiation layer, not "
               "a separate business. It is also the segment most exposed to the objection that a phone-free policy "
               "is a marketing gimmick if guests can use devices in the garden or the spa."))

    s.append(P("The fourth is the nature or adventure programme, where the retreat is embedded in a multi-day "
               "experience and the device restriction is one part of a broader immersion. Kokoda Youth Foundation's "
               "eight-day, seven-night programme for 12-14-year-olds costs AUD 2,000, includes six weeks of "
               "follow-up and requires parents to join the final two days [17]. Misty Mountain's eight-day offer "
               "sits in the same bracket [18]. These programmes have higher safety, transport and staffing "
               "requirements, and they serve a different buyer: a parent or school, not the traveller directly."))

    s.append(P("The fifth is the medical or clinical-adjacent wellness stay. Chiva-Som in Thailand was listed in "
               "2023 at GBP 1,689 for a three-night stay [11]. This segment typically includes medical assessment, "
               "therapies and nutrition, and it prices accordingly. It carries the highest regulatory and "
               "insurance burden because health claims, practitioner licensing and medical liability are in play. "
               "The sixth is the corporate or team offsite, usually sold per head for two or three days to an HR or "
               "learning-and-development buyer. Corporate demand can smooth seasonality and raise average group "
               "size, but it lengthens sales cycles, introduces procurement and data-protection requirements, and "
               "makes the operator dependent on a small number of accounts."))

    s.append(P("Table 3 profiles the segments using the operator and listing evidence reviewed. Price bands are "
               "published listings, not observed transaction prices. The table is a typology, not a ranking; a "
               "small cabin operator and a large wellness hotel can both be viable, but for different reasons."))

    s.append(P("Table 3. Segment typology and published price anchors", caption))
    s.append(tbl([
        ["Segment", "Typical length", "Published price anchor", "Device model", "Examples", "Main cost driver"],
        ["Off-grid cabin", "3-4 nights", "GBP 390-620 per three-night stay", "Lockbox at check-in; no Wi-Fi", "Unplugged (UK, Spain)", "Cleaning, utilities, maintenance, location"],
        ["Guided residential", "3-8 days", "AUD 2,518 per person for 3 nights; AUD 3,650 for 8 days", "Voluntary surrender in lockbox; programme-dependent", "Zensi (AU); Misty Mountain (AU); Lon Retreat (AU)", "Facilitator time, food, group activities"],
        ["Wellness hotel with policy", "1-7 nights", "GBP 343-520 per night", "Partial: room-level Wi-Fi shutdown or desk policy", "Villa Stéphanie (DE); Loire Valley Lodges (FR)", "Existing hotel overhead, F&B, policy administration"],
        ["Nature/adventure", "7-9 days", "AUD 2,000 for 8 days (youth); AUD 3,650 for 8 days", "No phones, games or feeds; optional devices for safety", "Kokoda Youth Foundation (AU); Misty Mountain (AU)", "Transport, guides, safety, insurance, youth supervision"],
        ["Medical/wellness", "3-7 nights", "GBP 1,689 for 3 nights", "Usually voluntary; clinical assessment may require contact", "Chiva-Som (TH)", "Clinical staff, therapies, accreditation, liability"],
        ["Corporate offsite", "2-3 days", "Not consistently published; per-head pricing", "Client-defined; often voluntary", "Operator corporate teams", "Sales cost, group logistics, procurement compliance"],
    ], [26 * mm, 17 * mm, 34 * mm, 34 * mm, 38 * mm, 37 * mm], font=6.9))
    s.append(P("Source: [6][10][11][15][16][17][18]. Prices are published listings in local currency and are not adjusted "
               "for taxes, transfers or season. Examples illustrate segments; they are not a census of the market.", source))

    # ------------------------------------------------------------------ 6 pricing
    s.append(P("6. Pricing, duration and amenity bundles", h1))
    s.append(P("Published prices cluster into three tiers. The entry tier is the self-catering or simply managed "
               "off-grid cabin, with a three-night minimum and a price in the low hundreds per person. The mid "
               "tier is the guided residential retreat with scheduled activities, full board and a named facilitator, "
               "priced from the mid-hundreds to about one thousand per person per week. The premium tier is the "
               "medical or luxury wellness stay, priced per three or seven nights at a level that reflects clinical "
               "staff, therapies and accommodation quality. The spread is large enough that the same buyer can be "
               "served by very different products, which is why aggregate market-size figures are so easy to "
               "misread."))

    s.append(P("Duration follows a similar logic. Three nights is the modal format in the cabin segment, and it is "
               "also the shortest stay that allows a genuine break from routine: the first day is usually "
               "settlement and the last is re-entry. The Offline Club's French product is a five-day unstructured "
               "stay priced at EUR 895-1,125, with no fixed programme and no wake-up alarms [12]. The Australian "
               "examples run longer: an eight-day youth programme at AUD 2,000 and an eight-day lifestyle retreat "
               "from AUD 3,650 [17][18]. Longer stays raise the price per person but can lower the cost per "
               "variable night if food and facilitator time are fixed. The strategic trade-off is acquisition cost: "
               "a three-night product is easier to impulse-book but more exposed to discounting, while a seven-day "
               "product is harder to sell but supports a better margin per guest."))

    s.append(P("Amenity bundles explain more of the price difference than star rating does. At the basic end, the "
               "Unplugged cabin offers a fully equipped kitchen, hot shower, toiletries, log burner and fire pit, "
               "with an old-style Nokia for emergencies, a camera and a map [11]. At the mid end, the programme adds "
               "yoga, breathwork, sound therapy, women's circles, workshops and meals, as at Zensi [15]. At the "
               "premium end, the bundle adds clinical assessment, medical supervision, spa therapies and "
               "concierge logistics, as at Chiva-Som and The Ranch La Puerta [11]. The device policy itself is "
               "usually not a paid add-on; it is the condition of the product. Booking.com's partner guidance "
               "spotlights digital-detox hotels as a category and treats the device policy as a core amenity "
               "rather than a compliance note [4]. That matters for cost modelling because the operator cannot "
               "price the lockbox separately, and because the guarantee of connectivity loss is a service "
               "obligation, not a feature that can be optional."))

    s.append(P("Two pricing practices are worth flagging. First, published prices often exclude transfers, "
               "equipment hire, insurance and supplements; a GBP 450 cabin can become a GBP 650 trip once a "
               "transfer and a deposit are added. Second, weekend and holiday rates can be substantially higher. "
               "The Independent reported that Unplugged's Monty cabin in Hertfordshire was GBP 445 for three nights "
               "on weekdays and GBP 580 at weekends, while the coastal Barclay and Wilfred cabins in Somerset "
               "started at GBP 540 and the food-focused Archie cabin from GBP 620 [6][7][9]. A single headline "
               "price therefore understates the seasonal range and overstates the affordability of a mid-week "
               "booking."))

    s.append(P("Table 4 sets out the price anchors used in this report. The per-night column is a simple division "
               "of the published package by the stated number of nights; it is a planning aid, not a rate card. "
               "Currency is left local to avoid implying a precise conversion."))

    s.append(P("Table 4. Price anchors, durations and device policies", caption))
    s.append(tbl([
        ["Property or operator", "Country", "Length", "Published price", "Per night", "Device and amenity notes"],
        ["Unplugged", "UK (50+ locations) and Spain (3)", "3-4 nights", "GBP 390-620 per stay", "GBP 130-207", "Lockbox, no Wi-Fi, kitchen, wood burner, fire pit; emergency Nokia, camera, map"],
        ["The Offline Club", "France (Eymet)", "5 days", "EUR 895-1,125", "EUR 179-225", "No phones, no wake-up alarms; unstructured, no fixed programme"],
        ["Zensi", "Australia (Mudgee, NSW)", "3 nights", "AUD 2,518 per person, triple share", "AUD 839", "Devices in lockbox at opening circle; circles, yoga, breathwork, sound therapy"],
        ["Misty Mountain", "Australia (Bellbrook, NSW)", "8 days", "AUD 3,650", "AUD 456", "Lifestyle and health programme; group setting"],
        ["Villa Stéphanie", "Germany (Baden-Baden)", "Per night", "GBP 520 per night", "GBP 520", "Bedside switch cuts Wi-Fi and electronics; spa and medical treatments"],
        ["Loire Valley Lodges", "France", "Per night", "GBP 343 per night", "GBP 343", "18 treehouses, Wi-Fi and TV-free, radios, preloaded iPad, hot tub, terrace"],
        ["Chiva-Som", "Thailand", "3 nights", "GBP 1,689", "GBP 563", "Wellness and health resort; therapies and assessment"],
        ["The Ranch La Puerta", "Mexico", "7 nights", "GBP 3,200 per week", "GBP 457", "Luxury wellness retreat; full programme"],
        ["Retreat Urlaub listings", "Germany", "3-8 days", "EUR 190-3,299; average about EUR 1,091", "Varies", "Accommodation, meals and programme; broad quality range"],
        ["Neuhermsdorf detox retreat", "Germany", "3/4/5 days", "US$477 / 705 / 933 per person", "US$159 / 176 / 187", "Programmed detox retreat; breakfast and dinner"],
        ["Kokoda Youth Foundation", "Australia (Kokoda Park)", "8 days, 7 nights", "AUD 2,000", "AUD 250", "Ages 12-14; no phones, games or feeds; six-week follow-up; parents join final two days"],
    ], [28 * mm, 27 * mm, 20 * mm, 32 * mm, 20 * mm, 61 * mm], font=6.8))
    s.append(P("Source: [6][7][8][9][10][11][12][13][14][15][17][18]. Per-night values are author calculations from "
               "published package prices. Listings may exclude transfers, insurance, supplements and taxes.", source))

    # ------------------------------------------------------------------ 7 certification
    s.append(P("7. Certification and quality assurance", h1))
    s.append(P("There is no regulator for digital detox retreats and no mandatory certification to operate one. "
               "Quality assurance therefore comes from a patchwork of private credentials, insurance, business "
               "licensing and consumer law. That is a structural weakness: a customer cannot verify competence "
               "from the word 'certified' alone, and a business can be sold on a certificate that carries no "
               "recognized external standing."))

    s.append(P("The strongest credential found is the Consciously Digital Institute programme, which states that it "
               "is approved by the International Coach Federation for continuing coach education and by the National "
               "Board for Health and Wellness Coaching, with 70 hours of CCE and 35.5 CEs, delivered across three "
               "levels over about nine months, with an in-person fundamentals component in Barcelona [35]. The "
               "programme's capstone explicitly includes a digital detox retreat as a sample project, which is "
               "evidence that retreat design is part of the curriculum rather than an afterthought [35]. The "
               "Digital Resilience Lab sells a US$1,999 certification covering sleep, stress, neuroscience, "
               "behaviour change and the organisation of digital wellness events and retreats [36]. It is a "
               "practitioner credential, but the reviewed page does not claim external accreditation."))

    s.append(P("A third model is adjacent rather than specific. Treeming's Shinrin-Yoku guide certification is "
               "recognized by ICAHP, IPHM, the CPD Group and IAOTH, and includes a digital detox module on "
               "restoring attention and reconnecting with nature [37]. This is a nature-guide qualification with a "
               "relevant module, not a standalone detox credential. The contrast with the Certified Digital Detox "
               "Coach offered by the Global Leadership Institute is instructive: the provider states that the "
               "certificate is not accredited or endorsed by any external body or regulator and that it does not "
               "claim CPD accreditation [38]. That transparency is better than a vague 'internationally recognized' "
               "claim, but it also shows how little external validation a certificate can carry."))

    s.append(P("For a new entrant, the practical implication is to credential the people, not the brand. A facilitator "
               "with a recognized coaching or health-coaching accreditation, first-aid and mental-health-first-aid "
               "training, safeguarding certification where minors are involved, and documented clinical escalation "
               "protocols is more defensible than a corporate logo. Insurance should be disclosed, including cover "
               "for device loss or damage and for illness or injury. If the operator makes health claims, it should "
               "route them through a qualified clinician and comply with advertising rules in each market."))

    s.append(P("Table 5 compares the credentials reviewed. The comparison is deliberately about what each provider "
               "claims, not about the quality of the individual trainer, which a certificate cannot establish."))

    s.append(P("Table 5. Certification and accreditation comparison", caption))
    s.append(tbl([
        ["Credential", "Provider", "Duration and cost", "Accreditation claim", "Relevance to retreat delivery"],
        ["Consciously Digital Institute Coach Training", "Consciously Digital Institute", "About 9 months, three levels; fee not stated in the reviewed page", "Approved by ICF for CCE (70 hours) and NBHWC (35.5 CEs)", "High: coaching, retreat design and capstone project"],
        ["Digital Resilience certification", "Digital Resilience Lab", "Not stated; US$1,999", "No external accreditation claimed on the reviewed page", "Medium: covers retreat design, sleep, stress and behaviour change"],
        ["Certified Shinrin-Yoku Guide", "Treeming", "Not stated", "Recognized by ICAHP, IPHM, CPD Group and IAOTH", "Medium: nature-guide qualification with a digital detox module"],
        ["Certified Digital Detox Coach", "Global Leadership Institute", "8 weeks; fee not stated", "Explicitly not accredited or endorsed by any external body; no CPD claim", "Low as a quality guarantee; useful as a structured syllabus only"],
    ], [38 * mm, 32 * mm, 32 * mm, 42 * mm, 46 * mm], font=7.0))
    s.append(P("Source: [35][36][37][38]. Accreditation status was taken from the providers' own descriptions as "
               "accessed in December 2026; status can change and should be re-verified before contracting.", source))

    # ------------------------------------------------------------------ 8 personas
    s.append(P("8. Demand-side personas and repeat-booking patterns", h1))
    s.append(P("Public data describe the market; they do not describe the buyer. Four personas emerge from the "
               "evidence and from the product design visible in the listings. They are analytical constructs, not "
               "survey segments, and each should be validated with operator data before it is used for pricing "
               "decisions."))

    s.append(P("The first is the burned-out professional, typically 32-45, urban, highly connected and with "
               "disposable income. This buyer is often the classic Unplugged customer: a three- or four-night "
               "escape near a city, with a lockbox, no Wi-Fi and a simple programme [6][10]. The buying trigger "
               "is a specific period of work stress or a life transition, not a general interest in wellness. "
               "The channel is direct booking or a large online travel marketplace, and the key objection is "
               "cost relative to a normal holiday. This persona has the highest willingness to pay per night and "
               "the lowest tolerance for a gimmicky brand."))

    s.append(P("The second is the screen-anxious younger adult, typically 18-27. This group is over-represented in "
               "survey responses about screen-time concern: 85 per cent of UK 16-24-year-olds said their screen "
               "time was too high at least occasionally, against 29 per cent of those aged 75 and over [31]. But "
               "the same group is price-sensitive and socially motivated. A three-day group programme, a shared "
               "comfortable cabin or a short online-plus-in-person format may fit better than an expensive private "
               "retreat. The buying trigger is a social norm or a peer recommendation; the channel is social media "
               "and influencer content, which is awkward for a category built on not using screens. The key "
               "objection is that the retreat itself is a performance of wellness rather than a real break."))

    s.append(P("The third is the family with a tween or teenager, typically 38-50. This buyer is concerned with "
               "behaviour, sleep and confidence rather than with meditation. The Kokoda programme is a useful "
               "reference point: eight days, no phones, games or feeds, six weeks of follow-up and parents joining "
               "the final two days, at AUD 2,000 [17]. The buying trigger is a developmental concern and a school "
               "holiday; the channel is word of mouth, community organizations and trusted educators. The key "
               "objections are safety, supervision, cost and whether the follow-up is real. This segment has the "
               "highest trust requirement and the longest decision cycle."))

    s.append(P("Table 6 summarises the personas with the spend and channel evidence that supports each. Spend "
               "ranges are derived from the published listings and are indicative, not surveyed."))

    s.append(P("Table 6. Demand-side personas", caption))
    s.append(tbl([
        ["Persona", "Profile", "Indicative spend", "Buying trigger", "Channel", "Key objection"],
        ["Burned-out professional", "32-45, urban, high income, heavy device use", "GBP 400-1,600 for 3-4 nights", "Work stress, life transition, scheduled rest", "Direct booking, marketplaces", "Price versus a normal holiday"],
        ["Screen-anxious younger adult", "18-27, price-sensitive, socially connected", "GBP 200-900 for 3-5 days", "Peer norm, recommendation, screen-time concern", "Social media, influencers, friends", "Feels like a wellness performance"],
        ["Family with a tween or teen", "38-50, safety-focused, holiday-planning", "AUD 2,000 per child for 8 days; family costs higher", "Developmental concern, school holiday", "Word of mouth, community, schools", "Safety, supervision, follow-up value"],
        ["Corporate buyer", "HR, L&D or people lead, 40-55, team decision", "Per-head offsite, not consistently published", "Team development, retention, engagement", "Direct sales, referrals", "Procurement, data, accessibility, perceived punitiveness"],
    ], [30 * mm, 34 * mm, 34 * mm, 34 * mm, 34 * mm, 36 * mm], font=6.9))
    s.append(P("Source: [17][31][32] and published listings; spend ranges are author estimates from the price anchors "
               "in Table 4. They are not observed transaction data.", source))

    s.append(P("Repeat-booking is the weakest area of public evidence. No operator reviewed discloses a retention "
               "rate, and the academic studies measure short interventions, not lifetime value. The report "
               "therefore uses a bounded model with explicit assumptions. The base case assumes a first-order "
               "contribution of GBP 202.50 from a GBP 450 average package at a 45 per cent contribution margin, "
               "a 30 per cent share of customers making a repeat purchase within three years, 1.8 orders per "
               "repeater, and a repeat-order contribution of GBP 189.00. Customer acquisition cost is assumed at "
               "GBP 180.00. These are planning assumptions, not observations."))

    s.append(P("Under those assumptions, the base-case lifetime value per acquired customer is about GBP 304.60, "
               "giving an LTV-to-CAC ratio of 1.69. That is thin for a capital-light hospitality business and "
               "leaves little room for a bad acquisition quarter. At a 20 per cent repeat rate, LTV falls to about "
               "GBP 270.50 and the ratio to 1.50; at 45 per cent, LTV rises to about GBP 355.60 and the ratio to "
               "1.98. The model suggests that repeat and referral revenue are not a nice-to-have: a ten-point shift "
               "in the repeat rate moves the ratio by about 0.2, which is larger than most cost-saving levers a "
               "small operator controls. It also suggests that raising the average order value, through longer "
               "stays or add-on programmes, may be more effective than discounting to win first-time guests."))

    s.append(P("The model should be read with three caveats. It assumes no seasonality effect, no churn before the "
               "third year and no cost of serving repeat guests; all of those would lower LTV. It assumes the "
               "same contribution margin on repeat orders, although returning guests often cost less to acquire "
               "and may cost more to serve if they choose longer stays. And it treats a repeat purchase as a "
               "complete event, whereas the real question is whether the second stay renews the brand or simply "
               "satisfies a one-off need. Operators should measure second-booking rate within twelve months, not "
               "three-year lifetime value, because that is the number they can influence in a season."))

    s.append(P("Table 7 shows the sensitivity. The values are model outputs and are labelled as such; they are not "
               "industry benchmarks."))

    s.append(P("Table 7. Repeat-booking and lifetime-value scenarios", caption))
    s.append(tbl([
        ["Scenario", "Repeat rate", "Orders per repeater", "First-order contribution", "Repeat contribution", "LTV per customer", "Assumed CAC", "LTV/CAC"],
        ["Low", "20%", "1.8", "GBP 202.50", "GBP 68.04", "GBP 270.54", "GBP 180.00", "1.50"],
        ["Base", "30%", "1.8", "GBP 202.50", "GBP 102.06", "GBP 304.56", "GBP 180.00", "1.69"],
        ["High", "45%", "1.8", "GBP 202.50", "GBP 153.09", "GBP 355.59", "GBP 180.00", "1.98"],
    ], [22 * mm, 22 * mm, 30 * mm, 32 * mm, 30 * mm, 30 * mm, 26 * mm, 24 * mm], font=7.0))
    s.append(P("Source: author's model. Assumptions: GBP 450 average package, 45% contribution margin on first and "
               "repeat orders, GBP 189.00 repeat-order contribution, GBP 180.00 acquisition cost. Model output, not "
               "observed data.", source))
    return s