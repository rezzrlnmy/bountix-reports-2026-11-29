#!/usr/bin/env python3
"""Build the Bountix CLT report for order cmx4nltgv028skc2pjqdsuowd (reportlab 5.1.0)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                              PageBreak, Table, TableStyle, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4nk3on0240kc2p08xybt6k.pdf"
NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#1f6f78")
GREY = colors.HexColor("#e8ecee")
LGREY = colors.HexColor("#f5f7f8")


def styles():
    s = {}
    s["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=20, leading=24,
                               alignment=TA_CENTER, textColor=NAVY, spaceAfter=6)
    s["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=12, leading=15.5,
                                  alignment=TA_CENTER, textColor=colors.HexColor("#33475b"), spaceAfter=4)
    s["meta"] = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=11.5,
                              alignment=TA_CENTER, textColor=colors.HexColor("#4a5a68"))
    s["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=18,
                            textColor=NAVY, spaceBefore=14, spaceAfter=6)
    s["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.5, leading=14.5,
                            textColor=TEAL, spaceBefore=9, spaceAfter=3)
    s["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=12.6,
                              alignment=TA_JUSTIFY, spaceAfter=5)
    s["exec"] = ParagraphStyle("exec", fontName="Helvetica", fontSize=9.8, leading=13.2,
                              alignment=TA_JUSTIFY, spaceAfter=6)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=12, bulletIndent=3, spaceAfter=3)
    s["small"] = ParagraphStyle("small", fontName="Helvetica-Oblique", fontSize=7.8, leading=10,
                               textColor=colors.HexColor("#3d4b57"), spaceBefore=2, spaceAfter=6)
    s["th"] = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.4, leading=9.2,
                            textColor=colors.white)
    s["td"] = ParagraphStyle("td", fontName="Helvetica", fontSize=7.0, leading=9.0)
    s["tdb"] = ParagraphStyle("tdb", fontName="Helvetica-Bold", fontSize=7.0, leading=9.0)
    s["ref"] = ParagraphStyle("ref", fontName="Helvetica", fontSize=8.2, leading=11,
                             alignment=TA_JUSTIFY, spaceAfter=4, leftIndent=12, firstLineIndent=-12)
    return s


def _tbl(S, header, rows, widths):
    data = [[Paragraph(x, S["th"]) for x in header]]
    data += [[Paragraph(c, S["tdb"] if i == 0 else S["td"]) for i, c in enumerate(r)] for r in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aaab4")),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LGREY]),
    ]))
    return t


W = [3.6 * cm, 2.6 * cm, 3.5 * cm, 4.2 * cm, 2.9 * cm]


def t1(S):
    """Table 1: the six original cases."""
    return _tbl(S, ["Case and model", "Tenure", "Affordability metric", "Outcome", "Limitations"], [
        ["Burlington, Vermont, USA: Champlain Housing Trust (CHT), municipal-backed CLT since 1984",
         "Shared-equity; CLT owns land, household owns dwelling, 99-year lease",
         "Resale-restricted; 56.6% AMI at purchase, 53.4% at resale (Davis & Stokes, 2009)",
         "3,015 apartments, 706 shared-equity homes, 3,600+ households; 205 resales 1988-2008, 5.65% gain (2009; 2026 testimony)",
         "Subsidy and grant dependence; stewardship costs; scarce land"],
        ["Boston, USA: Dudley Neighbors Inc. (DNI), formed 1988 from the Dudley Street Neighborhood Initiative",
         "CLT owns 30+ of 64 acres; owner-occupied, limited-equity co-ops and rentals",
         "Restricted resale; 227 homes (97 owner-occupied, 77 co-op, 53 rental)",
         "Transformed 30+ blighted acres into 227 homes, two urban farms and 25,000 sq ft commercial space; used eminent domain with city cooperation",
         "Concentrated acquisition raises displacement and compensation questions; heavy governance demands"],
        ["Toronto, Canada: Parkdale Neighbourhood Land Trust (PNLT), founded 2014",
         "CLT holds land for community use; rental and shared-equity housing; charitable arm acquires",
         "Income-targeted rentals; below-market or mission-driven acquisition",
         "200+ households preserved; 86 community-owned properties, 241 affordable units, 226 in planning/construction (2025)",
         "No statutory recognition in Canada or Ontario; financing and tax treatment uncertain; capacity is binding"],
        ["Vancouver, Canada: Community Land Trust of British Columbia, a federation of co-operative housing societies",
         "CLT owns or holds land; co-operative societies and non-profits operate homes",
         "Below-market rent and co-operative ownership; city land leased at a nominal fee",
         "337-unit Sawmill Crescent (220 rental + 117 co-op) on city land assessed above $13 million; 154-unit Davie Village and 112-unit 1220 Seymour projects",
         "Dependence on public capital and operating grants; politically sensitive land disposal; limited independent evaluation"],
        ["London, UK: London CLT and Forest CLT, community-led housing providers",
         "CLT owns land and ground-leases homes; shared ownership and London Affordable Rent products",
         "Below-market shared ownership; London Affordable Rent tied to local income and rents",
         "34 homes built to date, target of 500 over ten years across seven boroughs; St Clements (23) and Citizens House (11) launched direct sales",
         "Small scale relative to need; reliance on grants and cross-subsidy; slower pre-development"],
        ["Portland, Oregon, USA: Proud Ground (formerly Portland Community Land Trust), founded 1999",
         "CLT owns land; households own the dwelling under an affordability covenant and resale formula",
         "Mortgage-qualified low- and moderate-income buyers; resale values restricted; recent projects below $300,000",
         "530 homes in the land trust, 150 in the pipeline; first and largest CLT in Oregon and the Pacific Northwest; $100,000 city seed grant",
         "Land assembly in high-price neighbourhoods; reliance on city seed and programme funding; limited rental production"],
    ], W)


def t2(S):
    """Table 2: six additional cases, 2019-2026 evidence."""
    return _tbl(S, ["Case and model", "Country and tenure", "Affordability mechanism",
                   "Reported scale and outcome", "Evidence status and limitation"], [
        ["Brussels, Belgium: Community Land Trust Brussels (CLTB), created December 2012",
         "Belgium; CLT owns land held by a foundation; households buy the dwelling only",
         "Resale formula captures appreciation; public subsidies and donated land; homes 25-50% below market",
         "115 inhabited homes in 7 inhabited projects and 77 in the pipeline; average 13-15 flats (maximum 32); 2,000 m2 of new housing per year under a 2023 regional management contract",
         "Organisational and municipal reporting; no published cost-per-unit audit; 40% below-market figure is an average claim"],
        ["Forest, Brussels, Belgium: CALICO CLT, 34 units",
         "Belgium; CLT acquires land and buildings for a caring, mixed-tenure project",
         "Land and buildings owned by the CLT; perpetual affordability by design",
         "34 units in three neighbouring clusters plus five common and service spaces for vulnerable groups",
         "Project-level design documentation; no post-occupancy evaluation located"],
        ["St Kilda, Australia: St Kilda Community Housing Ltd, established 1984",
         "Australia; proposed CLT with community housing provider operating existing stock",
         "CLT would own land and ground-lease dwellings; resale and rent restrictions to be negotiated",
         "Registered provider of 337 units; developing a CLT with Lord Mayor's Charitable Foundation support; Port Phillip strategy 2025-2035 commits to support CLTs",
         "Design and policy-stage, no operating CLT or unit counts; evidence is forward-looking"],
        ["Rio de Janeiro, Brazil: Favela Community Land Trust Project, from November 2018",
         "Brazil; community-led collective land tenure in informal settlements",
         "Collective land tenure with individual dwelling rights; regularisation and permanence",
         "Workshops in seven cities across five regions; pilot communities in Rio (Trapicheiros, Grupo Esperanca, Shangri-la, Vila Autodromo); a local group built housing for 70 families",
         "Advocacy and dissemination reporting; legislation not yet in force; scale is emerging, not established"],
        ["Voi, Kenya: Tanzania-Bondeni Community Land Trust, from the 1990s",
         "Kenya; community land trust under a settlement-upgrading programme",
         "Common-property land tenure with individual housing rights; anti-speculation resale rules",
         "First CLT in the Global South; implemented 1990-2004 in a secondary town; two legal bodies constituted",
         "Historical evaluation; legal and institutional continuity since 2004 is not documented in the sources used"],
        ["Cape Town, South Africa: collective land ownership initiative, from 2025",
         "South Africa; exploratory collective tenure for informal-settlement upgrading",
         "Collective ownership of land to upgrade without displacement; resale and tenure rules still to be settled",
         "Three-phase initiative began in 2025 with a Cape Town nonprofit, the CLT Center and Lincoln Institute support; first-phase report published June 2026",
         "Exploratory; no operating CLT, no completed units; results pending"],
    ], [3.7 * cm, 2.7 * cm, 3.4 * cm, 4.1 * cm, 3.0 * cm])


def t3(S):
    """Table 3: cost structure and per-unit evidence."""
    return _tbl(S, ["Case", "Land and tenure treatment", "Subsidy or capital reported",
                   "Price or rent evidence", "Derived per-unit figure", "Evidence note"], [
        ["Kensington Market CLT, Toronto", "CLT owns the building and 99-year municipal facility term",
         "$3.0 million city capital contribution (forgivable loan) for acquisition, renovation and operation",
         "12 affordable rental units at 54-56 Kensington Avenue",
         "About $250,000 per unit ($3.0m / 12), derived; excludes operating and financing costs",
         "Derived arithmetic from reported figures; not a full development cost"],
        ["Sawmill Crescent, Vancouver", "City owns land (assessed above $13m) and leases at a nominal fee; CLT owns the development",
         "About $36.8 million capital plus about $1.8 million annual operating funding; $5.6 million waived development fees",
         "337 homes: 220 rental, 117 co-operative; 26-storey tower and six-storey mid-rise",
         "About $109,200 capital per unit ($36.8m / 337), derived; excludes operating funding and waived fees",
         "Derived; excludes land value, which the city owns"],
        ["Proud Ground, Portland", "CLT owns land; household owns the dwelling under covenant and resale formula",
         "$100,000 city seed grant in 1999",
         "530 homes; recent projects below $300,000; 150 in pipeline",
         "No per-unit figure published for the portfolio; only the 1999 seed grant and price ceiling are reported",
         "Portfolio-level evidence only"],
        ["Champlain Housing Trust, Burlington", "99-year ground lease; CLT owns land",
         "No per-unit subsidy reported in the 2026 testimony",
         "56.6% AMI at purchase, 53.4% at resale; 3,015 apartments and 706 shared-equity homes",
         "Not derivable from public figures; resale-restricted price is the affordability measure",
         "Formula evidence is strong; subsidy data are absent"],
        ["CLTB, Brussels", "Foundation owns land; households buy the dwelling only",
         "Grants at about EUR 765 per built square metre; public and philanthropic support",
         "Homes 25-50% below market; about 40% below private-market average",
         "Not derivable; subsidy is quoted per square metre, not per unit",
         "Per-square-metre subsidy limits unit-level comparison"],
        ["London CLT, London", "CLT owns land and ground-leases dwellings",
         "Grant and partner funding; no per-unit figure published",
         "23 homes at St Clements, completed 2017; 34 homes built to date",
         "Not derivable from public figures",
         "Small stock limits statistical inference"],
    ], [2.9 * cm, 3.0 * cm, 3.2 * cm, 3.0 * cm, 3.2 * cm, 3.5 * cm])


def t4(S):
    """Table 4: model comparison."""
    return _tbl(S, ["Model", "Legal form and governance", "Affordability mechanism",
                   "Financing", "Scale evidence"], [
        ["Traditional municipal-backed CLT (Burlington; Brussels)",
         "Non-profit or foundation; tripartite board of residents, municipal and community members",
         "Land retained by the trust; resale formula and lease restrictions",
         "Public land, grants, debt and cross-subsidy; revolving resale funds",
         "706 shared-equity homes; 115 inhabited homes; 34-unit project"],
        ["Neighbourhood acquisition trust (Parkdale; Kensington Market, Toronto)",
         "Non-profit charity plus a CLT association; member and resident governance",
         "Acquisition of existing stock to remove it from the speculative market",
         "Philanthropic capital, municipal forgivable loans and Section 37 contributions",
         "86 community-owned properties, 241 affordable units, 226 in planning"],
        ["Co-operative federation (Vancouver)",
         "Federation of co-operative housing societies; CLT owns the development",
         "Below-market rent and co-operative share structure; nominal land lease",
         "Public capital fund, operating grants, waived fees and debt",
         "337 units, of which 117 co-operative"],
        ["Community-led new build (London CLT)",
         "Community benefit society or company limited by guarantee; member vote",
         "Ground lease plus shared ownership or affordable rent",
         "Grant, cross-subsidy and developer contributions",
         "34 homes built; 500-home ten-year target across seven boroughs"],
        ["Favela CLT (Rio de Janeiro)",
         "Community association or federation with public partners; emerging legal form",
         "Collective land tenure with individual dwelling rights",
         "Community savings, public agencies, universities and philanthropic partners",
         "Workshops in seven cities; local groups with housing for 70 families; no completed CLT stock"],
        ["Informal-settlement collective tenure (Voi; Cape Town)",
         "Community body under a programme or pilot agreement; statutory recognition incomplete",
         "Common-property or collective land with anti-speculation rules",
         "Programme funding, donor support and municipal land",
         "First Global South CLT (1990s pilot); 2025-2026 Cape Town exploratory phase"],
    ], [3.1 * cm, 3.3 * cm, 3.1 * cm, 3.4 * cm, 3.0 * cm])


def t5(S):
    """Table 5: success factors, barriers and mitigations."""
    return _tbl(S, ["Factor or barrier", "What the evidence shows", "Replicable design response", "Where it appears"], [
        ["1. Secure, below-market land", "Public land at a nominal long-term lease removes the largest cost and speculation risk",
         "Municipal land banking or surplus-land transfers with a 99-year lease and resale covenant",
         "Sawmill Crescent; CLTB; London CLT"],
        ["2. Diversified, patient capital", "Grant-dependent revenue is fragile; mixed public, philanthropic and debt finance sustains operations",
         "Dedicated operating subsidy, revolving loan funds and a reserve policy",
         "Champlain; Proud Ground; PNLT"],
        ["3. Community governance and resident capacity", "Tripartite or member boards align stewardship with the community and improve retention of trust",
         "Resident and community seats, training, and formalised community benefits",
         "Champlain; PNLT; CLTB"],
        ["1. Land assembly and fragmentation", "High-cost, fragmented sites raise acquisition cost and time; small CLTs lack procurement capacity",
         "Land banks, pre-development grants and clustered acquisitions",
         "Illinois Task Force; PNLT; London CLT"],
        ["2. Financing and subsidy mismatch", "Programme rules assume larger developers; small-unit, slow projects are penalised",
         "Size-tailored grants, simplified compliance and CLT-specific assessment treatment",
         "Illinois Task Force; Canada (no statutory recognition)"],
        ["3. Scale and stewardship capacity", "Most portfolios are small: 67% of surveyed CLTs hold fewer than 100 units",
         "Regional networks, shared services and federated operating models",
         "2022 census; CLT Network; Canadian cases"],
    ], [3.6 * cm, 4.6 * cm, 4.6 * cm, 3.9 * cm])


def t6(S):
    """Table 6: 2030 policy scenarios."""
    return _tbl(S, ["Scenario to 2030", "Policy levers", "Scale effect", "Risks and evidence status"], [
        ["A. Public land plus CLT pipeline",
         "Nominal long-term land leases, surplus-land duties, CLT right of first offer, dedicated funding line",
         "Largest scale potential; could convert a share of publicly owned land into permanent affordable stock",
         "Fiscal and legal capacity; depends on sustained political commitment"],
        ["B. Grant-led start-up plus national facilitation",
         "Start-up grants, technical assistance, national CLT network and standardised resale/assessment rules",
         "Modest but broad; increases the number of viable CLTs rather than units per CLT",
         "Grant dependency; weak operating outcomes without scale"],
        ["C. Market-led shared equity with regulation",
         "Tax and assessment reform, lender recognition, resale-formula standards",
         "Faster unit delivery but weaker community control and permanence",
         "Formula gaming; exclusion of the lowest-income households"],
        ["D. Fragmented pilotism",
         "Local pilots, philanthropy and case-by-case support",
         "Small stock, strong learning, limited system change",
         "Replication failure; data and evaluation gaps"],
    ], [3.6 * cm, 4.6 * cm, 4.2 * cm, 4.3 * cm])


def t7(S):
    """Table 7: evidence register."""
    rows = [
        ["Burlington, USA", "Champlain Housing Trust", "1984", "3,015 apartments; 706 shared-equity homes", "2026 testimony; 2009 evaluation"],
        ["Boston, USA", "Dudley Neighbors Inc.", "1988", "227 homes; 30+ of 64 acres", "Organisational and city records"],
        ["Portland, USA", "Proud Ground", "1999", "530 homes; 150 in pipeline", "City of Portland 2026"],
        ["Toronto, Canada", "Parkdale Neighbourhood Land Trust", "2014", "86 properties; 241 units; 226 in planning", "PNLT 2025; U of T 2022"],
        ["Toronto, Canada", "Kensington Market CLT", "2021", "12 units; $3.0m city contribution", "CMHC 2022; City of Toronto 2021"],
        ["Vancouver, Canada", "CLT of British Columbia", "1998", "337 units at Sawmill Crescent", "BC Gov News 2022; 2024"],
        ["London, UK", "London CLT / Forest CLT", "2007", "34 homes built; 500 target", "CLT Network; London CLT"],
        ["Brussels, Belgium", "Community Land Trust Brussels", "2012", "115 inhabited; 77 in pipeline", "Urban Initiative 2024; City of Brussels 2026"],
        ["Forest, Belgium", "CALICO CLT", "2018", "34 units", "Urban Initiative 2020"],
        ["St Kilda, Australia", "St Kilda Community Housing", "1984", "337 units; CLT in development", "2016 issues paper; 2025 strategy"],
        ["Rio de Janeiro, Brazil", "Favela CLT Project", "2018", "Seven cities; local groups with 70 families", "RioOnWatch 2025; CatComm"],
        ["Voi, Kenya", "Tanzania-Bondeni CLT", "1990s", "First Global South CLT; 1990-2004", "Bassett and Jacobs 1997; Simmoneau and Bassett 2020"],
        ["Cape Town, South Africa", "Collective land ownership initiative", "2025", "Three-phase pilot; first-phase report 2026", "CLT Center 2026"],
        ["Cross-national", "2022 census and 2024 survey", "2022-2024", "314 entities; about 43,931 units; 144 in typology analysis", "Wang et al. 2023; 2024 survey"],
    ]
    return _tbl(S, ["Country and city", "Organisation", "Year started", "Reported scale", "Primary source"], rows,
                [2.9 * cm, 3.6 * cm, 1.7 * cm, 4.6 * cm, 4.7 * cm])


TABLES = {"t1": t1, "t2": t2, "t3": t3, "t4": t4, "t5": t5, "t6": t6, "t7": t7}

TITLES = {
    "t1": "Table 1. Comparative assessment of the six original cases",
    "t2": "Table 2. Additional 2019-2026 cases: scale, mechanism and evidence status",
    "t3": "Table 3. Cost structure and per-unit affordability evidence",
    "t4": "Table 4. Comparison of CLT and CLT-like models",
    "t5": "Table 5. Three replicable success factors, three structural barriers and mitigations",
    "t6": "Table 6. Policy scenarios to 2030",
    "t7": "Table 7. Case-study evidence register",
}

NOTES = {
    "t1": "Note: Cases are selected for information value and are not a representative sample. AMI = area median income. Figures are as reported by the cited organisations and may reflect different reference periods; they are not directly comparable across cases. Where a figure is an organisational target rather than an observed outcome, the target is described as such.",
    "t2": "Note: The additional cases extend the evidence base beyond the seven cases in Table 1. Scale figures are those reported by the source at the date shown; the Cape Town and St Kilda cases are at design or exploratory stage and contain no operating CLT stock. Currency and reference periods differ across cases.",
    "t3": "Note: Per-unit figures marked as derived are arithmetic ratios of reported totals, not audited development costs. They exclude land where public land is contributed, exclude operating and financing costs, and are not comparable across cases with different tenure, subsidy and reference periods. Subsidy figures are as reported; none has been independently audited for this report.",
    "t4": "Note: The model comparison is analytic, not empirical. It groups cases by legal form and financing logic rather than by measured performance. Scale entries are reported stock, not annual delivery.",
    "t5": "Note: Success factors and barriers are drawn from the case evidence and from the Illinois Task Force report and the 2022 census. They are presented as design principles, not causal estimates; the evidence base is mostly descriptive and single-case.",
    "t6": "Note: Scenarios are analytical devices, not forecasts. Probabilities are deliberately not assigned because the evidence does not support them. Dates are to 2030 and refer to policy trajectories, not committed commitments.",
    "t7": "Note: The register is a map of evidence, not a dataset. Units and dates are as reported by the source; the 2022 census and 2024 survey figures are cross-national and are not additive to the case counts.",
}


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#4a5a68"))
    canvas.drawString(2 * cm, 1.35 * cm, "The Rise of Community Land Trusts as an Affordable Housing Tool | Bountix order cmx4nltgv028skc2pjqdsuowd")
    canvas.drawRightString(A4[0] - 2 * cm, 1.35 * cm, "Page %d" % doc.page)
    canvas.restoreState()


def build(exec_summary, sections, references, background):
    S = styles()
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                         topMargin=1.9 * cm, bottomMargin=2.1 * cm,
                         title="The Rise of Community Land Trusts as an Affordable Housing Tool in Major Urban Markets Worldwide",
                         author="Bountix research report", subject="CLT research report")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

    story = [Spacer(1, 1.0 * cm)]
    story.append(Paragraph("The Rise of Community Land Trusts as an Affordable Housing Tool in Major Urban Markets Worldwide", S["title"]))
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("Governance, financing, outcomes, comparability and scalability in 13 cases across eight countries", S["subtitle"]))
    story.append(Spacer(1, 0.15 * cm))
    story.append(Paragraph("Bountix order cmx4nltgv028skc2pjqdsuowd | bounty cmx4nk3on0240kc2p08xybt6k | Research report | December 2026", S["meta"]))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Table([[""]], colWidths=[doc.width], rowHeights=[2],
                      style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
    story.append(Spacer(1, 0.4 * cm))
    story.append(Paragraph("Executive summary", S["h1"]))
    for p in exec_summary:
        story.append(Paragraph(p, S["exec"]))
    story.append(PageBreak())

    for heading, paras in sections:
        story.append(Paragraph(heading, S["h1"]))
        for kind, text in paras:
            if kind == "p":
                story.append(Paragraph(text, S["body"]))
            elif kind == "b":
                story.append(Paragraph(text, S["bullet"], bulletText="\u2022"))
            elif kind == "table":
                key = text
                story.append(Paragraph(TITLES[key], S["h2"]))
                story.append(TABLES[key](S))
                story.append(Spacer(1, 0.15 * cm))
                story.append(Paragraph(NOTES[key], S["small"]))
                story.append(Spacer(1, 0.2 * cm))
            elif kind == "caption":
                story.append(Paragraph(text, S["small"]))

    story.append(PageBreak())
    story.append(Paragraph("References", S["h1"]))
    story.append(Paragraph("Sources published between 2019 and 2026 are listed first, with publisher, year and a working link. Background and primary case documentation published before 2019, or undated, follows and is labelled as such; it is not counted toward the 2019-2026 source minimum.", S["small"]))
    story.append(Spacer(1, 0.15 * cm))
    for ref in references:
        story.append(Paragraph(ref, S["ref"]))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("Background and primary case documentation (pre-2019 or undated)", S["h2"]))
    for ref in background:
        story.append(Paragraph(ref, S["ref"]))

    doc.build(story)
    return doc


if __name__ == "__main__":
    import content_clt2 as c2
    build(c2.EXEC_SUMMARY, c2.SECTIONS, c2.REFERENCES, c2.BACKGROUND)
    print("built", OUT)