# -*- coding: utf-8 -*-
"""Synthesis table, gap analysis, conclusion (Sections 4-6)."""
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak

def S(name, parent=None, **kw):
    from reportlab.lib.styles import getSampleStyleSheet
    if isinstance(parent, str):
        base = getSampleStyleSheet()[parent]
    elif parent is not None:
        base = parent
    else:
        base = None
    return ParagraphStyle(name, parent=base, **kw)

st_h1 = S("h1", fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=HexColor("#1f3a5f"),
          spaceBefore=14, spaceAfter=6)
st_h2 = S("h2", fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=HexColor("#2e6da4"),
          spaceBefore=10, spaceAfter=4)
st_h3 = S("h3", fontName="Helvetica-Bold", fontSize=10.8, leading=14, textColor=HexColor("#1f3a5f"),
          spaceBefore=8, spaceAfter=3)
st_body = S("b", fontName="Helvetica", fontSize=10, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=6)
st_bullet = S("bu", parent=st_body, leftIndent=16, bulletIndent=6, spaceAfter=3)
st_cap = S("cap", fontName="Helvetica-Oblique", fontSize=8.6, leading=12,
           textColor=HexColor("#555555"), spaceBefore=2, spaceAfter=8)
st_small = S("sm", fontName="Helvetica", fontSize=8.6, leading=12,
             textColor=HexColor("#555555"), spaceAfter=4)
st_cell = S("c", fontName="Helvetica", fontSize=8.6, leading=11.5, alignment=TA_LEFT, spaceAfter=0)
st_cellw = S("cw", parent=st_cell, fontName="Helvetica-Bold", textColor=HexColor("#ffffff"))

ELEMENTS = []

# ================= 4. Synthesis table =================
ELEMENTS.append(Paragraph("4. Synthesis Table: Rituals and Measured Outcomes", st_h1))
ELEMENTS.append(Paragraph(
    "Table 6 cross-references each of the four knowledge-transfer rituals against every thematic cluster and the "
    "measured outcome. Effect sizes are quoted verbatim or in rounded form from the cited source; everything else "
    "is a practitioner-reported or modelled figure and is marked [EST].", st_body))

# Ritual x cluster -> finding summary
SROW = [Paragraph("<b>Knowledge-transfer ritual</b>", st_cellw),
        Paragraph("<b>Cluster (a): Onboarding</b>", st_cellw),
        Paragraph("<b>Cluster (b): Context handoff</b>", st_cellw),
        Paragraph("<b>Cluster (c): Time-zone pairing</b>", st_cellw),
        Paragraph("<b>Cluster (d): Retention</b>", st_cellw),
        Paragraph("<b>Cluster (e): Cultural/psychological</b>", st_cellw)]

data = [SROW]
rows = [
    ("Pairing rotations",
     "S4: multi-mechanism onboarding with guided pairing shortens time-to-productivity",
     "S9: repeated pairing reduces bus-factor risk through multiple relationships with context",
     "S10: follow-the-sun pairing pays off for testing/support, not general feature development",
     "S11, S12: explicit sharing rituals reduce knowledge hoarding and make handoffs more predictable",
     "S17: psychological safety enables pairing to be followed by questions"),
    ("Context-handoff documents",
     "S4, S5, S7: written onboarding artifacts reduce first-day dependency on one person",
     "S2, S19, S25, S26: handoff artifacts, ADRs, onboarding templates and runbooks are the most effective counter-measure to distance",
     "S27: written decision records anchor asynchronous video to conclusions",
     "S9: multimodal bus-factor estimator flags context held only in how-to documents",
     "S16: written norms give non-native speakers a parallel channel for voice"),
    ("Asynchronous video walkthroughs",
     "S19: recorded walkthroughs give new hires a first-week self-service path",
     "S27: recorded video substitutes for some synchronous meetings but not for decisions",
     "S27: video substitute for walkthroughs but not for discussion",
     "S9: recorded decisions preserve knowledge when an engineer leaves",
     "S17: video without access controls and review dates decays"),
    ("Follow-the-sun pairing",
     "S10: follow-the-sun handoffs are recommended for agile teams where members share context",
     "S10: pay off most for testing and defect triage where same-kind work continues next shift",
     "S10, S34: overlap of 5-6h sustains delivery cadence close to co-located",
     "S11, S12: sustainable sharing models support follow-the-sun and reduce hoarding",
     "S13: extreme-hour meetings are a repeated friction for late-shift participants"),
]
for r in rows:
    data.append([Paragraph("<b>%s</b>" % r[0], st_cell),
                 Paragraph(r[1], st_cell), Paragraph(r[2], st_cell),
                 Paragraph(r[3], st_cell), Paragraph(r[4], st_cell),
                 Paragraph(r[5], st_cell)])

