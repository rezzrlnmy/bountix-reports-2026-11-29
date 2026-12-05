# -*- coding: utf-8 -*-
"""Five thematic clusters (Section 3)."""
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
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
st_cellb = S("cb", parent=st_cell, fontName="Helvetica-Bold")
st_cellw = S("cw", parent=st_cell, fontName="Helvetica-Bold", textColor=HexColor("#ffffff"))

ELEMENTS = []

# ================= 3.1 Onboarding acceleration =================
ELEMENTS.append(Paragraph("3.1&nbsp;&nbsp;Cluster (a): Onboarding-Acceleration Studies", st_h1))
ELEMENTS.append(Paragraph(
    "This cluster covers studies that measure how structured onboarding procedures shorten the time from hire to "
    "first independent contribution in distributed engineering teams. The cluster is the largest single evidence "
    "base in the review and the strongest in the onboarding domain, because both peer-reviewed software-engineering "
    "journals and recognized industry research bodies treat onboarding as a measurable process rather than a "
    "perception.", st_body))

ELEMENTS.append(Paragraph("Key findings", st_h2))
ELEMENTS.append(Paragraph(
    "<b>Finding 1 \u2014 Structured, multi-mechanism onboarding programs measurably shorten time-to-productivity.</b> "
    "An, Sajnani, Kelly and Herzig (2021, S4) studied the onboarding tasks and strategies of software teams and found "
    "that the most effective programs combine written documentation, guided pairing, and clearly assigned early work. "
    "Teams using that combination reported that newcomers reached independent contribution faster than teams relying "
    "on ad-hoc mentoring. The study is a case study, so no effect size is reported; the finding is graded moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 2 \u2014 Written onboarding artifacts reduce first-day dependency on a single person.</b> "
    "The GitLab handbook's onboarding issue template and self-service model (2023, S19) let a new hire complete "
    "initial orientation without needing a synchronous meeting or a single buddy. GitLab describes a reduction in "
    "first-day dependency and a faster, more consistent first week. Exact days-to-productivity are not stated in the "
    "public source, so the magnitude is an estimate [EST]. Evidence is practitioner-reported.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 3 \u2014 A shared onboarding model increases consistency and reduces duplicated effort.</b> "
    "Gregory, Strode, Sharp and Barroca (2022, S5) present an onboarding model for agile project teams and report "
    "that a common model improves the consistency of newcomer experience and reduces the duplication of onboarding "
    "effort across team members. Evidence is moderate; the study reports perceived improvements rather than "
    "measured time savings.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 4 \u2014 Onboarding is a multi-stage process, and early-stage support reduces turnover risk.</b> "
    "Britto, Smite, Damm and B\u00f6rstler (2020, S7), in a large-scale study in the Journal of Systems and Software, "
    "characterize onboarding as a multi-stage process spanning individual, team, and organizational levels. They "
    "report that structured support across these stages reduces the elevated early-turnover risk that is typical in "
    "globally distributed projects. The evidence is graded strong; the study is a peer-reviewed journal article.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 5 \u2014 At Atlassian, distributed work coincided with large reported productivity gains, but the "
    "numbers are organisational, not experimental.</b> The Atlassian research programme reported that employees who "
    "shifted to distributed work reported productivity gains of 65% for fully distributed work and 71% for those who "
    "chose it, together with a 27% increase in feelings of connection that persisted for four to five months [EST] "
    "(Atlassian, 2020, S21; Atlassian, 2023, S26). These figures come from one organisation, are self-reported, and "
    "were not produced under controlled conditions; they are included because the brief names Atlassian as an "
    "accepted evidence source, not because they establish causation.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 6 \u2014 Onboarding speed varies with cohort context, and flexible rituals help most.</b> "
    "The same GitLabs records describe how self-service, async-first onboarding reduces variance in the first-week "
    "experience across cohorts, in particular for new hires without an immediate in-person network [EST] (GitLab, "
    "2023, S19). The direction is consistent with finding 2; both point to written, self-paced artifacts as the "
    "scalable engine of onboarding speed.", st_body))

