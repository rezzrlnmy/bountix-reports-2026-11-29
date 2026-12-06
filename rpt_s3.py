"""Section 3 - customer persona and preference evidence."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer
from rpt_base import P, B, src, data_table


def build():
    f = []
    f.append(P("3  Customer persona and preference data", "h1num"))
    f.append(P("The buyer is not a segment but a purchase condition: limited floor area, constrained storage, and a price ceiling set by rent", "h1"))
    f.append(P(
        "Preference evidence consistently points to a hybrid shopper who researches online and decides "
        "with guidance. In a survey of about 9,000 US consumers, <b>43 per cent</b> make more than half of "
        "furniture purchases online and <b>63 per cent</b> find inspiration on the web, yet <b>85-90 per "
        "cent</b> consult a sales person and only <b>13 per cent</b> use self-service unaided [S17]. A "
        "second study reports <b>45 per cent</b> shopping hybrid, with online-only channels growing "
        "<b>26 per cent</b> [S18]. The same sources show online channels growing faster than stores while "
        "the consultative step remains the conversion point.",
        "body"))
    f.append(P(
        "Spending behaviour is the other half. Among consumers who cut spending in 2025, <b>55 per cent</b> "
        "named ready-to-assemble as a target, and IKEA remains first choice for <b>74 per cent</b> of women "
        "and <b>68 per cent</b> of millennials [S20]. That is not a demand signal for a premium modular "
        "brand; it is a statement about where value is expected. A modular brand must earn the purchase on "
        "fit and durability, not on assortment.",
        "body"))

    f.append(P("3.1  Persona profiles", "h2"))
    f.append(P(
        "Personas below are constructed from the demographic counts and the purchasing studies cited, "
        "then tested against the channel data in Section 4. They are working hypotheses for launch "
        "testing, not representative samples.",
        "body"))
    f.append(data_table(
        ["Attribute", "A: Urban renter, 25-40", "B: Small-family flat, 35-50", "C: Short-let / student"],
        [["Household", "One or two adults, one child possible", "Two adults, one or two children", "One adult, shared or serviced"],
         ["Living area", "30-50 m2, storage < 1 m2", "50-80 m2, storage-constrained", "20-40 m2, no storage"],
         ["Primary need", "Modular storage and fold-out function", "Durable, repairable, ages well", "Cheap, light, move with them"],
         ["Purchase trigger", "Moving or lease renewal", "New child, kitchen or bedroom refresh", "Move, semester change"],
         ["Research path", "Online search, then showroom or chat", "Showroom, then online order", "Online only, reviews and delivery cost"],
         ["Price sensitivity", "High; compares flat-pack", "Medium; compares warranty and repair", "Very high; compares used market"],
         ["Decision cycle", "2-6 weeks", "1-3 months", "Days"],
         ["Channel fit", "D2C + showroom partner", "Showroom or retail, delivery arranged", "D2C, carrier-managed assembly"]],
        [1.15, 1.6, 1.6, 1.6]))
    f.append(src(
        "Demographic inputs: S9 (dwelling size and rooms per person), S10 (single-adult households), "
        "S12 (US one-person households), S47 (city size bands). Purchasing inputs: S17, S18, S20. "
        "Persona constructs are our synthesis, not a survey finding."))

    f.append(P("3.2  What the evidence does not show", "h2"))
    f += B([
        "No cited study reports purchase incidence by compact-living status, so conversion rates in the "
        "financial model are assumptions, labelled as such in Section 5.",
        "The 85-90 per cent consultation figure is a retail survey result and may overstate online-only "
        "purchasers who consult by chat or phone rather than in store.",
    ])
    return f