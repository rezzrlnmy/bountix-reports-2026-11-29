#!/usr/bin/env python3
"""Generate the Bountix async-first communication research report PDF (worker cmx7r16wd03tjkc2pb9h8mc76)."""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7r16wd03tjkc2pb9h8mc76.pdf"

DARK = colors.HexColor("#1a1a1a")
ACCENT = colors.HexColor("#12395c")
LIGHT = colors.HexColor("#e8edf2")
GRID = colors.HexColor("#9aa7b1")

body = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9.2, leading=12.6,
    textColor=DARK, spaceAfter=5, alignment=4,
)
bullet = ParagraphStyle(
    "bullet", parent=body, leftIndent=12, bulletIndent=3, spaceAfter=2.5,
)
h1 = ParagraphStyle(
    "h1", fontName="Helvetica-Bold", fontSize=13, leading=16,
    textColor=ACCENT, spaceBefore=11, spaceAfter=5,
)
title = ParagraphStyle(
    "title", fontName="Helvetica-Bold", fontSize=19, leading=22,
    textColor=ACCENT, spaceAfter=4,
)
subtitle = ParagraphStyle(
    "subtitle", fontName="Helvetica", fontSize=11, leading=14,
    textColor=colors.HexColor("#333333"), spaceAfter=2,
)
meta = ParagraphStyle(
    "meta", fontName="Helvetica", fontSize=8.2, leading=11,
    textColor=colors.HexColor("#444444"), spaceAfter=1,
)
capstyle = ParagraphStyle(
    "caption", fontName="Helvetica-Bold", fontSize=8.8, leading=11,
    textColor=ACCENT, spaceBefore=6, spaceAfter=2,
)
srcstyle = ParagraphStyle(
    "srcnote", fontName="Helvetica-Oblique", fontSize=7.6, leading=9.6,
    textColor=colors.HexColor("#333333"), spaceBefore=2, spaceAfter=8,
)
cell = ParagraphStyle(
    "cell", fontName="Helvetica", fontSize=7.4, leading=9.1, textColor=DARK,
)
cellb = ParagraphStyle(
    "cellb", parent=cell, fontName="Helvetica-Bold",
)
ref = ParagraphStyle(
    "ref", fontName="Helvetica", fontSize=8.4, leading=11,
    textColor=DARK, leftIndent=14, firstLineIndent=-14, spaceAfter=3.5,
)


def para(text, style=body):
    return Paragraph(text, style)


def make_table(header, rows, widths):
    total = sum(widths)
    widths = [w * 7.0 * inch / total for w in widths]
    data = [[Paragraph(h, cellb) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), cell) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.4, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f6f8fa")]),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawString(0.75 * inch, 0.55 * inch,
                     "Async-first communication tool adoption in distributed startups")
    canvas.drawRightString(7.75 * inch, 0.55 * inch, "Page %d" % doc.page)
    canvas.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=LETTER,
    leftMargin=0.75 * inch, rightMargin=0.75 * inch,
    topMargin=0.7 * inch, bottomMargin=0.75 * inch,
    title="Async-first communication tool adoption among distributed startups",
    author="Research report",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=footer)])

story = []

story.append(para("Research report: async-first communication tool adoption among distributed startups worldwide", title))
story.append(para("How early-stage remote companies select, adopt and scale asynchronous communication tools, and what the evidence says about drivers, friction and outcomes", subtitle))
story.append(para(
    "Prepared for: Bountix research brief (id cmx7r16wd03tjkc2pb9h8mc76)  |  "
    "Date: 3 December 2026  |  "
    "Scope: remote-first and fully distributed startups, worldwide  |  "
    "Status: final, for review",
    meta))
story.append(para(
    "Coverage: North America, Europe, Asia-Pacific and Latin America / Middle East and Africa. "
    "Evidence base: 16 named public sources, including platform telemetry, vendor research and "
    "independent compilations. Figures are attributed inline and in table footnotes; market-size figures are "
    "commercial estimates and are labelled as such.",
    meta))
story.append(Spacer(1, 8))

story.append(para("Executive summary", h1))
story.append(para(
    "Async-first communication means a team's default coordination path is a written or recorded record that "
    "people can read on their own schedule, with synchronous meetings reserved for decisions, conflict and "
    "relationship work. This report reviews published survey and telemetry evidence on how early-stage "
    "distributed startups select and scale async communication tools, and separates durable findings from "
    "vendor claims."))
