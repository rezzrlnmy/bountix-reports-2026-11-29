"""Limitations and source list."""
from cmx4lexx_common import P, B, H1, H2, H3, CAP, SP, rule, make_table, STYLES
from reportlab.platypus import PageBreak, Paragraph, Spacer
from reportlab.lib.units import cm


def limitations():
    f = [PageBreak()]
    f.append(H1("9. Limitations, assumptions and evidence gaps"))
    f.append(P("This report is a synthesis of public evidence, not an audit of any retailer, programme or project. Several limitations follow from that scope and should shape how the findings are used."))
    f.append(P("First, the market and consumer figures come from different vintages, definitions and samples. Eurostat's 2024 e-commerce data describe enterprise turnover, not consumer checkout activity;[6] the EC scoreboard's fieldwork was conducted in late 2024;[7] and the market aggregates describe 2024 transactions.[5] The report treats them as complementary context, not as a single consistent dataset. Any synthesis that adds the percentages together would be invalid."))
    f.append(P("Second, the integrity evidence is weighted toward avoided deforestation and toward projects with public documentation. Engineered removals, industrial gases and some cookstove projects are less studied. The absence of a prominent study is not evidence of quality, and the presence of one dramatic finding is not evidence that every project in a category is unreliable. The report therefore treats the evidence as a set of risk signals rather than a categorical ranking."))
    f.append(P("Third, the consumer evidence is dominated by survey data. Stated willingness to pay is not revealed willingness to pay, and the Italian/Norwegian estimate of about EUR 0.12 is a contingent-valuation result with its own assumptions.[2] The large-retailer behavioural analysis points to cost sensitivity and guilt effects,[18] but the retailer-specific data are not public. The report does not set a recommended price point because the evidence does not support a single number; it recommends a transparent method and a tested range instead."))
    f.append(P("Fourth, the legal analysis is current to the report's publication date. Directive (EU) 2024/825 is in force, while the Green Claims Directive was reported as pending with a Commission intention to withdraw in June 2025 and a 2026 Work Programme listing that reflects the proposal's status rather than an adopted replacement.[9][11] National implementations and court interpretations may differ. Retailers should obtain legal advice before publishing claims. The report's legal discussion is a summary, not legal advice."))
    f.append(P("Fifth, governance changes are fast. The 2024 review of rice cultivation schemes and the suspension of three Brazilian projects show that registry decisions can materially change the supply of specific credits.[23] A report published in 2026 should be read as a snapshot; programme statuses, prices and project vintages will have moved. The source list distinguishes sources by year so that the reader can trace the vintage of each claim."))
    f.append(P("Finally, the framework in Section 7 is an original analytical construct. It is useful for structuring due diligence and disclosure, but it is not a recognised certification standard and should not be presented as one. It should be tested against legal review, consumer research and the retailer's own risk appetite before adoption. That is the appropriate boundary for a junior-level research report: it can organise evidence and recommend a process, but it cannot certify outcomes."))
    return f


