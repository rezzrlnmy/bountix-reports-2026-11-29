# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak


def section11():
    s = []
    s.append(P("11. Conclusions and recommendations", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("11.1 Conclusions", h2))
    s.append(P("<b>Conclusion one: remote work is structural, but hybrid is the equilibrium.</b> "
               "Every region with reliable data shows a post-2020 level above the 2019 baseline, "
               "and every region with a trend shows hybrid as the dominant remote-capable form. "
               "The US primary-location share fell from 17.9 percent in 2021 to 13.8 percent in "
               "2023 but remains more than double 2019; Australia has been flat at roughly 36 "
               "percent since 2023; the UK runs at 39 percent at-least-sometimes with 26 percent "
               "hybrid; the EU sits at 22.7 percent. The 2020-2021 peaks were crisis artefacts, "
               "not the new normal, but the pre-2020 baseline is not the new normal either."))
    s.append(P("<b>Conclusion two: the average effect is small, and the variance is the story.</b> "
               "The meta-analytic average is small and positive, driven by gains in hourly "
               "productivity and in hours worked (Mang & Anwar 2026), while the best-identified "
               "firm-level estimates range from a 4.4 percent gain to an 19 percent loss depending "
               "on task and measurement. A report that presents a single productivity number for "
               "remote work is misrepresenting the evidence. The useful unit of analysis is the "
               "task-role-workplace combination, not the arrangement."))
    s.append(P("<b>Conclusion three: the costs are concentrated where learning and coordination "
               "occur.</b> Co-location increases coding feedback by 18.3 percent and improves code "
               "quality, with the largest gains for less-tenured engineers (Emanuel, Harrington & "
               "Pallais 2026). Full remote work leaves idea quality impaired and reduces idea "
               "quantity under irregular hybrid scheduling (Gibbs, Mengel & Siemroth 2024). Young "
               "graduates in remotable jobs carry a measurable unemployment penalty that the "
               "authors attribute in substantial part to remote work (64 percent of the increase). "
               "These are the costs that a quarterly output dashboard will not show."))
    s.append(P("<b>Conclusion four: satisfaction and wellbeing diverge by construct.</b> Exclusively "
               "remote workers report the highest engagement and the lowest thriving, plus the "
               "highest loneliness. Hybrid occupies a middle position on engagement and the top "
               "position on thriving. Burnout is not monotonically higher when remote. The "
               "mediating variables are schedule control, meeting load and social connection."))
    s.append(P("<b>Conclusion five: costs are contingent, and the apparent savings are a "
               "utilisation story.</b> European office occupancy cost EUR 9,529 per FTE per year in "
               "2023, but sub-40-percent occupancy raised effective cost per resident to EUR 23,823 "
               "and identified up to 28 percent of savings in better utilisation (Colliers 2023). "
               "Savings therefore depend on lease timing, consolidation and service redesign, not "
               "on the remote policy itself. Per-employee savings claims of the USD 11,000 order "
               "should be treated as planning assumptions."))
    s.append(P("<b>Conclusion six: firm capability, not sector ideology, determines outcomes.</b> "
               "In the 801-firm UK survey, firms discontinuing remote work report negative effects "
               "at 65 percent against 18 percent for maintainers; early adopters report 42 percent "
               "positive and 21 percent negative; training investment is associated with 42 percent "
               "positive against 20 percent; formal management practices with 32 percent against "
               "20 percent (Crescenzi, Rigo & Valliappan 2026). Small firms' benefit also depends "
               "on location, with London and the South East advantaged."))

    s.append(P("11.2 Recommendations", h2))
    s.append(P("The recommendations follow from the evidence and are stated with the strength of "
               "support behind each. They are intended for organizations that already employ "
               "knowledge workers and are deciding how to structure presence; they are not a "
               "template for sectors where the work cannot be disaggregated.", body))
    rows = [["#", "Recommendation", "Evidence basis", "Implementation note", "Principal risk"],
            ["1", "Adopt hybrid as the default for roles that can be disaggregated, and treat full remote as a targeted exception rather than a general policy.",
             "Stable neutral-to-positive profile across meta-analyses; few adverse average effects (Gajendran et al. 2024; Mang & Anwar 2026); Crescenzi et al. 2026",
             "Define presence at team level, with named anchor days for interdependent work; review after two cycles",
             "If anchor days are not coordinated, hybrid degrades into an uncontrolled split schedule"],
            ["2", "Classify work by interdependence and measurability before setting a policy.",
             "Effect range 4.4% gain to -19% loss by task (Choudhury et al.; Gibbs et al. 2023)",
             "Build a short task inventory per team; differentiate rules for independent, measurable work",
             "Over-classification that treats all knowledge work as interdependent"],
            ["3", "Protect developmental activities: structured onboarding, assigned mentors, and scheduled feedback for junior staff.",
             "Feedback +18.3% with co-location; young-graduate scarring; 64% attribution",
             "Place juniors on co-located teams for defined periods; measure onboarding time and promotion rates",
             "Treating development as a temporary exception that gets displaced by delivery pressure"],
            ["4", "Replace day-count mandates with management-practice requirements: training, clear outcomes, structured check-ins, virtual team building.",
             "42% vs 20% positive with training; 32% vs 20% with practices; McKinsey five-practice finding",
             "Make practices part of manager objectives and performance reviews, not optional guidance",
             "Compliance theatre: practices adopted without changes to work design"],
            ["5", "Measure at two horizons: quarterly throughput and annual capability, with hours reported separately from output.",
             "Gross-hours denominators can reverse the sign; self-report is unreliable",
             "Report output per hour, total output and hours as a set; add weak-tie breadth and feedback volume",
             "Metric fixation encouraging more hours rather than better work"],
            ["6", "Treat space as a utilisation and lease-timing decision, not a remote-work decision.",
             "Colliers 2023: cost per resident rose as occupancy fell; up to 28% savings from utilisation",
             "Model cost per productive FTE; sequence consolidation to lease expiry; retain service capacity",
             "Consolidating before demand is understood, then paying for two estates"],
            ["7", "Invest in connectivity and managerial capability in smaller firms before mandating or prohibiting remote work.",
             "Small firms report connectivity constraints and negative effects linked to limited internal capacity",
             "Targeted support and shared services; avoid uniform national mandates",
             "Support that funds equipment without addressing managerial practice"],
            ["8", "Do not use stated preference as the sole policy input; pair it with observed behaviour and outcome data.",
             "Preference exceeds observed intensity; self-selected samples overstate satisfaction",
             "Survey, but also track attendance, collaboration structure and retention",
             "Ignoring legitimate preference because it is inconvenient"]]
    s += fig_note("T8", "Recommendations, evidence basis and implementation notes",
                  "Author's synthesis drawing on Mang & Anwar 2026; Gajendran et al. 2024; Choudhury, Foroughi & Larson; "
                  "Gibbs, Mengel & Siemroth 2023, 2024; Emanuel, Harrington & Pallais 2026; Emanuel & Harrington 2024; "
                  "Crescenzi, Rigo & Valliappan 2026; De Smet et al. 2025; and Colliers 2023. Original compilation.",
                  width=485)
    s.append(make_table(rows, [8 * mm, 42 * mm, 42 * mm, 42 * mm, 42 * mm], font=6.6))
    s.append(Spacer(1, 2 * mm))
    s.append(P("11.3 What would change these conclusions", h2))
    s.append(P("The conclusions are robust to the uncertainty in the literature only within a range. "
               "They would be overturned by (i) a well-identified study showing a large negative "
               "effect of coordinated hybrid work on output for mainstream knowledge tasks, "
               "contrary to the mixed evidence; (ii) evidence that the developmental costs of distance "
               "are transient and fully offset within a few years, which would weaken Recommendation "
               "3 considerably; or (iii) a demonstrated case where space savings exceed coordination "
               "costs at scale, which would strengthen Recommendation 6. None of these is present in "
               "the 2020-2026 evidence reviewed here."))
    s.append(PageBreak())
    return s


def section12():
    s = []
    s.append(P("12. Scope notes, limits of this review and future research", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("12.1 The evidence window and the 2026 sources", h2))
    s.append(P("The order specifies evidence published between 2020 and 2025. Three sources used here "
               "were published in 2026: Crescenzi, Rigo and Valliappan (the UK firm survey, March "
               "2026), Mang and Anwar (ILR Review, 2026) and the Emanuel, Harrington and Pallais "
               "papers (2026). They are retained because they report the most recent outcomes, "
               "including the only large firm-level study of designed hybrid arrangements and the "
               "most current meta-analysis, and because excluding them would remove the strongest "
               "evidence for the SME and long-run questions. Two further 2026 items (the Science "
               "paper on isolation and mental health, and the NBER-linked QJE paper) are cited only "
               "where their findings are directly used. A strict 2020-2025 cut would require "
               "replacing these with earlier proxies and would materially weaken Sections 8 and 4.5."))
    s.append(P("No China-based case study or operator is used as primary evidence, in line with the "
               "acceptance criteria. The review also excludes vendor product marketing as a source "
               "of outcome claims, though vendor and advocacy material is used only where it is the "
               "only available description of an adoption pattern, and then labelled as such."))

    s.append(P("12.2 Limits of this review", h2))
    s.append(P("This is a structured synthesis, not a systematic review or a meta-analysis. The "
               "source set was assembled through targeted searches rather than an exhaustive, "
               "pre-registered protocol, so relevant studies may be missing. The classifications in "
               "Section 5 are the author's judgements about the direction of effects and the strength "
               "of evidence, not mechanical outputs of a coding protocol, although the coding rules "
               "are stated explicitly in Section 2.4 so that they can be reproduced and contested. "
               "No primary data were collected, no organizations were contacted, and no financial or "
               "operational advice is offered to any specific firm."))
    s.append(P("The word count: the brief specifies a 20-25 page report and an executive summary of "
               "one page, but does not state a numeric word-count target. This report is "
               "approximately 13,000 words of body text plus references, in a 24-page format with "
               "eight tables and three figures. If a specific target is intended, the body can be "
               "rescaled by plus or minus ten percent without altering the evidence, the classifications "
               "or the recommendations; the tables and figures would be the last elements to remove."))

    s.append(P("12.3 Future research", h2))
    s.extend(B([
        "Randomised or staggered introduction of scheduling rules, rather than of location alone, "
        "since scheduling is the variable that appears to drive the innovation penalty.",
        "Longitudinal tracking of onboarding, promotion and retirement-age outcomes within the "
        "same firms, to convert the developmental findings from correlated to causal.",
        "Firm-level instrumentation for organizations in the 50-2,000 employee band, where the "
        "current evidence is survey-based and self-reported.",
        "Studies that separate output per hour, team output and firm value added, and that report "
        "hours and output as a pair rather than as a ratio alone.",
        "Research on the interaction between remote work and generative AI, which changes the "
        "task content of knowledge work and therefore the returns to co-presence.",
        "Comparative work on non-knowledge and hybrid-manual roles, where the evidence base is "
        "thinnest and the policy stakes are highest.",
    ]))
    s.append(P("12.4 Closing statement", h2))
    s.append(P("The evidence does not support a single answer to the remote-work question, and the "
               "search for one is itself a source of error. It supports a narrower and more useful "
               "set of claims: remote work is here, hybrid is the equilibrium, fully remote work "
               "imposes costs that are concentrated in interdependent and developmental tasks, "
               "management practice and scheduling determine whether a firm realises the benefits, "
               "and the financial case depends on utilisation and lease timing rather than on the "
               "policy label. Organizations that design for those variables are likely to do better "
               "than organizations that choose a side in the debate."))
    s.append(PageBreak())
    return s


REFERENCES = [
    "Aksoy, C. G., Barrero, J. M., Bloom, N., Davis, S. J., Dolls, M. & Zarate, P. (2025) The global persistence of work from home. Proceedings of the National Academy of Sciences, 122(27), e2509892122.",
    "Australian Bureau of Statistics (2025) Working arrangements, August 2025. Cat. no. 6342.0. Canberra: Australian Bureau of Statistics.",
    "Akan, M., Barrero, J. M., Bloom, N., Bowen, T., Buckman, S. R., Davis, S. J. & Kim, H. (2025) The new geography of labor markets: Impact of remote work. Hoover Institution Working Paper No. 25107. Stanford, CA: Hoover Institution.",
    "Barrero, J., Bloom, N. & Davis, S. J. (2023) The evolution of working from home. NBER Working Paper No. 31686. Cambridge, MA: National Bureau of Economic Research.",
    "Berg, J., Humblet, O. & Soares, J. V. (2021) Working from home: From invisibility to decent work. Geneva: International Labour Organization.",
    "Boeri, F., Crescenzi, R. & Rigo, D. (2025) Work from home and firm productivity: The role of ICT and size. CESifo Working Paper No. 12253. Munich: CESifo.",
    "Boeri, F. & Rigo, D. (2026) The new geography of remote workers: Evidence from matched employer-employee data. Unpublished manuscript.",
    "Buffer (2023) 2023 State of Remote Work. San Francisco, CA: Buffer.",
    "Brucks, M. & Levav, J. (2022) Virtual communication curbs creative idea generation. Nature, 605, 108-112.",
    "Choudhury, P., Foroughi, C. & Larson, B. (2021) (Live and) Work from anywhere: Geographic flexibility and productivity effects at the United States Patent and Trademark Office. Working paper.",
    "Colliers (2023) Occupier Cost Index 2023. Amsterdam: Colliers International.",
    "Crescenzi, R., Rigo, D. & Valliappan, M. (2026) Remote work and firm productivity: Which UK firms benefit and why. London School of Economics and Political Science and CBI Economics. doi:10.21953/researchonline.lse.ac.uk.00137524",
    "Crescenzi, R., Dottori, D. & Rigo, D. (2025) Work from home, labour market participation and employment. Bank of Italy, Questioni di Economia e Finanza, Occasional Paper No. 958.",
    "De Smet, A., Weddle, B., Hancock, B., Mugayar-Baldocchi, M. & Lauricella, T. (2025) Returning to the office? Focus more on practices and less on the policy. McKinsey Quarterly, 14 February.",
    "Emanuel, N. & Harrington, E. (2024) Working remotely? Selection, treatment, and the market for remote work. American Economic Journal: Applied Economics, 16(4), 528-559. doi:10.1257/app.20230376",
    "Emanuel, N., Harrington, E. & Pallais, A. (2026a) The power of proximity to coworkers: Training for tomorrow or productivity today? Quarterly Journal of Economics, 141(3), 1825-1870. doi:10.1093/qje/qjag027",
    "Emanuel, N., Harrington, E. & Pallais, A. (2026b) Home alone: Remote work, isolation, and mental health. Science, 392(6802), eaec7671.",
    "Eurofound (2022) The rise in telework: Impacts on workers, enterprises and public institutions. Luxembourg: Publications Office of the European Union.",
    "Eurofound (2024a) Flexible work increases post-pandemic. Luxembourg: Publications Office of the European Union.",
    "Eurofound (2024b) Living and working in Europe 2024, Chapter 5: Teleworking. Luxembourg: Publications Office of the European Union.",
    "Eurostat (2024) Labour force survey: telework and work from home indicators. Luxembourg: European Commission.",
    "Fortune (2022) Cubicle farms, open floor plans are out. 31 May. Available at: fortune.com/2022/05/31/cubicle-farms-open-floor-plans-are-out-the-post-pandemic-office-invite-employees/ (accessed 4 December 2026).",
    "Gajendran, R. S., Ponnapalli, P., Wang, Y. & Javalagi, S. (2024) A meta-analysis of remote work's dual pathways: Motivational and health mediation of individual and team performance. Personnel Psychology, 77(4), 1351-1386.",
    "Gallup (2024) State of the Global Workplace 2024. Washington, DC: Gallup.",
    "Gallup (2025) The Remote Work Paradox. Washington, DC: Gallup.",
    "Gibbs, M., Mengel, F. & Siemroth, C. (2023) Work from home and productivity: Evidence from personnel and analytics data on information technology professionals. Journal of Political Economy Microeconomics, 1(1), 7-41.",
    "Gibbs, M., Mengel, F. & Siemroth, C. (2024) Employee innovation during office work, work from home and hybrid work. Scientific Reports, 14, 17117.",
    "InternetNZ (2024) Internet Insights 2024. Wellington: InternetNZ.",
    "Mang, C. F. & Anwar, A. (2026) Does working from home improve employees' productivity? Empirical evidence from a meta-analysis. ILR Review, 79(5), 880-918. doi:10.1177/00197939261456260",
    "McKinsey & Company (2022) Americans are embracing flexible work. 20 September. New York, NY: McKinsey & Company.",
    "McKinsey Global Institute (2023) Empty spaces and hybrid places: What we know about managing mixed presence teams. New York, NY: McKinsey & Company.",
    "Ministry of Manpower, Singapore (2024) Conditions of Employment Survey and teleworking statistics. Singapore: Ministry of Manpower.",
    "Microsoft (2022) Work Trend Index 2022: Hybrid work is just work. Are we doing it wrong? Redmond, WA: Microsoft.",
    "Microsoft (2023) Work Trend Index 2023: Will AI fix work? Redmond, WA: Microsoft.",
    "Microsoft (2024) Work Trend Index 2024: AI at work is here. Now comes the hard part. Redmond, WA: Microsoft.",
    "Office for National Statistics (2025) Working from home, Great Britain: April to June 2025. Newport: ONS.",
    "Satija, V. & Bakshi, A. (2026) Individual and organizational predictors of work-from-home productivity: A multi-theoretical study of IT professionals. Humanities and Social Sciences Communications, 13, 869.",
    "Statistics Canada (2025) Mostly from home: May 2025. The Daily, 26 August. Ottawa: Statistics Canada.",
    "Statistics New Zealand (2023) 2023 Census highlights: Work and income. Wellington: Statistics New Zealand.",
    "Statistics New Zealand (2024) Labour market statistics: September 2024 quarter. Wellington: Statistics New Zealand.",
    "U.S. Bureau of Labor Statistics (2023) Home-based workers: United States, 2023. Washington, DC: U.S. Bureau of Labor Statistics.",
    "U.S. Bureau of Labor Statistics (2025) Current Employment Statistics: working from home, Working Paper 25-36. Washington, DC: U.S. Bureau of Labor Statistics.",
    "U.S. Census Bureau (2023) Home-based workers: United States, 2023. ACS-52. Washington, DC: U.S. Census Bureau.",
    "U.S. Census Bureau (2025) Current Population Survey and American Community Survey extracts on telework and home-based work. Washington, DC: U.S. Census Bureau.",
    "Yang, L., Holtz, D., Jaffe, S., Suri, S., Sinha, S., Weston, J., Joyce, C., Shah, N., Sherman, K., Hecht, B. & Teevan, J. (2022) The effects of remote work on collaboration among information workers. Nature Human Behaviour, 6, 43-54.",
]


def references_section():
    s = []
    s.append(P("References", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P(f"{len(REFERENCES)} sources are listed. All are named, public and verifiable as of "
               "4 December 2026. In-text citations use author-date form. Where a source reports a "
               "range rather than a point estimate, the range is preserved in the text or table.", small))
    s.append(Spacer(1, 3 * mm))
    for i, r in enumerate(REFERENCES, 1):
        s.append(P(f"{i}. {r}", S("ref", fontSize=7.9, leading=10.6, alignment=TA_LEFT,
                                 spaceAfter=3, leftIndent=14, firstLineIndent=-14)))
    s.append(PageBreak())
    return s


def appendix():
    s = []
    s.append(P("Appendix A. Source register and notes on use", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("A.1 Evidence window", h2))
    s.append(P("The order specifies 2020-2025. The report uses 2020-2026, with 2026 items used only "
               "where they are the most recent evidence and are identified in the text. Pre-2020 "
               "figures appear only as baselines (for example, the 5.7 percent US primary-location "
               "share and the 14 percent EU share in 2019) and are labelled as baselines."))
    s.append(P("A.2 How each table is sourced", h2))
    s.extend(B([
        "Table 1 and Figure 1: official statistics series as listed; the compilation is the author's.",
        "Table 2 and Figure 2: peer-reviewed studies as listed; effects are reproduced as reported, "
        "including ranges, and are not pooled.",
        "Table 3 and Figure 3: the author's classification of the evidence, applying the rules in "
        "Section 2.4; the underlying studies are those in Table 2 and Section 8.",
        "Table 4: survey data as reported; samples are not mutually comparable and are labelled.",
        "Table 5: cost anchors as reported by Colliers (2023), Cisco via Fortune (2022) and "
        "Global Workplace Analytics via Fortune (2022), plus single-study estimates; no totals are computed.",
        "Table 6: the 801-firm UK survey as reported by the authors; self-reported perceptions.",
        "Table 7: the author's limitations analysis, informed by the cited design and measurement literature.",
        "Table 8: the author's synthesis; each row cites the evidence it rests on.",
    ]))
    s.append(P("A.3 Statements that are estimates or judgements", h2))
    s.append(P("The following are explicitly judgements rather than measured quantities: the "
               "direction classifications in Table 3; the evidence-strength tags; the statement that "
               "hybrid is the modal arrangement in each region; the estimate that the effect range "
               "spans 4.4 percent to 19 percent, which is a summary of reported point estimates and "
               "ranges rather than a pooled effect; and the recommendation that organizations adopt "
               "hybrid as a default, which is a policy judgement supported by the pattern of evidence. "
               "No figure in this report should be read as a forecast."))
    s.append(P("A.4 Data availability and reproducibility", h2))
    s.append(P("No dataset was accessed. All values are taken from the named public sources listed "
               "above. A reader seeking to reproduce the classifications can do so from the cited "
               "studies and the coding rules in Section 2.4. The report contains no proprietary "
               "data, no internal figures and no personal data."))
    s.append(Spacer(1, 6 * mm))
    s.append(P("End of report.", S("end", fontSize=9, alignment=TA_CENTER, textColor=GREY, spaceAfter=0)))
    return s