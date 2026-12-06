"""Section 2: market size, growth, segmentation, business models, capital."""
from report_kit import *


def section2():
    story = []
    story.append(Paragraph("2. Market: size, growth and segmentation", S["H1x"]))
    story.append(P(
        "The consumer non-invasive BCI market is best described as a small, fast-moving hardware category wrapped "
        "around a much larger, less measurable neurotechnology investment cycle. Three findings organise the section: "
        "published sizes are not comparable across firms; headbands and individual buyers dominate the consumer "
        "layer; and capital is concentrated in clinical and implantable work rather than in consumer wellness, "
        "which shapes what gets built and how fast."))

    story.append(Paragraph("2.1 The measurement problem: why the numbers differ", S["H2x"]))
    story.append(P(
        "Two named research houses publish 2025 estimates for closely related categories that differ by a factor of "
        "about 2.8: MarketIntelo values the <i>consumer</i> non-invasive BCI market at USD 1.30bn, while Dataintelo "
        "values all non-invasive BCI at USD 0.460bn. Both are named, publicly reachable and methodologically "
        "transparent about perimeter only in summary form. The difference is not a rounding error; it reflects "
        "whether the figure is consumer-only or includes healthcare, research and communication-control use, and "
        "whether services and software are counted in the same revenue base."))
    story.append(Fig(fig1, 470, 238))
    story.append(caption(1, "Two independent estimates of the non-invasive BCI market, 2025 and 2027.",
                        "MarketIntelo (2025) and Dataintelo (2025), both published 2025-2026; values as reported, no adjustment."))
    story.append(P(
        "A third pair of sources diverges by nearly an order of magnitude for the broader BCI category: Astute "
        "Analytica values the global BCI market at USD 2.84bn in 2024, while MarketsandMarkets values it at "
        "USD 262m in the same year. Astute includes hardware, software, services and a wider set of applications; "
        "MarketsandMarkets describes a narrower product/technology/application view. Treating either as 'the' market "
        "would be a category error. The defensible statement is a perimeter-specific range: roughly USD 0.5-1.9bn "
        "for non-invasive BCI in 2025 and USD 0.6-1.9bn in 2027, with the wider all-BCI category spanning "
        "USD 0.26-2.84bn in 2024 depending on scope."))

    rows = [["Source", "Category and perimeter", "2024 / 2025", "2027", "Later", "CAGR"],
            ["MarketIntelo (2025)", "Consumer non-invasive BCI; wellness, focus, sleep; excludes routine clinical EEG", "1.30 (2025)", "1.87", "3.20 (2034)", "20.0% (2026-34)"],
            ["Dataintelo (2025)", "All non-invasive BCI; EEG, fNIRS, MEG; research, healthcare, wellness, communication", "0.460 (2025)", "0.598", "1.705 (2035)", "14.0% (2025-35)"],
            ["Astute Analytica (2025)", "All BCI, incl. invasive; non-invasive 86% share; hardware 57%; healthcare 49%", "2.84 (2024)", "n/r", "11.20 (2033)", "16.43% (2025-33)"],
            ["MarketsandMarkets (2024)", "All BCI; product, technology, application, end-user", "0.262 (2024)", "n/r", "0.506 (2029)", "14.1% (2024-29)"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [86, 172, 58, 42, 62, 81], header=True, zebra=True))
    story.append(source_note("Table 2.1. Published market estimates, as reported. n/r = not reported in the source summary. "
                            "Values in USD billions. Sources are commercial research reports; perimeters differ and are not adjusted by the author."))

    story.append(Paragraph("2.2 Trajectory and implied growth", S["H2x"]))
    story.append(Fig(fig2, 470, 250))
    story.append(caption(2, "Reported consumer non-invasive BCI market, 2019-2027.",
                        "MarketIntelo (2025); only 2019, 2021, 2023, 2025 and 2027 are reported; line segments connect those points."))
    story.extend(bullets([
        "<b>2019-2023.</b> Reported values rise from USD 0.42bn to USD 0.91bn. The author's arithmetic implies a "
        "compound annual rate of about 21% over four years (derived: 0.91/0.42 raised to the one-quarter power, minus 1).",
        "<b>2023-2025.</b> From USD 0.91bn to USD 1.30bn, about 19% a year (derived).",
        "<b>2025-2027.</b> From USD 1.30bn to USD 1.87bn, about 20% a year (derived), consistent with the source's 20% CAGR.",
        "<b>Dataintelo's alternative path.</b> USD 0.460bn (2025) to USD 0.598bn (2027), about 14% a year (derived), "
        "matching its stated 14.0% CAGR. The two paths converge on similar short-horizon growth rates but start from "
        "different bases, which is why the 2027 levels remain a range rather than a point.",
        "<b>Interpretation.</b> The growth rate is more robust than the level. Even the narrower Dataintelo path "
        "implies the category roughly doubles by 2035; the broader MarketIntelo path implies about 2.5x by 2034. "
        "Either way, the market is small in absolute terms relative to general wellness wearables, which is why "
        "premium pricing and subscription attachment matter more than volume alone.",
    ]))

    story.append(Paragraph("2.3 Market segmentation: where the value sits", S["H2x"]))
    story.append(P(
        "Segmentation is the part of the market story that is most useful for a consumer-wellness strategy, because "
        "it separates the volume layer (low-cost headbands, individual buyers, meditation and sleep) from the value "
        "layer (clinical-adjacent applications, research-grade systems, communication and control). The splits below "
        "come from different sources and should be read as directional."))
    rows = [["Dimension", "Reported split or growth", "Consumer-wellness implication", "Source"],
            ["Component: hardware", "Hardware 57% of all BCI (2024); remainder software/services", "Hardware is commoditising; software and content drive retention", "Astute Analytica (2025)"],
            ["Component: form factor", "Headbands 45% of consumer EEG device revenue (2025), 11.8% a year to 2034; earbuds/headphones 21.5% a year", "Headband is the entry product; earbuds are the growth vector", "Dataintelo (2025-26)"],
            ["Application", "Healthcare 49% of all BCI (2024); wellness and cognitive monitoring fastest-growing consumer use; communication/control 16.7% a year; research 10.3% a year", "Clinical use carries reimbursement and validation; wellness carries scale but weaker evidence", "Astute (2025); Dataintelo (2025-26)"],
            ["End-user", "Individuals 55% of consumer EEG device revenue (2025), 12.6% a year; 58.7% of at-home neurofeedback kit revenue (USD 1.056bn of USD 1.8bn), 2025", "Direct-to-consumer is the volume channel; research/hospital remain the credibility channel", "Dataintelo (2025-26)"],
            ["Geography", "North America 35% of all BCI (2024) or 40% of non-invasive BCI revenue (2025); Europe and Asia Pacific follow", "Regulatory and privacy expectations differ by market; EU is the strictest consumer data regime", "Astute (2025); Dataintelo (2025)"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [78, 178, 168, 79], header=True, zebra=True))
    story.append(source_note("Table 2.2. Segmentation analysis across five dimensions. Percentages and growth rates are as reported by the named source; "
                            "the two North America figures are not directly comparable because the perimeters differ."))
    story.append(P(
        "The practical reading is that a consumer wellness strategy competes on form factor, comfort and content, "
        "not on signal-acquisition novelty. Headbands dominate because they are affordable, wearable and sufficient "
        "for low-frequency relaxation and focus proxies. Earbuds grow fastest because they embed sensing in an "
        "already-worn form factor. Clinical applications justify higher prices and stronger claims but require "
        "evidence and regulatory clearance that consumer wellness products generally do not pursue."))

    story.append(Paragraph("2.4 Business models and the subscription question", S["H2x"]))
    story.append(P(
        "Consumer neurotech rarely earns its cost of goods from hardware alone. The business-model evidence is "
        "qualitative because segment margins are not publicly disclosed for private companies; the report therefore "
        "describes revenue logic and risks rather than asserting margin levels."))
    rows = [["Model", "Revenue logic", "Observed example", "Key risk"],
            ["One-off hardware", "Device sale, low repeat rate, acquisition-led", "Entry EEG headbands under USD 100; mainstream headbands around USD 250", "Price competition; thin lifetime value without content"],
            ["Hardware + subscription", "Device plus recurring content, coaching or analytics", "Muse Direct with 300+ guided sessions; Myndlift human-coached remote programmes", "Churn, price sensitivity, clinical-oversight cost"],
            ["Platform / licensing", "License sensing or decoding tech to audio, gaming or enterprise partners", "Neurable licensing model after USD 35m Series A (Dec 2025); Emotiv SDK/Cortex", "Partner dependency; slower path to consumer brand"],
            ["Data and insights", "Research access, aggregated insights, enterprise analytics", "Research partnerships and SDK ecosystems; consumer data as a feature", "Highest privacy and consent risk; regulatory exposure"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [92, 130, 165, 116], header=True, zebra=True))
    story.append(source_note("Table 2.3. Business-model archetypes. Examples are named public disclosures or product descriptions; "
                            "no margin or revenue figures are inferred."))
    story.append(P(
        "The strategic implication is that the subscription layer is where retention and margin are supposed to live, "
        "and also where the ethical stakes are highest: a subscription creates a continuing relationship, a data "
        "feed and a switch cost. That is good for the user if the service is useful and transparent, and risky if "
        "it depends on increasingly granular inference. Companies that separate the diagnostic/clinical service from "
        "the consumer wellness feed will find it easier to satisfy both users and regulators."))

    story.append(Paragraph("2.5 Capital formation: broad neurotech versus BCI-specific", S["H2x"]))
    story.append(Fig(fig3, 470, 250))
    story.append(caption(3, "Reported venture capital: broad neurotech and BCI-specific deals.",
                        "Financial Times via New Market Pitch (2026) for 2024-2025; Neurotech Futures and HSBC via TTP (2025) for BCI-specific figures. "
                        "Periods and scopes differ; bars are not directly comparable."))
    rows = [["Metric", "Value", "Period", "Source and caveat"],
            ["Neurotech venture funding", "USD 2.3bn", "2024", "Financial Times, relayed by New Market Pitch (updated Nov 2026)"],
            ["Neurotech venture funding", "USD 4.8bn", "2025", "Financial Times, same relay; more than double 2024"],
            ["BCI-specific funding (implanted companies)", "USD 562m", "2024", "Neurotech Futures, cited by TTP"],
            ["BCI-specific funding", "USD 856m", "H1 2025", "HSBC, cited by TTP; half-year only"],
            ["BCI deals / companies / disclosed capital", "105 / 72 / at least USD 3.4bn", "2024-2026", "New Market Pitch tracker; excludes undisclosed amounts"],
            ["Median disclosed BCI round", "USD 22m", "2024-2026", "New Market Pitch; 59 deals with disclosed amounts"],
            ["EEG BCI deals / companies / capital", "29 / 22 / at least USD 481m", "2024-2026", "New Market Pitch; median EEG round USD 13m"],
            ["Deals above USD 50m", "14% of deals, USD 2.6bn", "2024-2026", "New Market Pitch; excluding them leaves at least USD 804m"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [150, 108, 70, 175], header=True, zebra=True))
    story.append(source_note("Table 2.4. Capital formation metrics. 'At least' reflects undisclosed amounts; the tracker is a sample of announced financings, not a market total."))
    story.extend(bullets([
        "<b>Concentration.</b> A small number of very large rounds (Neuralink USD 650m in June 2025; Precision "
        "Neuroscience USD 102m in December 2024; INBRAIN USD 50m in October 2024) account for a disproportionate "
        "share of disclosed capital. Removing deals above USD 50m leaves at least USD 804m across the tracker.",
        "<b>EEG is numerous but small.</b> EEG companies account for 29 deals and 22 companies, more than any other "
        "category, with a median round of USD 13m. This is the segment closest to consumer wellness, and it is "
        "funded at a different scale from implantable cortical work.",
        "<b>Consumer wellness is usually a downstream use, not the funded thesis.</b> Much BCI venture capital targets "
        "clinical or communication applications; consumer devices often ride on sensing or decoding technology licensed "
        "or acquired later. That sequencing helps hardware reach market but weakens the direct venture-to-consumer link.",
        "<b>What would change the picture.</b> A large strategic investment in a consumer wellness platform, or a "
        "reimbursement pathway for a clinically validated neurofeedback service, would shift capital toward the "
        "consumer layer rather than away from it.",
    ]))
    story.append(PageBreak())
    return story