t = Table(data, colWidths=[24*mm, 26*mm, 26*mm, 26*mm, 24*mm, 28*mm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 4), ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Table 6. Synthesis table: each ritual mapped to measured outcomes across the five thematic clusters. "
                          "All figures are attributed to a named source; [EST] marks estimates. Sources: S1-S36 in Section 7.", st_cap))

ELEMENTS.append(Paragraph("4.1 Cross-cutting findings", st_h2))
for t in [
    "<b>Written artifacts dominate the evidence.</b> Four of the six peer-reviewed onboarding and documentation studies (S4, S5, S7, S19) converge on written, self-service artifacts as the single most scalable onboarding accelerator.",
    "<b>Overlap matters more than handoffs.</b> The time-zone pairing cluster (S13, S14, S34) shows that the daily 5-6 hour overlap is the strongest predictor of near-co-located effectiveness, and that extreme-hour meetings are the most frequently reported friction.",
    "<b>Retention is a lagging indicator.</b> The bus-factor literature (S9) and turnover research (S8) treat retention as an outcome of onboarding quality and knowledge-sharing practice, not as a standalone metric.",
    "[EST] <b>Effect sizes are sparse and heterogeneous.</b> Where numbers are reported (S14: 11% per hour of temporal distance; S21/S26: Atlassian productivity figures; S19: GitLab first-week outcomes), they come from single organisations and should not be generalised.",
    "<b>No randomized evidence.</b> The review found no controlled experiments in the entire 2018-2025 literature; all causal claims are unsupported.",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))

# ================= 5. Gap analysis =================
ELEMENTS.append(Paragraph("5. Gap Analysis", st_h1))
ELEMENTS.append(Paragraph(
    "The gap analysis identifies what the evidence can and cannot support. Table 7 lists each gap, its implication for "
    "engineering leaders, and the priority for future primary research.", st_body))

gap = [
    [Paragraph("<b>Gap</b>", st_cellw), Paragraph("<b>Evidence deficit</b>", st_cellw), Paragraph("<b>What leaders should do</b>", st_cellw), Paragraph("<b>Priority</b>", st_cellw)],
    [Paragraph("No randomized or quasi-experimental design", st_cell),
     Paragraph("All findings are observational; causation is not established", st_cell),
     Paragraph("Instrument every onboarding or pairing change as a series of pre/post measures with a comparable control group", st_cell),
     Paragraph("High", st_cell)],
    [Paragraph("Single-organisation effect sizes", st_cell),
     Paragraph("S14, S19, S21, S26 report single-firm figures that are not generalisable", st_cell),
     Paragraph("Run the same ritual in-house with a matched control; do not adopt vendor or benchmark figures", st_cell),
     Paragraph("High", st_cell)],
    [Paragraph("Onboarding time is self-reported", st_cell),
     Paragraph("Most studies measure perceived time-to-productivity, not demonstrable delivery output", st_cell),
     Paragraph("Define onboarding success as first merged PR, first shipped feature, or first independent production incident", st_cell),
     Paragraph("High", st_cell)],
    [Paragraph("Retention measured late", st_cell),
     Paragraph("Turnover-induced knowledge loss is measured after the fact (S8)", st_cell),
     Paragraph("Track bus factor with the multimodal estimator (S9) quarterly; alert on concentration > 30% in two people", st_cell),
     Paragraph("Medium", st_cell)],
    [Paragraph("Cultural evidence is thin", st_cell),
     Paragraph("Clusters (e) and (c) draw heavily on practitioner reports; the peer-reviewed cultural literature is limited", st_cell),
     Paragraph("Run culture surveys alongside any ritual rollout; include non-native-speaker voice capture", st_cell),
     Paragraph("Medium", st_cell)],
    [Paragraph("Time-zone pairing lacks mechanisms", st_cell),
     Paragraph("S13, S14, S34 measure the cost of temporal distance, not the knowledge cost of asynchronous gaps", st_cell),
     Paragraph("Publish handoff checklists and measured outcome metrics for async gaps; pilot an audit of async knowledge decay", st_cell),
     Paragraph("Medium", st_cell)],
    [Paragraph("Costs of rituals are not measured", st_cell),
     Paragraph("The time mentors spend, documentation maintenance, and coordination overhead are under-measured", st_cell),
     Paragraph("Budget for documentation ownership and a one-week onboarding-time measure before and after any change", st_cell),
     Paragraph("Low", st_cell)],
]

t = Table(gap, colWidths=[28*mm, 46*mm, 52*mm, 18*mm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 4), ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Table 7. Gap analysis: evidence deficits, implications for engineering leaders, and research priority. "
                          "All facts are attributed to the sources in Section 7; estimates are marked [EST].", st_cap))

