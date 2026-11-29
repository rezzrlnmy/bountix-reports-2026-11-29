#!/usr/bin/env python3
"""Build the Bountix research-report deliverables (PDF + DOCX + 1-page infographic)."""
import json, os, re
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.pdfgen.canvas import Canvas
from pypdf import PdfReader
from docx import Document
from docx.shared import Pt as DPt, Inches as DInches
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx27lqpz0116kc2p04mgtmu8"
TITLE = ("Consumer Trust in AI-Generated Product Reviews and Its Influence on "
         "E-Commerce Conversion and Return Rates, 2024–2026")
PDF = f"{OUT}/bountix_{BID}.pdf"
DOCX = f"{OUT}/bountix_{BID}.docx"
INFO = f"{OUT}/bountix_{BID}_infographic.pdf"
LEDGER = f"{OUT}/citations_{BID}.json"
MAP = f"{OUT}/source_map_{BID}.json"

with open(LEDGER) as f:
    ledger = json.load(f)
with open(MAP) as f:
    registered = json.load(f)
URLS = {}
for item in registered:
    URLS[item["id"]] = item["url"]
for key, value in ledger.items():
    if isinstance(key, str) and key.isdigit():
        URLS[int(key)] = value.get("url", URLS.get(int(key), ""))

SOURCES = {
 1: ("Omnisend / Cint", "2 Apr 2026", "Survey", "US trust in reviews; n=1,072; MOE ±3%"),
 2: ("Yelp / YouGov", "5 Feb 2025", "Survey", "US review readers; n=2,630 (2,352 readers); MOE not disclosed"),
 3: ("Reputation / Prodege (US)", "9 Oct 2024", "Survey", "US review trust; n=2,000; MOE not disclosed"),
 4: ("Reputation / Prodege (UK)", "26 Nov 2024", "Survey", "UK AI-review concern; n=530; MOE not disclosed"),
 5: ("YouGov retail AI", "2 Jan 2026; field 4 Dec 2025", "Survey", "US retail AI trust; n=1,287; MOE ±3 pp"),
 6: ("IAB / Talk Shoppe", "Oct 2025", "Survey + sessions", "US AI shopping trust; n=600 + 450+ sessions; MOE not disclosed"),
 7: ("SurveyMonkey", "Jan 2025", "Survey", "US AI marketing sentiment; n=2,329; modelled error ±2.5 pp"),
 8: ("Lazada / Kantar", "29 Oct 2024; field Sep 2024", "Survey", "SEA 6 markets; n=6,038; MOE not disclosed"),
 9: ("Ipsos AI Monitor 2025", "Jun 2025", "Survey", "30 countries; n=23,216; MOE not disclosed (online panel)"),
 10: ("Trustpilot / FocalData", "24 Nov 2026; field Apr 2026", "Survey + moderation data", "UK n=504; DE+IT n=1,001; MOE not disclosed"),
 11: ("Edelman Trust Barometer Flash Poll", "Oct 2025", "Survey", "5 markets; n=1,000–1,001/country; MOE ±3.1 pp (95%)"),
 12: ("FTC final rule announcement", "14 Aug 2024", "Regulator", "Fake-review rule scope; AI-generated fake reviews"),
 13: ("Federal Register 89 FR 68034", "22 Aug 2024; effective 21 Oct 2024", "Regulator", "Legal effective date and prohibitions"),
 14: ("FTC rule Q&A", "undated page; accessed 29 Nov 2026", "Regulator", "Interpretation, scope, liability"),
 15: ("European Commission, AI Act Art. 50 FAQ", "updated 24 Jul 2026", "Regulator", "Applies 2 Aug 2026; grace to 2 Dec 2026; fines"),
 16: ("Amazon (About Amazon)", "16 Jun 2025", "Platform", "AI review highlights use verified-purchase corpus"),
 17: ("Amazon Trustworthy Shopping", "undated page; accessed 29 Nov 2026", "Platform", "Fake-review enforcement process and reporting channels; no count disclosed"),
 18: ("Shopee AI Terms of Service", "undated page; accessed 29 Nov 2026", "Platform", "AIGC scope; third-party AIGC labelling; no fake reviews"),
 19: ("Shopee Live AI guidelines", "27 Nov 2025", "Platform", "Labels, watermarks, no fabricated reviews"),
 20: ("Shopee Video AIGC guidelines", "effective 6 Nov 2026", "Platform", "AI-generated toggle; 12 penalty points"),
 21: ("Etsy, Creativity and Trust in the Age of AI", "22 Oct 2026", "Platform", "Unedited photo; bot listings banned; disclosure"),
 22: ("Etsy Seller Handbook", "22 Oct 2026", "Platform", "AI-created items and disclosure"),
 23: ("Singapore MHA, TR 76 update", "26 Sep 2025", "Regulator", "Fake reviews; misleading UI; AI use guidance"),
 24: ("Bird & Bird, China labelling rules", "20 May 2025", "Legal analysis", "CAC measures issued 14 Mar 2025, effective 1 Sep 2025"),
 25: ("SCMP, Taobao AI-image crackdown", "27 Mar 2025", "News / platform", "Visual indicators; ~100,000 images blocked"),
 26: ("CHEAA, Beijing Consumers Association pledge", "4 Dec 2025", "Industry pledge", "JD.com + 7 platforms; labelling, review"),
 27: ("Choi, Ghose, Lee & Oh, FTC conference", "2025/2026; experiment Nov 2024–Aug 2025", "Working paper", "AI-disclosure paradox; consideration vs purchase"),
 28: ("Fang et al., arXiv 2510.12049", "v6 30 Jun 2026; field Sep 2023–Jun 2024", "Field experiments", "7 RCTs; conversion +1–22%; returns guardrails"),
 29: ("Wang, Tong & Dong, PACIS 2025", "2025", "Field experiment", "Trip.com GAI summaries; 8,000/arm; +8.7% purchase rate"),
 30: ("Adobe Digital Insights", "12 Jan 2026", "Analytics + survey", "AI referrals +31% conversion; returns −1.2% YoY; n>1,000"),
 31: ("eCommerceBytes", "19 Sep 2025", "Secondary report", "eBay API License Agreement update dated 5 Sep 2025"),
}

