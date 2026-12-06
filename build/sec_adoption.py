"""Section 3: adoption, users, price, efficacy evidence and barriers."""
from report_kit import *


def section3():
    story = []
    story.append(Paragraph("3. Adoption, users, price and efficacy evidence", S["H1x"]))
    story.append(P(
        "Adoption in consumer neurotechnology is not a single curve. It is the product of device reach, price "
        "access, demonstrated usefulness and trust in what the device knows. This section separates those layers: "
        "who owns devices, what they pay, what blinded trials actually show, and where acceptance breaks down."))

    story.append(Paragraph("3.1 Installed base and user counts", S["H2x"]))
    story.append(P(
        "User counts are the weakest part of the public evidence. Companies report users, registered accounts, "
        "cumulative units and active users with different definitions, and third-party trackers estimate platform "
        "activity. The table reports each figure with its definition and a caution; the numbers should not be summed."))
    rows = [["Company / segment", "Metric", "Value", "Reference period", "Source and caution"],
            ["InteraXon (Muse)", "Active users (company claim)", "500,000+", "2026", "InteraXon website; self-reported, definition not specified"],
            ["InteraXon (Muse)", "Cumulative headband units sold", "1.2 million+", "Early 2026", "Dataintelo (2026); third-party estimate, single source (S)"],
            ["Emotiv", "Users worldwide", "100,000+", "2025-26", "Dataintelo (2026); company-adjacent, single source (S)"],
            ["Emotiv", "Peer-reviewed studies using EPOC", "382", "To 2025-26", "Dataintelo (2026); count depends on inclusion criteria"],
            ["At-home EEG neurofeedback", "Active users globally", "4.3 million (2.1 million in 2022)", "Early 2026 / 2022", "Dataintelo (2026); single source (S), platform-defined"],
            ["Consumer EEG devices", "Vendor revenue", "USD 117m", "2025", "Dataintelo (2025); market estimate, not unit sales"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [86, 108, 92, 66, 157], header=True, zebra=True))
    story.append(source_note("Table 3.1. Installed-base indicators. S = single independent source. Units sold and active users are "
                            "different measures and should not be reconciled arithmetically."))
    story.append(P(
        "The coexistence of 500,000+ Muse users and 1.2 million+ cumulative units is plausible if units include "
        "multiple devices per household, replacements, or sales through channels not counted as active accounts. "
        "It is also a reminder that 'users' can mean anyone who ever opened an app. For market sizing, unit sales "
        "and active-user figures should be treated as separate indicators, not reconciled into one penetration rate."))

    story.append(Paragraph("3.2 Price, access and the subscription add-on", S["H2x"]))
    story.append(P(
        "Price is the most visible adoption barrier. Consumer EEG headbands sit in a wide band, from entry-level "
        "devices under USD 100 to premium sleep and focus models above USD 450. Retail snapshots change often; "
        "the values below are a December 2026 listing check, not a stable market price, and exclude tax and shipping."))
    rows = [["Product tier", "Indicative price (USD)", "Positioning", "Adoption implication"],
            ["Entry single-channel EEG", "Under 100", "Beginner, novelty, limited feedback", "Low barrier; low clinical or attentional resolution"],
            ["Mainstream EEG headband", "About 250", "Meditation, basic focus, app ecosystem", "Mass-premium; needs content to justify use"],
            ["Premium EEG + fNIRS sleep/focus", "About 475", "Sleep staging, combined sensing", "High price; requires clear sleep or wellness value"],
            ["Subscription add-on", "Recurring (varies)", "Guided sessions, coaching, advanced metrics", "Converts hardware into recurring revenue; raises total cost of ownership"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [118, 92, 150, 143], header=True, zebra=True))
    story.append(source_note("Table 3.2. Indicative consumer price points. Third-party retail listing snapshot, 6 December 2026; "
                            "manufacturer and regional pricing change. Verify before purchase or use in a business case."))
    story.extend(bullets([
        "<b>Absolute price is a moderate barrier; total cost of ownership is the bigger one.</b> A USD 250 device plus "
        "a recurring subscription can exceed the price of many other wellness trackers within a year.",
        "<b>Free or low-cost tiers reduce friction but limit data depth.</b> If the valuable signal requires premium "
        "hardware or a subscription, the addressable market is the segment willing to pay, which skews older, more "
        "resourced and more health-engaged.",
        "<b>Regional access matters.</b> Import duties, certification and payment methods change effective price "
        "materially outside North America and Western Europe.",
    ]))

    story.append(Paragraph("3.3 What blinded evidence shows about efficacy", S["H2x"]))
    story.append(P(
        "Efficacy is where consumer claims diverge most sharply from the evidence. The most rigorous recent synthesis "
        "examined neurofeedback for ADHD using probably blinded outcomes and neuropsychological measures. Its central "
        "result is a near-zero pooled effect on total symptoms once blinding is adequate, with small effects only in "
        "selected protocol or outcome analyses. That does not prove neurofeedback never helps; it means the average "
        "effect in well-blinded trials is too small to support stand-alone treatment claims."))
    story.append(Fig(fig4, 500, 292))
    story.append(caption(4, "ADHD neurofeedback: probably blinded effect sizes with 95% confidence intervals.",
                        "Westwood et al., JAMA Psychiatry 2025;82(2):118-129. SMD = standardized mean difference; positive favours neurofeedback."))
    rows = [["Analysis", "Design / sample", "Effect (SMD, 95% CI)", "Interpretation"],
            ["ADHD total symptoms, all RCTs, probably blinded", "20 RCTs, 1,214 participants", "0.04 (-0.10 to 0.18), p = 0.56", "No meaningful average benefit; confidence interval rules out large effects"],
            ["ADHD total, standard protocols only", "9 RCTs, 681 participants", "0.21 (0.02 to 0.40), p = 0.03", "Small effect; protocol heterogeneity limits generalisation"],
            ["Processing speed (neuropsychological)", "15 analyses, 909 participants", "0.35 (0.01 to 0.69)", "Small effect with high heterogeneity; multiple dependent estimates"],
            ["Longer-term follow-up, all RCTs", "Mean 6 months (range 6-12)", "No significant effects except processing speed 0.32 (0.04 to 0.61)", "No durable general benefit detected"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [132, 104, 132, 135], header=True, zebra=True))
    story.append(source_note("Table 3.3. ADHD neurofeedback evidence. Westwood SJ, Aggensteiner P, Kaiser A, et al. JAMA Psychiatry 2025;82(2):118-129. "
                            "Positive SMD favours neurofeedback; CIs crossing zero indicate no clear average effect."))
    story.append(P(
        "Two adjacent syntheses show why the picture is contested. A 2025 network meta-analysis in Lancet Psychiatry "
        "found no difference between active non-pharmacological components and placebo on clinician-reported symptoms, "
        "while self-report scales favoured CBT, neurofeedback and relaxation therapy. A 2025 Scientific Reports "
        "meta-analysis reported medium effects of neurofeedback on inhibitory control and working memory in children "
        "with ADHD. These are not necessarily contradictory: self-report and unblinded designs, different outcome "
        "sets and different samples can produce different estimates. The conservative reading for consumer marketing "
        "is that well-blinded average effects are small, and that claims should be framed as self-regulation or "
        "relaxation support rather than treatment."))
    story.append(callout(
        "What this means for 'focus' and 'sleep' claims",
        "The ADHD evidence does not directly test relaxation or sleep endpoints, and extrapolating it is an author "
        "judgement, not a finding. It does establish a methodological standard: a credible wellness claim needs a "
        "pre-registered outcome, a validated instrument and a comparator that controls for attention, expectation "
        "and contact time. Most consumer wellness studies do not meet that bar, which is why the report treats "
        "wellness efficacy as <b>unproven but plausible</b> rather than established.",
        bg=colors.HexColor("#F3F0E7"), border=AMBER))

    story.append(Paragraph("3.4 Adoption barriers and how they interact", S["H2x"]))
    rows = [["Barrier", "Mechanism", "Evidence or indicator", "Mitigation"],
            ["Cost and total cost of ownership", "Device price plus subscription; opportunity cost versus other wellness spend", "Indicative USD 100-475 device prices (Table 3.2)", "Tiered pricing, free core features, durable hardware"],
            ["Comfort, fit and sensor quality", "Headband pressure, hair, sweat, movement; intermittent contact degrades signal", "Qualitative user themes in market research; not a quantified rate in this review", "Adjustable fit, dry/spring sensors, setup guidance, signal-quality feedback"],
            ["Efficacy uncertainty", "Weak or unblinded evidence; placebo and attention effects", "SMD 0.04 for probably blinded ADHD symptoms; small selected effects", "Conservative claims; independent trials; transparent uncertainty"],
            ["Privacy and trust", "Inference about mood, focus, sleep; fear of secondary use or surveillance", "58% unwilling to share (Duke); 51% assumed consent (AEPID)", "On-device processing, granular consent, independent audit, no secondary use by default"],
            ["Consent complexity", "Long terms, bundled permissions, broad data-use clauses", "51% assumed consent was given (AEPID); 58% control preference (Duke)", "Plain-language layered consent; just-in-time permissions; withdrawal in one step"],
            ["Expectation gap", "Wellness framing oversells therapeutic or cognitive enhancement", "Blinded nulls for stand-alone ADHD treatment; thinner wellness evidence", "Educational labelling; 'wellness, not medical' where true; clinical referral pathways"],
            ["Interoperability and lock-in", "Proprietary APIs, app dependence, data portability limits", "Platform-dependent user counts; no public interoperability data", "Open export standards, device-agnostic support, clear exit terms"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [92, 128, 142, 141], header=True, zebra=True))
    story.append(source_note("Table 3.4. Adoption barriers, mechanisms and mitigations. Barriers are synthesised from the cited evidence; "
                            "quantified penetration and churn rates are not publicly available at the level needed here."))

    story.append(Paragraph("3.5 From capability to acceptance", S["H2x"]))
    story.append(P(
        "Technological capability and consumer acceptance are related but not proportional. A device can measure "
        "more than a user can interpret, and more interpretation creates more inference risk. The map below pairs "
        "capability with the acceptance condition it imposes."))
    rows = [["Capability", "What it enables", "Consumer promise", "What acceptance requires", "Current evidence gap"],
            ["Surface EEG with artifact rejection", "Relaxation, focus and sleep proxies", "Understand your mental state", "Comfort, setup simplicity, stable signal", "Device-specific validity for wellness endpoints is rarely published"],
            ["Real-time neurofeedback", "Operant self-regulation of selected rhythms", "Train your brain", "Credible protocol, feedback timing, progress", "Blinded ADHD effects small; wellness protocols under-tested"],
            ["Automated inference (attention, emotion, cognition)", "Personalised feedback and insights", "Know yourself better", "Accuracy claims, explainability, bias testing", "Inference validation outside laboratory conditions"],
            ["Longitudinal personalisation", "Trends, baselines, adaptive content", "See progress over time", "Data portability, transparent baselines", "Retention and outcome evidence is limited"],
            ["Cloud/mobile integration", "Access, reminders, coaching", "Seamless habit support", "Security, uptime, clear data roles", "Incidental disclosure risk is under-disclosed"],
            ["fNIRS and hybrid sensing", "Blood-flow and combined-modality signals", "Richer picture", "Calibration, comfort, cost", "Consumer-grade validation is early"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [104, 104, 92, 112, 137], header=True, zebra=True))
    story.append(source_note("Table 3.5. Capability-to-acceptance map. Evidence-gap judgements are the author's synthesis of the sources in this report."))
    story.append(P(
        "The conclusion is deliberate: the binding constraints for consumer wellness are trust, comfort and "
        "demonstrated usefulness, not raw signal resolution. A device that measures well but infers little, stores "
        "little and explains itself clearly may outperform a more capable device that feels surveillance-like. "
        "That is a design finding as much as a market finding."))
    story.append(PageBreak())
    return story