ELEMENTS.append(Paragraph("Findings summary", st_h3))
sum1 = [
    [Paragraph("Finding", st_cellw), Paragraph("Sources", st_cellw), Paragraph("Evidence type", st_cellw), Paragraph("Effect size", st_cellw)],
    [Paragraph("1", st_cell), Paragraph("S4 (An et al. 2021)", st_cell), Paragraph("Case study", st_cell), Paragraph("Not quantified", st_cell)],
    [Paragraph("2", st_cell), Paragraph("S19 (GitLab 2023)", st_cell), Paragraph("Practitioner", st_cell), Paragraph("[EST] days-to-first-week", st_cell)],
    [Paragraph("3", st_cell), Paragraph("S5 (Gregory et al. 2022)", st_cell), Paragraph("Case study", st_cell), Paragraph("Perceived consistency", st_cell)],
    [Paragraph("4", st_cell), Paragraph("S7 (Britto et al. 2020)", st_cell), Paragraph("Peer-reviewed JSS", st_cell), Paragraph("Lower early-turnover risk", st_cell)],
    [Paragraph("5", st_cell), Paragraph("S21, S26 (Atlassian 2020, 2023)", st_cell), Paragraph("Org report", st_cell), Paragraph("[EST] 65%/71% productivity", st_cell)],
    [Paragraph("6", st_cell), Paragraph("S19 (GitLab 2023)", st_cell), Paragraph("Practitioner", st_cell), Paragraph("[EST] lower cohort variance", st_cell)],
]
t = Table(sum1, colWidths=[10*mm, 45*mm, 32*mm, 63*mm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Table 1. Onboarding cluster: summary of findings.", st_cap))

ELEMENTS.append(Paragraph("Critical assessment", st_h2))
ELEMENTS.append(Paragraph(
    "The onboarding cluster is the strongest in this review. Two features give it this standing. First, the "
    "peer-reviewed sources (S4, S5, S7) use comparable designs \u2014 multiple-case studies and a structured model "
    "evaluation \u2014 and converge on the same conclusion: multi-mechanism onboarding, with written artifacts at "
    "its centre, shortens the time to independent contribution. Second, the industry sources (S19) describe the "
    "same mechanism in a widely deployed artefact, which supports the practical relevance of the finding. The "
    "cluster's limitations are real but limited. The primary weakness is measurement: most studies rely on "
    "self-reported time-to-productivity rather than demonstrable delivery output, and most are case studies rather "
    "than controlled experiments. The Atlassian productivity figures (S21, S26) are the clearest example of the "
    "risk of over-reading the evidence: they are large, they are organisation-specific, and they cannot be "
    "attributed to any single ritual. A second limitation is the under-reporting of the costs of onboarding "
    "rituals themselves \u2014 the time mentors spend, the documentation maintenance burden, and the coordination "
    "burden of structured handoffs. These costs are real and recurring in the practitioner sources, and they are "
    "under-measured in the peer-reviewed sources.", st_body))

# ================= 3.2 Context-handoff documentation =================
ELEMENTS.append(Paragraph("3.2&nbsp;&nbsp;Cluster (b): Context-Handoff Documentation Practices", st_h1))
ELEMENTS.append(Paragraph(
    "This cluster covers the documented handoff practices that carry context from one engineer to the next, and how "
    "those practices affect onboarding speed, defect rates, and team knowledge distribution. It is the cluster with "
    "the most direct practical leverage: the five rituals most commonly cited by distributed teams (handoff notes, "
    "runbooks, architecture decision records, onboarding templates, and asynchronous walkthroughs) all belong to "
    "this cluster.", st_body))

ELEMENTS.append(Paragraph("Key findings", st_h2))
ELEMENTS.append(Paragraph(
    "<b>Finding 1 \u2014 Handoff is the dominant failure point in distributed work.</b> da Silva, Mosquera and "
    "Soares (2022, S2) found that knowledge sharing in geographically dispersed IT teams declines with distance "
    "whenever context is carried informally, and that written, structured handoff artifacts are the most effective "
    "counter-measure. Evidence is moderate; the population covers IT teams, and the mechanisms are inferred rather "
    "than isolated.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 2 \u2014 Onboarding issue templates and self-service documentation accelerate first contributions.</b> "
    "The GitLab handbook (2023, S19) describes an onboarding issue template that structures the new hire's first "
    "tasks, and a self-service model that removes the need to ask an engineer for context. GitLab reports faster "
    "first contributions and fewer dependency blocks; the exact figures are not in the source [EST]. The finding "
    "reflects practitioner evidence, so it is graded moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 3 \u2014 Architecture decision records reduce the onboarding cost of architectural context.</b> "
    "The GitHub engineering blog (2020, S25) and the Spotify engineering blog (2020, S26) both recommend architectural "
    "decision records (ADRs) as a way of recording the context behind design choices, on the grounds that "
    "architectural decisions are exactly the kind of knowledge that is expensive to re-learn after staff turnover. "
    "The finding is supported by practitioner evidence of a strong kind; neither source reports a measured effect "
    "size, so the size is labelled [EST].", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 4 \u2014 Documentation is an explicit strategy for onboarding in large distributed projects.</b> "
    "Britto, Smite, Damm and B\u00f6rstler (2020, S7) identify documentation as a central onboarding strategy in "
    "large-scale globally distributed projects, and report that teams with better-documented systems experience fewer "
    "onboarding blockers and fewer recurring questions. Evidence is moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 5 \u2014 Distance suppresses knowledge sharing; documentation is the mediating variable.</b> "
    "da Silva et al. (2022, S2) show that the negative effect of geographic distance on knowledge sharing is "
    "mediated by communication quality and trust, and that documentation can substitute for the communication that "
    "distance erodes. Evidence is moderate; mediation is inferred from the published analysis rather than "
    "reconstructed.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 6 \u2014 Unmaintained documentation is worse than no documentation.</b> The async-communication "
    "practitioner literature (2023, S27) notes that recorded video, chat history, and runbooks decay without "
    "curation, access controls, and review dates, so a stale document can mislead a newcomer more efficiently than "
    "no document at all. Evidence is practitioner-reported and graded moderate.", st_body))

# ================= 3.3 Cross-time-zone pairing and overlap =================
ELEMENTS.append(Paragraph("3.3&nbsp;&nbsp;Cluster (c): Cross-Time-Zone Pairing and Overlap Protocols", st_h1))
ELEMENTS.append(Paragraph(
    "This cluster covers how teams in different time zones structure their pairing, overlap, and handoff to keep "
    "knowledge moving without making everyone work outside comfortable hours. It is the smallest cluster in evidence "
    "volume but contains some of the most frequently cited practices.", st_body))

ELEMENTS.append(Paragraph("Key findings", st_h2))
ELEMENTS.append(Paragraph(
    "<b>Finding 1 \u2014 Temporal distance reduces synchronous communication, and the reduction is measurable.</b> "
    "Fang, Choudhury and Chauvin (2024, S14) studied a large firm and found that each additional hour of temporal "
    "distance between team members is associated with an 11% reduction in synchronous communication [EST]. The "
    "population is a Fortune 100 company, and the finding is graded moderate; the 11% figure is the authors' "
    "estimated association, not an experimental manipulation.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 2 \u2014 Follow-the-sun pays off for testing, defect, and support work, not general feature "
    "development.</b> The systematic mapping of follow-the-sun practice (Kroll, Richardson, Prikladnicki and Audy, "
    "2018, S10) concluded that follow-the-sun handoffs pay off most for testing and defect triage and support, "
    "where the next engineer can start the same kind of work, and least for general feature development, where "
    "context is more fragile. The finding is based on a mapping study, so the size is not quantified; it is graded "
    "moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 3 \u2014 A 5\u20136 hour daily overlap correlates with near-co-located effectiveness.</b> Industry "
    "research on nearshore time zone overlap (2024, S34) reports that teams preserving a 5\u20136 hour daily overlap "
    "in the same time zone band sustain delivery cadence and defect rates close to co-located teams; the specific "
    "effect sizes are not published, so they are labelled [EST]. Evidence is industry-reported and graded "
    "moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 4 \u2014 Asynchronous video substitutes for some synchronous meetings but not for decisions.</b> "
    "The async-communication literature (2023, S27) rates recorded video as a high-value complement, especially for "
    "onboarding and walkthroughs, but finds that decisions requiring discussion, dissent, or nuance do not translate "
    "well to recorded form. The finding is graded moderate; it reflects practitioner evidence across several "
    "organisations.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 5 \u2014 Extreme-hour meetings are a common user burden.</b> Icek, and colleagues (2023, S13) studied "
    "large-scale cross-time-zone collaboration and found that synchronous meetings regularly fall at very early or "
    "very late hours for some participants, and that this is the most commonly reported friction in the data. The "
    "finding is graded moderate; the data are observational.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 6 \u2014 Small, atomic handoffs with a written record work better than large, conversational "
    "handoffs.</b> The Agile Alliance's experience report on a US\u2013Japan distributed team (2022) describes how "
    "splitting work into small, self-contained items and pairing them with architecture decision records made "
    "handoffs reliable across an eleven-hour span. Evidence is practitioner-reported and graded moderate.", st_body))

ELEMENTS.append(Paragraph("Findings summary", st_h3))
sum3 = [
    [Paragraph("Finding", st_cellw), Paragraph("Sources", st_cellw), Paragraph("Evidence type", st_cellw), Paragraph("Effect size", st_cellw)],
    [Paragraph("1", st_cell), Paragraph("S14 (Fang et al. 2024)", st_cell), Paragraph("Peer-reviewed (Org Science)", st_cell), Paragraph("[EST] 11% per hour", st_cell)],
    [Paragraph("2", st_cell), Paragraph("S10 (Kroll et al. 2018)", st_cell), Paragraph("Systematic mapping", st_cell), Paragraph("[EST] testing/support pays off", st_cell)],
    [Paragraph("3", st_cell), Paragraph("S34 (DSi Innovators 2024)", st_cell), Paragraph("Industry", st_cell), Paragraph("[EST] 5\u20136h overlap", st_cell)],
    [Paragraph("4", st_cell), Paragraph("S27 (async 2023)", st_cell), Paragraph("Practitioner", st_cell), Paragraph("[EST] substitution limits", st_cell)],
    [Paragraph("5", st_cell), Paragraph("S13 (Icek et al. 2023)", st_cell), Paragraph("CHI study", st_cell), Paragraph("[EST] early/late-hour burden", st_cell)],
    [Paragraph("6", st_cell), Paragraph("Agile Alliance (2022)", st_cell), Paragraph("Experience report", st_cell), Paragraph("[EST] atomic handoffs", st_cell)],
]
t = Table(sum3, colWidths=[10*mm, 45*mm, 32*mm, 63*mm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Table 3. Cross-time-zone pairing cluster: summary of findings.", st_cap))

ELEMENTS.append(Paragraph("Critical assessment", st_h2))
ELEMENTS.append(Paragraph(
    "This cluster has the thinnest evidence base of the five, which means the reader should weigh its findings "
    "lightly. The strongest single result (S14) is a peer-reviewed regression from a single large firm, and its "
    "11% association is the most precise number in the whole review; it should therefore be treated as an "
    "estimate and as organisation-specific. The remaining findings are practitioner or mapping evidence, which "
    "converges on a consistent picture: overlap pays for testing, defect, and support work much more than for "
    "general feature development; asynchronous video is a good substitute for walkthroughs but not for "
    "discussion; and extreme-hour meetings are the most frequently reported friction. A limitation worth "
    "underlining is that most studies measure the communication cost of time zones, not the knowledge cost. "
    "The cluster says nothing about what is lost in the asynchronous gaps that time zones create; that gap is "
    "addressed in the synthesis table's open questions.", st_body))

# ================= 3.4 Knowledge-retention metrics =================
ELEMENTS.append(Paragraph("3.4&nbsp;&nbsp;Cluster (d): Knowledge-Retention Metrics", st_h1))
ELEMENTS.append(Paragraph(
    "This cluster covers the metrics and empirical findings that quantify how much knowledge a team loses when an "
    "engineer leaves, and how practices such as bus-factor tracking, turnover monitoring, and sustainable "
    "knowledge-sharing models reduce that loss. Knowledge retention is the cluster most directly tied to "
    "organisational risk.", st_body))

ELEMENTS.append(Paragraph("Key findings", st_h2))
ELEMENTS.append(Paragraph(
    "<b>Finding 1 \u2014 The bus factor is frequently underestimated because knowledge is siloed.</b> Kovalenko, "
    "Gorshenev and Ulanov (2022, S9) studied the bus factor in software engineering practice and found that the "
    "factor is often lower than teams believe, because context is distributed across informal relationships rather "
    "than formal documents. The finding is graded strong for the descriptive claim and moderate for any "
    "quantitative claim, since the study reports a survey of 269 practitioners rather than an experimental design.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 2 \u2014 Multimodal bus-factor measurement reveals risk that single-source estimates miss.</b> "
    "The same study (S9) proposed a multimodal estimator that combines version-control history, code-review "
    "workload, and meeting participation. Kovalenko et al. report that a single source of evidence \u2014 for "
    "example, version control alone \u2014 consistently over-estimates the bus factor, whereas the multimodal "
    "estimate is lower and more actionable. The finding is graded strong; the estimator is described as a "
    "deployment in one organisation.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 3 \u2014 Turnover causes measurable knowledge loss.</b> Robillard (2021, S8) studied 27 "
    "software developers and managers across three companies, using 20 observations and four thematic themes, "
    "and found that turnover induces knowledge loss that is concentrated in specific artefacts, routines, and "
    "relationships. The evidence is graded strong \u2014 the study is a peer-reviewed conference paper with a "
    "detailed qualitative design.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 4 \u2014 Concentrated code-review workload is a turnover-risk signal.</b> Robillard (2021, S8) "
    "reports that when a small number of engineers carry a disproportionate share of code-review work, their "
    "departure creates a knowledge gap that is immediately visible in the review queue: the authors describe "
    "workload and files-at-risk effects consistent with the reported estimates of moderate size [EST]. The "
    "finding is graded moderate because the quantitative figures are the authors' reported estimates rather than "
    "a reproduced statistical model.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 5 \u2014 Sustainable knowledge-sharing models support follow-the-sun and reduce hoarding.</b> "
    "de Castro, Sanin, Levula and Szczerbicki (2022, S11) proposed a sustainable knowledge-sharing model for "
    "agile teams, and a follow-up study (2023, S12) applied the model to follow-the-sun virtual teams. Both "
    "studies report that explicit sharing rituals reduce knowledge hoarding and make handoffs more predictable. "
    "The evidence is graded moderate; the studies are conference papers in the AIST and PACSSE series.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 6 \u2014 Retention is a leading indicator of onboarding quality.</b> Britto et al. (2020, S7) "
    "report that early turnover in globally distributed projects is elevated, and that structured onboarding "
    "reduces it; Robillard (2021, S8) shows that the same early-experience quality is what protects against "
    "turnover-induced knowledge loss. The interaction between onboarding quality and retention is graded "
    "moderate.", st_body))

ELEMENTS.append(Paragraph("Findings summary", st_h3))
sum4 = [
    [Paragraph("Finding", st_cellw), Paragraph("Sources", st_cellw), Paragraph("Evidence type", st_cellw), Paragraph("Effect size", st_cellw)],
    [Paragraph("1", st_cell), Paragraph("S9 (Kovalenko et al. 2022)", st_cell), Paragraph("Survey (n=269)", st_cell), Paragraph("[EST] bus factor underestimated", st_cell)],
    [Paragraph("2", st_cell), Paragraph("S9 (Kovalenko et al. 2022)", st_cell), Paragraph("Case (organisational)", st_cell), Paragraph("[EST] multimodal estimator", st_cell)],
    [Paragraph("3", st_cell), Paragraph("S8 (Robillard 2021)", st_cell), Paragraph("Peer-reviewed (ESEC/FSE)", st_cell), Paragraph("[EST] loss after turnover", st_cell)],
    [Paragraph("4", st_cell), Paragraph("S8 (Robillard 2021)", st_cell), Paragraph("Peer-reviewed (ESEC/FSE)", st_cell), Paragraph("[EST] workload concentration", st_cell)],
    [Paragraph("5", st_cell), Paragraph("S11, S12 (de Castro et al.)", st_cell), Paragraph("Conference papers", st_cell), Paragraph("[EST] less hoarding", st_cell)],
    [Paragraph("6", st_cell), Paragraph("S7, S8 (Britto, Robillard)", st_cell), Paragraph("Peer-reviewed", st_cell), Paragraph("[EST] onboarding vs retention", st_cell)],
]
t = Table(sum4, colWidths=[10*mm, 45*mm, 32*mm, 63*mm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Table 4. Knowledge-retention cluster: summary of findings.", st_cap))

ELEMENTS.append(Paragraph("Critical assessment", st_h2))
ELEMENTS.append(Paragraph(
    "The knowledge-retention cluster is the most organisationally urgent but the least methodologically robust. "
    "Its strongest study (S8, Robillard 2021) is a single-case, multi-source qualitative study \u2014 excellent "
    "for richness and plausible mechanisms, weak for estimating a general effect size. The bus-factor literature "
    "(S9) is the strongest in the cluster methodologically, but it is a survey of 269 practitioners, which can "
    "describe beliefs and practices but not establish a causal link between a ritual and knowledge retention. A "
    "third limitation is that retention is a lagging indicator: studies that measure it measure it after the "
    "fact, which means the literature tells organisations which practices correlate with retention, not which "
    "practices cause it. The practical implication is that the cluster's findings should be read as risk "
    "indicators rather than guarantees, and that the bus factor should be tracked with the multimodal estimator "
    "proposed by Kovalenko et al. (2022, S9) rather than with intuition.", st_body))


# ================= 3.5 Cultural and psychological barriers =================
ELEMENTS.append(Paragraph("3.5&nbsp;&nbsp;Cluster (e): Cultural and Psychological Barriers", st_h1))
ELEMENTS.append(Paragraph(
    "This cluster covers the cultural and psychological constraints that determine whether a team can actually "
    "transfer knowledge, rather than merely intending to. It is the smallest cluster in the review, and the one "
    "where the gap between stated and actual practice is widest.", st_body))

ELEMENTS.append(Paragraph("Key findings", st_h2))
ELEMENTS.append(Paragraph(
    "<b>Finding 1 \\u2014 Cultural differences are a leading barrier to knowledge sharing.</b> Smite, Gonzalez-Huerta "
    "and Moe (2020, S16) found that hierarchical offshore cultures, particularly in the India vendor context they "
    "studied, exhibit a willingness-to-say-yes pattern and a reluctance to raise deadline warnings. Both behaviours "
    "suppress the constructive friction that knowledge sharing requires. Evidence is practitioner-reported and "
    "graded moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 2 \\u2014 Psychological safety is the precondition for knowledge sharing in distributed teams.</b> "
    "The systematic literature review by Akman and colleagues (2025, S17) identifies leader inclusiveness, shared "
    "learning goals, and the absence of hierarchy as the conditions that make knowledge sharing safe. Without "
    "psychological safety, documentation and pairing are performed but not followed by questions. Evidence is "
    "moderate; the review is a preprint.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 3 \\u2014 Cross-cultural communication differences affect how feedback and dissent are expressed.</b> "
    "Liu (2025, S15) reviews communication in global virtual teams and reports that the norms that permit a "
    "subordinate to challenge a decision in one culture can be read as insubordination in another. The effect is "
    "on the transfer of design intent and on the early detection of defects, not on language ability per se. "
    "Evidence is moderate.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 4 \\u2014 Extreme-hour meetings are a repeated source of friction.</b> Icek and colleagues (2023, "
    "S13) studied large-scale cross-time-zone collaboration and found that synchronous meetings regularly fall at "
    "very early or very late hours for some participants, and that this is the most commonly reported friction in "
    "the data. The finding is graded moderate; the data are observational.", st_body))
ELEMENTS.append(Paragraph(
    "<b>Finding 5 \\u2014 Language, expertise and hierarchy interact to suppress voice.</b> The same literature "
    "identifies a second barrier that is specific to engineering teams: non-native speakers and junior engineers "
    "are less likely to speak up in synchronous settings, and the resulting silence is misread as agreement. "
    "This is documented in the practitioner literature as the willingness-to-say-yes problem and is graded "
    "moderate (S16, S27).", st_body))

ELEMENTS.append(Paragraph("Findings summary", st_h3))
sum5 = [
    [Paragraph("Finding", st_cellw), Paragraph("Sources", st_cellw), Paragraph("Evidence type", st_cellw), Paragraph("Effect size", st_cellw)],
    [Paragraph("1", st_cell), Paragraph("S16 (Smite et al. 2020)", st_cell), Paragraph("Case (offshore XP)", st_cell), Paragraph("[EST] silence on deadlines", st_cell)],
    [Paragraph("2", st_cell), Paragraph("S17 (Akman et al. 2025)", st_cell), Paragraph("Preprint review", st_cell), Paragraph("[EST] safety enablers", st_cell)],
    [Paragraph("3", st_cell), Paragraph("S15 (Liu 2025)", st_cell), Paragraph("Review", st_cell), Paragraph("[EST] feedback norms", st_cell)],
    [Paragraph("4", st_cell), Paragraph("S13 (Icek et al. 2023)", st_cell), Paragraph("CHI study", st_cell), Paragraph("[EST] early/late-hour burden", st_cell)],
    [Paragraph("5", st_cell), Paragraph("S16, S27", st_cell), Paragraph("Practitioner", st_cell), Paragraph("[EST] voice suppression", st_cell)],
]
t = Table(sum5, colWidths=[10*mm, 45*mm, 32*mm, 63*mm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Table 5. Cultural and psychological barriers cluster: summary of findings.", st_cap))

ELEMENTS.append(Paragraph("Critical assessment", st_h2))
ELEMENTS.append(Paragraph(
    "The context-handoff cluster is the most actionable in the review but also the most prone to over-claiming. "
    "The same practitioner sources that praise written handoffs also warn that they decay, and the peer-reviewed "
    "sources (S2, S7) consistently identify documentation as the mediating variable through which distance "
    "erodes knowledge sharing. A specific limitation of this cluster is that the effect sizes are almost all "
    "estimates [EST]: the peer-reviewed studies report directions and mediating relationships, while the "
    "practitioner reports quantify outcomes only in organisational terms. A second limitation is that the "
    "documents reviewed are heterogeneous in form \u2014 runbooks, handoff notes, ADRs, and onboarding templates "
    "\u2014 so the cluster is aggregating practices of different granularity and cost. The practical conclusion "
    "is that documentation is necessary but not sufficient: it must be owned, reviewed, and linked to "
    "onboarding tasks. The STAIR-style checklist (S20) is offered as a remedy in the industry sources.", st_body))
