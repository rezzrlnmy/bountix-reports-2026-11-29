# -*- coding: utf-8 -*-
"""Sections 4-5: the LCOA model, hub spread, sensitivity and the 2025-2035 trajectory."""
from reportlab.lib.units import inch
from reportlab.platypus import PageBreak, Image, Spacer
from bnd_lib import (h1, h2, h3, bullets, table, source, note, callout, S, P, B)
import bnd_data as d

FIG = "/root/.hermes/cache/scratch/bountix-reports/"


def _fig(name, width=6.69, cap=None):
    from reportlab.lib.units import mm
    return [Image(FIG + name, width=width * inch, height=width * 0.42 * inch), Spacer(1, 2),
            P(cap or "Figure. Modelled by the author.", "caption")]


def section_4():
    # derived base-case cost split
    e, cap, lf, eta, syn, liq = 18, 2000, 0.60, 0.64, 50, 65
    elec = e * (33.33 / eta) / 1000 * d.H2_PER_NH3
    fixed = ((d.CRF_8_20 * cap + 0.025 * cap) * (33.33 / eta) / (8760 * lf)) * d.H2_PER_NH3
    total = elec + fixed + syn + liq
    base_rows = [
        ["Electricity", f"USD {e}/MWh", f"{33.33/eta:,.1f} kWh/kg H2", f"{elec:,.0f}", f"{100*elec/total:.0f}%",
         "Best-resource Saudi wind/solar hybrid; low end of the IRENA range"],
        ["Electrolyser capital + fixed O&M", f"USD {cap:,}/kW", "20 years, 8% real, 2.5% O&M",
         f"{fixed:,.0f}", f"{100*fixed/total:.0f}%", "IEA 2025 outside-China range USD 1,900-2,500/kW"],
        ["Synthesis", "USD 50/t", "0.55-0.75 MWh/t", f"{syn:,.0f}", f"{100*syn/total:.0f}%",
         "Included in the USD 40-120/t range"],
        ["Liquefaction and loading", "USD 65/t", "0.4-1.0 MWh/t", f"{liq:,.0f}", f"{100*liq/total:.0f}%",
         "Included in the USD 40-120/t range"],
        ["Total LCOA", "Base case", "64% stack efficiency, 60% load", f"{total:,.0f}", "100%",
         "Output of the Annex B arithmetic"],
    ]
    sens = d.sens_rows()
    hub_rows = d.hub_rows()
    return [
        *h1("4", "The levelised cost of ammonia model",
           "One formula, eleven assumptions, and a sensitivity grid that shows what actually moves the answer"),
        h2("4.1 The model in one expression"),
        P("The model is deliberately simple so that every number can be checked. Let E be the electricity price "
          "in USD/MWh, C the installed electrolyser cost in USD/kW, L the load factor, and eta the stack "
          "efficiency on a lower heating value basis. Specific electricity use is 33.33/eta kWh per kg H2. "
          "The levelised capital charge is C multiplied by the capital recovery factor for 20 years at 8% "
          "(0.1019), plus fixed O&M at 2.5% of C. Per kilogram of hydrogen:", "body"),
        P("<b>LCOH = (E x 33.33/eta)/1000 + (0.1019 x C + 0.025 x C) x (33.33/eta)/(8760 x L)</b>", "lead"),
        P("Ammonia cost multiplies LCOH by 177.6 kg H2 per tonne NH3 and adds synthesis and liquefaction:", "body"),
        P("<b>LCOA = LCOH x 177.6 + synthesis cost (USD/t) + liquefaction cost (USD/t)</b>", "lead"),
        P("The stoichiometry uses the Haber-Bosch reaction N2 + 3H2 -> 2NH3: one tonne of hydrogen yields 5.63 "
          "tonnes of ammonia, or 177.6 kg of hydrogen per tonne of ammonia. The 177.6 factor, not a rounded "
          "176, is used throughout so that the cost tables reconcile. The model excludes working capital, "
          "financing fees, taxes, subsidies, ammonia storage at the plant, boil-off and any destination "
          "cracking. Those are either small relative to the base case or handled separately in the route and "
          "risk sections.", "body"),
        h2("4.2 Base case and the cost split"),
        P("The base case is a best-in-class Middle East hub: USD 18/MWh power, USD 2,000/kW installed electrolyser, "
          "60% load factor, 64% stack efficiency, USD 50/t synthesis and USD 65/t liquefaction. It is not a "
          "central global average; it is a representative low-cost project. That choice is deliberate, because "
          "the report's purpose is to test whether the good projects work, not to describe the average project. "
          "The hub table then shows what happens when the parameters move.", "body"),
        table(["Cost component", "Driver", "Technical basis", "USD/t", "Share", "Basis / note"],
              base_rows, [1.45, 1.05, 1.55, 0.7, 0.6, 2.15], align=["L", "L", "L", "R", "R", "L"]),
        source("Author's model. Power and installed-cost ranges from IEA (Global Hydrogen Review 2025 and 2026); "
               "IRENA (2025) for renewable cost levels; synthesis and liquefaction ranges from the parameter "
               "set in Annex B. Shares are computed from the model and sum to 100%."),
        P("The split is the report's central cost finding. Installed electrolyser capital and fixed O&M account for "
          f"<b>{100*fixed/total:.0f}%</b> of LCOA, electricity for <b>{100*elec/total:.0f}%</b>, and synthesis and "
          f"liquefaction for <b>{100*(syn+liq)/total:.0f}%</b>. This is why the sector's cost debate is often "
          "misplaced: stack price is visible, but the installed cost of the whole balance of plant is what is paid, "
          "and it is sticky. Equally, electricity is the largest variable, so a 30% reduction in power price at a "
          "good site is worth more than a 30% reduction in stack price everywhere.", "body"),
        h2("4.3 Hub comparison: resource quality dominates installed cost"),
        P("The twelve hubs span USD 678/t at Duqm to USD 1,094/t at Long Beach, a spread of USD 416/t, or 55% of "
          "the base case. Duqm wins on power price (USD 15/MWh) rather than on capital cost; Long Beach loses on "
          "both power (USD 30/MWh) and capital (USD 2,600/kW). Chile and the Australian west coast sit in the "
          "middle because their resources are strong but their equipment, port and financing costs are higher. "
          "The table also shows why the best corridors are not the biggest announced projects: a small, "
          "well-resourced, well-financed hub can beat a larger one with weaker economics.", "body"),
        table(["Hub", "Country", "Power USD/MWh", "CAPEX USD/kW", "Load", "Efficiency", "LCOA USD/t", "Note"],
              hub_rows, [0.85, 0.95, 0.95, 0.95, 0.6, 0.8, 0.95, 3.05],
              align=["L", "L", "R", "R", "R", "R", "R", "L"]),
        source("Author's model. Hub parameters are archetypes informed by IEA (Global Hydrogen Review 2025 and 2026) "
               "and IRENA (2025) cost and resource ranges; they are not announced-project budgets. LCOA uses the "
               "base-case synthesis and liquefaction costs of USD 50/t and USD 65/t."),
        _fig("fig_hubs.png",
             "Figure 1. Hub LCOA at the parameters in Table 4.2, with the Yanbu base case marked. "
             "Duqm's advantage is power price; Long Beach's disadvantage is both power and capital."),
        h2("4.4 Sensitivity: the answer is a range, not a number"),
        P("The table below is the report's sensitivity grid. Each row changes one parameter from the base case and "
          "holds the rest constant. The range is wide: USD 594/t to USD 951/t, a span of USD 357/t or 49%. The "
          "largest single swings are load factor and installed capital, because both change the capital cost per "
          "tonne; electricity price is the largest single operating variable; synthesis and liquefaction are "
          "relatively small unless the project is large-scale or the storage mode is expensive.", "body"),
        table(["Case", "LCOA USD/t", "Change vs base", "Comment"],
              sens, [2.15, 1.05, 1.15, 4.15], align=["L", "R", "R", "L"]),
        source("Author's model, one-way sensitivities from the base case in Table 4.2. The final row applies a "
               "full-package installed cost of USD 3,000/kW, reflecting small scale, lower utilisation and higher "
               "EPC and contingency. All results are estimates."),
        P("Three non-linearities deserve emphasis. First, load factor and capital cost interact: a project at 40% "
          "load pays the same capital per tonne as a project at 60% load with 50% more capital, which is why "
          "curtailment and offtake risk are financial risks, not just operational ones. Second, efficiency gains "
          "are modest in the near term because the stack is only part of installed cost; a move from 64% to 70% "
          "cuts LCOA by about 7%, less than a 10% move in power price. Third, the synthesis and liquefaction "
          "lines are small at the base case but become material at small scale, where fixed plant costs are not "
          "spread over a large tonnage.", "body"),
        h2("4.5 What the model does and does not say"),
        P("It says that at 2025-2026 parameters, a well-resourced Middle East project produces ammonia at about "
          "USD 730/t, and that the range of plausible outcomes is roughly USD 600-950/t. It says that the gap to "
          "a USD 490/t fossil benchmark is 30-100%, and that only a combination of low power, low installed cost, "
          "high utilisation and efficient synthesis closes it. It does not say that any specific project will "
          "achieve the base case, because site resource, offtake credit, construction risk and financing cost are "
          "not in the arithmetic. It also does not model the possibility that cheap curtailed power lowers the "
          "effective power cost below the headline LCOE, which is a real but unquantified upside for flexible "
          "load.", "body"),
        PageBreak(),
    ]


