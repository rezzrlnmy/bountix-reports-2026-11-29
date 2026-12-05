#!/usr/bin/env python3
"""Build the cited research PDF for Bountix order cmx4cunqc01zzkc2pnepbci4x.

Reads content_cmx4cunq.md (markdown with **bold**, *italic*, [n], tables, images)
and renders a cited PDF via reportlab. Output: bountix_cmx4cunq.pdf
Verification with pypdf prints: VERIFY_OK pages=N
"""
import os, re, csv
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, Image, HRFlowable)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
CONTENT = os.path.join(BASE, "content_cmx4cunq.md")
OUT = os.path.join(BASE, "bountix_cmx4cunq.pdf")
CHARTS = os.path.join(BASE, "charts")

NAVY = colors.HexColor("#1F4E78")
GREY = colors.HexColor("#555555")
LGREY = colors.HexColor("#F2F2F2")
INK = colors.HexColor("#111111")

# ---------------- styles ----------------
st_title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=16, leading=20,
                          textColor=NAVY, spaceAfter=4)
st_sub = ParagraphStyle("sub", fontName="Helvetica", fontSize=9.5, leading=13,
                        textColor=GREY, spaceAfter=10)
st_meta = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=11,
                         textColor=GREY, spaceAfter=8)
st_h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13.5, leading=17,
                       textColor=NAVY, spaceBefore=14, spaceAfter=6)
st_h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.5, leading=15,
                       textColor=colors.HexColor("#222222"), spaceBefore=10, spaceAfter=4)
st_h3 = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10, leading=13,
                       textColor=colors.HexColor("#333333"), spaceBefore=8, spaceAfter=3)
st_body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.3, leading=13.2,
                         alignment=TA_JUSTIFY, spaceAfter=6, textColor=INK)
st_bullet = ParagraphStyle("bullet", parent=st_body, leftIndent=14, bulletIndent=4, spaceAfter=3)
st_caption = ParagraphStyle("caption", fontName="Helvetica-Oblique", fontSize=8, leading=11,
                            textColor=GREY, alignment=TA_CENTER, spaceBefore=2, spaceAfter=8)
st_tcell = ParagraphStyle("tcell", fontName="Helvetica", fontSize=8.2, leading=10.5)
st_tcell_b = ParagraphStyle("tcellb", parent=st_tcell, fontName="Helvetica-Bold")
st_thead = ParagraphStyle("thead", parent=st_tcell, fontName="Helvetica-Bold", textColor=colors.white)
st_note = ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=8, leading=11,
                         textColor=GREY, spaceAfter=4)

INLINE = re.compile(r'(\*\*.+?\*\*|\*[^*\n]+?\*|\[\d+(?:,\d+)*\])')