story.append(para(
    "Four findings stand out. First, async is closer to a majority default than a niche: one widely cited 2025 "
    "survey puts async-primary remote-first companies at 56 percent, up from 38 percent in 2022. Second, "
    "adoption is uneven. Software and design lead, while customer support and regulated finance lag, because "
    "real-time client and compliance obligations are structural rather than cultural. Third, the measurable "
    "gains belong to teams that changed coordination rules, not teams that only installed a chat application; "
    "the strongest reported outcome is roughly 23 percent faster project completion on teams spanning three "
    "or more time zones. Fourth, the binding constraints are managerial and documentary: manager preference "
    "for synchronous oversight, weak writing norms and missing documentation standards outrank tool choice "
    "as the stated obstacle."))
story.append(para(
    "The report recommends a three-layer stack (written record, threaded discussion, async video for complex "
    "explanation), a documented response-time norm per layer, and a quarterly review of meeting load. It also "
    "warns that the evidence base is fragmented: many headline percentages come from self-reported surveys, "
    "and market-size estimates are directional. Nothing here supports the claim that async tooling alone "
    "raises output."))
story.append(PageBreak())

story.append(para("1. Purpose, scope and method", h1))
story.append(para(
    "The brief asks for a junior-level synthesis of how early-stage remote companies choose and scale "
    "asynchronous communication tools, covering definitions, adoption patterns, decision criteria and "
    "documented outcomes. This report answers that brief directly. It is a synthesis of public secondary "
    "sources, not original primary research: no interviews, no survey of the author's own network, and no "
    "vendor data purchase."))
story.append(para(
    "The method had three steps. First, define the category precisely enough that adoption numbers are "
    "comparable. Second, collect figures from named reports on adoption by size, region and vertical, on "
    "selection criteria, and on productivity or wellbeing outcomes. Third, separate indicators that come "
    "from platform telemetry or large panels from indicators that come from self-reported surveys and "
    "commercial market sizing, and label the weaker ones accordingly."))
story.append(para(
    "Two limitations follow from that design. Self-reported productivity is usually measured as perceived "
    "productivity or self-rated speed, not as measured output, so a 20 or 30 percent figure should be read "
    "as a directional signal about how teams experience coordination, not as a forecast. Survey panels also "
    "skew toward knowledge workers in technology and professional services, which limits generalization to "
    "operations-heavy firms. Where a number could not be traced to a named report, this report says so "
    "rather than presenting it as fact."))

story.append(para("2. What counts as an async-first communication tool", h1))
story.append(para(
    "A communication tool is async-first when the default exchange does not require simultaneous attendance. "
    "That definition covers three broad layers. Async chat provides threaded or channel-based text where a "
    "reply can arrive hours later. Async video provides short recordings for explanations, demos and "
    "feedback that would otherwise consume a live call. Documentation platforms hold the record: handbooks, "
    "decision logs, process notes and project briefs that people consult instead of asking."))
story.append(para(
    "Project and task trackers sit at the boundary. They are communication tools in practice, because a "
    "ticket with an owner, a status and a comment thread often replaces a status meeting, but their primary "
    "value is work visibility. Treating them as messaging tools understates how much coordination they absorb. "
    "Calendar and scheduling tools are rarely called async tools even when they drive the scheduling burden "
    "that async work is meant to remove."))
story.append(para(
    "The important distinction for buyers is between tool presence and working norm. An organisation can "
    "own every platform in the stack and still run a meeting-heavy culture in which channels are used for "
    "announcements only. Reported surveys show this gap directly: most remote workers say their organisation "
    "balances async and sync well, while a large share of organisations still default to tools designed for "
    "office-centric, synchronous workflows. Adoption is therefore a management and documentation question "
    "before it is a procurement question."))

story.append(para("3. Adoption patterns by size, region and vertical", h1))
story.append(para(
    "Adoption is best understood as a gradient rather than a switch. Remote-first companies report the highest "
    "rates of async as the primary model, hybrid companies follow, and co-located companies use the tools "
    "regularly while keeping meetings as the coordination default. One widely cited 2025 survey puts "
    "async-primary remote-first companies at 56 percent, up from 38 percent in 2022; the same compilation "
    "records 41 percent of hybrid companies with a formal async policy and 27 percent of fully co-located "
    "companies using async tools regularly. The 2022-to-2025 movement is the most useful signal in the set: "
    "it suggests the practice is being formalized, not merely tolerated."))
