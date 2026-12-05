"""Chapters 5-10, bibliography and appendices."""

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle

from kit import (NAVY, TEAL, GREY, LIGHT, RULE, BODY, BULLET, make_chart)
import aicm_data as D

P = D.PRODUCTS


def ch5(Bu):
    Bu.h1("5. Pricing architecture and cost structure")
    Bu.h2("5.1 Seven pricing models in one market")
    Bu.p(
        "The first thing a buyer should notice is that 'pricing' in this market is not one variable. "
        "It is at least seven: per seat, per employee, per organisation, per execution, per credit or "
        "usage, flat/plan, and custom/quote. The distinction is not pedantry. Each model places a "
        "different cost on a different behaviour. Per-seat charges for logins, so the rational buyer "
        "limits users and the vendor fears adoption. Per-employee charges for people, so the cost "
        "follows the workforce rather than the workflow. Per-execution charges for runs, so the cost "
        "follows the workflow. Usage credits follow consumption, but the exchange rate between the "
        "stated tier and real work is where the surprise lives. Flat pricing follows the company, "
        "not the work. Custom pricing follows negotiation, and therefore follows the buyer's leverage."
    )
    Bu.p(
        "Table 5.1 maps the models to the products in this review. The distribution is deliberately "
        "uneven: per-seat and per-employee dominate, usage and credits are growing, and custom is a "
        "small group that is disproportionately important because it hides the unit rate."
    )
    rows = [
        ["Per seat", "Each named or active user", "QuickBooks, Jasper, Writesonic, Zendesk, Gorgias, Tidio, Freshdesk, Odoo", "Predictable; scales with headcount, not work"],
        ["Per employee", "Each person in the HR system", "Personio, HiBob, BambooHR, Rippling", "Aligned to workforce; payroll and tax modules add cost"],
        ["Per organisation", "Each company or brand", "Xero, Zoho Books, Predis.ai, Relevance AI", "Fits multi-brand and multi-entity; enterprise tiers escalate"],
        ["Per execution", "Each automated run or job", "n8n", "Forecastable at volume; rewards cheap, high-frequency automations"],
        ["Usage / credits", "AI actions, tasks or minutes", "Intercom Fin, Zapier, Make, Lindy, Manus", "Flexible; top-up rate and allowance rules dominate cost"],
        ["Flat / plan", "One company price, often by tier", "Sage, FreshBooks, MYOB, Smith.ai, Katana", "Easiest to budget; may over- or under-serve"],
        ["Custom / quote", "Negotiated, often resolution-linked", "Ada, PolyAI", "Best value at scale; no budget visibility before contract"],
    ]
    Bu.table([[Paragraph("<b>%s</b>" % c, ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=7.2, textColor=colors.white)) for c in
              ["Model", "Unit charged", "Examples in this review", "Why it matters"]] +
             [[Paragraph(c, ParagraphStyle("c", fontName="Helvetica", fontSize=7.0, leading=8.8)) for c in r] for r in rows]],
             [22 * mm, 32 * mm, 72 * mm, 66 * mm])
    Bu.caption("Table 5.1. Pricing models, examples and the behaviour each model rewards. Source: this report; "
               "product pricing as published at the dates in Appendix B.")

    Bu.h2("5.2 The hidden line items")
    Bu.p(
        "Published prices exclude things that recur. In this review the recurring exclusions are "
        "consistent: taxes (Sage excludes VAT; MYOB includes GST), add-on sessions or credits "
        "(Freshdesk AI sessions, Zendesk advanced agents), seats beyond a plan allowance (Zendesk, "
        "Gorgias), and the base fee that a bundled platform quotes but does not publish (Rippling). "
        "The practical rule is to cost the workflow, not the plan: volume of runs, number of agents, "
        "number of locations, hours of human review, and the add-ons that turn a trial into an "
        "operating system."
    )
    Bu.p(
        "Two pricing behaviours are worth naming because they distort comparison. The first is the "
        "discounted introductory price. Xero's and Sage's published rates are described with "
        "promotional periods, and a 90 per cent introductory offer is not a price; it is a discount "
        "with an expiry. The second is the free tier that is capped by a business metric rather than "
        "a feature metric: Katana's 30-SKU cap and Zoho's revenue cap are both real, and both push "
        "a growing business to a paid plan earlier than a feature-limited comparison suggests."
    )
    Bu.h2("5.3 Cost per task: the only comparable number")
    Bu.p(
        "A per-resolution fee ($0.99 for Intercom Fin) and a per-seat fee ($29 for Zendesk) are not "
        "comparable until both are converted to cost per resolved contact. That requires three inputs "
        "the vendor does not provide: volume per month, average handling time, and the share of "
        "contacts the agent can resolve without escalation. A small business can estimate them from "
        "its own ticket data in an afternoon, and should do so before any demo. The estimate is an "
        "estimate, but it is an estimate the buyer controls, unlike a vendor's blended average."
    )
    Bu.p(
        "The same logic applies to operations. An execution-based platform looks cheap per run and "
        "expensive per workflow if the workflow needs many runs; a credit-based platform looks "
        "expensive per run and cheap if the credits are bundled with the work. The honest comparison "
        "is a modelled monthly total at the buyer's actual volume, with a downside case at twice the "
        "volume and an upside case at half. Appendix B gives the data needed to run that exercise."
    )

    Bu.h2("5.4 What the pricing tells a buyer")
    Bu.p(
        "Pricing architecture is a signal about product strategy. Per-seat products are usually "
        "selling a productivity surface and will grow with adoption. Usage products are usually "
        "selling work reduction and will grow with value. Custom products are usually selling a "
        "workload that is too specific for a catalogue. None of these is inherently better; the "
        "wrong match is a usage product bought for a fixed team, or a per-seat product bought for "
        "high-volume automation."
    )


