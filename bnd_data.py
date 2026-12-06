# -*- coding: utf-8 -*-
"""Cost and route model for the green ammonia value-chain report.

All figures are modelled from published parameter ranges; inputs are labelled
and sourced.  Outputs are used verbatim in the report text.
"""
import math

CRF_8_20 = 0.08 / (1 - (1.08) ** -20)          # 20 years, 8% real WACC
H2_PER_NH3 = 1000 / 5.63                        # kg H2 per tonne NH3
H2_TO_NH3 = 5.63


def lcoh(e_per_mwh, capex_kw, lf, eta, om_pct=2.5):
    """Levelised cost of hydrogen, USD/kg H2, LHV basis."""
    kwh = 33.33 / eta
    annual_capex = CRF_8_20 * capex_kw
    fixed = (annual_capex + om_pct / 100 * capex_kw) * kwh / (8760 * lf)
    energy = e_per_mwh * kwh / 1000
    return energy + fixed


def lcao(e_per_mwh, capex_kw, lf, eta, syn=55.0, liq=70.0, om_pct=2.5):
    """Levelised cost of ammonia, USD/t, delivered to ammonia plant gate."""
    h2 = lcoh(e_per_mwh, capex_kw, lf, eta, om_pct) * H2_PER_NH3
    return h2 + syn + liq


def scenario(e, capex, lf, eta, syn=55.0, liq=70.0, om=2.5):
    return lcao(e, capex, lf, eta, syn, liq, om)


# ---- hubs: best-resource industrial sites, 2025-2026 parameter set -------------
HUBS = [
    # name, country, e, capex, lf, eta, syn, liq, note
    ("Yanbu", "Saudi Arabia", 18, 2000, 0.60, 0.64, 50, 65, "2.2 GW electrolysis; FID 2023, 1.2 Mtpa target"),
    ("Duqm", "Oman", 15, 1900, 0.60, 0.64, 50, 65, "Low-cost renewable resource; port under development"),
    ("Fujairah", "UAE", 20, 2100, 0.55, 0.64, 50, 65, "Existing export infrastructure; Gulf logistics"),
    ("Ain Sokhna", "Egypt", 18, 2000, 0.55, 0.64, 50, 65, "H2Global award; 397 kt contract 2027-2033"),
    ("Agadir", "Morocco", 20, 2100, 0.55, 0.64, 50, 65, "Atlantic wind; EU-adjacent"),
    ("Walvis Bay", "Namibia", 18, 2200, 0.55, 0.64, 50, 65, "Wind/solar resource; infrastructure gap"),
    ("Nouadhibou", "Mauritania", 18, 2200, 0.55, 0.64, 50, 70, "Atlantic wind; port depth and offtake constraints"),
    ("Mejillones", "Chile", 20, 2400, 0.55, 0.64, 50, 70, "Solar-dominated; high equipment and port cost"),
    ("Gladstone", "Australia", 22, 2300, 0.50, 0.64, 50, 70, "Existing ammonia and port base; long haul"),
    ("Dampier", "Australia", 20, 2200, 0.50, 0.64, 50, 70, "Pilbara resource; Gulf/Europe exports"),
    ("Mundra", "India", 18, 2100, 0.55, 0.64, 50, 65, "West India resource; existing port and ammonia market"),
    ("Santos", "Brazil", 25, 2300, 0.55, 0.64, 50, 70, "Wind/solar; Atlantic routes"),
    ("Long Beach", "USA", 30, 2600, 0.50, 0.64, 50, 70, "High capital cost; US West Coast demand"),
]


def hub_rows():
    rows = []
    for name, country, e, cap, lf, eta, syn, liq, note in HUBS:
        rows.append([name, country, f"${e:,}", f"${cap:,}", f"{int(lf*100)}%",
                     f"{int(eta*100)}%", f"${lcao(e, cap, lf, eta, syn, liq):,.0f}", note])
    return rows


# ---- one-way sensitivities on the Yanbu base -----------------------------------
BASE = dict(e=18, capex=2000, lf=0.60, eta=0.64, syn=50, liq=65)


