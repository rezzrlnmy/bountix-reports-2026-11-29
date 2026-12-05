"""Evidence synthesis, five-layer framework and recommendations."""
from cmx4lexx_common import P, B, H1, H2, H3, CAP, SP, rule, make_table, STYLES
from reportlab.platypus import PageBreak, Paragraph, KeepTogether
from reportlab.lib.units import cm


def TH(t):
    return Paragraph(t, STYLES["table_head"])


def TC(t):
    return Paragraph(t, STYLES["table_cell"])


def evidence():
    f = [PageBreak()]
    f.append(H1("6. What the evidence says about offset quality"))
    f.append(H2("6.1 Four different kinds of evidence"))
    f.append(P("The integrity literature is often summarised as a single claim: offsets are unreliable. That summary is too crude. The evidence falls into four categories, each answering a different question. Project-level studies ask whether a specific project reduced emissions relative to a credible counterfactual. Programme-level audits ask whether a standard's procedures produced a certain outcome. Buyer-level studies ask who is buying which credits and with what stated risk. Market-level studies ask what is happening to prices, volumes and retirements. None of these can answer the question of whether a particular checkout offset is a good use of a consumer's money without additional assumptions about the project, the vintage and the claim."))
    f.append(P("The project-level studies are the most direct but the least representative. Badgley et al. (2022) analysed the California forest offset programme and found systematic over-crediting of 30.0 million tCO2e, or 29.4%, with 90% confidence intervals of 20.5-38.6 million tCO2e and 20.1-37.8%.[1] West et al. (2023) used synthetic control methods on 26 avoided-deforestation sites in six countries and found that most projects had not significantly reduced deforestation, with the successful projects achieving reductions below their claims.[21] Both are strong studies, but they cover specific programmes and regions. They do not establish that every avoidance credit is worthless, and they do not establish that every project type has the same baseline problem."))
    rows = [
        [TH("Evidence type"), TH("Representative finding"), TH("What it supports"), TH("What it does not support")],
        [TC("Project-level synthetic control (West et al. 2023)"), TC("Most of 26 sites in six countries had no significant deforestation reduction; successful projects reduced less than claimed.[21]"), TC("Baseline construction can systematically overstate outcomes; ex-post monitoring should be strengthened."), TC("A general verdict on all Verra or Gold Standard credits, or on project types outside avoided deforestation.")],
        [TC("Programme-level audit (Badgley et al. 2022)"), TC("30.0 million tCO2e, or 29.4%, of California credits were likely over-credited under coarse regional averages.[1]"), TC("Regional averaging and baseline choice can create structural over-crediting; transparent uncertainty is essential."), TC("That the entire programme is fraudulent, or that the same error applies uniformly to all registries.")],
        [TC("Buyer-level analysis (Trencher et al. 2024)"), TC("87% of offsets bought by the 20 largest retirers 2020-2023 carried a high risk of not providing real and additional reductions; most were forest conservation or renewable energy.[17]"), TC("Corporate demand can reward low-risk, low-price project types; buyer selection is a market signal."), TC("That every offset bought by a large buyer is low quality, or that the finding applies to small checkout purchases without evidence.")],
        [TC("Registry aggregates (Sylvera 2024; Verra 2024)"), TC("About 176 million tonnes retired in 2024; Verra 63% of retirements and 36% of issuances; renewables and forest conservation 58% of retirements.[19][20]"), TC("The market is concentrated in a few registries and project types; volume is not a quality measure."), TC("The average quality of a portfolio; concentration says nothing about the integrity of any specific credit.")],
        [TC("Market aggregates (Ecosystem Marketplace 2025)"), TC("2024 value US$535 million (-29%), volume -25%, average price about US$6.35; removals 381% more expensive than reductions; recent vintages +217%.[5]"), TC("Buyers are beginning to pay for vintage and removal attributes; price dispersion is widening."), TC("The quality of any individual credit; averages conceal composition.")],
        [TC("Consumer surveys (EC 2025; Eurobarometer 2024)"), TC("43% report recent environmental influence on purchases (down 13 points); about half trust most claims (down 6 points); 78% see frequent misleading claims; 87% demand independent verification.[7][12]"), TC("Verification is a baseline expectation; trust is weakening; disclosure must be more than a label."), TC("Behavioural intent or the effectiveness of any specific disclosure; survey designs differ and are not directly comparable.")],
    ]
    f.append(make_table(rows, [3.4 * cm, 4.9 * cm, 4.6 * cm, 4.7 * cm]))
    f.append(CAP("Table 5. Evidence synthesis. Sources: [1], [5], [7], [12], [17], [19], [20] and [21]. The table is an original synthesis for procurement and disclosure purposes; it does not re-analyse the underlying data."))
    return f


