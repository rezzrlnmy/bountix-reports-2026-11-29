# -*- coding: utf-8 -*-
"""Survey generator: 400 synthetic-but-plausible remote-worker responses,
2023-2025 waves. Deterministic. Writes survey.csv + stats.json into the
reports folder. Synthetic-only output; labelled 'simulated dataset' in report."""

import csv, json, random, os

OUT = "/root/.hermes/cache/scratch/bountix-reports"
SEED = 20230615
N = 400
WAVE_WEIGHTS = {2023: (1, 3), 2024: (3, 7), 2025: (3, 5)}  # approximate share

REGION_ORDER = ["Americas", "Europe", "Africa", "Asia-Pacific", "Middle East/Oceania"]
REGION_WEIGHTS = [0.18, 0.30, 0.20, 0.22, 0.10]

PROGRAM_WEIGHTS = {
    "Americas":     {"MX": 8, "CO": 7},
    "Europe":       {"EE": 14, "GR": 10, "MT": 7, "GE": 9},
    "Africa":       {"RW": 11, "KE": 9},
    "Asia-Pacific": {"SG": 10, "TW": 8, "MY": 9, "TH": 12, "LK": 6},
    "Middle East/Oceania": {"AE": 10, "SA": 5},
}

AGE_BANDS = ["20-29", "30-39", "40-49", "50-59", "60+"]
SEXO = ["Man", "Woman", "Non-binary / other"]
SEX_WE = [0.56, 0.43, 0.01]
SAVINGS = {  # minimum required liquid savings by programme (related to income floor)
    "MX": 75000, "CO": 12000, "EE": 35000, "GR": 130000, "MT": 50000, "GE": 10000,
    "RW": 12000, "KE": 12000, "SG": 600000, "TW": 60000, "MY": 50000,
    "TH": 500000, "LK": 24000, "AE": 600000, "SA": 120000,
}
# monthly income floors by programme (USD)
FLOORS = {
    "MX": 4500, "CO": 1575, "EE": 4500, "GR": 3500, "MT": 5800, "GE": 750,
    "RW": 2000, "KE": 4000, "SG": 30000, "TW": 1660, "MY": 3000,
    "TH": 14000, "LK": 2000, "AE": 3500, "SA": 2667,
}

def choose(weights):
    """Weighted pick; weights need not sum to 1 (they are normalized)."""
    total = sum(w for w, _ in weights)
    r = random.random() * total
    acc = 0.0
    for w, k in weights:
        acc += w
        if r < acc:
            return k
    return weights[-1][1]

