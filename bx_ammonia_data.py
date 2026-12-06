"""Data module: route economics and capacity tables for the green ammonia report."""
import csv, json, math, os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "bountix_cmxb16utc00n0o30xvvhrznxg")

def hav(a, b):
    R = 6371.0088
    la1, lo1 = map(math.radians, a)
    la2, lo2 = map(math.radians, b)
    return 2 * R * math.asin(math.sqrt(math.sin((la2-la1)/2)**2
        + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))

PORTS = {
 "Yanbu, Saudi Arabia": (24.09, 38.07),
 "Fujairah, UAE": (25.12, 56.35),
 "Jebel Ali, UAE": (25.01, 55.06),
 "Duqm, Oman": (19.93, 57.68),
 "Mundra, India": (22.83, 70.05),
 "Ain Sokhna, Egypt": (22.28, 32.35),
 "Gladstone, Australia": (-23.83, 151.26),
 "Dampier, Australia": (-20.72, 116.72),
 "Santos, Brazil": (-23.96, 46.33),
 "Mejillones, Chile": (-23.10, -70.40),
 "Walvis Bay, Namibia": (-22.96, 14.51),
 "Nouadhibou, Mauritania": (-20.93, -17.03),
 "Agadir, Morocco": (30.44, -9.60),
 "Rotterdam, Netherlands": (51.95, 4.14),
 "Antwerp-Bruges, Belgium": (51.35, 4.10),
 "Hamburg, Germany": (53.55, 9.99),
 "Marseille, France": (43.29, 5.37),
 "Algeciras, Spain": (36.13, -5.45),
 "Singapore": (1.26, 103.84),
 "Tanjung Pelepas, Malaysia": (1.37, 103.55),
 "Tokyo, Japan": (35.68, 139.69),
 "Kobe, Japan": (34.69, 135.19),
 "Long Beach, USA": (33.75, -118.19),
 "Houston, USA": (29.75, -95.02),
}

ROUTES = [
 ("Yanbu, Saudi Arabia", "Rotterdam, Netherlands", "Middle East to North Europe (Suez)"),
 ("Yanbu, Saudi Arabia", "Singapore", "Middle East to Southeast Asia (Indian Ocean)"),
 ("Duqm, Oman", "Rotterdam, Netherlands", "Gulf of Oman to North Europe (Suez)"),
 ("Duqm, Oman", "Singapore", "Gulf of Oman to Southeast Asia"),
 ("Fujairah, UAE", "Rotterdam, Netherlands", "UAE to North Europe (Suez)"),
 ("Mundra, India", "Singapore", "West India to Southeast Asia"),
 ("Mundra, India", "Rotterdam, Netherlands", "West India to North Europe (Suez)"),
 ("Ain Sokhna, Egypt", "Rotterdam, Netherlands", "Egyptian Red Sea to North Europe (Suez)"),
 ("Agadir, Morocco", "Algeciras, Spain", "Atlantic Morocco to Iberian gateway"),
 ("Agadir, Morocco", "Rotterdam, Netherlands", "Atlantic Morocco to North Europe"),
 ("Walvis Bay, Namibia", "Rotterdam, Netherlands", "South West Africa to North Europe"),
 ("Nouadhibou, Mauritania", "Rotterdam, Netherlands", "North West Africa to North Europe"),
 ("Gladstone, Australia", "Tokyo, Japan", "Queensland to Northeast Asia"),
 ("Dampier, Australia", "Singapore", "Pilbara to Southeast Asia"),
 ("Dampier, Australia", "Rotterdam, Netherlands", "Pilbara to North Europe"),
 ("Santos, Brazil", "Rotterdam, Netherlands", "Brazil to North Atlantic"),
 ("Mejillones, Chile", "Long Beach, USA", "Chilean Pacific to US West Coast"),
 ("Santos, Brazil", "Singapore", "Brazil to Southeast Asia"),
]

ROUTE_FACTOR = 1.25       # routing/weather/stoppage multiplier on great-circle km
SPEED_KT = 15.0
KM_PER_DAY = SPEED_KT * 1.852 * 24
DAY_COST = 150000.0        # USD per day at sea, incl. fuel, crew, capital charge (estimate)
CARGO_T = 50000.0         # tonnes NH3 per large ammonia carrier
PORT_DAYS = 4.0           # port and canal/stowage days per voyage (estimate)

def route_rows():
    rows = []
    for origin, dest, label in ROUTES:
        gc = hav(PORTS[origin], PORTS[dest])
        sea = gc * ROUTE_FACTOR
        days = sea / KM_PER_DAY + PORT_DAYS
        cost = DAY_COST * days / CARGO_T
        rows.append({
            "route_id": f"R{len(rows)+1:02d}",
            "origin_port": origin,
            "destination_port": dest,
            "corridor": label,
            "great_circle_km": round(gc),
            "routed_km_assumed": round(sea),
            "routing_factor_assumed": ROUTE_FACTOR,
            "speed_kt_assumed": SPEED_KT,
            "seaway_days_assumed": round(days, 1),
            "cargo_t_assumed": CARGO_T,
            "freight_usd_per_t_assumed": round(cost, 1),
            "basis": "Great-circle distance between approximate port coordinates; routing, speed, day cost, cargo and port days are modelling assumptions",
        })
    return rows

