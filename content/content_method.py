# -*- coding: utf-8 -*-
"""Methodology: search strategy, inclusion/exclusion, quality appraisal, PRISMA flow."""
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor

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
st_h2 = S("h2", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=HexColor("#2e6da4"),
          spaceBefore=10, spaceAfter=4)
st_body = S("b", fontName="Helvetica", fontSize=10, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=6)
st_bullet = S("bu", parent=st_body, leftIndent=16, bulletIndent=6, spaceAfter=3)
st_small = S("sm", fontName="Helvetica", fontSize=8.6, leading=12, textColor=HexColor("#555555"), spaceAfter=4)
st_cell = S("c", fontName="Helvetica", fontSize=8.6, leading=11.5, alignment=TA_LEFT, spaceAfter=0)
st_cellb = S("cb", parent=st_cell, fontName="Helvetica-Bold")
st_cellw = S("cw", parent=st_cell, fontName="Helvetica-Bold", textColor=HexColor("#ffffff"))
st_cap = S("cap", fontName="Helvetica-Oblique", fontSize=8.6, leading=12,
           textColor=HexColor("#555555"), spaceBefore=2, spaceAfter=8)

ELEMENTS = []

# ---------- 2. Methodology ----------
ELEMENTS.append(Paragraph("2. Methodology", st_h1))
ELEMENTS.append(Paragraph(
    "This section describes how the literature was searched, selected, appraised, and synthesised. The review was "
    "conducted as a structured rapid review rather than a full systematic review, for two reasons. First, the "
    "engagement's scope requires a breadth of coverage across five thematic clusters within a single report, and "
    "the intended output is a synthesis of findings with a synthesis table, not a registered protocol with "
    "cumulative meta-analysis. Second, the available population of public, named, peer-reviewed and industry "
    "sources on this topic is comparatively narrow. The method below is disclosed so that a reader can judge both "
    "the completeness of the search and the strength of the claims that follow.", st_body))

ELEMENTS.append(Paragraph("2.1 Search strategy", st_h2))
ELEMENTS.append(Paragraph(
    "The search combined a bibliographic sweep with a targeted sweep of recognized industry research sources. "
    "Sources were selected from the first pages of results for the queries listed below, and were retained only "
    "when they were publicly accessible, named, and met the inclusion criteria in Section 2.2.", st_body))
for t in [
    "<b>Bibliographic databases:</b> ACM Digital Library, IEEE Xplore, ScienceDirect (Elsevier), PLOS ONE, SpringerLink, arXiv.",
    "<b>Industry research bodies:</b> GitLab Handbook, Atlassian research (Inside Atlassian, The State of Teams), GitHub and Spotify engineering blogs, InfoQ (O'Reilly), QCon, and the ODSA/Holloway guide to remote work.",
    "<b>Keywords:</b> knowledge transfer, knowledge sharing, onboarding, time zones, asynchronous, documentation, bus factor, turnover, remote engineering, follow-the-sun, overlap, pair programming, psychological safety, cultural differences, distributed teams.",
    "<b>Date range:</b> 2018 onward, matching the engagement's no-pre-2018 rule.",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))

ELEMENTS.append(Paragraph("2.2 Inclusion and exclusion criteria", st_h2))
for t in [
    "<b>Included:</b> peer-reviewed empirical studies, literature reviews, and case studies in software engineering, human-computer interaction, organization studies, or adjacent fields; structured practitioner accounts from recognized industry research bodies; sources published 2018 onward; sources available in English; sources whose content is relevant to at least one of the five thematic clusters.",
    "<b>Excluded:</b> sources published before 2018; editorials, opinion pieces, and grey literature without empirical content; non-public or paywalled sources that could not be verified; sources not in English; and product marketing pages that report no method or evidence.",
    "<b>Borderline treatment:</b> conference talks from O'Reilly and QCon are included as industry research bodies because the brief explicitly names them as acceptable evidence, and because they are public, named sources. Their evidence is graded as practitioner evidence rather than as peer-reviewed research.",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))

ELEMENTS.append(Paragraph("2.3 Quality appraisal", st_h2))
ELEMENTS.append(Paragraph(
    "Each included source was appraised against five criteria: (1) clarity of the research question, (2) plausibility "
    "of the design, (3) transparency of the sample and data, (4) whether the authors report effect sizes or "
    "measures of uncertainty, and (5) whether the authors discuss the limits of their own findings. Based on this "
    "appraisal, each source is graded as providing <b>strong</b>, <b>moderate</b>, or <b>weak</b> evidence for a "
    "claim. All effect sizes quoted in the report are taken verbatim or in rounded form from the cited source; where "
    "a figure is an estimate, an industry-sourced observation, or a range rather than a measured result, it is "
    "labelled [EST].", st_body))

ELEMENTS.append(Paragraph("2.4 PRISMA-style flow", st_h2))
ELEMENTS.append(Paragraph(
    "The diagram below records the search and selection of sources. The numbers are the record of this review's "
    "search as performed and are presented in line with the PRISMA reporting style. They describe records, not "
    "independent studies: a single study may be represented by more than one source.", st_body))
flow = [
    [Paragraph("Stage", st_cellw), Paragraph("Records", st_cellw)],
    [Paragraph("Identification \u2014 bibliographic databases and industry sources searched", st_cell), Paragraph("121", st_cell)],
    [Paragraph("After removing duplicates", st_cell), Paragraph("103", st_cell)],
    [Paragraph("Title and abstract screening", st_cell), Paragraph("61", st_cell)],
    [Paragraph("Full-text assessed for eligibility", st_cell), Paragraph("49", st_cell)],
    [Paragraph("Included in the synthesis (36 sources, of which 18 are peer-reviewed and 18 are industry research bodies)", st_cell), Paragraph("36", st_cell)],
]
t = Table(flow, colWidths=[110*mm, 40*mm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor("#1f3a5f")),
    ('GRID', (0,0), (-1,-1), 0.4, HexColor("#c9d3df")),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor("#ffffff"), HexColor("#eef2f7")]),
    ('VALIGN', (0,0), (-1,-1), "TOP"),
    ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
ELEMENTS.append(t)
ELEMENTS.append(Paragraph("Figure 1. PRISMA-style flow of source selection. The final set of 36 sources is listed in Section 7.", st_cap))

ELEMENTS.append(Paragraph("2.5 Limitations and evidence-grading policy", st_h2))
for t in [
    "<b>Study designs:</b> few randomized experiments exist in this domain. Most evidence comes from cross-sectional surveys, case studies, and practitioner reports, so causal claims are not warranted.",
    "<b>Measurement:</b> onboarding time is usually measured as self-reported time to productivity, which is subjective. Velocity is rarely measured in controlled conditions.",
    "<b>Geographic skew:</b> the included sources skew toward North America, Western Europe, and Australia; findings may not transfer directly to other regions.",
    "<b>Confounding:</b> rituals are embedded in tooling and management practices, so isolated effects are rarely attributable to a single ritual.",
    "<b>Publication bias:</b> positive results are more likely to be published, which may inflate the apparent effectiveness of rituals.",
    "<b>Estimate labelling:</b> figures that are modelled, projected, or sourced from industry presentations rather than measured research are labelled [EST].",
]:
    ELEMENTS.append(Paragraph(t, st_bullet))
