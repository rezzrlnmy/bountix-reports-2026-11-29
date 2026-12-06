# -*- coding: utf-8 -*-
"""Sections 6-10 and the bibliography."""
import csv
import os

from reportlab.platypus import PageBreak, Spacer, Table, TableStyle, Paragraph
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from kit_b16 import (p, bullet, h1, h2, h3, source, callout, data_table,
                    estimate, CELL, CELL_S, CELL_H, LIGHT, NAVY, ACCENT, SLATE)

USD = "${:,.0f}"


def _model():
    """Illustrative compliance-cost model. Planning assumptions, not market prices."""
    base = dict(label=0.015, flag=0.02, minutes=6.0, rate=40.0,
                integration=0, legal=0, audit=80000)
    archetypes = {
        "candidate": dict(name="Candidate committee", assets=2000, integration=25000, legal=120000),
        "committee": dict(name="National party / campaign committee", assets=10000, integration=25000, legal=120000),
        "platform": dict(name="Large platform", assets=1000000, integration=250000, legal=400000),
    }
    out = {}
    for key, a in archetypes.items():
        d = dict(base)
        d.update(a)
        labeling = d["assets"] * d["label"]
        flagged = d["assets"] * d["flag"]
        review = flagged * (d["minutes"] / 60.0) * d["rate"]
        fixed = d["integration"] + d["legal"] + d["audit"]
        total = labeling + review + fixed
        out[key] = dict(name=d["name"], assets=d["assets"], labeling=labeling, review=review,
                        integration=d["integration"], legal=d["legal"], audit=d["audit"],
                        fixed=fixed, total=total, per_asset=total / d["assets"],
                        flagged=flagged, flag=d["flag"])
    return out


M = _model()


def _usd(n):
    return USD.format(n)


