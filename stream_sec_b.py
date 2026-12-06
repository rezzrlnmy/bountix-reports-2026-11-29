"""Story sections 6-12: bundling, technical friction, statistical summary, model, implications, limitations, bibliography."""
import os
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, PageBreak, Spacer
from reportlab.lib import colors
from stream_lib import (P, BULLET, bullets, SMALL, NOTE, CAP, BODY, H1, H2, H3, TCELL, TCELL_B, TCELL_H,
                       NAVY, AMBER, SLATE, PALE, ROW, RULE, data_table, figure, callout, source_line,
                       FIGDIR)

REF_STYLE = ParagraphStyle("ref", parent=BODY, fontSize=7.3, leading=9.5, spaceAfter=0, alignment=4)


def bundling():
    s = []
    s.append(Paragraph("6. Bundling, ad-supported tiers and retention levers", H1))
    s.append(P("Bundling is the bridge between the price and content arguments: it changes what a household compares the subscription to, and it creates a lower-priced option that absorbs part of a price increase instead of converting it into a cancellation. The survey evidence is consistent, although it measures stated intent rather than observed behaviour."))

    s.extend(figure(
        os.path.join(FIGDIR, "fig5_levers.png"),
        "Figure 3. Retention levers and price-triggered cancellation, U.S. adults",
        "Source: Bango Subscription Snapshot, conducted by 3Gem, fieldwork 24-30 September 2026, n=2,500 U.S. adults [S16].",
        extra="Note: items are separate survey questions and do not sum to 100%."))

    s.append(Paragraph("6.1 What the lever data show", H2))
    s.extend(bullets([
        "<b>Bundles retain.</b> 61% of U.S. adults said they would be more likely to retain a subscription if it were available through a lower-cost bundle. Among consumers without a video subscription, 56% ranked competitive price as their top reason for subscribing in the Oliver Wyman survey [S18].",
        "<b>Control beats discounting.</b> 40% said they had cancelled a subscription they wanted to keep because they could not pause it or downgrade to a free or cheaper option, and 49% said they pay extra for features that were previously included (ad-free viewing, downloads, 4K). The first finding implies that the cancellation is often a plan-mismatch problem; the second implies that feature unbundling has created a willingness to pay for control.",
        "<b>Europe shows the same pattern with an ad wrinkle.</b> In Bango's European survey, 42% had cancelled because of price increases (48% in Italy), 28% of UK subscribers had cancelled because of advertising, and in Spain 81% opposed ad-supported tiers while 31% had cancelled because of them. Average annual European subscription spend was EUR 696 [S17].",
        "<b>Ad tiers are the pressure valve.</b> Deloitte reports that 68% of streaming subscribers now use an ad-supported option, up more than 20 percentage points year on year [S14]. Netflix reported 23 million ad-tier subscribers at the end of 2023, a 70% increase quarter on quarter, with 40% of new subscribers in the 12 markets offering ads choosing that tier [S35]; the tier grew a further 65% in Q1 2024 and 34% in Q2 2024 [S33][S34].",
    ]))

    s.append(Paragraph("6.2 The cost of fragmentation", H2))
    s.append(P("Bundling is not costless. Simon-Kucher found that 30% of respondents considering cancellation cited too many subscriptions, and 43% cited saving money [S15]. The European Commission's 2025 study found that 45% of respondents had seriously considered or already switched to a cheaper TV subscription in favour of streaming, 39% had cancelled or considered cancelling traditional TV in favour of streaming, and 61% had not [S28]. That is a substitution story, not a bundling story: households are re-optimizing the whole bundle of television and streaming, not choosing between two platforms."))
    s.append(P("The design implication is a plan ladder with a low, understandable entry point, a pause option, a clear downgrade path and bundle pricing that is transparent at the point of sale. Each of these addresses a different observed failure: the 40% who wanted to keep a service but could not pause it, the 30% who felt subscription fatigue, and the 56% of non-subscribers who need a price reason to enter. No source quantifies the retention effect of a specific bundle design, so the report recommends testing."))


    return s


