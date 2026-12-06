# -*- coding: utf-8 -*-
"""Sections 6-7: transport and storage, and the trade-route assessment."""
from reportlab.lib.units import inch
from reportlab.platypus import PageBreak, Image, Spacer
from bnd_lib import (h1, h2, h3, bullets, table, source, note, callout, RouteFlow,
                    S, P, B)
import bnd_data as d

FIG = "/root/.hermes/cache/scratch/bountix-reports/"


def _fig(name, cap, width=6.69):
    return [Image(FIG + name, width=width * inch, height=width * 0.42 * inch), Spacer(1, 2),
            P(cap, "caption")]


def _short(s):
    return (s.replace(", Saudi Arabia", "").replace(", Oman", "").replace(", UAE", "")
            .replace(", Egypt", "").replace(", Morocco", "").replace(", Namibia", "")
            .replace(", Mauritania", "").replace(", Australia", "").replace(", Brazil", "")
            .replace(", Chile", "").replace(", USA", "").replace(", Netherlands", "")
            .replace(", Japan", "").replace(", India", ""))


def section_6():
    return [
        *h1("6", "Transport and storage options",
           "Liquid ammonia, alternative carriers, and what the shipping leg actually costs"),
        h2("6.1 Why ammonia is the default carrier"),
        P("Ammonia is liquid at -33 C at atmospheric pressure, or at 8-10 bar at ambient temperature. It has a "
          "lower heating value of 18.6 GJ/t (5.17 MWh/t), about 2.17 times less energy per tonne than VLSFO's "
          "11.20 MWh/t, but it is storable in the large welded tanks and the existing tanker fleet that the "
          "fertilizer industry has used for a century. Hydrogen requires liquefaction at -253 C or compression "
          "to 350-700 bar; methanol requires carbon or CO2 and is less energy-dense per cubic metre. For a "
          "trade corridor, the relevant question is not the best molecule in the laboratory but the cheapest "
          "molecule that can be loaded, held, shipped and unloaded at scale without a new safety regime.", "body"),
        P("The cost of the carrier is therefore an infrastructure question as much as a chemistry question. "
          "A new import terminal can cost hundreds of millions of dollars and take four to six years; an "
          "existing fertilizer terminal can be adapted at a fraction of that. This is why the report treats "
          "port readiness as a gate on the corridor ranking, not as a footnote.", "body"),
        h2("6.2 Storage and shipping options compared"),
        table(["Option", "Physical form", "Energy per unit", "Boil-off / loss", "Infrastructure maturity",
               "Best use", "Key constraint"],
              [["Liquid ammonia (semi-refrigerated)", "Liquid at -33 C, atmospheric",
                "18.6 GJ/t", "0.1-0.3%/day", "High: fertilizer tankers and terminals",
                "Bulk export to fertilizer and power", "Cold chain, safety code, boil-off"],
               ["Pressurized ammonia", "Liquid at 8-10 bar", "18.6 GJ/t", "Low pressure relief only",
                "Medium: smaller tanks, limited fleet", "Regional and inland distribution",
                "Weight, tank cost, pressure relief"],
               ["Ammonia via existing terminals", "Liquid", "18.6 GJ/t", "As above",
                "High where fertilizer terminals exist", "Feeder and backhaul trades",
                "Terminal acceptance and offtake"],
               ["Liquid organic hydrogen carrier (LOHC)", "Liquid organic, 200-300 bar release",
                "Hydrogen only, lower per litre", "Negligible; process heat",
                "Low: pilot and demonstration", "Niche H2 transport where NH3 is unacceptable",
                "Cracking energy, capital, volume"],
               ["Methanol / e-methanol", "Liquid at ambient", "19.9 GJ/t", "Low",
                "Medium: existing fuel and chemical infrastructure",
                "Marine fuel, chemical feedstock", "Carbon/CO2 source, cost per GJ"],
               ["Compressed hydrogen", "Gas at 350-700 bar", "33.3 kWh/kg H2", "Compression heat",
                "Low for bulk; high for local", "Local refueling, small volumes",
                "Volume, weight, compression energy"]],
              [1.45, 1.25, 0.95, 1.15, 1.45, 1.35, 1.35], align=["L", "L", "L", "L", "L", "L", "L"]),
        source("Author's compilation. Energy values from IEA (Global Hydrogen Review 2025) and standard propulsion "
               "references; boil-off and maturity assessments are indicative and reflect the public project record "
               "as of 2026."),
        h2("6.3 Cracking: the hidden cost of selling hydrogen"),
        P("If the buyer wants hydrogen rather than ammonia, the ammonia must be cracked. Cracking is reversible "
          "in principle but not free: it requires heat, a catalyst and a purge loop, and the overall efficiency "
          "from ammonia to hydrogen is typically in the 60-70% range on an LHV basis. A simple back-of-envelope "
          "is that a USD 728/t ammonia price becomes USD 728/(0.65 x 5.63) = about USD 200/kg H2 before cracking "
          "cost, and cracking adds roughly USD 1.5-2.5/kg H2 for heat, equipment and losses. That is a "
          "USD 50-80/kg H2 all-in, which is why ammonia is a poor carrier for hydrogen-intensive uses unless the "
          "buyer has a cracking asset or the alternative is far more expensive.", "body"),
        P("This is the quantitative reason the market segments by offtaker. A fertilizer plant wants ammonia and "
          "captures the full molecule. A refinery or steel plant may want hydrogen and must pay for cracking. "
          "A power buyer may co-fire ammonia and needs very pure material with strict NOx and N2O controls. "
          "The same USD 728/t can be a premium product in one chain and a marginal one in another.", "body"),
        h2("6.4 Shipping economics and the vessel fleet"),
        P("The ammonia tanker fleet is small relative to the project pipeline. The Ammonia Energy Association's "
          "LEAD assessment reported around 170 ocean-going vessels capable of carrying ammonia, of which about "
          "72 were ammonia-specific, with most in the mid-size gas carrier class of about 38,000 m3 (25.9 kt). "
          "Around 63 new ammonia carriers had been announced and 41 ordered, with the orderbook concentrated in "
          "very large gas carriers of 84,000 m3 or more (57.3 kt). At the end of 2025 only three ammonia-capable "
          "vessels were in service, and the first ocean-going ammonia-fuelled newbuild, Exmar's 46,000 m3 "
          "Antwerpen, was delivered in 2026 with a WinGD X52DF-A dual-fuel engine. That is a fleet being built, "
          "not a fleet in place.", "body"),
        P("Freight is therefore sensitive to vessel supply as well as distance. The model uses a USD 50,000/day "
          "charter for a 50,000 t parcel, 15 knots, 3.5 port days and an 8% margin. At those assumptions, "
          "freight is USD 13-52/t on the European routes and USD 12-34/t on the Asian routes. A 50% increase "
          "in the day rate, or a two-week Red Sea diversion on a Suez route, adds roughly USD 25-40/t. The "
          "toll is the other large item: the model uses USD 1.2m per Suez voyage, which is about USD 24/t on a "
          "50,000 t parcel before the 15% chokepoint surcharge.", "body"),
        table(["Parameter", "Value used", "Range tested", "Effect on freight"],
              [["Charter day rate", "USD 50,000/day", "USD 35,000-75,000", "USD 9-65/t depending on voyage length"],
               ["Speed", "15 knots", "13-17 knots", "USD 5-20/t"],
               ["Port days", "3.5", "2.5-6.0", "USD 4-12/t"],
               ["Cargo per parcel", "50,000 t", "25,000-60,000 t", "Freight per tonne roughly inversely proportional"],
               ["Suez toll", "USD 1.2m per voyage", "USD 0.8-1.8m", "USD 13-30/t on Suez routes"],
               ["Red Sea surcharge", "15% of sea cost", "0-40%", "USD 5-30/t on affected routes"]],
              [1.75, 1.55, 1.75, 3.45], align=["L", "L", "L", "L"]),
        source("Author's route model. Day-rate range reflects 2025-2026 charter market commentary; the toll and "
               "surcharge are the author's assumptions for screening, not published tariffs. Results are estimates."),
        h2("6.5 Terminal, safety and regulatory readiness"),
        P("Ammonia shipping is regulated under the IMO Code of Safety for Ships Carrying Dangerous Chemicals in "
          "Bulk (IBC Code) and the IMO interim guidelines for ammonia as a marine fuel, which set alarm "
          "thresholds and operational requirements. FuelEU Maritime and the EU ETS create a carbon price for "
          "shipping into and within Europe, which affects the relative economics of ammonia versus other fuels "
          "but does not by itself validate an ammonia import project. At the terminal, the binding issues are "
          "berth depth, tank capacity, loading arms, emergency response and the willingness of the local "
          "authority and community to accept the hazard. A project with good molecules and no terminal is a "
          "storage problem, not a shipping problem.", "body"),
        PageBreak(),
    ]