def s6(csv_path=None):
    s = []
    s.append(h1("6", "Compliance cost analysis (modelled estimate)"))
    s.append(callout(
        "Every figure in this section is an estimate",
        "No price list, tender or vendor quotation was consulted and no primary data were collected. The figures are "
        "arithmetic on the assumptions in Table 4. They show the structure of compliance cost and the scale effect; "
        "they are not procurement prices and should not be quoted as such.", fill=HexColor("#FBF3E7"),
        bar=HexColor("#B45309")))

    s.append(h2("6.1 Why the cost is modelled rather than observed"))
    s.append(p(
        "The brief requires an analysis of compliance costs for political entities and technology platforms. A "
        "defensible estimate was not available from public sources: vendors rarely publish election-period pricing, "
        "and no official statistics aggregate compliance expenditure by campaign type. Fabricating a market size would "
        "violate the evidence standard set in Section 2. The model is therefore deliberately narrow: it isolates the "
        "cost drivers that the legal texts actually create \u2014 per-asset labelling, human review of flagged content, "
        "integration, legal and regulatory work, and independent audit \u2014 and varies them transparently."))
    s.append(p(
        "The unit of analysis is one electoral cycle. Labelling and review are treated as variable costs that scale "
        "with content volume; integration, legal/regulatory work and audit are treated as fixed costs per organisation "
        "for the cycle. That split is the analytical point: the same law imposes a near-constant fixed base on actors "
        "of very different size."))
    s.append(h2("6.2 Assumptions"))
    s.append(data_table(
        ["Input", "Candidate committee", "National committee", "Large platform", "Basis"],
        [["Assets in the cycle", "2,000", "10,000", "1,000,000", "Assumption: illustrative content volume per cycle."],
         ["Automated labelling cost per asset", "$0.015", "$0.015", "$0.015", "Assumption: metadata/watermark plus light processing."],
         ["Share of assets flagged for review", "2%", "2%", "2%", "Assumption: review queue trigger, not a detection-accuracy claim."],
         ["Minutes per flagged item", "6", "6", "6", "Assumption: triage and disposition, including appeal routing."],
         ["Loaded human cost per hour", "$40", "$40", "$40", "Assumption: blended reviewer cost."],
         ["Integration (one-off, cycle)", "$25,000", "$25,000", "$250,000", "Assumption: workflow and API integration."],
         ["Legal and regulatory work", "$120,000", "$120,000", "$400,000", "Assumption: multi-jurisdiction advice, policy and reporting."],
         ["Independent audit", "$80,000", "$80,000", "$80,000", "Assumption: one audit engagement per cycle."]],
        [28 * 2.83, 22 * 2.83, 24 * 2.83, 24 * 2.83, 72 * 2.83],
    ))
    s.append(source("Table 4. Cost assumptions. All inputs are planning assumptions, not observed prices; the model is "
                    "re-runnable and the sensitivity analysis shows the effect of the most consequential input."))
    s.append(h2("6.3 Results"))
    rows = []
    for key in ("candidate", "committee", "platform"):
        m = M[key]
        rows.append([
            Paragraph(f"<b>{m['name']}</b><br/>{m['assets']:,} assets", CELL_S),
            _usd(m["labeling"]),
            _usd(m["review"]),
            _usd(m["integration"]),
            _usd(m["legal"]),
            _usd(m["audit"]),
            Paragraph(f"<b>{_usd(m['total'])}</b>", CELL_S),
            Paragraph(f"<b>{_usd(m['per_asset'])}</b>", CELL_S),
        ])
    s.append(data_table(
        ["Archetype (assets per cycle)", "Labelling", "Human review", "Integration", "Legal / regulatory", "Audit",
         "Total per cycle", "Cost per asset"],
        rows, [34 * 2.83, 17 * 2.83, 18 * 2.83, 18 * 2.83, 24 * 2.83, 16 * 2.83, 21 * 2.83, 22 * 2.83],
        font=CELL_S,
    ))
    s.append(source("Table 5. Modelled compliance cost per electoral cycle (USD). Totals include fixed and variable "
                    "components. All figures are estimates derived from Table 4."))
    s.append(p(
        f"The fixed base is {_usd(M['committee']['fixed'])} for the committee archetypes and "
        f"{_usd(M['platform']['fixed'])} for the platform, against variable costs of "
        f"{_usd(M['committee']['labeling'] + M['committee']['review'])} and "
        f"{_usd(M['platform']['labeling'] + M['platform']['review'])} respectively. Fixed costs account for "
        f"{M['committee']['fixed'] / M['committee']['total'] * 100:.1f}% of the committee's modelled total and "
        f"{M['platform']['fixed'] / M['platform']['total'] * 100:.1f}% of the platform's. The consequence is a "
        f"per-asset inversion: the candidate committee's modelled cost is {_usd(M['candidate']['per_asset'])} per "
        f"asset, roughly {M['candidate']['per_asset'] / M['platform']['per_asset']:.0f} times the platform's "
        f"{_usd(M['platform']['per_asset'])}, even though the candidate produces a thousandth of the content."))
    s.append(h2("6.4 Sensitivity and what would change the result"))
    s.append(p(
        "The flag rate is the most consequential variable, but its effect is bounded by the size of the review "
        "queue relative to fixed cost. At 1%, 2% and 6% flagged, the committee's total moves from "
        f"{_usd(M['committee']['total'] - M['committee']['review'] + M['committee']['assets'] * 0.01 * 0.1 * 40)} to "
        f"{_usd(M['committee']['total'] - M['committee']['review'] + M['committee']['assets'] * 0.06 * 0.1 * 40)}; "
        f"the platform's moves from {_usd(M['platform']['total'] - M['platform']['review'] + M['platform']['assets'] * 0.01 * 0.1 * 40)} "
        f"to {_usd(M['platform']['total'] - M['platform']['review'] + M['platform']['assets'] * 0.06 * 0.1 * 40)}. "
        "In other words, tripling the assumed review volume changes the committee's cost by a few thousand dollars and "
        "the platform's by low six figures, while neither moves the fixed-cost structure that drives the per-asset gap."))
    s.append(p(
        "Two further sensitivities matter for interpretation. First, if automated labelling cost one dollar per asset "
        "rather than one cent, the platform's variable cost would rise by about $1 million per cycle and the "
        "per-asset figure would roughly double, making variable cost material at scale. Second, if audit were not "
        "required, the fixed base would fall by $80,000 in every archetype, reducing the candidate's per-asset cost "
        "by about a third. The policy lever with the largest effect on small actors is therefore the fixed-cost base, "
        "not the price of detection software."))
    s.append(h2("6.5 Interpretation for policymakers"))
    s.append(bullet(
        "<b>Fixed costs are the equity problem.</b> A rule that imposes legal, integration and audit costs on every "
        "candidate benefits large parties that can absorb them and burdens independents. Subsidised tooling or a "
        "public compliance service is more efficient than per-asset subsidies."))
    s.append(bullet(
        "<b>Detection mandates transfer cost to the platform, not to the voter.</b> Platform-level duties are "
        "economies-of-scale friendly but may be passed through in advertising prices or bundle composition; the "
        "model does not attempt that pass-through analysis because no source supports a reliable estimate."))
    s.append(bullet(
        "<b>Do not price the model as a budget.</b> The numbers are structure, not quotes. Any procurement should "
        "re-run the arithmetic with actual vendor quotes and actual review volumes."))
    if csv_path:
        with open(csv_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["archetype", "assets_per_cycle", "labelling_usd", "human_review_usd", "integration_usd",
                       "legal_regulatory_usd", "audit_usd", "total_usd", "cost_per_asset_usd", "estimate"])
            for key in ("candidate", "committee", "platform"):
                m = M[key]
                w.writerow([m["name"], m["assets"], f"{m['labeling']:.2f}", f"{m['review']:.2f}",
                           m["integration"], m["legal"], m["audit"], f"{m['total']:.2f}",
                           f"{m['per_asset']:.4f}", "estimate"])
    return s


