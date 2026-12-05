"""Build the Bountix research report PDF (Platypus, title page, TOC, page numbers)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate, LongTable,
                               HRFlowable)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas as pdfcanvas

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7km00403pzkc2plqx4vjxf.pdf"

NAVY = colors.HexColor("#16233B")
TEAL = colors.HexColor("#0F6E68")
GREY = colors.HexColor("#4B5563")
LIGHT = colors.HexColor("#EEF2F6")
RULE = colors.HexColor("#C9D2DC")

S = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=27, leading=32,
                           textColor=NAVY, alignment=TA_LEFT, spaceAfter=10),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica-Bold", fontSize=11, leading=14,
                              textColor=TEAL, alignment=TA_LEFT, spaceAfter=6),
    "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=9.5, leading=14, textColor=GREY),
    "h1": ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=17, leading=21,
                        textColor=NAVY, spaceBefore=16, spaceAfter=8, keepWithNext=1),
    "h1c": ParagraphStyle("H1c", fontName="Helvetica-Bold", fontSize=17, leading=21,
                         textColor=NAVY, spaceBefore=0, spaceAfter=8),
    "h2": ParagraphStyle("H2", fontName="Helvetica-Bold", fontSize=12.5, leading=16,
                        textColor=TEAL, spaceBefore=12, spaceAfter=5, keepWithNext=1),
    "body": ParagraphStyle("Body", fontName="Helvetica", fontSize=9.8, leading=14.2,
                          alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1B1B1B")),
    "bullet": ParagraphStyle("Bullet", fontName="Helvetica", fontSize=9.8, leading=13.8,
                            alignment=TA_JUSTIFY, spaceAfter=3.5, leftIndent=12, bulletIndent=3,
                            textColor=colors.HexColor("#1B1B1B")),
    "quote": ParagraphStyle("Quote", fontName="Helvetica-Oblique", fontSize=9.6, leading=13.6,
                           alignment=TA_LEFT, leftIndent=14, rightIndent=10, spaceBefore=4, spaceAfter=8,
                           textColor=colors.HexColor("#333333")),
    "caption": ParagraphStyle("Caption", fontName="Helvetica-Oblique", fontSize=8.4, leading=11.5,
                             textColor=GREY, spaceBefore=3, spaceAfter=10),
    "toc": ParagraphStyle("TOC", fontName="Helvetica", fontSize=10.5, leading=16),
    "toc2": ParagraphStyle("TOC2", fontName="Helvetica", fontSize=9.5, leading=14, leftIndent=16,
                          textColor=GREY),
    "ref": ParagraphStyle("Ref", fontName="Helvetica", fontSize=8.8, leading=12.4, alignment=TA_LEFT,
                         leftIndent=16, firstLineIndent=-16, spaceAfter=5,
                         textColor=colors.HexColor("#1B1B1B")),
    "cell": ParagraphStyle("Cell", fontName="Helvetica", fontSize=7.9, leading=10.2,
                          alignment=TA_LEFT, textColor=colors.HexColor("#1B1B1B")),
    "cellb": ParagraphStyle("CellB", fontName="Helvetica-Bold", fontSize=7.9, leading=10.2,
                           alignment=TA_LEFT, textColor=colors.HexColor("#1B1B1B")),
    "cellh": ParagraphStyle("CellH", fontName="Helvetica-Bold", fontSize=8.0, leading=10.4,
                           alignment=TA_LEFT, textColor=colors.white),
    "kpi_n": ParagraphStyle("KPI", fontName="Helvetica-Bold", fontSize=19, leading=21,
                           textColor=TEAL, alignment=TA_CENTER),
    "kpi_l": ParagraphStyle("KPIL", fontName="Helvetica", fontSize=7.8, leading=10,
                           textColor=GREY, alignment=TA_CENTER),
}


def P(t, s="body"):
    return Paragraph(t, S[s] if isinstance(s, str) else s)


def B(t):
    return Paragraph(t, S["bullet"], bulletText="\u2022")


class NumberedCanvas(pdfcanvas.Canvas):
    def __init__(self, *a, **kw):
        pdfcanvas.Canvas.__init__(self, *a, **kw)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            if self._pageNumber > 1:
                self.setStrokeColor(RULE)
                self.setLineWidth(0.5)
                self.line(18 * mm, 16 * mm, 192 * mm, 16 * mm)
                self.setFont("Helvetica", 7.5)
                self.setFillColor(GREY)
                self.drawString(18 * mm, 11.5 * mm, "AI-Assisted Freelance Work \u2014 Research Report")
                self.drawRightString(192 * mm, 11.5 * mm, "Page %d of %d" % (self._pageNumber, total))
            pdfcanvas.Canvas.showPage(self)
        pdfcanvas.Canvas.save(self)


class Doc(BaseDocTemplate):
    def afterFlowable(self, fl):
        if fl.__class__.__name__ == "Paragraph":
            name = fl.style.name
            text = fl.getPlainText()
            if name == "H1":
                self.notify("TOCEntry", (0, text, self.page))


def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 277 * mm, 192 * mm, 277 * mm)
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 281 * mm, "Bountix order cmx7kmnwt03qfkc2pd27kbq74  |  Research deliverable")
    canv.drawRightString(192 * mm, 281 * mm, "cmx7km00403pzkc2plqx4vjxf")
    canv.restoreState()


def title_page():
    f = []
    f.append(Spacer(1, 40 * mm))
    f.append(P("RESEARCH REPORT", "subtitle"))
    f.append(HRFlowable(width="32%", thickness=2.2, color=TEAL, spaceBefore=2, spaceAfter=14))
    f.append(P("AI-Assisted Freelance Work", "title"))
    f.append(P("Productivity gains, tool adoption rates, and skill-shift expectations among "
               "independent knowledge workers in writing, design, and software development",
               ParagraphStyle("tp", parent=S["body"], fontSize=12.5, leading=17, textColor=NAVY,
                              alignment=TA_LEFT, spaceAfter=16)))
    f.append(Spacer(1, 6 * mm))
    rows = [
        [P("Order", "cellb"), P("cmx7kmnwt03qfkc2pd27kbq74", "cell"),
         P("Bounty", "cellb"), P("cmx7km00403pzkc2plqx4vjxf", "cell")],
        [P("Category", "cellb"), P("Research report (DOCUMENT, en)", "cell"),
         P("Evidence base", "cellb"), P("15 public sources, 3 disciplines", "cell")],
        [P("Deliverable", "cellb"), P("4,000\u20136,000 word research report with summary matrix", "cell"),
         P("Status", "cellb"), P("Draft for Bountix review \u2014 not submitted", "cell")],
    ]
    t = Table(rows, colWidths=[24 * mm, 61 * mm, 24 * mm, 59 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    f.append(t)
    f.append(Spacer(1, 10 * mm))
    f.append(P("Prepared with public, named sources. Every quantitative claim carries an explicit "
               "attribution and, where the evidence is self-reported rather than experimentally "
               "controlled, that limitation is stated in the text.", "meta"))
    f.append(PageBreak())
    return f


def contents_page():
    f = [P("Contents", "h1c"), Spacer(1, 4 * mm)]
    toc = TableOfContents()
    toc.levelStyles = [S["toc"], S["toc2"]]
    toc.dotsMinLevel = 0
    f.append(toc)
    f.append(PageBreak())
    return f


def matrix():
    hdr = [P("Discipline", "cellh"), P("Near-term benefits (attributed evidence)", "cellh"),
           P("Identified risks and counter-evidence", "cellh"), P("Indicator to track next", "cellh")]
    rows = [hdr,
        [P("Written content", "cellb"),
         P("74% of AI-using writers report higher productivity, average +31% (Bernoff 2026, n=1,481); 63% use AI to draft then edit; 61% adoption overall.", "cell"),
         P("45% of freelancers say AI cut demand and 40% report lower income (Bernoff 2026); only 7% publish unreviewed AI text; disclosure asymmetry: 53.8% of workers say no notice needed vs 40.7% of clients (ACM 2025).", "cell"),
         P("Realised rate per finished piece and revision count, not hours saved.", "cell")],
        [P("Visual design", "cellb"),
         P("99% of creative professionals use gen AI in some form; 88% produce faster and 87% say quality improved (Adobe/Advanis 2025); 86% of creators use creative gen AI (Adobe/Harris 2025, n=16,000); 77% call it important to their future career (Adobe Labs 2026).", "cell"),
         P("45% would not fully trust AI for final assets; 40% feel embarrassed using it; 83% want compensation for training-data use; only 24.1% use AI in client reviews (Adobe 2025; 2026).", "cell"),
         P("Share of output value from AI-assisted assets plus first-review acceptance rate.", "cell")],
        [P("Software development", "cellb"),
         P("55% faster on a controlled coding task (GitHub, n=95); 26.08% more completed tasks in field trials; 12\u201317% fewer email hours in a 7,137-person field experiment.", "cell"),
         P("AI slowed experienced open-source developers by 19% on mature code (Becker et al. 2025, n=16); no significant commit-activity change in a public-sector case study; gains largest for less skilled users, so skill dispersion may widen.", "cell"),
         P("Cycle time on unfamiliar, high-context tasks and review burden per merged change.", "cell")],
    ]
    t = LongTable(rows, colWidths=[23 * mm, 48 * mm, 55 * mm, 42 * mm], repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.5, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def build():
    import content_c1, content_c2, content_c3

    doc = Doc(OUT, pagesize=A4,
              leftMargin=18 * mm, rightMargin=18 * mm, topMargin=22 * mm, bottomMargin=22 * mm,
              title="AI-Assisted Freelance Work: Productivity, Adoption, and Skill Shift",
              author="Bountix research deliverable")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="body")
    title_frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="title")
    doc.addPageTemplates([
        PageTemplate(id="Title", frames=[title_frame], pagesize=A4),
        PageTemplate(id="Body", frames=[frame], pagesize=A4, onPage=header_footer),
    ])

    story = []
    story += title_page()
    story.append(NextPageTemplate("Body"))
    story += contents_page()

    story.append(P("1. Executive summary", "h1"))
    story += content_c1.exec_summary(S)
    story.append(P("2. Scope, method, and the shape of the evidence", "h1"))
    story += content_c1.scope(S)
    story.append(P("3. Adoption, measured time effects, and the measurement problem", "h1"))
    story += content_c1.crosscutting(S)

    story.append(P("4. Written content", "h1"))
    story.append(P("4.1 Tool examples and adoption", "h2"))
    story += content_c2.writing_tools(S)
    story.append(P("4.2 Workflow evidence and quality control", "h2"))
    story += content_c2.writing_workflow(S)
    story.append(P("5. Visual design", "h1"))
    story.append(P("5.1 Tool examples and adoption", "h2"))
    story += content_c2.design_tools(S)
    story.append(P("5.2 Workflow evidence, client-facing work, and ethics", "h2"))
    story += content_c2.design_workflow(S)
    story.append(P("6. Software development", "h1"))
    story.append(P("6.1 Tool examples and adoption", "h2"))
    story += content_c2.dev_tools(S)
    story.append(P("6.2 Workflow evidence and the skill-dispersion question", "h2"))
    story += content_c2.dev_workflow(S)

    story.append(P("7. Summary matrix: near-term benefits against risks", "h1"))
    story.append(P("The matrix consolidates the discipline evidence into a single comparison. It is a "
                   "deliberately unflattering as well as a promotional summary: each cell records the "
                   "strongest positive signal and the strongest cautionary signal available in the "
                   "evidence base, not a net score.", "body"))
    story.append(matrix())
    story.append(P("Table 1. Near-term benefits versus identified risks by freelance discipline.", "caption"))
    story.append(P("7.1 How to read the matrix", "h2"))
    story += content_c3.matrix_read(S)

    story.append(P("8. Analytical conclusion: a two-speed task frontier", "h1"))
    story.append(P("8.1 The claim", "h2"))
    story += content_c3.conclusion(S)
    story.append(P("8.2 Why the aggregate numbers mislead", "h2"))
    story += content_c3.mislead(S)
    story.append(P("8.3 Implications for freelancers and clients", "h2"))
    story += content_c3.implications(S)

    story.append(P("9. Limitations and research agenda", "h1"))
    story += content_c3.limitations(S)
    story.append(P("References", "h1"))
    story += content_c3.references(S)

    doc.multiBuild(story, canvasmaker=NumberedCanvas)


if __name__ == "__main__":
    build()
    print("built", OUT)