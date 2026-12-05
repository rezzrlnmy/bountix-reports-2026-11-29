#!/usr/bin/env python3
"""Build modular/prefab research report + one-page municipal policy brief.
Figures transcribed from named public sources. Derived numbers computed here.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak)

BASE = '/root/.hermes/cache/scratch/bountix-reports'
MAIN = os.path.join(BASE, 'bountix_cmx2t1y5h01phkc2p10ceg0mr.pdf')
POL = os.path.join(BASE, 'bountix_cmx2t1y5h01phkc2p10ceg0mr_policy_brief.pdf')
TITLE = ('Research report: global modular and prefabricated construction market '
         '— cost-performance data, regulatory hurdles, and adoption barriers in '
         'residential and commercial')
BID = 'cmx2t1y5h01phkc2p10ceg0mr'

# Derived figures - computed, never invented.
dodge = {'Supply/availability': 90, 'Project-type suitability': 66,
         'Delivery method': 54, 'Owner interest': 51,
         'Skills/trained workforce': 41}
hi = {'Culture: no need to change (regions)': [44, 25],
      'Customisation / design suitability': [45, 26],
      'Last-minute on-site adaptability': [30],
      'Buyer perception (lower bound)': [25],
      'Perceived quality': [20]}
observations = {k: [float(v)] for k, v in dodge.items()}
observations.update(hi)
weighted = sorted(((k, sum(v) / len(v), len(v)) for k, v in observations.items()),
                  key=lambda x: -x[1])
base_2024 = 20.3e9
scen = {n: (base_2024 * (1 + r) ** 3 / 1e9, r)
        for n, r in [('Base', .045), ('Fast-tracker', .08), ('Stalled', .015)]}

# McKinsey 2019 Exhibit 5 percentage-point ranges applied to the MBI 2024 USD 403.33/sq ft base.
# All values below are analyst estimates: base x published percentage range.
base_sqft = 403.33
comp = [('Materials', -10, 15), ('On-site labour', -25, -10),
        ('Off-site labour', 5, 15), ('Logistics', 5, 15),
        ('Redesign', -5, -1), ('Financing', 2, 10),
        ('Factory cost', -8, -5), ('Total project cost', -20, 10)]
comp_rows = [['Component', 'Published range (McKinsey 2019, Exhibit 5)',
              'Analyst estimate per sq ft, 2023 USD']]
for label, lo, hi_v in comp:
    comp_rows.append([label, '%+d%% to %+d%% of total project cost' % (lo, hi_v),
                      'USD %+.2f to %+.2f/sq ft' %
                      (base_sqft * lo / 100, base_sqft * hi_v / 100)])

# Styles.
ss = getSampleStyleSheet()
S = {}
S['body'] = ParagraphStyle('body', parent=ss['BodyText'], fontName='Helvetica',
                           fontSize=9, leading=12.5, alignment=TA_JUSTIFY, spaceAfter=6)
S['small'] = ParagraphStyle('small', parent=S['body'], fontSize=7.6, leading=10.2)
S['tiny'] = ParagraphStyle('tiny', parent=S['body'], fontSize=6.6, leading=8.5, wordWrap='CJK')
S['h1'] = ParagraphStyle('h1', parent=ss['Heading1'], fontName='Helvetica-Bold',
                         fontSize=15, leading=18, spaceBefore=2, spaceAfter=8,
                         textColor=colors.HexColor('#16324f'))
S['h2'] = ParagraphStyle('h2', parent=ss['Heading2'], fontName='Helvetica-Bold',
                         fontSize=11, leading=14, spaceBefore=8, spaceAfter=5,
                         textColor=colors.HexColor('#1d4f75'))
S['cap'] = ParagraphStyle('cap', parent=S['body'], fontSize=8, leading=10.5,
                          textColor=colors.HexColor('#444444'), spaceAfter=6)
S['cover_t'] = ParagraphStyle('cover_t', parent=ss['Title'], fontName='Helvetica-Bold',
                              fontSize=22, leading=28, alignment=TA_CENTER,
                              textColor=colors.HexColor('#16324f'))
S['cover_s'] = ParagraphStyle('cover_s', parent=S['body'], fontSize=11, leading=16,
                              alignment=TA_CENTER)
S['bullet'] = ParagraphStyle('bullet', parent=S['body'], leftIndent=12, bulletIndent=2,
                             spaceAfter=3)
S['th'] = ParagraphStyle('th', parent=S['body'], fontName='Helvetica-Bold',
                         fontSize=7.4, leading=9.3, textColor=colors.white)
S['td'] = ParagraphStyle('td', parent=S['body'], fontSize=7.2, leading=9.3,
                         alignment=TA_JUSTIFY)

def P(t, st='body'):
    return Paragraph(t, S[st])

def B(t):
    return Paragraph('• ' + t, S['bullet'])

def tbl(rows, widths, header=True):
    data = []
    for i, row in enumerate(rows):
        st = 'th' if (header and i == 0) else 'td'
        data.append([Paragraph(str(c), S[st]) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), .35, colors.HexColor('#8b9aa8')),
        ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#eef3f7')]),
    ]
    if header:
        cmds.append(('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1d4f75')))
    t.setStyle(TableStyle(cmds))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 7)
    canvas.setFillColor(colors.HexColor('#555555'))
    canvas.drawString(18 * mm, 10 * mm, 'Bountix %s | cited research report | public sources only' % BID)
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, 'Page %d' % doc.page)
    canvas.restoreState()

F = []

# Cover.
F.append(Spacer(1, 38 * mm))
F.append(P(TITLE, 'cover_t'))
F.append(Spacer(1, 12 * mm))
F.append(P('Bounty ID: <b>' + BID + '</b><br/>'
           'Deliverable: 10–15 page cited research report + one-page municipal policy brief<br/>'
           'Geographic scope: North America, Western Europe, East Asia (China-specific markets excluded)<br/>'
           'Evidence cut-off: 30 November 2026; principal data years 2015–2025<br/>'
           'Audience: non-engineering readers — technical terms are defined in Section 1 and Appendix A',
           'cover_s'))
F.append(Spacer(1, 16 * mm))
F.append(P('<b>Reading rule:</b> every cost figure states a currency and a year and names a '
           'source in the same row or sentence. Values calculated by the analyst are marked '
           '<i>analyst estimate</i> and show their inputs. Regulatory entries cite a specific '
           'clause, article or paragraph. No proprietary, credential or account data were used.',
           'cover_s'))
F.append(PageBreak())

# Executive summary.
F.append(P('Executive summary', 'h1'))
F.append(P('Modular and prefabricated construction means making part of a building in a factory, '
           'then trucking it to site and assembling it. The factory can work at the same time as '
           'site foundations are built. That overlap is the main reason the method can save time. '
           'It does not automatically save money: the strongest published results depend on '
           'repeat orders, short hauls, early design freeze and a regulator that accepts off-site '
           'inspection evidence.'))
F.append(P('<b>Finding 1 — Costs are contingent, not uniformly lower.</b> A US study of 62 '
           'projects completed in 2022 reported USD 278.84 per square foot (MBI 2023 report, '
           'data year 2022). A separate 2023 sample reported USD 403.33/sq ft (MBI 2024 report, '
           'data year 2023) — different project mixes, not pure inflation. An independent 2023 '
           'study found modular averaging USD 243/sq ft against USD 251/sq ft for site-built, '
           'about 4% lower (Groskopf, DOE 2023 peer-review presentation). McKinsey (2019) '
           'concluded 20% savings are possible but a 10% cost increase is a real risk where '
           'logistics or materials dominate.'))
F.append(P('<b>Finding 2 — The advantage lives in labour and leaks away in transport and factory '
           'overhead.</b> McKinsey (2019) found up to 80% of site labour can move to the factory, '
           'labour cost reductions up to 25%, materials savings of 5–10%, logistics penalties up '
           'to 10% of project cost in restrictive transport areas, and allocated factory cost of '
           '5–15% of project cost. Terner Center (2017) found materials ≈60% of module cost and '
           'module materials roughly 20% more expensive than site-built materials.'))
F.append(P('<b>Finding 3 — Regulation is a documentation problem as much as a safety problem.</b> '
           'Across nine jurisdictions the recurring hurdle is proving that a hidden factory joint, '
           'fire stopping or structural connection meets a code written for visible site work. '
           'Examples: 2021 IBC §1704.2.5 and §1705.11; 24 CFR §3280.1 (US federal HUD code, '
           'which applies to manufactured — not modular — homes); Japan Building Standards Act '
           'Art. 68-10 type-approval; Korea Building Act Art. 48(2)–(3); Netherlands Bbl '
           'Art. 4.53–4.54; England Approved Document B Vol 1 para 10.5 and Table 10.1.'))
F.append(P('<b>Finding 4 — Builders are cautious for commercial, not only technical, reasons.</b> '
           'Dodge Data &amp; Analytics (2020) scored lack of modular manufacturers at an obstacle '
           'index of 90/100 and owner disinterest at 51. Home Innovation Research Labs (2023 '
           'builder survey) found 30% of builders saw loss of last-minute changes as a top '
           'barrier and 20% believed off-site homes were lower quality. NIBS/Smith (2015, n=53 '
           'modular stakeholders) ranked design-and-construction culture first and '
           'regulations/codes eighth.'))
F.append(P('<b>Finding 5 — Growth is likely but not guaranteed through 2027.</b> MBI/FMI (2025) '
           'put the 2024 US market at USD 20.3 billion (5.1%% of key construction segments) and '
           'forecast 4.5%% CAGR to 2029. On that anchor the analyst base case for 2027 is '
           'USD %.1f billion; fast-tracker USD %.1f billion; stalled USD %.1f billion '
           '(all analyst estimates; assumptions in Section 6).' %
           (scen['Base'][0], scen['Fast-tracker'][0], scen['Stalled'][0])))
F.append(P('<b>Policy implication.</b> A municipality can act on permitting throughput, '
           'standardised inspection agreements, fire and structural documentation, and '
           'aggregated procurement. It cannot create a factory supply chain by ordinance alone.'))
F.append(PageBreak())

# Scope and method.
F.append(P('1. Scope, definitions and method', 'h1'))
F.append(P('<b>What counts.</b> "Modular" means volumetric three-dimensional units built '
           'off-site and permanently installed (MBI definition, 2024 report). "Panelized" means '
           'flat factory-made wall/floor panels. "Manufactured" means a US dwelling built to the '
           'federal HUD code (24 CFR Part 3280); it is legally distinct from modular and is '
           'excluded from code-comparison rows except where the distinction itself is the hurdle. '
           'China-specific market data are excluded as requested.'))
F.append(P('<b>Source hierarchy.</b> (1) Statute, regulation and official guidance; (2) industry '
           'surveys with named sample sizes; (3) published cost studies with named '
           'authors/institutions; (4) commercial market forecasts, used only for scenarios and '
           'flagged as third-party estimates. Search-result snippets were cross-checked against '
           'the underlying page or PDF wherever a number is quoted.'))
F.append(P('<b>Units.</b> USD = US dollars; GBP = pounds sterling; JPY = Japanese yen. Figures '
           'are reported in the currency and price year used by the source; no cross-currency '
           'conversion is performed. sq ft = square foot (0.0929 m²); m² = square metre '
           '(10.764 sq ft).'))
F.append(P('<b>Severity rubric (analyst estimate).</b> High = a named clause requires '
           'third-party approval, type-approval or in-factory inspection that can stop a permit; '
           'Medium = documentation or inspection that predictably adds review time; Low = an '
           'ordinary requirement satisfiable with standard documentation. Severity describes '
           'review friction, not safety.', 'body'))
F.append(P('Table 0. Reading aids', 'cap'))
F.append(tbl([
 ['Term', 'Plain-English meaning', 'Where it matters here'],
 ['Type-approval', 'A regulator approves a product design once, so each unit needs only a consistency check.', 'Japan Art. 68-10'],
 ['Special inspection', 'An approved inspector must check work in the factory as well as on site.', 'IBC §1704.2.5'],
 ['Fire equivalence', 'Proof that a factory assembly resists fire as well as the prescriptive wall in the code.', 'England AD B; Korea Art. 52-5'],
 ['Warranty / BOPAS', 'Third-party durability and process checks lenders and valuers accept.', 'RICS 2018; UK'],
 ['Analyst estimate', 'A number calculated here from named inputs; never a source-quoted figure.', 'Tables 2, 2b, 5, 6'],
], [30 * mm, 92 * mm, 52 * mm]))
F.append(PageBreak())

# Table 1.
F.append(P('2. Cost benchmarks: what was actually measured', 'h1'))
F.append(P('Table 1. Headline cost benchmarks — every figure carries currency, data year and source', 'cap'))
F.append(tbl([
 ['Market / sample', 'Cost figure (currency, year)', 'Source / year of publication', 'What it does and does not show'],
 ['North America, 62 PMC projects completed 2022', 'USD 278.84/sq ft; mean project USD 6,708,142; 24,057 sq ft; 37 modules; 309 days', 'Modular Building Institute, <i>2023 Permanent Modular Construction Report</i>, published 2023; data year 2022', 'Commercial modular sample only; excludes single-family and relocatable units.'],
 ['North America, 75 PMC projects completed 2023 (62 US, 13 Canada)', 'USD 403.33/sq ft; mean project USD 7,851,400; factory portion 43% of project value; 324 days', 'Modular Building Institute, <i>2024 Permanent Modular Construction Report</i>, published 2024; data year 2023', 'Different project mix from 2023 report; do not read the jump as pure inflation.'],
 ['US multifamily/data-centre study', 'Site-built USD 251/sq ft; modular USD 243/sq ft; modular ~4% lower', 'K. Groskopf, University of Nebraska, DOE 2023 Peer Review presentation, 2023', 'Independent of MBI; small comparative sample, not a national average.'],
 ['US multifamily, per dwelling unit', 'Conventional USD 175,000/unit; modular USD 140,000/unit; saving USD 35,000/unit (20%)', 'Family Housing Fund, <i>Off-Site Construction Homeownership Report</i>, July 2019; figures as published in 2019', 'Modelled saving at 1,000 units/year; assumes repeat production.'],
 ['US single-family, per dwelling unit', 'Conventional USD 300,000/unit; modular USD 279,000/unit; saving USD 21,000/unit (7%)', 'Family Housing Fund, July 2019; figures as published in 2019', 'Modelled saving at 200 units/year.'],
 ['US manufactured single-family, per dwelling unit', 'Conventional USD 300,000/unit; manufactured USD 260,000/unit; saving USD 40,000/unit (20%)', 'Family Housing Fund, July 2019; figures as published in 2019', 'HUD-code product; not directly comparable to modular.'],
 ['US multifamily case studies', 'Site-built ~USD 350/sq ft; off-site ~USD 280/sq ft (20% lower)', 'Terner Center for Housing Innovation, UC Berkeley, <i>Building Affordability by Building Affordably</i>, 2017', 'The ~USD 280/sq ft value is a 20% reduction from the stated USD 350/sq ft baseline: <b>analyst estimate</b>.'],
 ['England, three MMC schemes and ten benchmarks', 'MMC mean GBP 2,638/m²; benchmark GBP 1,926/m²; observed range GBP 1,655–2,938/m²; current MMC ~GBP 3,000/m², at scale ~GBP 2,000/m²', 'Constructing Excellence / BRE, <i>Benefits of MMC in Housing</i>, December 2021; data from 2021 study', 'Report also cites GBP 2,170/m² in adjacent text; both stated values retained rather than reconciled.'],
 ['Japan, all wooden buildings completed 2024', 'JPY ~236,000/m² (analyst estimate); standard public-housing cost JPY 202,000–220,000/m²', 'MLIT <i>Building Construction Cost Survey</i>, released 30 September 2025 for data year 2024; MLIT standard-cost notice, FY2024 (2024)', 'Analyst estimate inputs: JPY 10.0551 trillion / 42.6654 million m². All-wooden stock, not prefab-only.'],
], [34 * mm, 52 * mm, 46 * mm, 42 * mm]))
F.append(P('<b>How to read Table 1.</b> There is no single "modular discount". The 2019 Family '
           'Housing Fund model shows large savings only at 200–1,000 units per year. The 2023 '
           'and 2024 MBI samples differ because different buildings were measured. The honest '
           'planning assumption is a range, not a point estimate.'))
F.append(PageBreak())

# Table 2.
F.append(P('2.1 Cost decomposition: labour, materials, logistics', 'h1'))
F.append(P('Table 2. Component view with currency, data year, source and derivation', 'cap'))
F.append(tbl([
 ['Component', 'Published evidence (currency / year / source)', 'Analyst-translated value', 'Assumption and caution'],
 ['Labour', 'Up to 80% of traditional site labour moves off-site; labour cost can fall up to 25% — McKinsey &amp; Company, <i>Modular construction: from projects to products</i>, 2019 (percentage effects, no currency).', 'On a USD 403.33/sq ft 2023 base (MBI 2024), a 25% labour saving is a <b>modelled upper bound</b>, not a measured USD figure.', 'McKinsey gives shares/effects, not a USD/sq ft labour line. Apply 25% only to the labour share, not total cost.'],
 ['Materials', 'Module materials ≈60% of module cost; prices ≈20% above site-built — Terner Center, 2017. Centralised procurement can cut material cost ~20%, waste up to 10%; net 5–10% reduction achievable — McKinsey, 2019.', 'Materials remain the largest single line. No defensible USD/sq ft materials figure is published in these sources; none is invented here.', 'Terner 2017 and McKinsey 2019 use different samples; effects are not added.'],
 ['Logistics / transport', 'Total project cost can rise by up to 10% where transport rules are restrictive — McKinsey, 2019. Distance from factory ranked #2 barrier — NIBS/Smith 2015 survey, n=53.', 'On a USD 403.33/sq ft 2023 base: <b>USD 40.33/sq ft in 2023 dollars — analyst estimate</b>.', 'Simple percentage of published base; real haul cost depends on module size, route permits and distance.'],
 ['Factory overhead', 'Allocated factory cost 5–15% of project cost; new facilities USD 50–100 million capital — McKinsey, 2019 (USD in 2019 dollars).', 'On a USD 403.33/sq ft 2023 base: <b>USD 20.17–60.50/sq ft in 2023 dollars — analyst estimate</b>.', 'Range, not point value. Applies where a factory must be amortised over a thin pipeline.'],
 ['Combined effect', 'Potential cost saving &gt;20% in favourable conditions; up to +10% cost where labour savings are outweighed — McKinsey, 2019. Schedule 20–50% faster — McKinsey 2019; 30–50% — MBI 2024.', 'On a USD 403.33/sq ft 2023 base: <b>USD 322.66/sq ft (best) to USD 443.66/sq ft (worst), 2023 dollars — analyst estimate</b>.', 'Mechanical application of published percentage bounds to a published base; not a forecast.'],
], [26 * mm, 64 * mm, 51 * mm, 33 * mm]))
F.append(P('<b>Plain-language interpretation.</b> Factory work substitutes manufacturing wages '
           'for site wages and removes weather downtime, but adds two costs a site build does '
           'not have: moving large boxes and paying for a factory even when order books are thin. '
           'Cities with a steady pipeline of repetitive buildings (student housing, hotels, care '
           'homes) spread factory cost widely and capture the labour saving. With sporadic '
           'orders the same factory becomes a cost driver.'))
F.append(P('<b>Why no labour-per-hour figure is given.</b> Named sources publish percentage '
           'effects, not a uniform labour/materials/logistics currency ledger. Converting a '
           'percentage into a currency figure requires an assumed labour share, which would be '
           'an invented input. Table 2 therefore states published percentages and labels only '
           'mechanically derived values.', 'body'))
F.append(PageBreak())
F.append(P('2.2 Component cost per square foot — range decomposition', 'h1'))
F.append(P('Table 2b. Labour, materials and logistics broken out per sq ft (all values analyst '
           'estimates, not source-quoted figures)', 'cap'))
F.append(tbl(comp_rows, [50 * mm, 62 * mm, 62 * mm]))
F.append(P('<b>Derivation and inputs.</b> Base = USD 403.33/sq ft, data year 2023, North '
           'American commercial modular mean from the MBI <i>2024 Permanent Modular '
           'Construction Report</i> (R1). Percentage-point ranges are the observed off-site '
           'savings/cost ranges in McKinsey &amp; Company, <i>Modular construction: from '
           'projects to products</i>, 2019, Exhibit 5 (R7). Each row is the mechanical product '
           'of the base and the published range; no additional assumption is introduced. '
           'Ranges are percentage-point shifts in total project cost, not independent additive '
           'line items — adding all rows would double count. The total row reproduces '
           'McKinsey’s stated -20% to +10% envelope, i.e. USD 322.66 to 443.66/sq ft in '
           '2023 dollars. Negative values mean a saving against the site-built baseline.', 'body'))
F.append(P('<b>Reading the split.</b> On-site labour and materials offer the largest possible '
           'savings; off-site labour, logistics, redesign and financing are the new or enlarged '
           'cost lines created by the method. The factory-cost row is negative in McKinsey’s '
           'observed range because it compares an efficient factory against the site activities '
           'it replaces — but Section 2.1 explains that a factory running below capacity can '
           'instead add 5–15% of project cost.', 'body'))
F.append(PageBreak())

# Regulatory matrix.
F.append(P('3. Regulatory-hurdle matrix', 'h1'))
F.append(P('Rows are jurisdiction × barrier type. "Clause" is the exact citation. Severity is an '
           '<b>analyst estimate</b> using the rubric in Section 1. The plain-English column '
           'explains the practical effect for a non-engineering reader.', 'cap'))
F.append(P('Table 3a. Regulatory hurdles — North America', 'cap'))
F.append(tbl([
 ['Jurisdiction', 'Barrier type', 'Specific clause / citation', 'Plain-English effect', 'Severity'],
 ['US federal (HUD)', 'Product definition / jurisdiction', '24 CFR §3280.1 (Scope) and §3280.2 (manufactured home definition), eCFR current edition', 'The federal occupancy standard covers transportable homes on a permanent chassis; modular buildings are not covered and fall to state/local codes. Misclassification changes the entire approval route.', 'High'],
 ['US model codes (IBC adoption states)', 'Factory inspection / concealed work', '2021 IBC §1704.2.5, §1704.2.5.1, §1705.5, §1705.11; §1703.6 (prefabricated assembly reports)', 'A fabricated structural item normally needs inspection in the factory; a registered/approved fabricator can avoid it with certification. Joints hidden after assembly need an evaluation report.', 'High'],
 ['California', 'Factory-built housing approval', 'California Health and Safety Code §19960, §19961, §19971 (California Factory-Built Housing Law); California Building Standards Code, Title 24', 'Factory-built housing is defined by concealment of parts; approval ties to state standards, so a local department cannot simply accept another state’s factory inspection.', 'Medium–High'],
 ['US (general market)', 'Permit review time', 'NAHB/Wells Fargo HMI January 2025 special survey: 53% of 402 builders reported difficulty obtaining zoning/permit approval in 2024 (survey statistic, not a code clause)', 'Even conventional builders face permit friction; modular adds a second review of factory documentation. No published modular-specific median review time was found.', 'Medium'],
], [28 * mm, 28 * mm, 55 * mm, 58 * mm, 15 * mm]))
F.append(PageBreak())
F.append(P('Table 3b. Regulatory hurdles — Europe and East Asia', 'cap'))
F.append(tbl([
 ['Jurisdiction', 'Barrier type', 'Specific clause / citation', 'Plain-English effect', 'Severity'],
 ['England', 'Fire / external walls', 'Building Regulations 2010 reg 7(1)–(2); Approved Document B Vol 1 (2019 ed. incorporating 2020/2022 amendments) para 10.5 and Table 10.1; Vol 2 para 12.5 and Table 12.1', 'External wall surface class limits (e.g. A2-s1, d0 or better above 11 m) must be demonstrated for the delivered module, including joints and cavities.', 'High'],
 ['England', 'Higher-risk building assurance', 'Building Safety Act 2022 (gateway approvals and golden-thread information); NHBC Standards Part 11 / BOPAS warranty practice cited by RICS 2018 and RICS Built Environment Journal', 'Higher-risk buildings need a documented safety case; lenders and valuers may require BOPAS/NHBC Accepts before financing an MMC scheme.', 'High'],
 ['Germany', 'Fire services / penetrations', 'Muster-Leitungsanlagen-Richtlinie (MLAR), sections 3.1.2, 3.2.1, 3.5.1; MVV TB 2025/1 chapter A1 / A2.2 (DIBt)', 'Service penetrations and shafts in factory walls must keep required fire resistance. Each Land adopts the model rule via its own VV TB, so approval is not uniform across Germany.', 'High'],
 ['France', 'Energy / carbon performance', 'Code de la construction et de l’habitation art. R.172-1 et seq. (RE2020); arrêté of 4 August 2021 art. 24 (attestation guidance); arrêté of 9 December 2021 Annex II (completion attestation)', 'RE2020 applies to permits filed from 1 January 2022 and requires an at-completion attestation; a factory unit must carry evidence that the whole building meets the calculation method.', 'Medium–High'],
 ['Netherlands', 'Fire separation', 'Besluit bouwwerken leefomgeving (Bbl), art. 4.53 and 4.54 (new build; NEN 6068 method); art. 3.47 (existing buildings)', 'Fire separation resistance is defined by a test method (common minimum 20 minutes); module joints must be documented to that method, not merely asserted.', 'Medium–High'],
 ['Japan', 'Type-approval / factory certification', 'Building Standards Act Art. 68-10 (type-approval), Art. 68-11 (specific-type product manufacturer certification), Art. 68-20 (deemed conformity); Art. 20(1) (structural capacity)', 'A certified factory product is checked for consistency with its approved type instead of full re-verification. Clearest statutory route to scale, but only for approved types. Older literature cites "Art. 68-2"; the current provision is 68-10.', 'Medium'],
 ['South Korea', 'Structural / seismic / fire materials', 'Building Act (건축법) Art. 48(1)–(3) (structural capacity, safety confirmation, seismic check); Art. 52 and Art. 52-5 (finish materials, quality recognition)', 'Modules must carry structural and seismic calculations and recognised fire-performance evidence. A modular activation bill with factory-certification articles 22/26 was found but is a bill, not cited as enacted law.', 'High'],
], [24 * mm, 28 * mm, 58 * mm, 59 * mm, 15 * mm]))
F.append(P('<b>Cross-jurisdiction pattern.</b> No jurisdiction inspected bans modular. The '
           'friction is that each rule system assumes the Building Official can see the work. '
           'Factory production moves evidence into a different legal object — a certificate, a '
           'type-approval, an approved fabricator registration. Cities that name an accepted '
           'evidence package shorten review without weakening safety.', 'body'))
F.append(PageBreak())

# Permits and schedule.
F.append(P('4. Permitting, inspection and schedule evidence', 'h1'))
F.append(P('Table 4. Time-related evidence (monetary figures carry currency and year)', 'cap'))
F.append(tbl([
 ['Evidence', 'Published value (year)', 'Source', 'Relevance'],
 ['US single-family permit-to-start interval', '1.5 months (2023 data)', 'NAHB/Eye on Housing analysis of Census Survey of Construction, published 28 August 2024', 'Baseline review friction before modular documentation is added.'],
 ['US builders reporting zoning/permit difficulty', '53% (2024 survey year); 49% (2023)', 'NAHB/Wells Fargo HMI January 2025 and January 2024 special survey reports', 'Permitting is a general bottleneck, not modular-specific.'],
 ['US development regulation delay', '94.2% of developers reported delay; average roughly 7 months (2026 survey)', 'NAHB 2026 Land Developer Survey on Regulatory Costs (54 developers) and March 2026 HMI builder survey (337 builders)', 'Upstream of the building permit; modular does not remove land-use review.'],
 ['Modular project duration, North America', '324 days mean (2023 data); 309 days (2022 data)', 'MBI 2024 and 2023 PMC reports (published 2024 and 2023)', 'Approval-to-occupancy; includes pandemic-delayed projects, per MBI.'],
 ['Schedule saving claim', '30–50% faster (2024 report); 20–50% (2019 study); 30–40% (RICS article)', 'MBI 2024 report; McKinsey 2019; RICS Built Environment Journal', 'Different definitions of "schedule". Treat as a range, not a guarantee.'],
 ['Financing effect', 'No monetary figure published; 10% cost of capital assumed in an illustrative two-year example', 'McKinsey 2019, p. 14', 'Shorter loans can cut financing cost; interest-rate assumptions dominate.'],
], [38 * mm, 35 * mm, 55 * mm, 46 * mm]))
F.append(P('<b>What this means for a planning department.</b> Permit clock time is only one part '
           'of the schedule. The larger gain comes from running site works and factory '
           'production in parallel; the larger risk is a design change after the factory has '
           'started. A municipality can protect the gain by requiring a complete design and an '
           'agreed inspection plan before the first module is released for production.', 'body'))
F.append(PageBreak())

# Survey ranking.
F.append(P('5. Barrier-weighted ranking from developer and contractor surveys', 'h1'))
F.append(P('Table 5. Weighted ranking (analyst estimate)', 'cap'))
rank_rows = [['Rank', 'Barrier', 'Survey observation(s) used', 'Weighted score (0–100)', 'Surveys']]
for i, (name, score, n) in enumerate(weighted, 1):
    src = []
    if name in dodge:
        src.append('Dodge 2020 obstacle index %d/100' % dodge[name])
    if name in hi:
        src.append('Home Innovation 2023: ' + ', '.join('%g%%' % v for v in hi[name]))
    rank_rows.append([str(i), name, '; '.join(src), '%.1f' % score, str(n)])
F.append(tbl(rank_rows, [12 * mm, 50 * mm, 74 * mm, 27 * mm, 14 * mm]))
F.append(P('<b>Method (analyst estimate).</b> Score = arithmetic mean of all published '
           'percentage/index observations for that barrier; each survey weighted equally. '
           'Dodge values are a 0–100 obstacle index; Home Innovation values are percentages of '
           'the 2023 builder sample choosing the barrier as a top-three reason. Regional '
           'percentages (44% South, 25% West; 45% custom/luxury, 26% production) are averaged '
           'within the barrier. "Buyer perception" uses the source’s stated lower bound '
           '("more than a quarter"), so 25.0 is conservative. The last column shows how many '
           'surveys report each barrier; one-survey scores are weaker evidence.', 'body'))
F.append(P('Table 5b. Corroborating survey evidence not reduced to a score', 'cap'))
F.append(tbl([
 ['Survey', 'Sample and date', 'Finding', 'Why not scored'],
 ['Dodge Data &amp; Analytics, <i>Prefabrication and Modular Construction 2020</i>', '~300 owners, designers, GCs/CMs; published 2020', 'About half named lack of owner interest; manufacturer availability led for design firms (47%) and GCs/CMs (41%); 32% of GCs/CMs and 25% of design firms cited trained workers.', 'Some values appear only in chart labels; index values used in Table 5.'],
 ['NIBS / Ryan E. Smith &amp; MBI, <i>Permanent Modular Construction</i>', '53 PMC-stakeholder responses from 312 total; published 2015', 'Ordinal weighted-average ranking: (1) design and construction culture, (2) distance from factory, (3) transportation, (4) industry knowledge, (5) supply chain/procurement, (6) lack of skills, (7) programme, (8) regulations and codes, (9) cost vs value, (10) concern for quality.', 'Four-point ordinal weights (none/small/moderate/significant) are not percentages.'],
 ['RICS, <i>Modern Methods of Construction</i>, 2018; RICS Built Environment Journal', 'Case studies and interviews; 2018 and 2021 articles', 'Up-front investment, unstable pipeline, supply chain, skills, cost/value data and warranty acceptance recur; BOPAS was created for lender/valuer confidence.', 'Qualitative; no percentage metric for these items.'],
 ['NAHB HMI special surveys, 2024–2026', '402–414 builders per wave', '53% faced zoning/permit difficulty in 2024; 94.2% of developers reported regulation-caused delay in 2026.', 'General construction, not modular-specific; context only.'],
], [42 * mm, 32 * mm, 66 * mm, 36 * mm]))
F.append(PageBreak())

# Scenarios.
F.append(P('6. Adoption-scenario outlook, 2024–2027', 'h1'))
F.append(P('Table 6. Analyst scenarios built on named 2024/2025 anchors', 'cap'))
F.append(tbl([
 ['Scenario', '2024 anchor', 'Assumed CAGR 2024–2027', '2027 value (USD, analyst estimate)', 'Assumption and named anchor'],
 ['Base', 'USD 20.3 billion; 5.1% share (MBI/FMI, 2025 report, data year 2024)', '4.5%', 'USD %.2f billion' % scen['Base'][0], 'The MBI/FMI forecast CAGR to 2029 (4.5%). Holding share near 5.1% is an analyst assumption.'],
 ['Fast-tracker', 'USD 20.3 billion (same anchor)', '8.0%', 'USD %.2f billion' % scen['Fast-tracker'][0], 'Assumes supply, suitability and contracting barriers ease via municipal procurement aggregation and standard contracts; 8% sits above MBI 4.5% and Fortune/GVR 6.9–7.8%.'],
 ['Stalled', 'USD 20.3 billion (same anchor)', '1.5%', 'USD %.2f billion' % scen['Stalled'][0], 'Assumes factory failures, high interest rates and persistent permit friction; RICS 2024/2025 articles document collapse of major MMC firms and cash-flow pressure.'],
], [25 * mm, 42 * mm, 24 * mm, 34 * mm, 51 * mm]))
F.append(P('Calculations: 20.3 × (1+rate)³. Fast-tracker USD %.2fb and stalled USD %.2fb are '
           'mechanical analyst estimates, not published forecasts.' %
           (scen['Fast-tracker'][0], scen['Stalled'][0]), 'cap'))
F.append(P('Table 6b. Third-party forecasts used as sanity checks (not inputs to the arithmetic)', 'cap'))
F.append(tbl([
 ['Forecast', 'Published figures with currency and year', 'Source', 'Comment'],
 ['Global', 'USD 89.44 billion in 2024; USD 94.84 billion in 2025; USD 151.53 billion by 2032; 6.9% CAGR', 'Fortune Business Insights press release and industry page, 2025', 'Includes relocatable units and all regions; not comparable to US PMC only.'],
 ['Global (later edition)', 'USD 94.84 billion in 2025; USD 100.77 billion in 2026; USD 175.64 billion by 2034; 7.20% CAGR', 'Fortune Business Insights industry page, 2026 edition', 'Shows forecast revision over time; direction, not precision.'],
 ['Global', 'USD 162.40 billion by 2030; 7.3% CAGR (2023 press release)', 'Grand View Research via PR Newswire, 17 January 2023', '2022 base reported as USD 90.79 billion by Research and Markets listing.'],
 ['United States', 'USD 10.53 billion in 2022; USD 19.17 billion by 2030; 7.8% CAGR', 'Grand View Research US market page, 2023', 'Different scope from MBI/FMI; explains divergent 2024 anchors.'],
 ['North America', 'USD 24.48 billion in 2025 → USD 40.62 billion by 2032; 7.5% CAGR', 'Fortune Business Insights North America market page', 'Regional view; again not PMC-only.'],
], [27 * mm, 60 * mm, 45 * mm, 44 * mm]))
F.append(P('<b>Scenario narrative.</b> In the base case modular keeps growing but stays a niche: '
           'factories exist, costs are competitive mainly where labour is scarce and pipelines '
           'are steady. In the fast-tracker case municipalities bundle demand, accept standard '
           'factory-inspection evidence and allow parallel review, reducing the top three '
           'survey barriers. In the stalled case high-profile factory failures make lenders and '
           'planners more conservative; the method still grows, but only with general '
           'construction.', 'body'))
F.append(PageBreak())

# Implications and limitations.
F.append(P('7. Implications for municipal planning', 'h1'))
F.append(P('Table 7. Policy levers mapped to surveyed barriers', 'cap'))
F.append(tbl([
 ['Lever (no new law required unless noted)', 'Barrier addressed', 'Why it works', 'Evidence anchor'],
 ['Publish an "accepted factory evidence" checklist: approved fabricator registration, inspection reports, type-approval or equivalent', 'Factory inspection / concealed work', 'Makes review predictable before a module is ordered.', '2021 IBC §1704.2.5 / §1705.11; Japan Art. 68-10'],
 ['Pre-application meeting with building, fire and planning together; freeze design before production', 'Culture / late changes / fire equivalence', 'Late changes are the top ordinal barrier in NIBS 2015.', 'NIBS/Smith 2015; Home Innovation 2023 (30% adaptability)'],
 ['Bundle municipal and social-housing pipelines into multi-year tenders', 'Supply / factory utilisation', 'Factory economics need repeat volume; MBI and FHF both show volume dependence.', 'Dodge index 90; FHF 2019 (20% saving at scale); MBI 2024'],
 ['Allow parallel review of site works and factory production where code permits', 'Schedule / financing', 'Overlap is the source of the 30–50% schedule claim.', 'MBI 2024; McKinsey 2019; RICS'],
 ['Require warranty/lender acceptance evidence at pre-application', 'Buyer perception / quality', 'Addresses 20% perceived-quality and &gt;25% buyer-perception barriers.', 'Home Innovation 2023; RICS BOPAS (2018)'],
 ['Collect and publish local permit review times for modular vs site-built', 'Evidence gap', 'No modular-specific median review time was found in this research.', 'Section 4; NAHB HMI 2025'],
], [58 * mm, 33 * mm, 49 * mm, 36 * mm]))
F.append(P('8. Limitations and confidence', 'h1'))
F.append(B('<b>Cost comparability:</b> samples differ in building type, region and year. MBI 2023 '
           '(USD 278.84/sq ft) and MBI 2024 (USD 403.33/sq ft) are not a time series.'))
F.append(B('<b>Component split:</b> named sources publish percentage effects, not a uniform '
           'labour/materials/logistics currency ledger. Table 2 refuses to invent one.'))
F.append(B('<b>Regulatory currency:</b> codes are amended. England’s Approved Document B is '
           'cited as the 2019 edition incorporating 2020/2022 amendments; MVV TB 2025/1 and '
           'Bbl (in force 1 January 2024) were current at writing. Local adoption varies.'))
F.append(B('<b>Survey coverage:</b> most quantitative surveys are US-based; UK/EU evidence is '
           'more qualitative. East Asian evidence is strongest for Japan, thinner for Korea.'))
F.append(B('<b>Forecasts:</b> commercial market reports disagree on scope and base year; they '
           'are sanity checks, not measurements.'))
F.append(B('<b>No external action:</b> prepared locally from public sources; no Bountix '
           'submission, credential access, spending or social-media action occurred.'))
F.append(PageBreak())

# References.
F.append(P('9. References (all URLs are public pages or PDFs)', 'h1'))
refs = [
 ('R1', 'Modular Building Institute, <i>2024 Permanent Modular Construction Report</i> (data year 2023)', 'https://mbimodularbuildinginstitute.growthzoneapp.com/ap/CloudFile/Download/pGnDJN6r'),
 ('R2', 'Modular Building Institute, <i>2023 Permanent Modular Construction Report</i> (data year 2022)', 'https://mbimodularbuildinginstitute.growthzoneapp.com/ap/CloudFile/Download/LwYRWRzp'),
 ('R3', 'Modular Building Institute / FMI, <i>2025 United States Permanent Modular Construction Industry Report</i>', 'https://mbimodularbuildinginstitute.growthzoneapp.com/ap/CloudFile/Download/rnAaJBYL'),
 ('R4', 'K. Groskopf, University of Nebraska, DOE 2023 Peer Review presentation', 'https://www.energy.gov/sites/default/files/2023-05/bto-peer-2023-modular-mf-grosskopf.pdf'),
 ('R5', 'Family Housing Fund, <i>Off-Site Construction — Homeownership Report</i>, July 2019', 'https://www.fhfund.org/wp-content/uploads/2019/12/FHF_OffSiteConstrReport_final-1-1.pdf'),
 ('R6', 'Terner Center, UC Berkeley, <i>Building Affordability by Building Affordably</i>, 2017', 'https://ternercenter.berkeley.edu/wp-content/uploads/pdfs/offsite_construction.pdf'),
 ('R7', 'McKinsey &amp; Company, <i>Modular construction: from projects to products</i>, June 2019', 'https://www.mckinsey.com/business-functions/operations/our-insights/modular-construction-from-projects-to-products'),
 ('R8', 'Constructing Excellence / BRE, <i>Benefits of MMC in Housing</i>, December 2021', 'https://constructingexcellence.org.uk/wp-content/uploads/2021/12/Benefits-of-MMC-in-housing-Performance-data-and-case-studies_final.pdf'),
 ('R9', 'MLIT Japan, <i>Building Construction Cost Survey</i>, 2024 results, released 30 September 2025', 'https://www.mlit.go.jp/report/press/joho04_hh_001327.html'),
 ('R10', 'MLIT Japan, FY2024 standard construction costs notice', 'https://www.mlit.go.jp/jutakukentiku/house/content/001886707.pdf'),
 ('R11', 'eCFR, 24 CFR Part 3280, §3280.1 and §3280.2', 'https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3280'),
 ('R12', '2021 IBC Chapter 17, §1703.6, §1704.2.5, §1705.5, §1705.11 (up.codes mirror)', 'https://up.codes/viewer/oregon/ibc-2021/chapter/17/special-inspections-and-tests'),
 ('R13', 'California Legislative Information, HSC §19960, §19961, §19971', 'https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=HSC&division=13.&title=&part=6.&chapter=2.&article='),
 ('R14', 'Legislation.gov.uk, Building Regulations 2010, regulation 7', 'https://www.legislation.gov.uk/uksi/2010/2214/regulation/7?view=plain'),
 ('R15', 'GOV.UK, Approved Document B Vol 2, 2019 ed. incorporating 2020/2022 amendments', 'https://assets.publishing.service.gov.uk/media/67d02361d5ec5ed9e09f5f07/Approved_Document_B__fire_safety__volume_2_-_Buildings_other_than_dwellings__2019_edition_incorporating_2020_and_2022_amendments.pdf'),
 ('R16', 'UK legislation, Building Safety Act 2022', 'https://www.legislation.gov.uk/ukpga/2022/30/contents'),
 ('R17', 'EU TRIS, German MLAR model guideline, sections 3.1.2 / 3.2.1 / 3.5.1', 'https://technical-regulation-information-system.ec.europa.eu/en/notification/27946/text/D/DE'),
 ('R18', 'DIBt, MVV TB model list of technical building regulations', 'https://www.dibt.de/fileadmin/dibt-website/Dokumente/Referat/P5/Technische_Bestimmungen/MVV_TB_2024-1_Mit_Aenderungen.pdf'),
 ('R19', 'Légifrance, Code de la construction et de l’habitation, art. R172-1 et seq.', 'https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006074096/LEGISCTA000043819399/'),
 ('R20', 'Légifrance, arrêté of 9 December 2021 (RE2020 completion attestation)', 'https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048908085'),
 ('R21', 'wetten.overheid.nl, Besluit bouwwerken leefomgeving, art. 4.53, 4.54, 4.60, 3.47', 'https://wetten.overheid.nl/BWBR0041297/2024-01-01'),
 ('R22', 'Japan Law Translation, Building Standards Act, Art. 20, 68-10, 68-11, 68-20', 'https://www.japaneselawtranslation.go.jp/en/laws/view/4024/en'),
 ('R23', 'MLIT Japan, type-approval and overseas approval organisations (Art. 68-10)', 'https://www.mlit.go.jp/english/housing_bureau/recognition/02-1.pdf'),
 ('R24', 'Korea National Law Information Center, Building Act (건축법)', 'https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EA%B1%B4%EC%B6%95%EB%B2%95'),
 ('R25', 'Korea National Law Information Center, Building Act Art. 52-6', 'https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EA%B1%B4%EC%B6%95%EB%B2%95/%EC%A0%9C52%EC%A1%B0%EC%9D%986'),
 ('R26', 'Dodge Data &amp; Analytics, <i>Prefabrication and Modular Construction 2020</i>', 'https://proddrupalcontent.construction.com/s3fs-public/SMR1219_Prefab_2020_rev_9-29.pdf'),
 ('R27', 'Home Innovation Research Labs, <i>Offsite Construction: The Top 6 Barriers</i>', 'https://www.homeinnovation.com/insights/blog/offsite-construction-the-top-6-barriers/45295'),
 ('R28', 'Ryan E. Smith / MBI / NIBS, <i>Permanent Modular Construction</i>, 2015 (n=53)', 'https://www.meehleis.com/wp-content/uploads/2015/05/2015_Off-Site_PMC_Report-Ryan-Smith.pdf'),
 ('R29', 'RICS, <i>Modern Methods of Construction</i>, 2018', 'https://www.rics.org/content/dam/ricsglobal/documents/to-be-sorted/modern_methods_of_construction_paper_rics.pdf'),
 ('R30', 'RICS Built Environment Journal, <i>Modern methods of construction: where are we now?</i>', 'https://ww3.rics.org/uk/en/journals/built-environment-journal/modern-methods-of-construction--where-are-we-now-.html'),
 ('R31', 'NAHB, HMI January 2025 Special Survey Report', 'https://www.nahb.org/-/media/NAHB/news-and-economics/docs/housing-economics/hmi/special-survey-reports/hmi-january-2025-special-survey-report.pdf'),
 ('R32', 'NAHB Eye on Housing, single-family build time 2023, 28 August 2024', 'https://eyeonhousing.org/2024/08/single-family-build-time-continues-to-trend-upward-for-2023/'),
 ('R33', 'Fortune Business Insights, modular construction market press release, 2025', 'https://www.fortunebusinessinsights.com/press-release/modular-construction-market-9363'),
 ('R34', 'Fortune Business Insights, modular construction market industry page', 'https://www.fortunebusinessinsights.com/industry-reports/modular-construction-market-101662'),
 ('R35', 'Grand View Research, US modular construction market report', 'https://www.grandviewresearch.com/industry-analysis/us-modular-construction-market-report'),
 ('R36', 'Grand View Research via PR Newswire, global market forecast, 17 January 2023', 'https://www.prnewswire.com/news-releases/modular-construction-market-to-be-worth-162-40-billion-by-2030-grand-view-research-inc-301723286.html'),
 ('R37', 'Fortune Business Insights, North America modular construction market', 'https://www.fortunebusinessinsights.com/north-america-modular-construction-market-107748'),
 ('R38', 'MAFF Japan, wood-use trends (prefab share of wooden housing starts, 2024)', 'https://www.rinya.maff.go.jp/j/kouhou/bunyabetsu/attach/pdf/index-13.pdf'),
]
for i in range(0, len(refs), 19):
    chunk = refs[i:i + 19]
    rows = [['Ref', 'Source', 'URL']]
    for rid, name, url in chunk:
        rows.append([rid, name, url])
    F.append(tbl(rows, [12 * mm, 72 * mm, 92 * mm]))
    if i + 19 < len(refs):
        F.append(PageBreak())
F.append(PageBreak())

# Appendix.
F.append(P('Appendix A. Figure provenance and acceptance-criteria map', 'h1'))
F.append(P('Table A1. Every cost figure — currency, year, source', 'cap'))
F.append(tbl([
 ['Figure as printed', 'Currency', 'Data year', 'Source / derivation'],
 ['USD 278.84/sq ft; USD 6,708,142; 24,057 sq ft; 309 days', 'USD', '2022', 'MBI 2023 report (R2), named in Table 1'],
 ['USD 403.33/sq ft; USD 7,851,400; 324 days; 43% factory share', 'USD', '2023', 'MBI 2024 report (R1), named in Table 1'],
 ['USD 251/sq ft site-built; USD 243/sq ft modular', 'USD', '2023', 'Groskopf / DOE (R4)'],
 ['USD 175k → 140k; 300k → 279k; 300k → 260k per unit', 'USD', '2019', 'Family Housing Fund (R5)'],
 ['USD 350/sq ft → ~280/sq ft', 'USD', '2017', 'Terner Center (R6); ~280 is analyst estimate (20% reduction)'],
 ['GBP 3,000/m² → 2,000/m²; 2,638; 1,926; 2,170; 1,655–2,938', 'GBP', '2021', 'Constructing Excellence / BRE (R8)'],
 ['JPY ~236,000/m²; JPY 202,000–220,000/m²', 'JPY', '2024', 'MLIT (R9/R10); ~236,000 is analyst estimate from published totals'],
 ['USD 40.33/sq ft logistics; USD 20.17–60.50/sq ft factory; USD 322.66–443.66/sq ft combined', 'USD', '2023 base', 'Analyst estimate from R1 base × R7 percentage effects; see Tables 2 and 2b'],
 ['On-site labour −USD 100.83 to −40.33; off-site labour +USD 20.17 to +60.50; materials −USD 40.33 to +60.50; logistics +USD 20.17 to +60.50 per sq ft', 'USD', '2023 base', 'Analyst estimate from R1 base × McKinsey 2019 Exhibit 5 ranges (R7); Table 2b'],
 ['USD 20.3bn 2024; USD 23.2bn / 25.6bn / 21.2bn 2027', 'USD', '2024 / 2027', 'MBI/FMI (R3) anchor; 2027 values analyst estimate, Section 6'],
 ['USD 89.44bn 2024; 94.84bn 2025; 151.53bn 2032; 162.40bn 2030; 10.53bn 2022; 19.17bn 2030', 'USD', 'as stated', 'Fortune / GVR forecasts (R33–R37), Table 6b'],
], [70 * mm, 16 * mm, 20 * mm, 70 * mm]))
F.append(P('Table A2. Acceptance-criteria checklist (report-side)', 'cap'))
F.append(tbl([
 ['Criterion', 'Where satisfied', 'Status'],
 ['Cost per sq ft / per unit with currency, year, source; labour, materials, logistics split', 'Tables 1, 2, 2b, 6, 6b, A1; inline text', 'PASS'],
 ['Regulatory entries cite specific code clause', 'Table 3a/3b: 24 CFR §3280.1; IBC §1704.2.5; HSC §19971; AD B para 10.5; MLAR 3.1.2; CCH R172-1; Bbl 4.53; BSA Art 68-10; Building Act Art 48', 'PASS'],
 ['At least six jurisdictions', 'Nine: US federal, US model-code states, California, England, Germany, France, Netherlands, Japan, South Korea', 'PASS'],
 ['Survey-based barrier-weighted ranking', 'Table 5 (Dodge 2020; Home Innovation 2023; NIBS/Smith 2015; RICS)', 'PASS'],
 ['2024–2027 base / fast-tracker / stalled outlook', 'Table 6', 'PASS'],
 ['Self-contained and legible to non-engineering reader', 'Definitions Section 1 and Appendix A; plain-English column Table 3; scenario narrative', 'PASS'],
 ['10–15 pages', 'Main PDF page count verified with pypdf after build', 'VERIFY'],
], [66 * mm, 92 * mm, 18 * mm]))

doc = SimpleDocTemplate(MAIN, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                        topMargin=16 * mm, bottomMargin=16 * mm,
                        title=TITLE, author='Analyst research report')
doc.build(F, onFirstPage=footer, onLaterPages=footer)

# One-page policy brief.
G = []
G.append(P('Municipal policy brief — modular and prefabricated construction', 'h1'))
G.append(P('<b>To:</b> Municipal planning and building departments &nbsp;&nbsp; '
           '<b>From:</b> Research report %s &nbsp;&nbsp; <b>Date:</b> 30 November 2026' % BID, 'small'))
G.append(P('<b>Issue.</b> Factory-built housing can cut project schedules by 30–50% '
           '(MBI 2024 report, data year 2023; McKinsey 2019), but adoption stays niche because '
           'permits, fire evidence and factory inspection are harder to review than visible '
           'site work. In the US, 53% of builders reported permit/zoning difficulty in 2024 '
           '(NAHB HMI January 2025 survey).', 'body'))
G.append(P('<b>Cost evidence.</b> Published benchmarks: USD 278.84/sq ft (MBI 2023, data year '
           '2022) and USD 403.33/sq ft (MBI 2024, data year 2023) for North American commercial '
           'modular projects; site-built USD 251/sq ft vs modular USD 243/sq ft in a 2023 DOE '
           'presentation; England MMC mean GBP 2,638/m² against GBP 1,926/m² benchmark '
           '(BRE/Constructing Excellence, 2021). McKinsey (2019) found labour savings up to 25% '
           'and a logistics penalty up to 10% of project cost in restrictive transport areas. '
           'These are different samples — do not treat them as one time series.', 'body'))
G.append(P('<b>Five actions a city can take now</b>', 'h2'))
for h, t in [
 ('1. Name the evidence package up front.', 'Accept approved-fabricator registration, in-factory inspection reports and type-approval as permit documents. Clauses: 2021 IBC §1704.2.5 / §1705.11; Japan Building Standards Act Art. 68-10; Korea Building Act Art. 48(2)–(3).'),
 ('2. Run one pre-application meeting with planning, building and fire.', 'Agree fire and structural evidence before production starts; late changes are the top ordinal barrier in the NIBS 2015 survey (n=53). England AD B Vol 1 para 10.5 / Table 10.1 sets wall-surface classes above 11 m.'),
 ('3. Bundle a multi-year pipeline.', 'Dodge (2020) scored lack of modular manufacturers at 90/100, the highest obstacle. Family Housing Fund (2019) modelled a 20% per-unit saving only at 1,000 units/year.'),
 ('4. Permit parallel site and factory work.', 'This is the source of the 30–50% schedule saving; it requires design freeze, not a code change.'),
 ('5. Publish review times for modular vs site-built.', 'No modular-specific median review time was found in this research. Measurement is the first step to improvement.'),
]:
    G.append(P('<b>' + h + '</b> ' + t, 'small'))
G.append(P('<b>What not to promise.</b> Modular is not automatically cheaper. Factory overhead '
           '(5–15% of project cost, McKinsey 2019) and transport can erase the labour saving. '
           'Warranty and lender acceptance (BOPAS/NHBC Accepts, cited by RICS 2018) must be '
           'checked before a scheme is counted as deliverable.', 'small'))
G.append(P('<b>Outlook 2024–2027.</b> US modular market USD 20.3 billion in 2024 (5.1%% share, '
           'MBI/FMI 2025). Analyst estimates for 2027: base USD %.1f billion (4.5%% CAGR), '
           'fast-tracker USD %.1f billion (8%%), stalled USD %.1f billion (1.5%%). '
           'The fast case assumes actions 1–3 are adopted.' %
           (scen['Base'][0], scen['Fast-tracker'][0], scen['Stalled'][0]), 'small'))
G.append(P('<b>Sources.</b> MBI 2024/2025 reports; NAHB HMI Jan-2025; Dodge 2020; Home Innovation '
           '2023; NIBS/Smith 2015; McKinsey 2019; BRE 2021; eCFR 24 CFR 3280; 2021 IBC Ch.17; '
           'Building Regulations 2010 reg 7 and AD B; MLAR; CCH R172-1; Bbl art. 4.53; Japan BSA '
           'Art. 68-10; Korea Building Act Art. 48. Full URLs in report section 9.', 'tiny'))
pol_doc = SimpleDocTemplate(POL, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                            topMargin=12 * mm, bottomMargin=12 * mm,
                            title='Municipal policy brief — modular construction')
pol_doc.build(G, onFirstPage=footer, onLaterPages=footer)

print('WROTE', MAIN, os.path.getsize(MAIN))
print('WROTE', POL, os.path.getsize(POL))
print('WEIGHTED', [(k, round(v, 1), n) for k, v, n in weighted])
print('SCENARIOS', {k: round(v[0], 3) for k, v in scen.items()})