def s7():
    s = []
    s.append(PageBreak())
    s.append(h1("7", "Enforcement mechanisms and third-party audit"))
    s.append(p(
        "Enforcement design determines whether a labelling rule is a formality or a constraint. The reviewed "
        "instruments distribute enforcement across courts, electoral tribunals, regulators and private claimants. "
        "That dispersion is a feature of federal and multi-level systems, but it creates two recurring problems: "
        "duplicate proceedings for the same artifact, and uncertainty for platforms that must satisfy several "
        "regimes at once."))
    s.append(data_table(
        ["Jurisdiction", "Primary enforcer", "Trigger", "Remedy or sanction", "Independent audit element"],
        [["California", "Attorney General, district or city attorney, candidates and officials (private injunctive action)",
          "Report of materially deceptive content, or malice in distribution",
          "Injunction, removal, court-ordered relief; coordinated civil remedy (Code Civ. Proc. \u00a7 35)", "None"],
         ["European Union", "National market-surveillance authorities",
          "Market surveillance or complaint; general supervisory powers",
          "Administrative fines up to EUR 15m or 3% of worldwide turnover for Art. 50 breaches; corrective orders", "None specific to detection; conformity-assessment regimes apply elsewhere in the Act"],
         ["France", "Judge of interim relief (tribunal judiciaire), on application by the prosecutor, a candidate, a party or an interested person",
          "Petition during the statutory window; deliberate, artificial or automated, massive dissemination",
          "Order to cease dissemination; 48-hour decision deadline", "None"],
         ["Brazil", "Electoral courts (TSE and regional courts)",
          "Complaint or investigation in the electoral process",
          "Removal orders, administrative penalties, detention of two months to one year or 120\u2013150 days-fine under art. 323, aggravated", "None"],
         ["China", "CAC, telecoms regulator and public security",
          "Inspection, complaint or identified significant risk",
          "Compliance orders, suspension of updates or services, administrative and public-security penalties, criminal liability where constituted", "Filing, safety assessment and audit obligations for specified services, not certification of detectors"],
         ["Republic of Korea", "General enforcement under the AI Framework Act (not analysed in detail here)",
          "Not election-specific",
          "Not quantified in this review", "None in the provision examined"]],
        [20 * 2.83, 34 * 2.83, 32 * 2.83, 44 * 2.83, 40 * 2.83],
    ))
    s.append(source("Table 6. Enforcement mechanisms in the reviewed instruments. Sanctions are described at the level "
                    "the provision states; this brief does not calculate exposure."))
    s.append(h2("7.1 What an independent audit would have to cover"))
    s.append(p(
        "No reviewed instrument requires third-party certification of a detection system. A workable audit regime "
        "would need, at a minimum: a defined scope (election-period content, the languages and modalities in use); "
        "a test set that is representative but not publicly exploitable, to avoid gaming; reported precision, recall "
        "and false-positive rates by modality, with confidence intervals; evidence of human-review capacity and "
        "appeal handling; drift monitoring and re-validation after model changes; and a documented escalation path "
        "to a regulator when the system fails a published threshold. Existing AI management-system standards can "
        "provide the governance scaffold, but they do not supply a test set or a threshold."))
    s.append(p(
        "The hardest design problem is the false positive. Over-blocking legitimate political speech is a serious "
        "harm, and a certification regime that rewards recall will encourage aggressive classifiers. Any audit "
        "standard should therefore pair detection performance with a measured appeal-overturn rate and a public "
        "commitment to restoration, and should treat unexplained over-blocking as a compliance failure rather than "
        "a neutral error."))
    s.append(h2("7.2 Why no audit regime exists yet"))
    s.append(bullet(
        "<b>No common test set.</b> Election content is multilingual, multimodal and politically sensitive; creating "
        "a representative benchmark raises privacy, manipulation and sovereignty questions that the reviewed "
        "instruments do not address."))
    s.append(bullet(
        "<b>No agreed liability rule.</b> If an auditor certifies a detector that fails, who is liable \u2014 the platform, "
        "the vendor or the auditor? Without a rule, insurers and auditors price the risk unpredictably."))
    s.append(bullet(
        "<b>Jurisdictional fragmentation.</b> A platform operating in six jurisdictions would need six audit scopes "
        "unless mutual recognition were agreed, which is the core harmonisation problem in Section 9."))
    s.append(bullet(
        "<b>Cost.</b> The model in Section 6 treats audit as an $80,000 line item. For a small candidate that is "
        "disproportionate; for a platform it is immaterial. A universal audit mandate would therefore be a regressive "
        "rule unless it is threshold-based."))
    return s


