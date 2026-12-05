# -*- coding: utf-8 -*-
"""Build the Bountix circular-economy food-retail research report PDF."""
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Flowable, NextPageTemplate, KeepTogether,
)

from tables import TABLES

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "bountix_cmx886h9d047vkc2po73bu2yc.pdf")

PAGE_W, PAGE_H = A4
ML = MR = 1.35 * cm
MT = 1.75 * cm
MB = 1.5 * cm
AVAIL = PAGE_W - ML - MR

INK = colors.HexColor("#1b1f1e")
MUTED = colors.HexColor("#55615f")
RULE = colors.HexColor("#c9d1cf")
ACCENT = colors.HexColor("#1f6f5c")
ACCENT2 = colors.HexColor("#a8492a")
LIGHT = colors.HexColor("#e9f0ec")
GRID = colors.HexColor("#c9d1cf")
ZEBRA = colors.HexColor("#f6f9f7")

BODY_SIZE = 8.2
BODY_LEAD = 10.6
TABLE_SIZE = 6.4
TABLE_LEAD = 7.7

ss = {}
ss['title'] = ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=27, leading=31,
                            textColor=INK, alignment=TA_LEFT, spaceAfter=8)
ss['subtitle'] = ParagraphStyle('subtitle', fontName='Helvetica', fontSize=13.5, leading=17,
                               textColor=MUTED, alignment=TA_LEFT, spaceAfter=6)
ss['kicker'] = ParagraphStyle('kicker', fontName='Helvetica-Bold', fontSize=8.5, leading=11,
                             textColor=ACCENT, alignment=TA_LEFT, spaceAfter=4)
ss['h1'] = ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=16.5, leading=20,
                         textColor=INK, spaceBefore=10, spaceAfter=7, keepWithNext=1)
ss['h2'] = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11.8, leading=14.5,
                         textColor=INK, spaceBefore=8, spaceAfter=4, keepWithNext=1)
ss['body'] = ParagraphStyle('body', fontName='Helvetica', fontSize=BODY_SIZE, leading=BODY_LEAD,
                           textColor=INK, alignment=TA_JUSTIFY, spaceAfter=5.5)
ss['caption'] = ParagraphStyle('caption', fontName='Helvetica-Bold', fontSize=8.6, leading=11,
                              textColor=INK, spaceBefore=8, spaceAfter=3, keepWithNext=1)
ss['source'] = ParagraphStyle('source', fontName='Helvetica-Oblique', fontSize=7.2, leading=9.2,
                             textColor=MUTED, spaceAfter=2)
ss['note'] = ParagraphStyle('note', fontName='Helvetica-Oblique', fontSize=7.0, leading=9.0,
                           textColor=MUTED, spaceAfter=8)
ss['th'] = ParagraphStyle('th', fontName='Helvetica-Bold', fontSize=7.1, leading=8.6,
                         textColor=INK)
ss['tc'] = ParagraphStyle('tc', fontName='Helvetica', fontSize=TABLE_SIZE, leading=TABLE_LEAD,
                         textColor=INK)
ss['ref'] = ParagraphStyle('ref', fontName='Helvetica', fontSize=8.0, leading=10.3,
                          textColor=INK, alignment=TA_LEFT, leftIndent=14, firstLineIndent=-14,
                          spaceAfter=4.5)
ss['cover_meta'] = ParagraphStyle('cover_meta', fontName='Helvetica', fontSize=9.5, leading=13,
                                 textColor=INK)
ss['cover_small'] = ParagraphStyle('cover_small', fontName='Helvetica', fontSize=8.2, leading=11,
                                  textColor=MUTED)


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


# ---------------------------------------------------------------- figures
class FigBase(Flowable):
    def __init__(self, w, h):
        Flowable.__init__(self)
        self.width = w
        self.height = h

    def wrap(self, aW, aH):
        return (self.width, self.height)


def _title(c, text, w, h):
    c.setFont('Helvetica-Bold', 9.2)
    c.setFillColor(INK)
    c.drawString(0, h - 16, text)