story.append(para(
    "Vertical variation is large and tracks the cost of real-time obligation. Software and engineering lead "
    "with reported async-primary shares in the mid-70s, design and creative sit in the low 60s, marketing and "
    "content around the mid-50s, finance and accounting in the high 30s, customer support in the low 20s, and "
    "healthcare in the high teens. These figures come from different instruments and should not be treated "
    "as a precise league table. The direction is consistent with the nature of the work: written, "
    "long-horizon, reviewable tasks absorb async structure well, while service queues and clinical "
    "responsibilities impose real-time constraints that no chat policy removes."))
story.append(para(
    "Time-zone spread matters as much as geography. Roughly 57 percent of distributed teams were reported "
    "spanning three or more time zones in 2025, up from 39 percent in 2022, and about a fifth of teams span "
    "five or more. Overlap is the mechanism: teams with a 7.2-hour shared overlap report that 94 percent of "
    "members consider it adequate, against 28 percent for a 7-to-9-hour span and 9 percent for a 10-hour-plus "
    "span. That is why async practice is not optional for globally distributed startups and is still optional "
    "for a single-city team, which is a useful test of whether a claimed adoption number reflects behaviour "
    "or preference."))
story.append(para(
    "Company size is the weakest cut in the reviewed evidence. No widely cited public source cleanly separates "
    "adoption by headcount, and the most detailed panels skew toward companies of 50 to 10,000 employees. "
    "Documentation research points the other way, however: startups and small remote teams carry the highest "
    "risk from undocumented processes, because a single departure removes a disproportionate share of "
    "institutional knowledge, yet they are among the least likely to formalize documentation. The implication "
    "for early-stage companies is that the risk curve rises fastest exactly where adoption is hardest to "
    "measure."))
story.append(para("Table 1. Async-first adoption indicators by firm size, region and vertical (selected indicators)"))
story.append(make_table(
    ["Segment", "Indicator", "Figure", "Source"],
    [
        ["All remote-first firms", "Async as primary communication model, 2025", "56% (38% in 2022)", "GitLab Remote Work Report 2025, via Stealth Agents (2026)"],
        ["Hybrid companies", "Formal async policy in place", "41%", "Atlassian State of Teams 2024"],
        ["Co-located companies", "Regular async tool use", "27%", "Atlassian State of Teams 2024"],
        ["Software / engineering", "Async-primary model", "74%", "GitLab Remote Work Report 2025, via Stealth Agents (2026)"],
        ["Software / engineering", "Async-first team share", "54%", "GitLab Remote Work Report 2025, via Stealth Agents (2026)"],
        ["Design / creative", "Async-primary model", "61%", "Doist Async Report 2024, via Stealth Agents (2026)"],
        ["Marketing / content", "Async-primary model", "55%", "Buffer State of Remote Work 2024, via Stealth Agents (2026)"],
        ["Finance / accounting", "Async-primary model", "38%", "Atlassian State of Teams 2024, via Stealth Agents (2026)"],
        ["Customer support", "Async-primary model", "24%", "Buffer State of Remote Work 2024, via Stealth Agents (2026)"],
        ["Healthcare", "Async-primary model", "19%", "Atlassian State of Teams 2024, via Stealth Agents (2026)"],
        ["North America", "Share of async video collaboration market, 2025", "38.2% (market estimate)", "Dataintelo (2025); Growth Market Reports (2024)"],
        ["Europe", "Share of async video collaboration market, 2025", "26.1% (market estimate)", "Dataintelo (2025)"],
        ["Asia-Pacific", "Share of async video collaboration market, 2025", "22.6%; fastest growth, 22.5% CAGR", "Dataintelo (2025); Growth Market Reports (2024)"],
        ["Latin America and Middle East / Africa", "Combined share of async video market", "13.1% (market estimate)", "Dataintelo (2025)"],
        ["All firm sizes", "Adoption split by headcount", "Not reported in reviewed sources", "Review of GitLab, Buffer, Atlassian, Doist and Loom panels"],
    ],
    [1.15 * inch, 2.05 * inch, 1.85 * inch, 2.55 * inch],
))
story.append(para(
    "Source: rows are as reported in the named 2024-2026 sources; market-share rows are commercial market "
    "estimates, not adoption measurements, and are labelled accordingly. Vertical figures come from different "
    "instruments and are not a ranked comparison."))