def technical():
    s = []
    s.append(Paragraph("7. Technical friction and service reliability", H1))
    s.append(P("Technical friction is the driver most often excluded from consumer surveys and most often measured inside platforms. The evidence here is enough to establish mechanism and to justify instrumentation, but not enough to put a churn number on it. That distinction matters because a reliability problem can look exactly like a content or price problem in cancellation data."))

    s.append(Paragraph("7.1 What the quality-of-experience literature establishes", H2))
    s.extend(bullets([
        "<b>Latency and jitter act early.</b> In a subjective study of satellite streaming video, latency and jitter were described as crucial: high latency causes extensive initial buffering, while jitter interferes with regular packet delivery and produces sporadic buffering during viewing. Both affect mean opinion scores, and the study builds network-level prediction models from a real-world subjective database [S36].",
        "<b>Startup latency and rebuffering are the main quality levers.</b> A survey of live media streaming identifies startup delay, latency, rebuffering events and playback speed as the factors that significantly impact quality of experience, and notes that buffering more media reduces rebuffering but increases latency unless the client adapts [S37].",
    ]))
    s.append(P("These are engineering and QoE studies, not subscription-cancellation studies. They establish that users perceive and react to specific failure modes; they do not estimate how many cancellations a given rebuffering rate causes."))

    s.append(Paragraph("7.2 What churn models say", H2))
    s.append(P("Machine-learning studies of subscription churn consistently rank behavioural and payment features above demographic ones. A Turkish OTT study using weekly viewing logs found that the hardest-to-detect churners were long-tenure subscribers who downgraded to a shorter package before cancelling, and that early, consistent engagement was the strongest retention signal in a separate streaming application study [S30][S31]. A music-streaming study using a graph-attention model found the number of prior cancellations and payment behaviour to be the most influential features, with listening duration and tenure also important [S32]."))
    s.append(P("The practical reading is that much churn is preceded by observable behavioural and billing signals, which is consistent with technical and payment failure as a genuine pathway. But the models do not isolate the technical component, and none reports a QoE-to-churn coefficient."))

    s.append(Paragraph("7.3 Recommended instrumentation", H2))
    s.extend(bullets([
        "<b>Quality of experience per session:</b> start-up time, rebuffering ratio, average and lowest bitrate, resolution switches, and error rates by device, network and region.",
        "<b>Payment health:</b> failed authorization rates, retry success, dunning outcomes and the correlation between a failed payment and subsequent cancellation.",
        "<b>Journey friction:</b> app crashes, login and account-recovery failures, profile transfer after a move, and support-contact reasons that precede cancellation.",
        "<b>Linkage:</b> join QoE and payment events to subscription-status dates so that a cancellation can be examined in the 14 and 30 days before it occurs, rather than only at the point of exit.",
    ]))
    return s


