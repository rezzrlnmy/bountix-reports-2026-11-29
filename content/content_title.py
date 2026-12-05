# -*- coding: utf-8 -*-
"""Title page content."""
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import Spacer, Paragraph, PageBreak, HRFlowable

NAVY = HexColor("#1f3a5f")
BLUE = HexColor("#2e6da4")
GREY = HexColor("#666666")

def S(name, parent=None, **kw):
    from reportlab.lib.styles import getSampleStyleSheet
    base = getSampleStyleSheet()[parent] if parent else None
    return ParagraphStyle(name, parent=base, **kw)

st_kicker = S("k", fontName="Helvetica-Bold", fontSize=13, leading=16,
              alignment=TA_CENTER, textColor=BLUE)
st_title  = S("t", fontName="Helvetica-Bold", fontSize=21, leading=27,
              alignment=TA_CENTER, textColor=NAVY)
st_sub    = S("s", fontName="Helvetica", fontSize=13.5, leading=19,
              alignment=TA_CENTER, textColor=HexColor("#444444"))
st_meta   = S("m", fontName="Helvetica", fontSize=9.3, leading=14,
              alignment=TA_CENTER, textColor=GREY)

ELEMENTS = []
ELEMENTS.append(Spacer(1, 2.6*cm))
ELEMENTS.append(Paragraph("LITERATURE REVIEW", st_kicker))
ELEMENTS.append(Spacer(1, 0.55*cm))
ELEMENTS.append(Paragraph(
    "Effectiveness of Structured Peer-to-Peer Knowledge-Transfer Rituals in "
    "Distributed Engineering Teams Across Time Zones", st_title))
ELEMENTS.append(Spacer(1, 0.35*cm))
ELEMENTS.append(HRFlowable(width="55%", thickness=1, color=NAVY))
ELEMENTS.append(Spacer(1, 0.7*cm))
ELEMENTS.append(Paragraph("A structured literature review of peer-reviewed and industry research, 2018\u20132025", st_sub))
ELEMENTS.append(Spacer(1, 0.95*cm))
ELEMENTS.append(Paragraph("Order <b>cmx4f06z7020qkc2p9dj4yncd</b> &nbsp;\u2022&nbsp; Research domain: research report", st_meta))
ELEMENTS.append(Spacer(1, 0.35*cm))
ELEMENTS.append(Paragraph("Development methodology: junior. Preparation: public-source research only. No Bountix submission, no credentials, no funds.", st_meta))
ELEMENTS.append(PageBreak())
