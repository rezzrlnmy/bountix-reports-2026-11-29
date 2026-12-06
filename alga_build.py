# -*- coding: utf-8 -*-
"""Build the Bountix PDF report."""
import os, sys
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports')
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                               PageBreak, KeepTogether, ListFlowable, ListItem)
import alga_c1, alga_c2, alga_c3, alga_refs

OUT = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmxaz10p700lqo30xo7snetl1.pdf'
PAGE_W, PAGE_H = A4
MARGIN = 1.6 * cm
USABLE = PAGE_W - 2 * MARGIN

DARK = colors.HexColor('#12324a')
ACCENT = colors.HexColor('#1f6f8b')
LIGHT = colors.HexColor('#e8eef2')
GREY = colors.HexColor('#4a4a4a')

body = ParagraphStyle('body', fontName='Helvetica', fontSize=9.4, leading=13.0,
                     alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=colors.black)
h1 = ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=15, leading=18,
                   textColor=DARK, spaceBefore=14, spaceAfter=6, keepWithNext=1)
h2 = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11, leading=14,
                   textColor=ACCENT, spaceBefore=9, spaceAfter=4, keepWithNext=1)
small = ParagraphStyle('small', fontName='Helvetica', fontSize=7.4, leading=9.2,
                      alignment=TA_LEFT, textColor=GREY)
cell = ParagraphStyle('cell', fontName='Helvetica', fontSize=6.9, leading=8.4)
cellb = ParagraphStyle('cellb', fontName='Helvetica-Bold', fontSize=6.9, leading=8.4)
ref = ParagraphStyle('ref', fontName='Helvetica', fontSize=7.6, leading=9.6,
                    alignment=TA_LEFT, spaceAfter=3.2)
title = ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=23, leading=27,
                      textColor=DARK, alignment=TA_LEFT)
subtitle = ParagraphStyle('subtitle', fontName='Helvetica', fontSize=12.5, leading=16,
                         textColor=ACCENT, alignment=TA_LEFT, spaceBefore=8)
covermeta = ParagraphStyle('covermeta', fontName='Helvetica', fontSize=9.5, leading=13,
                          textColor=colors.black)

def P(t, st=body):
    return Paragraph(t, st)

def make_table(key):
    header, rows, widths, note = alga_c1.TABLES.get(key) or alga_c2.TABLES.get(key) or alga_c3.TABLES.get(key)
    if not header:
        return []
    scale = 7.0 / sum(widths)
    cw = [w * scale * inch for w in widths]
    data = [[Paragraph(str(h), cellb) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), cell) for c in r])
    t = Table(data, colWidths=cw, repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#9fb3bf')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, LIGHT]),
        ('LEFTPADDING', (0, 0), (-1, -1), 3),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    out = [Spacer(1, 5), t]
    if note:
        out.append(Spacer(1, 2))
        out.append(Paragraph(note, small))
    return out

def insert_tables(story, sections, spec):
    """spec: list of (section_index_or_title, table_key)"""
    for i, (title_text, paras) in enumerate(sections):
        story.append(P(title_text, h1))
        for p in paras:
            story.append(P(p))
        for st_idx, key in spec:
            if st_idx == i:
                story.extend(make_table(key))
        story.append(Spacer(1, 4))

def on_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor('#b9c6ce'))
    canv.setLineWidth(0.5)
    canv.line(MARGIN, PAGE_H - 1.15 * cm, PAGE_W - MARGIN, PAGE_H - 1.15 * cm)
    canv.setFont('Helvetica', 7.2)
    canv.setFillColor(GREY)
    canv.drawString(MARGIN, PAGE_H - 1.0 * cm, 'Bountix research report | Algae-based biofuel commercialization')
    canv.drawRightString(PAGE_W - MARGIN, PAGE_H - 1.0 * cm, '2024-2027 | Heavy-duty transport and maritime')
    canv.line(MARGIN, 1.15 * cm, PAGE_W - MARGIN, 1.15 * cm)
    canv.drawString(MARGIN, 0.85 * cm, 'Prepared for Bountix order cmxaz1tg400mio30x39s2g1sd')
    canv.drawRightString(PAGE_W - MARGIN, 0.85 * cm, 'Page %d' % doc.page)
    canv.restoreState()

