"""Section 7 - feasibility scorecard."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak
from rpt_base import P, B, src, data_table


def build():
    f = []
    f.append(P("7  Feasibility scorecard", "h1num"))
    f.append(P("Twelve weighted factors score 52.8 of 100, which falls in the conditional-phased band", "h1"))
    f.append(P(
        "The scorecard uses twelve factors, each weighted to sum to 100 and each scored 1-5 against the "
        "evidence in this report. The weighted score is the sum of weight multiplied by score, divided "
        "by 500, expressed on 100. Bands are explicit: <b>below 45 is a stop</b>, <b>45-59 is a conditional "
        "phased entry with a month-6 gate</b>, and <b>60 and above is a full entry</b>. The method is "
        "deliberately mechanical so that a reviewer can change a weight or a score and see the effect.",
        "body"))

    f.append(P("7.1  Factors, weights and scores", "h2"))
    f.append(data_table(
        ["#", "Factor", "Weight", "Score 1-5", "Weighted", "Basis in this report"],
        [["1", "Demand pool and compact share", "12", "3", "36", "S1, S8, S9, S10, S12, S47"],
         ["2", "Price and value position", "10", "2", "20", "S17, S18, S20"],
         ["3", "Unit economics and AOV", "12", "1", "12", "S23, S24, S25, S40, S5"],
         ["4", "Channel access and consultation", "10", "3", "30", "S17, S18, S23, S24"],
         ["5", "Brand and trust", "8", "2", "16", "S17, S20, S38, S39"],
         ["6", "Tariff and trade exposure", "10", "2", "20", "S29, S30, S31, S32"],
         ["7", "Ecodesign and compliance", "8", "2", "16", "S33, S34, S35, S36, S37"],
         ["8", "Logistics and last-mile", "10", "2", "20", "S29, S30, S40, S41, S42"],
         ["9", "Returns and complaint risk", "8", "1", "8", "S22, S23, S24, S38"],
         ["10", "City density and addressable stock", "8", "4", "32", "S8, S9, S47"],
         ["11", "Competitive intensity", "12", "2", "24", "S1, S3, S5, S16, S20"],
         ["12", "Execution capability", "10", "3", "30", "S22, S23, S24, S40"],
         ["", "<b>Total</b>", "<b>100</b>", "", "<b>264</b>", "<b>52.8 / 100</b>"]],
        [0.3, 2.05, 0.65, 0.8, 0.8, 1.9]))
    f.append(src("Weights and scores are the author's assessment, grounded in the cited evidence. "
                 "Weighted sum 264 divided by 500 equals 52.8."))
    f.append(Spacer(1, 2 * mm))

    f.append(P("7.2  Sensitivity", "h2"))
    f.append(data_table(
        ["Scenario", "Change", "Weighted sum", "Score", "Band"],
        [["Base case", "As scored", "264", "52.8", "Conditional phased entry"],
         ["Ecodesign and tariff resolve", "One point each on factors 6 and 7", "282", "56.4", "Conditional phased entry"],
         ["Logistics and returns also improve", "One point each on factors 8 and 9", "300", "60.0", "Full entry"],
         ["Tariff doubles and returns reach 15%", "Factor 6 to 1, factor 9 stays 1", "254", "50.8", "Conditional, tighter gate"],
         ["Localisation fails, no partner", "Factor 12 to 1, factor 4 to 1", "234", "46.8", "Conditional, gate at month 3"]],
        [1.95, 2.15, 1.1, 0.8, 1.6]))
    f.append(src("Scenarios are arithmetic on the scored table, not forecasts. The 60.0 threshold is reached "
                 "only when operational factors, not demand factors, improve."))
    f.append(Spacer(1, 3 * mm))
    return f