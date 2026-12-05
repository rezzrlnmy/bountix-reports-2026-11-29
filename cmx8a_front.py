"""Front matter, executive summary, chapters 1-2 for the Bountix report."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle

from kit import NAVY, TEAL, LIGHT, RULE, GREY, BODY, BULLET
import aicm_data as D


def cover(story):
    story.append(Spacer(1, 34 * mm))
    t = ParagraphStyle("ct", fontName="Helvetica-Bold", fontSize=25, leading=29,
                      textColor=colors.white)
    st = ParagraphStyle("cs", fontName="Helvetica", fontSize=12.5, leading=16,
                       textColor=colors.HexColor("#CFE0E8"))
    story.append(Paragraph("The Global Agentic AI Toolset", t))
    story.append(Paragraph("What small and mid-sized businesses can actually buy in 2026, and what it costs", st))
    story.append(Spacer(1, 6 * mm))
    story.append(Table(
        [["Study scope", "31 products across accounting, marketing, HR, customer service and operations"],
         ["Evidence base", "51 sources: vendor documentation, independent pricing analyses, trade and analyst coverage"],
         ["Geography", "18 of 31 products originate or develop significantly outside North America"],
         ["Price check", "List prices as published at the dates recorded in Appendix B"]],
        colWidths=[42 * mm, 130 * mm],
        style=TableStyle([
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
            ("FONTSIZE", (0, 0), (-1, -1), 8.2),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#9FC3C3")),
            ("TEXTCOLOR", (1, 0), (1, -1), colors.HexColor("#12263A")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#2E4C5C")),
        ]),
    ))
    story.append(Spacer(1, 12 * mm))
    story.append(Paragraph(
        "Prepared for Bountix as a single deliverable. The report defines the category it reviews, "
        "reconciles vendor claims with independent evidence, and gives a buyer a defensible way to "
        "choose between products that look similar on price but differ on lock-in, data residency and "
        "automation depth.", ParagraphStyle("cv", fontName="Helvetica", fontSize=9.2, leading=13,
        textColor=colors.HexColor("#12263A"))))


def contents(Bu):
    Bu.h1("Contents")
    rows = [
        ["1", "Introduction, scope and method", "How to read this report; evidence rules; what was and was not tested"],
        ["2", "What counts as an agentic AI tool", "Definitions, the four automation tiers, and why the boundary matters"],
        ["3", "Market structure and adoption signals", "Vendor count, pricing, deal activity and analyst forecasts"],
        ["4", "The toolset, by workflow category", "Accounting, marketing, HR, customer service, operations"],
        ["5", "Pricing architecture and cost structure", "Per-seat, per-execution, credit, usage and custom models"],
        ["6", "Geography: where the product came from", "Non-North-American origins, development and pricing power"],
        ["7", "Maturity, risk and procurement reality", "Release stage, cancellation risk, security and lock-in"],
        ["8", "A selection framework", "A six-step test for a 5-25 person business"],
        ["9", "Conclusions and recommendations", "What the evidence supports, and what it does not"],
        ["10", "Limitations", "Sampling, currency, date-stamp and proxy limitations"],
        ["A", "Appendix: full comparison matrix", "All 31 products, complete cells, explicit missing-data flags"],
        ["B", "Appendix: method, source grades and flags", "How each figure was established and how to challenge it"],
    ]
    data = [[Paragraph("<b>%s</b>" % r[0], ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=9, textColor=NAVY)),
             Paragraph("<b>%s</b>" % r[1], ParagraphStyle("t", fontName="Helvetica", fontSize=9.4)),
             Paragraph(r[2], ParagraphStyle("d", fontName="Helvetica", fontSize=8.2, leading=10.8, textColor=GREY))]
            for r in rows]
    Bu.table(data, [10 * mm, 62 * mm, 130 * mm], header=False)
    Bu.spacer(6)
    Bu.p("<b>How to cite this report.</b> Use the bracketed numbers in the text; they map to the reference "
         "list on the bibliography page. Where a figure is an estimate rather than a published price, the "
         "word <i>reported</i> or <i>estimate</i> appears in the same sentence.")


def exec_summary(Bu):
    Bu.h1("Executive summary")
    Bu.lead(
        "Agentic AI for small business is no longer a demo category. It is a set of purchased "
        "capabilities embedded in accounting, marketing, HR, support and operations tools, "
        "with prices that are mostly per seat, per employee, per execution or per credit, and a "
        "small number of genuinely custom, resolution-based deals. This report reviews 31 products "
        "published by vendors in 12 countries, 18 of them outside North America, and separates "
        "what a vendor claims from what independent sources can corroborate."
    )
    Bu.p(
        "Three findings dominate. First, the category has consolidated around platform integration: "
        "the products that matter are the ones that already hold the data they act on, not standalone "
        "chat windows. Second, pricing is moving from seats toward usage: execution counts, resolutions "
        "and credits determine real cost more than the headline subscription does. Third, the market "
        "frontier is narrowing. Analyst forecasts for 2025-2026 describe fast adoption claims alongside "
        "a 40 per cent cancellation forecast, which means procurement should treat a working pilot as "
        "the only meaningful maturity signal."
    )
    Bu.p(
        "Geography matters more than usual here. European, Indian and Australian products frequently "
        "price in local currency, include a self-hosted or regional-data option, and win on data "
        "sovereignty or local payroll integration rather than on model quality. That is a legitimate "
        "buying advantage, not a novelty. It also means a single United States list price cannot "
        "be compared across the market without conversion and plan normalisation."
    )
    Bu.p(
        "The practical recommendation is a staged one: keep the ledger and the CRM, attach agents to "
        "the two or three workflows with the highest repeat volume and the lowest error cost, measure "
        "cost per completed task rather than cost per seat, and refuse any deal that hides the usage "
        "rate behind a credit pool. The evidence does not support buying a broad agent platform before "
        "a narrow workflow pilot."
    )

    data = [
        ["31", "products reviewed", "12 countries of origin or significant development"],
        ["18 / 13", "outside / inside North America", "58 per cent non-North-American"],
        ["5", "workflow categories", "accounting, marketing, HR, support, operations"],
        ["40-50%", "forecast agentic project cancellation by 2027", "Gartner, June 2025"],
    ]
    Bu.table([[Paragraph("<b>%s</b>" % r[0], ParagraphStyle("a", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY)),
               Paragraph(r[1], ParagraphStyle("b", fontName="Helvetica", fontSize=8)),
               Paragraph(r[2], ParagraphStyle("c", fontName="Helvetica", fontSize=8, textColor=GREY))]
              for r in data], [22 * mm, 88 * mm, 92 * mm], header=False)
    Bu.caption("Table ES-1. Headline results. Source: this report; Gartner press release of 25 June 2025 for the "
               "cancellation forecast.")
    Bu.note(
        "Bottom line: treat agentic AI as an integration and process purchase with an AI component, "
        "not as an AI purchase with integrations attached. The products that clear that bar in this "
        "review are the ones with an owned data surface, a per-task cost you can forecast, and a "
        "documented exit path."
    )


def ch1(Bu):
    Bu.h1("1. Introduction, scope and method")
    Bu.h2("1.1 Why this review exists")
    Bu.p(
        "Small and mid-sized businesses were early buyers of AI features and late buyers of AI "
        "architecture. They rarely build models; they configure software. That makes the useful "
        "question not whether a vendor has an agent, but which workflow the agent can reach, what it "
        "costs when it does more work, and what happens when it gets the answer wrong. Those three "
        "questions are answered unevenly across a market that now contains hundreds of tools using "
        "overlapping vocabulary. This review narrows the field to 31 products that can plausibly be "
        "bought or configured by an ordinary operations, finance or marketing team, and describes "
        "them by the job they do rather than by their product name."
    )
    Bu.p(
        "The report is organised as a reference document as much as an argument. The narrative in "
        "chapter 4 explains the category in each workflow and names the products that belong to it. "
        "Appendix A carries the complete matrix, with every cell populated or explicitly marked as "
        "not published. A reader who needs one number should go to the matrix; a reader who needs "
        "a decision should go to chapters 7 and 8."
    )
    Bu.h2("1.2 Scope and inclusion rule")
    Bu.p(
        "A product was included if it met three tests. It must be offered to businesses, not only to "
        "developers or consumers. It must include, or offer a documented path to, an agent or "
        "autonomous action that can act on data or perform a task rather than only generate text. "
        "And it must have a published pricing or contract position sufficient to be compared with at "
        "least one other product, or be identifiable as a quote-only, enterprise-only purchase. The "
        "third test is deliberately strict because a price-free product cannot be priced and, more "
        "importantly, cannot be costed by the buyer. Products that are developer frameworks rather "
        "than products were excluded; they are described in the narrative only where they explain a "
        "buyer's dependency."
    )
    Bu.p(
        "The five workflow categories follow the functions a small business actually buys: accounting "
        "and finance, marketing and demand generation, HR and people operations, customer service and "
        "support, and operations and workflow automation. Some products span categories. Each entry is "
        "assigned to the category where the product's core value sits; cross-category use is noted "
        "where it matters. This is a classification choice, not a claim that the products do not "
        "do more."
    )
    Bu.h2("1.3 Method and evidence rules")
    Bu.p(
        "The work combined three evidence streams. The first is primary vendor material: pricing "
        "pages, plan documentation, help-centre articles and, where public, status or changelog notes. "
        "The second is independent pricing analysis: sites that reconstruct vendor plans, compute "
        "effective costs and document plan changes, which is where most of the currency and bundle "
        "problems become visible. The third is third-party commentary: analyst press releases, trade "
        "coverage and review sites that describe product scope, adoption scale and user experience. "
        "Each source is assigned a grade in Appendix B. Vendor documentation is treated as authoritative "
        "for what the vendor says its product does, and as weak evidence for whether it works; "
        "independent analysis is treated as authoritative for relative cost and plan structure, and "
        "as weak evidence for unverified performance claims."
    )
    Bu.p(
        "Two rules were applied throughout. First, no figure is presented without a source and, where "
        "the source gives one, a date. Second, no description is written only from vendor marketing "
        "copy. Every product in the matrix has at least one independent or third-party source, and "
        "every product with a custom or unpublished price says so explicitly in the pricing column. "
        "Where an estimate is unavoidable, it is labelled as an estimate and the basis is given."
    )
    Bu.h2("1.4 What this report does not do")
    Bu.p(
        "It does not run the products. There is no trial, no benchmark suite and no controlled test of "
        "accuracy, latency or cost per task. Claims about accuracy, time saved or error rates are "
        "therefore described as vendor or user claims, not measured outcomes. It does not cover enterprise "
        "procurement in detail, because the review is aimed at businesses that buy without an "
        "integration team. And it does not provide legal, tax or data-protection advice; the notes on "
        "residency and portability are procurement observations, not compliance opinions."
    )
    Bu.p(
        "The result is a defensible snapshot rather than a definitive ranking. Vendor pricing changes "
        "inside a quarter, plan names change more often, and free tiers disappear. The value of the "
        "report lies in the structure: the cost drivers, the maturity distinctions and the geography "
        "that a reader can re-price against a live quote."
    )


def ch2(Bu):
    Bu.h1("2. What counts as an agentic AI tool")
    Bu.h2("2.1 The definition that survives contact with buying")
    Bu.p(
        "The shortest workable definition is behavioural. An agentic AI tool is software in which a "
        "model, or a model combined with rules and tools, is given a goal and permission to select "
        "steps, use systems and take actions, with a human able to supervise, constrain or undo the "
        "result. The emphasis is on action and scope, not on the word 'agent'. A chatbot that drafts "
        "an answer is not an agent in this sense even if it calls a model. A tool that reads a "
        "support inbox, decides which messages need a reply, drafts the reply and can send it under "
        "a policy is. The distinction matters because the buyer is not paying for text quality; they "
        "are paying for work moved across a system boundary."
    )
    Bu.p(
        "The broader academic and industry framing describes agentic AI as software that perceives "
        "its environment, makes decisions, takes actions and works toward goals, often with tool "
        "use and memory [4][5]. That framing is useful for classification but too abstract for a purchase "
        "decision. This report therefore uses a four-tier test, each tier with a different cost and "
        "risk profile."
    )
    Bu.h2("2.2 Four tiers of automation")
    rows = [
        ["Tier 1: assisted", "The model suggests; a human performs the action", "Draft replies, summarise records, classify records", "Low; no system writes", "Low"],
        ["Tier 2: configured automation", "Rules and triggers move data between systems", "Invoice sync, lead routing, status updates", "Low; deterministic", "Low to medium"],
        ["Tier 3: task agents", "The model plans and executes a defined task with tools", "Reconcile a batch, triage a queue, build a campaign", "Medium; bounded scope", "Medium"],
        ["Tier 4: open-ended agents", "The model pursues a goal across many steps with broad permissions", "Own a full workflow or a customer relationship", "High; scope grows", "High"],
    ]
    Bu.table([[Paragraph("<b>%s</b>" % c, ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=7.4, textColor=colors.white)) for c in
              ["Tier", "What the model does", "Typical small-business use", "Failure mode", "Commercial risk"]] +
             [[Paragraph(c, ParagraphStyle("c", fontName="Helvetica", fontSize=7.2, leading=9)) for c in r] for r in rows]],
             [24 * mm, 40 * mm, 40 * mm, 38 * mm, 38 * mm])
    Bu.caption("Table 2.1. Automation tiers and the commercial risk that comes with them. Source: this report's "
               "classification; tiers follow the standard capability distinction between conversational, "
               "automated and agentic systems [4][5].")
    Bu.p(
        "Most of the market reviewed here sits in tiers 2 and 3, with a handful of products reaching "
        "tier 4 in narrow domains. That distribution is important. A buyer who sees 'agent' in the "
        "name but is actually buying tier 1 has paid a premium for a suggestion box. A buyer who "
        "buys tier 4 without sandboxing, caps and audit logs has handed a process to a system that "
        "can act in ways the buyer has not enumerated."
    )
    Bu.h2("2.3 Why the boundary changes the price")
    Bu.p(
        "The tiers map onto pricing models. Tier 1 is usually bundled into a seat or a plan, because "
        "the cost is inference on text the user is already generating. Tier 2 is usually included in "
        "a workflow or per-run price, because the cost is dominated by integration and usage volume. "
        "Tier 3 is where per-execution, per-resolution and credit pricing appear, because the cost is "
        "model calls plus tool calls plus human review. Tier 4 tends to be custom or outcome-linked, "
        "because the value and the failure cost are both unbounded. This is why a 'cheaper' plan can "
        "be more expensive in use: it may be priced per seat but encourage the workflow that consumes "
        "the most executions."
    )
    Bu.h2("2.4 What buyers should hold vendors to")
    Bu.p(
        "Four requirements separate a real agent from a demo. First, a clear action boundary: what "
        "the system can write, send, change or spend, and what it must ask permission for. Second, an "
        "execution or cost model the buyer can forecast at realistic volume. Third, an audit trail "
        "that shows what was read, what was decided and what was done. Fourth, an exit path: data can "
        "be exported, and the workflow can be rebuilt if the vendor changes pricing or disappears. "
        "Products that answer these four questions explicitly are easier to compare than those that "
        "answer them only in sales conversations. The matrix records what is public; silence on an "
        "item is a finding, not a gap to be filled by assumption."
    )
    Bu.note(
        "Definitional caution: 'agentic' is a marketing term as much as a technical one. Vendors use "
        "it for prompt pipelines, retrieval loops and fully autonomous systems alike. The tier test "
        "in this report is the defence against that ambiguity."
    )
