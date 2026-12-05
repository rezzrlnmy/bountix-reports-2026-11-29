# -*- coding: utf-8 -*-
"""Table of contents + introduction."""
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph, Spacer, PageBreak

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
st_body = S("b", fontName="Helvetica", fontSize=10, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=6)
st_bullet = S("bu", parent=st_body, leftIndent=16, bulletIndent=6, spaceAfter=3)
st_small = S("sm", fontName="Helvetica", fontSize=8.6, leading=12, textColor=HexColor("#555555"), spaceAfter=4)

ELEMENTS = []

# ---------- Table of contents ----------
ELEMENTS.append(Paragraph("Table of Contents", st_h1))
toc = [
    ("Abstract", "Abstract", 1),
    ("1.", "Introduction", 1),
    ("2.", "Methodology", 1),
    ("3.", "Thematic Findings", 1),
    ("3.1", "Cluster (a): Onboarding-Acceleration Studies", 1),
    ("3.2", "Cluster (b): Context-Handoff Documentation Practices", 1),
    ("3.3", "Cluster (c): Cross-Time-Zone Pairing and Overlap Protocols", 1),
    ("3.4", "Cluster (d): Knowledge-Retention Metrics", 1),
    ("3.5", "Cluster (e): Cultural and Psychological Barriers", 1),
    ("4.", "Synthesis Table: Rituals and Measured Outcomes", 1),
    ("5.", "Gap Analysis", 1),
    ("6.", "What This Means for Engineering Leaders", 1),
    ("7.", "Annotated Bibliography (Sources S1\u2013S36)", 1),
]
for num, title, lvl in toc:
    if lvl == 1:
        ELEMENTS.append(Paragraph("%s&nbsp;&nbsp;%s" % (num, title), st_body))
    else:
        ELEMENTS.append(Paragraph("%s&nbsp;&nbsp;%s" % (num, title), st_small))
ELEMENTS.append(Spacer(1, 8))
ELEMENTS.append(Paragraph(
    "In-text citations use the source numbers S1\u2013S36 in the annotated bibliography (Section 7). "
    "Labelled estimates are marked [EST] and every figure carries a citation.", st_small))
ELEMENTS.append(PageBreak())

# ---------- 1. Introduction ----------
ELEMENTS.append(Paragraph("1. Introduction", st_h1))

ELEMENTS.append(Paragraph("1.1 Background and problem statement", st_h2))
ELEMENTS.append(Paragraph(
    "Remote-first and hybrid work models are no longer exceptional. A plurality of software engineering work is now "
    "performed by teams whose members are distributed across cities, countries, and time zones. The same structural "
    "change that widens the access to global talent also changes how knowledge flows inside a team. Where co-located "
    "teams can resolve an ambiguity in a phone call that lasts twenty minutes, distributed teams may wait a day for a "
    "handoff to be read, a recording to be watched, or a context document to be written. Over time, the cumulative "
    "effect of these delays is visible in longer onboarding cycles, fewer engineers able to work independently on "
    "critical parts of a codebase, and growing reliance on a small number of people who hold disproportionate "
    "context. This latter condition is the knowledge-concentration risk that this review treats as its third "
    "outcome variable, alongside team velocity and onboarding time.", st_body))
ELEMENTS.append(Paragraph(
    "Organizations respond by inventing rituals: pairing rotations, context-handoff documents, asynchronous video "
    "walkthroughs, and follow-the-sun pairing. These practices are widely believed to work. What is less clear is how "
    "much they work, under which conditions, and at what cost. The evidence is fragmented across human-resources "
    "research, software-engineering journals, and practitioner reports, and effective evaluation is hard because "
    "distributed teams differ in many ways at once \u2014 time zone, culture, tooling, team size, and seniority. "
    "This report does not attempt to settle a single causal claim. It synthesizes the best available evidence and "
    "reports the strength of that evidence alongside each finding.", st_body))

ELEMENTS.append(Paragraph("1.2 The four knowledge-transfer rituals under review", st_h2))
ELEMENTS.append(Paragraph(
    "The engagement brief describes structured peer-to-peer knowledge-transfer practices as the intervention of "
    "interest. The review treats four ritual types as its units of analysis:", st_body))
for t in [
    "<b>Pairing rotations</b> \u2014 deliberately pairing two engineers across time zones or teams for a defined period, so that knowledge moves through a bounded relationship rather than through an open-ended network.",
    "<b>Context-handoff documents</b> \u2014 written artifacts (onboarding issue templates, architecture decision records, runbooks, handoff notes) that carry the context a colleague needs to continue work without the previous author.",
    "<b>Asynchronous video walkthroughs</b> \u2014 recorded screen and voice explanations of architecture, code, or process, consumed on the viewer's own schedule.",
    "<b>Follow-the-sun pairing</b> \u2014 a daily handoff model in which work passes from one time zone to the next, extending the working day across the globe.",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))
ELEMENTS.append(Paragraph(
    "Each ritual is assessed against the three outcomes the brief specifies: team velocity (speed of delivery, "
    "cycle time), onboarding time (days to first productive contribution), and knowledge-concentration risk (the "
    "likelihood that a project stalls if one or two engineers are lost).", st_body))

ELEMENTS.append(Paragraph("1.3 Research questions", st_h2))
for t in [
    "How do structured knowledge-transfer rituals affect onboarding time in fully remote, multi-time-zone engineering teams?",
    "Which documentation and pairing practices measurably improve team velocity, and what effect sizes are reported?",
    "What evidence exists on knowledge concentration and retention, including bus-factor and turnover outcomes?",
    "Under what conditions do cultural and psychological barriers attenuate the benefits of these rituals?",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))

ELEMENTS.append(Paragraph("1.4 Scope and definitions", st_h2))
ELEMENTS.append(Paragraph(
    "The review covers literature from 2018 onward, in line with the engagement's acceptance criteria, on remote or "
    "distributed engineering teams. Included sources must be peer-reviewed (journals or conferences in software "
    "engineering, human-computer interaction, organization studies, or related fields) or published by a recognized "
    "industry research body, and must report empirical data, a systematic review, a case study, or a structured "
    "practitioner account. Background and definitions drawn from recognized industry research bodies are included "
    "where they clarify the mechanics of a ritual rather than report a new effect. Excluded are pre-2018 sources, "
    "purely theoretical treatments without empirical grounding, non-English publications, and sources that could "
    "not be publicly verified.", st_body))

ELEMENTS.append(Paragraph("1.5 How to read the thematic sections", st_h2))
ELEMENTS.append(Paragraph(
    "Each of the five thematic sections (Section 3) follows the same structure: a short introduction to the cluster; "
    "a set of numbered key findings, each with the sources that support it, any measured effect size, and a note on "
    "the strength of the evidence; a findings summary table; and a brief critical assessment of the cluster's "
    "studies. Section 4 presents the synthesis table, which maps each ritual to its measured outcomes across "
    "clusters. Section 5 reports the gap analysis, Section 6 the conclusions for engineering leaders, and "
    "Section 7 the annotated bibliography.", st_body))
