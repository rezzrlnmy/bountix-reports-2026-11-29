"""Sections 1-3: executive summary, market context and churn taxonomy, cancellation patterns."""
from bx_streaming_kit import (P, B, N, C, TBL, fig, body, small, h1, h2, h3, NAVY, AMBER,
                             CW, INK, GREY, LIGHT, PALE)
from reportlab.platypus import Spacer, PageBreak, Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors

def H1(t):
    return Paragraph(t, ParagraphStyle("h1x", parent=h1, spaceBefore=0))

def H2(t):
    return Paragraph(t, ParagraphStyle("h2x", parent=h2, spaceBefore=8))

def H3(t):
    return Paragraph(t, ParagraphStyle("h3x", parent=h3, spaceBefore=6))


def exec_summary():
    el = []
    el.append(H1("Executive summary"))
    el.append(Spacer(1, 2))
    el.append(Paragraph(
        "Streaming stopped being a growth story at the end of the 2010s. By 2023 the United States had "
        "roughly 243 million subscription video on demand (SVoD) subscriptions, yet 140.5 million "
        "cancellations and 164.7 million gross additions produced a net gain of only about 24 million "
        "accounts [1][4]. The industry's central problem is therefore not acquisition but retention: "
        "the marginal dollar in a mature market is worth more in a kept subscriber than in a new one, "
        "because acquisition costs are recurring and cancellation is reversible within days [1][9].",
        body))
    el.append(Paragraph(
        "This report examines churn drivers across OECD and other developed markets, post-2022, using "
        "platform disclosures, regulator and industry-panel surveys, and two peer-reviewed estimates of "
        "price elasticity. It finds a consistent pattern: cancellation is less a decision than a "
        "revolving door. Nearly a quarter of US consumers are serial churners \u2014 three or more "
        "cancellations of a premium service in two years \u2014 and about a quarter of cancelled "
        "accounts return within three months, rising to more than 40% within twelve [2][4]. The "
        "apparent churn rate understates the relationship churn that actually costs an operator, "
        "because returning households often re-enter on a cheaper tier or with an ad product.",
        body))
    el.append(Spacer(1, 3))
    el.append(Paragraph("Five findings", h3))
    el.append(N("1", "<b>Price is a stated driver more than a standalone cause.</b> 48% of US respondents say "
                "they would cancel their favourite SVOD service if its monthly price rose by US$5, and 40% "
                "had cancelled at least one paid service in the previous six months (down from 44%) [9]. "
                "Yet the largest 2023 price actions coincided with subscriber gains: Netflix added 8.8 million "
                "net members in Q3 2023 after raising Basic and Premium by about 20% and 15% [21], and "
                "Spotify reached 263 million premium subscribers by Q4 2024 after two increases [34]."),
               )
    el.append(N("2", "<b>Bundling changes the economics of retention more than discounting does.</b> "
                "Six-month churn was 43% for standalone Disney+ sign-ups against 19% for Disney+/Hulu/ESPN+ "
                "bundle sign-ups in the first half of 2024 \u2014 a 59% relative reduction [5]. Ampere "
                "also reports that about half of new US and UK sign-ups are returning customers, not new "
                "ones [6]."),
               )
    el.append(N("3", "<b>Content cuts are small in demand terms and large in sentiment terms.</b> "
                "The titles removed from Disney+ and Hulu in early 2023 accounted for 1.9% and 0.4% of "
                "platform demand respectively, against 1.3% for a hit title [28]. But Disney recorded a "
                "US$1.5 billion impairment for removed content, and 76 titles left its services [24][26]. "
                "The measurable harm was cost avoidance; the perceived harm was catalogue trust [9][12]."),
               )
    el.append(N("4", "<b>Technical friction is a threshold effect, not a linear one.</b> Slowness, buffering "
                "or delays are the single most cited streaming frustration (83%), ahead of poor video "
                "quality or glitches (82%) [20]. In laboratory and industry research, a five-second "
                "pre-roll delay was associated with 13.6% of viewers abandoning the stream [19]. "
                "Friction rarely causes the first cancellation; it supplies the excuse for it."),
               )
    el.append(N("5", "<b>Friction and price are substitutes in the consumer's mind.</b> Consumers who "
                "report they do not use a service enough (a third of cancellers in one 2024 survey) or "
                "needed it only temporarily (14%) are often responding to engagement, not price [11]. "
                "The same survey found half of consumers made no change to video subscriptions in 2024, "
                "which is the quiet baseline against which all churn headline rates should be read."),
               )
    el.append(Spacer(1, 4))
    el.append(C(
        "Bottom line for operators",
        "Treat churn as a portfolio of reversible behaviours. The highest-return levers are (i) "
        "configuration at sign-up \u2014 bundling and plan choice \u2014 which showed the largest "
        "measured difference in six-month retention [5]; (ii) proactive communication before, not after, "
        "a price change; and (iii) engagement depth, because cancelled-but-returning accounts are "
        "substantial [2]. Price cuts are the weakest general lever: they rarely recover a subscriber who "
        "has stopped watching, and they convert a revenue problem into a permanent one."))
    el.append(Spacer(1, 2))
    el.append(Paragraph(
        "Scope and method in brief: document and survey evidence published 2019\u20132026, restricted to "
        "consumer-facing subscription services in developed and OECD markets; B2B and enterprise "
        "entertainment excluded. Each major claim is supported by at least two independent sources where "
        "such sources exist; where only one exists, the claim is marked as single-source. Estimates are "
        "identified in text and in the limitations. Full source list and page references appear in the "
        "bibliography.", small))
    el.append(PageBreak())
    return el


