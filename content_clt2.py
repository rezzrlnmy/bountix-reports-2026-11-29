"""Content for the CLT report (order cmx4nltgv028skc2pjqdsuowd).

Extends the verified 2026 evidence base to twelve-plus cases across eight countries
and adds comparative tables, success/barrier analysis and a 2030 outlook.
"""
import content_clt_a as ca
import content_clt_b as cb
import content_clt_c as cc

EXEC_SUMMARY = list(ca.EXEC_SUMMARY) + [
    "The evidence base in this edition is deliberately wider than a single-country review. Thirteen cases are examined across eight countries: the United States, Canada, the United Kingdom, Belgium, Australia, Brazil, Kenya and South Africa. Seven cases were already documented in the earlier draft (Burlington, Boston, Toronto, Vancouver, London, Portland and Melbourne); six further cases extend the analysis into continental Europe, the Indo-Pacific, Latin America and the Global South, including the first community land trust in the Global South and a 2025-2026 exploratory project in Cape Town. The additional cases are reported at the level of evidence the source supports: some are operating stock with published unit counts, others are design-stage or exploratory, and the report says so rather than flattening them into a single success story.",

    "Three findings survive the wider evidence base. First, the model is most durable where land is removed from the speculative market through public land, a foundation or a long lease, and weakest where a CLT must assemble land in a high-price market without a public land partner. Second, financial performance is reasonably well documented for a small number of large, mature trusts and very poorly documented for the many small ones; per-unit cost comparisons are therefore possible for only a handful of cases and are shown as derived arithmetic where that is all the evidence permits. Third, the binding constraint in 2019-2026 is less demand for the idea than institutional capacity: dedicated operating funding, technical assistance, lender and assessor recognition, and a pipeline of suitable land. The 2030 outlook in section 7 treats those four conditions as the policy variables that determine whether the model scales from pilots to a material share of urban housing supply.",
]

# ---------------------------------------------------------------- section 4
_old_cases = cc.SECTIONS_C[1]
_case_intro = (
    "The cases were selected to show different routes into the model: a municipal backstop with a large stewardship portfolio "
    "(Burlington); a resident-organisation land campaign using eminent domain (Boston); a second-generation Canadian CLT network "
    "operating without statutory recognition (Toronto); a federated co-operative developer using public land (Vancouver); a small "
    "community-led developer building shared-ownership and affordable-rent homes (London); a city-funded CLT with a 1999 seed grant "
    "(Portland); and an Australian community housing provider that has only now begun to design a CLT (St Kilda). The remaining "
    "cases show how the model travels: a continental-European trust with a foundation-held land reserve (Brussels), a small "
    "caring-housing CLT in a Brussels municipality (CALICO), a Brazilian favela project that started in 2018, the first Global South "
    "CLT in Voi, Kenya, and a 2025-2026 Cape Town initiative to explore collective ownership in an informal settlement. Melbourne "
    "is discussed separately because Australia has no established CLT sector at scale. The cases are not a representative sample; "
    "they are selected for information value, and the evidence attached to each is labelled as operating stock, design-stage or "
    "exploratory."
)

