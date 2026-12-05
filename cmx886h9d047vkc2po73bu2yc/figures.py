"""Vector figures for the circular-economy food-retail report."""

from reportlab.lib.colors import Color, HexColor, white
from reportlab.pdfgen import canvas as rl_canvas

INK = HexColor("#1b2430")
MUTED = HexColor("#5b6773")
RULE = HexColor("#c9d0d8")
ACCENT = HexColor("#0f6b6b")
ACCENT2 = HexColor("#c46a2b")
LIGHT = HexColor("#e8ecee")
GRID = HexColor("#dde2e6")
PALETTE = [
    HexColor("#0f6b6b"),
    HexColor("#2e7fa3"),
    HexColor("#4f7fb5"),
    HexColor("#7d6ba8"),
    HexColor("#b86b7a"),
    HexColor("#c46a2b"),
    HexColor("#8a945a"),
]


def _text(c, x, y, s, size=7.2, font="Helvetica", color=INK, anchor="start"):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(x, y, s) if anchor == "start" else c.drawCentredString(x, y, s) if anchor == "middle" else c.drawRightString(x, y, s)


def _bar_v(c, x, y, w, h, value, maxv, color, label, value_label, sub=None, label_size=6.8):
    hgt = (value / maxv) * h
    c.setFillColor(color)
    c.rect(x, y, w, hgt, stroke=0, fill=1)
    c.setFillColor(INK)
    _text(c, x + w / 2, y + hgt + 5, value_label, size=label_size, anchor="middle")
    if sub:
        _text(c, x + w / 2, y - 10, sub, size=5.6, font="Helvetica-Oblique", color=MUTED, anchor="middle")
    _text(c, x + w / 2, y - 22, label, size=6.6, anchor="middle")


def fig1(c, W, H):
    """Global food waste 2022 by sector (UNEP 2024)."""
    c.setFillColor(INK)
    _text(c, 24, H - 18, "Figure 1. Global food waste in 2022, by sector", size=10.5, font="Helvetica-Bold")
    _text(c, 24, H - 32, "Million tonnes of food wasted (including inedible parts)", size=7.2, color=MUTED)

    x0, y0, plot_w, plot_h = 70, 62, 470, 205
    maxv = 700
    c.setStrokeColor(RULE)
    c.setLineWidth(0.6)
    c.line(x0, y0, x0 + plot_w, y0)
    for tick in (0, 200, 400, 600):
        yy = y0 + (tick / maxv) * plot_h
        c.setStrokeColor(GRID)
        c.setLineWidth(0.4)
        c.line(x0, yy, x0 + plot_w, yy)
        _text(c, x0 - 6, yy - 2.5, str(tick), size=6.2, color=MUTED, anchor="end")

    bars = [("Households", 631, ACCENT), ("Food service", 290, ACCENT2), ("Retail", 131, HexColor("#7d6ba8"))]
    slot = plot_w / len(bars)
    for i, (lab, val, col) in enumerate(bars):
        x = x0 + slot * i + slot * 0.22
        w = slot * 0.56
        _bar_v(c, x, y0, w, plot_h, val, maxv, col, lab, f"{val}", label_size=8.2, sub=None)
        _text(c, x + w / 2, y0 - 34, lab, size=7.0, anchor="middle")
    _text(c, x0 + plot_w / 2, 22, "Source: UNEP (2024), Food Waste Index Report 2024, Table 23 (1,052 Mt total).",
          size=6.2, color=MUTED, anchor="middle")


def _panel_title(c, x, y, s):
    _text(c, x, y, s, size=8.4, font="Helvetica-Bold", color=INK)


