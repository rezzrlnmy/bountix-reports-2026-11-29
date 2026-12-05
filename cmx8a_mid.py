"""Chapter 3 (market and adoption) and chapter 4 (the toolset by category)."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle

from kit import NAVY, TEAL, GREY, make_chart
import aicm_data as D

P = D.PRODUCTS


def _count(pred):
    return sum(1 for p in P if pred(p))


def _cat(name):
    return [p for p in P if p["category"] == name]


def _chart_reg():
    cats = ["North America", "Europe", "Asia-Pacific"]
    vals = [
        _count(lambda p: p["country"] in ("United States", "Canada")),
        _count(lambda p: p["country"] in ("United Kingdom", "Germany", "Czech Republic",
                                         "Sweden", "France", "Finland", "Belgium")),
        _count(lambda p: p["country"] in ("India", "Australia", "New Zealand", "China")),
    ]
    d = make_chart("Products by country of origin or significant development",
                   cats, [[v] for v in vals], ["#0F6E6E"], width=430, height=200,
                   y_title="Products")
    return d


def _chart_model():
    order = ["per-seat", "per-employee", "per-org", "per-execution", "usage-credit", "flat", "custom"]
    label = {"per-seat": "Per seat", "per-employee": "Per employee", "per-org": "Per org",
             "per-execution": "Per execution", "usage-credit": "Usage / credits",
             "flat": "Flat / plan", "custom": "Custom / quote"}
    vals = [[_count(lambda p, o=o: p["model"] == o)] for o in order]
    d = make_chart("Pricing model distribution across the 31 products",
                   [label[o] for o in order], vals, ["#12263A"], width=430, height=200,
                   y_title="Products")
    return d


def ch3(Bu):
    Bu.h1("3. Market structure and adoption signals")
    Bu.h2("3.1 The reviewed field")
    Bu.p(
        "Thirty-one products were reviewed, distributed across five workflow categories: accounting "
        "and finance (6), marketing and demand generation (4), HR and people operations (4), customer "
        "service and support (8) and operations and workflow automation (9). The field is weighted "
        "toward the categories where small businesses already have recurring, measurable work: support "
        "and operations. That weighting reflects where automation claims are most concrete, not a claim "
        "that those categories are the largest. Eighteen products (58 per cent) originate or maintain "
        "significant development outside North America, across 12 countries. The largest single group is "
        "the United States at 13 products, followed by the United Kingdom at 3 and India at 4."
    )
    Bu.p(
        "Two structural features matter for a buyer. First, the field is narrow at the top and deep at "
        "the bottom: a small number of platforms hold the accounting, CRM and help-desk data, and most "
        "agents are bought to work inside those systems. Second, the price architecture is heterogeneous "
        "to the point where a like-for-like price comparison is only possible after plan normalisation. "
        "Table 3.1 summarises the distribution; the full matrix in Appendix A carries the underlying cells."
    )
    Bu.p(
        "The 18 non-North-American products are not a residual category. They include the market's "
        "most Europe-facing payroll and HR product (Personio), the strongest voice-agent price point "
        "(PolyAI's per-minute API), the cheapest published accounting entry point in the review "
        "(Zoho Books' free tier and low Indian pricing), and the only two manufacturing/inventory "
        "products (Katana in Finland and Odoo in Belgium). That is a structural fact about where "
        "small-business vertical software is built, and it should shape procurement rather than be "
        "noted as trivia."
    )
    Bu.h2("3.2 Published, quote-only and hidden pricing")
    Bu.p(
        "Most products publish at least one price, but publishing is not the same as costing. In this "
        "review, 17 products publish a per-seat, per-employee, per-org, per-execution or flat price; "
        "two are custom or quote-only (Ada and PolyAI); two are free at entry but custom at scale "
        "(Katana and MYOB's AI features); and n8n offers a free self-hosted tier. The practical "
        "consequence is that a five-product shortlist can contain only two products with a comparable "
        "monthly number, and the remaining three must be modelled from usage."
    )
    Bu.p(
        "The quote-only group is not necessarily worse value. Ada and PolyAI sell into workflows where "
        "the cost of a wrong resolution or a misrouted call is high, and they price on outcomes or "
        "platform contracts rather than seats. The risk is different: without a published unit rate, "
        "the buyer cannot build a budget before the first invoice, and a scope change can move the "
        "contract materially. Appendix B records which cells are missing and why."
    )
    Bu.p(
        "A second asymmetry is the free tier. n8n's Community Edition is genuinely free and "
        "self-hosted, which shifts cost from licence to infrastructure and skills. Katana's free tier "
        "is capped at 30 SKUs, a limit that is irrelevant to a retailer with 500 stock-keeping units "
        "and decisive for a maker. Free tiers are therefore segment filters, not price points."
    )
    Bu.h2("3.3 Adoption signals, and their limits")
    Bu.p(
        "Vendors publish adoption numbers, and some are plausible in scale: HiBob reports more than "
        "5,500 companies and about 1.23 million users; Ada reports roughly 350 business customers and "
        "a post-money valuation in the low billions after a recent round; Lindy advertises 3,000+ "
        "integrations; Zapier advertises 9,000+ app connections; n8n advertises 1,000+; Freshdesk "
        "advertises 1,000+ integrations; Odoo advertises a 100+ app ecosystem. These are useful for "
        "ordering the field, but they are self-reported, defined inconsistently, and not audited. "
        "An 'integration' may be a connector with no bidirectional sync; a 'customer' may include "
        "trials; a 'user' may include a seat that is not active."
    )
    Bu.p(
        "The review therefore treats adoption signals as segmentation evidence, not as quality evidence. "
        "Where a number is vendor-published, the matrix and narrative say so. Where a figure cannot be "
        "traced to a named source, it is omitted rather than softened into an estimate."
    )
    Bu.h2("3.4 Forecasts: adoption and cancellation in the same year")
    Bu.p(
        "The most important external signal is not a vendor number but the analyst forecast, because "
        "it captures the gap between deployment and durable adoption. Gartner's August 2025 press "
        "release projected that 40 per cent of enterprise applications would include task-specific "
        "AI agents by 2026, up from less than 5 per cent in 2025 [5]. A month earlier the same "
        "company had described agentic AI at the peak of inflated expectations in its Hype Cycle, "
        "with a definition centred on perceiving, deciding, acting and achieving goals [4]. And in "
        "June 2025 Gartner predicted that more than 40 per cent of agentic AI projects would be "
        "cancelled by the end of 2027, a forecast that Reuters reported the same day [6][7]."
    )
    Bu.p(
        "Read together, these are not contradictory. They describe a market where deployment is "
        "rapid and survival is selective. For a small business the implication is practical: do not "
        "equate a vendor's launch announcement with a working capability in your environment, and do "
        "not treat a cancelled project elsewhere as evidence that no agent will work. Treat the "
        "cancellation forecast as a procurement warning about scope, integration debt and unmodelled "
        "human review, which are the same three things that determine whether a small-business agent "
        "pilot survives."
    )
    Bu.h2("3.5 What the market data does and does not show")
    Bu.p(
        "The data support four claims: the category is broad and fragmented; published pricing is "
        "mostly per-unit but the unit differs by category; a meaningful minority of products are "
        "quote-only; and analyst expectations are both optimistic and heavily discounted. The data "
        "do not support a claim that one product is 'best' in absolute terms, that price equals value, "
        "or that adoption numbers correlate with outcome quality. Those require a controlled evaluation "
        "that this review does not perform."
    )
    cat_rows = [
        ["Accounting and finance", "6", "4", "Per-org / flat", "GA-1 (4), GA-2 (1), Beta (1)"],
        ["Marketing and demand generation", "4", "2", "Per seat", "GA-1 (2), GA-2 (2)"],
        ["HR and people operations", "4", "2", "Per employee", "GA-1 (4)"],
        ["Customer service and support", "8", "2", "Usage / per seat", "GA-2 (5), GA-1 (2); custom pricing (2)"],
        ["Operations and workflow automation", "9", "8", "Per execution / credits / per seat", "GA-1 (7), Beta (1), Limited (1)"],
        ["Total", "31", "18", "Seven models", "See Appendix A"],
    ]
    Bu.table([[Paragraph("<b>%s</b>" % c, ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=7.2, textColor=colors.white)) for c in
              ["Category", "Products", "Non-NA", "Dominant model", "Maturity spread"]] +
             [[Paragraph(c, ParagraphStyle("c", fontName="Helvetica", fontSize=7.2, leading=9)) for c in r] for r in cat_rows]],
             [52 * mm, 18 * mm, 18 * mm, 48 * mm, 74 * mm])
    Bu.caption("Table 3.1. Distribution by category and geography. Source: this report, Appendix A. "
               "Maturity labels are defined in section 7.1.")

    Bu.spacer(4)
    Bu.figure(_chart_reg(), 430, 200,
              "Figure 3.2. Distribution of the 31 products by country of origin or significant "
              "development. Source: this report, Appendix A.")
    Bu.figure(_chart_model(), 430, 200,
              "Figure 3.3. Pricing model distribution. Source: this report, Appendix A. "
              "Products with a custom or unpublished price are counted once, in the custom model.")


def _product_para(Bu, p, body):
    Bu.p("<b>%s.</b> %s" % (p["name"], body))


def ch4(Bu):
    Bu.h1("4. The toolset, by workflow category")
    Bu.p(
        "This chapter is the core of the report. Each subsection describes the category, then the "
        "products in it, then what the pricing and maturity patterns imply. The matrix in Appendix A "
        "is the authoritative source for developer, headquarters, pricing, integrations and maturity; "
        "the narrative explains why those cells look the way they do and where the comparison breaks "
        "down."
    )

    Bu.h2("4.1 Accounting and finance")
    Bu.p(
        "Accounting is the category where agentic AI is least likely to be allowed to act unsupervised, "
        "and most likely to be allowed to do a great deal of preparation. A bookkeeping agent can read "
        "transactions, propose categorisation, draft supplier correspondence and prepare reconciliation "
        "notes, while a human approves every posting. That split between preparation and approval is "
        "the commercial reality of the category, and it explains why the strongest products here are "
        "platforms with deep bank-feed and tax integrations rather than standalone writing tools."
    )
    q = P[0]
    _product_para(Bu, q,
        "positions itself as the accounting system with AI embedded rather than an add-on, which is the "
        "right architecture for a business whose bank feeds and tax rules are already in QuickBooks. "
        "The entry plan is inexpensive relative to most accounting categories, and the AI is bundled "
        "rather than metered, so the risk is plan breadth rather than per-task cost [1][2]. The "
        "limitation is that the most valuable agentic features often sit in higher tiers, and the "
        "published list prices are before promotions and before the add-ons that make a small business "
        "whole (payments, payroll, tax filing).")
    x = P[1]
    _product_para(Bu, x,
        "extends the same logic into a multi-country platform, with AI chat and matching assistance "
        "and plan tiers that scale by organisation size rather than by seat. The pricing structure is "
        "simple to understand but the promotional period changes the effective price materially, and "
        "third-party analysis flags that AI features are being pulled into plan and usage tiers rather "
        "than given away [8][9]. For a New Zealand or Australian business the advantage is local tax "
        "and payroll integration; for a business operating in another jurisdiction the advantage is "
        "much smaller and should not be assumed.")
    s = P[2]
    _product_para(Bu, s,
        "is the European option in this category, with a flat monthly structure, a named AI assistant "
        "included in every plan and a compliance story centred on HMRC Making Tax Digital. Flat pricing "
        "is easy to forecast and independent of headcount, which suits a business with many low-value "
        "transactions and few users. The trade-off is that a flat plan can be wasteful if the business "
        "needs more than one user or advanced reporting, and the published pricing excludes VAT, so "
        "the all-in figure is higher than the headline [10][11].")
    f = P[3]
    _product_para(Bu, f,
        "targets the same small-business accountant with a flat, easy-to-read plan ladder and AI "
        "assistance aimed at quoting, invoicing and client follow-up. Its strength is the path from "
        "invoice to payment, including reminders and payment links, which is a workflow where an agent "
        "can genuinely save time without touching the ledger. Pricing is published in Canadian dollars, "
        "so any comparison to US or UK products requires conversion, and the entry tier is aimed at "
        "freelancers and very small practices rather than companies with employees [12][13].")
    z = P[4]
    _product_para(Bu, z,
        "is the lowest published entry point in this report and the strongest case for a non-North-American "
        "vendor: a free tier under a revenue limit, then a per-organisation ladder that scales with "
        "users and features. The Indian pricing is not directly transferable to a US or EU business, "
        "but the product is priced for the market it serves, and the suite effect matters: if the "
        "business already uses Zoho CRM or Zoho Projects, the marginal cost of adding accounting is "
        "low. The AI story is more incremental than the price story, and buyers should not expect "
        "autonomous journal entries without approval [14][15].")
    m = P[5]
    _product_para(Bu, m,
        "covers the Australian SMB market with a plan ladder that includes a very low Solo tier, payroll "
        "and BAS/Australian Taxation Office functionality, and AI features that are either beta or "
        "add-on rather than universally included. That staging is honest but makes the effective price "
        "harder to read than the headline: the plan you need for payroll may be two tiers up. The "
        "market context is strong, because Australian small businesses are heavily served by MYOB and "
        "its competitors, but the AI premium is not yet visible as a separate published line [16][17].")
    Bu.p(
        "Across the six, the pattern is consistent: AI is bundled into the accounting platform and "
        "monetised through plan tiers, not through a separate per-task meter. That is good for "
        "forecastability and bad for cost discovery. A business that uses the platform lightly may "
        "pay for capabilities it does not activate, while one that uses it heavily may hit plan "
        "limits that force an upgrade before the workflow is finished."
    )

    Bu.h2("4.2 Marketing and demand generation")
    Bu.p(
        "Marketing is where agentic AI has the clearest short-term return, because the work is "
        "volume-based, measurable and already organised around content, social and email. The risk is "
        "equally clear: a business that publishes AI-generated material at scale without a review "
        "step can spend more on corrections than it saves, and brand damage is not reflected in the "
        "tool invoice. The products in this category therefore differ less on capability than on who "
        "owns the output and how it is governed."
    )
    j = P[6]
    _product_para(Bu, j,
        "is the established brand in the category, positioned around brand-consistent content at "
        "scale rather than one-off drafting, with a large integration surface and enterprise tiers. "
        "Its pricing is per seat and its entry tier is the main published benchmark for the category. "
        "The independent evidence for the price is thinner than for the accounting products, so the "
        "figure should be treated as a starting point for negotiation rather than a verified rate [18].")
    w = P[7]
    _product_para(Bu, w,
        "targets the same need with a broader content toolkit, including SEO, social and website "
        "generation, and publishes a clear three-tier ladder that is easy to compare by user count. "
        "Its integrations with WordPress, Webflow and social schedulers matter more than the model "
        "itself, because the workflow is publish-and-measure. The published prices are per user and "
        "per month, which means a team of five costs five times the entry tier; that is a legitimate "
        "cost model for a content team and an expensive one for a solo operator who only needs output "
        "volume [19][20][54].")
    pr = P[8]
    _product_para(Bu, pr,
        "takes a different position: it generates on-brand visual and video creative from briefs and "
        "publishes to social and e-commerce channels, priced per brand-plan rather than per person. "
        "Per-brand pricing suits agencies and multi-brand retailers and is a poor fit for a single "
        "brand with one user, because the unit is not aligned with the work. The plan ladder is "
        "short, and the independent pricing analysis notes the credit and usage dimensions that the "
        "headline tiers conceal [21][22].")
    h = P[9]
    _product_para(Bu, h,
        "is the platform-native option: Breeze agents sit inside a CRM the business may already own, "
        "and the economics are therefore incremental rather than standalone. That is the strongest "
        "positioning in the category for a business with a qualified pipeline, because the agent can "
        "act on lead and account data without a separate data pipeline. The weakness is that the "
        "value is only as good as the CRM hygiene, and the AI credit model means usage above the "
        "included allowance has a visible cost [18].")

    Bu.h2("4.3 HR and people operations")
    Bu.p(
        "HR is the category with the highest data sensitivity and the clearest regulatory exposure. "
        "An agent that reads employee records, drafts offers, answers policy questions or schedules "
        "interviews is valuable, but it is also touching personal data, contracts and in some "
        "jurisdictions protected characteristics. The credible pattern is therefore assistant-style "
        "agents for policy and process, with human approval for anything that changes a person's "
        "employment. The products below reflect that split."
    )
    pe = P[10]
    _product_para(Bu, pe,
        "is the strongest European HR product in the review and the clearest example of non-North-American "
        "pricing power: per-employee pricing, a local payroll and tax model, and an assistant positioned "
        "for employee and manager questions. It is quote-only, which is normal for the tier, and the "
        "published example rates are plan illustrations rather than a quote. Its advantage is "
        "integration with European payroll and its disadvantage is that a small business outside "
        "Europe may find the feature set and the contract minimums heavier than the task requires "
        "[23][24].")
    hb = P[11]
    _product_para(Bu, hb,
        "targets the same mid-market with a more flexible, module-based offer and an assistant that "
        "helps with questions about policies, processes and internal information. Pricing is per "
        "employee and not published, so the buyer must model modules and annual commitment. The "
        "independent review is useful because it separates the core platform from the AI companion "
        "and from payroll modules, which is where cost surprises usually sit [25][26].")
    b = P[12]
    _product_para(Bu, b,
        "is the most transparently priced product in this category, with published per-employee rates, "
        "a flat-rate option for very small teams and explicit limits on job openings. That transparency "
        "makes it the easiest product in the review to budget. Its AI positioning is narrower than "
        "its platform breadth: it assists with questions and workflows inside the HR system rather "
        "than operating as an autonomous people agent, and the published rate does not include every "
        "module [27][28].")
    r = P[13]
    _product_para(Bu, r,
        "is the bundled platform option, combining HR, payroll and IT management on one per-employee "
        "base. The published entry rate is low but the base fee is not published, so the true all-in "
        "cost depends on modules and seat count. That is a legitimate model for a business that wants "
        "one vendor for people and operations, and a poor one for a business that only needs HR "
        "records. The independent comparison treats it as a platform, not an HR-only product [26].")

    Bu.h2("4.4 Customer service and support")
    Bu.p(
        "Customer service is the category where agentic AI has moved from novelty to default, and where "
        "the economics are most legible: a resolution replaces a human handle time, so the cost per "
        "resolution, not the cost per seat, is the number that matters. The products here span chat, "
        "email, voice and mixed channels, and the critical difference is whether the agent can act "
        "(refund, reorder, book, escalate) or only answer. Acting is more valuable and more risky, "
        "and the pricing reflects it."
    )
    i = P[14]
    _product_para(Bu, i,
        "is the most quotable example of outcome pricing in the review: a per-resolution fee with a "
        "small monthly allowance, plus seat costs. That structure aligns the vendor with solved "
        "contacts, which is the right incentive for a support team, but it means the bill depends on "
        "how often the agent is used and how often a resolution is counted. The integration list is "
        "broad, including the major help desks and commerce platforms, and the independent coverage "
        "notes the shift from chat-only to multi-channel agents [29][18].")
    z = P[15]
    _product_para(Bu, z,
        "is the incumbent-platform option, priced per agent and designed to sit inside the help desk "
        "rather than replace it. Its strength is workflow depth: macros, knowledge bases, ticketing "
        "and channel routing are already there, so the agent is an added capability. Its weakness is "
        "that the published rate is a floor; advanced agents and usage sit above it, and the value "
        "depends on the quality of the knowledge base the agent is given. AI is included in the plan, "
        "but the plan also carries a per-resolution meter that is not published; third-party analyses "
        "estimate roughly $1.50-$2.00 per automated resolution, which changes the cost curve [30][52].")
    g = P[16]
    _product_para(Bu, g,
        "is the commerce-native support product, built around Shopify and similar storefronts, where "
        "the agent can see orders, returns and shipping rather than guessing. Per-seat pricing with "
        "usage is the published model, which is reasonable for a support team with a predictable "
        "headcount but opaque when volume spikes. The advantage for e-commerce is context; the "
        "advantage for a general service business is much smaller [18][29].")
    a = P[17]
    _product_para(Bu, a,
        "is the dedicated agent platform with the most explicit custom pricing in the review. It is "
        "reported to contract from about US$30,000 per year and to bill on resolutions, which "
        "places it above the cost of a small in-house team for many use cases and below it for high-volume, "
        "high-complexity support. Its value proposition is multilingual, omnichannel resolution at "
        "scale; its risk is that the pricing is opaque and the fit depends on workflow design. Two "
        "independent reviews describe the model differently, which is itself a signal that the buyer "
        "must request a written unit rate [31][32].")
    y = P[18]
    _product_para(Bu, y,
        "is the voice-first option, with a per-minute API price that is the lowest published usage "
        "rate in this review and platform contracts on top. For a business that phones customers, "
        "voice is the channel where automation has the largest time saving, and the per-minute model "
        "is easier to forecast than a seat model. The constraints are telephony integration, "
        "compliance and the fact that voice quality is the product; a text-first evaluation will "
        "not predict voice performance [33][34].")
    t = P[19]
    _product_para(Bu, t,
        "is the low-friction chat option, priced by plan and shared conversation quota rather than "
        "by seat, with a small free allowance that is useful for testing. Its positioning is "
        "simplicity: a small team can add an assistant without a help-desk project. The trade-off "
        "is depth, and the independent coverage lists it among the cheaper options rather than the "
        "most capable [30][53].")
    fd = P[20]
    _product_para(Bu, fd,
        "is the large-platform option with a named AI assistant and a published per-agent ladder. Its "
        "advantage is the installed base and the integration ecosystem; its disadvantage is that the "
        "AI features are layered onto a support platform that may be more capability than a small "
        "business needs. The Indian origin is relevant to pricing and to data-processing arrangements, "
        "and the independent pricing sources differ on how AI sessions are counted, so the buyer must "
        "confirm whether sessions are included or metered [35][36].")
    sm = P[21]
    _product_para(Bu, sm,
        "is the hybrid human-plus-AI phone service, priced per month with a small free allowance. It "
        "is not an agent in the strict sense, but it demonstrates the market's real answer for "
        "businesses that cannot yet trust automation on the phone: keep a human, use AI to reduce "
        "handle time and triage. The flat price makes it easy to compare and the model is honest "
        "about what is included [18][2].")

    Bu.h2("4.5 Operations, inventory and workflow automation")
    Bu.p(
        "Operations is where the category's economics are most transparent and its risks most "
        "concrete. An agent that moves data between systems can be measured per run; an agent that "
        "changes an inventory balance or sends a supplier order cannot be undone cheaply. The products "
        "here range from general automation platforms to vertical inventory and ERP systems, and the "
        "buyer's first question should be whether the workflow is a data sync or a decision."
    )
    zp = P[22]
    _product_para(Bu, zp,
        "is the largest general automation market, with a very broad app catalog and a task-based "
        "pricing model. Its strength is connectivity; its weakness is that a workflow can be built "
        "in many ways, and the published price does not reveal the execution cost of an agentic "
        "task rather than a simple trigger-action [30][37].")
    n = P[23]
    _product_para(Bu, n,
        "is the developer-leaning option with a genuinely free self-hosted tier, per-execution pricing "
        "and a code-first design. That makes it the best fit for a business with technical capacity "
        "and a need for data residency or cost control, and the worst fit for a business without it. "
        "The published tiers are per execution, so the pricing is closer to usage than most of the "
        "market, and the independent teardown explains the commercial logic: the free tier is a "
        "distribution and skills play, not a lost-cost product [38][39].")
    mk = P[24]
    _product_para(Bu, mk,
        "is the visual, low-code alternative with a credit model that is easier for non-technical "
        "buyers to understand. The published tiers are per organisation at a fixed credit allowance, "
        "and the independent comparison with n8n is useful because it shows how the two price the "
        "same concept differently: Make per credit, n8n per execution. For a small team that values "
        "a builder over a programmer, the credit model is the better fit; for a team that will run "
        "high-volume, cheap automations, the per-execution model can be cheaper [40][41].")
    li = P[25]
    _product_para(Bu, li,
        "is the assistant-first automation product, positioned around completing tasks across email, "
        "calendar and messaging rather than only connecting apps. Its per-user credit model is "
        "published with a top-up price, which is the key procurement detail: the base price is not "
        "the cost, the top-up rate is. The independent review notes the credit arithmetic and the "
        "risk of a user who exceeds the allowance quickly [42][43].")
    du = P[26]
    _product_para(Bu, du,
        "is the European, document-and-knowledge assistant, positioned around teams that work in "
        "Slack and documents rather than in app-to-app flows. Per-seat pricing plus usage per credit "
        "makes it a hybrid: predictable for a fixed team, variable for a heavy reader. The European "
        "origin and hosting options are part of the value proposition for privacy-sensitive buyers, "
        "and the independent sources agree on the seat-plus-usage structure [44][45].")
    ka = P[27]
    _product_para(Bu, ka,
        "is the vertical inventory and manufacturing product, with a free tier capped by SKU count and "
        "a custom enterprise tier. Its segment is the clearest in the review: businesses with physical "
        "stock and bills of materials, not general automation. The AI features are early, and the "
        "free tier's 30-SKU limit is a segment filter that will push any growing manufacturer to a "
        "custom quote [46][47].")
    mn = P[28]
    _product_para(Bu, mn,
        "is the browser-and-desktop agent, aimed at tasks that happen across sites rather than inside "
        "one app. Its published membership tiers are simple and the credit allowance is the variable. "
        "The independent pricing analysis is important because the vendor's own page and third-party "
        "reconstructions differ on what the credits include; the buyer should treat the credit, not "
        "the tier name, as the product [48][49].")
    ra = P[29]
    _product_para(Bu, ra,
        "is the Australian low-code platform for building and running agents on business data, priced "
        "per organisation with an action-based usage model. Its two-metre complexity (actions and "
        "credits) is the main procurement challenge, and the independent reviews describe the same "
        "tension. Its value is the combination of a data connection layer and an agent runtime, which "
        "suits a business that already has operational data in a warehouse or CRM [50][51].")
    od = P[30]
    _product_para(Bu, od,
        "is the ERP-native option, with a free single app and per-user plans that escalate for the "
        "custom tier where the agentic features sit. That gating is the single most important fact "
        "for a small business: the attractive ERP price may not include the AI capability. The "
        "independent pricing analysis confirms the step-up structure and is a useful check on the "
        "vendor page [52][53].")
    Bu.p(
        "The category's lesson is that the platform's data model determines the agent's usefulness. "
        "A general automation platform can connect anything but understands nothing; a vertical ERP "
        "understands inventory or manufacturing but cannot leave its own boundaries. The buyer should "
        "choose the boundary first and the model second."
    )