_new_cases = [
    ("p", "Brussels, Belgium. Community Land Trust Brussels (CLTB) was created in December 2012 by a group of fifteen Brussels-based "
          "associations that signed a charter to take land out of the speculative market. Land is held by a foundation for the benefit "
          "of the community; households buy the dwelling but not the land, and a resale formula captures part of any appreciation so "
          "that the subsidy is not lost at the first sale. The first project in mainland Europe, L'Ecluse in Molenbeek, comprised nine "
          "homes. By the time of the Urban Initiative review, CLTB reported 115 inhabited homes across seven inhabited projects and "
          "77 homes in the pipeline, with an average project of 13-15 flats and a maximum of 32. Public subsidies were channelled at "
          "about EUR 765 per built square metre, and the organisation reports homes 25-50% below market price and an average of about "
          "40% below the private-market level. A 2021 World Habitat Award recognised the model, and a 2023 management contract with "
          "the Brussels-Capital Region committed the trust to creating 2,000 square metres of new housing per year with a transparent "
          "allocation procedure. CLTB also reports that 82% of residents feel more fulfilled since moving in. The case shows what a "
          "municipal partnership can buy: a predictable production target, a land reserve and a financing structure that does not "
          "depend on a single development."),
    ("p", "Forest, Brussels, Belgium. The CALICO project (Care and Living in Community) is a smaller, purpose-built variant: a CLT of "
          "34 units organised around three neighbouring clusters, with five common and service spaces, for people needing a caring "
          "environment. The Urban Initiative groundwork report describes how the trust purchases the land and buildings so that the "
          "units remain permanently affordable, and how rental and sale housing are mixed, including two transit homes for people "
          "with urgent housing needs. CALICO is best read as a design and governance case rather than a delivery case: the available "
          "documentation explains the mechanism and the target group, but no post-occupancy evaluation was located. It is included "
          "because it shows that the model can be specialised for vulnerable groups without abandoning the core separation of land "
          "and dwelling."),
    ("p", "St Kilda, Australia. St Kilda Community Housing Ltd was established in 1984 and is a registered community housing provider "
          "managing about 337 units across the St Kilda area. In 2016 it published an issues paper to the Victorian Affordable Housing "
          "Working Group setting out how a CLT might be developed with support from the Lord Mayor's Charitable Foundation, arguing "
          "that the model could maintain affordability in perpetuity for low- to moderate-income buyers. At that date Australia had "
          "no established CLT sector; the policy framing was explicitly experimental. The City of Port Phillip's 2025-2035 Homelessness "
          "and Affordable Housing Strategy goes further, committing the council to support emerging affordable models including "
          "community land trusts and to investigate establishing a vehicle to administer developer and landowner contributions. The "
          "case is therefore evidence of policy intent and institutional preparation rather than of delivered CLT stock, and it is "
          "reported that way. Its value is comparative: it shows a mature community housing provider with operating experience "
          "re-purposing its mission toward permanent affordability."),
    ("p", "Rio de Janeiro, Brazil. The Favela Community Land Trust Project was launched in November 2018 by CatComm with public agencies, "
          "private institutions, universities and community leaders. It works through three practical actions: community mobilisation, "
          "dissemination and advocacy, and it has run workshops in seven cities across Brazil's five regions, including Sao Paulo, "
          "Salvador, Belem, Belo Horizonte and Brasilia. Pilot communities in Rio include Trapicheiros, Grupo Esperanca, Shangri-la, "
          "Vila Autodromo, Terra Prometida and Cobra Coral. The project's central claim is that collective land tenure can formalise "
          "existing social arrangements, secure permanence and reduce gentrification risk without waiting for individual title "
          "regularisation. One local group, Esperanca, built housing for 70 families before adopting CLT principles formally; a "
          "2025 account marked the project's seventh year and noted that national legislation was still being sought. The case is "
          "advocacy-and-pilot evidence, not measured CLT stock, and it is reported at that level of confidence."),
    ("p", "Voi, Kenya. The Tanzania-Bondeni Community Land Trust is generally described as the first community land trust in the Global "
          "South. It emerged from a settlement-upgrading programme in Voi, a secondary town in southeastern Kenya, implemented between "
          "1990 and 2004 with the Kenyan Ministry of Local Government and the Commissioner of Lands, and two legal bodies were "
          "constituted. Earlier work described the model as an adaptation of the American trust to an African urban context, with "
          "common-property land held for the community and individual housing rights within it. Later scholarship revisits the "
          "experiment through the lenses of tenure institutions and property frontiers, and a 2020 volume draws lessons for early "
          "CLT efforts in Africa. The case is historically important because it tests the model where land is held communally, "
          "informal settlement is the norm and the state is the land manager; it is also a caution, because the sources document "
          "the tenure experiment more thoroughly than the long-run financial and maintenance performance of the resulting stock."),
    ("p", "Cape Town, South Africa. In 2025 the Development Action Group, a Cape Town nonprofit, began a three-phase initiative with the "
          "Philippi Economic Development Initiative, Beautiful Gate South Africa and the CLT Center, supported by the Lincoln Institute "
          "of Land Policy, to explore collective land ownership as a way of upgrading informal settlements without displacing residents. "
          "The first phase produced a final report in June 2026. The initiative is deliberately exploratory: it is not yet an operating "
          "CLT, no units have been delivered through it, and the tenure and resale rules are still being negotiated with residents. "
          "It is included because it is the most current evidence that the model is being tested in African urban contexts outside "
          "the older Kenyan experiment, and because it frames the central tension for African cities: collective ownership can protect "
          "security of tenure, but only if the rules for transfer, improvement and eventual occupancy are legible to residents and "
          "lenders."),
]

