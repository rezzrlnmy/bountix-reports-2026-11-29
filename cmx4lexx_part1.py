"""Front matter, executive summary, methodology and market context."""
from cmx4lexx_common import P, B, H1, H2, H3, CAP, SP, rule, make_table, STYLES, NAVY, TEAL, LIGHT
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate


def front_matter():
    f = []
    f.append(Paragraph("Carbon-offset programme credibility and consumer trust gaps in European e-commerce", STYLES["title"]))
    f.append(SP(10))
    f.append(Paragraph("A research report on programme integrity, disclosure and consumer trust in European online retail, 2021-2026", STYLES["subtitle"]))
    f.append(P("This report maps how European online retailers implement carbon-offset schemes, assesses the accreditation and verification quality of the programmes they rely on, and identifies the gap between the claims made at checkout and the outcomes that independent evidence can support. It focuses on mid-market retailers rather than mega-platforms, because that segment combines commercial exposure with limited in-house assurance capacity.", "body"))
    f.append(P("The report is organised around five questions: what the market and policy environment look like; how a checkout offer is designed and priced; what accreditation and certification do and do not guarantee; what consumer-trust evidence shows; and how the evidence can be synthesised into a usable framework. It concludes with recommendations for retailers seeking credible offset partnerships, a limitations note and a source register.", "body"))
    f.append(NextPageTemplate("body"))
    f.append(PageBreak())
    f.append(Paragraph("Contents", STYLES_H1()))
    f.append(Spacer(1, 8))
    toc = [
        ("Executive summary", "3"),
        ("Methodology note", "5"),
        ("1. Market and policy context", "6"),
        ("2. How European e-commerce builds an offset offer", "8"),
        ("3. Accreditation, certification and the integrity problem", "11"),
        ("4. Pricing, disclosure and programme comparison", "14"),
        ("5. Consumer trust and the perception gap", "16"),
        ("6. What the evidence says about offset quality", "18"),
        ("7. Original synthesis: a five-layer credibility framework", "19"),
        ("8. Recommendations for credible offset partnerships", "20"),
        ("9. Limitations, assumptions and evidence gaps", "21"),
        ("Source list and evidence register", "22"),
    ]
    rows = [[Paragraph("<b>%s</b>" % a, STYLES_BODY()), Paragraph(b, STYLES_CAPS())] for a, b in toc]
    t = Table(rows, colWidths=[14.6 * cm, 2.6 * cm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.25, colors.HexColor("#dde6ea")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    f.append(t)
    f.append(SP(14))
    f.append(rule())
    f.append(Paragraph("Deliverable list", STYLES_H2()))
    f.append(P("This report is a single long-form PDF. It contains the executive summary, methodology note, nine thematic and analytical sections, six original tables including a programme comparison and a five-layer credibility matrix, a source list with an evidence register, and a limitations note. No separate data file, slide deck or CSV companion is required by the brief; the comparison data are therefore reproduced inside the PDF in Tables 1-6 so that every figure can be traced without leaving the document. The source register records the role each source plays and the claim it supports."))
    f.append(P("The report is written for a senior-stakeholder audience. It distinguishes three kinds of statement throughout: verified facts attributed to a named source and year; assessments that synthesise multiple sources; and assumptions or estimates, which are explicitly labelled and carried into the limitations section. No claim about a specific retailer's environmental impact is made unless a cited source provides the evidence."))
    f.append(PageBreak())
    return f


def STYLES_H1():
    from cmx4lexx_common import STYLES
    return STYLES["h1"]


def STYLES_H2():
    from cmx4lexx_common import STYLES
    return STYLES["h2"]


def STYLES_BODY():
    from cmx4lexx_common import STYLES
    return STYLES["body"]


def STYLES_CAPS():
    from cmx4lexx_common import STYLES
    return STYLES["body"]


def exec_summary():
    f = []
    f.append(H1("Executive summary"))
    f.append(P("European online retail has moved from scepticism about carbon offsets to operationalisation. Checkout offers now convert a small share of baskets into a voluntary charge, and several large platforms present the charge as a simple contribution to a climate project. The market evidence suggests that the commercial infrastructure is mature while the integrity infrastructure is uneven. This report maps that asymmetry across accreditation, pricing, disclosure and consumer perception, and argues that the most useful test for a mid-market retailer is not whether a programme has a certification label, but whether the label is attached to a verifiable claim at the level at which the consumer is sold."))
    f.append(P("The evidence base is broad but uneven. Eurostat reports that 23.59% of EU enterprises made e-sales in 2024 and that e-sales accounted for 19.49% of their turnover; web sales to private consumers were a much smaller 4.04% of turnover. In 2025, 78% of EU internet users aged 16-74 bought or ordered goods or services online. The European Parliament's 2022 study of e-commerce and the Green Deal found that no application of the methods it reviewed was scientifically sound for calculating the full environmental footprint of online sales, and that certification schemes were among the least sound. That finding matters for offsets because a checkout offset is only as credible as the footprint it is meant to compensate, and the footprint is often estimated with commercial, non-standardised methods."))
    f.append(P("The supply side is larger and more contested than the checkout literature implies. Ecosystem Marketplace's 2025 assessment of the voluntary carbon market puts 2024 transaction value at US$535 million, down 29% on 2023, with volume down 25% and the average transaction price at about US$6.35 per tonne. Retirements from the ten largest standards plateaued at 182 million tonnes in 2024. Sylvera's 2024 review puts total retirements at about 176 million tonnes, with Verra accounting for 63% of retirements but only 36% of issuances; renewables and forest conservation together represented 58% of retirements. The concentration is both a market-structure fact and an integrity risk: when one registry dominates retirements, registry-level governance choices become market-level governance choices."))
    f.append(P("The integrity record is not uniform. West et al. (2023), using synthetic control methods on 26 REDD+ project sites in six countries, found that most projects had not significantly reduced deforestation and that those which had did so at levels substantially below their claims. Badgley et al. (2022) estimated systematic over-crediting of 30.0 million tCO2e, or 29.4% of the credits analysed, in California's forest offset programme. Trencher et al. (2024) examined the twenty companies that retired the most offsets between 2020 and 2023 and found that 87% of the offsets they purchased carried a high risk of not providing real and additional emissions reductions, with most sourced from forest conservation and renewable energy. These are not isolated technical disagreements. They describe a structural feature of avoidance-based credits: the claim is a comparison with a counterfactual that is never observed, and the quality of the claim depends on assumptions about baselines, leakage and permanence that are difficult for a buyer to audit."))
    f.append(P("The most widely cited challenge to the largest registry remains the January 2023 investigation by the Guardian, Die Zeit and SourceMaterial. The investigation reported that more than 90% of rainforest offset credits approved by Verra were likely to be 'phantom credits' and that 94% of credits from 29 projects had no climate benefit; it also reported that the threat to forests had been overstated by about 400% on average, or about 950% when three Madagascar projects were excluded. Verra disputed the findings and argued that the methods could not capture local conditions. The dispute itself is analytically important: it shows that the disagreement is not about whether baselines are hard, but about who bears the burden of proof when a credit is sold to a consumer who cannot inspect the forest."))
    f.append(P("Policy has moved faster than the evidence base. Directive (EU) 2024/825, which entered into force on 26 March 2024, prohibits claims that a product is neutral, reduced or positive in greenhouse gas terms where those claims rest on offsetting outside the product's own value chain. It does not prevent a company from advertising an investment in a carbon credit project, provided the communication is not misleading. The separate Green Claims Directive proposal, adopted in Parliament at first reading in March 2024, would have required lifecycle-based substantiation and transparent reporting of offsets; the Commission announced on 20 June 2025 that it intended to withdraw the proposal, and it remained listed as pending in the 2026 Work Programme. The practical consequence is that the 2024/825 prohibition is the operative consumer-protection baseline, while the more demanding substantiation regime remains unfinished."))
    f.append(P("Consumer evidence points to a trust gap rather than apathy. The European Commission's 2025 Consumer Conditions Scoreboard reports that 43% of EU consumers said environmental considerations influenced at least one or two of their recent purchases, 13 percentage points less than in 2022, and that about half agreed that most environmental claims about products and services are reliable, down 6 percentage points since 2022. A January 2024 Eurobarometer analysis found that 78% of respondents said companies often make misleading environmental claims and 87% said a credible environmental label needs independent verification. Deloitte's 2024 UK survey found that 58% of respondents said at least one of eight trust builders could influence their trust, with transparency, independent accreditation and a strong sustainability record named as the most credible builders; some commitments, including third-party recognition and net-zero verification, had lost persuasive power. Deloitte's Italian survey found that slightly more than a third of respondents often verify environmental claims and a quarter rarely or never do."))
    f.append(P("The checkout evidence is instructive because it measures behaviour rather than attitude. Rother et al. (2025), using large-scale transactional data from a pioneering European retailer, found that consumers are highly cost-sensitive and evaluate offset cost relative to transaction value; a follow-up laboratory study suggested that price influences purchase intention beyond cost saving by activating guilt. Biancolin, Rotaris and Pernot (2025) estimated an average willingness to pay of about EUR 0.12 for greener delivery among 3,791 respondents in Italy and Norway, and argued that transparency about grams of CO2 saved per euro, backed by regulatory oversight, is central to uptake. The implication for retailers is that a small, clearly disclosed charge can be acceptable, but only when the consumer can see what it buys and how the provider is held to account."))
    f.append(P("This report's central judgement is that the credibility gap is best understood as five separable layers: baseline integrity (what would have happened without the project), additionality (whether the carbon revenue caused the reduction), permanence (whether the avoided or removed emission stays avoided), disclosure (whether the claim is specific, comparable and auditable), and consumer translation (whether the message communicates an actual impact rather than an abstract offset). Most current programmes are strong at the first two on paper and weak at the last two in practice. A retailer that asks only 'is this standard accredited?' will miss the more consequential questions: who set the baseline, what discount for uncertainty is applied, what happens if the project fails, and whether the consumer is told the difference between avoidance and removal."))
    f.append(P("The recommendations that follow are deliberately operational. They cover programme selection, contract terms, disclosure design, internal assurance and consumer communication. The strongest single recommendation is to separate the marketing claim from the offset purchase: describe the contribution as a contribution, state the standard and vintage, disclose the project type and price band, avoid 'carbon neutral' language for products, and commission an independent check of the footprint method before the offset quantity is fixed. The weakest common practice is to use a single average price and a generic label to represent a portfolio of projects with very different risk profiles. A credible programme is not one with the lowest price per tonne; it is one where the price, the vintage, the project type and the verification evidence are consistent with the claim being made."))
    f.append(P("The report is explicit about what it cannot establish. It does not have access to proprietary checkout data from named retailers, nor does it conduct a new survey. Its estimates are derived from published sources and are labelled as such. The evidence base is also geographically uneven: the strongest peer-reviewed studies are concentrated in tropical forest and US forest-offset contexts, while European retail checkout behaviour is documented mainly in a small number of academic studies and one national survey. Those limitations are set out in Section 9, and they shape the confidence attached to each recommendation."))
    return f


def methodology():
    f = [PageBreak()]
    f.append(H1("Methodology note"))
    f.append(H2("Research design"))
    f.append(P("This is a desk-based evidence review and synthesis. The objective was to produce a defensible account of how European online retailers implement carbon-offset programmes, how the accreditation and certification landscape is structured, and where the documented consumer-perception evidence suggests a gap between claimed impact and verified outcomes. The design is a structured literature and policy review with a comparative programme table and an original analytical framework. It is not a meta-analysis, a primary survey or a forensic audit of any retailer's portfolio."))
    f.append(P("The review follows a three-stage protocol. First, the scope was fixed from the brief: European-market online retail, 2021-2026, with attention to accredited and non-accredited providers, certification frameworks (including Verra and the Gold Standard), pricing tiers, disclosure practices, and consumer-trust survey data where available. Second, sources were searched and screened using public web search and page extraction, with priority given to peer-reviewed research, official statistics, supranational and intergovernmental reports, regulatory texts, registry and standard-setter publications, and major company or standard-setter annual reports. Third, relevant findings were extracted, attributed and synthesised. Where a figure came from a secondary summary of a primary document, the primary document was identified and the summary was used only to locate it."))
    f.append(H2("Source selection and quality hierarchy"))
    f.append(H2("Analytical framework"))
    f.append(P("The framework was developed to organise a fragmented literature around the question a consumer actually faces: what did my purchase cause, what did my payment buy, and how would anyone know whether it worked? Five layers were used. Baseline integrity concerns the counterfactual against which the project is measured. Additionality concerns whether the carbon revenue changed the project's behaviour. Permanence concerns whether the avoided or removed emission remains out of the atmosphere. Disclosure concerns whether the claim is specific, comparable and auditable. Consumer translation concerns whether the message communicates an impact rather than an abstract offset. The five-layer framework is the report's original synthesis; it is applied to the programme comparison and to the consumer evidence in Sections 4 and 7."))
    f.append(P("The comparative tables use a consistent set of dimensions: administering body, establishment year, core project types, accreditation status, 2024 scale, and documented integrity issues. The integrity column is deliberately qualitative. It records documented disputes, findings or governance events, not a numerical score, because the underlying evidence is not commensurable across registries and project types. Where a source gives a figure for a specific measure, the figure is reproduced; where the report interprets a pattern, the interpretation is marked as the report's assessment."))
    f.append(H2("What was not done"))
    f.append(H2("Reproducibility"))
    f.append(P("The source list gives the publisher, year, title and URL for every source. The evidence register records the claim each source is used to support. The comparison tables are built from the sources listed; no figure in a table is drawn from an unlisted source. The PDF was generated programmatically with reportlab and verified with pypdf for page count, extracted-text length and the presence of the required sections and source list. The verification script and its output are reproducible from the files in the delivery directory."))
    return f