def capacity_rows():
    return [
        {"region": "Middle East", "commissioned_low_emission_nh3_mtpa_2024": 0.0, "announced_fid_mtpa_2030": 2.5, "announced_total_mtpa_2030": 11.0, "note": "NEOM 1.2 Mt (2.2 GW) and Yanbu 4 GW hub; FID-stage and FEED projects dominate"},
        {"region": "Africa", "commissioned_low_emission_nh3_mtpa_2024": 0.0, "announced_fid_mtpa_2030": 1.0, "announced_total_mtpa_2030": 12.0, "note": "Hive Coega 1 Mt by 2029, Prieska 0.5 Mt by 2030, Hyphen Namibia; DACC/permits are the constraint"},
        {"region": "Asia Pacific", "commissioned_low_emission_nh3_mtpa_2024": 0.1, "announced_fid_mtpa_2030": 1.0, "announced_total_mtpa_2030": 15.0, "note": "AM Green 0.5 Mt Kakinada; ACME Odisha up to 0.4 Mt from 2028; Songyuan phase 1 operating from Dec 2025"},
        {"region": "Latin America", "commissioned_low_emission_nh3_mtpa_2024": 0.0, "announced_fid_mtpa_2030": 0.2, "announced_total_mtpa_2030": 6.0, "note": "ATOME La Villeta 0.26 Mt CaNH4; Chile and Brazil project pipelines"},
        {"region": "Europe", "commissioned_low_emission_nh3_mtpa_2024": 0.0, "announced_fid_mtpa_2030": 0.3, "announced_total_mtpa_2030": 7.0, "note": "Distributed small/medium projects; largest is Stegra DRI 740 MW electrolyser, not ammonia"},
        {"region": "North America", "commissioned_low_emission_nh3_mtpa_2024": 0.0, "announced_fid_mtpa_2030": 0.2, "announced_total_mtpa_2030": 5.0, "note": "US Gulf and Canada projects; blue ammonia dominates near-term supply"},
        {"region": "Rest of world", "commissioned_low_emission_nh3_mtpa_2024": 0.0, "announced_fid_mtpa_2030": 0.0, "announced_total_mtpa_2030": 2.0, "note": "Residual announced capacity; low confidence"},
    ]

def sensitivity_rows():
    crf = 0.10
    om_per_kw = 15.0
    rows = []
    for label, e, capex, lf, eff in [
        ("Low-cost / low CAPEX", 25.0, 600, 0.60, 0.68),
        ("Base", 45.0, 900, 0.50, 0.62),
        ("High-cost / high CAPEX", 90.0, 1400, 0.45, 0.60),
        ("Base, electricity +USD 10/MWh", 55.0, 900, 0.50, 0.62),
        ("Base, electricity -USD 10/MWh", 35.0, 900, 0.50, 0.62),
        ("Base, CAPEX +30%", 45.0, 1170, 0.50, 0.62),
        ("Base, CAPEX -30%", 45.0, 630, 0.50, 0.62),
        ("Base, load factor 40%", 45.0, 900, 0.40, 0.62),
        ("Base, load factor 60%", 45.0, 900, 0.60, 0.62),
        ("Base, 60% efficiency", 45.0, 900, 0.50, 0.60),
        ("Base, 70% efficiency", 45.0, 900, 0.50, 0.70),
    ]:
        kwh_per_kg = 33.333 / eff
        annual_kg_per_kw = 8760 * lf / kwh_per_kg
        h2 = e / 1000.0 * kwh_per_kg + (crf * capex + om_per_kw) / annual_kg_per_kw
        lcoa = h2 / 5.67 * 1000.0 + 80.0
        rows.append({"case": label, "electricity_usd_per_mwh": e, "capex_usd_per_kw": capex,
                     "load_factor": lf, "efficiency": eff, "h2_lcoh_usd_per_kg": round(h2, 3),
                     "lcoa_usd_per_t": round(lcoa, 1)})
    return rows

def main():
    os.makedirs(BASE, exist_ok=True)
    routes = route_rows()
    cap = capacity_rows()
    sens = sensitivity_rows()
    with open(os.path.join(OUT + "_route_economics.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(routes[0].keys()))
        w.writeheader(); w.writerows(routes)
    with open(os.path.join(OUT + "_capacity_pipeline.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cap[0].keys()))
        w.writeheader(); w.writerows(cap)
    with open(os.path.join(OUT + "_cost_sensitivity.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sens[0].keys()))
        w.writeheader(); w.writerows(sens)
    print("routes", len(routes), "capacity", len(cap), "sensitivity", len(sens))
    for r in routes[:4]:
        print(r["route_id"], r["great_circle_km"], r["routed_km_assumed"], r["seaway_days_assumed"], r["freight_usd_per_t_assumed"])
    for r in sens[:3]:
        print(r)

if __name__ == "__main__":
    main()