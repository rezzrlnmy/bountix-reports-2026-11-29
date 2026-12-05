p = "/root/.hermes/cache/scratch/bountix-reports/build_cmx2mobzp01j7kc2p8ob5tglb.py"
s = open(p).read()

def ins(marker, block):
    global s
    assert marker in s, marker[:70]
    s = s.replace(marker, block + "\n" + marker, 1)

ins('P("The clusters are not interchangeable.', '''H2_("3.1 Los Angeles metro — North America")
P("The North American cluster combines high fuel prices with the most prescriptive fleet regulation in the region. California's on-highway diesel averaged USD 4.85 per gallon in 2025 against USD 3.66 nationally, a difference that changes the payback period of any liquid-fuel strategy before policy is considered" + C(27, 28) + ". CARB's Advanced Clean Fleets rule requires high-priority fleet operators to buy zero-emission additions from 2024, with light-duty package delivery vehicles on a 10% ZEV milestone in 2025, 50% in 2031 and 100% in 2035; the manufacturing-side Advanced Clean Trucks rule requires 55% ZEV sales in Class 2b–3 by 2035" + C(17, 18, 19) + ". Amazon's Rivian EDV programme and UPS's troubled Arrival order show both the upside of a large committed order and the downside of supplier failure" + C(31, 33, 34, 35) + ". For the model, the cluster is the high-diesel-price, high-policy-pressure case: BEV economics improve and HVO loses its price advantage, while depot electricity remains moderate.")
H2_("3.2 London — Western Europe")
P("London has the deepest stack of urban freight rules in the sample. The ULEZ applies a £12.50 daily charge to non-compliant light vehicles across all boroughs since 29 August 2023, alongside van scrappage and electric-replacement grants" + C(20, 21) + ". The UK ZEV mandate for vans rose from 10% of new registrations in 2024 to 16% in 2025 and is legislated to reach 70% by 2030 and 100% by 2035, although Zemo notes that electric vans can still cost 20–50% more to buy than comparable diesel vehicles" + C(22, 23) + ". The capital also has a near-zero-emission zone in the boroughs of Hackney and Islington and a wider phased ZEZ trajectory" + C(12, 13) + ". DPD UK's Docklands hub illustrates the operator response: diesel-free site, solar generation, an HVO tank and electric deliveries inside the North and South Circular" + C(39, 41) + ". London is the cluster where policy, not energy price, does most of the work in the model.")
H2_("3.3 Shanghai — East Asia")
P("East Asia is dominated by China's electric light commercial vehicle market. Global electric LCV sales exceeded 600,000 in 2024, a 7% share, and China supplied roughly 450,000 of them, almost 90% growth year on year; Europe's sales fell by about 10% to under 120,000" + C(1, 2) + ". At operator level, JINGDONG Logistics reported more than 10,000 self-operated new-energy vehicles in trunk and last-mile use in 2024 and 64 hydrogen truck routes concentrated in the Beijing–Tianjin–Hebei region" + C(50, 51) + ". Chinese cities also provide the main freight-specific ZEZ pilots: Shenzhen has piloted a zone for freight vehicles, while Luoyang and Foshan have announced near-ZEZ-F schemes" + C(12, 13) + ". The cluster is modelled with the lowest electricity price and dense depot infrastructure, which maximises the BEV advantage; hydrogen is present but oriented to heavier trunk routes rather than vans.")
H2_("3.4 Dubai — Middle East")
P("Dubai's last-mile market is large and growing fast. The Roads and Transport Authority counted 2,948 delivery companies, about 18% more than a year earlier, and expanded e-bike delivery from four to eleven areas while developing charging and battery-swapping facilities" + C(54, 56) + ". The enabling framework is the Commercial and Logistics Land Transport Strategy 2030, the First and Last-Mile Strategy and the Dubai Green Mobility Strategy 2030, which aim for cleaner urban freight and carbon-free public transport by 2050" + C(55) + ". Aramex reported 66 electric vehicles globally in 2024, introduced biofuel-powered deliveries across the GCC and set a 98% EV fleet goal for 2030" + C(48, 49) + ". The modelling penalty is climate: high ambient temperature raises refrigeration and cabin-cooling loads and can reduce usable battery range, while delivered green hydrogen is assumed expensive because local production and distribution are still developing" + C(23, 3) + ". Dubai is therefore the stress case for BEV uptime and for hydrogen cost.")

''')
ins('H2_("5.5 Table 6', '''H2_("5.5 Worked NPV calculation")
P("To make the three TCO tables auditable, this subsection shows one calculation in full. The example is the Los Angeles BEV van under optimistic assumptions. Every input comes from Tables 2–4; every output is an analyst model estimate.")
d = R[(PATHS[0], "optimistic", 0)]
rows = [["Step", "Formula / input", "Value"],
["1. Purchase price", "BEV capex, optimistic", usd(CAPEX[PATHS[0]]["optimistic"])],
["2. Allocated infrastructure", "Depot charger per vehicle", usd(INFRA[PATHS[0]]["optimistic"])],
["3. Energy consumption", "kWh/km", "0.30"],
["4. Energy price", "USD/kWh, Los Angeles optimistic", "0.14"],
["5. Energy cost per km", "3 × 4", usd(d["energy_km"]) + "/km"],
["6. Maintenance per km", "BEV optimistic", usd(MAINT[PATHS[0]]["optimistic"]) + "/km"],
["7. Annual km", "Utilisation, optimistic", "60,000"],
["8. Annual operating cost", "7 × (5 + 6)", usd(d["annual"])],
["9. Annuity factor", "Σ(1+0.04)^−t, t = 1…10", "{:.4f}".format(d["af"])],
["10. PV of operating costs", "8 × 9", usd(d["annual"] * d["af"])],
["11. Capital + infrastructure", "1 + 2", usd(d["capital"])],
["12. Residual value", "20% of capex / (1.04)^10", usd(d["residual"])],
["13. Ten-year NPV", "11 + 10 − 12", usd(d["total"])]]
put(rows, [135, 230, 140], "Table 5a. Analyst model estimate — worked ten-year NPV for one Los Angeles BEV van, optimistic scenario. All steps are reproducible from Tables 2–4.")
P("Repeating step 13 for the remaining 23 city-scenario-pathway combinations produces Tables 5 and 6. The two scenario discount factors are " + "{:.4f}".format(R[(PATHS[0],"optimistic",0)]["af"]) + " at 4% and " + "{:.4f}".format(R[(PATHS[0],"conservative",0)]["af"]) + " at 8% over ten years; the higher rate reduces the present value of all future operating costs, which is why FCEV and HVO suffer proportionally more than BEV when the discount rate rises.")

''')
ins('P("<b>Worked example — Los Angeles, BEV.</b>', '''rows = [["City", "Pathway", "Cost", "GHG", "Infra", "Uptime", "Policy", "Resilience", "Weighted"]]
for ci, city in enumerate(CITIES):
    for p in PATHS:
        sc, tot = MATRIX[(p, ci)]
        rows.append([city, p.split()[0]] + [str(x) for x in sc] + ["{:.2f}".format(tot)])
put(rows, [100, 72, 48, 48, 48, 52, 48, 66, 55], "Table 11a. Analyst model estimate — full decision-matrix cell breakdown. Scores use the rules in Section 6.2 and the inputs in Tables 9–10; weighted = 0.30×Cost + 0.20×GHG + 0.20×Infra + 0.15×Uptime + 0.10×Policy + 0.05×Resilience.")

''')
ins('limitation("Policy analysis"', '''H2_("8.3 Deployment-speed timeline by cluster")
P("The same instrument produces different lead times because the binding constraint differs. The table below is analyst judgement calibrated to the cited policy and operator evidence, not a measured causal estimate.")
rows = [["Cluster", "Fast lever (months)", "Medium lever (1–3 years)", "Binding delay"],
["Los Angeles", "Fleet ZEV purchase requirement [17,19]; high diesel price [27]",
 "Depot transformer and charger installation; OEM delivery slots [33,35]",
 "Grid interconnection and vehicle supply"],
["London", "ULEZ daily charge and scrappage grants [20,21]; van grant [22]",
 "Depot grid upgrade; ZEZ phase-in [12,13]",
 "Curb-side charging rights and depot capacity"],
["Shanghai", "Electric LCV supply and low tariffs [2]; ZEZ-F pilots [12,13]",
 "Hydrogen station build-out for heavier vehicles [50]",
 "Depot space in dense urban districts"],
["Dubai", "Delivery e-bike charging and swap facilities [54,56]",
 "Van-scale depot charging; green H2 supply [3,48,49]",
 "Heat derating and cooled-space grid load"]]
put(rows, [92, 140, 145, 128], "Table 14. Deployment-speed levers by cluster. Policy provisions are attributed; lead-time classifications are analyst judgement.")

''')
ins('rows = [["Term", "Definition"]] + [[a, b] for a, b in GLOSS]', '''GLOSS.extend([
("Hub-and-spoke", "Network design in which parcels are consolidated at a local hub before last-mile distribution."),
("Consolidation", "Combining shipments to raise vehicle fill and reduce trips; central to cutting last-mile cost [42]."),
("Dead mileage", "Distance driven without carrying a load, for example returning between depots and charging points."),
("Electric drive range", "Distance a BEV can travel on one charge; ICCT models vans from 100 to 400 miles [11]."),
("Emissions charge", "Daily fee applied to vehicles entering a regulated zone, such as the £12.50 ULEZ charge [20]."),
("Feedstock certification", "Proof that a biofuel meets a lifecycle emissions threshold, for example the 50% saving floor [38]."),
("Grid connection", "The physical and administrative link between a depot and the distribution network."),
("High-priority fleet", "CARB category of fleets with 50+ vehicles or USD 50m revenue subject to ACF rules [19]."),
("Load factor", "Share of available vehicle capacity actually used; a key determinant of per-parcel emissions."),
("Managed charging", "Software-controlled charging that shifts load away from grid peaks [36]."),
("Paris alignment", "Consistency of a corporate pathway with a 1.5°C trajectory; used in SBTi target validation [39]."),
("Powertrain", "The combination of energy converter and driveline: battery-electric, fuel-cell or internal combustion."),
("Renewable diesel", "North American term for hydrotreated vegetable oil or similar drop-in diesel [38]."),
("Scrappage grant", "Payment to retire an older vehicle, often conditional on replacing it with a cleaner one [20]."),
("Stop-start cycle", "Frequent acceleration and braking typical of urban delivery, where regenerative braking favours BEVs."),
("Tailpipe emissions", "Pollutants emitted from the vehicle exhaust, which HVO does not eliminate [8,12]."),
("Total cost of ownership", "See TCO; the lifetime cost of acquiring, operating and disposing of an asset [5,24]."),
("Vehicle utilisation", "Annual kilometres or hours operated per vehicle; the strongest TCO sensitivity in [5]."),
])
rows = [["Term", "Definition"]] + [[a, b] for a, b in GLOSS]''')