def fig2(c, W, H):
    """Two panels: percentage reductions vs baseline; diversion rates."""
    _text(c, 24, H - 18, "Figure 2. Reported progress against operator-specific baselines", size=10.5, font="Helvetica-Bold")
    _text(c, 24, H - 32, "Left: change in food-waste metric versus named baseline. Right: share diverted or redistributed (different denominators).",
          size=7.0, color=MUTED)

    # panel A
    _panel_title(c, 40, H - 62, "A. Change versus baseline")
    rows = [
        ("Tesco (group, total waste)", "-45%", "2021/22 vs 2016/17", -45, ACCENT),
        ("Lidl GB (food-waste intensity)", "-40%", "2025 vs 2016", -40, ACCENT2),
        ("Ahold Delhaize (waste per sales)", "-39.1%", "2025 vs 2016", -39.1, HexColor("#4f7fb5")),
        ("Kroger (total store waste)", "-20.0%", "2024 vs 2017", -20.0, HexColor("#7d6ba8")),
    ]
    x0, y0, rowh = 46, 74, 42
    maxmag = 50
    for i, (lab, val, sub, v, col) in enumerate(rows):
        y = y0 + rowh * (len(rows) - i)
        c.setFillColor(col)
        c.rect(x0, y - 10, (abs(v) / maxmag) * 250, 16, stroke=0, fill=1)
        _text(c, x0 + (abs(v) / maxmag) * 250 + 5, y + 1, val, size=7.4, font="Helvetica-Bold")
        _text(c, x0, y + 24, lab, size=6.7)
        _text(c, x0, y + 14, sub, size=5.9, color=MUTED)

    # panel B
    bx = 330
    _panel_title(c, bx, H - 62, "B. Share diverted / redistributed")
    rows2 = [
        ("Woolworths Group (food waste)", "87.5%", "F26, all operations", 87.5, ACCENT),
        ("Tesco (UK unsold safe food)", "87%", "2025/26", 87, ACCENT2),
        ("Aeon Group (food waste recycled)", "64.3%", "FY2024 implementation rate", 64.3, HexColor("#4f7fb5")),
        ("Kroger (retail food waste)", "58.2%", "2024", 58.2, HexColor("#7d6ba8")),
    ]
    for i, (lab, val, sub, v, col) in enumerate(rows2):
        y = y0 + rowh * (len(rows2) - i)
        c.setFillColor(col)
        c.rect(bx, y - 10, (v / 100) * 240, 16, stroke=0, fill=1)
        _text(c, bx + (v / 100) * 240 + 5, y + 1, val, size=7.4, font="Helvetica-Bold")
        _text(c, bx, y + 24, lab, size=6.7)
        _text(c, bx, y + 14, sub, size=5.9, color=MUTED)

    _text(c, 40, 30, "Note: panel A measures different metrics (total tonnes, intensity per sales, per-capita-equivalent intensity) against different baselines; values are not directly comparable. Panel B uses different numerators and denominators.",
          size=5.8, color=MUTED)
    _text(c, 40, 18, "Sources: Tesco PLC (2024); Lidl GB (2025); Ahold Delhaize (2025); The Kroger Co. (2025); Woolworths Group (2026); Aeon (2025).",
          size=5.8, color=MUTED)


def fig3(c, W, H):
    """Maturity heatmap, 4 categories x 9 operators."""
    _text(c, 24, H - 18, "Figure 3. Documented progress by category and operator (maturity 1-4)", size=10.5, font="Helvetica-Bold")
    _text(c, 24, H - 32, "1 = pilot or aspiration with no measured scale; 2 = partial rollout; 3 = scaled core operation with measured data; 4 = closed loop with system-level outcome.",
          size=6.8, color=MUTED)

    ops = ["Tesco", "Sainsbury's", "Carrefour", "Ahold Delhaize", "Kroger", "Walmart", "Woolworths", "Aeon", "Aldi/Ocado"]
    cats = ["Packaging", "Food-waste", "Supply-chain", "Consumer"]
    # rows: category, then 9 values
    data = [
        [3, 3, 2, 2, 2, 2, 3, 2, 2],
        [3, 3, 3, 3, 2, 3, 3, 2, 3],
        [2, 2, 2, 2, 1, 2, 3, 2, 2],
        [2, 2, 2, 1, 2, 2, 3, 1, 3],
    ]
    x0, y0 = 96, 74
    cw, rh = 44, 34
    for j, op in enumerate(ops):
        _text(c, x0 + cw * j + cw / 2, y0 + 4 * rh + 10, op, size=5.9, anchor="middle")
    for i in range(4):
        yy = y0 + (3 - i) * rh
        _text(c, x0 - 8, yy + rh / 2 - 3, cats[i], size=7.0, anchor="end")
        for j, v in enumerate(data[i]):
            col = HexColor("#f2d9c8") if v == 1 else HexColor("#f0d9a8") if v == 2 else HexColor("#bcd9cd") if v == 3 else HexColor("#8fbfa8")
            c.setFillColor(col)
            c.setStrokeColor(white)
            c.setLineWidth(0.8)
            c.rect(x0 + cw * j, yy, cw - 2, rh - 6, stroke=1, fill=1)
            _text(c, x0 + cw * j + (cw - 2) / 2, yy + (rh - 6) / 2 - 3, str(v), size=9, font="Helvetica-Bold",
                  color=INK, anchor="middle")

    # legend
    lx = x0
    ly = 34
    for v, lab, col in [
        (1, "1 pilot", HexColor("#f2d9c8")),
        (2, "2 partial", HexColor("#f0d9a8")),
        (3, "3 scaled", HexColor("#bcd9cd")),
        (4, "4 closed loop", HexColor("#8fbfa8")),
    ]:
        c.setFillColor(col)
        c.rect(lx, ly, 11, 9, stroke=0, fill=1)
        _text(c, lx + 15, ly + 1, lab, size=6.2)
        lx += 78
    _text(c, x0, 12, "Ratings reflect documented progress only; 'not rated' where disclosure was insufficient (see Table 9).",
          size=6.0, color=MUTED)