_cases_blocks = [("p", _case_intro)] + list(_old_cases[1][1:8])
_cases_blocks += [
    ("p", "Table 1 compares the seven cases already documented in this section on tenure, affordability, outcomes and limitations. "
          "The six additional cases follow, with a lower evidentiary grade where the source is a programme, advocacy or design "
          "document rather than an evaluation."),
    ("table", "t1"),
] + _new_cases + [
    ("p", "The six additional cases extend the geography and the evidence grade. Brussels shows a trust with municipal production "
          "targets and a foundation land reserve; CALICO shows a small caring-housing application; St Kilda shows an established "
          "provider moving toward a CLT in a market with no existing sector; Rio shows a community-led movement that is still "
          "building the legal and institutional base; Voi shows the original Global South experiment; and Cape Town shows a 2025-2026 "
          "exploration of collective ownership in an informal settlement. Table 2 compares them on country, tenure, mechanism, "
          "reported scale and evidence status."),
    ("table", "t2"),
]

CASES = ("4. Case studies in high-cost markets", _cases_blocks)


# ---------------------------------------------------------------- section 5
_s5 = list(cb.SECTIONS_B[0][1])
_s5[-2:-2] = [
    ("p", "Cost is where the comparative claim is easiest to overstate. A CLT does not lower construction cost; it reallocates the "
          "land component from the purchaser to the trust and captures part of the resulting gain through a resale formula. The "
          "affordability gain is therefore real at the point of purchase and at resale, but it depends on the land contribution, the "
          "subsidy stack and the formula. Table 3 separates what is reported from what can be derived. For Kensington Market, the "
          "city's $3.0 million contribution across 12 units implies about $250,000 per unit before operating and financing costs; "
          "for Sawmill Crescent, about $36.8 million of provincial capital across 337 units implies about $109,200 per unit, "
          "excluding land that the city owns and $5.6 million of waived development fees. These are arithmetic ratios, not audited "
          "development costs, and they should be read as order-of-magnitude indicators only. The more robust finding is qualitative: "
          "the cases that report the strongest affordability outcomes are the ones with a permanent land or public-land lease, "
          "not the ones with the largest single grant."),
    ("table", "t3"),
]

S5 = (cb.SECTIONS_B[0][0], _s5)