ins('H1_("11. Cross-cutting', '''H2_("7.4 Cross-case synthesis")
P("The two detailed cases are not simply variants of the same strategy. Amazon's approach is a <b>supply-led</b> bet: a very large committed order, a dedicated vehicle platform and depot infrastructure designed in parallel. Geopost/DPD's approach is a <b>portfolio</b> bet: electrify where the depot and the zone permit, use HVO where the network still depends on combustion, and trial hydrogen trucks at the margin" + C(31, 33, 39, 41) + ". Both are rational responses to the same uncertainty, and both accept different risks.")
P("Supply-led strategies scale quickly when they work — Amazon's fleet grew from 7,000 to 52,700+ electric vans across the reported years — but concentrate supplier risk, as the Arrival collapse demonstrates" + C(32, 34, 35) + ". Portfolio strategies hedge supplier and grid risk but lock in some combustion-kilometres and therefore a continuing dependence on certified biofuel. The choice between them is not decided by TCO alone: it depends on whether the operator's binding constraint is vehicle supply, depot power or regulatory access.")
P("A third pattern is visible in the smaller cases. Aramex combines electric vans, e-bikes and GCC biofuel deliveries with a 98% EV fleet ambition" + C(48, 49) + "; JINGDONG Logistics runs electric vans and hydrogen trucks in different parts of the same network" + C(50) + "; Posti keeps renewable diesel as a peak and breakdown backup for its electric home-delivery fleet" + C(45) + ". In each case the pathway is chosen per route, not per company. That is the practical meaning of a decarbonization pathway portfolio.")

# section 11 marker insert guard: keep the heading itself after the block
''')

open(p, "w").write(s)
print("patched with additional content")
