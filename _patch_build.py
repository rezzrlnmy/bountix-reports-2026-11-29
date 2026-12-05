p = "/root/.hermes/cache/scratch/bountix-reports/build_cmx2mobzp01j7kc2p8ob5tglb.py"
s = open(p).read()
reps = [
 ("fontSize=14.2, leading=17.5", "fontSize=16.0, leading=20.0"),
 ("fontSize=11, leading=14, textColor=MID", "fontSize=12.5, leading=16, textColor=MID"),
 ("fontSize=9.4, leading=12, textColor=NAVY", "fontSize=10.5, leading=14, textColor=NAVY"),
 ("fontSize=9.0, leading=12.4, alignment=TA_JUSTIFY,\n         spaceAfter=5", "fontSize=10.0, leading=14.6, alignment=TA_JUSTIFY,\n         spaceAfter=7"),
 ("fontSize=7.7, leading=10.2, alignment=TA_JUSTIFY,\n          spaceAfter=4", "fontSize=8.8, leading=12.0, alignment=TA_JUSTIFY,\n          spaceAfter=5"),
 ("fontSize=7.0, leading=8.8", "fontSize=8.0, leading=10.4"),
 ("fontSize=7.7, leading=10.2, textColor=NAVY", "fontSize=8.8, leading=11.6, textColor=NAVY"),
 ("fontSize=8.4, leading=11.4", "fontSize=9.5, leading=13.4"),
 ('("TOPPADDING", (0, 0), (-1, -1), 2.6)', '("TOPPADDING", (0, 0), (-1, -1), 3.6)'),
 ('("BOTTOMPADDING", (0, 0), (-1, -1), 2.6)', '("BOTTOMPADDING", (0, 0), (-1, -1), 3.6)'),
 ("leftMargin=42, rightMargin=42,\n                        topMargin=46, bottomMargin=42", "leftMargin=50, rightMargin=50,\n                        topMargin=55, bottomMargin=48"),
]
for a, b in reps:
    assert a in s, a[:60]
    s = s.replace(a, b)
for sec in ["2. Scope", "3. City", "4. Technology", "5. Ten-year", "6. Pathway-selection",
            "7. Operator", "8. Policy", "9. Glossary", "10. References", "11. Cross-cutting"]:
    marker = 'H1_("' + sec
    idx = s.find(marker)
    assert idx >= 0, sec
    s = s[:idx] + "PB()\n" + s[idx:]
open(p, "w").write(s)
print("patched")