def s8():
    s = []
    s.append(h1("8", "Stakeholder impact analysis"))
    s.append(p(
        "The burden of these regimes falls unevenly, and the distribution matters more than the average cost. The "
        "table uses a qualitative scale \u2014 low, moderate, high \u2014 based on the structure of the obligations in "
        "Section 4 and the cost model in Section 6. It is a structured judgement, not a measurement."))
    s.append(data_table(
        ["Stakeholder", "What changes", "Estimated burden (judgement)", "Where the cost is absorbed"],
        [["National party or campaign committee", "Labelling, provenance and campaign-period content controls; reporting channels",
          "Moderate total cost; low cost per asset", "Party treasury; fixed compliance base"],
         ["Small party", "Same legal duties, smaller volume, no scale", "High relative burden; fixed costs dominate",
          "Party treasury; potential reliance on volunteers"],
         ["Individual candidate", "Labelling of own ads; exposure to injunctive action; reporting duties",
          "High relative burden", "Candidate or party; risk of non-compliance by design"],
         ["Large platform", "Identification, labelling, reporting, redress, possible audit",
          "High absolute cost; low per-asset cost", "Platform; possible pass-through in ad pricing or bundles"],
         ["Small platform / app", "Duties may apply only above a reach threshold; otherwise market-facing obligations",
          "Variable; potentially excluded by thresholds", "Depends on scope definition"],
         ["Detection and provenance vendors", "Demand for marking, review and audit tooling; certification market if created",
          "Opportunity; uncertain demand", "Vendor revenue"],
         ["Election authorities", "New reporting intake, investigation and court support",
          "Moderate; process-heavy", "Public budget"],
         ["Journalists and voters", "More labels and provenance signals; more clutter and possible scepticism",
          "Low direct cost; some verification burden", "Individual; newsroom process"]],
        [38 * 2.83, 48 * 2.83, 42 * 2.83, 42 * 2.83],
    ))
    s.append(source("Table 7. Stakeholder impact. Burden ratings are qualitative judgements derived from the matrix and "
                    "the cost model; they are not measured quantities."))
    s.append(h2("8.1 The regressivity problem"))
    s.append(p(
        "The cost model shows why a uniform legal duty is not a uniform burden. Fixed costs of the kind assumed here "
        "mean that a candidate producing 2,000 assets can face a modelled cost per asset hundreds of times higher "
        "than a platform producing a million. The law treats the acts as similar; the economics treat them as "
        "unequal. Two consequences follow. First, compliance may become a barrier to entry for independent candidates, "
        "which is an electoral-integrity problem rather than a commercial one. Second, small actors may rationally "
        "opt out of some lawful-but-costly practices, reducing the reach of disclosure exactly where audiences are "
        "least served by institutional fact-checking."))
    s.append(h2("8.2 Second-order effects"))
    s.append(bullet(
        "<b>Over-blocking and chilled speech.</b> Detection systems optimised for recall can remove legitimate "
        "satire, documentary footage or reporting that quotes synthetic material. Every reviewed instrument contains "
        "some carve-out, but carve-outs do not help a user whose post was removed before the exception was considered."))
    s.append(bullet(
        "<b>Label fatigue and scepticism.</b> Ubiquitous labels can degrade into background noise, and a label can "
        "be read as an accusation rather than an attribution. Design should distinguish \u201ccreated by AI\u201d from "
        "\u201clikely manipulated\u201d and should avoid implying bad faith where the facts are unknown."))
    s.append(bullet(
        "<b>Asymmetric visibility.</b> Provenance helps whoever preserves metadata. Platforms, archives and "
        "republishers determine whether that information survives; a label that disappears on re-upload is a weak "
        "protection for the original creator."))
    s.append(bullet(
        "<b>Enforcement asymmetry.</b> Parties with legal teams can navigate injunctions and appeals; independent "
        "candidates may settle, remove or go silent rather than litigate. Access to justice is therefore part of "
        "the compliance architecture, not an afterthought."))
    s.append(h2("8.3 What stakeholders should ask for"))
    s.append(p(
        "Policymakers should ask whether a rule changes behaviour at acceptable speech cost, and whether small actors "
        "can comply without structural support. Platforms should ask whether their process is auditable and whether "
        "their labels survive redistribution. Candidates and parties should ask who is liable when a label is wrong "
        "and what redress exists. Those questions shape the recommendations in Section 9 more than any technical choice."))
    return s