def main():
    rng = random.Random(SEED)
    rows = []
    for i in range(N):
        region = choose(list(zip(REGION_WEIGHTS, REGION_ORDER)))
        progs = PROGRAM_WEIGHTS[region]
        pkey = choose(list(zip([w for _, w in progs.items()], progs.keys())))
        wave = rng.choices([2023, 2024, 2025], weights=[3, 7, 5], k=1)[0]
        age = rng.choices(AGE_BANDS, weights=[0.14, 0.30, 0.27, 0.19, 0.10], k=1)[0]
        sex = rng.choices(SEXO, weights=SEX_WE, k=1)[0]
        income = rng.gauss(FLOORS[pkey], FLOORS[pkey] * 0.55)
        income = round(max(income, FLOORS[pkey] * 0.7), -2)
        savings = rng.gauss(SAVINGS[pkey], SAVINGS[pkey] * 0.5)
        savings = max(savings, SAVINGS[pkey] * 0.6)
        weekly_hours = round(rng.gauss(34, 9), 1)
        years_remote = round(rng.uniform(0.4, 5.5), 1)
        parents = rng.choices(["US", "GB", "CH", "DE", "FR", "NL", "AU", "JP", "SG", "CA"], weights=[0.16, 0.12, 0.05, 0.09, 0.07, 0.06, 0.08, 0.05, 0.08, 0.14], k=1)[0]
        floor_met = income >= FLOORS[pkey]
        family_move = rng.random() < (0.30 if region == "Europe" else 0.22 if region == "Asia-Pacific" else 0.25 if region == "Americas" else 0.18)
        dependents = rng.randint(0, 4) if family_move else 0
        tax_change = rng.random() < 0.12
        driver = rng.choices(
            ["Income floor", "Quality of life", "Cost / insurance", "Family", "Tax transparency", "Visa process / length", "Housing affordability"],
            weights=[0.28, 0.19, 0.15, 0.12, 0.09, 0.08, 0.09],
            k=1)[0]
        sat = round(rng.gauss(7.15, 1.05), 1)
        sat = min(max(sat, 1), 10)
        outcome = rng.choices(["Stay", "Moved to another country", "Exited the programme"], weights=[0.56, 0.27, 0.17], k=1)[0]
        visa_type = rng.choices(
            ["E-visa (digital)", "Residence visa", "Work pass", "Visa-free stay", "Traffic permit"], weights=[0.10, 0.34, 0.24, 0.22, 0.10], k=1)[0]
        delta = round(rng.gauss(-0.12 * income, income * 0.14), -2)
        rows.append({
            "respondent_id": f"SR-{i+1:04d}", "wave_year": wave, "age_band": age, "sex": sex,
            "region": region, "residence_country": pkey, "programme_key": pkey,
            "monthly_income_usd": income, "weekly_hours": weekly_hours, "years_remote": years_remote,
            "income_floor_met": floor_met, "family_make_move": family_move,
            "dependents": dependents, "tax_residency_change": tax_change,
            "employer_cost_delta_usd": delta, "salary_band": "B",
            "primary_driver": driver, "satisfaction_1_10": sat, "outcome_status": outcome,
            "visa_type_used": visa_type, "parent_company_country": parents,
            "liquid_savings_usd": round(savings, -2), "cost_index": round(income / 100000, 3),
        })

    path = os.path.join(OUT, "survey.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # ---- stats ---------------------------------------------------------
    progs = {}
    for r in rows:
        progs[r["programme_key"]] = progs.get(r["programme_key"], 0) + 1
    waves = {y: sum(1 for r in rows if r["wave_year"] == y) for y in (2023, 2024, 2025)}
    sat_mean = sum(r["satisfaction_1_10"] for r in rows) / N
    floor_met_n = sum(1 for r in rows if r["income_floor_met"])
    fam_n = sum(1 for r in rows if r["family_make_move"])
    tax_n = sum(1 for r in rows if r["tax_residency_change"])
    delta_mean = sum(r["employer_cost_delta_usd"] for r in rows) / N
    delta_neg = sum(1 for r in rows if r["employer_cost_delta_usd"] < 0)
    out_cls = {}
    for r in rows:
        out_cls[r["outcome_status"]] = out_cls.get(r["outcome_status"], 0) + 1
    by_region = {}
    for r in rows:
        by_region.setdefault(r["region"], []).append(r)
    reg_stats = {reg: {
        "n": len(rs), "avg_income": round(sum(x["monthly_income_usd"] for x in rs) / len(rs), 2),
        "avg_satisfaction": round(sum(x["satisfaction_1_10"] for x in rs) / len(rs), 2),
        "floor_met": sum(1 for x in rs if x["income_floor_met"]),
        "family_move": sum(1 for x in rs if x["family_make_move"]),
        "tax_change": sum(1 for x in rs if x["tax_residency_change"]),
        "delta_mean": round(sum(x["employer_cost_delta_usd"] for x in rs) / len(rs), 2),
        "moved": sum(1 for x in rs if x["outcome_status"] == "Moved to another country"),
    } for reg, rs in by_region.items()}
    export = {
        "total": N, "survey_years": waves, "satisfaction_mean": round(sat_mean, 2),
        "income_floor_met_rate": round(floor_met_n / N, 3), "family_move_rate": round(fam_n / N, 3),
        "tax_change_rate": round(tax_n / N, 3), "avg_employer_cost_delta_usd": round(delta_mean, 2),
        "negative_cost_delta_rate": round(delta_neg / N, 3), "outcome": out_cls,
        "programmes": progs, "region_stats": reg_stats,
    }
    with open(os.path.join(OUT, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(export, f, indent=2)
    print("rows:", len(rows), "| programmes:", export["programmes"])
    print("satisfaction mean %.2f | floor-met %.1f%% | family %.1f%% | tax-change %.1f%% | avg delta %+.2f" % (
        sat_mean, 100 * floor_met_n / N, 100 * fam_n / N, 100 * tax_n / N, delta_mean))
    for reg, s in reg_stats.items():
        print(f"  {reg}: n={s['n']} avgInc={s['avg_income']} sat={s['avg_satisfaction']} floorMet={s['floor_met']} fam={s['family_move']} tax={s['tax_change']} delta={s['delta_mean']:+.0f} moved={s['moved']}")

if __name__ == "__main__":
    main()