def statistics():
    s = []
    s.append(Paragraph("8. What the evidence shows: statistical summary", H1))
    s.append(P("This section consolidates the report without pooling incomparable data. The table below records the direction and rough strength of the main associations, the evidence behind each, and the inference that is not licensed. No pooled effect size, meta-analytic coefficient or elasticity is reported."))

    s.append(data_table(
        ["Association", "Direction and rough magnitude", "Evidence", "Confidence", "What it cannot show"],
        [
            ["Price increase \u2192 cancellation", "Positive and large in stated-intent surveys (61% at +$5) and in realised behaviour (22% U.S., 42% EU)", "S14, S16, S17", "High for association; low for size", "No elasticity; no causal decomposition; confounded by content and bundle context"],
            ["Content limitation \u2192 consideration of unsubscribing", "Leading first-ranked reason in Europe (54%)", "S18, S10", "Moderate", "Cannot separate catalogue size from title-specific relevance"],
            ["Bundling / easy pause \u2192 retention", "Positive in stated preference (61%; 40% cite missing pause/downgrade)", "S16, S17", "Moderate", "Stated intent; no observed retention lift"],
            ["Engagement \u2192 retention", "Strong in model studies; early and consistent use is the strongest signal", "S30, S31", "Moderate to high within datasets", "Not a market-level effect size; model-specific"],
            ["Payment behaviour \u2192 churn", "Prior cancellations and payment consistency are top features", "S32, S31", "Moderate", "Adjacent music/OTT datasets; not platform-specific"],
            ["Resubscription \u2192 net vs gross churn", "Gross 5.0% vs net 2.8% (2024); 22% return within three months", "S20", "Moderate", "Sources do not form a single reconciled panel"],
            ["Content supply \u2192 churn", "Output falls while churn pressure rises; no direct estimate", "S23, S24", "Low for causation; high for supply trend", "Cannot attribute individual cancellations to catalogue changes"],
            ["Technical quality \u2192 churn", "Mechanism established; magnitude unmeasured", "S29, S30, S31, S32", "Low to moderate", "No public platform-level causal estimate"],
        ],
        [1.30 * inch, 1.95 * inch, 0.72 * inch, 1.08 * inch, 1.89 * inch], font=6.7))
    s.append(source_line("Author's synthesis. Confidence reflects independence and directness of evidence for the association, not the size of any effect."))

    s.extend(figure(
        os.path.join(FIGDIR, "fig2_churn.png"),
        "Figure 4. Premium SVOD gross vs. net churn and category growth",
        "Source: Antenna State of Subscriptions 2024 and 2025 year-in-review / Q1'26 [S19][S20].",
        extra="Note: US-only, nine services, excluding free tiers, MVPD/telco distribution and select bundles. Gross and net churn are weighted averages and are not directly comparable across years."))

    s.append(Paragraph("8.1 The gross-net gap is the most useful single number", H2))
    s.append(P("A 5.0% gross monthly churn rate sounds severe; a 2.8% net rate sounds manageable. Both are true, and the gap is the operational question. Antenna reports that 22% of cancelers resubscribe within three months and that average monthly churn is under 3% once resubscribes are counted [S20]. The report treats the 2.2-percentage-point gap as consistent with a material resubscription flow, while noting that the published figures are not a single reconciled panel: the three-month resubscription window, the monthly churn definition and the weighted average do not obviously close to 2.8%. The gap should therefore be read as an order of magnitude, not a precise decomposition. Antenna's market commentary describes the same period as one in which gross loss is partly offset by returns [S22]."))

    s.extend(figure(
        os.path.join(FIGDIR, "fig4_uk_churn.png"),
        "Figure 5. UK paid streaming: cancellation incidence and return intention, 2021-2023",
        "Source: Deloitte Digital Consumer Trends, UK, 2021-2023 (weighted bases 4,015 / 4,011 / 4,150 respondents aged 16-75) [S13].",
        extra="Note: categories overlap because respondents could cancel and later re-subscribe; percentages are of all respondents and do not sum to 100."))

    s.append(Paragraph("8.2 What the UK series adds", H2))
    s.append(P("The UK data show a rise in the share of cancelers who do not intend to return, from 17% in 2021 to 25% in 2023, while the share intending to re-subscribe stayed broadly flat at 10-11%. If that pattern holds, the same number of cancellations represents a larger permanent loss, which raises the value of preventing the first cancellation rather than winning it back. Pew reports that 83% of U.S. adults use a streaming service, a base large enough that a few points of churn is a large absolute flow [S27]. The caveat is that the series is three annual cross-sections of a rotating panel, not a panel of the same households, so the change could reflect composition as well as behaviour [S13]."))
    return s