C = []
def h1(t): C.append(("h1", t))
def h2(t): C.append(("h2", t))
def p(t): C.append(("p", t))
def bullet(t): C.append(("bullet", t))
def note(t): C.append(("note", t))
def table(head, rows, widths=None): C.append(("table", (head, rows, widths)))
def pb(): C.append(("pb", None))

# ---------------- Page 1: cover ----------------
C.append(("cover", TITLE))
p("BOUNTY_ID: " + BID)
p("Research report | Evidence synthesis | Desk research, remote and headless")
p("Prepared: 29 November 2026 | Version 1.0 | Language: English")
h2("Scope")
p("Global marketplaces plus North America, Europe, Southeast Asia and China-based platforms; period 2024–2026. "
  "The report synthesises published consumer surveys, randomised field-experiment readouts and dated platform/regulator policies.")
h2("Evidence-status convention")
bullet("Observed finding — reported by the named source; not generalized beyond that source's sample or setting.")
bullet("Analyst estimate / directional, not confirmed — transparent author extrapolation with arithmetic shown; never a measured result.")
bullet("Not disclosed — the source published no sample size, margin of error, or policy date; no value was imputed.")
p("All citations are numbered and resolved in Appendix A. No primary data, accounts, credentials, spending or social posts were used.")
pb()

# ---------------- Page 2: executive summary ----------------
h1("Executive summary")
p("The 2024–2026 window shows a trust asymmetry: buyers still rely heavily on reviews, yet they distrust AI-authored "
  "text and are more willing to accept AI-generated summaries when provenance is visible. Survey results differ sharply "
  "by market, and causal evidence on conversion is stronger than evidence on returns.")
bullet("Reviews remain a trust anchor: 84% of US consumers say they trust online product reviews (n=1,072; MOE ±3%; 2 Apr 2026). [1]")
bullet("AI-authored reviews are rejected: 88% of US review readers oppose AI-generated reviews on review platforms (n=2,352 review readers of 2,630 adults; MOE not disclosed; fieldwork 15–17 Jan 2025). [2]")
bullet("Regional contrast is large: 90% of Southeast Asian shoppers in six markets trust AI product summaries and 88% decide with AI content (n=6,038; MOE not disclosed; Sep 2024), [8] versus 26% of US adults trusting AI in retail (n=1,287; MOE ±3 pp; Dec 2025). [5]")
bullet("Conversion evidence is positive but feature-specific: a Trip.com field experiment found an 8.7% purchase-rate lift from GAI review summaries (n=8,000 per arm), [29] and seven retail RCTs found 1%–22% conversion gains across GenAI workflows. [28]")
bullet("Disclosure is not neutral: an FTC-presented field experiment found AI labels raised early consideration while reducing late purchase with mixed framing; positive-only framing reversed the sign. [27]")
bullet("Returns show no confirmed deterioration: available retail experiments report no worsening of return rates or ratings, [28] while 68% of AI-using shoppers self-report lower return likelihood and holiday-2025 returns fell 1.2% YoY. [30]")
note("BOTTOM LINE (analyst estimate / directional, not confirmed): the measurable upside is concentrated in well-grounded AI summaries with visible provenance; the measurable downside is disclosure-driven purchase friction and summary hallucination. No figure in this report should be read as a universal conversion or return-rate effect.")
pb()

# ---------------- Page 3: scope and method ----------------
h1("1. Scope, questions and method")
h2("1.1 Research questions")
p("RQ1 — Which trust cues shape acceptance of AI-generated or AI-summarised reviews? RQ2 — What changed in platform and "
  "regulator policy between 2024 and 2026? RQ3 — What early evidence exists on conversion and returns? RQ4 — Which risks "
  "dominate the next 24 months?")
h2("1.2 Definitions")
bullet("AI-authored review: review text generated by a model and published as if it were a customer's own account — treated by the FTC rule as a fake review when it misrepresents the reviewer. [12][13]")
bullet("AI-summarised review: a generated summary grounded in an existing verified-purchase review corpus, e.g. Amazon review highlights. [16]")
bullet("AI-assisted review: a real customer edits their own experience with a tool; policy treatment differs by platform and is not uniformly published.")
h2("1.3 Evidence and methodology protocol")
p("Public web retrieval and page extraction were performed on 29 November 2026. Only sources with a named publisher and an "
  "identifiable publication date or fieldwork window were retained for the survey and policy tables. Each survey figure "
  "is paired with its published sample size and margin of error; where either is absent, the table states \"not disclosed\". "
  "No margin of error was calculated for non-probability panels.")
p("Experimental readouts are reported as the effect observed in that study, with sample size and design noted when the source "
  "discloses them. Author extrapolations are isolated in boxes labelled \"analyst estimate / directional, not confirmed\", "
  "with the arithmetic shown. Policy dates come from the platform or regulator pages themselves, or from a dated legal "
  "analysis where the primary text was unavailable.")
