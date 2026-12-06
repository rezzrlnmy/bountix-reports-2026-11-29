"""Section 1 - market size, segment logic and city-level sizing."""
from reportlab.platypus import Spacer, PageBreak
from reportlab.lib.units import mm
from rpt_base import P, B, src, data_table, HRule


def build():
    f = []
    f.append(P("1  Market size, segment logic and city-level sizing", "h1num"))
    f.append(P("The market is large, growing slowly, and split by business model", "h1"))
    f.append(P(
        "The ready-to-assemble (RTA) segment is tracked at <b>USD 16.48bn in 2025</b>, <b>USD 17.58bn in "
        "2026</b> and <b>USD 25.24bn by 2031</b>, a <b>7.36 per cent</b> compound rate [S1]. That is "
        "moderate for a furniture category: growth comes from volume and from second-hand substitution "
        "more than from new premium units. The European modular and flat-pack market is reported at "
        "<b>USD 17.8bn in 2025</b>, growing to <b>USD 26.1bn by 2033</b> at <b>4.8 per cent</b> [S4], with "
        "Europe holding roughly 30 per cent of global RTA value [S3]. Second-hand furniture is the faster "
        "compounding pool at <b>USD 13.5bn in 2025</b> to <b>USD 25.5bn by 2033</b>, <b>9.2 per cent</b> [S5], "
        "and is the pressure point that any new-entry price claim must survive.",
        "body"))
    f.append(P(
        "For a compact-living brand the useful reading is not the total but the mix. Compact, multi-function "
        "and assembly-light formats sit inside RTA growth but are a minority of value, so a brand that "
        "sells only modular sets competes in a sub-segment whose size is not separately reported. Planning "
        "therefore uses the RTA total as the ceiling and the second-hand curve as the substitution risk, "
        "and treats compact-specific incidence as an assumption to be tested, not a datum.",
        "body"))
    f.append(data_table(
        ["Segment", "Base year", "2031 / 2033", "CAGR", "Source"],
        [["Ready-to-assemble furniture", "USD 16.48bn (2025)", "USD 25.24bn (2031)", "7.36%", "S1"],
         ["Europe modular and flat-pack", "USD 17.8bn (2025)", "USD 26.1bn (2033)", "4.8%", "S4"],
         ["Second-hand furniture (resale)", "USD 13.5bn (2025)", "USD 25.5bn (2033)", "9.2%", "S5"]],
        [1.95, 1.35, 1.35, 0.75, 0.55]))
    f.append(src("[S1], [S2], [S4], [S5]. Published estimates as reported by the cited publishers; no adjustment made."))
    f.append(Spacer(1, 2 * mm))

    f.append(P("1.1  Sizing by city: compact stock, not national averages", "h2"))
    f.append(P(
        "National dwelling averages are the wrong unit. Average EU dwellings were <b>102.8 m2</b> with "
        "<b>1.7 rooms per person</b> [S9], but city one-bed units in dense European cores are materially "
        "smaller, and the US one-bed average is around <b>70 m2</b> [S47]. The bands below are planning "
        "ranges derived from that published spread and from new-supply mix, not published city statistics; "
        "they are labelled as our estimates and are used only to size the addressable unit count.",
        "body"))
    f.append(data_table(
        ["Market", "1-bed band, m2", "2-bed band, m2", "Why it suits a modular brand"],
        [["Paris", "28-35", "48-60", "Small stock, high density, rent ceiling on gross rent"],
         ["Berlin", "48-58", "75-95", "Mietschuldenfreiheit-era small flats, strong second-hand demand"],
         ["Copenhagen", "33-42", "60-75", "Compact stock, low friction, high design spend"],
         ["Amsterdam", "34-44", "64-82", "Landlord-controlled stock, quality sensitive"],
         ["London", "36-46", "68-85", "Short lettings, high turnover, online purchase lead"],
         ["New York / Chicago", "38-52 / 50-62", "72-92 / 85-110", "Smaller units in Manhattan, larger in Chicago"],
         ["Toronto / Dallas", "44-58 / 55-70", "82-108 / 95-125", "Larger detached stock, weak fit for flat-pack"],
         ["Phoenix", "58-72", "100-130", "Sprawling stock, low density, poor fit"]],
        [1.25, 1.15, 1.15, 2.95]))
    f.append(src(
        "S47 (compiled city apartment sizes) and S9 (EU dwelling statistics). Bands are our estimates, "
        "derived from those sources; they are not published city statistics."))
    
    f.append(Spacer(1, 3 * mm))
    return f