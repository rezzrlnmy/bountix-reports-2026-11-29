"""Section 2 - entry barriers, trade exposure and channel-access barriers."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak
from rpt_base import P, B, src, data_table, HRule


def build():
    f = []
    f.append(P("2  Entry barriers", "h1num"))
    f.append(P("Barriers are real but unevenly distributed: trade rules scale with volume, standards scale with selling", "h1"))
    f.append(P(
        "Entry barriers for modular furniture cluster into four groups: trade and tariff exposure, "
        "product-safety and ecodesign standards, physical logistics and last-mile cost, and channel and "
        "brand access. The first two are legal and mostly fixed per order; the third is economic and "
        "highly volume-dependent; the fourth is relational and slow to buy. A single entry plan that "
        "treats them as one risk will misprice the business, because only the second group can be removed "
        "by design before the first order ships.",
        "body"))

    f.append(P("2.1  Tariff and trade exposure", "h2"))
    f.append(P(
        "Duty is the largest single constraint on a Chinese-sourced catalogue. Upholstery and cabinetry "
        "are covered by Section 232 and Section 301 measures, and the combined exposure on a Chinese-made "
        "sofa or casegoods is estimated at <b>about 50 per cent of landed cost</b> [S31, S32]. A US court "
        "ruling delayed implementation, which creates timing risk rather than relief: the rate is in force "
        "or returns on a known date, and freight contracts must not be signed on an assumption of delay. "
        "Origin rules matter as much as the rate, because Vietnam, China and the EU/Japan regimes are "
        "treated differently and USMCA content changes the calculation [S32].",
        "body"))
    f.append(P(
        "For a modular brand this is manageable but not ignorable. Two levers exist: localisation of "
        "high-volume components in a nearby plant or bonded facility, and design that reduces the "
        "duty-bearing mass (fewer fabric-heavy SKUs, more flat-pack casegoods). Neither is cheap, and both "
        "should be modelled before a launch, not after the first purchase order.",
        "body"))
    f.append(data_table(
        ["Barrier", "Mechanism", "Evidence and figures", "Mitigant"],
        [["Section 232 / 301 tariffs",
          "Ad valorem duty on Chinese upholstery and casegoods",
          "About 50% combined duty exposure on Chinese-made furniture [S31, S32]",
          "Localise high-volume components; shift mix to flat-pack casegoods"],
         ["Origin and rules of origin",
          "Different regimes for Vietnam, China, EU/Japan and USMCA",
          "Duty treatment differs by origin and content [S32]",
          "Document origin per SKU before tooling"],
         ["EU ecodesign (ESPR)",
          "Product-specific measures, digital product passport",
          "Furniture is second-priority ESPR product; indicative 2028 measure [S33, S34]",
          "Build passport data before first SKU ships"],
         ["Packaging rules (PPWR)",
          "Padded, recyclable packaging requirements from 2026",
          "Applies from 2026; recyclability and minimisation obligations [S35]",
          "Redesign protective packaging at the same time as the SKU"],
         ["Safety and stability standards",
          "Test regimes for stability, strength and small parts",
          "BIFMA X5.9/X5.6, ANSI and state rules; public procurement cites them [S36, S37]",
          "Certify the actual configuration, not the brochure"],
         ["Regulatory data burden",
          "Environmental and repairability information",
          "Consumers say environmental influence affects purchase and repair beats replace [S38, S39]",
          "Publish repairability and spare-parts policy early"]],
        [1.25, 1.35, 1.85, 2.05]))
    f.append(src(
        "[S31], [S32] (tariff rates, origin rules, court ruling), S33, S34 (ESPR scope and prioritisation), "
        "S35 (PPWR dates), S36, S37 (standards and procurement criteria), S38, S39 (consumer evidence)."))
    f.append(Spacer(1, 2 * mm))

    f.append(P("2.2  Logistics and last-mile", "h2"))
    f.append(P(
        "Fulfilment and packaging cost <b>16 per cent of revenue</b> on a <b>USD 30</b> average order, "
        "<b>6 per cent</b> at USD 75 and <b>3 per cent</b> at USD 150, before postage [S40]. The arithmetic "
        "is the barrier: a flat-pack sofa shipped as one unit defeats the format, and splitting it into "
        "small parcels multiplies handling. Packaging alone is a material line item, with the market "
        "tracked at a compound growth that tracks e-commerce volume rather than unit count [S41, S42].",
        "body"))
    
    f.append(Spacer(1, 3 * mm))
    return f