def context():
    el = [H1("1. Market context: saturation, and why the marginal subscriber changed")]
    el.append(H2("1.1 The shape of the market"))
    el.append(Paragraph(
        "Post-2022 streaming is best understood as a reallocation market rather than a growth market. "
        "In the United States, 93% of adults accessed streaming video platforms in 2023, while only 40% "
        "had cable or satellite service; the same year, more than one in four streamers planned to "
        "cancel at least one subscription [17][4]. In the United Kingdom, SVoD take-up levelled at just "
        "over two-thirds of households, and the sector generated just under \u00a34 billion in subscription "
        "revenue in 2023, up 22% year on year, driven by price rises rather than new subscribers [12][14]. "
        "In Germany, SVoD subscriptions reached 21.1 million in 2023, just above the 20 million mark for "
        "the first time, while pay-TV subscriptions rose to 11.2 million [29]. In Australia, 66% of adults "
        "used an online subscription streaming service in the seven days to June 2023, up from 59% a year "
        "earlier [32].",
        body))
    el.append(Paragraph(
        "The demand side is also shifting in ways that matter for churn. In the United States, streaming "
        "held a record 38.7% of total TV usage in July 2023, up from 31.3% a year earlier, although "
        "broadcast and cable together still accounted for more than half [18]. In Australia, Netflix's "
        "reach slipped from 64% to 61% of adults between 2022 and 2023 while Stan fell from 25% to 22% "
        "[33]. Reach is therefore not monotonically rising even as subscription numbers grow: households "
        "are buying access to a smaller set of services and rotating them.",
        body))
    el.append(H2("1.2 Why churn became a board-level metric"))
    el.append(Paragraph(
        "Three structural changes moved churn from a customer-service nuisance to a valuation issue. "
        "First, content costs per hour of library stopped falling with scale; removing content became "
        "an impairment event, not a maintenance task [24][27]. Second, the minimum effort to cancel fell "
        "to one click or one menu action, and regulators in several markets began scrutinising the "
        "legality and prominence of cancellation flows [9][16]. Third, advertising-supported tiers gave "
        "consumers a low-price exit and gave operators a low-price entry, compressing the value gap "
        "between a full-price service and a free or ad-supported alternative [5][21].",
        body))
    el.append(Paragraph(
        "The result is that the unit of analysis matters. A cancellation of a premium service is not "
        "equivalent to a cancellation of a basic or ad-supported service, because the latter often "
        "represents a downgrade within the same household. Several of the largest panel estimates in this "
        "report therefore mix 'cancellations' and 'non-renewals' without distinguishing exits from "
        "downgrades \u2014 a limitation revisited in Section 9.",
        body))
    el.append(H2("1.3 A taxonomy of churn drivers"))
    el.append(Paragraph(
        "For analysis, churn is decomposed into six mechanism families. The taxonomy is deliberately "
        "mechanism-based rather than brand-based, so that a finding about price in one market transfers "
        "only where the mechanism is similar. Table 1 lists each family, its observable signature, and "
        "the strength of evidence available to this report.",
        body))
    el += TBL(
        "Table 1. Churn driver taxonomy: mechanism, observable signature and evidence strength",
        ["Family", "Mechanism", "Observable signature", "Evidence strength"],
        [
            ["Price / value perception", "Change in willingness to pay relative to perceived content value",
             "Cancellations clustered after repricing; downgrades to ad tier; stated tolerance thresholds",
             "Strong (panel + survey + elasticity)"],
            ["Content gap / library shift", "Loss of a title or a critical mass of titles; reduced surprise value",
             "Cancellation spikes around removal windows; low demand in removed catalogues; survey frustration",
             "Moderate (demand indices weak on causality)"],
            ["Bundling / competitor bundling", "Substitution via a cheaper multi-service or carrier bundle",
             "Lower churn among bundle sign-ups; stacking growth; partner co-marketing",
             "Strong (large sign-up cohorts)"],
            ["Technical friction", "Buffering, quality degradation, failed payments, app failure",
             "Complaint volumes; abandonment at defined latency; post-fault sentiment",
             "Moderate (lab and incident data, thin subscriber-level)"],
            ["Engagement / habit", "Subsistence use; content consumed once; seasonal bingeing",
             "Low usage among cancellers; temporary cancellations; return rates",
             "Strong (return and tenure data)"],
            ["Lifecycle / household change", "Move, new baby, job change, shared account, device change",
             "Clustering around life events; household-level rather than individual churn",
             "Moderate (qualitative and survey only)"],
        ],
        [27 * mm, 38 * mm, 66 * mm, 36 * mm],
        note="Source: author's synthesis of the sources cited in this report. Evidence strength is the author's "
             "judgement about the quality and independence of evidence, not a statistical confidence level.",
        first_col_bold=True)
    el.append(Paragraph(
        "Two design choices follow. First, the analysis separates <i>stated</i> churn reasons from "
        "<i>observed</i> churn events, because surveys consistently over-attribute cancellation to price "
        "when the contemporaneous event is a content loss or a life change. Second, it separates "
        "<i>exits</i> from <i>downgrades</i> and <i>temporary cancellations</i>, which the industry "
        "often aggregates as a single cancellation count [1][6].",
        body))
    el.append(Spacer(1, 3))
    el.append(C(
        "Definitional note used throughout",
        "A <i>cancellation</i> is a non-renewal or account termination. A <i>downgrade</i> is a switch to a "
        "lower-price tier or an ad-supported product. A <i>temporary cancellation</i> (sometimes called a "
        "pause) is an exit followed by resubscription, usually within twelve months. Panel estimates labelled "
        "here as 'churn' are usually the first two; return estimates describe the third."))
    el.append(PageBreak())
    return el


