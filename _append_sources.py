import csv, json
P = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2bvown0142kc2phyr2xqr1_data.csv"
L = "/root/.hermes/cache/scratch/bountix-reports/ledger_cmx2bvown0142kc2phyr2xqr1.json"
S = [
(1,"Emergen Research","Global","All","publisher","Pharmaceutical Cold Chain Logistics Market (2025-2035)","report listing","accessed 2026","MS002 SHR001; methodology page"),
(2,"Grand View Research via ResearchAndMarkets","Global","Biologics","publisher","Biopharmaceutical Cold Chain Third Party Logistics Market Forecast to 2033","report listing","Oct 2025","MS007"),
(3,"Mordor Intelligence via GlobeNewswire","Global","All","publisher","Healthcare Cold Chain Logistics Market $118.34 Bn by 2032","press release","24 Nov 2026","MS005 MS006 MS013; regional share"),
(4,"Mordor Intelligence","Global","All","publisher","Healthcare Cold Chain Logistics Market Size & Share Analysis","report listing","2026","Temperature-band segmentation"),
(5,"DataM Intelligence via MarketResearch.com","Global","All","publisher","Global Pharmaceutical Cold Chain Logistics Market 2025-2033","report listing","2025","MS001; refrigerated share"),
(6,"Dataintelo","Global","All","publisher","Pharmaceuticals Cold Chain Logistics Market Size & Forecast 2025-2034","report listing","2026","MS003 MS012; shares"),
(7,"Insight Ace Analytic","Global","Vaccines","publisher","Global Vaccine Cold Chain Logistics Market 2025-2034","report listing","2025","MS008"),
(8,"TechSci Research","Global","Cell/gene therapy","publisher","Cell & Gene Therapy Cold Chain Logistics Market 2021-2031F","report listing","2026","MS009"),
(9,"Towards Healthcare","Global","Cell/gene therapy","publisher","Cell and Gene Therapy Cold Chain Logistics Market","article listing","2026","MS010 SHR003"),
(10,"Mordor Intelligence via ResearchAndMarkets","South America","All","publisher","Latin America Pharmaceutical Cold Chain Logistics 2020-2029","report listing","Feb 2024","MS016"),
(11,"Verified Market Research","South America","All","publisher","Latin America Pharmaceutical Cold Chain Logistics Market 2025-2033","report listing","Apr 2025","MS017"),
(12,"Grand View Research Horizon","South America","All","publisher","Latin America Pharmaceutical Logistics Market Outlook 2033","data listing","2026","Regional context"),
(13,"Mordor Intelligence","Europe","All","publisher","Europe Pharmaceutical Cold Chain Logistics Market 2026-2031","report listing","2026","MS015 SHR004 SHR005"),
(14,"Mordor Intelligence via ResearchAndMarkets","Europe","All","publisher","Europe Pharmaceutical Cold Chain Logistics 2019-2029","report listing","Feb 2024","MS014; 80% temp-controlled claim"),
(15,"Ken Research","Middle East & Africa","All","publisher","MEA Biopharmaceutical Logistics Market 2025-2032","report listing","2025","MS018; hub concentration; import dependence"),
(16,"Grand View Research Horizon","Middle East & Africa","All","publisher","MEA Biopharmaceutical Cold Chain 3PL Market Outlook 2033","data listing","2026","MS019"),
(17,"Market Data Forecast","North America","All","publisher","North America Healthcare Cold Chain Logistics Market 2026-2034","report listing","2026","MS011; US share"),
(18,"European Commission","Europe","All","regulator","Guidelines on Good Distribution Practice of Medicinal Products for Human Use","guideline","current","GDP 3.14 9.1 9.19"),
(19,"European Medicines Agency","Europe","All","regulator","Good distribution practice","web guidance","2024","GDP scope and certificates"),
(20,"WHO African Region","Middle East & Africa","Vaccines","public health","Mpox Continental Preparedness and Response Plan for Africa","PDF","Sep 2024","Cold chain mapping actions"),
(21,"PMC review","Middle East & Africa","Vaccines","academic","Vaccine cold chain and vaccine security review","article","online 2026","LMIC cold chain constraints"),
(22,"Schmit et al.","Global","Vaccines","academic","Development of a phase change material for vaccine transport without dry ice","Energy Storage 6(1) e557","2024","PCM -67 C plateau >48 h"),
(23,"Nature Communications","Global","General refrigerated","academic","Adaptive multi-temperature control enabled by phase-change materials","Nat Commun 14 5449","2023","Multi-temperature prototype"),
(24,"Bhatt Jain and Ng","Global","Vaccines","academic","Sustaining Vaccine Potency: glycerol-infused n-tetradecane PCM","Fluids 10 32","2025","20.6 h extension"),
(25,"Silas et al.","Global","Vaccines","academic","Nano-enhanced binary PCM for cold chain logistics","Int J Thermophys 46 197","2025","58:42 caprylic/capric acid"),
(26,"Growth Market Reports","Global","All","publisher","Cold Chain IoT Sensor Market Research Report 2033","report listing","2026","TS001 TS005"),
(27,"Future Market Insights","Global","All","publisher","IoT For Cold Chain Monitoring Market 2025-2035","report listing","2025","TS002 TS003 TS004"),
(28,"Theseus / Buzuleeva","Finland/EU","All","academic","Enhancing the cold supply chain for pharmaceuticals: IoT temperature monitoring","thesis","2024-2025","TS006 TS007 TS008"),
(29,"LinkedIn Pulse","Europe","All","industry commentary","Europe IoT Cold Chain Temperature Monitoring System Market","article","8 Jul 2025","TS009; low-confidence claim"),
(30,"Pharmaceutical Commerce","Global","All","trade press","The Pharma Cold Chain: More Visible More Sustainable and Colder","article","3 Apr 2024","TS010; visibility survey"),
(31,"Ken Research","South America","All","publisher","Brazil Cold Chain & Pharma Logistics Market 2025-2032","report listing","2025","MS020; capacity reference"),
(32,"BRI via GlobeNewswire","Global","All","publisher","Global Healthcare Cold Chain Logistics Market 2025-2034","press release","11 Nov 2026","MS004"),
]
urls = {str(s["id"]): s["url"] for s in json.load(open(L))["sources"]}
rows = []
for i, r in enumerate(csv.DictReader(open(P, newline="", encoding="utf-8"))):
    r.pop(None, None)
    if r["record_type"] != "source":
        rows.append(r)
for n, pub, reg, seg, kind, title, fmt, period, note in S:
    rows.append(dict(record_id=f"SRC{n:03d}", record_type="source", topic=pub, region=reg,
                     segment=seg, metric=title, value=kind, unit=fmt, period=period,
                     demand_code="", capacity_code="", gap_score="", source_ids=str(n),
                     methodology="", notes=note, url=urls[str(n)]))
fields = list(rows[0].keys())
with open(P, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader(); w.writerows(rows)
print("rows", len(rows), "sources", sum(1 for r in rows if r["record_type"] == "source"))