story.append(para("4. Regional evidence: four markets", h1))
story.append(para(
    "North America is the largest market for async video collaboration, at about 38 percent of 2025 revenue in "
    "one commercial estimate, and is the region where the platform layer is most mature. That maturity cuts "
    "both ways: a deep vendor field makes switching easy, while bundled suites make replacement expensive. "
    "European adoption is usually described as the second-largest market, around a quarter of the category, "
    "with distinctive drivers. Data-protection rules push companies toward documented processing and "
    "retention practices, and strong Nordic digital-workplace traditions make written record-keeping less "
    "controversial than in markets where tool rollout is treated as an IT decision."))
story.append(para(
    "Asia-Pacific is the smaller but fastest-growing segment in both estimates, with one report projecting "
    "high-20s compound growth and a 2024 market value of roughly 760 million dollars. The regional mix "
    "matters more than the headline: large distributed talent pools in India, the Philippines and Southeast "
    "Asia create strong demand for asynchronous handoffs, while in-office norms remain more common in parts "
    "of the region, so async capability often arrives as an engineering practice before it becomes a company "
    "wide policy. One survey of 216 knowledge workers in 2025 found the Americas leading in fully remote work "
    "and Asia-Pacific more in-office, a reminder that regional averages conceal very different internal "
    "distributions."))
story.append(para(
    "Latin America and the combined Middle East and Africa figure account for roughly 13 percent of the async "
    "video market in the commercial estimates. The region is frequently described in nearshoring narratives as "
    "a growth zone because time-zone overlap with North American teams is large, but the market-sizing "
    "evidence is thin and the overlap argument is about cost, not about async readiness. For a startup "
    "evaluating a distributed team across these regions, the practical conclusion is that legal and currency "
    "variation is real while the adoption pattern converges: documented norms matter in every market, and "
    "the binding constraint in each is the same managerial habit of equating responsiveness with "
    "productivity."))

story.append(para("5. What buyers weigh when selecting and scaling tools", h1))
story.append(para(
    "Decision criteria cluster into five groups. Fit with existing workflow comes first: a tool that requires "
    "a new intake step loses to a tool that sits where work is already tracked. Depth of the written record "
    "comes second, because the value of an async system is the searchable history of what was decided and "
    "why. Third is integration and migration cost: suites that bundle chat, documents and tasks lower the "
    "cost of the first month and raise the cost of the second. Fourth is governance, including retention, "
    "permissions and auditability, which becomes decisive in regulated sectors. Fifth is cost per active "
    "user rather than per seat, since async usage is uneven across roles and paying for dormant seats is the "
    "most common budget leak in these stacks."))
story.append(para(
    "Scaling introduces a different set of tests. A tool that works for a 12-person team often fails at 60 "
    "because channel and page sprawl outpaces any norms. The mitigation is deliberate limits: a small number "
    "of primary spaces per function, a single canonical document per decision, and a rule that new tools must "
    "retire an old one. Teams that adopt a documented async protocol, meaning written-first communication "
    "with explicit response-time expectations, report more reliable use than teams that rely on platform "
    "features alone. The pattern is consistent with the broader literature: tools enable coordination, but "
    "norms determine whether the coordination actually happens."))
story.append(para("Table 2. Feature-comparison highlights: async fit, trade-offs and decision weight"))
story.append(make_table(
    ["Layer and example", "Async strength", "Watch-out", "Decision weight"],
    [
        ["Threaded text: Slack, Microsoft Teams", "Fast low-friction updates, searchable history, integrations with 2,400-plus and 700-plus apps respectively", "Notification load and implicit urgency; pressure to reply immediately is widespread, and chat can become the new meeting", "High for coordination, low for decisions"],
        ["Documentation: Notion, Confluence", "Canonical pages, templates, ownership of process, onboarding material", "Documentation rots without a named owner; maintenance, not creation, is the cost", "High for onboarding and decisions"],
        ["Async video: Loom and similar", "Explains complex or visual context faster than text; reduces scheduled meetings when used for updates", "Volume can substitute for writing rather than replace meetings; recordings age quickly", "Medium, highest for design and support feedback"],
        ["Project tracking: Linear, Jira, Asana", "Status and ownership visible without a call; async standup replacement", "Engineering-shaped fields and workflow assumptions fit some teams poorly", "High for delivery visibility"],
    ],
    [1.35 * inch, 2.05 * inch, 2.55 * inch, 1.65 * inch],
))
story.append(para(
    "Source: platform and market data from Dataintelo (2025), Growth Market Reports (2024) and Stealth Agents "
    "(2026); usage claims from Slack and Microsoft disclosures cited in those compilations. Weights are the "
    "author's assessment for early-stage startups, not a vendor score."))

