"""Section 8 - phased launch timeline."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak
from rpt_base import P, B, src, data_table


def build():
    f = []
    f.append(P("8  Phased launch timeline", "h1num"))
    f.append(P("A 24-month, three-city test with explicit dependencies and two kill gates", "h1"))
    f.append(P(
        "The timeline is built backwards from the binding constraint: packaging rules apply from 2026 and "
        "the ESPR measure is indicative for 2028, so compliance data must precede tooling. Milestones are "
        "sequenced so that no city enters retail before its fulfilment and returns process can absorb a "
        "10 per cent return rate. Buffers are explicit rather than assumed: one month between phases and "
        "one month before each gate.",
        "body"))
    f.append(data_table(
        ["Phase", "Months", "Milestones", "Dependency", "Gate / kill criterion", "Buffer"],
        [["0. Design and data", "0-4", "Two-module design, passport data model, packaging redesign, origin classification",
          "None", "No gate", "4 weeks"],
         ["1. Compliance and logistics", "3-9", "Safety certification, tariff model, bonded/local warehouse decision, carrier contracts",
          "Phase 0 design freeze", "If duty exposure stays above 50% without localisation, stop", "4 weeks"],
         ["2. City one and two", "6-15", "Showroom partner signed, D2C site live, first batch produced, paid assembly live",
          "Phase 1 certification; partner term sheet", "If returns exceed 12% at month 9, pause city two", "1 month"],
         ["3. City three and test batch", "12-21", "Third city launch, made-to-order batch in North America, contribution per order measured",
          "City one and two gates passed", "If contribution per order is negative at month 18, stop expansion", "1 month"],
         ["4. Scale or hold", "18-24", "Scale decision, second SKU, retail pilot only if D2C margin holds",
          "Month-18 gate", "Below 45 on scorecard re-run, exit", "2 months"]],
        [1.25, 0.85, 2.05, 1.45, 1.75, 0.65]))
    f.append(src(
        "Timeline is the author's plan, not a published schedule. Regulatory dates are from S34 (indicative "
        "2028) and S35 (from 2026); cost gates use the thresholds in Sections 4 and 5."))
    f.append(Spacer(1, 2 * mm))

    
    f.append(Spacer(1, 3 * mm))
    return f