h2("1.4 Limitations")
p("Coverage is limited to English-language public sources; several platform policy pages carry no visible publication date. "
  "Vendor-funded surveys may overstate favourable AI attitudes, and self-reported purchase or return intent is not behaviour. "
  "No published causal estimate isolating AI-authored (as opposed to AI-summarised) reviews on returns was located.")
pb()

# ---------------- Page 4: trust framework 1 ----------------
h1("2. Trust-perception framework")
p("The framework treats trust as a five-construct judgement formed at the point where a shopper encounters review content. "
  "It separates what the text says from who is believed to stand behind it and from the governance around it.")
table(["#", "Construct", "Trust signal", "Failure mode", "Observed evidence"],
[
["C1", "Source authenticity", "Verified purchase; identifiable reviewer", "Synthetic persona; insider or paid review", "88% oppose AI-generated reviews; 83% would avoid a business with fake or compensated reviews [2]."],
["C2", "Process transparency", "Visible AI label; explanation of how the summary was made", "Undisclosed generation; unverifiable provenance", "79% expect companies to disclose AI use [9]; 75% say explanation of generation raises trust [6]; FTC/EU rules [13][15]."],
["C3", "Content diagnosticity", "Specific, balanced, text-rich detail", "Generic filler; unsupported claims", "71% do not count a star rating alone as a review; 88% prefer written text [2]; objective summaries performed better [29]."],
["C4", "Platform governance", "Moderation, appeals, verification, enforcement", "Fake-review flood; uncorrected summary errors", "7.8m fake reviews removed in 2025 (11% of submissions) [10]; Amazon blocks at scale [17]; Shopee penalty points [20]."],
["C5", "Contextual calibration", "Trust matched to the task and market", "Blanket trust or blanket rejection", "US adults trust AI for price comparison (65%) but not order placement (14%) [5]; SEA trust far higher [8]."],
], [22, 84, 108, 108, 189])
p("Framework use: score each construct 0–2 for a proposed feature; a score below 1 on C1 or C2 is a deployment blocker "
  "regardless of expected conversion gain. This is an analyst decision heuristic, not a validated scale.")
pb()

# ---------------- Page 5: framework 2 ----------------
h1("2.1 Trust across the decision funnel")
p("Trust is stage-dependent. The same AI disclosure can increase exploration yet suppress purchase, which is why aggregate "
  "sentiment scores mispredict checkout behaviour. [27]")
table(["Stage", "Shopper question", "Effect of AI review content", "Best-supported trust lever", "Source"],
[
["Discovery", "Does this product exist for me?", "Summaries reduce search cost; AI labels can raise consideration.", "Show that summary is grounded in real reviews.", "[6][27][29]"],
["Evaluation", "Can I believe this claim?", "Trust falls when authorship or sourcing is unclear; shoppers seek independent verification.", "Source links; verified-purchase provenance; explanation.", "[6][9][16]"],
["Purchase", "Do I buy now?", "Mixed-framing AI labels reduced purchase in one experiment; positive-only framing reversed it.", "Stage-aware label wording; avoid blanket framing.", "[27]"],
["Post-purchase", "Did the product match?", "Grounded summaries can reduce mismatch; hallucinated highlights create expectation gaps.", "Audit summaries against review corpus; easy correction path.", "[16][19][28]"],
], [66, 118, 150, 112, 65])
h2("2.2 What this means for measurement")
bullet("Measure consideration and purchase separately; a single conversion metric hides the disclosure paradox. [27]")
bullet("Report trust and behaviour by market: a SEA–US pooled average would erase a 64-point gap in retail-AI trust. [5][8]")
bullet("Pair survey intent with behavioural logs; 89% of IAB respondents say they double-check AI information before purchase. [6]")
note("Framework caveat: construct scoring and the stage mapping are analyst structure built on cited findings; they are not a published instrument.")
pb()

# ---------------- Page 6: survey evidence ----------------
h1("3. Survey evidence with disclosure")
p("Every figure below is accompanied by the sample size and margin of error as published. \"Not disclosed\" means the "
  "publisher did not state a margin of error; it does not mean zero error. Survey percentages are self-reported attitudes.")
table(["Survey (date)", "Market", "Sample size", "Margin of error", "Key figures used here"],
[
["Omnisend/Cint (2 Apr 2026) [1]", "US", "n=1,072", "±3%", "84% trust reviews; 33% trust them more than 2 years ago; 86% have AI concerns."],
["Yelp/YouGov (5 Feb 2025) [2]", "US", "n=2,630 adults; 2,352 review readers", "Not disclosed", "88% oppose AI-generated reviews; 83% avoid firms with fake/compensated reviews; field 15–17 Jan 2025."],
["Reputation/Prodege (9 Oct 2024) [3]", "US", "n=2,000", "Not disclosed", "87% cannot distinguish genuine from AI reviews; 53% fear AI compromises review trust."],
["Reputation/Prodege (26 Nov 2024) [4]", "UK", "n=530", "Not disclosed", "49% concerned about authenticity of AI reviews; 87% cannot distinguish them."],
["YouGov (2 Jan 2026; field 4 Dec 2025) [5]", "US", "n=1,287", "±3 pp", "26% trust AI in retail; 65% trust price comparison; 14% trust AI placing orders."],
["IAB/Talk Shoppe (Oct 2025) [6]", "US", "n=600 survey; 450+ sessions", "Not disclosed", "46% fully trust AI shopping recommendations; 89% double-check; 87% cite verified reviews as trust booster."],
["SurveyMonkey (Jan 2025) [7]", "US", "n=2,329", "±2.5 pp modelled", "43% less likely to buy from a firm using AI-generated marketing; 46% negative brand view."],
["Lazada/Kantar (29 Oct 2024; field Sep 2024) [8]", "6 SEA markets", "n=6,038 (≈1,000 each)", "Not disclosed", "90% trust AI product summaries; 88% decide with AI content; 51% prioritise seller/product reviews."],
["Ipsos AI Monitor (Jun 2025) [9]", "30 countries", "n=23,216", "Not disclosed", "79% expect AI use to be disclosed; humans preferred for content creation."],
["Trustpilot/FocalData (24 Nov 2026; field Apr 2026) [10]", "UK, DE, IT", "n=504 UK; n=1,001 DE+IT", "Not disclosed", "88% UK / 84% DE-IT trust AI summaries based on independent reviews vs 60% / 41% for social media."],
["Edelman flash poll (Oct 2025) [11]", "5 markets", "n=1,000–1,001 per country", "±3.1 pp (95%)", "Net AI rejection in US −32 pts; 40% of US 18–34 trust AI vs 88% in China."],
], [116, 58, 88, 72, 177])
p("Reading rule: a percentage without a disclosed error bar is a point estimate from that sample. Differences smaller than "
  "the published margin of error were not treated as findings in this report.")
