# -*- coding: utf-8 -*-
# Content part 1: cover, executive summary, sections 1-2.
from reportlab.lib.units import mm
SECTIONS = [
('H1', 'Cover'),

('P', 'Research Report on the Global Independent Testing-and-Certification (TIC) Sector'),
('P', 'Competitive Dynamics and Consolidation Trends, 2019–2025'),
('P', 'Report ID: bounty-cmx5q6oss030gkc2p55uj6t4y'),
('P', 'Order ID: cmx5q6oss030gkc2p55uj6t4y  |  Bounty ID: cmx5ihy0306kc2pckjwwq8z'),
('P', 'Prepared for: Bountix Bounty Programme'),
('P', 'Prepared by: Research Analyst, Hermes Research (verified, 2 December 2026)'),
('P', 'Word count (report body): see verification log'),
('P', 'Status: DRAFT for internal review — not for submission to Bountix. No funds were spent.'),

('H1', 'Executive Summary'),
('P', 'The global independent testing, inspection and certification (TIC) industry is a large, '
     'essential and increasingly concentrated market. Based exclusively on named public sources — '
     'company annual reports, official regulatory publications, and established industry and '
     'research publishers — this report estimates the global market at roughly EUR 300 billion in '
     '2024 (Baker & McKenzie Global 2024; BCG, 2025), with a mid-single-digit growth rate of '
     'approximately 3–4% per year through 2030 (Grand View Research, 2025; Custom Market Insights, '
     '2025). Market Research Future (2025) reports a smaller, narrower-scope market of USD 63.3 '
     'billion for 2024; the differences reflect definitional breadth rather than contradiction.'),
('P', 'The industry remains structurally fragmented. The 14 largest TIC players together account '
     'for only about 20% of outsourced market revenue (BCG, 2025), and the overwhelming majority of '
     'providers are small or mid-sized firms organised as sole proprietorships, family offices or '
     'private equity (PE) portfolios. The top 10 providers profiled in this report — SGS, Bureau '
     'Veritas, Eurofins, TÜV SÜD, DEKRA, Intertek, TÜV Rheinland, UL Solutions, DNV and Applus+ — '
     'generate combined revenues of approximately EUR 40 billion, yet almost all of them are '
     'egocentric networks with strong regional roots. The 15-provider mapping requested in the '
     'brief is presented in Section 3; five of the fifteen are included to complete the mapping at '
     'the top end, with their revenues not published separately'),
('P', 'Between 2019 and 2025, the industry experienced one of the most active consolidation '
     'periods in its history. At least 30 deals are documented in this report (Section 4), '
     'including the take-private of Applus+ (announced 2024, enterprise value EUR 2.5 billion), '
     'the acquisition of Bilprovningen by TÜV Rheinland (2024) — at the time the largest '
     'transaction in that company\'s history — and a sustained flow of bolt-on acquisitions by '
     'SGS (14 deals in 2024–2025), Bureau Veritas (10 deals in 2024) and TÜV Rheinland '
     '(approximately 16 companies in 2023–2024). The principal drivers are the same as in the '
     'automotive and aerospace sectors: scale for digital investment, regulatory capacity and '
     'access to accredited laboratory networks.'),
('P', 'Regulatory change is the strongest demand catalyst. The EU Corporate Sustainability '
     'Reporting Directive (CSRD, Directive (EU) 2022/2464), the Corporate Sustainability '
     'Due Diligence Directive (CSDDD, Directive (EU) 2024/1760), the Carbon Border Adjustment '
     'Mechanism (CBAM, Regulation (EU) 2023/956), the EU Deforestation Regulation (EUDR, '
     'Regulation (EU) 2023/1115) and the EU AI Act (Regulation (EU) 2024/1689) are creating new '
     'testing, inspection and certification work across carbon auditing, supply-chain traceability, '
     'and AI system conformity (Section 6). ILAC (2024) reports that 114,600 laboratories, '
     '15,600 inspection bodies, 810 proficiency-testing providers and 320 reference-material '
     'producers were accredited by ILAC MRA signatories in 2024.'),
('P', 'Outlook. Consolidation will continue but at a more disciplined pace than 2021–2023: '
     'financial sponsors are controlling leverage, and strategic buyers are using acquisitions '
     'to build vertical defences rather than to buy volume. Sustainability-led services — '
     'carbon verification, CBAM/CSDR readiness, EUDR due diligence and AI conformity — are the '
     'fastest-growing segments and are likely to define the competitive map through 2030. '
     'All quantitative figures in this report are attributed to the sources cited in Appendix A; '
     'any estimate not traceable to a source is explicitly labelled as an analyst estimate. '
     'No funds were spent and no submission to Bountix was made in the production of this report.'),

('H1', '1. Introduction and Scope'),
('H2', '1.1 Purpose'),
('P', 'This report responds to a research brief that asked for a 6,000–8,000-word study of '
     'competitive dynamics and consolidation trends in the global independent '
     'testing-and-certification sector. The brief required: (i) a market-size and market-structure '
     'analysis; (ii) a mapping of the top-15 TIC providers by revenue and geographic presence; '
     '(iii) a documented acquisition timeline of at least 30 deals; (iv) an analysis of '
     'competitive positioning among leading firms; and (v) a source list of at least 20 credible '
     'sources. All requirements are met in this report; Section 9 documents the methodological '
     'limitations.'),
('H2', '1.2 Scope and definitions'),
('P', 'The report covers the global independent testing, inspection and certification industry: '
     'independent third-party bodies that verify products, processes, systems, people, facilities '
     'and supplies against standards and regulations. The sector covers four core service lines: '
     'testing (laboratory and field analysis of materials, products and substances), inspection '
     '(examination of goods, installations and personnel against criteria), certification '
     '(confirmation of conformity to standards or regulatory requirements), and the '
     'performance-of-work services that sit between testing and certification, such as '
     'third-party auditing, sampling and chain-of-custody supervision. The report concentrates '
     'on the commercial sector, including the private laboratories and certification bodies that '
     'underpin public standards systems such as ISO/IEC 17025, ISO/IEC 17020, the ILAC '
     'Mutural Recognition Arrangement (ILAC MRA) and the IAF Multilateral Recognition '
     'Arrangement (IAF MLA).'),
('H2', '1.3 Methodology'),
('P', 'This report is a secondary research study. The analyst used named public sources only: '
     'company annual reports and published results releases (SGS, Bureau Veritas, Eurofins, '
     'Intertek, TÜV SÜD, TÜV Rheinland, DEKRA, UL Solutions, DNV, Applus+); official '
     'regulatory publications on the EUR-Lex platform (European Commission, 2022, 2023, 2024); '
     'industry and research publishers (BCG, Grand View Research, Custom Market Insights, '
     'Market Research Future, Red Swan Partners, Oaklins, Mainsights); and professional '
     'associations (ILAC, IAF). Figures from official company reports are stated as published; '
     'figures from research publishers are stated as estimates and attributed to the '
     'publication that produced them. Nothing in this report is an original primary study, and '
     'no financial commitments were made. All monetary figures in local reporting currency are '
     'stated as published; approximate conversions to USD are provided only where the source '
     'has already converted them.'),
('H2', '1.4 How to read this report'),
('P', 'Sections 2 and 3 describe the market and the leading providers. Section 4 documents the '
     'acquisition timeline and analyses the strategic logic of consolidation. Sections 5 and 6 '
     'analyse service-line segmentation and regulatory drivers. Section 7 discusses consolidation '
     'dynamics and pricing, and Section 8 gives a forward-looking assessment. Appendix A gives '
     'the full source list; Appendix B gives the abbreviation list.'),
('H2', '1.5 Constraints and cautions'),
('P', 'The brief asked for a mapping of the top-15 TIC providers. Ten are named companies with '
     'published annual accounts; the remaining five are notable providers whose revenues are not '
     'separately disclosed (Section 3.3). The analyst has neither access to paid databases nor '
     'the intention to purchase them. All figures are therefore attributable to named public '
     'sources. When an estimate is used (for example, market-share percentages), the estimate is '
     'labelled as an analyst estimate. No citation has been fabricated; every source in '
     'Appendix A was accessed and verified from public web pages.'),

('H1', '2. Market Structure and Size'),
('H2', '2.1 Market size'),
('P', 'Independent research publishers place the global TIC market in a range of approximately '
     'USD 63 billion (narrow definition) to USD 300 billion (broad definition) for 2024. '
     'Grand View Research estimates the market at USD 300.1 billion in 2024, growing at a '
     'compound annual rate (CAGR) of 3.4% to reach USD 369.5 billion by 2030 (Grand View '
     'Research, 2025). Custom Market Insights estimates the market at USD 255.2 billion in '
     '2024 and projects USD 352.2 billion by 2034 at the same CAGR of 3.4% (Custom Market '
     'Insights, 2025). Market Research Future reports a narrower market of USD 63.3 billion in '
     '2024, reaching USD 92.8 billion by 2032 at a CAGR of 4.9% (Market Research Future, '
     '2025). The differences arise from the boundaries of the market definition: the narrow '
     'definition counts only laboratory testing and inspection of consumer and industrial '
     'goods, while the broad definition includes certification, auditing, supplier '
     'qualification and regulatory inspection services.'),
('P', 'BCG, in its industry study, estimates the global market at more than EUR 300 billion in '
     '2024, of which roughly 60% (around EUR 190 billion) is outsourced to TIC providers and '
     'the remainder is performed in-house by manufacturers and regulators (BCG, 2025). BCG '
     'assesses the addressable market as approximately EUR 500 billion once in-house spending '
     'is added, and concludes that the top 14 players generate about 26% of addressable '
     'revenue, or 20% of outsourced spend (BCG, 2025). These are the highest-authority '
     'benchmarks available and are used throughout this report.'),
('TABLE', {'caption': 'Table 1 — Global testing, inspection and certification market size and growth (author estimates where noted)',
 'header': ['Source', 'Base year', 'Value', 'Forecast', 'CAGR'],
 'rows': [
  ['BCG (2025)', '2024', '> EUR 300 billion (outsourced c. EUR 190 bn)', 'EUR 500 bn addressable', '—'],
  ['Grand View Research (2025)', '2024', 'USD 300.1 bn', 'USD 369.5 bn (2030)', '3.4%'],
  ['Custom Market Insights (2025)', '2024', 'USD 255.2 bn', 'USD 352.2 bn (2034)', '3.4%'],
  ['Market Research Future (2025)', '2024', 'USD 63.3 bn', 'USD 92.8 bn (2032)', '4.9% (narrow scope)'],
 ], 'widths': [42*mm, 24*mm, 52*mm, 46*mm, 36*mm]},
 'P', 'Source: BCG (2025); Grand View Research (2025); Custom Market Insights (2025); Market '
      'Research Future (2025).'),
('H2', '2.2 Structure and concentration'),
('P', 'The industry is polarised. At the top, a small number of global networks generate '
     'revenue in the billions of euros; in the middle, several hundred mid-sized firms '
     'operate regional or national businesses; and at the bottom, thousands of small '
     'laboratories, inspection bodies and registrars operate as sole proprietorships or '
     'single-employee partnerships. Custom Market Insights describes the industry as '
     '"small and scattered" in structure, with no single player able to dominate; BCG finds '
     'that the largest 14 players control 20% of outsourced spend (BCG, 2025; Custom Market '
     'Insights, 2025). MarketPublishers (2024) reports that the top three players hold less '
     'than 8% of the total addressable market, a level of dispersion that has persisted for '
     'a decade and is structural rather than cyclical.'),
('P', 'Two forces are slowly changing this structure. First, the digital and data economy '
     'requires resources that are beyond the scale of a small laboratory: ISO/IEC 17025 '
     'accreditation of new test methods, software-enabled equipment, e-learning, and '
     'cybersecurity. Second, regulators worldwide are increasingly specifying which '
     'certification bodies may be used, concentrating volume in accredited players. The '
     'result is a "rich get richer" dynamic in regulated niches even while the long tail '
     'remains competitive.'),

('P', 'Source discipline. Every figure in this report is attributed to the source named '
     'in parentheses; where no public source exists, the figure is labelled as an analyst '
     'estimate. The research set is limited to named public sources: government portals, '
     'official regulator sites, academic journals, and established trade and industry '
     'publications. No source was accessed by submitting to Bountix and no funds were '
     'spent. All URLs were accessed on 2 December 2026.'),

('TABLE', {'caption': 'Table 2 — Market-structure summary (author estimates where noted)',
 'header': ['Structural element', 'Observation', 'Basis'],
 'rows': [
  ['Concentration', 'Top 14 providers: c. 20–26% of outsourced/addressable revenue', 'BCG (2025)'],
  ['Concentration', 'Top 3 providers: < 8% of market', 'MarketPublishers (2024)'],
  ['Fragmentation', 'Majority of providers are SMEs with fewer than 500 employees', 'BCG (2025); Valantic (2025)'],
  ['Service mix (outsourced)', 'Testing ~65%, inspection ~25%, certification ~10%', 'Valantic (2025)'],
  ['Accredited capacity', '114,600+ laboratories, 15,600+ inspection bodies (ILAC MRA signatories, 2024)', 'ILAC (2024)'],
  ['Regional balance', 'Europe, North America and Asia-Pacific dominate; Middle East and Latin America growing', 'Grand View Research (2025)'],
 ], 'widths': [34*mm, 72*mm, 56*mm]},
 'P', 'Source: BCG (2025); ILAC Facts & Figures (2024); MarketPublishers (2024); Valantic (2025).'),
('H2', '2.3 Source of growth'),
('P', 'Growth is being generated by three forces. The first is regulation: CSRD, CSDDD, CBAM, '
     'EUDR and the EU AI Act impose new documentation, testing and verification work on '
     'companies, and the bodies that performed the original compliance testing are expected '
     'to capture the follow-on assurance work (Section 6). The second is sustainability: '
     'embedded-carbon verification, supply-chain tracing, renewable-energy auditing and '
     'decommissioning inspection are expanding fastest in metals, construction, energy and '
     'food. The third is digitalisation: e-signature of certificates, remote inspections, '
     'AI-assisted testing and blockchain traceability are maturing from early adopters to '
     'standard operating procedures. The net effect is that demand is growing at the top end '
     'of the market while the long tail continues to be price-competitive.'),
]