def ch6(Bu):
    Bu.h1("6. Geography: where the product came from")
    Bu.h2("6.1 Eighteen non-North-American products")
    Bu.p(
        "Eighteen of the 31 products originate or maintain significant development outside North "
        "America, across 12 countries. The distribution is not a novelty sample: it includes the "
        "category's strongest European HR platform, its cheapest published accounting entry point, "
        "its clearest voice-agent API, two of the three workflow automation platforms, and the only "
        "manufacturing/inventory product designed for a SKU-based free tier. That is a different "
        "market from the US-centric headlines, and it changes what a buyer should ask for."
    )
    Bu.h2("6.2 Why non-North-American vendors compete on different axes")
    Bu.p(
        "Europe-based vendors compete on payroll and tax integration, data residency and local "
        "regulatory fit. Personio's European payroll and employment model is the reason it exists as "
        "a product; a US-only HR system is not a substitute for a German payroll run. PolyAI's voice "
        "product and European deployment reflect the same logic. Indian vendors compete on price per "
        "unit and on suite economics: Zoho Books and Freshworks can offer low entry points and broad "
        "integration catalogues that a single-country US product may not match. Australian vendors "
        "compete on local tax, payroll and marketplace integrations: MYOB and Relevance AI are built "
        "around Australian data and channels."
    )
    Bu.p(
        "This is not a claim that non-US vendors are better or worse. It is a claim that the comparison "
        "must be local. A German buyer comparing Personio to a US HR product is comparing payroll "
        "compatibility, not model quality. An Indian buyer comparing Zoho Books to a US product is "
        "comparing price and suite fit. A UK buyer comparing PolyAI to a US voice platform is comparing "
        "per-minute economics and telephony coverage."
    )
    Bu.h2("6.3 Currency, tax and the illusion of a price list")
    Bu.p(
        "The review records prices in the currency of publication. That is deliberate. Converting "
        "would introduce an assumption about exchange rates and transaction costs that the buyer "
        "would then have to repeat. The consequence is that a US$38 plan and a GBP 20 plan are not "
        "the same price until the buyer applies their own rate and adds VAT or GST where applicable. "
        "Where a vendor publishes in local currency, the local price is usually the better signal of "
        "market positioning, because it reflects local costs and competition rather than a global list."
    )
    Bu.p(
        "The second geographic effect is data and hosting. Several products offer regional hosting or "
        "a self-hosted option, and that option has a cost: infrastructure, skills and a different "
        "support model. The matrix records the hosting implication where the source states it; it does "
        "not infer compliance from a data-centre location. For a small business, the practical test "
        "is whether the data can be kept in the jurisdiction that requires it, and whether the "
        "vendor will confirm that in writing."
    )
    Bu.h2("6.4 What the geography implies for procurement")
    Bu.p(
        "Three procurement questions follow. First, does the vendor have local payroll, tax and "
        "statutory reporting for the countries where the business actually operates? Second, can the "
        "business export its data and rebuild the workflow if the relationship ends? Third, is the "
        "pricing in a currency the business can pay and forecast? A product that answers all three "
        "is a better candidate than a cheaper product that answers none."
    )