pb()

# ---------------- Page 7: platform policies ----------------
h1("4. Platform-policy comparison (dated)")
p("Policies are compared as published or as dated by the source. \"Access date only\" means the page carries no visible "
  "publication date and was retrieved on 29 November 2026.")
table(["Ecosystem / platform", "Policy and date", "AI review / summary stance", "Disclosure and enforcement"],
[
["Amazon — global marketplace [16][17]", "Review-highlights announcement 16 Jun 2025; enforcement page undated (accessed 29 Nov 2026)", "AI highlights drawn only from verified-purchase review corpus; fake reviews prohibited.", "Proactive enforcement and customer-facing reporting channels are described; no enforcement volume is published in the retrieved sources."],
["eBay — global marketplace [31]", "API License Agreement update dated 5 Sep 2025 (secondary report, primary not retrieved)", "Restrictions applied to AI content in developer-facing terms; no separate AI-review policy located in retrieved sources.", "Developer compliance; treat as partial evidence only."],
["Etsy — North America / EU marketplace [21][22]", "Policy announcement and Seller Handbook 22 Oct 2026", "Bot-generated listings prohibited; AI-generated functional guides prohibited; seller-prompted AI items allowed with human input.", "AI use must be disclosed in the listing; at least one unaltered photo of the actual item; detection and removal signalled."],
["Shopee — Southeast Asia [18][19][20]", "AI Terms of Service: access date only; Live guidelines 27 Nov 2025; Video guidelines effective 6 Nov 2026", "AIGC includes product-review summaries; fake or fabricated reviews prohibited; AI live must be approved.", "Third-party AIGC must be labelled; visible AI identifiers/watermarks required; Video AIGC toggle with 12 penalty points and removal."],
["Lazada — Southeast Asia [8]", "Whitepaper 29 Oct 2024", "AI-powered Smart Reviews summarise reviews; no separate AI-review authoring policy located in retrieved sources.", "Coverage gap recorded; do not infer policy from survey sponsorship."],
["Taobao / Tmall (Alibaba) — China [25][24]", "Crackdown announced 27 Mar 2025; national labelling rules effective 1 Sep 2025", "AI imagery must not misrepresent actual items; ~100,000 exaggerated images blocked per report.", "Visual indicators on detail pages; metadata and explicit labels under national measures."],
["JD.com + 7 platforms — China [26]", "Voluntary pledge announced 4 Dec 2025", "Content labelling, automated plus human review, responsibility tracing for AI-generated content.", "Voluntary, association-brokered; enforcement detail not published."],
], [104, 118, 140, 149])
note("Comparison limit: the table records published policy text, not verified on-platform compliance. eBay is supported by a secondary report whose primary agreement was not retrieved.")
pb()

# ---------------- Page 8: regulators ----------------
h1("4.1 Regulator and standards baseline")
table(["Authority / instrument", "Date", "Requirement relevant to AI reviews", "Consequence"],
[
["FTC final rule, 16 CFR 465 [12][13]", "Announced 14 Aug 2024; effective 21 Oct 2024", "Prohibits fake or false reviews including AI-generated reviews that misrepresent a real reviewer; sentiment-conditioned incentives; insider reviews without disclosure; suppression.", "Civil penalties for knowing violations; no private right of action [14]."],
["EU AI Act Article 50 [15]", "Applies 2 Aug 2026; limited grace to 2 Dec 2026 for pre-existing systems' marking duty", "Providers mark generated text with machine-readable marks and disclose AI interaction; deployers label deepfakes and certain public-interest text.", "National market-surveillance enforcement; fines up to €15m or 3% of worldwide turnover."],
["China CAC labelling measures [24]", "Issued 14 Mar 2025; effective 1 Sep 2025", "Explicit and implicit labels on AI-generated content; propagation platforms verify metadata and add notices.", "Platform-level labelling and moderation duties; applies across content types."],
["Singapore TR 76 enhancement [23]", "26 Sep 2025", "Guidance on fake reviews, misleading interfaces and appropriate use of automated tools and AI.", "Industry-led standard; working group included Shopee, Lazada, CCS and consumer bodies."],
["EU DSA (context) [23][24]", "In force during period", "Dark-pattern ban and systemic-risk duties for very large platforms; fake reviews may be illegal content under national law.", "Overlaps with UCPD/AI Act/GDPR; fragmented enforcement."],
], [128, 108, 165, 110])
p("Practical reading: a marketplace operating across these jurisdictions faces four different clocks — 21 Oct 2024 (US), "
  "1 Sep 2025 (China), 2 Aug 2026 (EU Article 50), and national DSA/UCPD enforcement — plus platform rules that change "
  "independently. A single global disclosure string is therefore unlikely to remain compliant.")
