# -*- coding: utf-8 -*-
"""Builder: assembles the 7-part research report into a reportlab PDF."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from cmx4ruya_parts1 import P as P1
from cmx4ruya_parts2 import P as P2, col_widths, table as T2
from cmx4ruya_parts3 import P as P3
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, PageBreak)

TITLE = 'Global Carbon Credit Verification Standards and Their Effectiveness in Preventing Double-Counting Across Voluntary and Compliance Markets'
SUBTITLE = 'A comparative research report on verification frameworks, double-counting safeguards, and policy options for carbon market actors'

# ---- styles ----
S = {}
S['h1'] = ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=15, leading=19,
                         textColor=colors.HexColor('#0B3D66'), spaceAfter=2)
S['subtitle'] = ParagraphStyle('subtitle', fontName='Helvetica', fontSize=11.5, leading=15,
                         textColor=colors.HexColor('#444444'), spaceAfter=2)
S['h2'] = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=12.5, leading=15,
                         textColor=colors.HexColor('#0B3D66'), spaceBefore=14, spaceAfter=5)
S['h3'] = ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=10.5, leading=13,
                         textColor=colors.HexColor('#222222'), spaceBefore=10, spaceAfter=4)
S['p'] = ParagraphStyle('p', fontName='Helvetica', fontSize=9.5, leading=13,
                        alignment=TA_JUSTIFY, spaceAfter=6)
S['bullet'] = ParagraphStyle('bullet', parent=S['p'], leftIndent=16, bulletIndent=4, spaceAfter=4)
S['small'] = ParagraphStyle('small', parent=S['p'], fontSize=8.6, leading=11.6)
S['cite'] = ParagraphStyle('cite', parent=S['small'], leftIndent=14, firstLineIndent=-14,
                           spaceAfter=2)
S['cover_meta'] = ParagraphStyle('cover_meta', fontName='Helvetica', fontSize=8.5,
                                 leading=11, textColor=colors.HexColor('#555555'))

story = []

# ---- title page ----
story.append(Spacer(1, 20*mm))
story.append(Paragraph(TITLE, S['h1']))
story.append(Spacer(1, 5*mm))
story.append(Paragraph(SUBTITLE, S['subtitle']))
story.append(Spacer(1, 8*mm))
story.append(Paragraph(
    'Research report | Bountix pipeline order cmx4ruya202awkc2puqk6a3dr | '
    'Prepared with reportlab 5.1.0 (Python 3) | All figures attributed to public named sources; '
    'estimates are labelled.',
    S['cover_meta']))
story.append(PageBreak())

# ---- body: skip h1 + plain (used on cover) ----
all_parts = P1[3:] + P2 + P3
for item in all_parts:
    tag = item[0]
    if tag == 'h1':
        story.append(Paragraph(item[1], S['h1']))
    elif tag == 'h2':
        story.append(Paragraph(item[1], S['h2']))
    elif tag == 'h3':
        story.append(Paragraph(item[1], S['h3']))
    elif tag == 'p':
        story.append(Paragraph(item[1], S['p']))
    elif tag == 'bullet':
        story.append(Paragraph(item[1], S['bullet'], bulletText='•'))
    elif tag == 'small':
        story.append(Paragraph(item[1], S['small']))
    elif tag == 'cite':
        story.append(Paragraph(item[1], S['cite']))
    elif tag == 'table':
        t = T2
        t._argW = col_widths
        story.append(t)
    else:
        raise ValueError('unknown tag: %r' % (tag,))

# ---- page furniture ----
def on_page(canvas: Canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#B7C6D4'))
    canvas.setLineWidth(0.5)
    canvas.line(18*mm, 14*mm, 182*mm, 14*mm)
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(colors.HexColor('#666666'))
    canvas.drawString(18*mm, 10*mm, 'Global Carbon Credit Verification Standards - Research Report')
    canvas.drawRightString(182*mm, 10*mm, 'Page %d' % doc.page)
    canvas.restoreState()

class NumberedCanvas(Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []
    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()
    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.drawRightString(A4[0] - 18*mm, 10*mm, 'Page %d of %d' % (self._pageNumber, total))
            super().showPage()
        super().save()

doc = BaseDocTemplate(
    os.path.join(HERE, 'bountix_cmx4ruya202awkc2puqk6a3dr.pdf'),
    pagesize=A4,
    leftMargin=18*mm, rightMargin=18*mm,
    topMargin=18*mm, bottomMargin=18*mm,
    title=TITLE, author='Bountix research pipeline',
    subject='Carbon credit verification standards and double-counting prevention',
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='main')
doc.addPageTemplates([PageTemplate(id='all', frames=[frame], onPage=on_page)])
doc.build(story, canvasmaker=NumberedCanvas)

# ---- word count ----
def text_of(items):
    parts = []
    for item in items:
        if isinstance(item, tuple) and isinstance(item[1], str):
            parts.append(item[1])
    return ' '.join(parts)

wc1 = len(text_of(P1[3:]).split())
wc2 = len(text_of(P2).split())
wc3 = len(text_of(P3).split())
total = wc1 + wc2 + wc3
print('TITLE_PAGE_OK')
print('PATH=/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4ruya202awkc2puqk6a3dr.pdf')
print('WORD_COUNT=%d' % total)
print('PART1=%d PART2=%d PART3=%d' % (wc1, wc2, wc3))
