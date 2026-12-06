"""Section 6 - regulatory and logistics constraints."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak
from rpt_base import P, B, src, data_table


def build():
    f = []
    f.append(P("6  Regulatory and logistics constraints", "h1num"))
    f.append(P("The binding constraints are a 2026 packaging date and an indicative 2028 ecodesign measure, both of which require data before tooling", "h1"))
    f.append(P(
        "EU regulation is the clearest compliance burden. The Ecodesign for Sustainable Products "
        "Regulation (EU) 2024/1781 establishes a framework of product-specific measures and the digital "
        "product passport [S33]; the Commission's working plan for 2025-2030 lists furniture as the "
        "<b>second-priority product</b> with an <b>indicative 2028</b> date for a measure [S34]. The "
        "Packaging and Packaging Waste Regulation (EU) 2025/40 applies from <b>2026</b> and imposes "
        "collection, minimisation and recyclability obligations [S35]. For a modular brand this means "
        "documentation, packaging redesign and passport data must start before the first production run, "
        "because retrofitting them after tooling is the most expensive error available.",
        "body"))
    f.append(P(
        "US exposure is tariff-led rather than standards-led. Section 232 and Section 301 measures, "
        "combined with origin rules, put roughly <b>50 per cent</b> of landed cost at risk on Chinese-made "
        "upholstery and cabinetry [S31, S32], and the implementation timing has been delayed by litigation. "
        "Public procurement adds its own criteria: state bid specifications apply modular-system standards "
        "and require tested configurations [S37].",
        "body"))

    f.append(P("6.1  Compliance calendar", "h2"))
    f.append(data_table(
        ["Constraint", "Jurisdiction", "Requirement", "Timing", "Action before launch"],
        [["ESPR product measure", "EU", "Product-specific measure plus digital product passport", "Indicative 2028 [S34]",
          "Design data model for passport fields; choose repairable architecture"],
         ["Packaging rules (PPWR)", "EU", "Minimised, recyclable protective packaging", "From 2026 [S35]",
          "Recut packaging and test recyclability at the same time as SKU"],
         ["Tariff and origin", "US", "Section 232/301 duty and origin documentation", "In force; timing in litigation [S31, S32]",
          "Classify and document origin per SKU; model a localised alternative"],
         ["Safety and stability", "EU/US", "Stability, strength and small-parts tests", "Before sale [S36, S37]",
          "Certify the sold configuration, not the catalogue sample"],
         ["EPR and reporting", "EU", "Extended producer responsibility and environmental reporting", "Ongoing [S33, S34]",
          "Register where required; track fee per material"]],
        [1.3, 1.1, 2.05, 1.45, 1.9]))
    f.append(src("S33, S34 (ESPR and working plan), S35 (PPWR), S31, S32 (tariffs and origin), "
                 "S36, S37 (standards and procurement criteria), S38, S39 (consumer evidence on repair and environment)."))

    f.append(P("6.2  Logistics constraints", "h2"))
    f.append(P(
        "Freight and last-mile economics are volume-sensitive. Container markets drive ocean freight, and "
        "truckload and less-than-truckload pricing drive domestic legs [S29, S30]; both move faster than "
        "retail price. The format's own logistics design matters more than the carrier: flat-pack units "
        "are cheap per cubic metre but expensive per stop if a customer must assemble or store them. "
        "Cross-border delivery therefore needs a declared Incoterms position, a bonded or local warehouse "
        "option, and insurance that reflects the duty exposure, because a return after duty is paid is "
        "not economically recoverable.",
        "body"))
    f.append(Spacer(1, 3 * mm))
    return f