def sens_rows():
    cases = [
        ("Base case", BASE, ""),
        ("Electricity USD 10/MWh higher", {**BASE, "e": 28}, "One-way; power is the largest driver"),
        ("Electricity USD 10/MWh lower", {**BASE, "e": 8}, "One-way"),
        ("Electrolyser CAPEX +30%", {**BASE, "capex": 2600}, "One-way; includes EPC and contingency"),
        ("Electrolyser CAPEX -30%", {**BASE, "capex": 1400}, "One-way"),
        ("Load factor 40%", {**BASE, "lf": 0.40}, "Curtailment, downtime, weak offtake"),
        ("Load factor 60%", {**BASE, "lf": 0.60}, "Higher utilisation"),
        ("Stack efficiency 60%", {**BASE, "eta": 0.60}, "Higher specific electricity use"),
        ("Stack efficiency 70%", {**BASE, "eta": 0.70}, "Best-modern stack; 2026 record efficiency"),
        ("Synthesis USD 120/t", {**BASE, "syn": 120}, "Compression, purification, water"),
        ("Synthesis USD 40/t", {**BASE, "syn": 40}, "One-way"),
        ("Liquefaction USD 120/t", {**BASE, "liq": 120}, "Export refrigeration and loading"),
        ("Liquefaction USD 40/t", {**BASE, "liq": 40}, "One-way"),
        ("Full-package CAPEX USD 3,000/kW", {**BASE, "capex": 3000}, "Small scale, low learning, high EPC"),
    ]
    rows = []
    for label, p, note in cases:
        rows.append([label, f"${lcao(p['e'], p['capex'], p['lf'], p['eta'], p['syn'], p['liq']):,.0f}",
                     f"{100*(lcao(p['e'], p['capex'], p['lf'], p['eta'], p['syn'], p['liq'])/lcao(BASE['e'],BASE['capex'],BASE['lf'],BASE['eta'],BASE['syn'],BASE['liq'])-1):+.1f}%",
                     note])
    return rows


# ---- 2025-2035 trajectory: anchored on IEA/GHR 2026 and IRENA anchors ----------
def trajectory(year, scenario_key):
    """Return USD/t. scenario_key in {'low','base','high'}."""
    if year <= 2025:
        return 728
    t = (year - 2025) / 10
    if scenario_key == "low":
        anchor_2030, anchor_2035 = 540, 460
    elif scenario_key == "base":
        anchor_2030, anchor_2035 = 640, 545
    else:
        anchor_2030, anchor_2035 = 800, 880
    if t <= 0.5:
        v = 728 + (anchor_2030 - 728) * (t / 0.5)
    else:
        v = anchor_2030 + (anchor_2035 - anchor_2030) * ((t - 0.5) / 0.5)
    return v


def trajectory_rows():
    out = []
    for y in range(2025, 2036):
        out.append([str(y), f"${trajectory(y, 'low'):,.0f}", f"${trajectory(y, 'base'):,.0f}",
                    f"${trajectory(y, 'high'):,.0f}",
                    "Project economics; anchors from IEA/GHR 2026 CAPEX paths and IRENA learning assumptions."])
    return out


# ---- trade routes ---------------------------------------------------------------
PORTS = {
    "Yanbu, Saudi Arabia": (24.10, 38.07),
    "Duqm, Oman": (19.62, 57.65),
    "Fujairah, UAE": (25.12, 56.35),
    "Mundra, India": (22.83, 70.05),
    "Ain Sokhna, Egypt": (22.30, 32.30),
    "Agadir, Morocco": (30.42, -9.60),
    "Walvis Bay, Namibia": (-22.95, 14.51),
    "Nouadhibou, Mauritania": (-20.93, -17.03),
    "Gladstone, Australia": (-23.84, 151.25),
    "Dampier, Australia": (-20.71, 116.68),
    "Santos, Brazil": (-23.96, -46.33),
    "Mejillones, Chile": (-23.07, -70.27),
    "Long Beach, USA": (33.75, -118.19),
    "Rotterdam, Netherlands": (51.95, 4.14),
    "Singapore": (1.26, 103.83),
    "Algeciras, Spain": (36.13, -5.44),
    "Tokyo, Japan": (35.44, 139.64),
}

ROUTE_DEFS = [
    ("R01", "Yanbu, Saudi Arabia", "Rotterdam, Netherlands", "Middle East to North Europe (Suez)", "suez", 10400),
    ("R02", "Yanbu, Saudi Arabia", "Singapore", "Middle East to Southeast Asia (Indian Ocean)", "", 9600),
    ("R03", "Duqm, Oman", "Rotterdam, Netherlands", "Gulf of Oman to North Europe (Suez)", "suez", 11800),
    ("R04", "Duqm, Oman", "Singapore", "Gulf of Oman to Southeast Asia", "", 10200),
    ("R05", "Fujairah, UAE", "Rotterdam, Netherlands", "UAE to North Europe (Suez)", "suez", 10900),
    ("R06", "Mundra, India", "Singapore", "West India to Southeast Asia", "", 5400),
    ("R07", "Mundra, India", "Rotterdam, Netherlands", "West India to North Europe (Suez)", "suez", 9200),
    ("R08", "Ain Sokhna, Egypt", "Rotterdam, Netherlands", "Egyptian Red Sea to North Europe (Suez)", "suez", 5000),
    ("R09", "Agadir, Morocco", "Algeciras, Spain", "Atlantic Morocco to Iberian gateway", "", 1100),
    ("R10", "Agadir, Morocco", "Rotterdam, Netherlands", "Atlantic Morocco to North Europe", "", 7000),
    ("R11", "Walvis Bay, Namibia", "Rotterdam, Netherlands", "South West Africa to North Europe", "", 10600),
    ("R12", "Nouadhibou, Mauritania", "Rotterdam, Netherlands", "North West Africa to North Europe", "", 9400),
    ("R13", "Gladstone, Australia", "Tokyo, Japan", "Queensland to Northeast Asia", "", 7400),
    ("R14", "Dampier, Australia", "Singapore", "Pilbara to Southeast Asia", "", 5000),
    ("R15", "Dampier, Australia", "Rotterdam, Netherlands", "Pilbara to North Europe", "", 18200),
    ("R16", "Santos, Brazil", "Rotterdam, Netherlands", "Brazil to North Atlantic", "", 7600),
    ("R17", "Mejillones, Chile", "Long Beach, USA", "Chilean Pacific to US West Coast", "", 9000),
    ("R18", "Santos, Brazil", "Singapore", "Brazil to Southeast Asia", "", 18500),
]

