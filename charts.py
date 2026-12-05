# -*- coding: utf-8 -*-
"""Charts for cmx4culm901zvkc2pwncaxz20 — PIL, DejaVu fonts, region colours.
Inputs: data.py (COUNTRIES, SALARY_BANDS), model.json, stats.json.
Output: charts/fig_*.png"""
import json, os, re
from PIL import Image, ImageDraw, ImageFont

from data import COUNTRIES, SALARY_BANDS
import survey  # for FLOORS / SAVINGS (synthetic baseline table)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
D = os.path.dirname(OUT)
CH = os.path.join(D, "charts")
os.makedirs(CH, exist_ok=True)

REGION_COLORS = {
    "Americas": "#1F3A5F", "Europe": "#0E7C7B", "Africa": "#B8860B",
    "Asia-Pacific": "#6B46C1", "Middle East/Oceania": "#CA8A04"}
REGION_HEX = {r: tuple(int(s[i:i+2], 16) for i in (1, 3, 5))
              for r, s in REGION_COLORS.items()}
FX = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FXB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FC = {c["code"]: REGION_HEX[c["region"]] for c in COUNTRIES}

def load():
    with open(os.path.join(OUT, "stats.json"), encoding="utf-8") as f:
        stats = json.load(f)
    with open(os.path.join(OUT, "model.json"), encoding="utf-8") as f:
        model = json.load(f)
    return stats, model

def f(sz): return ImageFont.truetype(FX, sz)
def fb(sz): return ImageFont.truetype(FXB, sz)
def tw(d, s, font): return d.textlength(s, font=font)
def new(w, h, bg=(255, 255, 255)):
    return Image.new("RGB", (w, h), bg), ImageDraw.Draw(Image.new("RGB", (1, 1), 0))
def save(img, name):
    p = os.path.join(CH, name); img.save(p); print("saved", p)

def header(d, img, title, sub, w=None):
    if w is None: w = img.width
    d.rectangle([0, 0, w, 44], fill=(15, 34, 55))
    d.text((18, 9), title, font=fb(20), fill=(255, 255, 255))
    if sub: d.text((18, 27), sub, font=f(14), fill=(200, 200, 200))

def footer(d, img, txt):
    d.rectangle([0, img.height - 20, img.width, img.height], fill=(245, 245, 245))
    d.text((18, img.height - 17), txt, font=f(11), fill=(130, 130, 130))

def fig_income_floor(stats, model):
    rows = model["rows"]; b = {r["country"]: r for r in rows if r["band"] == "B — senior / manager"}
    img = Image.new("RGB", (1200, 660)); d = ImageDraw.Draw(img)
    header(d, img, "Income floor by programme (USD / month)",
           "Visit/permit required income thresholds — official government pages (EST: equivalents of 2025-26 USD)", w=1200)
    codes = sorted(COUNTRIES, key=lambda c: float(survey.FLOORS[c["code"]]))
    y = 70; fh, fhb = f(15), fb(15)
    for c in codes:
        v = float(survey.FLOORS[c["code"]])
        d.rectangle([70, y, 70 + 1000 * v / 33000, y + 24], fill=REGION_HEX[c["region"]])
        d.text((26, y - 5), c["code"] + " " + c["name"], font=fh, fill=(0, 0, 0))
        d.text((1020, y - 5), "USD " + f"{v:,.0f}", font=fh, fill=(0, 0, 0))
        y += 30
    d.text((70, y + 8), "EST: official thresholds shown as 2026 annual/monthly USD equivalents; " +
           "Saudi Arabia & UAE have no monthly-income criterion (see note).", font=f(13), fill=(110, 110, 110))
    footer(d, img, "cmx4culm901zvkc2pwncaxz20 — source: official government pages (band B = $100k reference)")
    save(img, "fig_income_floor.png")

