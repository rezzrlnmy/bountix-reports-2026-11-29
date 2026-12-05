# -*- coding: utf-8 -*-
"""Employer cost-delta model for order cmx4culm901zvkc2pwncaxz20.
Formula (transparent, fully editable):
    Company cost = gross salary × multiplier
    multiplier = 1 + ite + ss + b + r
        ite = effective income-tax rate on band B gross (in-country law, EST)
        ss  = mandated employer social-security rate on employment (EST)
        b  = employment benefits load 9% (EST, representative for EU/NA)
        r  = exchange / contingency buffer 5% (EST)
US baseline = same structure with US rates (0.22 / 0.0765 / 0.09 / 0.05).
Bands: A $60k, B $100k, C $150k.  Source of estimates: model README note.
"""
import json, os
from data import COUNTRIES, SALARY_BANDS, RATES, US

OUT = "/root/.hermes/cache/scratch/bountix-reports"

def multiplier(r):
    return 1.0 + r["it"] + r["ss"] + r["b"] + r["r"]

def main():
    us_m = multiplier(US)
    rows = []
    for code, c in ((x["code"], x) for x in COUNTRIES):
        rates = RATES[code]
        m_ = multiplier(rates)
        us_m = multiplier(US)
        for band, gross in SALARY_BANDS:
            cost = gross * m_
            us_cost = gross * us_m
            rows.append(dict(country=code, band=band, gross=gross,
                             multiplier=round(m_, 4), employer_cost_usd=cost,
                             us_baseline_usd=us_cost,
                             delta_usd=round(cost - us_cost, 0),
                             delta_pct=round(100 * (cost / us_cost - 1), 2)))
    with open(os.path.join(OUT, "model.json"), "w", encoding="utf-8") as f:
        json.dump({"rows": rows, "US_mult": round(us_m, 4),
                   "formula": "cost = gross x (1 + ite + ss + b + r)",
                   "inputs": {"it": "effective rate (in-country)", "ss": "employer SS (EST)",
                              "b": "benefits load 9% (EST)", "r": "contingency 5% (EST)"},
                   "rates_source": "ESTILATED; details in report section 6"},
                  f, indent=2)

    # band-B delta vs US baseline, country order
    bandB = [r for r in rows if r["band"] == "B — senior / manager"]
    bandB.sort(key=lambda x: abs(x["delta_usd"]))
    print("US band-B cost = $%.0f (multiplier %.4f)" % (100000 * us_m, us_m))
    for r in bandB:
        print("%-3s %-6s mult=%.3f cost=$%9.0f delta=%+.0f (%+.1f%%)" % (
            r["country"], r["band"], r["multiplier"], r["employer_cost_usd"],
            r["delta_usd"], r["delta_pct"]))

    # sensitivity: +/-5pp on ite, band B
    sens = {}
    for code in ["MX", "TH", "EE", "SG", "AE", "KE"]:
        base = RATES[code]
        rates = {**base, "it": base["it"] - 0.05}
        low = 100000 * multiplier(rates)
        rates = {**base, "it": base["it"] + 0.05}
        high = 100000 * multiplier(rates)
        sens[code] = dict(low=round(low, 0), base=round(100000 * multiplier(base), 0),
                          high=round(high, 0))
    print("\nsensitivity band B (US $100k):", json.dumps(sens, indent=1))

    # CSV export for HR tools
    with open(os.path.join(OUT, "employer_cost_delta.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv_dict = None
        import csv
        w = csv.writer(f)
        w.writerow(["country", "band", "gross_usd", "multiplier", "employer_cost_usd",
                    "us_baseline_usd", "delta_usd", "delta_pct"])
        w.writerows([[r["country"], r["band"], r["gross"], r["multiplier"],
                      r["employer_cost_usd"], r["us_baseline_usd"], r["delta_usd"],
                      r["delta_pct"]] for r in rows])
    print("\nmodel.json + employer_cost_delta.csv + CSV written")

if __name__ == "__main__":
    import csv
    main()
