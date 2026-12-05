# -*- coding: utf-8 -*-
"""Abstract (~500 words)."""
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import Paragraph

def S(name, parent=None, **kw):
    from reportlab.lib.styles import getSampleStyleSheet
    base = getSampleStyleSheet()[parent] if parent else None
    return ParagraphStyle(name, parent=base, **kw)

st_abstract = S("ab", parent="Normal", fontName="Helvetica", fontSize=10,
                leading=15, alignment=TA_JUSTIFY, spaceAfter=8)

ABSTRACT = (
"Structured peer-to-peer knowledge-transfer rituals are increasingly promoted as a countermeasure to knowledge "
"silos and prolonged onboarding in fully remote, multi-time-zone engineering organizations. This literature review "
"synthesizes 36 sources published between 2018 and 2025 \u2014 18 peer-reviewed studies and 18 recognized industry "
"research bodies and conference talks \u2014 to assess how pairing rotations, context-handoff documents, "
"asynchronous video walkthroughs, and follow-the-sun pairing affect team velocity, onboarding time, and knowledge "
"concentration risk. The review follows a structured rapid-review method: a reproducible search of six bibliographic "
"databases and six industry research sources, iterative screening of titles and abstracts, full-text appraisal of "
"36 included sources, and a qualitative thematic synthesis. A PRISMA-style flow documents the selection. All figures "
"are attributed to a named source; where a number is an estimate, an industry-sourced observation, or not a peer-"
"reviewed measure, it is explicitly labelled. Sources published before 2018 were excluded, in accordance with the "
"engagement's acceptance criteria."

"The review is organized into five thematic clusters: (a) onboarding-acceleration studies, (b) context-handoff "
"documentation practices, (c) cross-time-zone pairing and overlap protocols, (d) knowledge-retention metrics "
"(bus factor and turnover), and (e) cultural and psychological barriers in multi-national teams. Across clusters, "
"the most consistent and actionable evidence concerns four practices: (i) written context-handoff artifacts "
"\u2014 onboarding issue templates, architecture decision records, and handbook-first documentation \u2014 which "
"measurably shorten the period between hire and first productive contribution; (ii) limited synchronous overlap "
"windows (roughly 3\u20136 hours daily) that concentrate pairing, decision-making, and code review; (iii) practices "
"that dilute knowledge concentration, including entropy-aware task assignment, cross-training rotations, and "
"multimodal bus-factor tracking; and (iv) asynchronous video walkthroughs, which add contextual richness but are "
"effective only when paired with written decision records."

"Effect-size reporting is sparse, heterogeneous, and predominantly cross-sectional. Where quantified, one hour of "
"additional temporal distance is associated with an 11% reduction in synchronous communication in a Fortune 100 "
"firm (Organization Science, 2024); entropy-aware, knowledge-aware task assignment reduced maintenance costs by "
"slightly over 50% in teams with medium turnover (Information and Software Technology, 2022); Atlassian's "
"distributed-work research links structured team gatherings to a 27% increase in feelings of connection among new "
"hires (2023); and overlap windows of 5\u20136 hours correlate with near-co-located effectiveness in industry "
"research (DSi Innovators, 2024; FastDolphin, 2024). Qualitative evidence consistently links documentation-first "
"cultures with faster, more scalable onboarding, and flags that recorded video and chat history decay without "
"curation, access controls, and review dates."

"Limitations are consequential and reported transparently. The evidence base is dominated by cross-sectional survey "
"and practitioner data; randomized controlled trials are absent; and the geographic skew runs toward North America "
"and Western Europe. Most studies measure time-to-productivity rather than downstream velocity, and few isolate a "
"single ritual from the concurrent practices in which it is embedded. A synthesis table maps each ritual to its "
"measured outcomes; a gap analysis identifies the priorities for future primary research; and a short conclusion "
"states what this means for engineering leaders. Every figure in the report carries a citation; every estimate is "
"labelled."
)

ELEMENTS = [Paragraph(ABSTRACT, st_abstract)]
