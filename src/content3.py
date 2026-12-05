from report_build import mm

BLOCKS = [
("h1", "7. Affordability in relative purchasing-power terms"),
("p", "A flat US$ price is a poor measure of access when national incomes differ by more than an order of magnitude. The ITU therefore expresses price baskets as a share of gross national income per capita, and sets a benchmark of 2 per cent for entry-level broadband in developing countries [3][4]. In 2026 the median data-only mobile basket fell to 1.2 per cent of GNI per capita and the fixed-broadband basket to 2.3 per cent, down from 1.3 and 2.5 per cent respectively, but only 138 of 202 economies met the mobile target and 91 of 192 met the fixed target, while three in ten met neither [3]. Subscribers in low-income economies spend about 20 times the share of income on a fixed-broadband basket as high-income subscribers do, and lower-middle-income subscribers more than seven times as much; the fixed basket costs the equivalent of more than one quarter of average income in a low-income economy [3]."),

("p", "Device costs bind before service costs. The median entry-level internet-enabled handset cost about 16 per cent of monthly income across low- and middle-income countries in 2024, and a US$30 handset could make devices affordable for up to 1.6 billion people in the usage gap; rural respondents were 29 per cent less likely than urban respondents to own an internet-enabled phone on average [5]. For satellite internet, the hardware kit is a large share of first-year cost, which favours institutional and shared models over individual consumer subscriptions."),

("table", {
 "caption": "Table 4a. Cost-accessibility comparison of published LEO plans in target markets (list prices, indicative)",
 "header": ["Market", "Plan", "Monthly price", "Hardware kit", "Notes"],
 "rows": [
  ["Kenya", "Residential Lite / Residential", "US$30.70 / US$49.90", "US$383.40", "List price, 26 Nov 2026; taxes and shipping excluded [31]"],
  ["Bangladesh", "Residential Lite / Residential", "Tk 4,200 / Tk 6,000 (about US$34 / US$48)", "US$395.70", "Plans documented by BTRC and press; up to 10x local broadband [17][18][31]"],
  ["Peru", "100 Mbps / Max", "US$43 / US$51.70", "US$415.80", "Promotional kit pricing noted by price tracker [31]"],
  ["Cook Islands", "Residential", "About US$59", "Not stated", "JICA survey; voucher purchasing available [9]"],
  ["India", "Not launched", "No published price; INR 8,600 and INR 34,000 were a configuration error, not pricing", "Not stated", "Awaiting approvals and spectrum [27][28]"],
 ],
 "widths": [24*mm, 32*mm, 40*mm, 24*mm, 62*mm]
}),

("table", {
 "caption": "Table 4b. Relative purchasing-power context for affordability and adoption",
 "header": ["Indicator", "Published value", "Target or comparison", "Source"],
 "rows": [
  ["Fixed-broadband basket, global median", "2.3 per cent of GNI per capita (2026)", "2 per cent target; 91 of 192 economies meet", "[3]"],
  ["Data-only mobile basket, global median", "1.2 per cent of GNI per capita (2026)", "2 per cent target; 138 of 202 economies meet", "[3]"],
  ["Low-income economies", "Fixed basket above 25 per cent of average income; about 20 times the high-income income share", "Three in ten economies meet neither target", "[3]"],
  ["Entry-level handset, LMIC median", "16 per cent of monthly income (2024)", "US$30 device could reach 1.6 billion people in the usage gap", "[5]"],
  ["Bangladesh consumer plans", "Up to 10 times local broadband", "3,469 subscribers after eight months", "[17]"],
  ["Nunavut service", "Subsidy-dependent universal service; 50/10 Mbps target", "US$27 million for 25 communities", "[23]"],
 ],
 "widths": [40*mm, 55*mm, 50*mm, 17*mm]
}),

("p", "Three reader-facing conclusions follow. First, the absolute cost of a LEO connection is moderate for higher-income households and prohibitive for the poorest quintile; the ITU's own data show that affordability gaps are concentrated in low-income economies rather than spread evenly [3]. Second, hardware and devices, not the monthly subscription, are often the decisive barrier, which means that a plan price alone misrepresents access [5]. Third, community and institutional procurement can lower cost per user substantially: a US$40 monthly plan over three years plus a US$400 kit costs about US$1,840 per connection (analyst estimate). Distributed across 500 learners, that is about US$1.23 per learner per year, before maintenance and training, which is why school and clinic procurement is the most promising development pathway. This arithmetic is illustrative and assumes a three-year life and full utilisation; it is not a budget estimate for any programme."),

("h1", "8. Infrastructure dependency and regulatory friction"),
("p", "LEO reduces the need for local excavation and fibre, but it does not eliminate dependency. Services still depend on a constellation, ground stations and gateways, spectrum authorisation, billing systems and a legal market for terminals. In Nigeria, only a few ground stations serve the continent, including Ikire and Lekki in Nigeria, Accra in Ghana and Nairobi in Kenya, and latency improvements of roughly 30 milliseconds were attributed to the Nairobi station [14]. That concentration creates a single-point-of-failure risk for whole regions and gives gateway locations strategic value."),

("p", "Capacity, not just coverage, is a constraint. Nigeria recorded median downloads of about 48 to 49 Mbps with uploads near 15 Mbps, placing it among the slower markets, while Nunavut users describe an oversubscribed service [14][16][24]. Oversubscription matters for development because a link that is fast at 3 a.m. and congested during a school lesson is not fit for education or telehealth. Weather and power compound the problem: Arctic and mountainous sites need robust installation and reliable local power, and a dish is useless without electricity."),

("p", "Regulatory friction operates at several layers. Licensing and spectrum can delay service indefinitely, as in India, where approvals were in place by late 2025 but commercial service still required final approvals and assigned spectrum in December 2026 [27][28]. Data protection and sovereignty rules can drive bans, as in Bolivia in 2023, before a 2025 decree reversed course [21][25]. Import duties and customs treatment of terminals add to kit cost, and small states often depend on a single reseller, which weakens price competition and customer redress [9][32]. The result is a market where the technology is available but the operating environment is fragmented."),

("h1", "9. Policy and programme recommendations"),
("p", "The following recommendations are aimed at governments, regulators and NGOs that are considering connectivity-led development programmes. They assume that LEO is one input among several and that procurement should be outcomes-based."),
("b", [
 "Fund the whole service, not the dish. Budget for terminals, installation, power, maintenance, training and backhaul together, with multi-year funding so that a terminal is not abandoned after grant period. Success indicator: percentage of funded sites still connected and in use after 24 months.",
 "Use vouchers and equity mechanisms for households, co-funding devices where the evidence shows the device gap dominates. Cap household contributions so that the effective cost of entry-level service is measured against the 2 per cent affordability benchmark rather than against a national average.",
 "Mandate interoperability, roaming and open access where a state is a major customer. Require published speed, latency and outage data, and prevent a single reseller from controlling both terminal supply and service. Success indicator: number of authorised providers and median price dispersion.",
 "Clarify licensing on a published timetable with interim service rules. Uncertainty is itself a cost: it deters investment and pushes users to unauthorised kits, as in Bolivia and Niue. Success indicator: time from application to operating licence and number of provisional-service approvals.",
 "Invest in complementary assets before promising transformation. Devices, solar power, digital skills and teacher or clinician training determine whether connectivity changes practice. The Kenyan pilot's device ratios are the benchmark: 89 per cent of schools had more than five learners per device [19].",
 "Measure outcomes independently and publish them. Track enrolment and completion, small-business revenue or turnover, telehealth utilisation and completion, and labour-market participation, disaggregated by sex, age and remoteness. Do not rely on subscriber counts alone, which can include multiple lines per household [6].",
 "Sequence satellite with terrestrial fibre and backhaul. Use LEO for first-mile, island and disaster-resilience roles, and plan fibre or fixed wireless where density supports it. Avoid treating satellite as a substitute for universal service funding, and avoid stranded assets when fibre arrives.",
 "Pool procurement and support community networks. NGOs and local governments can aggregate demand for terminals and training, negotiate service levels, and maintain local content and skills. Pooled purchasing can reduce kit costs and improve after-sales support more reliably than isolated household purchases.",
]),

("h1", "10. Conclusions"),
("p", "This report set out to determine what is known about the economic development impact of LEO satellite internet in remote communities across five regions. The defensible answer is that the technology reliably removes a connectivity constraint where it is licensed, powered and supported by devices, but that the evidence for broader development outcomes is thinner than marketing claims suggest. Connectivity has been shown to change teaching practice and access to information within weeks. It has not been shown, at scale, to raise incomes or enrolment on its own."),

("p", "The deployment picture is mature for Starlink and OneWeb and still contingent for Amazon Leo. Operator accounts show rapid subscriber growth, falling revenue per user and a shift toward enterprise, government and aviation demand, which are less price-sensitive segments. Development-oriented programmes are strongest where they are institutional: school networks, clinic links, public Wi-Fi hotspots and government backhaul. These models reach people who would not buy a consumer plan, and they create a basis for later household adoption."),

("p", "Affordability is the decisive variable. Coverage gaps have narrowed in many places, but cost, devices, skills and relevance now separate the connected from the connected-and-using. The ITU's 2 per cent benchmark and the observed concentration of cost burdens in low-income economies imply that subsidy, vouchers and public procurement are not ancillary to the model; they are the mechanism by which LEO becomes a development instrument rather than a premium service for better-off rural residents."),

("p", "The policy agenda is therefore about design and measurement, not launch capacity. Governments should fund whole-service packages, require transparency and interoperability, clarify licensing quickly, and invest in complementary assets. NGOs should pool procurement, support community operations and insist on independent evaluation. Researchers should report learning, income and health outcomes with control groups, and distinguish satellite-specific effects from the broader broadband literature. If those conditions are met, LEO can be a credible bridge to the services that remote communities need; if they are not, it will remain an expensive way to deliver connectivity to a small number of users."),

("h1", "References"),
("p", "All sources were retrieved and are public. Citations in the text correspond to the numbers below."),
("ref", "1. ITU and UNESCO (2024). The State of Broadband 2024: Leveraging AI for Universal Connectivity. International Telecommunication Union. https://www.itu.int/dms_pub/itu-s/opb/pol/S-POL-BROADBAND.29-2024-PDF-E.pdf"),
("ref", "2. ITU (2024, 27 November). Connectivity and 5G coverage increase worldwide; one-third of population remains offline, mainly in rural areas (Facts and Figures 2024). International Telecommunication Union. https://www.itu.int/en/mediacentre/Pages/PR-2024-11-27-facts-and-figures.aspx"),
("ref", "3. ITU (2026). Affordability of ICT services. International Telecommunication Union. https://www.itu.int/itu-d/reports/statistics/2026/10/13/ff26-affordability-of-ict-services/"),
("ref", "4. ITU. Affordable connectivity: backgrounder. International Telecommunication Union. https://www.itu.int/en/mediacentre/backgrounders/Pages/affordability.aspx"),
("ref", "5. GSMA (2025). The State of Mobile Internet Connectivity 2025: Affordability of Internet-Enabled Handsets and Data. GSMA. https://www.gsma.com/somic/wp-content/uploads/2025/11/The-State-of-Mobile-Internet-Connectivity-2025-Affordability-of-Internet-Enabled-Handsets-and-Data.pdf"),
("ref", "6. SpaceX (2026). SpaceX Reports Third Quarter 2026 Results (earnings release filed with the SEC). Space Exploration Technologies. https://www.sec.gov/Archives/edgar/data/1181412/000162828026066482/spaceexplorationtechnologi.htm"),
("ref", "7. Eutelsat Communications (2026). Universal Registration Document FY2025-26. Eutelsat Communications. https://www.eutelsat.com/system/files/2026-10/DOC_EUTELSAT_Universal-Registration-Document_2025-26_EN_231026.pdf"),
("ref", "8. Eutelsat Communications (2025, 5 August). Full Year 2024-25 Results. Euronext. https://live.euronext.com/en/products/equities/company-news/2025-08-05-eutelsat-communications-full-year-2024-25-results"),
("ref", "9. JICA (2024). Data Collection Survey for Improving Digital Connectivity and Cybersecurity in the Pacific Island Countries: Final Report. Japan International Cooperation Agency. https://openjicareport.jica.go.jp/pdf/1000057177.pdf"),
("ref", "10. (2026). Communication Satellite Access in the Pacific: Current Status and Prospects. Applied Spatial Analysis and Policy. https://doi.org/10.1002/app5.70086"),
("ref", "11. Mack, E.A., Loveridge, S., Keene, T., and Mann, J. (2024). A Review of the Literature About Broadband Internet Connections and Rural Development (1995-2022). Technology in Society. https://doi.org/10.1177/01600176231202457"),
("ref", "12. Columbia Center on Sustainable Investment (2022). The impact of broadband on poverty reduction in rural Ecuador. Columbia Business School CITI Working Paper. https://business.columbia.edu/sites/default/files-efs/imce-uploads/CITI/Articles/1-s2.0-S0736585322001381-main.pdf"),
("ref", "13. Roodman, D. (2024). The Arrival of Fast Internet and Employment in Africa. arXiv:2401.13694. https://arxiv.org/pdf/2401.13694"),
("ref", "14. Eyenga, G.M. (2026). Satellite Internet and the Disruption of Telecommunications Infrastructures in Cameroon. DOI: 10.1177/03063127251395006."),
("ref", "15. Ookla (2025, 24 November). Starlink Ignites Internet Fiesta in Rural Latin America. https://www.ookla.com/articles/starlink-ignites-internet-fiesta-in-rural-latin-america"),
("ref", "16. Ookla (2026). Starlink's Expansion and Improving Speeds in Africa Sparks New Telco-LEO Partnerships. https://www.ookla.com/articles/starlink-ssa-q1-2026"),
("ref", "17. The Daily Star (2026). Starlink in Bangladesh: Blazing fast, but few can afford. https://www.thedailystar.net/business/news/starlink-bangladesh-blazing-fast-few-can-afford-4150951"),
("ref", "18. Business Times Bangladesh (2025, 27 October). Starlink Logs 1,800 Subscribers in Bangladesh; US$2.5M Deals. https://www.businesstimes-bd.com/technology/596"),
("ref", "19. ITWeb Africa (2026, 11 June). Starlink transforms classrooms in Kenya, device gap persists. https://itweb.africa/article/starlink-transforms-classrooms-in-kenya-device-gap-persists/xnklOqz1RYbM4Ymz"),
("ref", "20. Space in Africa (2026, 10 June). Starlink Connects 30 Kenyan Schools Across 30 Districts in Initiative Originated by Grow X Education and CEMASTEA. https://spaceinafrica.com/2026/06/10/starlink-connects-30-kenyan-schools-across-30-districts-in-initiative-originated-by-grow-x-education-and-cemastea/"),
("ref", "21. Associated Press (2025, 23 December). Bolivia lifts restrictions on satellite companies like Starlink to upgrade its internet connectivity. https://apnews.com/article/bolivia-paz-internet-starlink-kuiper-spacex-ecbce966d029117126eaae9ed81d4317"),
("ref", "22. BNamericas (2026, 16 September). Honduras, Peru, Bolivia and Argentina join Starlink agreements. https://www.bnamericas.com/en/news/starlink-dominates-rural-connectivity-deals-across-latin-america"),
("ref", "23. Nunatsiaq News (2023). Northern firm gets up to nearly US$27M to speed up Nunavut's internet. https://nunatsiaq.com/stories/article/northern-firm-gets-up-to-nearly-27m-to-speed-up-nunavuts-internet/"),
("ref", "24. CBC News. Experts highlight the 'double-edged nature' of Starlink in the North. https://www.cbc.ca/news/canada/north/experts-highlight-the-double-edged-nature-of-starlink-in-the-north-9.7396802"),
("ref", "25. Rest of World (2025). Tired of spotty internet, Bolivians are smuggling in Starlink. https://restofworld.org/2025/bolivians-smuggle-starlink-to-escape-china-backed-internet"),
("ref", "26. (2025). Low Earth Orbit Communication Satellites. PubMed Central, PMC12079055. https://pmc.ncbi.nlm.nih.gov/articles/PMC12079055/"),
("ref", "27. Starlink. Starlink in India: Help Centre. SpaceX. https://starlink.com/support/article/a15120a5-e941-378d-0540-cb02ac8929dd"),
("ref", "28. Business Today (2026, 3 December). Starlink says it has accepted all India security conditions, awaits final approvals for launch. https://www.businesstoday.in/technology/news/story/starlink-says-it-has-accepted-all-india-security-conditions-awaits-final-approvals-for-launch-571122-2026-12-03"),
("ref", "29. Arctic Centre (2025). Arctic Telecommunications Infrastructure: Past, Present and Future. Seminar report. https://arcticcentre.org/wp-content/uploads/sites/9/2025/11/Tietoliikenne__Seminar-Report.pdf"),
("ref", "30. TechXplore (2023). In just a few months, satellite internet has reshaped web access in rural Alaska. https://techxplore.com/news/2023-08-months-satellite-internet-reshaped-web.html"),
("ref", "31. Starlink-prices.com (2026, updated 26 November). Starlink Residential Prices by Country. Third-party list-price comparison; indicative only. https://www.starlink-prices.com/personal/residential/usd/low"),
("ref", "32. ABC News (Australia) (2026). Starlink is transforming Pacific internet access, but in some countries it's still illegal. https://www.abc.net.au/pacific/starlink-pacific-internet-access-but-illegal-some-places/105409640"),
]