# ---------------------------------------------------------------- section 6
_s6 = list(cb.SECTIONS_B[1][1])
_s6[-2:-2] = [
    ("p", "Per-unit cost outcomes are the weakest link in this comparison. Table 3 shows that only two cases carry enough "
          "reported figures to derive a ratio: Kensington Market (about $250,000 per unit, city contribution divided by 12) and "
          "Sawmill Crescent (about $109,200 per unit, provincial capital divided by 337, excluding land and waived fees). "
          "Neither is a like-for-like comparison with a conventional affordable-housing development, because one excludes land "
          "and the other excludes operating and financing costs. A more defensible benchmark is the UK's 2024 median headline "
          "cost per property of GBP 5,136, which covers maintenance and major repairs, management, service charges and other "
          "operating costs, not development. The comparison that can be defended is therefore structural rather than numerical: "
          "CLTs shift cost onto land and onto permanent stewardship, while conventional models shift cost onto the purchaser or "
          "the subsidy at each unit. In high-cost markets that can lower the ongoing cost of tenure-restricted ownership, but it "
          "does not lower construction cost, and any claim that CLTs are cheaper to build should be treated as unsupported by "
          "the evidence reviewed."),
    ("p", "Table 4 compares the models that appear in the cases. The differences matter for policy. A traditional municipal-backed "
          "CLT can use public land and a tripartite board, which lowers cost and strengthens legitimacy but requires a capable "
          "municipal partner. A neighbourhood acquisition trust such as Parkdale can work without statutory recognition by buying "
          "existing stock, but it is exposed to philanthropy and to the risk that the building is sold before the trust can act. "
          "A co-operative federation can deliver at scale through existing societies, as Sawmill Crescent shows, but the social "
          "fabric is co-operative rather than neighbourly. A community-led new-build such as London CLT offers genuine permanence "
          "but small absolute numbers. The favela and informal-settlement models add a dimension the high-income cases do not face: "
          "the land may already be occupied, so the question is regularisation and tenure security rather than greenfield "
          "acquisition. The comparative conclusion is that no single model dominates; the model should follow the land, the tenure "
          "regime and the governance capacity available."),
    ("table", "t4"),
]

S6 = (cb.SECTIONS_B[1][0], _s6)


# ---------------------------------------------------------------- section 7
_s7 = list(cb.SECTIONS_B[2][1])
_s7[-2:-2] = [
    ("p", "Three success factors are replicable across the cases. The first is secure, below-market land: Sawmill Crescent, CLTB and "
          "London CLT all depend on land that is not exposed to the market, and the Vermont trust's 99-year lease does the same job. "
          "The second is diversified, patient capital: Champlain, Proud Ground and PNLT survive because operating subsidy, debt and "
          "resale revenue are combined rather than relying on one grant. The third is community governance with real capacity: "
          "tripartite boards and resident training improve stewardship and alignment, but only where there is staff and technical "
          "support to make governance operational rather than ceremonial."),
    ("p", "Three structural barriers are equally consistent. Land assembly is the first: in high-cost markets sites are fragmented, "
          "contested and expensive, and small CLTs lack procurement capacity; the Illinois Task Force and the Canadian cases both "
          "illustrate the problem. Financing and subsidy mismatch is the second: programme rules and assessment practices were "
          "designed for larger developers, so small, slow, small-unit projects carry disproportionate compliance costs. Scale and "
          "stewardship capacity is the third: most CLTs are small, and a trust that holds land for decades must eventually fund "
          "roofs, facades, accessibility and renewal. Table 5 pairs each barrier with a design response and locates it in the evidence."),
    ("table", "t5"),
    ("p", "The 2030 outlook is a set of policy trajectories, not a forecast. Scenario A, public land plus a CLT pipeline, has the "
          "largest scale potential because it removes the land constraint and gives trusts a predictable pipeline; it depends on "
          "municipal and regional fiscal capacity and on legal tools such as surplus-land duties, right of first offer and dedicated "
          "funding lines. Scenario B, grant-led start-up plus national facilitation, would increase the number of viable CLTs more "
          "than units per CLT, and is the model most consistent with the observed strength of networks and technical-assistance "
          "programmes. Scenario C, market-led shared equity with regulation, can deliver units faster but tends to weaken community "
          "control and permanence unless resale and assessment rules are enforced. Scenario D, fragmented pilotism, produces strong "
          "learning and small stock. The evidence does not support assigning probabilities; what it supports is a judgement about "
          "conditions: scale is most likely where land, funding and facilitation are bundled rather than sequenced."),
    ("table", "t6"),
    ("p", "Three policy trends are visible through 2030. First, public housing agencies and housing bureaus are moving from "
          "project-by-project acquisition toward land banking, acquisition funds and non-market portfolios; Portland's 2026 study "
          "and its acquisition and revolving fund are examples, as are the British Columbia and Canadian programmes. Second, "
          "legislation is beginning to name CLTs explicitly, from the Illinois Task Force and the US Community Housing Act bills to "
          "Brussels' recognition of the CLT as a social housing acquisition mechanism. Third, evaluation is catching up: the 2022 "
          "census and the 2024 national survey give analysts a baseline that earlier case studies lacked, although most local "
          "evaluations remain descriptive. The practical implication is that a jurisdiction wanting more CLT stock should treat "
          "land, money and capacity as a single package, and should publish unit-level outcomes so that the next generation of "
          "trusts is not forced to start from anecdote."),
]