class Fig1(FigBase):
    """Global food waste by destination, 2022 (Mt)."""
    def __init__(self):
        FigBase.__init__(self, AVAIL, 215)
        self._figh = 235

    def draw(self):
        c = self.canv
        data = [('Households', 631, ACCENT), ('Food service', 290, colors.HexColor('#4f9a86')),
                ('Retail', 131, ACCENT2)]
        base_x, base_y, max_h, top = 78, 46, 150, 190
        scale = max_h / 680.0
        for i, (label, val, col) in enumerate(data):
            x = base_x + i * 118
            h = val * scale
            c.setFillColor(col)
            c.rect(x, base_y, 62, h, stroke=0, fill=1)
            c.setFillColor(INK)
            c.setFont('Helvetica-Bold', 8.6)
            c.drawCentredString(x + 31, base_y + h + 6, f'{val:,}')
            c.setFont('Helvetica', 8)
            c.setFillColor(MUTED)
            c.drawCentredString(x + 31, base_y - 14, label)
        c.setStrokeColor(RULE)
        c.setLineWidth(0.8)
        c.line(base_x - 14, base_y, base_x + 340, base_y)
        c.setFillColor(MUTED)
        c.setFont('Helvetica-Oblique', 7.2)


class Fig2(FigBase):
    """Change against named baseline, selected operators (%)."""
    def __init__(self):
        FigBase.__init__(self, AVAIL, 270)
        self._figh = 300

    def draw(self):
        c = self.canv
        rows = [
            ('Tesco total food waste vs 2016/17 (2021/22)', -45.0),
            ('Aeon intensity vs FY2020 (FY2024)', -29.1),
            ('Ahold Delhaize intensity vs 2016 (2025)', -39.1),
            ('Kroger cumulative store waste vs 2017 (2024)', -20.0),
            ('Walmart FLW intensity vs 2016 (2025)', -3.45),
        ]
        zero_x, left_x, scale = 300, 300, 3.4
        c.setStrokeColor(RULE)
        c.setLineWidth(1.0)
        c.line(zero_x, 34, zero_x, 260)
        y = 238
        for label, val in rows:
            c.setFillColor(INK)
            c.setFont('Helvetica', 7.3)
            c.drawString(0, y + 2, label)
            w = -val * scale
            c.setFillColor(ACCENT if abs(val) > 20 else colors.HexColor('#7fae9f'))
            c.rect(zero_x - w, y - 6, w, 11, stroke=0, fill=1)
            c.setFillColor(INK)
            c.setFont('Helvetica-Bold', 7.6)
            c.drawRightString(zero_x - w - 4, y + 1, f'{val:g}%')
            y -= 42
        c.setFillColor(MUTED)
        c.setFont('Helvetica-Oblique', 7.1)


class Fig3(FigBase):
    """Maturity matrix by case and category."""
    def __init__(self):
        FigBase.__init__(self, AVAIL, 290)
        self._figh = 350

    def draw(self):
        c = self.canv
        cases = ['Tesco', "Sainsbury's", 'Carrefour', 'Ahold Delh.', 'Kroger', 'Walmart',
                 'Woolworths', 'Aeon', 'Aldi/Ocado', 'Too Good To Go']
        cats = ['Packaging', 'Diversion', 'Loop closure', 'Consumer']
        grid = [
            ['NR', '3', '2', 'NR'],
            ['NR', '3', '2', 'NR'],
            ['NR', '3', '2', 'NR'],
            ['NR', '3', 'NR', 'NR'],
            ['NR', '3', '2', 'NR'],
            ['2', '3', '2', 'NR'],
            ['3', '3', '3', '3'],
            ['NR', '2', '2', 'NR'],
            ['3', 'NR', 'NR', '2'],
            ['NR', '3', 'NR', '3'],
        ]
        cmap = {'NR': colors.HexColor('#e3e3e3'), '0': colors.HexColor('#f2f5f3'),
                '1': colors.HexColor('#cfe3d9'), '2': colors.HexColor('#9cc4b3'),
                '3': colors.HexColor('#4f9a86'), '4': colors.HexColor('#1f6f5c')}
        x0, y0 = 122, 300
        colw, rowh = 78, 27
        c.setFont('Helvetica-Bold', 7.0)
        c.setFillColor(MUTED)
        for j, cat in enumerate(cats):
            c.drawCentredString(x0 + j * colw + colw / 2, y0 + 16, cat)
        c.setFont('Helvetica-Bold', 7.0)
        c.drawString(0, y0 + 16, 'Case')
        for i, row in enumerate(grid):
            y = y0 - i * rowh
            c.setFont('Helvetica', 7.2)
            c.setFillColor(INK)
            c.drawString(0, y + 8, cases[i])
            for j, v in enumerate(row):
                x = x0 + j * colw
                c.setFillColor(cmap.get(v, colors.white))
                c.rect(x, y, colw - 2, rowh - 4, stroke=0, fill=1)
                c.setStrokeColor(colors.white)
                c.setLineWidth(1.2)
                c.rect(x, y, colw - 2, rowh - 4, stroke=1, fill=0)
                c.setFillColor(colors.white if v in ('3', '4') else INK)
                c.setFont('Helvetica-Bold', 8)
                c.drawCentredString(x + (colw - 2) / 2, y + 7, v)
        c.setFillColor(MUTED)
        c.setFont('Helvetica-Oblique', 6.9)