def s9():
    s = []
    s.append(PageBreak())
    s.append(h1("9", "Recommendations for harmonisation"))
    s.append(p(
        "The recommendations target the two failures the evidence supports: a market of overlapping national overlays, "
        "and a compliance burden that falls hardest on the smallest speakers. They are sequenced so that provenance "
        "infrastructure precedes performance mandates, and so that audit is threshold-based rather than universal."))
    s.append(data_table(
        ["#", "Action", "Owner", "Timing", "Measure of success"],
        [["1", "Adopt a common three-state disclosure schema: AI-generated, AI-edited, human-created, with a mandatory "
               "machine-readable field and a plain-language label.", "Standardisation body with regulators; "
               "policymakers to adopt by reference", "12\u201318 months",
          "Interoperability test pass rate across major tools; share of electoral content carrying a machine-readable field"],
         ["2", "Require platforms to recognise valid provenance credentials instead of re-detecting content where the "
               "provenance chain is intact.", "Platform operators; standards body", "6\u201324 months",
          "Proportion of electoral content with verifiable provenance that is accepted without re-detection"],
         ["3", "Replace technology-prescriptive duties with outcome-based duties: require a documented, validated "
               "process and reported performance, not a named detector.", "Legislatures; regulators", "12\u201324 months",
          "Number of technology-specific provisions repealed or amended; publication of process and performance reports"],
         ["4", "Create a public-compliance support service and subsidised provenance tooling for small parties and "
               "candidates, with a safe harbour for good-faith labelling.",
          "Electoral authorities; public funding", "12\u201336 months",
          "Take-up among candidates below the reach threshold; compliance rate among small parties"],
         ["5", "Define an evidence standard for \u201cstate-of-the-art\u201d: documented process, periodic validation on a "
               "held-out set, appeal and restoration metrics.", "Regulators with technical standards bodies",
          "18\u201336 months",
          "Published validation reports; appeal-overturn rate within a defined band"],
         ["6", "Introduce threshold-based independent audit for platforms above a defined reach, scoped to "
               "election-period operations and accredited auditors.",
          "Regulators; auditors", "24\u201348 months",
          "Share of in-scope platforms audited; findings closed within a fixed period"],
         ["7", "Operate a single cross-border reporting and redress channel, so one report triggers review in every "
               "jurisdiction where the platform operates.", "Regulators; platform operators", "12\u201336 months",
          "Median time to first response; percentage of reports triaged once rather than multiple times"],
         ["8", "Require election-period transparency reporting: volumes detected, actioned, appealed and restored, "
               "with methodology published.", "Platform operators", "12 months, then annually",
          "Publication on time; comparability across platforms using a common schema"]],
        [8 * 2.83, 60 * 2.83, 36 * 2.83, 26 * 2.83, 40 * 2.83],
    ))
    s.append(source("Table 8. Recommendations, owners, timing and success measures. Timings are indicative "
                    "programme estimates, not statutory commitments."))
    s.append(h2("9.1 Sequencing"))
    s.append(p(
        "Provenance and the common schema (actions 1 and 2) should come first, because they reduce the need for "
        "detection at the platform layer and create the data that any later performance standard would require. "
        "Outcome-based duties (action 3) and small-actor support (action 4) can run in parallel. The evidence standard "
        "(action 5) should be published before any performance mandate is enforced, and audit (action 6) should be "
        "introduced only for platforms above a reach threshold, with the threshold set by reference to the compliance "
        "burden modelled in Section 6. The shared reporting channel (action 7) and transparency reporting (action 8) "
        "generate the operational data that makes the rest verifiable."))
    s.append(h2("9.2 What not to do"))
    s.append(bullet(
        "<b>Do not mandate a detector.</b> Naming a technology locks in a current approach, invites vendor capture and "
        "does not survive model change. Specify the outcome and the evidence."))
    s.append(bullet(
        "<b>Do not require universal audit.</b> A universal audit mandate would impose fixed costs on the smallest "
        "actors and would audit process rather than electoral impact unless carefully scoped."))
    s.append(bullet(
        "<b>Do not rely on labels alone.</b> Labels fail when metadata is stripped. Pair disclosure with provenance "
        "credentials and with a reporting route that does not depend on the original uploader."))
    s.append(bullet(
        "<b>Do not treat removal as the default.</b> The reviewed evidence shows that labelling and provenance carry "
        "most of the regulatory load; a removal-first regime increases over-blocking risk without a demonstrated "
        "accuracy basis."))
    return s