def section_7():
    rrows = []
    for r in d.route_rows():
        rrows.append([r[0], _short(r[1]), _short(r[2]), r[3], r[4], r[5], r[6], r[7], r[8]])
    rank = d.ranking()
    krows = []
    for r in rank:
        krows.append([r[0], r[1], _short(r[2]), r[3], r[4], r[5], r[6]])
    return [
        *h1("7", "Trade route assessment",
           "Eighteen lanes, physical distances and the regulatory and commercial barriers that decide which ones work"),
        h2("7.1 Method"),
        P("The route model takes sea distance, converts it at 15 knots, adds 3.5 port days, applies a USD 50,000/day "
          "charter and an 8% margin, and adds the Suez toll and a 15% Red Sea surcharge where applicable. "
          "Freight is divided by 50,000 t. Delivered cost adds 3% insurance and brokerage to the FOB hub LCOA. "
          "Sea distances are approximate route lengths, not great-circle distances, because the direct line "
          "crosses land on several of these lanes. The model does not include port dues, cargo insurance, "
          "demurrage, canal savings versus the Cape route, or the charter market's cyclicality.", "body"),
        P("The route set is deliberately balanced: five demand centres (Rotterdam, Singapore, Long Beach, Tokyo and "
          "Algeciras), twelve production nodes, and a mix of short, medium and long hauls. That balance is what "
          "allows a ranking to be informative. If every route were a 10,000 km Suez sailing, the ranking would "
          "just be a ranking of hub costs.", "body"),
        h2("7.2 Route table"),
        table(["ID", "Origin", "Destination", "Corridor", "Sea km", "Steam days", "Total days", "Freight USD/t", "Chokepoint"],
              rrows, [0.45, 0.95, 1.15, 2.15, 0.75, 0.75, 0.8, 0.95, 1.15],
              align=["L", "L", "L", "L", "R", "R", "R", "R", "L"]),
        source("Author's route model. Distances are approximate sea routes; steaming at 15 knots; 3.5 port days; "
               "USD 50,000/day charter; 8% margin; USD 1.2m Suez toll; 15% surcharge on Suez routes. Freight is "
               "per tonne of ammonia and excludes destination handling."),
        h2("7.3 Ranking by delivered cost"),
        P("Ranking the eighteen routes by delivered cost produces a clear top group and a long tail. The best "
          "route is Duqm-Singapore at USD 718/t delivered, only USD 228/t above the USD 490/t conventional "
          "benchmark. Duqm-Rotterdam is USD 750/t, Yanbu-Singapore USD 769/t and Yanbu-Rotterdam USD 800/t. "
          "The middle of the table is the interesting zone: Mundra-Singapore (USD 830/t) and Ain Sokhna-"
          "Rotterdam (USD 832/t) are close enough that a change in power price or freight could reorder them. "
          "The long-haul Australian and Brazilian routes rank last, at USD 933-984/t, because they combine "
          "higher hub costs with 18,000-18,500 km sea legs and, for the Cape routes, no Suez toll relief.", "body"),
        table(["Rank", "Route", "Destination", "FOB USD/t", "Freight USD/t", "Delivered USD/t", "Premium vs USD 490/t"],
              krows, [0.55, 1.15, 1.35, 0.95, 1.05, 1.15, 1.55],
              align=["L", "L", "L", "R", "R", "R", "R"]),
        source("Author's model, sorted by delivered cost. FOB is the hub LCOA from the Table 4.2 parameter set. "
               "Premium is delivered cost minus USD 490/t CFR conventional ammonia. Estimates only."),
        _fig("fig_routes.png",
             "Figure 3. Freight per tonne by route. Amber bars are Suez-bound; the label above each bar is the "
             "approximate sea distance in thousand kilometres. Freight rises with distance but the toll and "
             "surcharge, not the voyage, drive the Red Sea routes."),
        h2("7.4 Trade flow diagrams"),
        P("The first diagram is the value chain, showing where energy is lost and where cost is created. The second "
          "is a corridor topology: it is not a navigational chart, but it makes the ranking's logic visible. The "
          "four arrows are the best-ranked routes from each production cluster to a demand centre; the costs are "
          "delivered costs, not FOB prices.", "body"),
        RouteFlow(),
        source("Author's schematic. Costs are modelled delivered costs from the ranking in Table 7.2. Topology is "
               "illustrative; it is not a chart of fairways, chokepoints or terminal locations."),
        h1num_spacer = None
        h2("7.5 What the routes say about feasibility"),
        h3("Europe: short-haul from the Middle East, long-haul from Africa and the Americas"),
        P("For North Europe, the practical shortlist is Duqm-Rotterdam (USD 750/t) and Yanbu-Rotterdam "
          "(USD 800/t). Both depend on the Suez Canal, both are exposed to Red Sea disruption, and both face "
          "a fossil benchmark of about USD 490/t. The African routes from Agadir, Walvis Bay and Nouadhibou "
          "are competitive on freight (USD 15-21/t) but their hub costs are higher (USD 811-822/t), so they "
          "land at USD 842-866/t. That is a useful illustration: a cheap voyage cannot rescue an expensive "
          "molecule. The Americas route to Long Beach from Mejillones is USD 934/t, driven by the hub cost "
          "rather than the voyage.", "body"),
        h3("East Asia: the best economics are in the Indian Ocean"),
        P("Duqm-Singapore (USD 718/t) and Yanbu-Singapore (USD 769/t) are the best routes in the set. They are "
          "shorter than the Europe routes, avoid the Suez toll, and serve demand centres with large fertilizer "
          "and power requirements. Dampier-Singapore (USD 933/t) is much more expensive because the hub is "
          "more costly, not because the voyage is long. For Japan, Gladstone-Tokyo is USD 984/t, the worst "
          "route in the set, which is a strong argument against relying on Australian ammonia for Japanese "
          "power unless the hub economics improve substantially.", "body"),
        h3("The Americas and the Atlantic"),
        P("Santos-Rotterdam (USD 955/t) and Santos-Singapore (USD 973/t) are long-haul routes that compete with "
          "Middle East supply only if the Brazilian hub achieves a materially lower capital cost or if the "
          "of-take is regional. Mejillones-Long Beach (USD 934/t) is a regional Pacific route with a plausible "
          "US offtake, but the hub cost is high and the vessel supply for Chilean ammonia is limited. These "
          "routes are not near-term winners on delivered cost alone; they are candidates for strategic or "
          "of-take-led projects.", "body"),
        h3("Physical versus regulatory barriers"),
        P("Physical barriers are distance, port depth, vessel availability, boil-off and canal tolls. Regulatory "
          "barriers are certification of the ammonia as renewable (RFNBO or equivalent), hourly matching rules, "
          "carbon-accounting methodology, import duties and quotas, and the safety acceptance of ammonia as a "
          "marine fuel or terminal feedstock. A route can be physically short and commercially blocked: the "
          "Egyptian route has a short sailing, but the offtake is only bankable with a state-backed buyer or a "
          "contractual premium. Conversely, a longer route can be preferable if the producer has a firm offtake "
          "and the consumer values supply security. The ranking is therefore a cost screen, not a decision.", "body"),
        h2("7.6 Ranked near-term corridors"),
        table(["Rank", "Corridor", "Delivered USD/t", "Role", "Main condition for success"],
              [["1", "Duqm-Singapore", "718", "Best economics; fertilizer and power offtake",
                "Firm offtake and vessel allocation at FID"],
               ["2", "Duqm-Rotterdam", "750", "EU fertilizer and fuel; state-backed buyer",
                "Red Sea contingency and terminal offtake"],
               ["3", "Yanbu-Singapore", "769", "East Asian fertilizer and power",
                "Completion of NEOM-type capacity and offtake"],
               ["4", "Yanbu-Rotterdam", "800", "EU offtake; long-term contract",
                "Suez risk premium and price indexation"],
               ["5", "Mundra-Singapore", "830", "South Asian demand; existing port",
                "Local offtake and lower hub cost"],
               ["6", "Ain Sokhna-Rotterdam", "832", "EU offtake via H2Global-type award",
                "FID and offtake price certainty"],
               ["7", "Agadir-Algeciras", "842", "Iberian feeder; short haul",
                "Terminal integration and blending"],
               ["8", "Agadir-Rotterdam", "851", "EU Atlantic route",
                "Wind resource and financing"]],
              [0.55, 1.55, 1.15, 2.35, 3.25], align=["L", "L", "R", "L", "L"]),
        source("Author's ranking. Delivered costs from Table 7.2. Roles and conditions are qualitative judgements, "
               "not contractual terms. The ranking is a screening output and can change with a 10% move in hub "
               "LCOA or a 20% move in freight."),
        PageBreak(),
    ]
