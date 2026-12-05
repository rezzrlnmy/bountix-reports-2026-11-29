"""Pricing, disclosure, programme comparison and consumer trust."""
from cmx4lexx_common import P, B, H1, H2, H3, CAP, SP, rule, make_table, STYLES
from reportlab.platypus import PageBreak, Paragraph, KeepTogether
from reportlab.lib.units import cm


def TH(t):
    return Paragraph(t, STYLES["table_head"])


def TC(t):
    return Paragraph(t, STYLES["table_cell"])


def pricing():
    f = [PageBreak()]
    f.append(H1("4. Pricing, disclosure and programme comparison"))
    f.append(H2("4.1 Why price is a weak signal"))
    f.append(P("Retailers often treat the price per tonne as the main test of an offset purchase. The evidence suggests that price is a weak stand-alone signal. A low price may reflect genuine low cost, but it may also reflect a project type with weak additionality, an old vintage, a methodology with generous baselines, or a portfolio in which high-quality credits are diluted with low-quality ones. A high price may reflect scarcity, removal technology or brand positioning rather than durability. The market aggregates hide the composition: Ecosystem Marketplace's average of about US$6.35 per tonne in 2024 is a weighted figure across a mix of project types and vintages, not a quote for a particular credit.[5]"))
    f.append(H2("4.2 Pricing tiers and their integrity profile"))
    f.append(P("Table 2 translates common price tiers into the questions a procurement team should ask. The tiers are descriptive, not a rating scale: a low tier is not automatically inappropriate, and a high tier is not automatically appropriate. The point is that each tier carries a different evidence burden and a different disclosure obligation."))
    rows = [
        [TH("Tier"), TH("Typical market position"), TH("What it often signals"), TH("Evidence to demand")],
        [TC("Entry / low"), TC("Roughly US$3-8 per tonne; broad availability"), TC("Avoided emissions, older vintages, high-volume project types; cost-driven selection"), TC("Methodology, baseline method, VVB name, vintage, retirement record, project location")],
        [TC("Mid"), TC("Roughly US$8-20 per tonne; selective supply"), TC("Better-documented baselines, more recent vintages, some co-benefit evidence; still project-specific"), TC("Methodology-level CCP status, verification reports, third-party review, co-benefit evidence")],
        [TC("Premium / removal"), TC("Above US$20 per tonne; engineered or durable removals"), TC("Durability, permanence provisions, higher monitoring and verification cost; premium reflects risk and technology"), TC("Permanence and reversal provisions, buffer contribution, independent monitoring, retirement contract, registry entry")],
    ]
    f.append(make_table(rows, [2.5 * cm, 4.1 * cm, 4.6 * cm, 6.4 * cm]))
    f.append(CAP("Table 2. Illustrative pricing tiers and evidence burden. Price bands are analytical approximations drawn from the 2024-2025 market aggregates in source [5]; they are not retail quotes and should not be used as a procurement threshold."))
    f.append(H2("4.3 What a defensible disclosure contains"))
    f.append(P("A defensible checkout disclosure does more than state that an offset was purchased. It should answer the consumer's implicit questions: what is being offset, how was the amount calculated, what standard or programme was used, who verified it, what happened to the money, and what the consumer can do if they want to know more. The following checklist is a practical synthesis, not a legal opinion; it should be reviewed against the applicable law and the retailer's own risk assessment."))
    f.append(B("<b>Calculation:</b> the basis of the per-order figure (order value, weight, distance or product footprint), the emission factor or average used, and whether a range or uncertainty is shown."))
    f.append(B("<b>Standard:</b> the programme and methodology, the CCP status if applicable, and whether the label is programme-level or project-specific."))
    f.append(B("<b>Verification:</b> the independent verifier or registry, the verification year, and where the evidence can be inspected."))
    f.append(B("<b>Retirement:</b> whether credits are retired in the consumer's name, the retailer's name or a client account, and how proof of retirement is provided."))
    f.append(B("<b>Language:</b> a contribution or funding statement rather than an unqualified neutrality claim; clear separation of reductions, removals and co-benefits."))
    f.append(B("<b>Records:</b> a receipt, email or account page that the consumer can keep, with a date and a reference."))
    f.append(H2("4.4 Programme comparison"))
    f.append(P("Table 3 compares the major programme families at the level that is relevant to a retailer: scale, governance emphasis, CCP status and the consumer-facing implication. The comparison is deliberately conservative. It does not rank programmes by quality, because the evidence reviewed here does not support a defensible ranking of individual projects. It identifies what each programme does well and what a retailer should verify before relying on it."))
    rows2 = [
        [TH("Programme / family"), TH("Scale and profile"), TH("CCP status"), TH("Consumer-facing implication")],
        [TC("Verra (VCS)"), TC("Cumulative issuance of more than 1.3 billion credits and more than one billion tonnes across over 4,254 active projects in 134 countries; dominant share of retirements and a large issuance base.[19][20]"), TC("CCP-approved programme; methodologies assessed individually.[15][16]"), TC("Scale and familiarity support procurement, but programme-level approval does not audit every project; methodology-level diligence is essential.")],
        [TC("Gold Standard"), TC("84 million credits issued in 2024 and 35 million retired; 3,848 projects in 110 countries and 621 new projects; strong co-benefit and SDG orientation.[13]"), TC("CCP-approved programme.[15]"), TC("Co-benefit focus can support a credible contribution story; consumers should still see the project type, vintage and retirement evidence.")],
        [TC("Other CCP-approved programmes (ACR, CAR, ART and others)"), TC("Programme-specific; not assessed in this review. The ICVCM fact sheet identifies the five largest programmes as CCP-eligible.[15]"), TC("CCP-approved at programme level; methodology assessment varies.[16]"), TC("A valid option, but the retailer should not assume equivalence with the two largest programmes without checking project-type mix and verification records.")],
        [TC("Non-CCP or unaccredited"), TC("A wide range of projects and price points; no CCP label."), TC("Not assessed against the CCP rulebook."), TC("Higher uncertainty. A retailer may still buy, but should treat the evidence burden as higher and avoid strong language that implies independent high-integrity verification.")],
    ]
    f.append(make_table(rows2, [3.2 * cm, 5.0 * cm, 3.6 * cm, 6.2 * cm]))
    f.append(CAP("Table 3. Programme-level comparison. Source: sources [13], [15], [16], [19] and [20]. The table is a procurement aid, not a certification or a ranking of project quality."))
    return f


