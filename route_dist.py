import math, json, csv, os

def hav(a, b):
    R = 6371.0088
    la1, lo1 = map(math.radians, a)
    la2, lo2 = map(math.radians, b)
    return 2 * R * math.asin(math.sqrt(math.sin((la2-la1)/2)**2
        + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))

ports = {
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
routes = [
 ("Yanbu, Saudi Arabia","Rotterdam, Netherlands"),
 ("Yanbu, Saudi Arabia","Singapore"),
 ("Duqm, Oman","Rotterdam, Netherlands"),
 ("Duqm, Oman","Singapore"),
 ("Fujairah, UAE","Rotterdam, Netherlands"),
 ("Mundra, India","Singapore"),
 ("Mundra, India","Rotterdam, Netherlands"),
 ("Ain Sokhna, Egypt","Rotterdam, Netherlands"),
 ("Agadir, Morocco","Algeciras, Spain"),
 ("Agadir, Morocco","Rotterdam, Netherlands"),
 ("Walvis Bay, Namibia","Rotterdam, Netherlands"),
 ("Nouadhibou, Mauritania","Rotterdam, Netherlands"),
 ("Gladstone, Australia","Tokyo, Japan"),
 ("Dampier, Australia","Singapore"),
 ("Dampier, Australia","Rotterdam, Netherlands"),
 ("Santos, Brazil","Rotterdam, Netherlands"),
 ("Mejillones, Chile","Long Beach, USA"),
 ("Santos, Brazil","Singapore"),
]
rows = []
for a, b in routes:
    km = hav(ports[a], ports[b])
    rows.append({"origin_port": a, "destination_port": b,
                 "great_circle_km": round(km),
                 "basis": "Great-circle distance between approximate port coordinates"})
out = "/root/.hermes/cache/scratch/bountix-reports/_routes_gc.json"
json.dump(rows, open(out, "w"), indent=1)
for r in sorted(rows, key=lambda x: -x["great_circle_km"]):
    print(f'{r["origin_port"][:30]:32} {r["destination_port"][:34]:36} {r["great_circle_km"]:>6}')