class Fig4(FigBase):
    """Barrier frequency across coded cases."""
    def __init__(self):
        FigBase.__init__(self, AVAIL, 270)
        self._figh = 300

    def draw(self):
        c = self.canv
        rows = [
            ('Data and measurement', 9),
            ('Consumer behaviour and convenience', 5),
            ('Cost and pilot funding', 4),
            ('Infrastructure and logistics', 4),
            ('Fragmented systems and standards', 4),
            ('Governance and ownership', 3),
            ('Skills and store workload', 3),
            ('Supplier coordination', 2),
        ]
        maxv = 9
        y = 250
        for label, v in rows:
            c.setFont('Helvetica', 7.6)
            c.setFillColor(INK)
            c.drawString(0, y + 2, label)
            w = (v / float(maxv)) * 290
            c.setFillColor(ACCENT2 if v >= 4 else colors.HexColor('#c98a72'))
            c.rect(250, y - 2, w, 12, stroke=0, fill=1)
            c.setFillColor(INK)
            c.setFont('Helvetica-Bold', 7.8)
            c.drawString(250 + w + 5, y, f'{v}')
            y -= 31
        c.setFillColor(MUTED)
        c.setFont('Helvetica-Oblique', 7.0)


class Fig5(FigBase):
    """Policy timeline, vertical."""
    def __init__(self):
        FigBase.__init__(self, AVAIL, 290)
        self._figh = 360

    def draw(self):
        c = self.canv
        items = [
            ('2016', 'France bans destruction of edible unsold food; donation conventions required'),
            ('2017', 'Australia sets a halving target for 2030 against 2017'),
            ('2019', 'Japan Act No. 19 creates reporting and verification above 100 t/yr'),
            ('2023', 'GS1 Japan pilotes dynamic pricing with GS1 DataMatrix at POS'),
            ('2025', 'EU PPWR enters into force; Aldi-Ocado refill trial ends'),
            ('2026', 'EU PPWR applies; deposit-return systems due unless rates qualify'),
            ('2029', 'Deposit-return systems for single-use beverage containers'),
            ('2030', 'EU reuse, recycled-content and recycling targets; Australia and Japan targets'),
            ('2035', 'EU packaging recycling target of 75%'),
            ('2040', 'EU 40% beverage reusable and 65% other-plastic recycled content'),
        ]
        x = 62
        top = 318
        step = 30
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.4)
        c.line(x, top - step * len(items), x, top + 8)
        for i, (year, text) in enumerate(items):
            y = top - i * step
            c.setFillColor(ACCENT if i not in (4, 5) else ACCENT2)
            c.circle(x, y, 4.2, stroke=0, fill=1)
            c.setFillColor(INK)
            c.setFont('Helvetica-Bold', 7.6)
            c.drawRightString(x - 9, y - 2.5, year)
            c.setFont('Helvetica', 7.3)
            c.drawString(x + 10, y - 2.5, text)
        c.setFillColor(MUTED)
        c.setFont('Helvetica-Oblique', 6.9)