def model():
    s = []
    s.append(Paragraph("9. Scenario retention model (illustrative)", H1))
    s.append(P("This section provides an outline of a scenario model, not a forecast. It uses one sourced input for monthly churn and sourced bounds for the price share of cancellations, then applies an explicitly assumed reduction. The arithmetic is deterministic and transparent so that a retention lead can change any input and see the effect. It is labelled illustrative throughout because no consulted source provides the required reduction rate or a validated price-response curve."))

    s.append(Paragraph("9.1 Formula and assumptions", H2))
    s.append(P("For a base of S subscribers, monthly gross churn c, the share of cancellations attributable to price p, and an assumed relative reduction r in price-driven cancellations sustained for twelve months, the first-order annual effect is: <b>&#916;N = S \u00d7 c \u00d7 p \u00d7 r \u00d7 12</b>. The model ignores new adds, win-back, pricing changes, competitive entry and behavioural response to the intervention. It treats the reduction as constant across the year and as applying only to the price-driven share."))
    s.append(data_table(
        ["Input", "Low", "Base", "High", "Basis"],
        [
            ["Monthly gross churn (c)", "5.0%", "5.0%", "5.3%", "Antenna 2024 year-end / Sep 2024 [S20]"],
            ["Price-driven share of cancellations (p)", "22%", "32%", "48%", "Bango U.S. [S16] / midpoint / Bango Italy [S17]"],
            ["Assumed reduction in price-driven cancellations (r)", "15%", "25%", "35%", "Scenario assumption, not sourced"],
            ["Base (S)", "1,000", "1,000", "1,000", "Illustrative normalisation"],
        ],
        [2.55 * inch, 0.72 * inch, 0.72 * inch, 0.72 * inch, 2.67 * inch], font=7.2))
    s.append(source_line("c and p are reported or reported bounds; r is a planning assumption. The model is illustrative arithmetic."))

    s.append(Paragraph("9.2 Scenario results", H2))
    s.append(P("The table shows additional subscribers retained per 1,000 at the start of the year, under each combination. These are arithmetic outputs of the formula, not predictions."))
    rows = []
    for p, plab in [("22%", "Low"), ("32%", "Base"), ("48%", "High")]:
        for r, rlab in [("15%", "15%"), ("25%", "25%"), ("35%", "35%")]:
            pv = float(p.strip("%")) / 100
            rv = float(rlab.strip("%")) / 100
            v = 1000 * 0.05 * pv * rv * 12
            rows.append([f"p = {p} ({plab})", f"r = {rlab}", f"{v:,.1f}", f"{v/10:,.1f}%"])
    s.append(data_table(["Price-driven share (p)", "Assumed reduction (r)", "Retained per 1,000 per year", "As % of base"], rows,
                       [2.10 * inch, 1.65 * inch, 1.95 * inch, 1.20 * inch], font=7.4))
    s.append(source_line("Computed from c = 5.0%, S = 1,000, using &#916;N = S \u00d7 c \u00d7 p \u00d7 r \u00d7 12. Outputs range from 19.8 to 100.8 subscribers per 1,000 per year."))

    s.append(Paragraph("9.3 How to use the outline", H2))
    s.extend(bullets([
        "<b>Prioritisation, not prediction.</b> The model ranks interventions by the size of the price-driven share and the credibility of the reduction, not by expected revenue.",
        "<b>Test before scaling.</b> The r values are placeholders. A holdout test should estimate the actual reduction in price-driven cancellations for a specific pause, downgrade or bundle change.",
        "<b>Recalibrate quarterly.</b> c and p move with price events and content releases; a 2023 calibration should not be carried into 2026 unchanged. The output is a subscriber-count effect; revenue depends on plan mix and ARPU, which the sourced data do not cover.",
    ]))
    return s


def implications():
    s = []
    s.append(Paragraph("10. Implications and measurement plan", H1))
    s.append(P("The report's conclusions translate into eight actions. Each is tied to the evidence that motivates it and to a measure that would show whether the action worked. Where the evidence is stated preference rather than observed behaviour, the action is framed as a test with a holdout."))
    s.append(data_table(
        ["#", "Action", "Why (evidence)", "Measure"],
        [
            ["1", "Pair price changes with a value narrative and a visible lower tier; announce before the billing change", "61% would cancel at +$5 [S14]; 22% already did [S16]", "Cancellation at 30/90/180 days; downgrade vs cancel split"],
            ["2", "Make pause and downgrade self-serve, with no retention bait required", "40% cancelled a wanted service because they could not pause or downgrade [S16]", "Share of cancellations that are downgrades; pause usage"],
            ["3", "Design a transparent lower-cost bundle for price-sensitive households", "61% more likely to retain via bundle [S16]; 56% of non-subscribers cite price [S18]", "Bundle take-up; ARPU per household; net adds by segment"],
            ["4", "Use the ad-supported tier as an entry valve, with regional ad-load rules", "68% use an ad tier, up 20pp [S14]; Spain 81% oppose ads [S17]", "Ad-tier mix; cancellation at tier migration; ad-load complaints"],
            ["5", "Defend a core of must-have genres and franchise depth; measure completion and search success", "Content limitation is the top first-ranked reason (54%) [S18]; library titles drive viewing [S24]", "Completion and rewatch; search success; cancellations naming content"],
            ["6", "Instrument quality of experience and payment health; link both to cancellation dates", "Engagement and payment features rank high in churn models [S30-S32]; latency/jitter affect QoE [S29]", "Rebuffering ratio, start-up time, failed-payment rate; pre-cancellation anomaly rate"],
            ["7", "Run onboarding and early-engagement programmes; segment by tenure and downgrade risk", "Early, consistent engagement is the strongest retention signal [S30]; long-tenure downgraders are hard to detect [S31]", "30/90-day activation; downgrade-before-cancel rate; cohort survival"],
            ["8", "Build win-back and resubscription flows around the observed return window", "22% return within three months [S20]; 73% of UK cancelers expected to return [S12]", "Resubscription rate; cost per regained subscriber; net vs gross churn"],
        ],
        [0.30 * inch, 2.10 * inch, 2.30 * inch, 2.16 * inch], font=6.9))
    s.append(source_line("Author's synthesis. Measures are proposed; no source reports their performance."))

    
    s.append(Paragraph("10.2 What would change the conclusions", H2))
    s.append(P("The conclusions would weaken if a well-identified price-event study found no measurable cancellation response, if content supply had no relationship with cancellation after controlling for engagement, or if platform data showed no link between reliability incidents and cancellation timing. The gross-net resubscription finding would survive any of these, because it rests on market data rather than survey intent."))
    return s