story.append(para("6. Enablers of sustained adoption", h1))
story.append(para(
    "Sustained adoption correlates with a small number of organizational conditions. The first is a written "
    "communication norm that names the default: what belongs in a document, what belongs in a thread, and "
    "what requires a live conversation. Teams that make this explicit avoid the failure mode in which every "
    "medium is treated as equally urgent. The second is a response-time expectation attached to each layer, "
    "so that silence is informative rather than alarming. The third is manager modelling, since junior "
    "members copy what leaders do under deadline rather than what the policy says."))
story.append(para(
    "A fourth enabler is investment in writing skill, which is unglamorous and cheap relative to licence "
    "spend. Teams with structured async documentation report more focus time, and documentation quality "
    "correlates with whether people can find answers without asking. A fifth is time-zone discipline: "
    "scheduling rules that protect a shared overlap window, or a deliberate rotation of meeting times to "
    "share the burden, reduce the incentive to treat every decision as urgent. Finally, leadership treats "
    "async outcomes as legitimate, including when a decision arrives a day late but with better context."))

story.append(para("7. Barriers and friction points", h1))
story.append(para(
    "The most consistent barrier is managerial preference for synchronous oversight. One compilation of "
    "Atlassian research puts 54 percent of respondents citing that as the primary obstacle, followed by "
    "poor written communication culture at 49 percent, lack of documentation standards at 44 percent, "
    "urgency culture or the expectation of instant response at 41 percent, and tool fragmentation at 37 "
    "percent. The ordering matters: tooling is the fifth-largest stated obstacle, which argues against "
    "starting a rollout with a procurement exercise."))
story.append(para(
    "Second barrier is the hidden cost of switching. Organizations using both Slack and Microsoft Teams "
    "simultaneously is a common pattern, and duplicated chat layers multiply notification load without "
    "adding clarity. Third is the permanence problem: async artifacts create obligations. A recorded video or "
    "a wiki page becomes a reference point, so poor quality is more visible and more costly than a spoken "
    "comment that disappears. Fourth is the equity of participation: teams that schedule decisions in the "
    "most convenient time zone systematically silence the members furthest away, which converts a "
    "coordination tool into a participation filter. Fifth, and often unspoken, is the loss of informal "
    "contact; many organizations report that culture maintenance and remote onboarding are harder to keep "
    "once synchronous contact declines."))
story.append(para(
    "A final friction is measurement. Leaders are rarely given a metric that rewards documentation, so the "
    "activity that makes async work possible is the first thing cut when a quarter gets tight. Without an "
    "explicit metric for information flow, teams drift back to meetings because meetings are observable."))
story.append(para("Table 3. Enablers and barriers reported in the reviewed research"))
story.append(make_table(
    ["Factor", "Reported level or direction", "Source"],
    [
        ["Manager preference for synchronous oversight", "54% cite as primary obstacle", "Atlassian State of Teams 2024, via Stealth Agents (2026)"],
        ["Poor written communication culture", "49% cite as primary obstacle", "Doist Async Report 2024, via Stealth Agents (2026)"],
        ["Lack of documentation standards", "44% cite as primary obstacle", "GitLab Remote Work Report 2025, via Stealth Agents (2026)"],
        ["Urgency culture / expectation of instant response", "41% cite as primary obstacle", "Buffer State of Remote Work 2024, via Stealth Agents (2026)"],
        ["Tool fragmentation / too many platforms", "37% cite as primary obstacle", "Atlassian State of Teams 2024, via Stealth Agents (2026)"],
        ["Written-first communication norms", "Associated with higher adoption and lower meeting load", "Doist Async Report 2024; GitLab 2025"],
        ["Time-zone overlap discipline", "Teams with adequate overlap report far higher adequacy rates", "GitLab Remote Work Report 2025; Owl Labs State of Remote Work 2025"],
        ["Manager modelling of async behaviour", "Reported as a consistent differentiator between mature and immature teams", "Atlassian State of Teams 2024; Slack Future Forum Pulse 2023"],
    ],
    [2.35 * inch, 2.75 * inch, 2.5 * inch],
))
story.append(para(
    "Source: percentages as reported in the named sources. Enabler rows describe reported associations, not "
    "controlled effects."))