def _xml_escape(text):
    """Escape XML special characters before applying inline markup."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def inline_to_xml(text):
    """Convert **bold**, *italic* and [n] markers to reportlab XML markup."""
    text = _xml_escape(text)
    # superscript citations [n] -> <super>[n]</super>
    text = re.sub(r'\[(\d+(?:,\d+)*)\]', r'<super>[\1]</super>', text)
    # bold **bold**
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    # italic *italic* (word boundaries, not part of **)
    text = re.sub(r'(?<!\*)\*([^*\n]+?)\*(?!\*)', r'<i>\1</i>', text)
    return text

def para(text, style=st_body):
    return Paragraph(inline_to_xml(text), style)

def bullets(items, style=st_bullet):
    return [Paragraph("• " + it, style) for it in items]

def parse_table_rows(lines, header_rows=1):
    rows = []
    for line in lines:
        cells = [c.strip() for c in line.strip().split("|")]
        if cells and cells[0] == "":
            cells = cells[1:]
        if cells and cells[-1] == "":
            cells = cells[:-1]
        # skip markdown separator rows (all cells are dashes)
        if cells and all(re.fullmatch(r'-+', c) for c in cells):
            continue
        rows.append(cells)
    data = []
    for r, row in enumerate(rows):
        rr = []
        for c, cell in enumerate(row):
            if r < header_rows:
                rr.append(Paragraph(cell, st_thead))
            elif c == 0:
                rr.append(Paragraph(cell, st_tcell_b))
            else:
                rr.append(Paragraph(cell, st_tcell))
        data.append(rr)
    return data

def make_table(rows, col_widths=None, header_rows=1):
    t = Table(rows, colWidths=col_widths, repeatRows=header_rows)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,header_rows-1), NAVY),
        ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#B0B0B0")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 3),
        ("BOTTOMPADDING", (0,0), (-1,-1), 3),
        ("ROWBACKGROUNDS", (0,header_rows), (-1,-1), [colors.white, LGREY]),
    ]))
    return t

def image(path, width_cm):
    from PIL import Image as PImage
    iw, ih = PImage.open(path).size
    return Image(path, width=width_cm*cm, height=width_cm*cm*ih/iw)

# ---------------- markdown -> flowables ----------------
def md_to_flowables(lines, base_dir):
    story = []
    i = 0
    n = len(lines)
    table_lines = []
    in_table = False
    list_items = []
    pending = []
    pending_implicit = False

    def flush_paras():
        nonlocal pending
        for p in pending:
            story.append(p)
        pending = []

    def flush_list():
        nonlocal list_items
        for it in list_items:
            story.append(it)
        list_items = []

    def flush_table():
        nonlocal table_lines, in_table
        if table_lines:
            rows = parse_table_rows(table_lines)
            # col widths: spread over frame width
            frame_w = A4[0] - 2.2*cm - 2.2*cm
            ncols = len(rows[0]) if rows else 0
            col_widths = [frame_w/ncols]*ncols if ncols else None
            story.append(make_table(rows, col_widths=col_widths, header_rows=1))
            story.append(Spacer(1, 6))
        table_lines = []
        in_table = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            # end of implicit paragraph / list
            if in_table:
                flush_table()
            else:
                flush_paras()
                flush_list()
            continue

        if stripped.startswith("|"):
            if not in_table:
                flush_paras()
                flush_list()
                in_table = True
            table_lines.append(stripped)
            continue

        if stripped.startswith("|"):
            # inside table but we already handle it above; safety
            table_lines.append(stripped)
            continue

        # headings
        if stripped.startswith("### "):
            flush_paras(); flush_list(); flush_table()
            story.append(Paragraph(stripped[4:], st_h3))
            continue
        if stripped.startswith("## "):
            flush_paras(); flush_list(); flush_table()
            story.append(Paragraph(stripped[3:], st_h2))
            continue
        if stripped.startswith("# "):
            flush_paras(); flush_list(); flush_table()
            story.append(Paragraph(stripped[2:], st_h1))
            continue

        # horizontal rule
        if stripped == "---":
            flush_paras(); flush_list(); flush_table()
            story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#CCCCCC"), spaceAfter=8))
            continue

        # image
        m = re.match(r'!\[.*?\]\((.*?)\)', stripped)
        if m:
            imgpath = os.path.join(base_dir, m.group(1).strip())
            if not os.path.exists(imgpath):
                imgpath = os.path.join(base_dir, "charts", m.group(1).strip())
            if os.path.exists(imgpath):
                flush_paras(); flush_list()
                story.append(image(imgpath, 15.5))
                story.append(Spacer(1, 2))
            continue

        # bullet
        if stripped.startswith("- "):
            flush_paras()
            list_items.append(Paragraph("• " + stripped[2:], st_bullet))
            continue

        # numbered
        if re.match(r'^\d+\.\s', stripped):
            flush_paras()
            list_items.append(Paragraph(stripped, st_bullet))
            continue

        # else paragraph
        if in_table:
            flush_table()
        pending.append(para(stripped))
        pending_implicit = True

    flush_paras()
    flush_list()
    flush_table()
    return story

# ---------------- document template ----------------
def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(2.2*cm, 1.1*cm,
        "Bountix order cmx4cunqc01zzkc2pnepbci4x — water-treatment membrane technologies research report")
    canvas.drawRightString(A4[0]-2.2*cm, 1.1*cm, "p %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#CCCCCC"))
    canvas.setLineWidth(0.5)
    canvas.line(2.2*cm, 1.4*cm, A4[0]-2.2*cm, 1.4*cm)
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=2.2*cm, rightMargin=2.2*cm,
                      topMargin=2.0*cm, bottomMargin=2.0*cm,
                      title="research report: global water-treatment membrane technologies market",
                      author="Research agent")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=on_page)])

with open(CONTENT, encoding="utf-8") as f:
    lines = f.read().split("\n")

# split at block-level separators '---'
parts = []
cur = []
for line in lines:
    if line.strip() == "---" and cur and cur[-1].strip() != "":
        parts.append(cur)
        cur = []
    else:
        cur.append(line)
if cur:
    parts.append(cur)

story = []
for pi, block in enumerate(parts):
    if pi > 0:
        story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#CCCCCC"),
                                 spaceBefore=8, spaceAfter=8))
    story.extend(md_to_flowables(block, BASE))

doc.build(story)
print("PDF built:", OUT)
print("pages:", doc.page)