def section_5():
    traj = d.trajectory_rows()
    return [
        *h1("5", "Production cost trajectories, 2025-2035",
           "Three scenarios, one benchmark, and the conditions under which green ammonia becomes a normal commodity"),
        h2("5.1 Scenario logic"),
        P("The trajectory is a piecewise interpolation between three anchors: a 2025 base of USD 728/t, a 2030 anchor "
          "and a 2035 anchor. The anchors are not arbitrary. The 2030 low case assumes the IEA's all-announced "
          "cost outcome (USD 1,100-1,500/kW) combined with USD 20-25/MWh power and a 65% load factor. The 2030 "
          "base case assumes the FID-based range (USD 1,500-1,900/kW), USD 25-30/MWh power and a 60% load factor. "
          "The 2030 high case assumes FID slips, USD 35/MWh power and a 55% load factor. The 2035 anchors extend "
          "the same logic with further learning and scale, bounded by IRENA's estimate that renewable ammonia "
          "reaches USD 480/t by 2030 and USD 310/t by 2050 at best sites.", "body"),
        table(["Year", "Low scenario USD/t", "Base scenario USD/t", "High scenario USD/t", "Basis"],
              traj, [0.75, 1.45, 1.45, 1.45, 4.05], align=["R", "R", "R", "R", "L"]),
        source("Author's model. Anchors: IEA Global Hydrogen Review 2026 (electrolyser CAPEX paths), IEA Global "
               "Hydrogen Review 2025 (2024-2030 costs), IRENA (2022) Innovation Outlook: Renewable Ammonia "
               "(USD 480/t by 2030 and USD 310/t by 2050 at best sites) and IRENA (2025) for power costs. "
               "The interpolation is a modelled estimate, not a forecast."),
        _fig("fig_trajectory.png",
             "Figure 2. Base-case LCOA falls from USD 728/t to USD 545/t by 2035; the low scenario reaches "
             "USD 460/t, the only path that crosses the USD 490/t fossil benchmark inside the horizon."),
        h2("5.2 What the trajectory says about competitiveness"),
        P("The base case crosses the USD 490/t fossil benchmark only in the low scenario, and only after 2034. "
          "Even then, the crossing is at the best-resource hub, not at the average hub. The high scenario never "
          "crosses within the horizon. This is the honest summary of the sector's near-term position: green "
          "ammonia is a premium product with a narrowing premium, not a cost-competitive commodity replacement "
          "in the 2025-2035 window.", "body"),
        P("The premium has two components that behave differently. The capital premium falls with deployment and "
          "cost of capital; the power premium falls only with resource quality and grid or storage integration. "
          "A region with USD 20/MWh power and USD 1,600/kW installed cost can reach parity by the early 2030s; "
          "a region with USD 40/MWh power and USD 2,400/kW will not, regardless of stack learning. That is why "
          "the report ranks corridors and hubs rather than issuing a single sector price.", "body"),
        h2("5.3 The parity condition"),
        P("For clarity, the model can be solved for the conditions that produce a USD 490/t LCOA at a mid-range "
          "hub. The combination that gets there is approximately USD 15/MWh power, USD 1,300/kW installed cost, "
          "70% load factor, 70% stack efficiency, USD 40/t synthesis and USD 50/t liquefaction, giving about "
          "USD 444/t. Every one of those is at or beyond the optimistic end of a published range: 70% efficiency "
          "is above the 64% used in the IEA annex, USD 1,300/kW is below the 2030 FID-based range outside China, "
          "and USD 15/MWh is at the very bottom of the renewable resource distribution. Parity is therefore a "
          "best-site, best-case outcome, not a sector-wide one.", "body"),
        table(["Parity condition", "Value", "Position against published ranges", "Implication"],
              [["Electricity price", "USD 15/MWh", "Bottom of the best-site range; below IRENA's USD 20/MWh competitiveness threshold",
                "Requires exceptional resource and flexible offtake"],
               ["Installed electrolyser cost", "USD 1,300/kW", "Below the 2030 FID-based range; near the all-announced low end",
                "Requires the full pipeline to be real, not just announced"],
               ["Load factor", "70%", "Above the 45-65% base range",
                "Requires firm power or high-value continuous offtake"],
               ["Stack efficiency", "70% LHV", "Above the 64% IEA annex assumption",
                "Requires a newer stack and better heat integration"],
               ["Synthesis and liquefaction", "USD 40/t and USD 50/t", "Low end of the ranges",
                "Requires scale and integrated design"]],
              [1.65, 1.15, 2.55, 3.15], align=["L", "L", "L", "L"]),
        source("Author's model. Ranges from IEA Global Hydrogen Review 2025 assumptions annex and Chapter 3, "
               "IRENA (2022) and IRENA (2025). The parity case is an analytical construction, not a forecast."),
        h2("5.4 Comparison with incumbent fuels and with other low-carbon molecules"),
        P("On an energy basis, the base-case green ammonia at USD 728/t is about USD 39/GJ, against about USD 26/GJ "
          "for conventional ammonia at USD 490/t. Ammonia's lower heating value is 18.6 GJ/t, so the comparison "
          "is like-for-like per unit of energy. Grey ammonia is typically modelled at USD 300-500/t, blue ammonia "
          "at USD 400-700/t, and green ammonia at USD 600-1,200/t in published ranges. The base case sits in the "
          "upper half of the green range, which is appropriate for a project with USD 2,000/kW installed cost and "
          "USD 18/MWh power but a 60% load factor.", "body"),
        P("Methanol and e-methanol usually sit above green ammonia on a per-tonne basis because they require carbon "
          "or CO2 and additional synthesis steps, although they are easier to handle and can use existing fuel "
          "infrastructure. Hydrogen is the most expensive per unit of energy because of liquefaction or compression. "
          "The choice between molecules is therefore driven by the buyer's process and the availability of "
          "infrastructure, not by a single cost ranking. For fertilizer, ammonia is the incumbent molecule; for "
          "shipping, ammonia and methanol are close competitors on cost and differ on safety, engine maturity "
          "and bunker-standard readiness.", "body"),
        h2("5.5 Trajectory risks"),
        P("The trajectory is sensitive to four things not captured in the scenario anchors: the cost of capital, "
          "the availability of cheap curtailed power, the pace of offtake contracting, and the risk premium that "
          "investors apply to single-asset ammonia projects. A two-point change in the discount rate moves the "
          "2030 base case by roughly USD 40-60/t. A sustained 20% curtailment penalty adds a similar amount. "
          "Conversely, a portfolio effect that lowers the cost of capital for a credible project pipeline could "
          "pull the base case down faster than the technology curve alone. The report therefore treats the "
          "trajectory as a decision aid for staging investment, not as a price forecast.", "body"),
        PageBreak(),
    ]