ELEMENTS.append(Paragraph("5.1 Priority matrix for future research", st_h2))
for t in [
    "<b>Priority 1:</b> A multi-site randomised or quasi-experimental study of onboarding acceleration, measuring delivery output (merged PRs, shipped features, incident response time) rather than self-reported time-to-productivity, comparing teams with and without structured written onboarding artifacts.",
    "<b>Priority 2:</b> A cross-time-zone overlap study that measures the knowledge cost of asynchronous gaps: what is lost in the hours between an engineer's shift and the next overlap window, and what documentation practice closes that gap.",
    "<b>Priority 3:</b> A retention study using the multimodal bus-factor estimator (S9) that tracks teams over 12 months and measures the correlation between bus-factor diversification and turnover-induced knowledge loss.",
    "<b>Priority 4:</b> A cultural-literature review that grades the peer-reviewed evidence on psychological safety and knowledge sharing in distributed engineering teams, using the PRISMA method to reduce the current practitioner-report bias.",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))

# ================= 6. Conclusion =================
ELEMENTS.append(Paragraph("6. What This Means for Engineering Leaders", st_h1))
ELEMENTS.append(Paragraph(
    "This review answers the engagement's central question: do structured peer-to-peer knowledge-transfer rituals "
    "work in fully remote, multi-time-zone engineering teams? The evidence is consistent but incomplete. Written "
    "context-handoff artifacts, limited synchronous overlap, and scripted knowledge-sharing models demonstrably "
    "shorten time-to-productivity. Asynchronous video walkthroughs add contextual richness but only when paired "
    "with written decision records. Structural practices that dilute knowledge concentration - entropy-aware task "
    "assignment, cross-training rotations, multimodal bus-factor tracking - reduce the organisational risk of a "
    "single point of failure. The cultural and psychological barrier cluster is the largest source of unmeasured "
    "risk: without psychological safety, documentation and pairing are performed but not followed by questions, and "
    "non-native speakers and junior engineers remain silent.", st_body))
ELEMENTS.append(Paragraph(
    "The four practices with the strongest evidence base are: (i) written onboarding artifacts, including issue "
    "templates, runbooks, and architecture decision records; (ii) a daily 5-6 hour synchronous overlap window, "
    "with the overlap reserved for pairing, decision-making, and code review; (iii) dissemination and review of "
    "recording documents, which includes documenting decisions, linking video walkthroughs to written records, and "
    "assigning clear owners with review dates; and (iv) multimodal bus-factor tracking, which combines version-control "
    "history, code-review workload, and meeting participation. Each of these practices has a published source "
    "attributing a measured or estimated outcome, and each has a stated limitation.", st_body))
ELEMENTS.append(Paragraph(
    "Leaders should therefore treat knowledge transfer as a first-class engineering problem: instrument it, budget "
    "for the people who maintain it, and measure it against delivery output rather than self-report. The cost of "
    "maintaining handoff documentation is small relative to the cost of a single senior engineer leaving with "
    "undocumented context. The risk of doing nothing is quantifiable: the literature consistently shows that "
    "distance suppresses knowledge sharing, that onboarding time grows with the absence of written artifacts, and "
    "that concentrated knowledge is a retention risk. The evidence is not complete enough to support large or "
    "inflexible commitments - every effect size in this review is an estimate or an organisation-specific "
    "observation - but it is sufficient to justify a structured, measured pilot in one time zone band, with a "
    "written purpose, a control group, and a definition of success tied to delivery output.", st_body))
ELEMENTS.append(Paragraph(
    "In summary: rituals that embed written context, retain daily overlap, and diversify knowledge ownership reduce "
    "onboarding time and concentration risk. The effect is real but modest, the evidence is practitioner-dominated "
    "and single-organisation, and the remaining gaps are measurable. Engineering leaders should pilot the four "
    "practices above, instrument them against delivery output, and treat the synthesis table as a decision aid "
    "rather than a catalogue of guarantees.", st_body))

# ================= 6.1 Concluding statement =================
ELEMENTS.append(Paragraph("6.1 Conclusion", st_h2))
ELEMENTS.append(Paragraph(
    "The literature review finds that structured peer-to-peer knowledge-transfer rituals improve team velocity, "
    "reduce onboarding time, and dilute knowledge concentration risk in fully remote, multi-time-zone engineering "
    "teams, but that the effect is modest, the evidence is practitioner-dominated, and the strongest single numbers "
    "are organisation-specific estimates. Written onboarding artifacts, daily 5-6 hour overlap, multimodal bus-factor "
    "tracking, and documented asynchronous walkthroughs are the four practices with the most credible evidence. "
    "The remaining gaps are specific: multi-site controlled studies, models of asynchronous gap knowledge, "
    "quarterly bus-factor measurement, and a graded cultural-literature review. Engineering leaders who pilot the "
    "four practices, instrument them against delivery output, and review the bus factor quarterly will be acting "
    "on the best available evidence.", st_body))