FIGURES = {'fig1': Fig1, 'fig2': Fig2, 'fig3': Fig3, 'fig4': Fig4, 'fig5': Fig5}
FIG_CAPTIONS = {
    'fig1': 'Figure 1. Global food waste by destination, 2022 (million tonnes). Source: UNEP (2024); FAO (2019).',
    'fig2': 'Figure 2. Change against named baseline, selected cases (%). Sources: Tesco 2026; Aeon 2025; Ahold Delhaize 2025; Kroger 2025; Walmart 2026.',
    'fig3': 'Figure 3. Maturity by case and category (0-4; NR = not rated). Source: author\'s coding of Table 1 disclosures.',
    'fig4': 'Figure 4. Frequency of scaling barriers across coded cases. Source: author\'s coding; counts are case appearances.',
    'fig5': 'Figure 5. Food-waste and packaging policy timeline, 2016-2040. Sources: Loi n° 2016-138; National Food Waste Strategy; Japan Act No. 19; GS1 Japan (2023); Regulation (EU) 2025/40.',
}




# ---------------------------------------------------------------- page furniture
def cover_page(canv, doc):
    canv.saveState()
    canv.setFillColor(ACCENT)
    canv.rect(0, PAGE_H - 0.55 * cm, PAGE_W, 0.55 * cm, stroke=0, fill=1)
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.8)
    canv.line(ML, 2.0 * cm, PAGE_W - MR, 2.0 * cm)
    canv.setFont('Helvetica', 7.6)
    canv.setFillColor(MUTED)
    canv.drawString(ML, 1.55 * cm, 'Bountix order cmx886h9d047vkc2po73bu2yc  |  Research report  |  December 2026')
    canv.restoreState()


def body_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.6)
    canv.line(ML, PAGE_H - 1.35 * cm, PAGE_W - MR, PAGE_H - 1.35 * cm)
    canv.setFont('Helvetica', 7.2)
    canv.setFillColor(MUTED)
    canv.drawString(ML, PAGE_H - 1.15 * cm, 'Circular economy in global food retail')
    canv.drawRightString(PAGE_W - MR, PAGE_H - 1.15 * cm, 'Bountix  |  cmx886h9d047vkc2po73bu2yc')
    canv.line(ML, 1.45 * cm, PAGE_W - MR, 1.45 * cm)
    canv.setFont('Helvetica', 7.4)
    canv.drawString(ML, 1.12 * cm, 'Evidence review of documented initiatives, 2019-2026')
    canv.drawRightString(PAGE_W - MR, 1.12 * cm, f'Page {canv.getPageNumber()}')
    canv.restoreState()


# ---------------------------------------------------------------- document
def make_table(key):
    d = TABLES[key]
    head = [Paragraph(esc(h), ss['th']) for h in d['header']]
    rows = [[Paragraph(esc(cell), ss['tc']) for cell in row] for row in d['rows']]
    data = [head] + rows
    t = Table(data, colWidths=[w * cm for w in d['widths']], repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), LIGHT),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.4, GRID),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, ZEBRA]),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    return [
        Paragraph(esc(d['caption']), ss['caption']),
        t,
        Spacer(1, 3),
        Paragraph(esc(d['source']), ss['source']),
        Paragraph(esc(d['note']), ss['note']),
    ]


def load_content():
    parts = []
    for i in range(1, 7):
        with open(os.path.join(BASE, f'content_0{i}.txt'), encoding='utf-8') as f:
            parts.append(f.read())
    return '\n'.join(parts)