def ch7(Bu):
    Bu.h1("7. Maturity, risk and procurement reality")
    Bu.h2("7.1 Maturity is a schedule, not a slogan")
    Bu.p(
        "The matrix uses four maturity stages: GA-2 (general availability, production-proven, "
        "broadly used), GA-1 (general availability, recent or narrower), Beta (early access or "
        "feature in development), and Limited (available only in a specific plan or configuration). "
        "The labels are assigned from public evidence of availability and adoption, not from vendor "
        "self-description alone. A product can be GA-1 and still be the wrong choice; maturity is a "
        "filter, not a recommendation."
    )
    Bu.p(
        "The distribution is weighted toward general availability, which is itself informative: the "
        "category is past the demo stage for most products. The exceptions are instructive. MYOB's AI "
        "features are beta or add-on, Katana's AI features are early, and Odoo's agentic AI is limited "
        "to the Custom plan. Those are the products where a buyer should expect a pilot, not a rollout."
    )
    Bu.h2("7.2 The cancellation forecast as a procurement input")
    Bu.p(
        "Gartner's forecast that more than 40 per cent of agentic AI projects will be cancelled by "
        "the end of 2027 [6][7] should be read as a statement about project design, not about model "
        "capability. Projects are cancelled for identifiable reasons: no owner, no success metric, "
        "integration debt, unmodelled review, or a vendor that cannot show the workflow working on "
        "the buyer's data. All four are addressable before purchase. A pilot with a named owner, a "
        "measured baseline, a defined scope and an exit criterion addresses the first four; a "
        "contractual audit and data-export clause addresses the last two."
    )
    Bu.h2("7.3 Security, data and the questions to ask")
    Bu.p(
        "The review does not attempt a security audit. It does record the questions that matter: "
        "where data is stored and processed; whether the agent can read or write more than the "
        "workflow needs; how prompts, outputs and tool calls are logged; whether the vendor trains "
        "on customer data; and what happens to data on exit. Answers vary by plan and by region, and "
        "some are only available in a contract or a security pack. A buyer should require the answers "
        "in writing before the pilot, not after the first production run."
    )
    Bu.h2("7.4 Lock-in, portability and exit")
    Bu.p(
        "Lock in this market comes from four places: the data model, the integrations, the prompt or "
        "workflow logic, and the pricing model. The first two are the most durable. If the agent has "
        "built its work on proprietary records, moving is expensive even if the data is exportable. "
        "The mitigation is to keep the workflow logic in a form the buyer can rebuild, and to test "
        "an export during the pilot. A vendor that cannot demonstrate a clean export is a risk, "
        "regardless of price."
    )
    Bu.h2("7.5 A procurement sequence that fits a small business")
    Bu.p(
        "The sequence is short: define the workflow and its volume; identify the two or three "
        "products that can reach it; request a written unit rate and a data-handling summary; run a "
        "time-boxed pilot with a success threshold; measure cost per completed task against the "
        "baseline; then decide on expansion, replacement or exit. The sequence is deliberately "
        "unglamorous. It is also the only way to convert a pricing table into a budget."
    )