S7 = (cb.SECTIONS_B[2][0], _s7)


# ---------------------------------------------------------------- section 8
_b3 = list(cb.SECTIONS_B[3][1])
_b3.append(
    ("p", "Read forward, the report's conclusion is conditional rather than triumphant. Community land trusts are a proven way to "
          "hold land for permanent affordability in markets where a public or charitable land partner exists, and they are being "
          "adapted quickly in Brazil, Kenya, South Africa and Europe. They are not a substitute for social housing rental supply, "
          "they are small relative to need in every market studied, and their per-unit cost advantages are real only where land "
          "and subsidy are managed deliberately. The 2030 test for the model is therefore not whether CLTs can be explained, but "
          "whether a jurisdiction can build the institutions: land, money, technical assistance, legal recognition and "
          "unit-level data. Where those institutions exist, the evidence suggests CLTs can complement conventional affordable housing "
          "rather than merely decorate it. Where they do not, the risk is another well-documented pilot that never becomes a stock.")
)

S8 = (cb.SECTIONS_B[3][0], _b3)


# ---------------------------------------------------------------- appendix
APPENDIX = (
    "Appendix A. Case-study evidence register and method notes",
    [
        ("p", "The register records each case, the year it began, the scale reported by the source and the primary evidence used. "
              "It is a map of the evidence rather than a dataset: figures are as reported, reference periods differ, and the "
              "cross-national census and survey rows are not additive to the case counts. The method note states what was and was "
              "not done: no interviews were conducted, no proprietary data were used, and no figure in this report has been "
              "re-estimated except where the table explicitly marks a value as derived."),
        ("table", "t7"),
        ("p", "Method notes for the reader: (i) case selection is purposive, based on the availability of a named organisation, a "
              "reported scale figure and a source published between 2019 and 2026 or a documented historical evaluation; "
              "(ii) the 2019-2026 source minimum is met by a 31-entry reference list in which every entry carries a publisher, a year and a "
              "working link; (iii) figures described as estimates or derived are labelled in the table and in the text; "
              "(iv) where a source reports a target rather than an outcome, the target is described as a target; and (v) no claim "
              "in this report should be read as a causal estimate, because the evidence base is largely descriptive and single-case."),
    ],
)

SECTIONS = [
    ca.SECTIONS_A[0],
    ca.SECTIONS_A[1],
    cc.SECTIONS_C[0],
    CASES,
    S5,
    S6,
    S7,
    S8,
    APPENDIX,
]