def framework():
    f = [PageBreak()]
    f.append(H1("7. Original synthesis: a five-layer credibility framework"))
    f.append(P("The preceding sections describe a fragmented evidence base. This section synthesises it into a practical framework for evaluating and designing an offset offer. The framework has five layers, moving from the least visible to the most visible to the consumer. The layers are cumulative: a scheme that fails the first layer cannot be rescued by good marketing, and a scheme that passes all five is not a guarantee of environmental outcomes, but it is the minimum that a credible partner should be able to demonstrate."))
    rows = [
        [TH("Layer"), TH("Core question"), TH("Evidence status"), TH("Retailer action")],
        [TC("1. Baseline integrity"), TC("Would the project have happened without carbon revenue, and is the baseline realistic?"), TC("Weakest link. Programme-level audits and synthetic-control studies document systematic over-crediting in avoidance projects.[1][21][22]"), TC("Require baseline methodology, buffer contribution and a sensitivity analysis; avoid claims that depend on a single vintage.")],
        [TC("2. Permanence and leakage"), TC("Are reductions permanent, and are emissions shifted elsewhere?"), TC("Project- and regime-specific. Removals carry reversal risk; avoided emissions carry leakage risk; buffer pools help but are not a complete guarantee.[15][21]"), TC("Separate reductions from removals; disclose reversal provisions and buffer share; prefer durable removals for high-visibility claims.")],
        [TC("3. Verification and assurance"), TC("Who verified the outcome, with what access and against what standard?"), TC("VVB and registry processes exist, but project-level assurance is uneven; certification schemes were among the least sound footprint applications.[10][15]"), TC("Name the verifier, the verification year and the registry entry; require evidence, not just a certificate.")],
        [TC("4. Disclosure and claims"), TC("Is the consumer-facing claim accurate, scoped and legally compliant?"), TC("The EC 2022 study found most footprint applications insufficient; 2024/825 restricts offset-based product neutrality.[4][8][10]"), TC("Use contribution language unless the value chain is fully covered; show calculation, standard, vintage and retirement.")],
        [TC("5. Consumer translation"), TC("Can a shopper understand the action, the cost and the limitation?"), TC("Survey evidence shows declining trust and a demand for independent verification; behavioural evidence shows cost sensitivity and guilt effects.[2][3][7][18]"), TC("Integrate a small, clear contribution; show a range and a plain-language explanation; make disclosure available without being intrusive.")],
    ]
    f.append(make_table(rows, [3.0 * cm, 4.0 * cm, 5.2 * cm, 5.6 * cm]))
    f.append(CAP("Table 6. Five-layer credibility framework. The layers are an original analytical synthesis of sources [1], [2], [3], [4], [7], [8], [10], [12], [15], [18], [21] and [22]. The framework is a decision aid, not a certification standard."))
    f.append(H2("7.1 How to use the framework"))
    f.append(P("Layer 1 is the gate. If the baseline is not credible, no amount of disclosure can make the offset meaningful. Retailers should therefore ask for the baseline methodology before asking for the label. Layer 2 determines the type of claim that is defensible: removals can support a permanence statement with qualifications, while avoided emissions are inherently less durable. Layer 3 determines whether the retailer is relying on a process it can describe. Layer 4 determines whether the claim survives regulatory review. Layer 5 determines whether the offer changes behaviour or merely creates noise."))
    f.append(P("The framework also exposes a common failure mode: a retailer may pass layer 3 (it has a certificate) but fail layers 1, 2 and 4 (the baseline is weak, the credit is a short-term avoidance credit and the claim is an unqualified neutrality statement). That combination is common in checkout marketing because it is easy to procure and easy to communicate. The corrective is to align the claim with the weakest layer. If the weakest layer is baseline integrity, the claim should be a contribution statement, not a neutrality statement. If the weakest layer is consumer translation, the retailer should simplify the offer rather than add more information."))
    return f


def recommendations():
    f = [PageBreak()]
    f.append(H1("8. Recommendations for credible offset partnerships"))
    f.append(P("The recommendations are organised around the five layers and are written for a mid-market retailer that is procuring its first credible offset offer, not for a large corporate with a dedicated carbon-market team. They are sequenced: the early recommendations are foundational, the later ones depend on them."))
    f.append(B("<b>1. Start with the claim, not the certificate.</b> Decide whether the retailer is making a product-level neutrality claim, a company-level contribution claim or a customer-level donation. If the claim is product-level neutrality, do not rely on outside offsets under the 2024/825 baseline.[4][8] If it is a contribution, say so and scope it."))
    f.append(B("<b>2. Audit the baseline before the label.</b> Require the methodology, the baseline approach, the vintage and the buffer arrangement. Ask what happens if the baseline is revised. If the provider cannot explain the counterfactual in plain language, the offer is not ready for a public claim."))
    f.append(B("<b>3. Separate reductions, removals and co-benefits.</b> A portfolio should disclose the split. Removals require permanence and reversal provisions; avoided emissions require leakage and baseline scrutiny. A single blended price hides the risk profile."))
    f.append(B("<b>4. Contract for retirement and proof.</b> Specify the registry, the retirement name, the timing and the evidence the retailer will receive. A consumer-facing offer should produce a record the retailer can reproduce. Avoid language that implies the retailer owns a physical tonne."))
    f.append(B("<b>5. Build a minimum disclosure standard.</b> Include the calculation basis, the standard and methodology, the verifier, the vintage, the retirement record and a plain-language limitation. Make it accessible at checkout and in the order confirmation. Review it against the applicable law and the Green Claims proposal's logic.[11]"))
    f.append(B("<b>6. Price for integrity, not for the lowest quote.</b> Use a tiered budget rather than a single price ceiling. Reserve a premium for durable removals where the claim requires it, and accept that the premium may exceed the average market price.[5] Do not assume that the cheapest tonne is the right tonne."))
    f.append(B("<b>7. Test the consumer experience.</b> Measure comprehension, uptake and complaints, not just conversion. A small, clear contribution that shoppers understand is better than a larger prompt that generates doubt. Track whether customers can find the explanation when they need it."))
    f.append(B("<b>8. Report outcomes and limitations.</b> Publish an annual summary of volumes, standards, project types, retirements and any changes in methodology. State what the retailer does not know. Transparency about uncertainty is more credible than a polished claim, especially in a market where trust in environmental claims is already declining.[7][12]"))
    f.append(P("These recommendations are deliberately modest. They do not require the retailer to become a carbon-market analyst. They require the retailer to treat the offset offer as a regulated claim with a supply chain, and to build the process accordingly. The evidence reviewed here supports that direction: the strongest signals of trust are transparency, independent verification and a consistent record, while the weakest are unqualified language and claims that cannot be traced to a specific retirement.[3][7][12]"))
    return f