def s10():
    s = []
    s.append(h1("10", "Limitations and research agenda"))
    s.append(p(
        "This is a desk review of primary legal texts, not an empirical study. It does not measure detection "
        "performance, enforcement outcomes, adoption or speech effects. The cost analysis is a model with stated "
        "assumptions; the stakeholder ratings are structured judgements. Legal positions can change by amendment, "
        "regulatory guidance or court decision, and sub-national rules outside California were not surveyed."))
    s.append(p("Five questions would materially strengthen the next iteration:"))
    s.append(bullet(
        "<b>Detection performance in the wild.</b> What precision and recall do deployed systems achieve on "
        "election-relevant content in each language, and how do those figures move after re-encoding and "
        "redistribution?"))
    s.append(bullet(
        "<b>Enforcement outcomes.</b> How often do platforms act on reports, how quickly, and with what appeal and "
        "restoration rates? Public statistics would allow comparison across the six jurisdictions."))
    s.append(bullet(
        "<b>Small-actor compliance.</b> What do small parties and independent candidates actually spend, and what "
        "do they do when the fixed cost is prohibitive? Survey data would test the regressivity finding."))
    s.append(bullet(
        "<b>Speech effects.</b> Do labelling regimes change the production or dissemination of synthetic political "
        "content, and do they increase scepticism about authentic content? These require longitudinal, "
        "mixed-method work."))
    s.append(bullet(
        "<b>Harmonisation feasibility.</b> Would mutual recognition of provenance and a shared reporting channel "
        "reduce net compliance cost, or shift it onto platforms? A cost-allocation study would answer the question "
        "that the model in Section 6 deliberately leaves open."))
    s.append(Spacer(1, 4 * mm))
    s.append(callout(
        "Bottom line",
        "The reviewed world has moved from asking whether synthetic media exists to requiring that its artificial "
        "origin be visible. That is a genuine advance in voter information. It is not yet a regime of detection "
        "mandates: identification duties are rare, report-triggered and performance-undefined. Harmonisation should "
        "therefore standardise the label, the provenance record and the reporting channel, and should defer hard "
        "performance mandates until measurement exists."))
    return s