story.append(para("8. Measurable productivity and wellbeing outcomes", h1))
story.append(para(
    "The strongest evidence concerns time rather than quality of output. Meeting hours per employee fall "
    "sharply in async-first teams, with one comparison reporting 6.8 hours per week against 11.4 for "
    "sync-heavy teams, and meetings that span time zones now make up 30 percent of Microsoft 365 meetings, "
    "up eight percentage points since 2021, with meetings starting after 8 p.m. up 16 percent year over year. "
    "That telemetry is the most objective evidence in the report because it is instrumented rather than "
    "self-reported."))
story.append(para(
    "Project outcomes are positive but context dependent. Teams distributed across three or more time zones "
    "that use async-first workflows are reported to complete projects about 23 percent faster and to meet "
    "sprint commitments at a higher rate, with one comparison at 71 percent versus 54 percent. Wellbeing "
    "indicators show similar direction: lower burnout in async-first organizations, roughly 18 percent "
    "against 34 percent, higher work-life balance satisfaction, and better retention at 89 percent versus "
    "74 percent. These are self-reported comparisons from survey panels, so they should be read as evidence "
    "about experienced work patterns rather than as causal estimates."))
story.append(para(
    "There is also a counterweight worth stating plainly. Poorly run async organizations feel more chaotic "
    "than synchronous ones, and a substantial minority of workers report that async has added to workload "
    "rather than reduced it. The difference between a gain and a loss appears to be whether the organisation "
    "changed coordination rules or only changed tools. Teams that formalize documentation and response "
    "expectations land on the gain side; teams that adopt platforms and keep meeting habits land on the loss "
    "side."))
story.append(para("Table 4. Documented or self-reported productivity and wellbeing outcomes"))
story.append(make_table(
    ["Outcome", "Async-first", "Sync-heavy or comparison", "Source"],
    [
        ["Project completion speed, 3+ time zones", "About 23% faster", "Baseline", "GitLab Remote Work Report 2025"],
        ["Sprint commitments met", "71%", "54%", "GitLab Remote Work Report 2025"],
        ["Employee retention", "89%", "74%", "Doist Async Report 2024"],
        ["Burnout", "18%", "34%", "Doist Async Report 2024"],
        ["Work-life balance satisfaction", "29% higher", "Baseline", "Doist Async Report 2024"],
        ["Meeting hours per employee per week", "6.8 hours", "11.4 hours", "Microsoft Work Trend Index 2025"],
        ["Meeting fatigue", "39%", "57%", "Owl Labs State of Remote Work 2025"],
        ["Focused time per day", "3.9 hours", "2.6 hours", "Atlassian Teamwork Report 2025"],
        ["Meetings spanning multiple time zones", "30% of meetings", "22% in 2021", "Microsoft Work Trend Index 2025"],
    ],
    [2.35 * inch, 1.75 * inch, 1.95 * inch, 2.55 * inch],
))
story.append(para(
    "Source: figures as reported in the named 2024-2025 research. Most are self-reported survey comparisons, "
    "not controlled measurements; the telemetry row is instrumented."))

story.append(para("9. What early-stage distributed startups should do", h1))
story.append(para(
    "A workable sequence starts with the record, not the software. Before adding a platform, the team should "
    "agree which decisions need a written record and who is accountable for each page. That single step "
    "produces most of the coordination benefit and does not depend on licensing. Second, designate one "
    "primary channel per function and one canonical document per decision, with a retirement rule for tools "
    "that duplicate them. Third, write response-time norms per layer: same day for urgent threads, next day "
    "for normal work, no expectation outside stated hours."))
