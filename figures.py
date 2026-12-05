"""Original figures for the report (drawn with reportlab.graphics)."""
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon, Circle
from reportlab.lib.colors import HexColor, white

NAVY = HexColor("#12324f")
TEAL = HexColor("#0f6b6b")
LIGHT = HexColor("#e8eef2")
LIGHT2 = HexColor("#f5f7f9")
GREY = HexColor("#4d4d4d")
RULE = HexColor("#b9c6cf")
AMBER = HexColor("#8a5a00")
RED = HexColor("#8a2b2b")


def _box(d, x, y, w, h, label, size=6.6, fill=LIGHT, stroke=NAVY, bold=False, color=NAVY):
    d.add(Rect(x, y, w, h, fillColor=fill, strokeColor=stroke, strokeWidth=0.7, rx=3, ry=3))
    d.add(String(x + w / 2, y + h / 2 - 2.2, label, fontName="Helvetica-Bold" if bold else "Helvetica",
                fontSize=size, fillColor=color, textAnchor="middle"))


def _arrow(d, x1, y1, x2, y2, color=TEAL, width=0.8):
    d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width))
    ang = 2.6
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 6 * math.cos(a - ang), y2 - 6 * math.sin(a - ang),
                  x2 - 6 * math.cos(a + ang), y2 - 6 * math.sin(a + ang)],
                 fillColor=color, strokeColor=color))


def figure_1():
    d = Drawing(492, 250)
    d.add(String(10, 236, "Figure 1. Conceptual framework: enablers, readiness and outcomes",
                fontName="Helvetica-Bold", fontSize=7.4, fillColor=NAVY))
    # enabler column
    labels = [
        ("E1  Identity and digital records", 196),
        ("E2  Problem definition and scope", 156),
        ("E3  Legal authority and recognition", 116),
        ("E4  Procurement and governance", 76),
        ("E5  Skills, connectivity and inclusion", 36),
    ]
    for txt, y in labels:
        _box(d, 12, y, 138, 26, txt, size=6.2)
        _arrow(d, 152, y + 13, 206, 152, color=TEAL, width=0.6)
    # readiness
    _box(d, 212, 88, 150, 136, "Registry readiness", size=7.6, fill=LIGHT2, stroke=NAVY, bold=True)
    d.add(String(287, 196, "Foundation", fontName="Helvetica-Bold", fontSize=6.1, fillColor=GREY, textAnchor="middle"))
    d.add(String(287, 183, "Authority", fontName="Helvetica-Bold", fontSize=6.1, fillColor=GREY, textAnchor="middle"))
    d.add(String(287, 170, "Delivery", fontName="Helvetica-Bold", fontSize=6.1, fillColor=GREY, textAnchor="middle"))
    d.add(String(287, 157, "Learning", fontName="Helvetica-Bold", fontSize=6.1, fillColor=GREY, textAnchor="middle"))
    d.add(String(287, 140, "Data quality, legal\nrecognition, procurement\nand maintenance\ndecide whether the\nledger is useful", fontName="Helvetica", fontSize=5.9, fillColor=GREY, textAnchor="middle"))
    # outcomes
    _box(d, 392, 112, 92, 84, "Measured outcomes\n\nTime\nCost\nAccuracy\nDisputes\nAdoption\nInclusion", size=6.1, fill=HexColor("#e6efe9"), stroke=TEAL)
    _arrow(d, 364, 156, 390, 156, color=TEAL, width=1.0)
    # barrier band
    d.add(Rect(12, 12, 472, 30, fillColor=HexColor("#f3e9e2"), strokeColor=RED, strokeWidth=0.7, rx=3, ry=3))
    d.add(String(248, 31, "Barriers B1-B7 moderate every transition", fontName="Helvetica-Bold", fontSize=6.8, fillColor=RED, textAnchor="middle"))
    d.add(String(248, 19, "They do not disappear because the ledger is distributed; they change form.",
                fontName="Helvetica-Oblique", fontSize=6.0, fillColor=GREY, textAnchor="middle"))
    _arrow(d, 287, 86, 287, 70, color=RED, width=0.8)
    return d