def bibliography():
    s = []
    s.append(PageBreak())
    s.append(Paragraph("Bibliography and evidence register", ParagraphStyle(
        "bibh", fontName="LibSans-Bold", fontSize=16.5, leading=19.5, textColor=NAVY, spaceAfter=7)))
    s.append(p(
        "All sources are public and were consulted on 6 December 2026. Entries are ordered by first citation. "
        "Locator details are given so that each statement in the brief can be checked against the primary text.", ))
    entries = [
        ("S1", "Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down "
               "harmonised rules on artificial intelligence (Artificial Intelligence Act), OJ L 2024/1689, 12.7.2024, "
               "Arts. 3(60), 50, 99 and Recital 136.",
         "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng"),
        ("S2", "European Commission, \u201cThe enforcement framework of the AI Act\u201d (penalty levels for prohibited "
               "practices and other breaches).",
         "https://digital-strategy.ec.europa.eu/en/policies/enforcement-ai-act"),
        ("S3", "California Assembly Bill 2655, \u201cDefending Democracy from Deepfake Deception Act of 2024\u201d, "
               "Stats. 2024, ch. 261, adding Elections Code \u00a7\u00a7 20510\u201320520; approved 17 September 2024.",
         "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240AB2655"),
        ("S4", "California Assembly Bill 2839, \u201cElections: deceptive media in advertisements\u201d, Stats. 2024, "
               "ch. 262, adding Elections Code \u00a7 20012 and amending Code of Civil Procedure \u00a7 35.",
         "https://leginfo.legislature.ca.gov/faces/billCompareClient.xhtml?bill_id=202320240AB2839&showamends=false"),
        ("S5", "California Office of Voter Registration / OCVote, \u201c2025 New California Election Laws\u201d, "
               "chaptered-legislation quick reference, 30 December 2024 (chapter numbers and effective dates).",
         "https://ocvote.gov/election-library/docs/2025%20New%20Election%20Laws%20Report_Combined_12.30.24.pdf"),
        ("S6", "France, Loi n\u00b0 2018-1202 du 22 d\u00e9cembre 2018 relative \u00e0 la lutte contre la manipulation de "
               "l'information, art. L. 163-2 Code g\u00e9lectoral; Journal officiel.",
         "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000037847559"),
        ("S7", "Conseil constitutionnel, D\u00e9cision n\u00b0 2018-773 DC du 20 d\u00e9cembre 2018, "
               "[Loi relative \u00e0 la lutte contre la manipulation de l'information].",
         "https://www.conseil-constitutionnel.fr/sites/default/files/as/root/bank_mm/decisions/2018773dc/2018773dc.pdf"),
        ("S8", "Brazil, Lei n\u00ba 14.192, de 4 de agosto de 2021, which altered art. 323 of the C\u00f3digo Eleitoral "
               "(penalty: deten\u00e7\u00e3o de dois meses a um ano, ou 120 a 150 dias-multa; \u00a7\u00a7 1\u00ba and 2\u00ba).",
         "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14192.htm"),
        ("S9", "Tribunal Superior Eleitoral, Reposit\u00f3rio: Enfrentamento \u00e0 desinforma\u00e7\u00e3o eleitoral, "
               "theme page on the use of AI in disagreement with labelling rules, reproducing art. 9-B of "
               "Resolu\u00e7\u00e3o TSE n\u00ba 23.610/2019.",
         "https://temasselecionados.tse.jus.br/temas-selecionados/repositorio-decisoes-sobre-enfrentamento-desinformacao-eleitoral"),
        ("S10", "Tribunal Superior Eleitoral, Resolu\u00e7\u00e3o n\u00ba 23.732, de 27 de fevereiro de 2024, "
                "which altered Resolu\u00e7\u00e3o n\u00ba 23.610/2019, including art. 9-C.",
         "https://www.tse.jus.br/legislacao/compilada/res/2024/resolucao-no-23-732-de-27-de-fevereiro-de-2024"),
        ("S11", "China: Cyberspace Administration, Ministry of Industry and Information Technology and Ministry of Public Security, Order No. 12, Order No. 12, \u201cMeasures for the Administration "
                "of Deep Synthesis of Internet Information Services\u201d, adopted 3 November 2022, published "
                "25 November 2022, in force 10 January 2023, Arts. 2, 7, 10\u201322.",
         "https://www.miit.gov.cn/zcfg/xxtxl/art/2023/art_2f2790829e49443ba20a8a2f6d5b45dc.html"),
        ("S12", "Republic of Korea, Framework Act on AI Development and Trust-Based Foundation "
                "(\u201cAI Framework Act\u201d), Act No. 21311, Art. 31 (transparency obligations), in force 22 January 2026.",
         "https://www.law.go.kr/LSW/lsInfoR.do?lsiSeq=282791&efYd=20260122"),
        ("S13", "Ministry of Science and ICT (Republic of Korea), policy notice on the entry into force of the AI "
                "Framework Act and its labelling rules, 21 January 2026.",
         "https://www.korea.kr/news/policyNewsView.do?newsId=148958380"),
        ("S14", "Tribunal Superior Eleitoral, Reposit\u00f3rio: Enfrentamento \u00e0 desinforma\u00e7\u00e3o eleitoral, "
                "index of decisions on AI, labelling and electoral disinformation (used for the art. 9-B description "
                "and enforcement context).",
         "https://temasselecionados.tse.jus.br/temas-selecionados/repositorio-decisoes-sobre-enfrentamento-desinformacao-eleitoral"),
    ]
    style = ParagraphStyle("bib", fontName="LibSerif", fontSize=8.6, leading=11.6,
                          leftIndent=16 * mm, firstLineIndent=-16 * mm, spaceAfter=6.5,
                          textColor=HexColor("#1B1B1B"))
    for num, text, url in entries:
        s.append(Paragraph(f"<b>{num}</b>&nbsp;&nbsp;{text}<br/>"
                          f"<font color='#1F6F8B' size='7.6'>{url}</font>", style))
    s.append(Spacer(1, 4 * mm))
    s.append(Paragraph(
        "Note on the Chinese entry: the instrument is a departmental rule jointly issued by the Cyberspace "
        "Administration, the Ministry of Industry and Information Technology and the Ministry of Public Security; "
        "the entry cites the Ministry of Industry and Information Technology publication. The Korean act is cited "
        "by its consolidated English-language statute reference on the national law portal.",
        ParagraphStyle("bibnote", fontName="LibSerif", fontSize=7.8, leading=10.6, textColor=SLATE,
                      spaceBefore=4)))
    return s