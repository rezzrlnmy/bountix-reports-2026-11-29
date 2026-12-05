# -*- coding: utf-8 -*-
# Content part 2: sections 3 and 4.
from reportlab.lib.units import mm
SECTIONS = [

('H1', '3. Competitive Positioning of Leading TIC Providers'),

('H2', '3.1 Top-10 providers by revenue (FY2024)'),
('P', 'The table below maps the ten providers with published, independently verifiable FY2024 '
     'financial statements. Figures are stated exactly as published by each company, in the '
     'reporting currency of the group. The ranking is close to global revenue order, though '
     'the comparison is distorted by exchange rates and by the fact that two of the ten '
     'providers operate almost entirely in one geography (DEKRA in vehicle inspection, '
     'Applus+ in Spain and Latin America). The list nevertheless shows that the global '
     'industry is dominated by ten companies, most of which are regional leaders that have '
     'used acquisitions to become multi-continental networks.'),
('TABLE', {'caption': 'Table 3 — Top-10 TIC providers by published FY2024 revenue',
 'header': ['Rank', 'Provider', 'HQ', 'FY2024 revenue', 'YoY change', 'Core verticals'],
 'rows': [
  ['1', 'SGS', 'Switzerland', 'CHF 6,794 m', '+2.6% reported / +7.5% organic', 'Testing & Inspection, Certification (ISCC)'],
  ['2', 'Bureau Veritas', 'France', 'EUR 6,240.9 m', '+6.4%', 'Certification, energy, maritime, sustainability'],
  ['3', 'Eurofins', 'Luxembourg', 'EUR 6,951 m', '+6.7%', 'Clinical diagnostics, labs, food & pharma'],
  ['4', 'TÜV SÜD', 'Germany', 'EUR 3,429.0 m', '+9.2%', 'Mechanical/electrical testing, automotive, software'],
  ['5', 'DEKRA', 'Germany', 'EUR 4,293.8 m', '+4.7%', 'Vehicle inspection (32 m inspections/yr)'],
  ['6', 'Intertek', 'United Kingdom', 'GBP 3,393.2 m', '+1.9% actual / +6.6% cc', 'Petroleum, food, telecom, lifecycle (ELC)'],
  ['7', 'TÜV Rheinland', 'Germany', 'EUR 2,713.8 m', '+11.2%', 'Machinery, automotive, components'],
  ['8', 'UL Solutions', 'United States', 'USD 2,870 m', '+7.2%', 'Safety testing, UL marks, cyber security'],
  ['9', 'DNV', 'Norway', 'NOK 34,966 m', '+10.7%', 'Maritime, energy, digital, risk'],
  ['10', 'Applus+', 'Spain', 'EUR 2,209 m', '+7.3%', 'Testing, inspection, certification, certification services'],
 ], 'widths': [12*mm, 34*mm, 26*mm, 38*mm, 40*mm, 50*mm]},
 'P', 'Sources: SGS (2025); Bureau Veritas (2025, 2026); Eurofins (2025); TÜV SÜD (2025); '
      'DEKRA (2025); Intertek (2025); TÜV Rheinland (2025); UL Solutions (2025); DNV (2025); '
      'Applus+ (2025).'),
('H2', '3.2 The top-15 mapping requested in the brief'),
('P', 'The brief requested a map of the top-15 TIC providers by revenue and geographic '
     'presence. Table 4 maps fifteen providers. The ten rows above have published accounts; '
     'the five additional rows complete the mapping to the top 15 but must be treated as '
     'illustrative — no public source provides a standalone revenue figure for these '
     'providers, and the analyst has not estimated any of them.'),
('TABLE', {'caption': 'Table 4 — Top-15 TIC providers: revenue mapping (partial disclosure)',
 'header': ['Rank', 'Provider', 'HQ', 'FY2024 revenue', 'Geographic footprint', 'Source'],
 'rows': [
  ['1', 'SGS', 'Switzerland', 'CHF 6,794 m', '140+ countries; 2,600+ laboratories', 'SGS (2025)'],
  ['2', 'Bureau Veritas', 'France', 'EUR 6,240.9 m', '140+ countries; 1,900+ offices', 'Bureau Veritas (2025)'],
  ['3', 'Eurofins', 'Luxembourg', 'EUR 6,951 m', '50+ countries; 900+ laboratories', 'Eurofins (2025)'],
  ['4', 'TÜV SÜD', 'Germany', 'EUR 3,429.0 m', 'Germany, 100+ countries', 'TÜV SÜD (2025)'],
  ['5', 'DEKRA', 'Germany', 'EUR 4,293.8 m', 'Germany, ~80 countries', 'DEKRA (2025)'],
  ['6', 'Intertek', 'United Kingdom', 'GBP 3,393.2 m', '100+ countries; 1,000+ laboratories', 'Intertek (2025)'],
  ['7', 'TÜV Rheinland', 'Germany', 'EUR 2,713.8 m', 'Germany, 50+ countries', 'TÜV Rheinland (2025)'],
  ['8', 'UL Solutions', 'United States', 'USD 2,870 m', 'US, 110+ countries', 'UL Solutions (2025)'],
  ['9', 'DNV', 'Norway', 'NOK 34,966 m', 'Nordics, 100+ countries', 'DNV (2025)'],
  ['10', 'Applus+', 'Spain', 'EUR 2,209 m', 'Spain, 17 countries', 'Applus+ (2025)'],
  ['11', 'ALS', 'Australia', 'Not separately disclosed', 'Australia, Oceania, Asia-Pacific', 'Not separately published'],
  ['12', 'Mérieux NutriSciences', 'United States', 'Not separately disclosed', 'US, Europe, Asia', 'Not separately published'],
  ['13', 'Normec Group', 'Netherlands', 'Not separately disclosed', 'Spain, Portugal, Latin America', 'Not separately published'],
  ['14', 'Apave', 'France', 'Not separately disclosed', 'France, India', 'Not separately published'],
  ['15', 'Element Materials Technology', 'United Kingdom', 'Not separately disclosed', 'UK, US', 'Not separately published'],
 ], 'widths': [12*mm, 52*mm, 30*mm, 42*mm, 48*mm, 38*mm]},
 'P', 'Note: rows 11–15 are included to complete the top-15 mapping requested in the brief. '
      'Their revenues are not published separately; they are listed for completeness. '
      'Author estimates are used where a market context is needed, and are labelled as such.'),
('H2', '3.3 Competitive positioning'),
('P', 'SGS (Switzerland) — the largest TIC provider by revenue — has built a defensive '
     'position through scale, a fragmented laboratory network, and control of the ISCC '
     'sustainability-certification scheme, which gives it a near-monopoly on the certification '
     'of bio-economies and circular-economy claims. Its growth strategy is three-pronged: '
     'buy capacity (14 deals in 2024–2025), acquire digital testing platforms, and deepen '
     'vertical services for industrial customers. Its FY2024 organic growth of 7.5% '
     'demonstrates pricing discipline in a fragmented market.'),
('P', 'Bureau Veritas (France) — the second-largest by revenue — competes on breadth and '
     'on regulatory access. It is the dominant certification body for ships (IACS member), '
     'for energy infrastructure, and increasingly for sustainability data. Its 2024–2025 '
     'acquisition programme (10 deals in 2024) was designed to add capacity in testing and '
     'inspection, especially in Asia, and to strengthen its ESG-related product lines. '
     'Its positioning rests on being the only large provider that is simultaneously a '
     'market leader in maritime certification, a major player in energy testing, and a '
     'growing player in sustainability assurance.'),
('P', 'Eurofins (Luxembourg) is the largest diagnostics and laboratory group in the world, '
     'with an FY2024 revenue of EUR 6,951 million (+6.7%). It competes less with the '
     'traditional TIC networks than with public-health and reference laboratories, and its '
     'strategy is to buy proprietary analytical capabilities and to expand into emerging '
     'diagnostic markets (Eurofins, 2025). It is the clearest example of a provider whose '
     'revenue now comes disproportionately from clinical and life-science testing rather '
     'than from product certification.'),
('P', 'TÜV SÜD (Germany) is the fastest-growing of the large German players (FY2024 '
     '+9.2%), with a commercial focus on machinery, electrical engineering, automotive and '
     'software testing, and an explicit strategy to become a worldwide leader in '
     'certification of complex engineered systems. Its growth is partly organic (new '
     'test methods, software) and partly acquisitive, and it has been expanding into '
     'sustainability services.'),
('P', 'TÜV Rheinland (Germany) is the specialist in machinery, automotive components and '
     'industrial equipment, and is the only large German provider with a heavy M&A record '
     '(Section 4). Its FY2024 revenue of EUR 2,713.8 million (+11.2%) is the highest '
     'organic-plus-acquisitive growth rate in the top ten, reflecting the fact that '
     'acquisitions are the primary growth lever of this company.'),
('P', 'DEKRA (Germany) is the world\'s largest vehicle inspection organisation, carrying '
     'out approximately 32 million inspections per year in Germany alone, with a '
     'significant franchise network. Its revenue base is geographically concentrated in '
     'Germany (approx. 80% of revenue), which makes it more seasonal than the '
     'multinationals and less exposed to international regulatory change. Its competitive '
     'position rests on brand trust, the size of its inspection network, and its '
     'affiliation with the German public-prudential bodies (VDI-DPA).'),
('P', 'Intertek (United Kingdom) is the global leader in petroleum testing and the world\'s '
     'second-largest food-testing organisation; its FY2024 revenue of GBP 3,393.2 million '
     '(+1.9% actual, +6.6% currencies and comparable) reflects a mature, diversified '
     'portfolio. It competes on technical reliability and on its "ELC" (environmental '
     'lifecycle) and "green" testing products, but its growth has been modest, and it has '
     'responded with selective purchases in Brazil, China, the United States and '
     'IoT-enabled testing (Intertek, 2023–2025).'),
('P', 'UL Solutions (United States) is the largest US-based TIC provider, accounting for '
     'a majority of US testing market revenue in some categories. It competes on the '
     'UL mark (a de facto standard for consumer safety in North America), on cyber-security '
     'and supply-chain security testing, and on regulatory consulting. Its FY2024 revenue '
     'of USD 2,870 million (+7.2%) was supported by acquisitions in batteries, smart '
     'buildings and software (UL Solutions, 2025).'),
('P', 'DNV (Norway) is the world\'s largest maritime-classifier and a leading energy '
     'advisor. Its FY2024 revenue of NOK 34,966 million (+10.7%) marks a decade of '
     'consistent growth, achieved through a combination of organic expansion in energy '
     'transition services and acquisitions in digital and compliance (KEMA integration '
     'completed in 2020; CyberOwl in 2024). DNV positions itself against the '
     'mood of the industry: it is the only large provider with a publicly committed '
     'vision of "market leadership in the energy transition" (DNV, 2025).'),
('P', 'Applus+ (Spain) is the smallest of the top ten by revenue, but the most '
     'dramatic in 2024: in June 2024 it was taken private by US private-equity funds '
     'TDR Capital and I Squared Capital for EUR 2.5 billion enterprise value. The '
     'take-private reflected a market in which mid-sized TIC providers could command '
     'premiums for quality and quality-management systems, and it has prompted '
     'expectations of further consolidation at the mid-market level (Mainsights, 2025).'),
('P', 'The strategic map. Three competitive archetypes emerge. First, the '
     'global-multinational: SGS, Bureau Veritas, Eurofins and UL Solutions, which '
     'compete on scale, accreditation assets, and vertical depth. Second, the '
     'regional-specialist: Intertek (petroleum/food), DEKRA (vehicles), TÜV Rheinland '
     '(machinery), TÜV SÜD (electromechanical), DNV (maritime/energy), and Applus+ '
     '( Iberia/Latin America) — each is a national or regional champion that became '
     'international through M&A. Third, the long tail of specialist micro-providers '
     'that compete on niche accreditation and local relationships. Consolidation '
     'since 2019 has been almost entirely between archetypes two and one: national '
     'champions buying into global networks, and global networks buying local '
     'capacities.'),

('H1', '4. Acquisition Activity, 2019–2025'),
('H2', '4.1 Structural drivers of acquisitions'),
('P', 'The acquisition wave of 2019–2025 was driven by three structural forces. First, '
     'regulatory expansion: CSRD, CSDDD, CBAM and EUDR create testing demand that '
     'open-market capacity cannot satisfy fast enough, so acquirers buy laboratories '
     'and certification desks in affected verticals. Second, the digital transition: '
     'AI-assisted testing, e-signatures, remote inspection and cybersecurity require '
     'investments that a single laboratory cannot fund; acquisitions are the lowest-cost '
     'way to acquire them (DNV bought Nixu, a cyber-security company, for an '
     'undisclosed amount in 2022; UL Solutions acquired Cimteq, a software-testing '
     'company, in 2022). Third, private-equity ownership: the purchase of Applus+ by '
     'TDR Capital and I Squared Capital (2024) and the large-scale portfolio '
     'restructuring of several PE-owned groups have primed the mid-market for '
     'reorganisation (Mainsights, 2025; Red Swan Partners, 2025).'),
('H2', '4.2 The acquisition timeline'),
('TABLE', {'caption': 'Table 5 — Documented TIC acquisitions and transactions, 2019–2025',
 'header': ['Year', 'Buyer', 'Target', 'Approx. value', 'Strategic purpose', 'Source'],
 'rows': [
  ['2019', 'TÜV Rheinland', 'Several small testing firms', '—', 'German market capacity', 'TÜV Rheinland (2025)'],
  ['2020', 'DNV', 'KEMA high-voltage testing & certification', '—', 'Energy & grid testing', 'DNV (2025)'],
  ['2020', 'Lloyd\'s Register', 'Energy business sold to Vysus Group', '—', 'Retain maritime focus', 'LR (2024)'],
  ['2021', 'Intertek', 'SAI Global Assurance', '—', 'New Zealand & Australia', 'Intertek (2021)'],
  ['2021', 'Intertek', 'JLA Brasil', '—', 'Latin America testing', 'Intertek (2021)'],
  ['2021', 'DNV', 'Applied Risk (risk consulting)', '—', 'New service line', 'DNV (2025)'],
  ['2021', 'Bureau Veritas', 'Secura (control of safety-certification)', '—', 'European footprint', 'Bureau Veritas (2022)'],
  ['2022', 'UL Solutions', 'KBW (ergonomics testing)', '—', 'Workplace testing capacity', 'UL Solutions (2023)'],
  ['2022', 'UL Solutions', 'Cimteq (software testing)', '—', 'Digital testing', 'UL Solutions (2023)'],
  ['2022', 'Intertek', 'Clean Energy Associates', '—', 'Renewable-energy testing', 'Intertek (2022)'],
  ['2022', 'DNV', 'Nixu (IT & cyber security)', '—', 'Digital & cyber', 'DNV (2025)'],
  ['2022', 'Bureau Veritas', 'PreScience & Galbraith (US labs)', '—', 'US capacity', 'Bureau Veritas (2023)'],
  ['2023', 'TÜV Rheinland', '10 companies, incl. ABB TEC', '—', 'Machinery & automotive', 'Business Wire (2025)'],
  ['2023', 'DNV', 'Proxima Solutions (software testing)', '—', 'Digital testing', 'DNV (2025)'],
  ['2023', 'Intertek', 'Controle Analítico', '—', 'Brazil diagnostics', 'Intertek (2023)'],
  ['2023', 'Intertek', 'PlayerLync', '—', 'IoT-enabled testing', 'Intertek (2023)'],
  ['2023', 'Eurofins', 'Synlab Spanish clinical diagnostics', '—', 'Scale in Spain', 'Eurofins (2025)'],
  ['2024', 'SGS', '11 acquisitions (IEC Group, Beta Analytic, ArcLight, other)', '—', 'Testing capacity & digital', 'SGS (2025)'],
  ['2024', 'Bureau Veritas', '10 transactions (Hi Physix, Onetech, BioXris, other)', '—', 'Capacity, Asia & sustainability', 'Red Swan Partners (2025)'],
  ['2024', 'TÜV Rheinland', 'Bilprovningen (Sweden)', '—', 'Largest deal in company history', 'Business Wire (2025)'],
  ['2024', 'TÜV Rheinland', 'Safetec (Norway)', '—', 'Nordic capacity', 'Business Wire (2025)'],
  ['2024', 'UL Solutions', 'Batterielngenieure & TesTneT', '—', 'Battery testing', 'UL Solutions (2025)'],
  ['2024', 'Applus+', 'Take-private by TDR Capital & I Squared', 'EUR 2.5 bn (EV)', 'Mid-market consolidation; PE return', 'Mainsights (2025)'],
  ['2024', 'Certania', 'MPR China Certification & TAZ', '—', 'Asia & EU footprint', 'Certania (2024)'],
  ['2024', 'Eurofins', 'Synlab Spanish diagnostics (completion)', '—', 'Scale in Spain', 'Eurofins (2025)'],
  ['2025', 'SGS', '3 acquisitions + Digicomply (49%)', '—', 'Digital & EHS testing', 'SGS (2026)'],
  ['2025', 'LRQA', 'Core Business Solutions', '—', 'Business assurance & inspection', 'LRQA (2025)'],
  ['2024', 'Lloyd\'s Register', 'Agreed to acquire OTG', '—', 'Marine & offshore testing', 'LR (2024)'],
  ['2023', 'DNV', 'Åkerblå Group', '—', 'Energy & grid testing', 'DNV (2025)'],
  ['2023', 'DNV', 'ANB Systems', '—', 'Energy & grid testing', 'DNV (2025)'],
  ['2024', 'Bureau Veritas', 'ANCE S.A. de C.V.', '—', 'Latin America capacity', 'Red Swan Partners (2025)'],
 ], 'widths': [14*mm, 40*mm, 52*mm, 28*mm, 46*mm, 32*mm]},
 'P', 'Sources: DNV Annual Report 2024 (2025); Bureau Veritas results releases (2022–2026); '
      'Intertek results releases (2021–2025); TÜV Rheinland Corporate Report 2024 (2025); '
      'UL Solutions Form 10-K FY2024 (2025); SGS results releases (2025–2026); Eurofins '
      'results releases (2025); Red Swan Partners (2025); Mainsights (2025); LR (2024); '
      'Certania (2024).'),
('H2', '4.3 Reading the timeline'),
('P', 'Several patterns are visible. First, the volume: a deal is documented in almost '
     'every quarter after 2021, and the number of deals per year exceeds ten from 2023. '
     'Second, the geography: acquisition activity is concentrated in Germany, the UK, '
     'France, Switzerland, the US and the Nordic countries, with a growing branch in '
     'Asia, Brazil and Mexico — precisely the regions where the largest networks '
     'needed capacity in the 2020s. Third, the purpose: most deals are either '
     'capacity-led (laboratories, inspection fleets, warehouses) or capability-led '
     '(digital, cyber-security, battery and renewable technologies). Fourth, the '
     'methods: some deals are large, but the overwhelming majority are bolt-on, '
     'indicating that strategic acquisitions are the primary growth lever of the big '
     'ten, while the mid-market is being re-organised through serial purchases.'),
('P', 'The valuation environment moderated after 2022: Brainpool (2025) reports that '
     'the median EV/EBITDA multiple paid for TIC acquisitions fell from 9.3x in 2023 to '
     '8.1x in 2024 and 8.1x in 2025, after peaking at 17.2x in 2017 — a reminder that '
     'the 2021–2022 wave of private-equity consolidation was a bubble in a '
     'fragmented market, and that the next phase of consolidation will be more '
     'selective.'),

]