def figure_2():
    d = Drawing(492, 210)
    d.add(String(10, 194, "Figure 2. Evidence grading applied to every case",
                fontName="Helvetica-Bold", fontSize=7.4, fillColor=NAVY))
    rows = [
        ("A", "Independent outcome evaluation", "Baseline, comparator and pre-specified measures; reproducible.", "No case in this sample"),
        ("B", "Official deployment record", "Government or agency documentation of scale, functions and dates; no outcome evaluation.", "Rwanda, Telangana, Zambia (partial)"),
        ("C", "Project or company claim", "Vendor, developer or media assertion of success, cost or time saved.", "Georgia speed/cost figures; most pilots"),
        ("D", "Announcement, MOU or proposal", "Commitment to build; no operating system or service.", "PNG, Honduras, Ghana, Sri Lanka"),
    ]
    y = 164
    for grade, name, desc, sample in rows:
        d.add(Rect(12, y - 34, 26, 26, fillColor=NAVY if grade in "AB" else (TEAL if grade == "C" else HexColor("#7a7a7a")), strokeColor=NAVY, strokeWidth=0.5))
        d.add(String(25, y - 22, grade, fontName="Helvetica-Bold", fontSize=10, fillColor=white, textAnchor="middle"))
        d.add(String(46, y - 12, name, fontName="Helvetica-Bold", fontSize=7.0, fillColor=NAVY))
        d.add(String(46, y - 23, desc, fontName="Helvetica", fontSize=6.2, fillColor=GREY))
        d.add(String(46, y - 31, sample, fontName="Helvetica-Oblique", fontSize=5.9, fillColor=AMBER if grade in "CD" else GREY))
        d.add(Line(12, y - 38, 480, y - 38, strokeColor=RULE, strokeWidth=0.4))
        y -= 42
    return d


def figure_3():
    d = Drawing(492, 250)
    d.add(String(10, 236, "Figure 3. Four-gate decision framework for a land-registry pilot",
                fontName="Helvetica-Bold", fontSize=7.4, fillColor=NAVY))
    gates = [
        ("GATE 1", "Is the problem documented\nand the existing registry\nfunctional?", "No: fix the registry first.\nBlockchain adds a layer,\nnot a registry."),
        ("GATE 2", "Would a conventional database\nplus governance reform fail?", "No: use the conventional system.\nDistributed trust is not free."),
        ("GATE 3", "Is legal recognition and\ndata quality ready?", "No: settle e-signature, evidence\nand correction rules first."),
        ("GATE 4", "Is delivery funded, skilled,\nand independently evaluated?", "No: do not scale. Fund maintenance\nand a baseline evaluation."),
    ]
    y = 196
    for i, (tag, q, stop) in enumerate(gates):
        _box(d, 16, y, 250, 44, f"{tag}\n{q}", size=6.6, fill=LIGHT2 if i % 2 == 0 else LIGHT, stroke=NAVY)
        d.add(String(278, y + 10, "STOP RULE", fontName="Helvetica-Bold", fontSize=5.9, fillColor=RED))
        d.add(String(278, y + 1, stop, fontName="Helvetica", fontSize=5.9, fillColor=GREY))
        d.add(Line(272, y + 4, 272, y + 36, strokeColor=RED, strokeWidth=0.5))
        if i < 3:
            _arrow(d, 141, y - 2, 141, y - 12, color=TEAL, width=1.0)
        y -= 56
    _box(d, 16, 10, 460, 26, "If all four gates pass: pilot with a pre-registered baseline, a conventional comparator where feasible, and staged scale tied to measured results.",
         size=6.7, fill=HexColor("#e6efe9"), stroke=TEAL, bold=True)
    return d