def trust():
    f = [PageBreak()]
    f.append(H1("5. Consumer trust and the perception gap"))
    f.append(H2("5.1 The gap between claim and verification"))
    f.append(P("The consumer trust problem in e-commerce offset schemes has two layers. The first is an information gap: consumers may not know that an offset exists, how it works or what it costs. The second is a credibility gap: even when they know, they may not believe the claim because they cannot verify it, because they have heard of misleading green marketing, or because the claim sounds like a marketing tactic. The European Commission's 2025 Consumer Conditions Scoreboard captures the shift in sentiment: 43% of respondents said environmental considerations influenced at least one or two of their recent purchases, 13 percentage points less than in 2022, and about half agreed that most environmental claims about products and services are reliable, down 6 percentage points since 2022.[7]"))
    f.append(P("The Eurobarometer analysis from 2024 is starker: 78% of respondents said companies often make misleading environmental claims, and 87% said a credible label needs independent verification.[12] These figures should be read with care. Survey responses are not behavioural data, and the samples differ. But the direction is consistent across sources: consumers want verification, and they are increasingly alert to the difference between a claim and a check. Deloitte's UK survey found that 58% of respondents said at least one of eight trust builders could influence their trust, with transparency, independent accreditation and a strong record named as the most credible; some commitments, including third-party recognition, had lost persuasive power.[3] The pattern is that the credibility of a scheme depends less on the label than on the evidence behind it."))
    f.append(H2("5.2 What the evidence shows"))
    rows = [
        [TH("Source"), TH("Finding"), TH("Relevance to checkout offsets")],
        [TC("European Commission, Consumer Conditions Scoreboard 2025 (fieldwork November 2024)[7]"), TC("43% say environmental considerations influenced at least one or two recent purchases (down 13 points from 2022); about half agree most environmental claims are reliable (down 6 points)."), TC("Demand for green choice is broad but softening; trust in claims is weakening, so disclosure must do more work.")],
        [TC("Eurobarometer, May 2024 analysis of the January 2024 flash survey[12]"), TC("78% say companies often make misleading environmental claims; 87% say a credible label needs independent verification."), TC("Verification is a baseline expectation, not a differentiator. A label without independent verification will not close the gap.")],
        [TC("Deloitte, UK Sustainable Consumer 2024[3]"), TC("58% say at least one of eight trust builders could influence trust; transparency, independent accreditation and a strong record are most credible; some third-party recognition has lost persuasive power."), TC("Retailers should document evidence and avoid relying on badge-wearing alone.")],
        [TC("Rother et al. 2025, EMAC proceedings[18]"), TC("Consumers are highly cost-sensitive and evaluate the offset relative to transaction value; guilt can drive purchase intention beyond cost savings."), TC("Pricing and framing matter. A charge that feels large relative to the basket can trigger resistance.")],
        [TC("Biancolin, Rotaris and Pernot 2025[2]"), TC("Survey of 3,791 respondents in Italy and Norway; average willingness to pay about EUR 0.12 for greener delivery; frequent shoppers more likely to pay; information during purchase can increase contribution."), TC("Even a small willingness to pay is meaningful, but it is a contingent estimate. Voluntary donation systems need oversight and truthful information about fund use.")],
    ]
    f.append(make_table(rows, [4.6 * cm, 6.0 * cm, 7.0 * cm]))
    f.append(CAP("Table 4. Consumer evidence on claims, trust and willingness to pay. Sources: [2], [3], [7] and [12]. The table summarises findings from different methods and samples; it is not a single consistent survey."))
    f.append(H2("5.3 Why trust is fragile"))
    f.append(P("Trust in environmental claims is fragile because the product is invisible. A consumer can inspect a piece of clothing or a delivery, but cannot inspect the counterfactual on which an offset depends. The claim is about a hypothetical world in which the project did not happen. That makes verification inherently technical, and technical verification is easy to portray and hard to check. The result is a market in which the consumer's only available signal is the retailer's assertion, often reinforced by a label that the retailer has some ability to design."))
    f.append(P("There is also a collective-action problem. A single retailer can earn a reputational benefit from a credible offset offer while the environmental benefit depends on the market-wide supply of high-integrity credits. If many retailers shift demand toward low-quality credits, the price of those credits falls and the marginal buyer gets the least defensible project. The demand-side evidence is consistent with this: Trencher et al. find that corporate demand for low-quality offsets persists and is concentrated among large buyers.[17] For mid-market retailers, the individual opportunity is real but limited. A credible strategy therefore includes procurement choices that support better supply, not just a better claim."))
    f.append(H2("5.4 What consumers actually do"))
    f.append(P("The behavioural literature suggests that consumers do not treat environmental attributes in a simple, consistent way. Many say they care, but actual purchase behaviour is constrained by price, habit, availability and time. The EC scoreboard's finding that 58% of respondents were willing to pay more for sustainable products in 2024, against a background of declining trust in claims, illustrates the gap between stated support and verifiable intent.[7] Rother et al. find that guilt can motivate offset purchases beyond cost savings,[18] while Biancolin et al. find that frequent online shoppers are more likely to pay and that information at the point of purchase matters.[2] The common thread is that the decision is contextual, not generic."))
    return f