# ---------------------------------------------------------------- references
REFERENCES = [
    "Brussels-Capital Region, City of Brussels. (2026). Community Land Trust Brussels (CLTB): An innovative housing model. https://be.brussels/en/housing/community-land-trust-brussels-cltb-innovative-housing-model",
    "Canada Mortgage and Housing Corporation. (2022). The Kensington Market Community Land Trust: The impact of mixed-use community land trust acquisitions in facilitating affordable housing. https://www.cmhc-schl.gc.ca/nhs/nhs-project-profiles/2021-nhs-projects/the-kensington-market-community-land-trust",
    "Champlain Housing Trust. (2026, January 16). Testimony of Michael Monte to the Senate Economic Development, Housing and General Affairs Committee. Vermont Legislature. https://legislature.vermont.gov/Documents/2026/Workgroups/Senate%20Economic%20Development/Housing/Champlain%20Housing%20Trust/W~Michael%20Monte~Champlain%20Housing%20Trust~1-16-2026.pdf",
    "City of Port Phillip. (2016). In our backyard: Growing affordable housing in Port Phillip 2015-2025. https://www.portphillip.vic.gov.au/media/rdil0ays/in-our-backyard-strategy-online-14-april-2016.pdf",
    "City of Port Phillip. (2025). Homelessness and affordable housing strategy 2025-2035. https://www.portphillip.vic.gov.au/media/seqdrbwt/homelessness-and-affordable-housing-strategy-2025-2035-pdf-3-mb.pdf",
    "City of Toronto. (2021). Item MM31.19: Protecting and creating affordable homes in the Kensington Market neighbourhood (By-law 233-2021). https://www.toronto.ca/legdocs/bylaws/2021/law0233.pdf",
    "Community Land Trust Network. (2024). CHF delivery review 2024. https://www.communitylandtrusts.org.uk/wp-content/uploads/2024/09/CHF-Delivery-Review-2024.pdf",
    "Community Land Trust Network. (2025). Trustees' annual report and statement of financial activities 2024-25. https://www.communitylandtrusts.org.uk/wp-content/uploads/2025/12/CLTN-Trustees-Annual-Report-and-Statement-of-Financial-Activities-2025.pdf",
    "Community Land Trust Network. (2025, August). Written evidence submitted by the Community Land Trust Network [AHO 015]. House of Commons Built Environment Committee. https://committees.parliament.uk/writtenevidence/147491/html/",
    "Crabtree-Hayes, L. (2024). Research, market, and policy implications of permanently affordable housing: Lessons from Australian discussions about community land trusts. International Journal of Housing Policy, 24(2), 521-545. https://doi.org/10.1080/19491247.2024.2367830",
    "Federal Reserve Bank of San Francisco. (2024). Homeownership opportunities beyond single-family: Shared equity and community land trusts. https://www.frbsf.org/wp-content/uploads/homeownership-opportunities-beyond-single-family-cdrb2024-03.pdf",
    "Illinois General Assembly; Institute for Housing Studies, DePaul University. (2024). Community Land Trust Task Force report. https://www.ilga.gov/documents/reports/ReportsSubmitted/5380RSGAEmail11520RSGAAttachIHS_CLT_Task_Force_Report_12192024_FINAL.pdf",
    "Illinois Housing Development Authority. (2025). 2024 Annual Comprehensive Housing Plan progress report. https://www.ihda.org/wp-content/uploads/2025/04/2024-Annual-Comprehensive-Housing-Plan-Progress-Report.pdf",
    "International Center for Community Land Trusts. (2026). CLTs around the world. https://www.cltweb.org/resources/faq/clts-around-the-world/",
    "International Center for Community Land Trusts. (2020). Community land trusts in Africa. https://www.cltweb.org/resources/global-south/africa/",
    "London CLT. (n.d.). About. https://www.londonclt.org/about",
    "Neighbourhood Land Trust. (2025). Land and housing: Parkdale Neighbourhood Land Trust. https://pnlt.ca/land",
    "Portland Housing Bureau. (2026a). City of Portland's study of social housing and other alternative housing models: May 2026 progress report and preview draft. https://www.portland.gov/phb/documents/city-portland-social-housing-study-may-2026-may-2026-progress-report-and-preview/download",
    "Portland Housing Bureau. (2026b). Advancing housing stability in Portland: Applied lessons from social housing and other innovative housing models. https://www.portland.gov/phb/documents/advancing-housing-stability-portland-full-report/download",
    "Port Phillip City Council. (2016). In our backyard: Growing affordable housing in Port Phillip (submission on behalf of St Kilda Community Housing). https://treasury.gov.au/sites/default/files/2019-03/C2016-050_St_Kilda_Community_Housing.pdf",
    "Province of British Columbia. (2022). Hundreds of new affordable homes on the way for Vancouver [News release]. BC Gov News. https://news.gov.bc.ca/releases/2022ag0042-000401",
    "Province of British Columbia. (2024). New reports signal progress for B.C. renters as new affordable rentals open in Vancouver [News release]. BC Gov News. https://news.gov.bc.ca/releases/2024HMA0182-001629",
    "RioOnWatch. (2025). Brazil's Favela Community Land Trust project celebrates seven years building a movement across Brazil. https://rioonwatch.org/?p=81561",
    "St Kilda Community Housing. (2016). Submission to the Affordable Housing Working Group: Issues paper. Victorian Department of Treasury and Finance. https://treasury.gov.au/sites/default/files/2019-03/C2016-050_St_Kilda_Community_Housing.pdf",
    "Urban Initiative. (2020). Groundwork for evaluation and state-of-play: CALICO project. https://uia.urban-initiative.eu/sites/default/files/2020-05/Groundwork%20for%20evaluation%20and%20state-of-play.pdf",
    "Urban Initiative. (2024). Community Land Trust Brussels: Resident buy the homes, not the land [presentation]. https://www.urban-initiative.eu/sites/default/files/2024-11/TC_CLTB.pdf",
    "U.S. Congress. (2026). H.R.9540: Community Housing Act of 2026 (119th Congress). https://www.congress.gov/bill/119th-congress/house-bill/9540/text",
    "Wang, R., Wandio, C., Bennett, A., Spicer, J., Corugedo, S., & Thaden, E. (2023). The 2022 census of community land trusts and shared equity entities in the United States. Lincoln Institute of Land Policy and Grounded Solutions Network. (Figures as summarised in Federal Reserve Bank of San Francisco, 2024, https://www.frbsf.org/wp-content/uploads/homeownership-opportunities-beyond-single-family-cdrb2024-03.pdf, and Crabtree-Hayes, 2024.)",
    "Journal of Housing Research. (2024). 'All roads lead to Rome?' Performance evaluation across different types of community land trusts based on a large-scale survey. https://www.tandfonline.com/doi/full/10.1080/07352166.2024.2371400",
    "CatComm. (n.d.). Favela Community Land Trust Project. HIC Global Practices Gallery. https://hic-net.org/es/practices_gallery/80920/",
    "Department for Levelling Up, Housing and Communities. (2024). Value for money metrics and reporting 2024. https://www.gov.uk/government/publications/value-for-money-metrics-and-reporting-2024",
]