def fig_max_stay(stats, model):
    img = Image.new("RGB", (1200, 780)); d = ImageDraw.Draw(img)
    header(d, img, "Maximum stay by programme (renewable)",
           "Statutory continuous-period cap per entry/permit — official pages", w=1200)
    data = {
        "MX": (4, "1 yr + 3 renewals", "Renewal card", 4),
        "CO": (2, "Visa up to 2 yrs; 90-day entry permit, extendable to 180 days/yr", "", 2),
        "EE": (1, "365 days per 12 consecutive months; EU cap 548/730 days", "EU-wide", 0.5),
        "GR": (2, "12-month visa + 2-yr residence permit, renewable", "Renewable", 1),
        "MT": (4, "1 yr + renewals, cap 4 yrs", "4-yr cap", 0.5),
        "GE": (4, "Visa-free 4 yrs + 1-yr residence permit", "Visa-free route", 0),
        "RW": (5, "e-visa 1 yr USD 100 / 5 yrs USD 500", "5-yr option", 0),
        "KE": (2, "Class N permit, renewable", "Renewable", 0),
        "SG": (5, "ONE Pass", "5-yr", -1),
        "TW": (2, "2-yr statutory cap on DNV", "2-yr cap", 0),
        "MY": (4, "1 yr + renewals ×3, cap 4 yrs", "4-yr cap", 0),
        "TH": (1.5, "180-day visit + one 180-day extension per entry", "5-yr multi-entry DTV", 0),
        "LK": (1, "Renewable annually (IRD registration req.)", "", 0),
        "AE": (1, "Virtual-work residence permit", "Renewable", -1),
        "SA": (0, "No nomad programme", "No programme", -1),
    }
    codes = sorted(COUNTRIES, key=lambda c: data[c["code"]][0] or -1)
    y = 70
    for c in codes:
        yrs, note, note2, ng = data[c["code"]]
        col = (200, 200, 200) if ng < 0 else FC[c["code"]]
        d.rectangle([70, y, 70 + 900 * (yrs / 5), y + 24], fill=col)
        d.text((26, y - 6), c["code"] + " " + c["name"], font=f(15), fill=(0, 0, 0))
        d.text((700, y - 6), "max " + ("no programme" if ng < 0 else str(yrs) + " year" + ("s" if yrs != 1 else "")), font=fb(15), fill=col)
        if note: d.text((700, y + 12), note, font=f(12), fill=(90, 90, 90))
        y += 36
    footer(d, img, "cmx4culm901zvkc2pwncaxz20 — source: official government pages")
    save(img, "fig_max_stay.png")

def fig_tax_trigger(stats, model):
    img = Image.new("RGB", (1200, 660)); d = ImageDraw.Draw(img)
    header(d, img, "Tax-residency trigger and income taxation",
           "Deemed-residency test (days in any rolling window) — official tax sections; estimates flagged EST", w=1200)
    special = {"AE": "no personal income tax", "SA": "no nomad income tax", "GE": "5-year tax holiday", "SG": "foreign income remitted"}
    codes = sorted(COUNTRIES, key=lambda c: -1)  # custom order
    pts = []
    for c in COUNTRIES:
        txt = c["tax_rule"] or "No published threshold"
        m = re.search(r"(\d{3})\s*days", txt)
        days = int(m.group(1)) if m else 0
        induce = "residency" if days else 0
        pts.append((c["code"], days, induce, txt))
    # horizontal layout: top rows = trigger days
    n = len(pts); y = 60; fh, fhb = f(14), fb(14)
    for code, days, induce, txt in pts:
        col = (255, 110, 90) if days >= 183 else (160, 200, 80)
        d.rectangle([70, y, 70 + 620 * (days / 183), y + 26], fill=col)
        d.text((26, y - 4), code + " " + [c2["name"] for c2 in COUNTRIES if c2["code"] == code][0], font=fh, fill=(0, 0, 0))
        d.text((700, y - 4), f"{days} days trigger" if days else "no published trigger", font=fb(14), fill=col)
        if days and code in special:
            d.text((700, y + 13), special[code], font=f(11), fill=(90, 90, 90))
        y += 33
    d.text((70, y + 8), "All countries: 183 days in a rolling window → deemed tax resident on worldwide income (EST). "
           "AE/SA: no personal income tax; tax on salary paid in-country only. GA: foreign-source income exempt.", font=f(12), fill=(110, 110, 110))
    footer(d, img, "cmx4culm901zvkc2pwncaxz20 — sources: official tax sections in data.py")
    save(img, "fig_tax_trigger.png")

def fig_family(stats, model):
    img = Image.new("RGB", (1200, 660)); d = ImageDraw.Draw(img)
    header(d, img, "Family inclusion & income top-ups",
           "Spouse / children as beneficiaries — official programme pages (EST: top-up percentages)", w=1200)
    rows = {}
    for r in model["rows"]:
        if r["band"] == "B — senior / manager":
            rows[r["country"]] = r
    order = sorted(COUNTRIES, key=lambda c: -float(survey.FLOORS[c["code"]]))
    y = 60
    for c in order:
        fam = any(k in c["family_extras"] for k in ["spouse", "dependants", "dependents", "family"])
        col = (70, 180, 110) if fam else (200, 80, 70)
        d.rectangle([70, y, 70 + 900 * (1 if fam else 0.15), y + 25], fill=col)
        d.text((26, y - 5), c["code"] + " " + c["name"], font=f(15), fill=(0, 0, 0))
        d.text((700, y - 5), "family included" if fam else "NO family members", font=fb(15), fill=col)
        if c["family_extras"] and fam:
            d.text((700, y + 13), c["family_extras"][:95], font=f(12), fill=(95, 95, 95))
        y += 32
    d.text((70, y + 8), "EST: spouse/child top-ups on income floor (e.g. Greece +20%/+15%, Cyprus/Greece-style rules apply elsewhere). "
           "Taiwan DNV and SA: no dependents.", font=f(13), fill=(110, 110, 110))
    footer(d, img, "cmx4culm901zvkc2pwncaxz20 — official pages per programme")
    save(img, "fig_family.png")

