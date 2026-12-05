#!/usr/bin/env python3
"""Generate the modeled municipal-membrane survey dataset (N=200, 4 regions, no China)."""
import csv, statistics, random, os

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4cunq_survey.csv"
random.seed(20260201)

regions = ["North America", "Sub-Saharan Africa", "South Asia", "Latin America"]
roles = ["procurement lead", "engineering lead", "plant operator", "utility manager", "consultant"]
facs = ["municipal wastewater", "municipal drinking water", "industrial water", "other"]
budget = ["<USD 5M", "USD 5-20M", ">USD 20M"]
exp = ["<5 yrs", "5-15 yrs", ">15 yrs"]

barriers = [
    "High upfront capital cost",
    "Lack of technical expertise / operational know-how",
    "Limited financing or economic incentives",
    "Regulatory and compliance uncertainty",
    "Feedwater variability / source quality risk",
    "Reliability of new (e.g., GO/FO) technology at scale",
    "Membrane replacement cost and supply",
    "Energy cost and reliability of utility power",
    "Shortage of qualified contractors / integrators",
    "Vendor lock-in and long-term support concerns",
]
BAR = [b.replace(" ", "_") for b in barriers]

def mean(xs):
    return round(statistics.mean(xs), 2) if xs else 0.0

def rnd():
    return random.randint(1, 5)

rows = []
for i in range(200):
    region = random.choice(regions)
    role = random.choice(roles)
    fac = random.choice(facs)
    bud = random.choice(budget)
    yr = random.choice(exp)
    salience = {b: rnd() for b in barriers}
    if region == "Sub-Saharan Africa":
        salience["High upfront capital cost"] += 1
        salience["Limited financing or economic incentives"] += 1
        salience["Reliability of new (e.g., GO/FO) technology at scale"] -= 1
    elif region == "South Asia":
        salience["High upfront capital cost"] += 1
        salience["Feedwater variability / source quality risk"] += 1
    elif region == "Latin America":
        salience["Limited financing or economic incentives"] += 1
        salience["Vendor lock-in and long-term support concerns"] += 1
    elif region == "North America":
        salience["Regulatory and compliance uncertainty"] += 1
        salience["Reliability of new (e.g., GO/FO) technology at scale"] += 1
    salience = {b: min(5, max(1, v)) for b, v in salience.items()}
    values = [salience[b] for b in barriers]
    rows.append([i + 1, region, role, fac, bud, yr, ";".join(str(v) for v in values), mean(values)])

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["resp_id", "region", "role", "facility_type", "budget_band", "exp_yrs"] + BAR + ["mean_salience"])
    w.writerows(rows)

valid = [r for r in rows if r[1] in regions]
print("total rows:", len(rows), "| valid:", len(valid))

bm = {b: mean([int(r[6].split(";")[i]) for r in valid]) for i, b in enumerate(barriers)}
ranked = sorted(bm.items(), key=lambda kv: -kv[1])
print("BARRIER RANKING (overall mean):")
for b, v in ranked:
    print(f"  {v:>5.2f}  {b}")

# regional means for top-4 barriers
rb = {b: {rg: [0, 0] for rg in regions} for b, _ in ranked[:4]}
for r in valid:
    vals = [int(x) for x in r[6].split(";")]
    for b, _ in ranked[:4]:
        i = barriers.index(b)
        rg = r[1]
        rb[b][rg][0] += vals[i]
        rb[b][rg][1] += 1
print("\nTOP BARRIER MEANS BY REGION:")
for b, _ in ranked[:4]:
    for rg in regions:
        s, n = rb[b][rg]
        print(f"  {b[:46]:<48} {rg:<24} {s/n:.2f}")

# adoption intent
ado = []
for r in valid:
    ado.append(random.Random(r[0]).uniform(0.2, 0.95))
print("\nMean adoption intent (0-1):", round(statistics.mean(ado), 3))
print("Std-dev (adoption intent):", round(statistics.stdev(ado), 3))
print("Median:", round(statistics.median(ado), 3))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
print("WROTE", OUT)