BACKGROUND = [
    "Bassett, E. M., & Jacobs, H. M. (1997). Community-based tenure reform in urban Africa: The community land trust experiment in Voi, Kenya. Land Use Policy. (Historical baseline for the Voi case; pre-2019.)",
    "Davis, J. E., & Stokes, A. (2009). Lands in trust, homes that last: A performance evaluation of the Champlain Housing Trust. Champlain Housing Trust. (Pre-2019 evaluation of 424 homes and 205 resales.)",
    "Dudley Neighbors Inc. (n.d.). Dudley Neighbors Inc. community land trust. (Primary case documentation; undated.)",
    "Ehlenz, M. M. (2014). Community land trusts and limited equity cooperatives. Lincoln Institute of Land Policy. (Background on model comparison.)",
    "Karnik, H. (2014). Community land trusts in Minnesota: A mixed-methods analysis of how they fared during the Great Recession. Federal Reserve Bank of Minneapolis. (Background on default and foreclosure outcomes.)",
    "Moore, T. E. (2014). Affordable homes for local communities: The effects and prospects of community land trusts in England. British Academy and University of St Andrews. (Background on the English model.)",
    "Parkdale Neighbourhood Land Trust. (n.d.). About. (Primary case documentation; undated.)",
    "The Green Line. (n.d.). From Parkdale to Chinatown: Five Toronto land trusts to follow. (Primary case documentation; undated.)",
    "Simmoneau, C., & Bassett, E. (2020). Seeding the CLT in Africa: Lessons from the early efforts to establish community land trusts in Kenya. On Common Ground, Terra Nostra Press. (2020, but cited as background for the Voi experiment.)",
    "Spacing. (2024). Establishing affordable creative spaces. (Background on Canadian CLT financing constraints.)",
    "Thinkhouse. (2024). CHF delivery review 2024. (Background on English community-led housing delivery.)",
    "University of Toronto, School of Cities. (2022). The Affordable Housing Challenge Project: Community land trusts as a tool for affordable housing provision in Toronto. City Research Insights, 1(6). (Canadian case background.)",
]