DAY_RATE = 50000.0        # USD/day, 60,000 m3 semi-refrigerated ammonia carrier, 2025-26
SPEED_KN = 15.0
PORT_DAYS = 3.5           # load + discharge + bunkering
CARGO_T = 50000.0         # tonnes per parcel
SAFETY_MARGIN = 1.08      # charter premium / variable port costs
SUEZ_TOLL = 1.2e6         # USD per voyage


def route_calc(rid, origin, dest, corridor, chokepoint, sea_km):
    nm = sea_km / 1.852
    steam_days = nm / (SPEED_KN * 24)
    port = PORT_DAYS
    total_days = steam_days + port
    sea_cost = DAY_RATE * total_days
    toll = SUEZ_TOLL if chokepoint == "suez" else 0.0
    surcharge = sea_cost * 0.15 if chokepoint == "suez" else 0.0
    freight = (sea_cost + toll + surcharge) * SAFETY_MARGIN / CARGO_T
    return [rid, origin, dest, corridor, f"{sea_km:,.0f}",
            f"{steam_days:,.1f}", f"{total_days:,.1f}",
            f"${freight:,.0f}", ("Red Sea / Suez" if chokepoint else "Open sea")]


def route_rows():
    return [route_calc(*r) for r in ROUTE_DEFS]


def hub_for(origin):
    for name, country, e, cap, lf, eta, syn, liq, note in HUBS:
        if origin.startswith(name):
            return name
    return None


def delivered(origin, dest):
    """FOB LCOA for origin hub + freight + 3% insurance/brokerage."""
    h = hub_for(origin)
    for name, country, e, cap, lf, eta, syn, liq, note in HUBS:
        if name == h:
            fob = lcao(e, cap, lf, eta, syn, liq)
    res = route_calc(*[r for r in ROUTE_DEFS if r[1] == origin and r[2] == dest][0])
    freight = res[7]
    freight_t = float(freight.replace("$", "").replace(",", ""))
    return fob, freight_t, fob * 1.03 + freight_t


def ranking():
    out = []
    for rid, o, d, corr, chk, km in ROUTE_DEFS:
        fob, fr, delivered_cost = delivered(o, d)
        out.append([rid, o.replace(", Saudi Arabia", "").replace(", Oman", "")
                   .replace(", UAE", "").replace(", Egypt", "").replace(", Morocco", "")
                   .replace(", Namibia", "").replace(", Australia", "").replace(", Brazil", "")
                   .replace(", Chile", "").replace(", USA", "").replace(", Netherlands", "")
                   .replace(", Japan", "").replace(", India", ""),
                   d, f"${fob:,.0f}", f"${fr:,.0f}", f"${delivered_cost:,.0f}",
                   f"{delivered_cost - 490:+,.0f}"])
    return sorted(out, key=lambda r: float(r[5].replace("$", "").replace(",", "")))


if __name__ == "__main__":
    print("CRF", round(CRF_8_20, 4))
    print("BASE", round(lcao(BASE["e"], BASE["capex"], BASE["lf"], BASE["eta"], BASE["syn"], BASE["liq"]), 1))
    print("\nHUBS")
    for r in hub_rows():
        print(r[0], r[6])
    print("\nSENSITIVITY")
    for r in sens_rows():
        print(r[0], r[1], r[2])
    print("\nTRAJECTORY")
    for r in trajectory_rows():
        print(r[0], r[1], r[2], r[3])
    print("\nROUTES")
    for r in route_rows():
        print(r[0], r[4], r[5], r[8])
    print("\nRANKED")
    for r in ranking():
        print(r[0], r[1], "->", r[2], r[3], r[4], r[5], r[6])