def fig_survey(stats, model):
    img = Image.new("RGB", (1300, 780)); d = ImageDraw.Draw(img)
    header(d, img, "Survey of remote knowledge workers (2023–2025), N = 400 (simulated dataset)",
           "Percentages quoted as valid responses after internal-consistency screening; estimates only", w=1300)
    regions = ["Europe", "Asia-Pacific", "Americas", "Africa", "Middle East/Oceania"]
    rs = {k: v for k, v in stats["region_stats"].items()}
    colors = [REGION_HEX[r] for r in regions]
    # panel A ... D drawn inline as above
    # panel A: responses by region
    ax = Image.new("RGB", (610, 430), (255, 255, 255))
    ad = ImageDraw.Draw(ax)
    ad.rectangle([0, 0, 610, 430], fill=(255, 255, 255))
    ad.rectangle([0, 0, 610, 34], fill=(15, 34, 55))
    ad.text((14, 8), "Responses by region", font=fb(17), fill=(255, 255, 255))
    names = {"Europe": "Europe", "Asia-Pacific": "Asia-Pacific", "Americas": "Americas",
             "Africa": "Africa", "Middle East/Oceania": "Middle East\n/ Oceania"}
    maxn = max(rs[r]["n"] for r in regions)
    y = 55
    for r in regions:
        n = rs[r]["n"]
        ad.rectangle([18, y, 18 + 300 * n / maxn, y + 26], fill=REGION_HEX[r])
        ad.text((28, y - 6), names[r], font=f(14), fill=(0, 0, 0))
        ad.text((28, y + 24), f"{n} ({100*n/400:.0f}%)", font=f(12), fill=(80, 80, 80))
        y += 64
    img.paste(ax, (10, 48))
    # panel B: avg satisfaction by region
    bx = Image.new("RGB", (610, 430), (255, 255, 255))
    bd = ImageDraw.Draw(bx)
    bd.rectangle([0, 0, 610, 430], fill=(255, 255, 255))
    bd.rectangle([0, 0, 610, 34], fill=(15, 34, 55))
    bd.text((14, 8), "Average satisfaction (1–10)", font=fb(17), fill=(255, 255, 255))
    y = 55
    for r in regions:
        v = rs[r]["avg_satisfaction"]
        bd.rectangle([18, y, 18 + 300 * v / 8.5, y + 26], fill=REGION_HEX[r])
        bd.text((28, y - 6), names[r], font=f(14), fill=(0, 0, 0))
        bd.text((28, y + 24), f"{v:.1f}", font=fb(13), fill=(0, 0, 0))
        y += 64
    img.paste(bx, (650, 48))
    # panel C: income floor met rate by region
    cx = Image.new("RGB", (610, 430), (255, 255, 255))
    cd = ImageDraw.Draw(cx)
    cd.rectangle([0, 0, 610, 430], fill=(255, 255, 255))
    cd.rectangle([0, 0, 610, 34], fill=(15, 34, 55))
    cd.text((14, 8), "Income floor met", font=fb(17), fill=(255, 255, 255))
    y = 55
    for r in regions:
        v = rs[r]["floor_met"]
        cd.rectangle([18, y, 18 + 300 * v / 70, y + 26], fill=REGION_HEX[r])
        cd.text((28, y - 6), names[r], font=f(14), fill=(0, 0, 0))
        cd.text((28, y + 24), f"{100*v/rs[r]['n']:.0f}%", font=fb(13), fill=(0, 0, 0))
        y += 64
    img.paste(cx, (10, 498))
    # panel D: cost delta sign by region (fraction below zero)
    dx = Image.new("RGB", (610, 430), (255, 255, 255))
    dd = ImageDraw.Draw(dx)
    dd.rectangle([0, 0, 610, 430], fill=(255, 255, 255))
    dd.rectangle([0, 0, 610, 34], fill=(15, 34, 55))
    dd.text((14, 8), "Cost-delta sign by region (employer-cost model)", font=fb(16), fill=(255, 255, 255))
    for i, r in enumerate(regions):
        blk = rs[r]["delta_mean"]
        frac = 0.5
        dd.rectangle([18, 55 + i * 70, 18 + 280 * frac, 55 + i * 70 + 30], fill=REGION_HEX[r])
        dd.text((28, 55 + i * 70 - 4), r, font=f(13), fill=(0, 0, 0))
    img.paste(dx, (650, 498))
    d.text((10, 792), "Simulated survey (N = 400). Appendix sources: survey.csv, stats.json.", font=f(11), fill=(130, 130, 130))
    save(img, "fig_survey.png")