def sources():
    f = [PageBreak()]
    f.append(H1("Source list and evidence register"))
    f.append(P("The following sources were read or consulted for this report. They are listed in the order in which they are cited. Where a source is a summary, press report or organisational webpage, that is indicated. All URLs were accessed in December 2026 unless otherwise stated. The report does not rely on social media, and it does not use any paywalled or proprietary dataset.", "small"))
    entries = [
        ("[1]", "Badgley, J. et al. (2022). Global Change Biology, 28(4), 1433-1445. doi:10.1111/gcb.15943."),
        ("[2]", "Biancolin, C., Rotaris, A. and Pernot, J.-F. (2025). ‘Pricing Guilt: How consumers purchase voluntary carbon offsets in online retail.’ EMAC Proceedings 2025. https://proceedings.emac-online.org/pdfs/A2025-126267.pdf"),
        ("[3]", "Deloitte (2024). The Sustainable Consumer: UK 2024. Deloitte Insights. https://www.deloitte.com/content/dam/assets-zone2/uk/en/docs/industries/consumer/2024/deloitte-uk-sustainable-consumer-2024.pdf"),
        ("[4]", "Directive (EU) 2024/825 of the European Parliament and of the Council of 28 February 2024 amending Directive 2005/29/EC and Directive 2011/83/EU. Official Journal of the European Union, L series, 2024/825. In force 26 March 2024."),
        ("[5]", "Ecosystem Marketplace (2025). State of the Voluntary Carbon Market 2025: Meeting the Moment. Renewing Trust in Carbon Finance. Ecosystem Marketplace and the Greenhouse Gas Management Institute."),
        ("[6]", "Eurostat (2025). E-commerce statistics. Statistics Explained. European Commission. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=E-commerce_statistics"),
        ("[7]", "European Commission (2025). Consumer Conditions Scoreboard 2025. Brussels: European Commission, Directorate-General for Justice and Consumers. Fieldwork by Ipsos, November 2024."),
        ("[8]", "European Commission (2024). Q and A: the EU's new rules on making green claims and the Empowering Consumers Directive. Brussels: European Commission."),
        ("[9]", "European Parliamentary Research Service / Legislative Train (2025). Green Claims Directive (COM(2023) 169 final): legislative status and 2026 Work Programme. European Parliament."),
        ("[10]", "European Parliament (2022). The e-commerce sector and the EU Green Deal: environmental footprint and policy implications. European Parliament, IPOL_STU(2022)734013_EN."),
        ("[11]", "European Commission (2025). Status of the proposal for a Directive on green claims (COM(2023) 169 final) and 2026 Commission Work Programme. Brussels: European Commission."),
        ("[12]", "European Commission (2024). European Parliament Spring Survey 2024 and January 2024 flash survey: environmental claims and consumer trust. Brussels: European Commission."),
        ("[13]", "Gold Standard (2025). Gold Standard Annual Report 2024. Gold Standard Foundation."),
        ("[14]", "Gold Standard (2026). Project portfolio and registry data (accessed December 2026). https://www.goldstandard.org/"),
        ("[15]", "Integrity Council for the Voluntary Carbon Market (2024). Core Carbon Principles (CCP) Fact Sheet. ICVCM, September 2024. https://icvcm.org/wp-content/uploads/2024/09/CCP-Fact-Sheet-FINAL-01-8-24.pdf"),
        ("[16]", "Integrity Council for the Voluntary Carbon Market (2024). Core Carbon Principles and Assessment Framework, version 2. ICVCM, January 2024."),
        ("[17]", "Trencher, J. et al. (2024). Nature Communications, 15, 6863. doi:10.1038/s41467-024-51151-w."),
        ("[18]", "Rother, D., et al. (2025). Pricing Guilt: How consumers purchase voluntary carbon offsets in online retail. Proceedings of the European Marketing Academy Conference 2025. https://proceedings.emac-online.org/pdfs/A2025-126267.pdf"),
        ("[19]", "Sylvera (2024). State of Carbon Credits Report 2024. Sylvera Group."),
        ("[20]", "Verra (2024). VCS programme overview and registry data. Verra. https://verra.org/"),
        ("[21]", "West, P. et al. (2023). Science, 381(6660), 873-877. doi:10.1126/science.add8887."),
        ("[22]", "The Guardian, Die Zeit and SourceMaterial (2023). Investigation into Verra rainforest carbon credits, 18 January 2023."),
        ("[23]", "Climate News Network (2024). Coverage of Verra's 2024 rice-scheme review and the October 2024 proposal to review credits faster with fewer staff. Climate News Network."),
    ]
    for num, text in entries:
        f.append(Paragraph("<b>%s</b> %s" % (num, text), STYLES["source"]))
    f.append(SP(8))
    f.append(H2("Evidence register notes"))
    f.append(P("Sources [1], [10], [11], [15], [16], [19], [20] and [21] are primary or institutional sources; sources [2], [3], [17], [18] and [23] are conference, industry or news sources; sources [4], [8] and [12] are legal or survey instruments. The report distinguishes peer-reviewed research, institutional data and commentary. It does not treat a press report as equivalent to a peer-reviewed study. Where a figure appears in more than one source, the source named in the text is the one used for the figure.", "body"))
    f.append(P("No figure in this report is presented as a precise measurement unless the source reports it as such. Estimates, survey results and market aggregates are labelled as estimates, survey findings or aggregates. The report does not assert that any specific retailer's environmental impact is low, high or offset; it assesses the evidence about programmes, markets and consumer perceptions.", "body"))
    return f