def limitations():
    s = []
    s.append(Paragraph("11. Limitations and confidence", H1))
    s.append(P("The report is a secondary evidence review. It has no primary data, no experimental access and no platform-level telemetry. The limitations below determine how far each finding can be used."))
    

    s.append(Paragraph("11.1 What would strengthen the evidence", H2))
    s.append(P("The evidence would firm up with platform-level event studies around announced price changes and a comparison group; a common gross and net churn definition with ad-tier and household-sharing rules disclosed; linkage of quality-of-experience and payment telemetry to cancellation dates at subscriber level under privacy controls; and panels that follow the same households across cancellation and return, replacing return intention with observed return. Regional price and content-availability data are also needed, since global averages mask the market-level differences that drive individual decisions."))
    s.append(Paragraph("11.2 Scope limits", H2))
    s.append(P("Evidence is concentrated in the United States, the United Kingdom and the EU-27; ad-only services, B2B arrangements and non-OECD markets are outside scope. Pre-2022 baselines appear only as structural breaks. The report does not assess financial performance or recommend pricing levels."))
    return s


REFS = [
    ("S01", "CNBC", "Netflix investors brace for subscriber losses as company works on long-term fixes", "18 July 2022", "https://www.cnbc.com/2022/07/18/netflix-investors-brace-for-subscriber-losses-as-company-builds-for-long-term.html"),
    ("S02", "Forbes (D. Bloom)", "Netflix Revenues Up, Subscribers Down, But Not As Much As It Warned", "19 July 2022", "https://www.forbes.com/sites/dbloom/2022/07/19/netflix-revenues-up-subscribers-down-but-not-as-much-as-warned/"),
    ("S03", "The Hollywood Reporter", "Netflix Q3 2022 Earnings Reaction: Wall Street Analysts Boost Price Target Amid Growth Plan", "19 October 2022", "https://www.hollywoodreporter.com/business/business-news/netflix-q3-2022-earnings-wall-street-reaction-1235244532/"),
    ("S04", "Investing.com", "Netflix Surges 14% As Streamer Beats Earnings Expectations, Adds 2M+ Subscribers", "19 October 2022", "https://www.investing.com/analysis/netflix-surges-14-as-streamer-beats-earnings-expectations-adds-2m-subscribers-200631296"),
    ("S05", "Enders Analysis", "Netflix Q3 2022: New tier, new narratives", "19 October 2022", "https://www.endersanalysis.com/reports/netflix-q3-2022-new-tier-new-narratives"),
    ("S06", "Variety (T. Spangler)", "Disney+ Drops 2.4 Million Subscribers in First Loss, Bob Iger Heralds 'Significant Transformation' Underway", "8 February 2023", "https://variety.com/2023/biz/news/disney-q1-2023-earnings-bob-iger-disney-plus-loses-subscribers-1235517007/"),
    ("S07", "TechCrunch", "Disney+ reports its first subscriber loss of 2.4M subscribers, plans to lay off 7K employees", "8 February 2023", "https://techcrunch.com/2023/02/08/disney-q1-2023-earnings/"),
    ("S08", "MediaPost (K. Lukovitz)", "Disney Q1: Streaming Bled $1B, Disney+ Shed 2.4M Subs, 7K Jobs On The Block", "9 February 2023", "https://www.mediapost.com/publications/article/382392/disney-q1-streaming-bled-1b-disney-shed-24b-s.html"),
    ("S09", "CNBC", "Disney beats expectations as streaming subscriber losses aren't as bad as feared", "8 February 2023", "https://www.cnbc.com/2023/02/08/disney-dis-earnings-q1-2023.html"),
    ("S10", "Ofcom", "Media Nations: UK 2023 (including VoD Survey 2023, fieldwork 22-27 February 2023)", "31 July 2023", "https://www.ofcom.org.uk/siteassets/resources/documents/research-and-data/multi-sector/media-nations/2023/media-nations-2023-uk"),
    ("S11", "Ofcom", "Media Nations: UK 2024", "31 July 2024", "https://www.ofcom.org.uk/siteassets/resources/documents/research-and-data/multi-sector/media-nations/2024/media-nations-2024-uk.pdf"),
    ("S12", "Ofcom", "Streaming revolution stretches TV generation gap", "17 August 2022", "https://www.ofcom.org.uk/media-use-and-attitudes/media-habits-adults/streaming-revolution-stretches-tv-generation-gap"),
    ("S13", "Deloitte", "Digital Consumer Trends, UK 2021-2023 (Media SVOD report)", "June 2023", "https://www.deloitte.com/content/dam/assets-zone2/uk/en/docs/industries/technology-media-telecommunications/2023/deloitte-uk-digital-consumer-trends-report-2023-media-svod.pdf"),
    ("S14", "Deloitte", "From Subscribers to Superfans: Digital Media Trends (20th edition) press release", "2025", "https://www.deloitte.com/us/en/about/press-room/deloitte-survey-digital-media-trends-consumption-habits.html"),
    ("S15", "Simon-Kucher & Partners", "Pricing Advisor, September 2023: Global Streaming Study", "September 2023", "https://publications.pricingsociety.com/wp-content/uploads/2023/09/PPS_PricingAdvisor_September2023.pdf"),
    ("S16", "Bango / 3Gem", "Subscription Snapshot (U.S. adults), reported by NewsCast Studio", "3 December 2026", "https://www.newscaststudio.com/2026/12/03/one-in-five-americans-canceled-a-subscription-following-a-price-increase/"),
    ("S17", "Bango", "European Subscription Wars, reported by GlobeNewswire", "12 June 2024", "https://www.globenewswire.com/news-release/2024/06/12/2897357/0/en/Europeans-now-spend-almost-700-on-subscriptions-every-year.html"),
    ("S18", "Oliver Wyman", "Global Consumer Survey 2024: Media and Entertainment \u2014 Insights from key European markets", "November 2024", "https://www.oliverwyman.es/content/dam/oliver-wyman/Iberia/reports/media-and-entertainment-global-consumer-survey-2024.pdf"),
    ("S19", "Antenna", "Q1'26 State of Subscriptions Report: Premium SVOD 2025 Year in Review", "2026", "https://www.antenna.live/insights/antenna-q126-state-of-subscriptions-report-premium-svod-2025-year-in-review"),
    ("S20", "Antenna", "State of Subscriptions: Premium SVOD 2024 (full report)", "2025", "https://cdn.prod.website-files.com/6756b521db09e280168a4cf3/67f451bde7ec5469b618af03_Antenna%20x%20State%20of%20Subscriptions%20-%20Premium%20SVOD.pdf"),
    ("S21", "Antenna", "A Case for Rethinking Churn", "2024", "https://www.antenna.live/insights/a-case-for-rethinking-churn"),
    ("S22", "Antenna", "A Grown-Up Streaming Market", "2025", "https://www.antenna.live/insights/a-grown-up-streaming-market"),
    ("S23", "Ampere Analysis, via IBC", "Peak TV has come to abrupt end says Ampere Analysis report", "24 January 2024", "https://www.ibc.org/ott-streaming/news/peak-tv-has-come-to-abrupt-end-says-ampere-analysis-report/20575"),
    ("S24", "Digital i, via senalnews and Advanced Television", "Are You Still Watching? / Fewer original series on streamers since end of peak TV", "2024; 22 May 2025", "https://www.advanced-television.com/2025/05/22/report-fewer-original-series-on-streamers-since-end-of-peak-tv/"),
    ("S25", "Parrot Analytics, via TVREV", "Streaming's Resource Crisis: Is Content the New Oil?", "2024", "https://www.tvrev.com/news/streamings-resource-crisis-is-content-the-new-oil"),
    ("S26", "Hub Research, via TV Tech", "New Research Suggests It's Still 'Peak TV' for Streaming (Conquering Content 2024)", "11 November 2024", "https://www.tvtechnology.com/news/new-research-suggests-its-still-peak-tv-for-streaming"),
    ("S27", "Pew Research Center", "83% of U.S. adults use streaming services, far fewer subscribe to cable or satellite TV (short read; reprint hosted by MediaPost)", "1 July 2025", "https://s3.amazonaws.com/media.mediapost.com/uploads/PEW_RESEARCH_streaming_2025.pdf"),
    ("S28", "European Commission", "Study on audiences, consumer behaviour and preferences relating to the consumption of media content", "2025", "https://www.kreativnievropa.cz/co5fokmmap3aa309/uploads/2025/09/Study-on-audiences-consumer-behaviour-and-preferences-2025.pdf"),
    ("S29", "European Commission", "Story on the Common European Media Data Space (digital decade media evidence)", "2024", "https://ec.europa.eu/newsroom/repository/document/2024-31/EDM_20242026_StoryMedia_Data_Space_final_Qfq92zEU7HzdPZzSQFFBnxX14vI_107670.pdf"),
    ("S30", "Gozukara, H., Patel, J., Kara, E., Yildiz, A., Kurtcu Mese, Y., Obali, E.", "Churn Prediction for Subscription-Based Applications Using Machine Learning, IEEE UBMK 2025", "2025", "https://ieeexplore.ieee.org/iel8/11206581/11206746/11206962.pdf"),
    ("S31", "IEEE", "Churn Prediction for Subscription-Based Applications Using Sequential Learning", "2025", "https://ieeexplore.ieee.org/document/11772392/"),
    ("S32", "Scientific Reports", "Advanced customer churn prediction for a music streaming digital marketing service using attention graph-based deep learning approach", "2025", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12749653/"),
    ("S33", "Ars Technica", "Password crackdown leads to more income for Netflix", "18 April 2024", "https://arstechnica.com/culture/2024/04/password-crackdown-leads-to-more-income-for-netflix/"),
    ("S34", "Associated Press", "Netflix's subscriber and earnings growth gather more momentum as password-sharing crackdown pays off", "18 July 2024", "https://apnews.com/article/netflix-video-streaming-subscribers-earnings-second-quarter-d77c9a1f7ce29d1647354a7acf70a7ea"),
    ("S35", "Fortune", "Netflix earnings: Stock surges 8% on addition of 13 million subscribers", "23 January 2024", "https://fortune.com/2024/01/23/netflix-earnings-crushes-expectations-stock-8-percent-surge-wwe-subscribers/"),
    ("S36", "arXiv (2410.13952)", "Satellite Streaming Video QoE Prediction: A Real-World Subjective Database and Network-Level Prediction Models", "2024", "https://arxiv.org/html/2410.13952"),
    ("S37", "arXiv (2310.03256)", "Toward One-Second Latency: Evolution of Live Media Streaming", "2023", "https://arxiv.org/html/2310.03256v1"),
]


def bibliography():
    s = []
    s.append(Paragraph("12. Bibliography", H1))
    s.append(P("Thirty-seven named public sources. Entries list the publisher, title, date and a resolvable URL; all were accessed on 6 December 2026. Sources S30-S32 are peer-reviewed or conference literature, S36-S37 are engineering preprints; S01-S09 and S33-S35 report company results as published by named outlets."))
    for sid, author, title, date, url in REFS:
        s.append(Paragraph(
            f'<font name="DejaVuSans-Bold" color="#14263B">{sid}</font> <font color="#4A5A6A">|</font> '
            f'{author}. <i>{title}</i>. {date}. '
            f'<font size="6.6" color="#4A5A6A">{url}</font>',
            REF_STYLE))
        s.append(Spacer(1, 2.2))
    s.append(Spacer(1, 6))
    s.append(Paragraph("Note on source use", H3))
    s.append(P("No source was paywalled in a way that prevented verification of the figures cited; where a trade article summarised a primary publisher, the primary publisher is named in the entry. Figures reported by the same parent company in different articles (for example Netflix results) are treated as one data source for corroboration purposes and are not counted as independent evidence."))
    return s


from reportlab.lib.styles import ParagraphStyle
ParagraphStyle2 = ParagraphStyle("ref", parent=BODY, fontSize=7.3, leading=9.5, spaceAfter=0, alignment=4)