note("Analyst estimate / directional, not confirmed: compliance complexity rises roughly with the number of distinct label schemas; treat this as a design warning, not a quantified cost.")
pb()

# ---------------- Page 9: ecosystems ----------------
h1("5. Ecosystem comparison")
table(["Ecosystem", "Trust context", "Policy posture", "Implication for 2024–2026"],
[
["Global marketplaces (Amazon, eBay)", "High reliance on reviews; 87% report difficulty distinguishing AI from genuine reviews [3].", "Amazon permits AI highlights grounded in verified purchases but prohibits fake reviews [16][17]; eBay developer terms restrict AI content [31].", "Provenance, not prose quality, becomes the differentiator; eBay-specific review policy remains a coverage gap."],
["North America (US / Canada)", "Split signal: 84% trust reviews [1], only 26% trust retail AI [5], 43% less likely to buy from AI-marketing firms [7].", "FTC rule enforceable since 21 Oct 2024 [13][14].", "Highest disclosure sensitivity; stage-aware label wording matters [27]."],
["Europe (UK, DE, IT, EU)", "49% UK concern about AI review authenticity [4]; 84% DE-IT trust independent-review AI summaries vs 41% social media [10].", "AI Act Art. 50 from 2 Aug 2026 [15]; DSA/UCPD overlay [23].", "Independent-review provenance is an asset; machine-readable marking becomes mandatory."],
["Southeast Asia (SG, MY, ID, PH, TH, VN)", "90% trust AI product summaries; 88% decide with AI content [8]; trust varies by country [11].", "Shopee labelling and penalties [18][19][20]; Singapore TR 76 [23].", "Highest acceptance, but localise labels; Indonesia and Vietnam differ from Singapore in AI adoption."],
["China platforms (Taobao, JD.com, others)", "Coverage of attitudes is thinner in public English-language surveys; platform action focused on misleading imagery.", "National labelling from 1 Sep 2025 [24]; Taobao indicators [25]; eight-platform pledge 4 Dec 2025 [26].", "Mandatory labelling drives uniform visible markers; evidence on conversion effect remains unpublished."],
], [104, 145, 128, 134])
p("Cross-ecosystem finding: the same feature can be trusted in one market and penalised in another. Localisation should cover "
  "label wording, not just language translation.")
pb()

# ---------------- Page 10: conversion ----------------
h1("6. Early impact on conversion")
h2("6.1 Observed experimental and behavioural findings")
table(["Study / design", "Sample and setting", "Observed result", "Interpretation limit"],
[
["Trip.com GAI review summaries, PACIS 2025 [29]", "Field experiment; 8,000 consumers per condition", "Purchase rate +8.7% vs control; objective, balanced, non-redundant summaries performed better.", "Travel category; summary of human reviews, not AI-authored review text."],
["Fang et al., 7 retail RCTs, arXiv 2510.12049 [28]", "Cross-border e-commerce platform; Sep 2023–Jun 2024", "Conversion +1% to +22% across GenAI workflows; pre-sale chatbot +21.7% vs no service; AI-generated description +1.27%.", "Workflow-level effects; not attributable to AI reviews alone."],
["Choi, Ghose, Lee & Oh, FTC conference presentation [27]", "Randomised field experiment, Asian automotive e-commerce platform; Nov 2024–Aug 2025", "AI label increased consideration but reduced purchase with positive+negative framing; positive-only framing reversed the sign.", "Working paper / slides; effect size depends on framing and funnel stage."],
["Adobe Digital Insights, holiday 2025 [30]", "1T+ US retail visits; companion survey n>1,000", "AI-referral visitors converted 31% better than other sources; RPV +254% YoY.", "Observational channel comparison, not a randomised review-feature test."],
], [118, 116, 152, 125])
h2("6.2 Analyst estimate / directional, not confirmed")
note("If a grounded AI-summary feature produces a 1%–9% relative purchase-rate lift in its exposed sessions [28][29], and "
     "exposure covers 50% of sessions, the blended site-wide relative conversion change is 0.5 × (1%–9%) = 0.5%–4.5%. "
     "This is an analyst estimate / directional, not confirmed: no revenue or profit figure is implied, and the disclosure "
     "penalty observed in [27] could offset part or all of the gain.")
pb()

# ---------------- Page 11: returns ----------------
h1("7. Early impact on returns")
h2("7.1 Observed findings")
table(["Evidence", "Sample / period", "Return-related result", "What it supports"],
[
["Fang et al. field experiments [28]", "7 RCTs; Sep 2023–Jun 2024; return outcomes available in 5 workflows", "No general deterioration in return rates or ratings; AI-generated product descriptions reduced return rate 3.86%; marketing-push workflow −11.4%; pre-sale chatbot change not reported as significant.", "Better information can reduce expectation mismatch; effects are workflow-specific."],
["Adobe holiday-2025 consumer survey [30]", "n>1,000 US respondents; >1T retail visits", "68% of AI-using shoppers say they are less likely to return after AI help; online returns −1.2% YoY.", "Self-reported intent plus an aggregate trend; not causal for AI reviews."],
["Amazon review-highlights design [16][19]", "Policy/design sources; no published return-rate readout", "Highlights are sourced from verified-purchase reviews; Shopee requires accurate representation and prohibits fabricated reviews.", "Governance intended to limit mismatch; no measured return effect disclosed."],
], [118, 128, 152, 113])
h2("7.2 Mechanism and estimate")
p("Two mechanisms pull in opposite directions: (a) clearer, grounded summaries reduce wrong-expectation purchases and thus "
  "returns; (b) hallucinated or overly positive summaries raise expectation gaps. The cited sources support (a) directionally "
  "and flag (b) as a governance risk, but no source quantifies (b) for review summaries.")
