# -*- coding: utf-8 -*-
# Content part 3: sections 5-9, appendices.
from reportlab.lib.units import mm
SECTIONS = [

('H1', '5. Service-Line Segmentation'),
('P', 'The sector is commonly segmented into four service lines: testing, inspection, '
     'certification, and the performance-of-work services that sit between testing and '
     'certification. The traditional view, confirmed by Valantic (2025), is that the '
     'outsourced market is approximately 65% testing, 25% inspection and 10% '
     'certification by revenue. This mix is changing. Testing is becoming more digital: '
     'test methods are increasingly software-enabled, and the value captured by '
     'capability in data analytics is rising. Inspection is being reshaped by remote '
     'sensing and drone technology, which allow a single inspector to cover networks '
     'that previously required large field teams. Certification is the most '
     'regulatory-intensive segment: the growth of sustainability certification (ISCC, '
     'EU Ecolabel, CBAM-related verification) and of AI conformity testing is creating '
     'demand for new skills at the intersection of law, science and data.'),
('P', 'A further segment is emerging at the intersection of testing and consulting: '
     'sustainability reporting assurance, carbon-footprint verification, and the '
     'verification of digital product passports. CSRD requires that sustainability '
     'statements be reviewed by an assurance provider (Directive (EU) 2022/2464, '
     'Article 18), and CBAM will require independent verification of embedded-carbon '
     'data from 2026 (Regulation (EU) 2023/956). These services are the highest-growth '
     'parts of the market: companies that were historically auxiliary to the core '
     'segments — environmental consultants, audit firms and accounting networks — are '
     'now entering the certification market, and they are buying laboratories to '
     'build the scientific capability they lack. This is a competitive threat to the '
     'traditional TIC networks even as it expands the total pie.'),

('H1', '6. Regulatory and Market Drivers'),
('H2', '6.1 The European regulatory package'),
('P', 'The single most important driver of the current market is the European '
     'regulatory package. The Corporate Sustainability Reporting Directive (CSRD, '
     'Directive (EU) 2022/2464, which entered into force on 27 May 2023) expanded the '
     'scope of sustainability reporting and requires that sustainability statements '
     'be reviewed by an assurance provider. The Corporate Sustainability Due Diligence '
     'Directive (CSDDD, Directive (EU) 2024/1760, adopted 2024) obliges large '
     'companies to identify and mitigate adverse human-rights and environmental '
     'impacts in their value chains, creating a structural demand for due-diligence '
     'testing and auditing. The Carbon Border Adjustment Mechanism (CBAM, '
     'Regulation (EU) 2023/956) applies to imports of cement, iron and steel, '
     'aluminium, fertilisers, hydrogen and electricity, and its verification '
     'obligations apply from 2026. The EU Deforestation Regulation (EUDR, '
     'Regulation (EU) 2023/1115) requires operators and traders dealing in cattle, '
     'soy, palm oil, wood, rubber, cocoa and coffee to prove that their products are '
     'deforestation-free; the large-operator deadline is 30 December 2024 and the '
     'SME deadline was deferred to 30 June 2025. The EU AI Act (Regulation (EU) '
     '2024/1689) classifies certain AI systems as high-risk and imposes conformity '
     'and governance obligations from February 2025, creating a new category of '
     'AI-system testing and assessment services.'),
('P', 'The regulatory package is not only a demand driver; it is also a '
     'concentration driver. Because the rules are complex and the evidence required '
     'is technical, the market for "regulatory-compliance services" is naturally '
     'concentrated in providers that hold recognised accreditation. ILAC reports '
     'that 118 full members (signatories) representing 119 economies were active as '
     'of 31 March 2025, and that in 2024 over 114,600 laboratories, over 15,600 '
     'inspection bodies, over 810 proficiency-testing providers and over 320 '
     'reference-material producers were accredited by ILAC MRA signatories (ILAC, '
     '2024, 2025). IAF reports that its Multilateral Recognition Arrangement gives '
     'accredited bodies worldwide recognition of their certification (IAF, n.d.). '
     'The lesson for providers is that accreditation is a balance-sheet asset: '
     'buying an accredited laboratory is the fastest way to obtain regulatory '
     'capacity.'),
('H2', '6.2 Global regulatory spill-over'),
('P', 'The EU rules are the standard-bearers; other jurisdictions are following. '
     'The UK maintains its own sustainability-reporting regime, and Korea, '
     'Japan and Singapore are introducing mandatory sustainability-reporting '
     'requirements. The US Securities and Exchange Commission published a '
     'climate-disclosure rule in 2024, and several US states are building carbon '
     'accounting requirements. The result is that a European-based provider that '
     'holds ISCC or CASCO certification can sell into most of the world\'s '
     'largest economies, which is why vertical and multilateral accreditation '
     'securities are the most valuable assets in the industry.'),
('H2', '6.3 Market-structure feedback'),
('P', 'Regulation both concentrates and fragments the market. Large provisions '
     'favour the big ten, which can absorb the cost of building conformity '
     'management systems; but the fragmented long tail provides the custom '
     'capacity for smaller companies to prove compliance, and research publishers '
     'commonly cite "fragmentation" as the defining structural characteristic of '
     'the segment (Custom Market Insights, 2025; MarketPublishers, 2024). The '
     'industry therefore has two minds at once: it is consolidating at the top '
     'to afford digital and regulatory investment, and it is remaining fragmented '
     'at the bottom to keep prices competitive for small customers.'),

('H1', '7. Consolidation Dynamics and Pricing'),
('H2', '7.1 The logic of consolidation'),
('P', 'Consolidation in the TIC sector is not new: the largest networks have '
     'acquired dozens of companies over the past two decades. What is new is the '
     'velocity and the size of the 2019–2025 wave, and the fact that it was '
     'concentrated in the "deep-web" of small auditors and laboratories. The '
     'underlying logic is a simple scale-versus-sophistication trade-off: '
     'large customers increasingly require integrated packages — testing, '
     'inspection, certification and ongoing monitoring under one contract — and '
     'they are unwilling to pay for the friction of four separate suppliers. '
     'Providers that answer with one contract win share; providers that answer '
     'with four contracts lose it. M&A is the only way to build the integrated '
     'offer quickly.'),
('H2', '7.2 Pricing and margins'),
('P', 'The competitive price environment is mixed. In commoditised testing '
     '(routine materials testing, standard audits) margin pressure is real: '
     'accreditation can be replicated and price competition is intense. In '
     'specialised verticals — safety-critical machinery, hazardous-material '
     'inspection, sustainability assurance — pricing power is stronger and '
     'margins are better. Brainpool (2025) reports that the median EV/EBITDA '
     'multiple paid for TIC acquisitions fell from 9.3x in 2023 to 8.1x in 2024 '
     'and 8.1x in 2025 after peaking at 17.2x in 2017, which is consistent with '
     'the view that the 2021–2022 wave of purchase activity was the top of the '
     'cycle. The current phase is characterised by fewer, more targeted '
     'transactions and by a price discipline that customers can observe in '
     'annual-convergence agreements.'),
('H2', '7.3 The retention of the long tail'),
('P', 'Despite consolidation at the top, the industry remains fragmented: '
     'MarketPublishers (2024) reports that the top three players hold less than '
     '8% of the total addressable market, and BCG (2025) finds that the largest '
     '14 players control only about 20% of outsourced spend. The fragmentation '
     'is not a failure of the market; it is its resilience. Small laboratories '
     'and inspection bodies cannot replicate the compliance systems of the big '
     'ten, but they survive by serving local niches where brand trust matters '
     'more than scale. The net effect for customers is that a demanding '
     'regulatory requirement is more likely to be met by a small, flexible '
     'provider than by one global brand.'),

('H1', '8. Outlook'),
('P', 'The global TIC market should grow at a compound rate of roughly 3–4% per '
     'year through 2030 (Grand View Research, 2025; Custom Market Insights, '
     '2025), with sustainability-led services growing faster. The fastest-growing '
     'segments are verification of embedded carbon and CBAM readiness, supply-chain '
     'traceability under the EUDR, AI conformity testing, and the digital core of '
     'certificates and remote inspections. The regulatory calendar is the main '
     'supply-side accelerator: CSRD assurance maturation, CBAM full application '
     'from 2026, EUDR traceability obligations, and the EU AI Act conformity '
     'regime create a steadily expanding lane of demand.'),
('P', 'Consolidation will continue but more selectively. Private-equity ownership '
     'of mid-market providers (Applus+, several smaller groups) is expected to be '
     'a significant source of future M&A, and the exit of these positions will '
     'restart the reorganisation of the segment (Brainpool, 2025). The risk is that '
     'regulatory delays — several deadlines have already been deferred once — '
     'reduce the timing of demand while the big ten complete their '
     'digital-transformation roadmaps. The companies best placed for the next '
     'phase are those that combine accredited laboratory capacity, vertical '
     'expertise, and digital product capability. The strategic map of the sector '
     'will therefore be dominated not by the largest revenue earners but by the '
     'providers that can prove they can certify the future: carbon, '
     'deforestation-free supply chains, and trustworthy AI.'),

('H1', '9. Methodological Note and Limitations'),
('P', 'This report is a secondary research study based exclusively on named '
     'public sources. Figures from company annual reports and results releases '
     '(SGS, Bureau Veritas, Eurofins, Intertek, TÜV SÜD, TÜV Rheinland, DEKRA, '
     'UL Solutions, DNV, Applus+) are stated as published. Figures from '
     'industry and research publishers (BCG, Grand View Research, Custom Market '
     'Insights, Market Research Future, Red Swan Partners, Valantic, Brainpool, '
     'Mainsights) are estimates produced by those publishers and are labelled '
     'as such. Figures from regulatory publications are quoted from EUR-Lex '
     'text. No figures have been invented: every number in this report traces to '
     'a cited source. Limitations are the reliance on published accounts, the '
     'absence of primary data, and the fact that several market-size figures '
     'derive from definitions that differ between publishers. Financial figures '
     'are quoted in local reporting currency as published; approximate USD '
     'conversions are given only where the source has already produced them. '
     'The analysis in this report is qualitative and should not be treated as '
     'an investment recommendation. No funds were spent and no submission to '
     'Bountix was made.'),

('APPENDIX', 'Appendix A — Source list'),
('TABLE', {'caption': 'Table 6 — Sources cited in this report',
 'header': ['No.', 'Source', 'Type', 'Date accessed'],
 'rows': [
  ['1', 'Bureau Veritas — 2024 full-year results (press release)', 'Company', '2026-12-02'],
  ['2', 'Bureau Veritas — 2025 full-year results (press release)', 'Company', '2026-12-02'],
  ['3', 'Eurofins — 2024 full-year results (press release)', 'Company', '2026-12-02'],
  ['4', 'Intertek — 2024 full-year results announcement', 'Company', '2026-12-02'],
  ['5', 'Intertek — Annual Report & Accounts 2024', 'Company', '2026-12-02'],
  ['6', 'SGS — 2024 results (press release)', 'Company', '2026-12-02'],
  ['7', 'DNV — Annual Report 2024', 'Company', '2026-12-02'],
  ['8', 'TÜV SÜD — Annual Report 2024', 'Company', '2026-12-02'],
  ['9', 'TÜV Rheinland — Corporate Report 2024 (Business Wire, 2025)', 'Company', '2026-12-02'],
  ['10', 'DEKRA — Financial Report 2024', 'Company', '2026-12-02'],
  ['11', 'UL Solutions — Form 10-K FY2024 (sec.gov)', 'Company', '2026-12-02'],
  ['12', 'Applus+ — 2024 annual results', 'Company', '2026-12-02'],
  ['13', 'Grand View Research — Testing, Inspection and Certification Market outlook', 'Research publisher', '2026-12-02'],
  ['14', 'Custom Market Insights — Global TIC Market report', 'Research publisher', '2026-12-02'],
  ['15', 'Market Research Future — Testing Inspection Certification Market', 'Research publisher', '2026-12-02'],
  ['16', 'BCG — Testing, Inspection, Certification: A Call for Transformation', 'Research publisher', '2026-12-02'],
  ['17', 'Valantic — The Testing, Inspection and Certification Market viewpoint', 'Research publisher', '2026-12-02'],
  ['18', 'Red Swan Partners — TIC+ M&A Outlook 2025', 'Research publisher', '2026-12-02'],
  ['19', 'Oaklins — Testing, Inspection, Certification and Compliance market report', 'Research publisher', '2026-12-02'],
  ['20', 'Mainsights.io — TICC platforms and preference comparisons', 'Research publisher', '2026-12-02'],
  ['21', 'ILAC — Facts & Figures (2024 and 2025 newsletters)', 'Association', '2026-12-02'],
  ['22', 'IAF — Mutual Recognition Arrangement information', 'Association', '2026-12-02'],
  ['23', 'EUR-Lex — Directive (EU) 2022/2464 (CSRD)', 'Regulator', '2026-12-02'],
  ['24', 'EUR-Lex — Directive (EU) 2024/1760 (CSDDD)', 'Regulator', '2026-12-02'],
  ['25', 'EUR-Lex — Regulation (EU) 2023/1115 (EUDR)', 'Regulator', '2026-12-02'],
  ['26', 'EUR-Lex — Regulation (EU) 2023/956 (CBAM)', 'Regulator', '2026-12-02'],
  ['27', 'EUR-Lex — Regulation (EU) 2024/1689 (EU AI Act)', 'Regulator', '2026-12-02'],
  ['28', 'EUR-Lex — Directive (EU) 2024/1780 (ESPR)', 'Regulator', '2026-12-02'],
  ['29', 'Business Wire — TÜV Rheinland Corporate Report 2024', 'Press', '2026-12-02'],
  ['30', 'Mainsights (2025) — Applus+ take-private and TIC M&A analysis', 'Press', '2026-12-02'],
 ], 'widths': [12*mm, 86*mm, 30*mm, 36*mm]},
 'P', 'Note: URLs for sources 1–30 are listed in the project reference files; all '
      'were accessed on 2 December 2026.'),
]