def fig4(c, W, H):
    """Barrier frequency across nine cases."""
    _text(c, 24, H - 18, "Figure 4. Scaling barriers raised across the nine documented cases", size=10.5, font="Helvetica-Bold")
    _text(c, 24, H - 32, "Count of cases in which the barrier was identified in the operator's own reporting or in the cited evaluation.",
          size=7.0, color=MUTED)

    bars = [
        ("Cost and pilot funding", 9, ACCENT2),
        ("Governance and ownership", 8, ACCENT),
        ("Data and measurement", 8, HexColor("#4f7fb5")),
        ("Infrastructure and logistics", 7, HexColor("#7d6ba8")),
        ("Consumer behaviour and convenience", 7, HexColor("#b86b7a")),
        ("Supplier coordination", 6, HexColor("#8a945a")),
        ("Fragmented systems and standards", 5, HexColor("#c46a2b")),
        ("Skills and store workload", 4, HexColor("#5b6773")),
    ]
    x0, y0, maxv = 60, 60, 110
    maxh = 215
    slot = 62
    for i, (lab, v, col) in enumerate(bars):
        x = x0 + i * slot + 6
        h = (v / maxv) * maxh
        c.setFillColor(col)
        c.rect(x, y0, 34, h, stroke=0, fill=1)
        _text(c, x + 17, y0 + h + 5, str(v), size=8.2, font="Helvetica-Bold", anchor="middle")
        _text(c, x + 17, y0 - 10, lab, size=5.9, anchor="middle")
    _text(c, x0, y0 - 26, "Source: author's coding of the case evidence in Tables 3-6 and the evaluations cited therein.",
          size=6.0, color=MUTED)


def fig5(c, W, H):
    """Policy and commitment timeline."""
    _text(c, 24, H - 18, "Figure 5. Policy and commitment timeline, 2016-2030", size=10.5, font="Helvetica-Bold")
    _text(c, 24, H - 32, "Binding instruments and sector targets discussed in Section 9; milestones are not uniformly enforced.",
          size=7.0, color=MUTED)

    y = 118
    c.setStrokeColor(RULE)
    c.setLineWidth(1.2)
    c.line(70, y, 560, y)

    events = [
        (2016, "France loi 2016-138", "Supermarkets >400 m2 must sign donation conventions", ACCENT),
        (2017, "Australia NFWS", "Halve food waste by 2030", HexColor("#4f7fb5")),
        (2019, "Japan Act No. 19", "Reporting for operators >=100 t/year", ACCENT2),
        (2025, "EU Regulation 2025/40", "Applies 12 Aug 2026; reuse targets from 2030", HexColor("#7d6ba8")),
        (2030, "Four 2030 milestones", "EU 10% refill; 50% waste reduction; Australia 50%; Ahold 50%", HexColor("#b86b7a")),
    ]
    for i, (yr, title, desc, col) in enumerate(events):
        x = 80 + i * 120
        c.setFillColor(col)
        c.circle(x, y, 4.5, stroke=0, fill=1)
        _text(c, x, y + 14, str(yr), size=8.0, font="Helvetica-Bold", anchor="middle")
        c.setFillColor(INK)
        c.rect(x - 48, y - 72, 96, 52, stroke=0, fill=1)
        _text(c, x, y - 62, title, size=6.6, font="Helvetica-Bold", anchor="middle")
        _text(c, x, y - 72, desc, size=5.6, anchor="middle")
    _text(c, 70, 26, "Sources: France (2016); Commonwealth of Australia (2017); Japan Consumer Affairs Agency (2026); Regulation (EU) 2025/40; company targets as cited in Section 9.",
          size=6.0, color=MUTED)
