# -*- coding: utf-8 -*-
"""Section 10: scenarios and a decision framework."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("10. Scenarios and a decision framework"))
    s.append(P(
        "The literature and the case studies do not support a single verdict on vertical farming in arid "
        "regions. They support a set of conditions under which different models can work. This section "
        "describes four archetypes, states the viability thresholds that matter most, provides a simple "
        "scenario bridge for a 10,000 m2 facility, and gives a pre-investment due-diligence checklist. "
        "The purpose is to help a reader decide whether a specific project is worth investigating, not "
        "to approve an investment."))

    s.append(H2("10.1 Four archetypes"))
    rows = [
        ["A. Gulf policy-backed premium", "High-income, water-scarce, food-security priorities; sovereign or strategic capital; strong desalination and solar resources", "High industrial tariffs but possible PPAs; desalinated water; cooling load very high", "Premium leafy greens, herbs, microgreens for local premium and institutional markets", "Strategic food security and import substitution; demonstrator and premium supply", "Policy support that disappears; subsidy dependence; market size; cooling cost"],
        ["B. Liberalised MENA with solar", "Mixed economies with competitive retail/industrial tariffs and growing solar PPAs; some water scarcity, some municipal water", "Industrial tariffs vary; solar PPA at a few cents/kWh; firm-power gap", "Leafy greens, herbs, berries; export and local premium", "Competitive local premium production; grid-balancing partner for solar", "Contract risk; demand charges; price competition; currency and regulatory change"],
        ["C. South-western US water-constrained", "High land and water values; strong solar and grid; water-rights complexity; affluent urban markets", "Commercial industrial tariffs; solar; water markets; high land cost", "Premium leafy greens, herbs, berries; institutional and local supply", "Local premium supply where water and land costs are internalized", "Water rights; land cost; interconnection; labour; capital"],
        ["D. North Africa / Central Asia semi-arid", "Large populations, water stress, older infrastructure, subsidies or state influence; large agricultural base", "Variable industrial tariffs; solar potential; aging grid; groundwater stress", "Greenhouse and hybrid production; some indoor herbs/greens; food-security crops where policy supports", "Protective and strategic production; greenhouse-first, indoor where justified", "Subsidy stability; water allocation; grid reliability; capital cost; institutional risk"],
    ]
    s.extend(T("Table 20. Four arid-region archetypes.",
               ["Archetype", "Context", "Energy and water", "Crop and market", "Likely role", "Key risk"], rows,
               [24 * mm, 30 * mm, 30 * mm, 30 * mm, 30 * mm, 26 * mm], font=6.8))

    s.append(H2("10.2 Conditions for viability"))
    s.append(P("The thresholds below are planning rules of thumb, not universal requirements. They are "
               "designed to be conservative and to force the project team to state its assumptions. A "
               "project that misses several of them may still be viable with a grant, a long-term offtake, "
               "a strategic partner or a much higher price; but it should not be described as commercially "
               "viable without those explicit conditions."))
    rows = [
        ["Effective electricity price", "Below USD 0.06/kWh", "Below USD 0.04/kWh with firm power", "At 10 kWh/kg, USD 0.06 is USD 0.60/kg; the post-mortem shows a 0.06 move is material"],
        ["Yield", "At least 80 kg/m2/year", "At least 100 kg/m2/year", "Above the low end of the reported 60-105 kg/m2/year range [1]"],
        ["Crop price", "At least USD 3/kg for leafy greens; at least USD 8/kg for herbs", "At least USD 5/kg; at least USD 12/kg", "Energy cost must be a minority of the contract price"],
        ["Capex", "EUR 3,500/m2 of floor area or less", "EUR 2,500/m2 or less with support", "Reported range is EUR 2,500-3,500/m2 [19]; support or a larger, more standardized plant may be needed"],
        ["Utilisation and uptime", "At least 80% utilisation; 95% uptime", "At least 85%; 98% uptime", "Downtime and unused capacity raise cost per kg"],
        ["Water use", "Below 10 L/kg", "Below 5 L/kg", "Reference range is 9.1 L/kg; field is 100-200 L/kg [1][5]"],
        ["Offtake", "At least 70% of output under contract", "At least 80%", "Market risk is as important as technical risk"],
        ["Debt service coverage", "Above 1.2x", "Above 1.3x", "A DSCR below 1.0x means a cash shortfall; the post-mortem case was 0.82x [19]"],
        ["Equity and life", "30-40% equity; at least 12-year asset life", "40% equity; 15-year life", "Long-lived assets need a long-term power and offtake agreement"],
    ]
    s.extend(T("Table 21. Illustrative viability thresholds for a premium arid-region project.",
               ["Metric", "Minimum", "Target", "Why"], rows,
               [32 * mm, 36 * mm, 38 * mm, 64 * mm], font=7.1))

    s.append(H2("10.3 A simple scenario bridge"))
    s.append(P("The table below uses a 10,000 m2 floor area with ten tiers, 800 t/year, 10 kWh/kg, "
               "USD 25 million of capex, a 12-year life and 80% utilisation. The capex charge is "
               "USD 25,000,000 / 12 / 0.8 = USD 2,604,000 per year; for simplicity the table shows a "
               "rounded USD 2.60 million. Other operating costs are held at USD 1.20 million per year. "
               "These are illustrative assumptions, not a forecast; the point is to show how the same "
               "farm behaves under a commodity lettuce price and a premium herb price, with and without "
               "a cheap power contract."))
    rows = [
        ["Commodity lettuce, grid at USD 0.12/kWh", "USD 1.20M", "USD 0.96M", "USD 1.20M", "-USD 0.96M", "USD 2.60M", "-USD 3.56M"],
        ["Premium herbs, grid at USD 0.12/kWh", "USD 8.00M", "USD 0.96M", "USD 1.20M", "USD 5.84M", "USD 2.60M", "USD 3.24M"],
        ["Premium herbs, solar-backed at USD 0.04/kWh", "USD 8.00M", "USD 0.32M", "USD 1.20M", "USD 6.48M", "USD 2.60M", "USD 3.88M"],
    ]
    s.extend(T("Table 22. Illustrative annual bridge for a 10,000 m2, 800 t/year facility (USD).",
               ["Scenario", "Revenue", "Energy", "Other opex", "EBITDA", "Capex charge", "Cash before tax"], rows,
               [48 * mm, 20 * mm, 18 * mm, 20 * mm, 20 * mm, 22 * mm, 22 * mm], font=7.0))
    s.append(P("The commodity lettuce case is negative before tax and cannot support the capital charge. "
               "The premium herb case is strongly positive before tax, and the solar-backed case improves "
               "the energy line by USD 0.64 million per year. The difference between the first and second "
               "rows is not the technology; it is the crop and the price. The difference between the "
               "second and third rows is the power contract. This is why the report refuses a single "
               "“is vertical farming viable in arid regions?” answer: the answer is crop-, price- and "
               "tariff-specific.", small))
    s.append(P("The bridge is deliberately simplified. It ignores taxes, depreciation, working capital, "
               "financing fees, contingency, maintenance escalation, insurance and the time value of "
               "money. A real project needs a discounted cash flow model with sensitivity analysis. "
               "The bridge is useful for one purpose: to prevent a discussion that starts with LEDs and "
               "never reaches the price per kilogram and the power contract."))

    s.append(H2("10.4 A decision matrix by crop and context"))
    rows = [
        ["Premium leafy greens", "Strong with a low-cost firm PPA and a premium local/institutional market", "Conditional if the price is high and the site is water-rich", "Weak unless subsidized or strategic", "Not a staple-calorie solution"],
        ["Herbs and culinary greens", "Strong; high value per kWh and per m2", "Strong; best fit for solar-backed operations", "Strong for premium local markets", "Good use of scarce capital"],
        ["Microgreens", "Strong in small, high-value formats; market size limited", "Strong for direct-to-consumer and premium retail", "Niche; high logistics intensity", "Not a large-volume solution"],
        ["Tomatoes and strawberries", "Conditional; higher light and capex; greenhouse hybrids may compete", "Conditional; solar can help but cooling and light loads are high", "Weak for staples; possible for premium protected crops", "Requires a different system design"],
        ["Staple calories", "Not viable with current vertical-farm economics", "Not viable", "Not viable", "Use field, greenhouse or strategic reserves"],
    ]
    s.extend(T("Table 23. Crop and context fit (qualitative; not a substitute for a business case).",
               ["Crop", "Gulf policy-backed premium", "Liberalised MENA with solar", "South-western US", "Implication"], rows,
               [28 * mm, 38 * mm, 36 * mm, 34 * mm, 34 * mm], font=7.0))

    s.append(H2("10.5 Pre-investment due diligence"))
    s.append(P("Before committing capital, a reader should require a site-specific data package. The list "
               "below is a minimum. It is not a substitute for legal, financial, technical and "
               "environmental due diligence, but it exposes the assumptions that usually decide the outcome."))
    rows = [
        ["Energy", "12 months of metered consumption by end use; tariff and demand charges; solar/wind generation and storage; outage history; firm-power requirement", "Reveals the true electricity cost and the firm-power gap"],
        ["Water", "Source, permitted volume, quality, treatment, desalination energy and cost, recycling rate, brine/discharge plan", "Reveals water cost, energy link and environmental risk"],
        ["Yield", "Measurable yield per m2 per year by crop and variety; planting/harvest cycle; losses; capacity vs actual", "Reveals the revenue ceiling and the capex per annual kg"],
        ["Capex", "Itemized quote by component; installation, commissioning, contingency; owner's costs; escalation", "Reveals the real capital cost and the floor/cultivated-area basis"],
        ["Opex", "Labor by task; maintenance; nutrients; substrate; packaging; insurance; software; lease; financing", "Reveals the cost structure and the sensitivity to labour and tariffs"],
        ["Market", "Customer interviews; price and volume; contract terms; shelf life; cold chain; import competition", "Reveals whether the output can be sold at the assumed price"],
        ["Site", "Climate extremes; dust; solar resource; grid capacity; water availability; land use; permitting", "Reveals the design and risk profile"],
        ["Financial", "Discounted cash flow; sensitivities; DSCR; equity return; stress tests for price, energy, yield and capex", "Reveals whether the project survives adverse scenarios"],
    ]
    s.extend(T("Table 24. Pre-investment due-diligence checklist.",
               ["Area", "What to require", "What it reveals"], rows,
               [28 * mm, 80 * mm, 62 * mm], font=7.1))

    s.append(C(
        "A project can be technically impressive and financially unviable",
        "The scenario bridge shows a premium-herb case with positive cash before tax and a commodity "
        "lettuce case that cannot cover its capital charge. The difference is the price per kilogram and "
        "the power contract. Before investing, test the project against adverse prices, higher energy, "
        "lower yield and slower ramp-up. If it only works in the base case, it is a bet, not a business."))

    s.append(PageBreak())
    return s