def story():
    s = []
    # cover
    s.append(Spacer(1, 3.0 * cm))
    s.append(Paragraph('BOUNTIX RESEARCH REPORT', ss['kicker']))
    s.append(Table([['']], colWidths=[AVAIL], rowHeights=[2.2], style=TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), ACCENT), ('LINEBELOW', (0, 0), (-1, -1), 0, ACCENT),
    ])))
    s.append(Spacer(1, 0.55 * cm))
    s.append(Paragraph('Circular Economy in Global Food Retail', ss['title']))
    s.append(Paragraph(
        'Packaging circularity, food-waste diversion, supply-chain loop closure and consumer engagement: '
        'evidence from nine operators across seven markets, 2019-2026', ss['subtitle']))
    s.append(Spacer(1, 0.8 * cm))
    meta = [[Paragraph('<b>Report type</b>', ss['cover_meta']), Paragraph('Cited research report with original tables and figures', ss['cover_meta'])],
            [Paragraph('<b>Evidence base</b>', ss['cover_meta']), Paragraph('45 references, nine operator cases, five figures, ten tables', ss['cover_meta'])],
            [Paragraph('<b>Regions</b>', ss['cover_meta']), Paragraph('United Kingdom, France, Netherlands, Germany, United States, Australia, Japan', ss['cover_meta'])],
            [Paragraph('<b>Purpose</b>', ss['cover_meta']), Paragraph('Assess documented maturity, measured impact, scaling barriers and data gaps', ss['cover_meta'])]]
    mt = Table(meta, colWidths=[3.6 * cm, AVAIL - 3.6 * cm])
    mt.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LINEBELOW', (0, 0), (-1, -2), 0.4, RULE),
    ]))
    s.append(mt)
    s.append(Spacer(1, 1.0 * cm))
    glance = [[Paragraph('<b>9</b><br/>operators or groups', ss['cover_small']),
               Paragraph('<b>7</b><br/>operating markets', ss['cover_small']),
               Paragraph('<b>4</b><br/>practice categories', ss['cover_small']),
               Paragraph('<b>10</b><br/>original tables', ss['cover_small']),
               Paragraph('<b>5</b><br/>original figures', ss['cover_small'])]]
    gt = Table(glance, colWidths=[AVAIL / 5.0] * 5)
    gt.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.8, ACCENT),
        ('INNERGRID', (0, 0), (-1, -1), 0.4, RULE),
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ]))
    s.append(gt)
    s.append(Spacer(1, 1.2 * cm))
    s.append(Paragraph(
        'This report is an evidence review, not an audit. Every figure is attributed to a named publisher and year. '
        'Maturity ratings assess documented progress, not aspiration. Data gaps are stated explicitly and the '
        'report identifies where its conclusions would change.', ss['cover_small']))

    s.append(NextPageTemplate('body'))
    s.append(PageBreak())

    # body
    text = load_content()
    lines = text.split('\n')
    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith('#H1 '):
            s.append(Spacer(1, 10))
            s.append(Paragraph(esc(line[4:]), ss['h1']))
        elif line.startswith('#H2 '):
            s.append(Paragraph(esc(line[4:]), ss['h2']))
        elif line.startswith('#P '):
            s.append(Paragraph(esc(line[3:]), ss['body']))
        elif line.startswith('#TBL '):
            s.extend(make_table(line[5:].strip()))
        elif line.startswith('#FIG '):
            key = line[5:].strip()
            s.append(FIGURES[key]())
            s.append(Spacer(1, 3))
            s.append(Paragraph(esc(FIG_CAPTIONS[key]), ss['caption']))
            s.append(Spacer(1, 2))
        elif line.startswith('#BIB'):
            s.append(PageBreak())
            s.append(Paragraph('Bibliography', ss['h1']))
            s.append(Spacer(1, 4))
            with open(os.path.join(BASE, 'bib.txt'), encoding='utf-8') as f:
                refs = []
                for ln in f:
                    ln = ln.strip()
                    if ln.startswith('#R '):
                        refs.append(re.sub(r'^\d+\.\s*', '', ln[3:]))
            refs = sorted(refs, key=lambda x: x.lower())
            for i, r in enumerate(refs, 1):
                s.append(Paragraph(f'{i}. {esc(r)}', ss['ref']))
    return s


def main():
    doc = BaseDocTemplate(
        OUT, pagesize=A4, leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
        title='Circular Economy in Global Food Retail',
        author='Bountix research report',
        subject='Circular-economy adoption in global food retail',
    )
    frame_cover = Frame(ML, MB, AVAIL, PAGE_H - MT - MB, id='cover')
    frame_body = Frame(ML, MB, AVAIL, PAGE_H - MT - MB, id='body')
    doc.addPageTemplates([
        PageTemplate(id='cover', frames=[frame_cover], onPage=cover_page),
        PageTemplate(id='body', frames=[frame_body], onPage=body_page),
    ])
    doc.build(story())
    print('written', OUT)


if __name__ == '__main__':
    main()