def first_page(canv, doc):
    canv.saveState()
    canv.setFillColor(DARK)
    canv.rect(0, PAGE_H - 3.2 * cm, PAGE_W, 3.2 * cm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont('Helvetica-Bold', 9)
    canv.drawString(MARGIN, PAGE_H - 2.0 * cm, 'BOUNTIX | RESEARCH REPORT')
    canv.setFont('Helvetica', 8)
    canv.drawString(MARGIN, PAGE_H - 2.45 * cm, 'Order cmxaz1tg400mio30x39s2g1sd | Bounty cmxaz10p700lqo30xo7snetl1')
    canv.restoreState()

story = []
story.append(Spacer(1, 2.6 * cm))
story.append(P('Algae-based biofuel commercialization pathways for heavy-duty transport and maritime shipping, 2024-2027', title))
story.append(Spacer(1, 0.35 * cm))
story.append(P('A research and policy review of technology maturity, cost, regulation, industry actors and the realistic timeline for competitive parity', subtitle))
story.append(Spacer(1, 1.1 * cm))

meta_rows = [
    ['Bounty ID', 'cmxaz10p700lqo30xo7snetl1'],
    ['Order ID', 'cmxaz1tg400mio30x39s2g1sd'],
    ['Report type', 'Research report (research-report, junior level)'],
    ['Geographic scope', 'Worldwide, with focused detail on the United States, the European Union and selected Asia-Pacific projects'],
    ['Time scope', '2024-2027 for current conditions; 2027-2045 for projections'],
    ['Evidence standard', 'Public, named sources; every cost figure cited; estimates labelled; laboratory, demonstration and commercial data separated'],
    ['Sources', '%d references, including peer-reviewed journals, national laboratory reports, regulations and strategy documents' % len(alga_refs.REFERENCES)],
    ['Status', 'Final draft for Bountix delivery'],
]
mt = Table([[Paragraph('<b>%s</b>' % a, small), Paragraph(b, small)] for a, b in meta_rows],
           colWidths=[3.6 * cm, USABLE - 3.6 * cm])
mt.setStyle(TableStyle([
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#b9c6ce')),
    ('BACKGROUND', (0, 0), (0, -1), LIGHT),
    ('LEFTPADDING', (0, 0), (-1, -1), 4),
    ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
]))
story.append(mt)
story.append(Spacer(1, 0.7 * cm))
story.append(P('This report is an independent synthesis of publicly available information. It is not investment, engineering or legal advice. Cost estimates are planning ranges, not quotations. Company descriptions reflect public announcements and should be verified before commercial reliance.', small))
story.append(PageBreak())

# Contents
story.append(P('Contents', h1))
contents = [
    '1. Executive summary',
    '2. Scope, method and evidence grading',
    '3. Technology pathways: open ponds, photobioreactors and conversion',
    '4. Production performance, resources and scale',
    '5. Cost structure, learning and trajectories',
    '6. Comparative cost of algae fuels, fossil diesel and other advanced biofuels',
    '7. Regulatory incentives and blending mandates in major markets',
    '8. Industry landscape: startups, established firms and the shift to co-products',
    '9. Adoption pathways in heavy-duty transport and maritime shipping',
    '10. Risks, barriers and failure modes',
    '11. Competitive parity timeline and scenarios',
    '12. Recommendations',
    '13. Conclusion',
    'References',
]
for c in contents:
    story.append(P(c, ParagraphStyle('toc', parent=body, leftIndent=10, spaceAfter=2.5)))
story.append(Spacer(1, 0.5 * cm))
story.append(P('Tables: 1. Algae fuel routes and current maturity. 2. Cost ranges used in this report. 3. Comparative fuel cost. 4. Selected algae fuel companies and projects. 5. Adoption conditions by segment. 6. Author estimates for algal HEFA delivered cost.', small))
story.append(PageBreak())

all_sections = []
for mod in (alga_c1, alga_c2, alga_c3):
    for t, paras in mod.SECTIONS:
        all_sections.append((t, paras))

spec = [
    (2, 'tech'),
    (4, 'cost'),
    (5, 'fuelcost'),
    (7, 'firms'),
    (8, 'sector'),
    (10, 'timeline'),
]
# indices depend on section order; insert by title match instead
title_to_idx = {t: i for i, (t, _) in enumerate(all_sections)}
spec = []
for t, k in [
    ('3. Technology pathways: open ponds, photobioreactors and conversion', 'tech'),
    ('5. Cost structure, learning and trajectories', 'cost'),
    ('6. Comparative cost of algae fuels, fossil diesel and other advanced biofuels', 'fuelcost'),
    ('8. Industry landscape: startups, established firms and the shift to co-products', 'firms'),
    ('9. Adoption pathways in heavy-duty transport and maritime shipping', 'sector'),
    ('11. Competitive parity timeline and scenarios', 'timeline'),
]:
    spec.append((title_to_idx[t], k))

insert_tables(story, all_sections, spec)

# References
story.append(PageBreak())
story.append(P('References', h1))
story.append(P('All sources are publicly reachable. Bibliographic details are given as published; URLs were accessed in the preparation of this report. Where a source is a company announcement or a trade-press summary, that is stated in the text.', small))
story.append(Spacer(1, 6))
for i, r in enumerate(alga_refs.REFERENCES, 1):
    story.append(Paragraph('%d. %s' % (i, r), ref))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                       leftMargin=MARGIN, rightMargin=MARGIN,
                       topMargin=1.55 * cm, bottomMargin=1.55 * cm,
                       title='Algae-based biofuel commercialization pathways for heavy-duty transport and maritime shipping',
                       author='Bountix research report', subject='Bounty cmxaz10p700lqo30xo7snetl1')
doc.build(story, onFirstPage=first_page, onLaterPages=on_page)
print('built', OUT, os.path.getsize(OUT))
