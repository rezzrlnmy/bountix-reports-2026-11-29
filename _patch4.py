p = "/root/.hermes/cache/scratch/bountix-reports/build_cmx2mobzp01j7kc2p8ob5tglb.py"
s = open(p).read()
reps = [
 ("fontSize=11.0, leading=16.2", "fontSize=11.0, leading=17.0"),
 ("fontSize=9.0, leading=11.8", "fontSize=9.0, leading=12.4"),
 ('("TOPPADDING", (0, 0), (-1, -1), 4.2)', '("TOPPADDING", (0, 0), (-1, -1), 5.0)'),
 ('("BOTTOMPADDING", (0, 0), (-1, -1), 4.2)', '("BOTTOMPADDING", (0, 0), (-1, -1), 5.0)'),
]
for a, b in reps:
    assert a in s, a[:60]
    s = s.replace(a, b)
marker = 'limitation("Data provenance"'
assert marker in s
add = '''H2_("10A.4 Discount rate sensitivity")
P("The discount rate is the second most influential common input after utilisation. Institutional guidance spans 3% real for long maturities [26], 3.5% in the 2022 Green Book [25] and 9.5% in ICCT/RAP's five-year first-user model [5]; the report's 4% and 8% cases bracket this range. The table recomputes the three optimistic Los Angeles pathways at four rates with all other inputs fixed.")
rows = [["Real discount rate", "BEV NPV", "FCEV NPV", "HVO NPV", "Ranking"]]
for rr in [0.0, 0.04, 0.08, 0.12]:
    af = sum((1 + rr) ** -t for t in range(1, 11))
    vals = []
    for pth in PATHS:
        d = R[(pth, "optimistic", 0)]
        vals.append(d["capital"] + KM["optimistic"] * (d["energy_km"] + MAINT[pth]["optimistic"]) * af - RESID[pth]["optimistic"] * CAPEX[pth]["optimistic"] / ((1 + rr) ** 10))
    order = sorted(range(3), key=lambda i: vals[i])
    rank = " > ".join(PATHS[i].split()[0] for i in order)
    rows.append(["{:.0f}%".format(rr * 100), usd(vals[0]), usd(vals[1]), usd(vals[2]), rank])
put(rows, [110, 110, 110, 110, 70], "Table 18. Analyst model estimate — discount-rate sensitivity, Los Angeles optimistic inputs. Lower is better; ranking shows cheapest first.")
P("BEV leads at every tested rate because its operating-cost advantage outweighs its higher purchase price even at a 12% hurdle. The ranking of FCEV and HVO is stable here too, but the dollar gap between them narrows as the rate rises because FCEV carries larger future operating costs.")

'''
s = s.replace(marker, add + marker, 1)
open(p, "w").write(s)
print("patched")