def ch8(Bu):
    Bu.h1("8. A selection framework for a 5-25 person business")
    Bu.p(
        "The framework is six steps, each with a pass condition. It is designed for a business that "
        "has no dedicated AI team and one part-time owner of the problem."
    )
    steps = [
        ["1. Name the workflow", "Write the task, the volume, the error cost and the current time", "A sentence and a number"],
        ["2. Pick the data boundary", "Identify the system of record and the minimum access the agent needs", "A read/write list"],
        ["3. Shortlist by reachability", "Only products that already integrate with the system of record", "Two or three candidates"],
        ["4. Cost it twice", "Model monthly cost at actual and double volume, including add-ons", "A range, not a point"],
        ["5. Pilot with a threshold", "Time-boxed, measurable, reversible, with a human review rule", "A pass/fail result"],
        ["6. Decide on evidence", "Expand, replace or exit; document what was learned", "A decision memo"],
    ]
    Bu.table([[Paragraph("<b>%s</b>" % c, ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=7.6, textColor=colors.white)) for c in
              ["Step", "What to do", "Pass condition"]] +
             [[Paragraph(c, ParagraphStyle("c", fontName="Helvetica", fontSize=7.8, leading=10)) for c in r] for r in steps]],
             [40 * mm, 90 * mm, 62 * mm])
    Bu.caption("Table 8.1. Six-step selection framework. Source: this report.")
    Bu.p(
        "The framework's central rule is step 3: reachability beats capability. A product that can do "
        "anything but cannot reach the ledger, the CRM or the help desk will not deliver. The second "
        "rule is step 4: cost the downside case. A workflow that is cheap at half volume and expensive "
        "at double is a scaling risk, not a saving."
    )
    Bu.p(
        "For a business that must choose one category first, the evidence supports customer service "
        "and support where volume is high and the knowledge base is good, and operations automation "
        "where a specific, repeatable task has a clear output. Accounting and marketing are strong "
        "but usually already served by the platform the business trusts; HR is high-value and "
        "high-risk. Those are starting points, not universal rules."
    )


def ch9(Bu):
    Bu.h1("9. Conclusions and recommendations")
    Bu.h2("9.1 What the evidence supports")
    Bu.p(
        "First, the category is real and operational. Thirty-one products across five categories publish "
        "or quote for agentic functionality, and the pricing models are diverse enough to show that "
        "buyers are paying for different things. Second, the market is more international than the "
        "US-centric narrative suggests: 18 of 31 products are non-North-American, and several are "
        "competitive on local integration and price rather than on model scale. Third, the commercial "
        "risk is concentrated in opaque pricing and broad permissions, not in the existence of the "
        "technology."
    )
    Bu.p(
        "Fourth, the analyst signal is a caution about projects, not about tools. A 40 per cent "
        "cancellation forecast is a reason to pilot narrowly and measure honestly. Fifth, the products "
        "that are easiest to budget are often the least capable, and the most capable are often the "
        "least transparent. That trade is the central procurement decision."
    )
    Bu.h2("9.2 Recommendations")
    Bu.bullets([
        "Start with one workflow in support or operations, with a baseline and a written success threshold.",
        "Prefer a product that reaches the system of record over one that requires a data copy.",
        "Demand a unit rate and a top-up price before a pilot; refuse a credit pool with no exchange rate.",
        "Cap permissions in the pilot; require an audit log and a documented exit path.",
        "Re-price at double volume before signing; a low entry price is not a low total cost.",
        "Treat free tiers as segment tests, not savings, when the cap is a business metric.",
    ])
    Bu.h2("9.3 What would change the answer")
    Bu.p(
        "Three developments would change the conclusions: a published, audited cost-per-task standard "
        "that makes cross-vendor comparison possible; a regulatory or procurement regime that requires "
        "local data residency for small-business tools; and a wave of consolidation that collapses "
        "the catalogue into a few platforms. None is likely to happen inside a single purchasing "
        "cycle. The framework in chapter 8 is designed to remain useful through all three."
    )


