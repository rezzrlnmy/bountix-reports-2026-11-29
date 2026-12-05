#!/usr/bin/env python3
"""Build the Bountix research report for bounty cmxahw2c300cwo30xb70en03k.

Digital nomad visa programs: economic impact and regulatory challenges for local
hospitality and rental markets. A4, 8 pages, 16 numbered references.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak,
)

OUT = ("/root/.hermes/cache/scratch/bountix-reports/"
       "bountix_cmxahw2c300cwo30xb70en03k.pdf")

NAVY = HexColor("#12314f")
TEAL = HexColor("#0f6b6b")
SAND = HexColor("#f2ede4")
LIGHT = HexColor("#eef3f7")
GREY = HexColor("#4a5560")
LINE = HexColor("#b9c4cc")

ss = getSampleStyleSheet()
body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.9, leading=11.5,
    alignment=4, spaceAfter=4.6, textColor=HexColor("#1b2430"),
)
small = ParagraphStyle("small", parent=body, fontSize=7.8, leading=10.2, textColor=GREY,
                      alignment=4, spaceAfter=4)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14.5,
                   leading=17.5, textColor=NAVY, spaceBefore=11, spaceAfter=5, keepWithNext=1)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.8,
                   leading=13.5, textColor=TEAL, spaceBefore=8, spaceAfter=3.5, keepWithNext=1)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3.0)
ref = ParagraphStyle("ref", parent=body, fontSize=7.7, leading=9.2, alignment=4,
                    leftIndent=14, firstLineIndent=-14, spaceAfter=2.2)
cap = ParagraphStyle("cap", parent=small, fontSize=7.5, leading=9.8, spaceBefore=2, spaceAfter=7)
meta = ParagraphStyle("meta", parent=body, fontSize=8.4, leading=11.6, alignment=0,
                     textColor=HexColor("#26313c"), spaceAfter=2.4)
callout_t = ParagraphStyle("ct", parent=body, fontName="Helvetica-Bold", fontSize=9.6,
                          leading=12.4, textColor=NAVY, alignment=0, spaceAfter=2)
callout_b = ParagraphStyle("cb", parent=body, fontSize=9.0, leading=11.9, alignment=0,
                          spaceAfter=0, textColor=HexColor("#1b2430"))
th = ParagraphStyle("th", parent=body, fontSize=7.4, leading=9.4, textColor=white,
                   alignment=0, spaceAfter=0)
td = ParagraphStyle("td", parent=body, fontSize=7.4, leading=9.4, alignment=0, spaceAfter=0)
cover_title = ParagraphStyle("ctitle", parent=ss["Title"], fontName="Helvetica-Bold",
                            fontSize=23, leading=27, textColor=white, alignment=0, spaceAfter=0)
cover_sub = ParagraphStyle("csub", parent=body, fontSize=11.0, leading=14.2,
                          textColor=HexColor("#dfe8ee"), alignment=0, spaceAfter=0)
kick = ParagraphStyle("kick", parent=meta, fontName="Helvetica-Bold", fontSize=8.2, leading=10,
                     textColor=HexColor("#9fc7c4"), alignment=0, spaceAfter=3)


def p(t, s=body):
    return Paragraph(t, s)


def b(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def table(header, rows, widths, zebra=True):
    data = [[Paragraph(h, th) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), td) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(st))
    return [Spacer(1, 4), t, Spacer(1, 6)]


def callout(title_text, text):
    inner = [Paragraph(title_text, callout_t), Paragraph(text, callout_b)]
    t = Table([[inner]], colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.9, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return [Spacer(1, 4), t, Spacer(1, 8)]


def on_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(LINE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 15 * mm, 192 * mm, 15 * mm)
    canv.setFont("Helvetica", 7.0)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 11 * mm,
                   "Digital nomad visa programs: economic impact and regulatory challenges | "
                   "Bountix report | 5 December 2026")
    canv.drawRightString(192 * mm, 11 * mm, "Page %d" % doc.page)
    canv.restoreState()


story = []

# ------------------------------------------------------------------ cover
story.append(Table(
    [[[
        Paragraph("BOUNTIX RESEARCH REPORT", kick),
        Paragraph("Digital Nomad Visa Programs: Economic Impact and Regulatory "
                  "Challenges for Local Hospitality and Rental Markets", cover_title),
        Paragraph("Evidence on consumption, housing and service demand in destinations "
                  "that are not reliant on mass tourism, with policy design, stakeholder "
                  "perception and the limits of the evidence base", cover_sub),
    ]]],
    colWidths=[174 * mm],
))
story[-1].setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), NAVY),
    ("LEFTPADDING", (0, 0), (-1, -1), 12),
    ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ("TOPPADDING", (0, 0), (-1, -1), 16),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
]))
story.append(Spacer(1, 10))

story.append(p(
    "<b>Prepared for:</b> Bountix research report (bounty cmxahw2c300cwo30xb70en03k). "
    "<b>Date:</b> 5 December 2026. <b>Review window:</b> 2021-2026, with programme rules "
    "checked as at the date of issue. <b>Method:</b> rapid, purposive review of official "
    "programme rules, international guidance and published market evidence. "
    "<b>Citation style:</b> bracketed numbers keyed to Section 10. Every figure is attributed "
    "to a named source and URL in that list; figures derived by calculation are labelled "
    "<i>derived</i>. No figure is presented as a regional average unless the source reports one.", meta))

story.append(Spacer(1, 8))
story.append(p("<b>What this report answers</b>", h2))
story.append(b(
    "How do digital nomad visa programs affect local hospitality and rental markets, and how "
    "large are those effects relative to tourism, migration and housing supply?"))
story.append(b(
    "Which regulatory challenges do these programs create for host jurisdictions, and where "
    "does the visa itself fail to address labour, tax, housing or social-security obligations?"))
story.append(b(
    "What do stakeholders say, and what design responses are supported by the evidence?"))

story.append(PageBreak())

# ------------------------------------------------------------------ exec summary
story.append(p("1. Executive summary", h1))
story.append(p(
    "Digital nomad visa programs are no longer a novelty. One tracker counts 49 countries with a "
    "dedicated digital-nomad or remote-work route, and 109 long-stay programmes across 88 "
    "countries once retirement and independent-means visas are included [18][20]. The growth has been "
    "fast but uneven: dedicated routes cluster in a small group of amenity-rich, relatively "
    "expensive destinations, and the terms differ sharply in what they actually authorise. Most "
    "are residence permits for people whose income comes from abroad, not work permits that "
    "open a local labour market [2][3][4][5]. That distinction drives most of the policy debate."))
story.append(p(
    "The economic case rests on three channels. First, consumption: remote workers spend on "
    "housing, food, transport, co-working and leisure, and longer stays spread that spending "
    "across the year. Second, housing: demand from higher-earning, longer-staying occupants can "
    "compete with local renters, particularly where the stock is small, regulated or already used "
    "for short-term lets. Third, fiscal and labour-market effects: visa fees, taxes and social "
    "contributions accrue to the host, while local workers gain little directly unless the visa "
    "is paired with skills, enterprise or supply measures [6][7][8][9][10]. The evidence is "
    "uneven. Strong market data show large rent movements in specific neighbourhoods and cities, "
    "but almost none isolates the visa as the cause."))
story.append(p(
    "The best-known market figures illustrate the magnitude, not the attribution. Rents in "
    "Medell\'n neighbourhoods popular with remote workers rose 81% and 103% between January and "
    "April 2023, according to listing data compiled for a 2024 study [11][12]. Chiang Mai rents "
    "rose 123% in the second and third quarters of 2023, and average city-centre rents reached "
    "THB 19,359 by mid-2025, while Phuket averaged THB 40,530 [10]. Airbnb-related guest spending "
    "in 2024 was estimated at THB 7 billion in Chiang Mai and THB 16 billion in Phuket, with "
    "GDP contributions of THB 5.6 billion and THB 10.2 billion respectively [10]. These are "
    "plausible magnitudes for amenity-driven demand, but they combine tourism, migration, "
    "short-term-let conversion and supply constraints; they are not causal estimates of a visa "
    "programme."))
story.append(p(
    "Regulatory challenges are more consistent than the economic estimates. Digital nomads "
    "typically become tax residents after 183 days, and the absence of a coordinated international "
    "regime produces double-taxation risk, permanent-establishment questions for the self-employed, "
    "and uncertainty for employers [13][14][15]. Labour and social-security law remain territorial: "
    "a visa for remote work does not automatically exempt a person from local obligations, and some "
    "programs require social-security registration or a local self-employed status [16]. Housing "
    "regulation is the binding constraint in practice: a digital-nomad permit does not authorise "
    "conversion of a dwelling into a short-term let, and cities that restrict those conversions "
    "have seen mixed but generally modest rent effects [8][17]. Data, insurance and administrative "
    "capacity add cost and delay, and processing backlogs can outlast the permit cycle."))
story.append(p(
    "The practical conclusion is that digital nomad visas are best understood as small, high-value "
    "demand instruments that can support hospitality and property markets in already attractive "
    "places, and as weak instruments for housing affordability unless paired with supply, "
    "short-term-let and tax-clarity measures. The evidence base is thin exactly where the policy "
    "question is sharpest: destinations that are not dependent on mass tourism. In those places, "
    "effects are likely to be smaller but more persistent, because demand is year-round and cannot "
    "be smoothed by the season. Section 6 sets out design options; Section 7 records the limits."))
story.extend(callout(
    "Bottom line",
    "The visa is not the mechanism that moves rents. Demand, supply elasticity and short-term-let "
    "regulation are. A digital nomad visa can raise demand modestly and improve seasonal balance, "
    "but it will not by itself make housing affordable, and it does not solve tax or social-security "
    "compliance. Design should be judged on those four variables, not on application volumes."))

# ------------------------------------------------------------------ 2
story.append(p("2. Introduction, scope and method", h1))
story.append(p("2.1 Why this question", h2))
story.append(p(
    "Remote work decoupled many professional jobs from a single office, and visa policy followed "
    "slowly. Between 2020 and 2024 a large number of states created routes aimed at remote workers "
    "and freelancers with foreign income, often justified by consumption, tax revenue, demographic "
    "renewal and the attraction of skilled, mobile people. The stated economic rationale is "
    "usually modest and the evidence usually thin: a small number of high-earning residents can "
    "generate meaningful consumption in a weak local market, but the same population can compete "
    "for scarce housing and change the character of a neighbourhood. The brief asks specifically "
    "about destinations that are not reliant on mass tourism, and about local hospitality and "
    "rental markets. That framing is useful because it separates the amenity-tourism case from "
    "the harder case of a place whose economy is diversified but whose housing stock is tight."))
story.append(p("2.2 Scope and definitions", h2))
story.append(p(
    "A digital nomad visa is treated here as a dedicated route for a third-country national who "
    "works remotely for employers or clients outside the host country, or who runs an "
    "eligible business there, with the route tied to that activity rather than to retirement or "
    "passive income. It excludes work permits for local employers, tourist stays, and independent-"
    "means or retirement visas, even where those are used by the same population. This distinction "
    "matters because the labour-market exposure of a remote-work permit is different: the holder "
    "is normally not authorised to sell services locally, so effects run through consumption and "
    "housing rather than through substitution for local workers."))
story.append(p(
    "\"Non-tourist-dependent\" is used as a boundary condition, not a measured sample. It describes "
    "a destination whose employment and output are not dominated by tourism, but whose residents "
    "may still live in amenity-rich neighbourhoods. No dataset in this review allows that variable "
    "to be operationalised cleanly; the market studies cited are mostly from gateway cities with "
    "substantial existing tourism. The report therefore treats them as evidence about mechanisms, "
    "not as estimates for non-tourist-dependent places."))
story.append(p("2.3 Method and how to read the evidence", h2))
story.append(p(
    "This is a rapid, purposive review, not a systematic review. Sources were selected for relevance "
    "to programme design, housing and service demand, and regulatory compliance, and were read "
    "between 2021 and 2026. Official programme rules and international guidance are preferred; "
    "market evidence is used only where the measure, period and location are identifiable. "
    "Where a figure is a compilation of listing data or an academic estimate, that is stated. "
    "No primary data were collected, no survey was fielded, and no counterfactual or causal model "
    "was estimated. Figures labelled <i>derived</i> are arithmetic conversions of published values "
    "(for example, a multiple of a published wage threshold); they are not independent evidence. "
    "The review is neutral in tone and does not endorse or condemn any programme."))

# ------------------------------------------------------------------ 3
story.append(p("3. The policy landscape: four programme designs", h1))
story.append(p(
    "Programmes differ less in ambition than in the legal question they answer. Some are visa "
    "categories that permit a long stay for remote work; others are residence-permit routes with "
    "tax and social-security implications; some are short, multiple-entry instruments that do not "
    "lead to permanent status. Four examples illustrate the design space. Table 1 compares the "
    "income test, duration and residence consequences; the points that matter for local markets "
    "are duration, the source of income, and whether the route is a permit to reside or only to "
    "enter."))
story.append(p("Table 1. Four digital nomad / remote-work routes: design comparison.", cap))
story.extend(table(
    ["Programme and route", "Duration", "Income or means test", "Tax and residence", "What it does not do"],
    [
        ["Portugal: D8 remote-work residence visa",
         "120-day visa, two entries; 2-year residence permit, renewable",
         "Average monthly income at least 4x the national minimum wage; EUR 3,680 in 2026 (minimum wage EUR 920); savings EUR 11,040; spouse +50%, each child +30%",
         "Income must come from non-Portuguese employers or clients; residence permit, not a work authorisation for Portuguese employers",
         "Does not create local employment; family and savings requirements stack; processing delays reported at 6-9 months"],
        ["Spain: international teleworker under the Startup Law",
         "Initial authorisation, renewable",
         "At least 200% of the minimum interprofessional wage; EUR 2,762.66 per month at the 2025 wage of EUR 1,184; degree or 3 years\' experience; private insurance",
         "24% flat income tax up to EUR 600,000 under the special expatriate regime; social-security registration or self-employed status may be required; up to 20% of activity may be for Spanish clients",
         "Not a local employment contract; documentary requirements are heavy; the tax regime is conditional"],
        ["Croatia: temporary stay for digital nomads",
         "Up to 18 months, extendable by 6 months; new application 6 months after expiry",
         "2.5x average net monthly salary: EUR 3,622.50 per month, or EUR 43,470 held for 12 months (EUR 65,205 for 18); 10% per family member",
         "Third-country nationals only; no work for Croatian employers or clients; address registration and biometric permit required",
         "No local labour access; fees and registration add cost; the route is temporary by design"],
        ["Thailand: Destination Thailand Visa, workcation",
         "5 years, multiple entry",
         "Proof of at least 500,000 THB (about US$14,000) or sponsorship; not an income test",
         "Foreign employment contract or portfolio; criminal-record clearance; dependents under 20",
         "A balance test rather than a salary test; no local labour authorisation; conversion to other status is separate"],
    ],
    [31 * mm, 27 * mm, 42 * mm, 40 * mm, 34 * mm],
))
story.append(p(
    "Three design patterns stand out. First, income thresholds are usually expressed as a multiple "
    "of a national wage rather than a fixed sum. Portugal\'s D8 route, for example, requires income "
    "at least four times the national minimum wage, which was EUR 3,680 per month in 2026 [1][2]. "
    "That makes the route self-adjusting to inflation "
    "and to regional wage levels, but it also means a policy change in the minimum wage moves the "
    "eligibility bar, and that the bar says little about local housing costs. Second, the "
    "foreign-income requirement is strict: a local client or employer generally disqualifies the "
    "applicant, which protects the local labour market on paper but also means the route cannot be "
    "used to fill local skills gaps. Third, duration varies from short multiple-entry stays to "
    "multi-year residence permits. Longer duration raises the value of consumption and the likelihood "
    "of housing commitment, and therefore the potential for rent pressure, but it also increases "
    "administrative and tax exposure."))
story.append(p(
    "A fourth, less visible design choice is tax treatment. Some routes are explicitly positioned "
    "as low-tax or tax-resident-after-a-period schemes; others are neutral. The economic effect of "
    "a visa therefore depends on the interaction between the residence duration, the 183-day rule, "
    "any special tax regime and the individual\'s home-country obligations. A programme that is "
    "generous on income but silent on tax may be less attractive to high earners than a slightly "
    "higher threshold with clear treatment, and may be more attractive to those who can structure "
    "their affairs across jurisdictions [13][14][15]."))

# ------------------------------------------------------------------ 4
story.append(p("4. Economic impact on hospitality and rental markets", h1))
story.append(p("4.1 Channels and magnitudes", h2))
story.append(p(
    "The mechanism is straightforward: a remote worker with foreign income consumes locally, and "
    "a longer stay converts what would have been a short trip into recurring demand. In hospitality, "
    "the effect is on occupancy, length of stay and the mix of demand. A remote worker is more "
    "likely to stay for weeks or months, to use co-working spaces, gyms, cafés and laundry, and "
    "to spend on health, transport and repair. That can smooth revenue in seasonally weak months, "
    "which is valuable in destinations that otherwise rely on a short peak. The countervailing "
    "effect is that remote workers are a small share of total visitor volume in most places, and "
    "their spending is partly substitutive: they may cook more, buy fewer plane tickets, and "
    "spend less per day than a leisure tourist. Net hospitality gain is therefore an empirical "
    "question, not a guaranteed one."))
story.append(p(
    "The housing channel is larger and more fragile. Higher-income, longer-staying occupants "
    "compete for the same rental and owner-occupied stock as local households, and they often "
    "prefer furnished units with reliable internet and space for work, which narrows the "
    "competing pool. Landlords respond by raising rents or by converting long-term lets into "
    "short-term lets. Both responses can raise revenue per unit while reducing the supply of "
    "homes available to local residents. The effect depends on supply elasticity: in a market "
    "with abundant land, permitting and construction capacity, the same demand can be absorbed "
    "with modest price movement; in a constrained market, a small inflow can produce a large "
    "price response. This is why the same programme can be benign in one city and disruptive in "
    "another [8][9][10][18]."))
story.append(p("4.2 What the published market evidence shows", h2))
story.append(p("Table 2. Selected housing and spending evidence, 2023-2026, with interpretation limits.", cap))
story.extend(table(
    ["Location and period", "Measure", "Result", "What it does and does not show"],
    [
        ["Medell\'n, Colombia (Laureles, El Poblado), Jan-Apr 2023",
         "Rent change, 300,000+ rental listings (Properati compilation)",
         "Laureles +81%; El Poblado +103%",
         "Shows rapid movement in neighbourhoods attractive to higher-income movers. Not a digital-nomad-visa evaluation; tourism, migration and supply conditions are mixed."],
        ["Chiang Mai, Thailand, Q2-Q3 2023",
         "Residential rent change",
         "+123%",
         "Combines remote-work growth, tourism, Airbnb supply and construction constraints. Too short a window to separate durable trends."],
        ["Chiang Mai and Phuket, 2024",
         "Airbnb guest spending and GDP contribution (Airbnb-Oxford Economics estimates cited in BBL Research)",
         "Chiang Mai: THB 7bn spending, THB 5.6bn GDP. Phuket: THB 16bn spending, THB 10.2bn GDP",
         "Spending is not visa-specific and includes tourists. Local retention, multiplier and household welfare effects are not identified."],
        ["Barcelona, 2009-2016",
         "Rent effect of Airbnb presence",
         "+4% overall; +7% in the most touristic neighbourhoods [19]; Segú reports +4%",
         "Short-term-let effects predate digital nomad visas and are tourism-driven. Useful for mechanism, not for visa impact."],
        ["Lisbon, from November 2018",
         "Short-term rents after a registration ban in selected neighbourhoods",
         "No immediate effect on short-term rents; some slight decrease for single-owner listings",
         "Regulation can work slowly and unevenly; enforcement and compliance matter as much as the rule."],
        ["Barcelona and Lisbon, average versus high-STR areas",
         "Rent, transaction and posted prices; count of short-term rentals versus price",
         "Average areas: rents +1.9%, transaction prices +4.6%, posted prices +3.7%. No consistent correlation between rental counts and rising prices",
         "Mixed evidence. Location, policy design and the counterfactual dominate; simple correlations overstate the effect of conversion."],
    ],
    [36 * mm, 34 * mm, 42 * mm, 62 * mm],
))
story.append(p(
    "Two readings of Table 2 are defensible. The first is that demand from higher-income, "
    "longer-staying residents can move rents quickly in constrained submarkets, and that the "
    "effect is strongest where the stock is small or already converted. The second is that the "
    "evidence does not support a general proportionality claim: effects vary by neighbourhood, "
    "by tenure and by policy, and some studies find little or no relationship between rental "
    "counts and prices. A responsible conclusion is conditional, not predictive: expect "
    "neighbourhood-level pressure where supply is inelastic and demand is concentrated, and "
    "expect limited average-city effects where supply can respond."))
story.append(p("4.3 Hospitality demand: seasonality, composition and leakage", h2))
story.append(p(
    "Hospitality gains depend on composition as much as volume. A remote worker typically stays "
    "longer, spends more on accommodation per day in some cases but less on tours and transport, "
    "and is more likely to buy locally produced goods. In a destination with a weak shoulder "
    "season, that can improve occupancy and stabilise revenue for small providers. In a destination "
    "with a strong season, the marginal gain is smaller because the peak is already served. "
    "Leakage is also important: revenue may accrue to foreign-owned accommodation, international "
    "booking platforms or imported food and services rather than to local operators and households. "
    "The evidence assembled here does not measure leakage, so claims about local economic multipliers "
    "should be treated as hypotheses. The defensible statement is that longer, more dispersed stays "
    "can improve the stability of local service demand, subject to the destination\'s existing "
    "seasonality and the ownership structure of its accommodation stock [10]."))
story.append(p("4.4 The non-tourist-dependent case", h2))
story.append(p(
    "The brief\'s central boundary condition is the hardest to evidence. In a genuinely "
    "non-tourist-dependent destination, the seasonal-smashing argument is weaker because there is "
    "no large seasonal base to smooth. The plausible benefits are different: retention of skilled "
    "people, support for vacant or underused properties, diversification of the service base, and "
    "a small fiscal contribution. The plausible costs are also different: demand may be concentrated "
    "in a few amenity nodes, housing supply may be constrained by land-use rules rather than by "
    "season, and high-income movers can accelerate gentrification in a city whose labour market "
    "has limited alternative growth. Where the housing stock is large and elastic, the net housing "
    "effect may be close to zero; where it is small and regulated, a modest inflow can still produce "
    "visible pressure. The absence of good studies for these places is a substantive gap, not a "
    "reason to assume either benefit or harm."))
story.append(p(
    "A second gap is measurement. Most available data are rental listings, Airbnb occupancy or "
    "tourism spending. None cleanly separates a digital-nomad visa from general remote-work "
    "migration, and none follows the same households over time. The practical implication for "
    "policymakers is that application counts and tax receipts are insufficient indicators: they "
    "measure administrative throughput, not local welfare. A monitoring framework would need "
    "anonymised arrival and tenure data, rent and vacancy trends by neighbourhood, and a comparison "
    "group of similar destinations without the route."))

# ------------------------------------------------------------------ 5
story.append(p("5. Regulatory challenges", h1))
story.append(p("5.1 Tax residency, double taxation and permanent establishment", h2))
story.append(p(
    "Under most domestic rules, an individual becomes tax resident after 183 days in a "
    "twelve-month period, although thresholds and definitions vary. The OECD\'s 2022 analysis "
    "notes that most digital-nomad visa schemes treat holders as tax residents after 183 days, "
    "while some non-OECD schemes impose no such requirement [13]. The 2025 OECD public consultation "
    "on global mobility sets out the broader problem: cross-border work can make an individual a "
    "resident of more than one jurisdiction, and treaty rules allocate taxing rights by presence, "
    "employer residence or permanent establishment, with record-keeping consequences for both "
    "employee and employer [14]. For self-employed digital nomads, the permanent-establishment "
    "test is particularly awkward: a fixed base or a dependent agent can create local tax rights "
    "even without a local contract. Simulation work on EU schemes finds that effective tax burdens "
    "are sensitive to the host country, the treaty relationship and length of stay, with the "
    "183-day threshold acting as a critical parameter [15]."))
story.append(p(
    "The regulatory gap is not a single rule but a stack of them. Home-country exit or "
    "non-resident rules, host-country residence rules, treaty relief, social-security "
    "coordination and local registration duties can all apply at once. A visa that is silent on "
    "these points transfers the compliance risk to the individual and, indirectly, to the foreign "
    "employer. For policymakers, the cost is visible in poor uptake by exactly the high earners "
    "the route is designed to attract, and in disputes where a person is treated as resident in "
    "one country and non-resident in another."))
story.append(p("5.2 Labour law, social security and the employer question", h2))
story.append(p(
    "A remote-work visa normally authorises stay, not local employment. That is deliberate, and "
    "it protects local labour rules from being undermined by an offshore arrangement. But the "
    "boundary is not clean. Employment, tax and social-security law are generally territorial: "
    "work performed in a country can engage that country\'s rules, regardless of where the "
    "contract was signed [16]. Where a holder works across several jurisdictions, or for months "
    "at a time in one, employer obligations, payroll, working time, leave and insurance may be "
    "triggered. Some programs respond by requiring social-security registration or local "
    "self-employed status, as Spain does for its teleworker route; that closes part of the gap "
    "but adds administrative cost and may deter self-employed applicants [3][16]."))
story.append(p(
    "The employer question is equally unresolved. Many digital nomads work for foreign companies "
    "that have no local entity. Whether those companies must register, withhold tax, provide "
    "benefits or respond to labour inspections depends on local law and on facts such as the "
    "holder\'s presence and the company\'s fixed base. Programmes that do not address this leave "
    "a grey area in which the holder may be covered by local protections in practice while the "
    "employer faces unclear exposure. That ambiguity is a governance risk as well as a compliance "
    "one: it can encourage informal arrangements and under-insurance."))
story.append(p("5.3 Housing, land use and short-term-let regulation", h2))
story.append(p(
    "The most direct local regulatory lever is not the visa but housing and short-term-let law. "
    "A digital-nomad permit generally does not authorise a dwelling to be used for nightly or "
    "weekly letting. Cities that have introduced registration, licensing or caps on short-term "
    "rents have changed the economics of conversion. Barcelona has restricted new short-term "
    "licences; Lisbon introduced a registration regime and later a ban on new registrations in "
    "selected neighbourhoods. The rent effects are mixed: a 2020 quasi-experimental study of "
    "Lisbon found no immediate effect on short-term rents after the ban, while comparative work "
    "on Barcelona and Lisbon finds substantial conversion and rent effects in the most affected "
    "neighbourhoods [8][9][17][18]. The lesson is that conversion regulation matters, but its "
    "effects depend on enforcement, on the availability of long-term alternatives, and on whether "
    "the policy targets the stock or only the number of listings."))
story.append(p(
    "A second lever is planning and supply. If a destination wants to absorb year-round demand "
    "without pricing out residents, it needs a housing response: permitted density, faster "
    "processing for long-term lets, and protection of affordable stock. Visa design can support "
    "that response by encouraging longer leases and by requiring proof of accommodation that is "
    "consistent with local rules, but it cannot substitute for construction or for tenant "
    "protection. A third lever is data: registries that record permits, tenure and use allow "
    "authorities to detect conversion and to target enforcement."))
story.append(p("5.4 Insurance, data protection and administrative capacity", h2))
story.append(p(
    "Programme rules typically require private health insurance covering the host country, and "
    "sometimes travel insurance, proof of means and a clean criminal record. These requirements "
    "protect the public purse but create barriers for applicants from lower-income countries "
    "and for those with existing health cover. Data-protection duties arise when applications, "
    "addresses and income data are collected, shared and retained. Registration and address "
    "requirements add cost and delay; processing backlogs can mean that a decision arrives after "
    "the intended arrival date, which undermines the route\'s practical value even when the rules "
    "are favourable. Portugal\'s reported six-to-nine-month processing time illustrates the point "
    "[2]. Administrative capacity is therefore part of the policy design, not an afterthought: "
    "a route that is difficult to complete in the intended timeframe will see lower take-up and "
    "greater reliance on informal arrangements."))

# ------------------------------------------------------------------ 6
story.append(p("6. Stakeholder perceptions and policy responses", h1))
story.append(p("6.1 Stakeholder positions", h2))
story.append(p(
    "Local residents are the group most exposed to housing effects and the least represented in "
    "visa design. Their attitudes tend to track lived experience: support where a route brings "
    "vacant properties back into use, services and year-round activity; opposition where rents "
    "rise, streets change character or housing is converted. Landlords are typically more favourable "
    "because higher yields and longer leases are attractive, but they may resist regulation that "
    "limits conversion or requires registration. Hospitality and service businesses value year-round "
    "demand but compete with each other for staff, space and customers, and may oppose measures "
    "that raise the cost of compliance. Local workers have limited direct access to the route by "
    "design; their interests are in wages, skills and the supply of housing, and their perception "
    "of the policy depends on whether they see it as complementing or substituting for local "
    "opportunity. Municipal and national governments weigh fiscal revenue and international "
    "image against housing and social costs, and often delegate implementation to agencies with "
    "limited capacity."))
story.append(p(
    "These positions are not fixed: the same resident may welcome a remote worker who renovates "
    "a vacant flat and oppose one who rents a whole building for short stays. Design that "
    "distinguishes long-term from short-term occupancy is more likely to build durable support."))
story.append(p("6.2 Policy instruments and their limits", h2))
story.append(p("Table 3. Design responses, evidence and the limit that matters.", cap))
story.extend(table(
    ["Instrument", "Design choice", "Evidence or rationale", "Limit"],
    [
        ["Index the income floor to local housing costs, not only the national wage",
         "Use a multiple of local net earnings or a share of local rent-to-income",
         "Portugal and Croatia already use national-wage multiples; local costs vary widely",
         "Can deter high earners in expensive cities; requires frequent recalibration"],
        ["Register, license or cap short-term lets in residential zones",
         "Registration first, then caps or bans in sensitive areas",
         "Barcelona licensing and Lisbon registration/ban; mixed rent effects, enforcement-dependent",
         "Can push activity informal; needs data and inspection capacity"],
        ["Expand and protect long-term housing supply",
         "Permit density, fast-track long-term lets, protect affordable stock",
         "Supply elasticity mediates rent responses across the studies reviewed",
         "Slow and capital-intensive; not a visa-design lever"],
        ["Publish tax and social-security treatment",
         "183-day rules, treaty position, employer obligations, registration steps",
         "OECD and ZEW work; territorial labour law; gaps identified by legal analysis",
         "Jurisdictional variation; requires professional advice and ongoing updating"],
        ["Require outcome monitoring",
         "Anonymised arrivals, tenure, rent and vacancy indicators; comparison group",
         "Current schemes publish few local outcomes; listing data are the main substitute",
         "Privacy and small-numbers risk; self-reporting bias"],
        ["Build a permanence or integration pathway",
         "Link the permit to work, study, enterprise or skills measures",
         "Addresses churn and the tax-regime reputation of short permits",
         "Labour-market absorption is the real constraint; a pathway without demand does not work"],
    ],
    [40 * mm, 40 * mm, 48 * mm, 46 * mm],
))
story.append(p(
    "The instruments are complementary, not alternative. A visa with a high income floor and no "
    "housing response will generate demand in a constrained market; a housing response without "
    "a route will not create the demand; a tax-clarity measure without enforcement will not "
    "reduce disputes. The order matters: supply and short-term-let rules set the ceiling on "
    "housing pressure, while tax and social-security rules determine who can use the route at "
    "all."))

# ------------------------------------------------------------------ 7
story.append(p("7. Recommendations", h1))
story.append(p("For national governments", h2))
story.append(b(
    "<b>State the full compliance position in the route itself.</b> Publish the 183-day rule, "
    "treaty treatment, social-security obligations and employer registration requirements, and "
    "provide a single point of advice. Silence shifts risk to applicants and employers."))
story.append(b(
    "<b>Pair the route with housing and short-term-let rules.</b> If the objective includes housing "
    "affordability, the visa should be evaluated against the same housing policy as other "
    "migration, with registration, licensing and supply measures applied consistently."))
story.append(b(
    "<b>Measure outcomes, not applications.</b> Track tenure length, rent and vacancy by "
    "neighbourhood, accommodation use and local service revenue, with a comparison group, and "
    "publish the results on a fixed cycle."))
story.append(b(
    "<b>Calibrate thresholds to purpose.</b> A high-income floor attracts high earners but may "
    "select for people who would move anyway; a lower floor widens access but may dilute the "
    "fiscal and consumption rationale. Choose the threshold according to whether the goal is "
    "revenue, skills, demographic renewal or seasonal balance."))
story.append(p("For municipalities and local agencies", h2))
story.append(b(
    "<b>Separate long-term from short-term occupancy in data and enforcement.</b> The policy "
    "question is usually about conversion, not about the presence of foreigners."))
story.append(b(
    "<b>Use proof-of-accommodation requirements to discourage whole-dwelling short lets.</b> "
    "Require lease terms, tenant registration or occupancy declarations consistent with the route."))
story.append(b(
    "<b>Protect long-term supply</b> through registration of tenancies, anti-conversion rules "
    "and, where appropriate, vacant-property or vacancy-tied measures."))
story.append(b(
    "<b>Coordinate with tax and social-security authorities</b> so that a permit does not create "
    "a false sense of exemption, and so that compliance costs are visible to applicants."))

# ------------------------------------------------------------------ 8
story.append(p("8. Limitations", h1))
story.append(p(
    "<b>Evidence base.</b> This is a rapid, purposive review of official rules and published market "
    "studies. It is not a systematic review, has no dual screening, no registered protocol and no "
    "formal risk-of-bias assessment. Sources are dominated by English-language, European and "
    "Anglophone material, and by grey literature and consultancy guidance, which may reflect "
    "commercial interests. The Medell\'n analysis is a student thesis compiling third-party listing "
    "data; the Thailand figures are bank research citing an Airbnb-Oxford Economics study; the "
    "Barcelona and Lisbon findings are scattered across working papers, briefings and comparative "
    "studies. None is a causal estimate of a digital-nomad visa."))
story.append(p(
    "<b>Conceptual and measurement limits.</b> \"Non-tourist-dependent\" is not operationalised in "
    "the underlying data. No study isolates the visa from general remote-work migration, tourism, "
    "supply constraints or local policy. Housing measures are usually rents or listing counts, "
    "not household welfare; hospitality measures are usually spending or occupancy, not local "
    "retention or multiplier effects. The review finds no credible estimate of the number of "
    "people who would have relocated without the route, which is the central counterfactual."))
story.append(p(
    "<b>Temporal and technical drift.</b> Programme rules, tax thresholds and market conditions "
    "change. Income figures are point-in-time and may have moved by the date of issue. A finding "
    "about 2023 rents is evidence about 2023 markets. The review does not update beyond the "
    "sources cited."))
story.append(p(
    "<b>Scope limits.</b> The report does not provide legal advice, tax advice or a cost-benefit "
    "analysis. It does not assess every programme, and the four in Table 1 are illustrative rather "
    "than exhaustive. Country-specific rules must be verified with the competent authority before "
    "reliance. Regulatory statements are summaries for policy design and may not reflect the most "
    "recent amendment."))

# ------------------------------------------------------------------ 9
story.append(p("9. Conclusion", h1))
story.append(p(
    "Digital nomad visa programs are a real but modest economic instrument. They can extend the "
    "duration and dispersion of high-income consumption, support shoulder seasons and keep "
    "properties in use, and they can generate fiscal and administrative revenue. They do not "
    "create a local labour market, and they do not by themselves change housing supply. The "
    "measured rent movements are large enough to matter in constrained neighbourhoods, but they "
    "are produced by an interaction of demand, conversion and regulation rather than by the visa "
    "label."))
story.append(p(
    "The regulatory challenges are more predictable: tax residency after 183 days, double-taxation "
    "risk without a coordinated regime, territorial labour and social-security obligations that "
    "a remote-work visa does not remove, and housing rules that determine whether demand becomes "
    "displacement. The most useful policy response is therefore unglamorous: clear tax and social-"
    "security treatment, credible short-term-let and tenancy rules, a real housing-supply "
    "commitment, and outcome reporting that can tell a government within a few years whether the "
    "route delivered what it promised. In non-tourist-dependent destinations, the case is weakest "
    "as a growth strategy and strongest as a targeted tool for vacant properties, seasonal "
    "stability and demographic retention. Judged that way, the programmes are worth having, but "
    "only as part of a broader housing and migration strategy."))

# ------------------------------------------------------------------ refs
story.append(p("10. References", h1))
refs = [
    "[1] Startabroad. (2026). <i>Portugal digital nomad visa 2026: Requirements and steps</i>. "
    "https://startabroad.com/portugal-digital-nomad-visa/ (accessed 5 December 2026).",
    "[2] GrowIN Portugal. (2026, 28 September). <i>D8 digital nomad visa income threshold rises "
    "to EUR 3,680/month in 2026</i>. https://www.growinportugal.com/news/d8-digital-nomad-visa-"
    "minimum-income-requirement-climbs-to-3-2026-09-28 (accessed 5 December 2026).",
    "[3] Government of Spain. (n.d.). <i>Startups law: International remote work from Spain</i>. "
    "https://one.gob.es/en/startups-law (accessed 5 December 2026).",
    "[4] Consulate General of Spain, Canberra. (n.d.). <i>Visa for digital nomads</i>. "
    "https://exteriores.gob.es/Embajadas/canberra/en/ServiciosConsulares/Paginas/Consular/"
    "Visa-for-digital-nomads.aspx (accessed 5 December 2026).",
    "[5] Ministry of Foreign Affairs, Thailand. (2024). <i>Destination Thailand Visa (DTV), "
    "effective 15 July 2024</i>. https://image.mfa.go.th/mfa/0/91fPdh6NtO/VISA_Information/"
    "DTV_Revised_16_July_2024.pdf (accessed 5 December 2026).",
    "[6] Thailand e-Visa. (n.d.). <i>Destination Thailand Visa (DTV)</i>. "
    "https://www.thaievisa.go.th/visa/dtv-visa (accessed 5 December 2026).",
    "[7] Croatian Ministry of the Interior. (n.d.). <i>Temporary stay of digital nomads</i>. "
    "https://mup.gov.hr/aliens-281621/286833 (accessed 5 December 2026).",
    "[8] European Parliamentary Research Service. (2026). <i>Affordable housing act: Briefing "
    "paper</i>. European Parliament. https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/"
    "797026/EPRS_BRI(2026)797026_EN.pdf (accessed 5 December 2026).",
    "[9] Segu, M. (2018). <i>Do short-term rental platforms affect rents? Evidence from Airbnb "
    "in Barcelona</i> (MSc thesis, University Library of Munich). "
    "https://epc2020.eaps.nl/uploads/200473 (accessed 5 December 2026).",
    "[10] Bangkok Bank Public Company Limited, BBL Research. (2025). <i>Thailand\'s digital nomad "
    "economy: Boom or local burden?</i> September 2025. "
    "https://www.bangkokbank.com/content/dam/bangkokbank/business-units/research-report1/blog/"
    "2025/en/20250915-thailand-digital-nomad-economy-en.pdf (accessed 5 December 2026).",
    "[11] University of New Hampshire. (2024). <i>The economic impacts of digital nomads in "
    "Medellin, Colombia</i> (Undergraduate honors thesis). "
    "https://scholars.unh.edu/cgi/viewcontent.cgi?article=1862&context=honors "
    "(accessed 5 December 2026).",
    "[12] Sarmiento, J. (2023). Properati rental market data, Medell\'n, January-April 2023. "
    "Compiled in [11].",
    "[13] OECD. (2022). <i>Should OECD countries develop new digital nomad visas?</i> "
    "OECD Publishing. https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/07/"
    "should-oecd-countries-develop-new-digital-nomad-visas_4d283d33/4d425e15-en.pdf "
    "(accessed 5 December 2026).",
    "[14] OECD. (2025). <i>Public consultation document: Global mobility of individuals</i>. "
    "https://www.oecd.org/content/dam/oecd/en/events/public-consultations/2025/11/global-mobility-"
    "of-individuals/public-consultation-document-global-mobility-of-individuals.pdf "
    "(accessed 5 December 2026).",
    "[15] ZEW Mannheim. (2026). <i>Discussion paper 26-04-2: Tax treatment of digital nomads "
    "under digital nomad visas</i>. https://www.zew.de/fileadmin/FTP/dp/dp26042.pdf "
    "(accessed 5 December 2026).",
    "[16] Ogletree, Deakins, Nash, and Hoover. (n.d.). <i>Where digital nomad visas miss the "
    "mark</i>. Ogletree Deakins. https://ogletree.com/insights-resources/blog-posts/"
    "where-digital-nomad-visas-miss-the-mark/ (accessed 5 December 2026).",
    "[17] GEE Working Paper 155. (n.d.). <i>Do short-term rentals increase housing prices? "
    "Quasi-experimental evidence from Lisbon</i>. https://estatistica.dgeconomia.gov.pt/RePEc/"
    "WorkingPapers/GEE_PAPERS_155.pdf (accessed 5 December 2026).",
    "[18] Roam Facts. (2026). <i>Digital nomad and long-stay visas by country</i>. "
    "https://roamfacts.com/reference/digital-nomad-visas (accessed 5 December 2026).",
    "[19] Garcia-Lopez, J. A., et al. (2019). Airbnb presence and rents in Barcelona. "
    "Cited in [8].",
    "[20] ExpatGate. (2026). <i>Digital nomad visa countries 2026: Income, term, residency</i>. "
    "https://expatgate.com/guides/en/digital-nomad-visa-countries/ (accessed 5 December 2026).",
]
for r in refs:
    story.append(p(r, ref))

story.append(p(
    "<b>Sourcing note.</b> Rules were checked against the named official sources on 5 December "
    "2026; where only secondary guidance was available, this is stated. Nothing here is legal "
    "or tax advice.", small))

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=14 * mm, bottomMargin=16 * mm,
    title="Digital Nomad Visa Programs: Economic Impact and Regulatory Challenges",
    author="Bountix research report",
    subject="Hospitality and rental market effects, regulatory challenges and policy design",
)
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("built", OUT)