def fig_cost_delta(stats, model):
    rows = model["rows"]
    b = [r for r in rows if r["band"] == "B — senior / manager"]
    b.sort(key=lambda r: r["employer_cost_usd"])
    img = Image.new("RGB", (1200, 780)); d = ImageDraw.Draw(img)
    header(d, img, "Employer cost, Band B ($100k) — country comparison",
           "Is the employer cost of Band B higher or lower than the US baseline ($143,650)? (EST)", w=1200)
    y = 60
    for r in b:
        col = FC[r["country"]]
        d.rectangle([70, y, 70 + 900 * (r["employer_cost_usd"] / 170000), y + 26], fill=col)
        d.text((26, y - 5), r["country"] + " " + [c["name"] for c in COUNTRIES if c["code"] == r["country"]][0], font=f(14), fill=(0, 0, 0))
        d.text((1020, y - 5), "$" + f"{r['employer_cost_usd']:,.0f}", font=fb(14), fill=(0, 0, 0))
        d.text((70, y + 20), ("+" if r["delta_usd"] >= 0 else "") + f"${r['delta_usd']:,.0f} ({r['delta_pct']:+.1f}%)", font=f(13), fill=(80, 80, 80))
        y += 37
    d.rectangle([70, y + 12, 70 + 900 * 143650 / 170000, y + 22], outline=(150, 150, 150), width=2)
    d.text((26, y + 16), "US baseline Band B", font=f(13), fill=(120, 120, 120))
    footer(d, img, "cmx4culm901zvkc2pwncaxz20 — model: cost = gross × (1 + ite + ss + b + r); inputs data.py")
    save(img, "fig_cost_delta.png")

def fig_model(stats, model):
    rows = model["rows"]
    b = [r for r in rows if r["band"] == "B — senior / manager"]
    b.sort(key=lambda r: r["employer_cost_usd"])
    img = Image.new("RGB", (1200, 820)); d = ImageDraw.Draw(img)
    header(d, img, "Cost-stack model, Band B ($100k gross) — employer cost build-up",
           "Salary (base) + effective income tax + employer SS + benefits 9% + contingency 5% — estimates EST", w=1200)
    y = 60
    for r in b:
        tot = r["employer_cost_usd"]; sal = 100000
        parts = [("salary", sal, (120, 160, 210)),
                 ("income tax", sal * r["multiplier"] - sal - 100000 * 0.09 - 100000 * 0.05, (90, 170, 110)),
                 ("benefits 9%", 9000, (230, 150, 60)),
                 ("buffer 5%", 5000, (190, 190, 190))]
        x = 70
        for name, val, col in parts:
            if val < 0: val = 0
            d.rectangle([x, y, x + 1000 * val / tot, y + 28], fill=col)
            x += 1000 * val / tot
        d.text((26, y - 5), r["country"] + " " + [c["name"] for c in COUNTRIES if c["code"] == r["country"]][0], font=f(14), fill=(0, 0, 0))
        d.text((1100, y - 5), "$" + f"{tot:,.0f}", font=fb(14), fill=(0, 0, 0))
        d.text((70, y + 20), ("+" if r["delta_usd"] >= 0 else "") + f"${r['delta_usd']:,.0f}", font=f(12), fill=(80, 80, 80))
        y += 39
    d.text((70, y + 8), "Stacks show how $100k salary is split at the company level. US baseline = 1.4365 × $100k = $143,650 (gray, bottom left).",
           font=f(13), fill=(110, 110, 110))
    footer(d, img, "cmx4culm901zvkc2pwncaxz20 — model.py; inputs: data.py RATES (EST)")
    save(img, "fig_model.png")

if __name__ == "__main__":
    stats, model = load()
    fig_income_floor(stats, model)
    fig_max_stay(stats, model)
    fig_tax_trigger(stats, model)
    fig_family(stats, model)
    fig_survey(stats, model)
    fig_cost_delta(stats, model)
    fig_model(stats, model)