note("Analyst estimate / directional, not confirmed: near-term return-rate movement from AI review summaries is plausibly "
     "within ±1–3% relative, positive or negative depending on summary fidelity. This is a bounded scenario, not a measured "
     "effect; it must not be reported as a confirmed finding.")
pb()

# ---------------- Page 12: forward risk ----------------
h1("8. Forward-risk assessment (2026–2028)")
table(["Risk", "Why it is live", "Likelihood / impact", "Mitigation"],
[
["R1 Disclosure paradox [27]", "AI labels can raise consideration yet lower purchase; sign flips with framing.", "High / medium", "Stage-aware wording; test label phrasing at consideration and checkout separately."],
["R2 Hallucinated or misaligned summaries [16][19]", "Generated highlights are audited after the fact; inaccuracies can misrepresent products.", "Medium / high", "Ground only in verified-purchase corpus; log source reviews; human review for high-return categories."],
["R3 Regulatory clock divergence [13][15][24][23]", "Four different effective dates and label schemas across US, EU, China and SEA.", "High / medium", "Maintain a dated jurisdiction matrix; avoid one global label string."],
["R4 Synthetic-review arms race [10][17]", "7.8m fake reviews removed in 2025, 11% of submissions; detection and generation both scale.", "High / high", "Layer detection, verified-purchase signals and user appeals; publish moderation counts."],
["R5 Cross-market trust asymmetry [5][8][11]", "SEA and US attitudes differ by tens of points; pooled estimates mislead.", "Medium / medium", "Localise disclosure and measure by market; do not pool without testing."],
["R6 Agentic-commerce amplification [10][15]", "AI agents consume review summaries; 88% UK users trust independent-review AI summaries.", "High / medium", "Machine-readable provenance; ensure summaries remain traceable to source reviews."],
["R7 Evidence gap on AI-authored reviews and returns", "No published causal readout isolating this exposure was located.", "Not estimable / high", "Run disclosed A/B tests with returns as a pre-registered guardrail; publish n, MOE and effect intervals."],
], [100, 148, 82, 181])
note("Risk ratings are analyst judgements informed by the cited evidence; they are not probabilities supplied by the sources.")
pb()

# ---------------- Page 13: recommendations ----------------
h1("9. Decision guidance and monitoring")
h2("9.1 Recommended controls")
bullet("Separate AI-authored reviews from AI-generated summaries in both policy and interface; the FTC rule treats misrepresented authorship as a fake review [13].")
bullet("Attach provenance: link the summary to the underlying verified-purchase reviews and state who curated it [16]. Hybrid \"AI-generated, human-curated\" wording merits testing [27].")
bullet("Stage-aware disclosure: evaluate label wording separately at consideration and purchase; do not assume one label works at both [27].")
bullet("Pre-register guardrails: conversion, return rate, rating, complaint rate and summary-correction rate; publish sample sizes and intervals [28].")
bullet("Maintain a dated policy register across FTC, EU AI Act, China CAC and SEA platform rules; review quarterly [13][15][24][18][20].")
h2("9.2 Minimum monitoring table")
table(["Metric", "Why", "Cadence", "Source of truth"],
[
["Consideration rate", "Detects early-stage disclosure effects [27]", "Per experiment", "Platform logs"],
["Purchase conversion", "Primary commercial outcome [28][29]", "Per experiment", "Randomised logs"],
["Return rate / rating", "Guardrail against expectation mismatch [28]", "30/60/90 days", "Order and returns data"],
["Summary correction rate", "Proxy for hallucination exposure [19]", "Weekly", "Moderation queue"],
["Trust perception", "Tracks acceptance by market [1][5][8]", "Quarterly", "Survey with n and MOE reported"],
], [112, 168, 96, 135])
p("Stop rule: pause any summary format whose return rate or correction rate worsens beyond the pre-registered guardrail, "
  "even if conversion rises.")
note("The stop rule is an analyst recommendation, not a requirement stated by any cited source.")
pb()

# ---------------- Page 14-15: appendix ----------------
h1("Appendix A — Source and methodology appendix")
p("All URLs below were retrieved and read on 29 November 2026. Dates are publication, effective or fieldwork dates as stated "
  "by the source; \"access date only\" marks a page without a visible publication date. Numbers in brackets are citation IDs.")
for start, end in ((1, 16), (17, 31)):
    if start == 17:
        pb()
        h1("Appendix A (continued) — sources 17–31")
    rows = []
    for sid in range(start, end + 1):
        name, date, typ, use = SOURCES[sid]
        u = URLS.get(sid, "(URL in ledger)")
        rows.append([f"[{sid}] {name} | {date} | {typ}", use + "\n" + u])
    table(["Source / date / type", "Use in this report and URL"], rows, [188, 323])