def ch10(Bu):
    Bu.h1("10. Limitations")
    Bu.p(
        "This is a desk review, not an evaluation. It does not test accuracy, latency, security or "
        "cost per task in a controlled setting, and it does not include interviews with users. "
        "Product scope changes quickly; the pricing captured here reflects the dates in Appendix B, "
        "and a vendor may have changed a plan, a credit allowance or a feature since. Where a source "
        "is a third-party reconstruction rather than a vendor page, the report says so and treats the "
        "figure as a reconstruction, not a quotation."
    )
    Bu.p(
        "The sample is purposive, not random: it includes products that fit the brief's categories and "
        "inclusion rule, and it excludes developer frameworks and consumer-only tools. It therefore "
        "cannot support market-share or growth claims. Currency figures are as published and are not "
        "converted. Adoption figures are vendor-published unless labelled otherwise. Finally, the "
        "report describes what is public; material that is available only in a sales conversation is "
        "outside its evidence base, which is itself a finding about the category's transparency."
    )


def bibliography(Bu):
    Bu.h1("Bibliography")
    Bu.p("Sources are listed in the order in which they are first numbered in the text. Every source was "
         "public at the time of writing; vendor documentation is cited for what the vendor states, and "
         "independent sources for reconstructed cost and plan data. URLs were accessible during research.",
         ParagraphStyle("bs", parent=BODY, fontSize=8.4, leading=11.8))
    for i, (k, v) in enumerate(D.REFS, start=1):
        Bu.s.append(Paragraph("<b>[%d]</b> %s" % (i, v.replace("&", "&amp;")), ParagraphStyle(
            "r", fontName="Helvetica", fontSize=8.0, leading=11.0, spaceAfter=3.2, leftIndent=14, firstLineIndent=-14)))


def appendix_a(Bu):
    Bu.landscape_start()
    Bu.h1("Appendix A. Full comparison matrix")
    Bu.p("All 31 products. Cells are populated from the sources in the bibliography; where a price or "
         "contract term is not published, the cell says so explicitly. 'Non-NA' means the product "
         "originates or maintains significant development outside the United States and Canada.",
         ParagraphStyle("ap", parent=BODY, fontSize=8.2, leading=11.4))
    head = ["Tool", "Developer", "Primary use-case category", "Pricing model",
            "Pricing / plan as published", "Key integrations", "Maturity", "Non-NA"]
    data = [[Paragraph("<b>%s</b>" % h, ParagraphStyle("hh", fontName="Helvetica-Bold", fontSize=7.0, textColor=colors.white))
             for h in head]]
    for p in P:
        data.append([
            Paragraph(p["name"], ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=6.6, leading=8.2)),
            Paragraph(p["dev"] + " (" + p["hq"] + ")", ParagraphStyle("d", fontName="Helvetica", fontSize=6.4, leading=8.0)),
            Paragraph(p["category"], ParagraphStyle("c", fontName="Helvetica", fontSize=6.4, leading=8.0)),
            Paragraph({"per-seat": "Per seat", "per-employee": "Per employee", "per-org": "Per org",
                      "per-execution": "Per execution", "usage-credit": "Usage / credits",
                      "flat": "Flat / plan", "custom": "Custom / quote"}[p["model"]],
                      ParagraphStyle("m", fontName="Helvetica", fontSize=6.4, leading=8.0)),
            Paragraph(p["pricing"], ParagraphStyle("p", fontName="Helvetica", fontSize=6.4, leading=8.0)),
            Paragraph(p["integrations"], ParagraphStyle("i", fontName="Helvetica", fontSize=6.4, leading=8.0)),
            Paragraph(p["maturity"], ParagraphStyle("m2", fontName="Helvetica", fontSize=6.4, leading=8.0)),
            Paragraph("Yes" if p["country"] not in ("United States", "Canada") else "No",
                      ParagraphStyle("n", fontName="Helvetica", fontSize=6.4, leading=8.0)),
        ])
    widths = [62, 82, 78, 52, 210, 150, 42, 26]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]))
    Bu.s.append(t)
    Bu.caption("Table A.1. Complete product matrix. Source: this report; see bibliography for each product's sources. "
               "Maturity definitions are in section 7.1.")
    Bu.p("<b>Completeness statement.</b> All 31 rows contain a tool name, developer, headquarters, category, "
         "pricing model, pricing text, integration text and maturity stage. Four rows carry an explicit "
         "missing-data flag: Ada and PolyAI publish no list price (custom/quote only); Katana publishes no "
         "price for its custom tier; and Rippling does not publish its base fee. No cell is blank.",
         ParagraphStyle("comp", parent=BODY, fontSize=8.0, leading=11.0))