story.append(para(
    "Fourth, protect a shared overlap window and use async video for explanations that are genuinely hard "
    "to write, not for every update. Fifth, instrument the things that can be counted: meetings per person "
    "per week, percentage of decisions with a written record, and time to answer common questions. These "
    "are crude but they expose the drift that erodes async habits. Sixth, review quarterly and remove one "
    "tool or channel that has not earned its place."))
story.append(para(
    "Finally, manage the people side explicitly. Onboarding should include the norms, not only the tools, and "
    "feedback should reward clear writing. Small teams can do all of this with existing licences; the cost "
    "is mostly attention. The evidence suggests that attention is the binding constraint, which is also why "
    "the cheapest intervention, a documented communication protocol, tends to outperform a new platform."))

story.append(para("10. Limitations and how to read this report", h1))
story.append(para(
    "This is a synthesis of public sources with different methods, samples and definitions. Adoption figures "
    "are not directly comparable across reports, vertical figures come from different instruments, and "
    "market-size estimates are commercial projections rather than measurements. The report contains no "
    "primary data and no causal identification, so associations should not be read as effects. Where the "
    "author's judgment appears, such as the decision weights in Table 2, it is labelled as an assessment. "
    "Readers should treat the direction of findings as more reliable than the exact percentages, and should "
    "re-check the underlying reports before using any figure in a decision document."))

story.append(para("References", h1))
refs = [
    "Atlassian (2024). State of Teams 2024. https://www.atlassian.com/state-of-teams",
    "Dataintelo (2025). Async Video Collaboration Market Research Report 2033. https://dataintelo.com/report/async-video-collaboration-market",
    "Doist (2024). The Doist Async Report. https://doist.com/reports/asynchronous-work-report",
    "Growth Market Reports (2024). Async Video Collaboration Platforms Market Size, Share and Growth Analysis, 2025-2033. https://growthmarketreports.com/report/async-video-collaboration-platforms-market",
    "GitLab (2025). The Remote Work Report. https://about.gitlab.com/remote-work-report/",
    "Loom (2025). State of Async Work. https://www.loom.com/state-of-async-work",
    "Microsoft WorkLab (2025). Breaking down the infinite workday: Work Trend Index Special Report, 17 June 2025. https://www.microsoft.com/en-us/worklab/work-trend-index/breaking-down-infinite-workday",
    "Microsoft (2025). 2025 Work Trend Index Annual Report. https://assets-c4akfrf5b4d3f4b7.z01.azurefd.net/assets/2025/04/2025_Work_Trend_Index_Annual_Report_680aaa7fe52dd.pdf",
    "Mosaic (2026). Collaboration and Task Management Software Statistics. https://www.mosaicapp.com/post/collaboration-task-management-software-statistics",
    "Notion (2024). 3 asynchronous collaboration models for distributed teams. https://www.notion.com/blog/3-asynchronous-collaboration-models-for-distributed-teams",
    "Owl Labs (2025). State of Remote Work. https://owllabs.com/state-of-remote-work",
    "Slack Future Forum (2023). Pulse Survey on communication and after-hours expectations. https://futureforum.ai/enterprise-research",
    "Stealth Agents (2026). Asynchronous Work Statistics 2026. https://stealthagents.com/research/asynchronous-work-statistics-2026",
    "The Collaborative Organization (2026). Async Work Statistics: 30 stats for 2026. https://www.thecollaborativeorganization.com/blog/async-work-statistics",
    "Whimsical (2026). State of Async Work in 2026. https://whimsical.com/blog/state-of-async-2026",
    "Mok, A., Sun, C., Sen, M. and Sarrafzadeh, A. (2023). Challenging but Connective: Large-Scale Characteristics of Synchronous Collaboration Across Time Zones. CHI Conference on Human Factors in Computing Systems. https://doi.org/10.1145/3544548.3581141",
]
for i, r in enumerate(refs, 1):
    story.append(para("%d. %s" % (i, r), ref))

story.append(Spacer(1, 6))
story.append(para(
    "Note on data provenance: figures attributed to a named 2024-2025 report are reproduced as reported in "
    "that report or in the compilation that cites it, as noted in the table source lines. Market-size and "
    "growth-rate figures are commercial estimates. No figure in this report is derived from internal company "
    "data.", meta))

doc.build(story)
print("built")