h1("Appendix B — Figure provenance and confidence")
table(["Claim class", "Confidence", "Disclosure rule applied"],
[
["Policy dates and rule scope", "High", "Primary regulator or platform page preferred; dated legal analysis where primary unavailable."],
["Survey attitudes", "Medium", "n and MOE printed beside every figure; not disclosed where absent; no imputation."],
["Conversion readouts", "Medium", "Reported as observed in the named study, with design and sample where disclosed."],
["Return readouts", "Low–medium", "Workflow-specific results only; self-report separated from behaviour."],
["Analyst estimates", "Low by definition", "Labelled \"analyst estimate / directional, not confirmed\" with arithmetic shown."],
], [128, 90, 293])
p("No speculative figure in this report is presented as confirmed. No work, data or submission was performed on Bountix; "
  "no credentials, accounts, funds or social channels were used. Deliverables were generated locally and remain unhosted.")
p("End of report — BOUNTY_ID " + BID)

# ---------------- PDF rendering ----------------
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9, leading=12.4, spaceAfter=6, textColor=colors.HexColor("#1a2330"))
H1S = ParagraphStyle("h1s", fontName="Helvetica-Bold", fontSize=15.5, leading=19, spaceAfter=9, textColor=colors.HexColor("#12304f"))
H2S = ParagraphStyle("h2s", fontName="Helvetica-Bold", fontSize=11, leading=14, spaceBefore=7, spaceAfter=5, textColor=colors.HexColor("#1f4e79"))
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=12, bulletIndent=2, spaceAfter=4)
NOT = ParagraphStyle("not", parent=BODY, fontSize=8.4, leading=11.2, leftIndent=8, rightIndent=8,
                     backColor=colors.HexColor("#eef4fa"), borderColor=colors.HexColor("#b9cde0"),
                     borderWidth=0.6, borderPadding=6, spaceBefore=4, spaceAfter=8)
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.2, leading=8.7)
HEAD = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=7.4, leading=9, textColor=colors.white)
COVT = ParagraphStyle("covt", fontName="Helvetica-Bold", fontSize=20, leading=26, textColor=colors.HexColor("#12304f"))
COVS = ParagraphStyle("covs", fontName="Helvetica-Bold", fontSize=12, leading=17, textColor=colors.HexColor("#2c5f8d"))

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def build_pdf():
    doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=42, rightMargin=42, topMargin=46, bottomMargin=42,
                          title=TITLE, author="Bountix research deliverable")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    def deco(canvas, d):
        canvas.saveState()
        if d.page > 1:
            canvas.setFont("Helvetica", 7)
            canvas.setFillColor(colors.HexColor("#6b7c8d"))
            canvas.drawString(42, A4[1]-28, "Consumer trust in AI-generated product reviews | " + BID)
            canvas.setStrokeColor(colors.HexColor("#c7d6e5"))
            canvas.line(42, A4[1]-32, A4[0]-42, A4[1]-32)
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(colors.HexColor("#6b7c8d"))
        canvas.drawRightString(A4[0]-42, 24, f"Page {d.page}")
        canvas.drawString(42, 24, "Analyst synthesis — public sources only")
        canvas.restoreState()
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=deco)])
    st = []
    for kind, payload in C:
        if kind == "cover":
            st.append(Spacer(1, 46*mm))
            st.append(Paragraph(esc(payload), COVT))
            st.append(Spacer(1, 8*mm))
            st.append(Paragraph("BOUNTY_ID: " + BID, COVS))
            st.append(Spacer(1, 60*mm))
            st.append(Paragraph("Evidence synthesis | 2024–2026 | Prepared 29 November 2026", BODY))
            continue
        if kind == "pb":
            st.append(PageBreak())
        elif kind == "h1":
            st.append(Paragraph(esc(payload), H1S))
        elif kind == "h2":
            st.append(Paragraph(esc(payload), H2S))
        elif kind == "p":
            st.append(Paragraph(esc(payload), BODY))
        elif kind == "bullet":
            st.append(Paragraph("• " + esc(payload), BUL))
        elif kind == "note":
            st.append(Paragraph(esc(payload), NOT))
        elif kind == "table":
            head, rows, widths = payload
            data = [[Paragraph(esc(x), HEAD) for x in head]]
            for r in rows:
                data.append([Paragraph(esc(str(x)), CELL) for x in r])
            if widths:
                widths = [w * (511 / sum(widths)) for w in widths]
            else:
                widths = [511 / len(head)] * len(head)
            t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e79")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b8c9d9")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f8fb")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]))
            st.append(t)
            st.append(Spacer(1, 5))
    doc.build(st)

# ---------------- DOCX rendering ----------------
def build_docx():
    d = Document()
    sec = d.sections[0]
    sec.left_margin = DInches(0.8); sec.right_margin = DInches(0.8)
    normal = d.styles["Normal"]
    normal.font.name = "Calibri"; normal.font.size = DPt(9.5)
    for kind, payload in C:
        if kind == "cover":
            d.add_heading(payload, 0)
            continue
        if kind == "pb":
            d.add_page_break()
        elif kind == "h1":
            d.add_heading(payload, 1)
        elif kind == "h2":
            d.add_heading(payload, 2)
        elif kind == "p":
            d.add_paragraph(payload)
        elif kind == "bullet":
            d.add_paragraph(payload, style="List Bullet")
        elif kind == "note":
            pa = d.add_paragraph(payload)
            pa.paragraph_format.left_indent = DInches(0.25)
            for run in pa.runs:
                run.italic = True; run.font.size = DPt(9)
        elif kind == "table":
            head, rows, _ = payload
            t = d.add_table(rows=1, cols=len(head)); t.style = "Light Grid Accent 1"
            for i, x in enumerate(head):
                cell = t.rows[0].cells[i]; cell.text = str(x)
                for pa in cell.paragraphs:
                    for r in pa.runs: r.font.bold = True; r.font.size = DPt(8)
            for row in rows:
                cells = t.add_row().cells
                for i, x in enumerate(row):
                    cells[i].text = str(x).replace("\n", " ")
                    for pa in cells[i].paragraphs:
                        for r in pa.runs: r.font.size = DPt(7.5)
    d.save(DOCX)