def appendix_b(Bu):
    Bu.portrait_start()
    Bu.h1("Appendix B. Method, source grades and evidence flags")
    Bu.h2("B.1 Source grades")
    rows = [
        ["A", "Vendor pricing page or official documentation", "What the vendor says the product does and costs; not evidence of performance"],
        ["B", "Independent pricing analysis or pricing history", "Relative cost, plan structure and plan changes; reconstruction, not quotation"],
        ["C", "Trade or review coverage", "Scope, adoption signals, user experience; self-reported or sampled"],
        ["D", "Analyst press release or major news report", "Market forecasts and third-party statements; not a product review"],
    ]
    Bu.table([[Paragraph("<b>%s</b>" % c, ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=7.8, textColor=colors.white)) for c in ["Grade", "Source type", "What it can and cannot establish"]] +
             [[Paragraph(c, ParagraphStyle("c", fontName="Helvetica", fontSize=7.8, leading=10)) for c in r] for r in rows]],
             [16 * mm, 62 * mm, 114 * mm])
    Bu.caption("Table B.1. Source grading. Source: this report.")
    Bu.h2("B.2 Evidence flags used in the matrix")
    Bu.bullets([
        "<b>Not published.</b> The vendor provides no list price at the time of review; the product is custom or quote-only. Recorded for Ada and PolyAI.",
        "<b>Custom tier.</b> A tier exists but is quoted, not listed. Recorded for Katana's Advantage plan.",
        "<b>Not published.</b> A component is withheld (Rippling's base fee) while the entry rate is published.",
        "<b>Beta or add-on.</b> The feature exists but is not universally included (MYOB AI; Katana AI; Odoo agentic AI on Custom).",
        "<b>Vendor-published.</b> Adoption or integration counts are self-reported and are not audited.",
    ])
    Bu.h2("B.3 Date stamps and re-verification")
    Bu.p(
        "Prices were captured across the review period and are attributed in the bibliography and in the "
        "product narratives. A price is a point-in-time fact. The matrix should be re-verified before "
        "a contract, particularly for promotional pricing, introductory offers and credit allowances, "
        "all of which change without notice. Where a source gives no date, the report says so in the "
        "narrative rather than assigning one."
    )
    Bu.h2("B.4 What is deliberately not claimed")
    Bu.p(
        "The report does not claim that any product is the best buy, that a price is a discount, that "
        "an adoption number is an audit, or that a model's output is accurate. It does not rank "
        "products on a single score, because the weights depend on the buyer's workflow and risk "
        "tolerance. The matrix is a complete description, not a recommendation; the recommendations "
        "are in chapters 8 and 9 and are conditional on the buyer's context."
    )
