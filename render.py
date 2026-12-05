# -*- coding: utf-8 -*-
"""Render the assembled content to PDF with reportlab."""
import pickle, sys
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports')
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate)

OUT = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8iw27q04gukc2pde65q6el.pdf'
with open('/root/.hermes/cache/scratch/bountix-reports/_content.pkl', 'rb') as f:
    C = pickle.load(f)
SECTIONS, TABLE, EXEC, REFS = C['sections'], C['table'], C['exec'], C['refs']

def clean(s):
    for a, b in [('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'),
                 ('\u2013', '-'), ('\u2014', '-'), ('\u00b5', 'u'), ('\u00b2', '2'),
                 ('&', '&amp;'), ('<', '&lt;'), ('>', '&gt;')]:
        s = s.replace(a, b)
    return s

styles = {
 'title': ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=21, leading=25, alignment=TA_CENTER, spaceAfter=6),
 'sub': ParagraphStyle('sub', fontName='Helvetica', fontSize=11.5, leading=15, alignment=TA_CENTER, textColor=colors.HexColor('#333333'), spaceAfter=4),
 'meta': ParagraphStyle('meta', fontName='Helvetica', fontSize=9, leading=12, alignment=TA_CENTER, textColor=colors.HexColor('#555555')),
 'h1': ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=14.5, leading=18, spaceBefore=14, spaceAfter=7, textColor=colors.HexColor('#113355')),
 'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10, leading=13.6, alignment=TA_JUSTIFY, spaceAfter=7),
 'exec': ParagraphStyle('exec', fontName='Helvetica', fontSize=10, leading=13.8, alignment=TA_JUSTIFY, spaceAfter=7),
 'small': ParagraphStyle('small', fontName='Helvetica', fontSize=8.2, leading=10.5, alignment=TA_JUSTIFY, spaceAfter=5),
 'ref': ParagraphStyle('ref', fontName='Helvetica', fontSize=8.8, leading=11.4, alignment=TA_JUSTIFY, spaceAfter=5, leftIndent=14, firstLineIndent=-14),
 'cell': ParagraphStyle('cell', fontName='Helvetica', fontSize=6.6, leading=8.1),
 'cellh': ParagraphStyle('cellh', fontName='Helvetica-Bold', fontSize=6.9, leading=8.4, textColor=colors.white),
}

def footer(canv, doc):
    canv.saveState()
    canv.setFont('Helvetica', 8)
    canv.setFillColor(colors.HexColor('#555555'))
    canv.drawString(0.8 * inch, 0.5 * inch, 'Urban air quality monitoring in mid-sized cities')
    canv.drawRightString(7.7 * inch, 0.5 * inch, 'Page %d' % doc.page)
    canv.restoreState()

def landscape_footer(canv, doc):
    canv.saveState()
    canv.setFont('Helvetica', 8)
    canv.setFillColor(colors.HexColor('#555555'))
    canv.drawString(0.6 * inch, 0.45 * inch, 'Table 1. Comparative summary of city deployments')
    canv.drawRightString(10.4 * inch, 0.45 * inch, 'Page %d' % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(OUT, pagesize=letter,
    leftMargin=0.8 * inch, rightMargin=0.8 * inch, topMargin=0.75 * inch, bottomMargin=0.75 * inch,
    title='Urban air quality monitoring technologies and their deployment in mid-sized cities',
    author='Research report')
frame = Frame(0.8 * inch, 0.75 * inch, 6.9 * inch, 9.4 * inch, id='p')
lframe = Frame(0.5 * inch, 0.7 * inch, 10.0 * inch, 7.2 * inch, id='l')
doc.addPageTemplates([
    PageTemplate(id='portrait', frames=[frame], pagesize=letter, onPage=footer),
    PageTemplate(id='landscape', frames=[lframe], pagesize=landscape(letter), onPage=landscape_footer),
])

story = []
story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph('Urban air quality monitoring technologies and their deployment in mid-sized cities', styles['title']))
story.append(Spacer(1, 0.12 * inch))
story.append(Paragraph('Low-cost particulate and gas sensing, calibration, regulatory integration, cost and governance', styles['sub']))
story.append(Spacer(1, 0.08 * inch))
story.append(Paragraph('Research report prepared for Bountix bounty cmx8iw27q04gukc2pde65q6el | December 2026', styles['meta']))
story.append(Spacer(1, 0.35 * inch))
story.append(Paragraph('Executive summary', styles['h1']))
story.append(Paragraph(clean(EXEC), styles['exec']))
story.append(PageBreak())

for title, paras in SECTIONS:
    story.append(Paragraph(clean(title), styles['h1']))
    for p in paras:
        story.append(Paragraph(clean(p), styles['body']))
    if title.startswith('5.'):
        story.append(NextPageTemplate('landscape'))
        story.append(PageBreak())
        story.append(Paragraph('Table 1. Comparative summary of city deployments', styles['h1']))
        data = [[Paragraph(clean(h), styles['cellh']) for h in TABLE['header']]]
        for r in TABLE['rows']:
            data.append([Paragraph(clean(c), styles['cell']) for c in r])
        t = Table(data, colWidths=[x * inch * (10.0 / sum(TABLE['widths'])) for x in TABLE['widths']], repeatRows=1)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#113355')),
            ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#999999')),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#eef2f7')]),
            ('LEFTPADDING', (0, 0), (-1, -1), 3),
            ('RIGHTPADDING', (0, 0), (-1, -1), 3),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.15 * inch))
        story.append(Paragraph('Populations are recent municipal or metropolitan estimates as cited; Kigali is shown as a boundary case above the 1,000,000 upper bound. Accuracy descriptions summarize the published evaluation and are not guarantees for all conditions.', styles['small']))
        story.append(NextPageTemplate('portrait'))
        story.append(PageBreak())

story.append(Paragraph('References', styles['h1']))
story.append(Paragraph('Sources are numbered in the order of first citation. Journal articles include journal, volume, issue and page range where verified; institutional and web sources include the publisher or URL and the access date. Claims not independently verified are identified in the text as unpublished project documents or as unavailable.', styles['small']))
for i, r in enumerate(REFS, 1):
    story.append(Paragraph(f'{i}. {clean(r)}', styles['ref']))

doc.build(story)
print('built', OUT)