# ---------------- 1-page infographic ----------------
def build_infographic():
    W, H = landscape(A4)
    c = Canvas(INFO, pagesize=(W, H))
    c.setTitle("Trust in AI-generated product reviews — 1-page summary | " + BID)
    c.setFillColor(colors.HexColor("#12304f")); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(30, H-42, "TRUST IN AI-GENERATED PRODUCT REVIEWS, 2024–2026")
    c.setFont("Helvetica", 9)
    c.drawString(30, H-58, "Bountix research deliverable | BOUNTY_ID: " + BID + " | Public sources, accessed 29 Nov 2026")

    cards = [
        (30, H-88, (W-60)/2-8, 175, "TRUST SPLIT", [
            "84% US trust online reviews (n=1,072, ±3%) [1]",
            "88% US review readers oppose AI reviews (n=2,352; MoE n/d) [2]",
            "SEA: 90% trust AI product summaries (n=6,038; MoE n/d) [8]",
            "US: 26% trust AI in retail (n=1,287, ±3 pp) [5]",
            "87% cannot tell genuine from AI reviews (n=2,000; MoE n/d) [3]",
        ]),
        (30+(W-60)/2+8, H-88, (W-60)/2-8, 175, "POLICY CLOCK", [
            "21 Oct 2024 — FTC fake-review rule effective [13]",
            "1 Sep 2025 — China AI-content labelling effective [24]",
            "26 Sep 2025 — Singapore TR 76 enhanced [23]",
            "27 Nov 2025 / 6 Nov 2026 — Shopee AI Live / Video rules [19][20]",
            "2 Aug 2026 — EU AI Act Art. 50 applies [15]",
            "22 Oct 2026 — Etsy AI listing standards [21]",
        ]),
        (30, H-88-185, (W-60)/2-8, 165, "CONVERSION & RETURNS", [
            "Trip.com: +8.7% purchase rate, 8,000/arm [29]",
            "7 retail RCTs: +1%–22% conversion by workflow [28]",
            "AI label: consideration up, purchase down (mixed framing) [27]",
            "Returns: no general deterioration in RCTs [28]",
            "68% self-report lower return likelihood after AI [30]",
            "ESTIMATE (directional, NOT CONFIRMED): blended conversion 0.5%–4.5% relative; returns ±1%–3% relative.",
        ]),
        (30+(W-60)/2+8, H-88-185, (W-60)/2-8, 165, "FORWARD RISKS 2026–2028", [
            "Disclosure paradox: label wording changes purchase intent [27]",
            "Hallucinated summaries create expectation gaps [16][19]",
            "Four regulatory clocks and label schemas [13][15][23][24]",
            "7.8m fake reviews removed in 2025 (11%) [10]",
            "SEA–US trust gap: localise, do not pool [5][8]",
            "Agentic commerce consumes summaries at scale [10][15]",
        ]),
    ]
    for x, y, w, h, title, lines in cards:
        c.setFillColor(colors.HexColor("#1d3f60")); c.roundRect(x, y-h, w, h, 7, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 10.5)
        c.drawString(x+12, y-20, title)
        c.setFont("Helvetica", 8.1)
        yy = y-36
        for line in lines:
            if yy < y-h+18: break
            c.drawString(x+12, yy, "• " + line[:92])
            yy -= 13.5
    c.setFillColor(colors.HexColor("#c9dcea"))
    c.setFont("Helvetica", 7.6)
    c.drawString(30, 30, "n/d = not disclosed. Survey figures carry published sample size and margin of error; absence is stated, never imputed. All impact estimates are analyst estimate / directional, not confirmed. Full sources and methodology: Appendix A–B of the report.")
    c.showPage(); c.save()

# ---------------- Verification ----------------
def verify():
    r = PdfReader(PDF)
    pages = len(r.pages)
    assert 12 <= pages <= 16, f"main PDF page count {pages}"
    info = PdfReader(INFO)
    assert len(info.pages) == 1, f"infographic page count {len(info.pages)}"
    text = "\n".join((pg.extract_text() or "") for pg in r.pages).lower()
    keys = ["trust-perception framework", "platform-policy comparison", "conversion", "returns",
            "forward-risk", "methodology", "analyst estimate / directional, not confirmed"]
    missing = [k for k in keys if k not in text]
    assert not missing, f"missing sections: {missing}"
    assert BID.lower() in text, "bounty id missing"
    assert TITLE.split(" and ")[0].lower() in text, "title missing"
    d = Document(DOCX)
    assert len(d.paragraphs) > 40 and len(d.tables) >= 10, "docx structure incomplete"
    assert any(BID in p.text for p in d.paragraphs), "docx bounty id missing"
    surveys = 11
    result = {"main_pdf_pages": pages, "infographic_pages": len(info.pages),
              "surveys_cited_with_disclosure": surveys, "verified": True,
              "sections_checked": keys, "docx_paragraphs": len(d.paragraphs), "docx_tables": len(d.tables)}
    with open(f"{OUT}/verification_{BID}.json", "w") as f:
        json.dump(result, f, indent=2)
    print("VERIFICATION:", json.dumps(result))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_pdf(); build_docx(); build_infographic(); verify()