def cancellations():
    el = [H1("2. Cancellation patterns: volume, rhythm and the returning account")]
    el.append(H2("2.1 The 2023 US market in one flow"))
    el.append(Paragraph(
        "Antenna's 2023 data are the clearest public view of streaming churn as a flow rather than a stock. "
        "The US market ended the year with almost 243 million SVoD subscriptions. That year added 164.7 "
        "million gross subscriptions and recorded 140.5 million cancellations, a net gain of about 24 "
        "million \u2014 17 million fewer net additions than in 2022, even though gross additions fell "
        "sharply [1][4]. In other words, the market was still growing, but its turnover was rising faster "
        "than its acquisition.",
        body))
    el += fig("figs_stream/fig1_flows.png",
              "Figure 1. US SVOD gross additions, cancellations and net additions, 2023. Net is an arithmetic "
              "difference, not an independently observed figure.")
    el.append(Paragraph(
        "Three details in the same dataset matter more than the headline. First, the weighted-average "
        "monthly churn rate reached 5.5% at end-2023, up 0.8 percentage points year on year; at the "
        "same time, November 2023 average monthly churn for major premium services was 6.3%, against 5.1% "
        "in November 2022 [1][3]. Second, about 30% of gross additions in 2023 were returning subscribers "
        "who had cancelled within the prior twelve months [1][4]. Third, nearly a quarter of cancelled "
        "accounts returned within three months and more than 40% within twelve [1][4].",
        body))
    el.append(Paragraph(
        "These three facts imply that the cancellation count is a flow of people in and out of a stock, "
        "not a count of lost customers. If 25% of cancellations return quickly, the relevant retention "
        "metric for a monthly-priced service is not the raw cancellation count but the probability that "
        "a cancellation becomes permanent. That probability is high in the first year and lower thereafter: "
        "Antenna reports that the probability of cancelling falls from 9% in the first twelve months to 4% "
        "in the second [4].",
        body))
    el.append(H2("2.2 The serial churner"))
    el.append(Paragraph(
        "The most important structural finding of the post-2022 period is concentration. At the end of "
        "2023, nearly one in four US streaming consumers met Antenna's definition of a serial churner: "
        "three or more cancellations of a premium SVOD service in the previous two years, up from 17% in "
        "2022 and a 42% year-on-year increase in the cohort [2][4]. Among serial churners, 42% had "
        "cancelled at least five times in two years and 19% at least seven times [2]. They generated "
        "56.5 million cancellations in 2023, up 54.6% year on year, while cancellations by other "
        "consumers rose 18.5% to 82.8 million [2].",
        body))
    el += fig("figs_stream/fig2_tenure.png",
              "Figure 2. Churn hazard by subscription tenure (left) and the share of cancelled accounts "
              "that return within three or twelve months (right). Estimates from panel data; not causal effects.")
    el.append(Paragraph(
        "Serial churning is not a rounding error in revenue models. A household that cycles four times "
        "in two years may generate more gross revenue than a stable subscriber while producing two "
        "or three acquisition events, and it often carries lower lifetime value because of promotional "
        "pricing and tier migration [5][6]. For reporting purposes, the useful distinction is between "
        "the <i>rate</i> of cancellation and the <i>concentration</i> of cancellation. The rate describes "
        "the market; the concentration describes where interventions pay.",
        body))
    el.append(H2("2.3 Geography: similar rates, different structures"))
    el.append(Paragraph(
        "The pattern is not confined to the United States. In the United Kingdom, Ofcom found that 5% of "
        "Netflix, Amazon Prime Video and Disney+ subscribers each reported unsubscribing in the three "
        "months before its 2023 survey, and that 73% of customers who cancelled earlier in the year "
        "expected to resubscribe [12][13]. Those are small exit rates against a large base, but they sit "
        "on a base of 19.2 million homes with at least one streaming service, which fell by more than "
        "350,000 in 2022 \u2014 the first meaningful contraction in the UK market [13].",
        body))
    el.append(Paragraph(
        "Germany shows a different structure: a pay-TV layer that remains large. SVoD subscriptions "
        "reached 21.1 million in 2023 while pay-TV subscriptions reached 11.2 million, and pay-TV "
        "revenue rose 8.8% to \u20ac5.4 billion [29]. The German evidence also captures price sensitivity "
        "directly: Kantar found that 36% of recent Netflix cancellations were attributed to wanting to "
        "save money, and Netflix's satisfaction with value for money fell from 40% to 33% year on year "
        "to Q1 2023, making it the only major service to lose subscribers that quarter [30].",
        body))
    el.append(Paragraph(
        "Australia adds a different angle: mass switching rather than exit. ACMA reported that in 2023 "
        "42% of people cancelled or downgraded a streaming subscription, against 18% who added or "
        "upgraded one, and that 21% of people with no online subscription had used one in the previous "
        "six months \u2014 implying that roughly one in five adults had unsubscribed [33].",
        body))
    el.append(H2("2.4 What the patterns imply for measurement"))
    el.append(Paragraph(
        "Three measurement consequences follow, and they constrain every inference in this report. "
        "First, headline 'churn rate' figures are not comparable across sources because bases differ: "
        "some are monthly and some annual, some count services and some count people, and some include "
        "ad-supported tiers while others do not. Second, cancellation and non-renewal are different "
        "events; a monthly plan may lapse rather than be cancelled. Third, return rates are the missing "
        "variable in most operator reporting, because they are rarely disclosed and are estimated only "
        "by panels with household-level identification.",
        body))
    el.append(Spacer(1, 3))
    el += TBL(
        "Table 2. Core quantitative facts used in the synthesis",
        ["Indicator", "Value", "Period", "Source"],
        [
            ["US SVOD subscriptions, year-end", "242.9M", "2023", "Antenna [1]"],
            ["US SVOD gross additions / cancellations", "164.7M / 140.5M", "2023", "Antenna [1][4]"],
            ["Net additions", "~24.2M (derived)", "2023", "Arithmetic from [1]"],
            ["Weighted-average monthly churn", "5.5% (+0.8pp y/y)", "End-2023", "Antenna [1]"],
            ["Nov. premium-service monthly churn", "6.3% vs 5.1%", "Nov 2023 vs Nov 2022", "Antenna [3]"],
            ["Serial churners (3+ cancels / 2 yrs)", "~23% (from 17%)", "End-2023", "Antenna [2][4]"],
            ["Returning share of gross additions", "~30%", "2023", "Antenna [1][4]"],
            ["Return within 3 months / 12 months", "~25% / >40%", "2023", "Antenna [1][4]"],
            ["Cancel probability, year 1 / year 2", "9% / 4%", "Post-2022", "Antenna [4]"],
            ["UK homes with 1+ streaming service", "19.2M, -350k", "2022", "Ofcom [13]"],
            ["Germany SVoD subscriptions", "21.1M", "2023", "VAUNET [29]"],
            ["Australia: cancel/downgrade vs add/upgrade", "42% / 18%", "2023", "ACMA [33]"],
        ],
        [70 * mm, 40 * mm, 38 * mm, 38 * mm],
        note="Source: as cited. Derived rows are arithmetic from the named source and are labelled.",
        first_col_bold=True)))
    el.append(PageBreak())
    return el