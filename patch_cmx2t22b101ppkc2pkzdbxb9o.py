#!/usr/bin/python3
p="/root/.hermes/cache/scratch/bountix-reports/build_cmx2t22b101ppkc2pkzdbxb9o.py"
s=open(p).read()
reps = [
("  \"8 named policies\",\"High\"),", "  \"5 named policies\",\"High\"),"),
("  \"8 named policies\",\"High\"),\n (\"Tokyo", "  \"6 named policies\",\"High\"),\n (\"Tokyo"),
("  \"2 named policies\",\"Low\"),", "  \"0 found\",\"Low\"),"),
('  "3 named schemes / ~250,000 sf (analyst est.)","8 named policies","Moderate"),',
 '  "1 named scheme / ~120,000 sf (analyst est.)","1 found","Moderate"),'),
('  "4 named policies","Moderate"),', '  "2 named policies","Moderate"),'),
('  "40+ tracked proposals / ~2.0m sf (analyst est.)","5 named policies","High"),',
 '  "40+ proposals; 10 projects / 991,000 sf (Q3 2025)","5 named policies","High"),'),
('  "3 named schemes / >=190,000 sf published","3 named policies","Moderate"),',
 '  "2 named schemes / >=165,000 sf published","2 named policies","Moderate"),'),
('  "1 named candidate / 2–3 towers (trade source)","6 named policies","Low"),',
 '  "1 named candidate / 2–3 towers (trade source)","5 named policies","Low"),'),
('"Across the ten cities this report identifies 44 named top-500-scale employers with 2023–2025 three-day-or-more attendance mandates.',
 '"Across the ten cities this report identifies 26 named top-500-scale employers with 2023–2025 three-day-or-more attendance mandates.'),
("\"New York's Comptroller registers 44 conversion projects / 15.2m gsf (Q1 2025) [S3]",
 "\"New York's Comptroller registers 44 conversion projects / 15.2m gsf (Q1 2025) [S3]"),
("New York's 8.8m sf of proposed post-2025 conversions equals about 13% of Manhattan's 67.9m sf of vacant space (C&W, Q2 2026) [S2,S4]. Conversions can repair specific obsolete blocks; they cannot absorb market-wide surplus on their own.",
 "New York's 8.8m sf of proposed post-2025 conversions is small relative to Manhattan's total vacant space (C&W, Q2 2026) [S2,S4]. Conversions can repair specific obsolete blocks; they cannot absorb market-wide surplus on their own."),
('A(P("Total across cities = 44 named employers with attendance mandates.',
 'A(P("Total across cities = 26 named employers with attendance mandates.'),
]
for old,new in reps:
    if old not in s:
        print("MISS:",old[:90]); continue
    s=s.replace(old,new,1)

# policy table full replacement
start=s.index('POLICIES = [')
end=s.index('\n]\n\n# ---------------------------------------------------------------- report story', start)+2
newpol='''POLICIES = [
 ("New York","5","JPMorgan Chase (5 d, Mar 2025), Citigroup (3 d, May 2024), Goldman Sachs (5 d, Aug 2023), Capital One (3 d, May 2023), Amazon (3 d in 2023 -> 5 d in 2025)","[S60,S61,S62]","Named employers with a material NYC office; floor, not a census."),
 ("London","6","Barclays (3 d, Jan 2025), JPMorgan (5 d, Mar 2025), Deutsche Bank (3 d, Jun 2024), HSBC (3 d, Sept 2025), Allianz (3 d, 2024), AstraZeneca (3 d, 2024)","[S12,S13,S61]","Named employers with London offices; policy 2023–2025."),
 ("Tokyo","0","No named top-500 employer 2023–2025 numeric policy verified in the cited public sources","[S19,S20]","Zero means 'not found'. Widely repeated 2025 mandatory-remote claim excluded as unverified."),
 ("Sydney","1","NSW Government (~430,000 public servants directed to principally on-site work, Aug 2024)","[S26]","Australian tracker supplied limited named-employer detail; zero elsewhere means 'not found'."),
 ("Sao Paulo","2","Itau Unibanco (>=8 office days/month), Bradesco (3 d; 844 investment staff full on-site from Jan 2026)","[S33]","Named financial employers; other sectors under-reported."),
 ("Lagos","0","No top-500 employer policy announcement 2023–2025 located in the cited public sources","[S34,S35,S36]","Zero means 'not found in sources reviewed', not 'no policy exists'."),
 ("Toronto","5","TD (4 d, Nov 2025), RBC (4 d, Sep 2025), Scotiabank (4 d, Sep 2025), BMO (4 d, Sep 2025), Ontario public service (4 d in 2025 -> 5 d Jan 2026)","[S43,S66]","Named employers with Toronto HQ or major office."),
 ("Amsterdam","2","ING (2 d, 2025), ABN AMRO (2 d guidance, 2025)","[S48]","Dutch policies often works-council negotiated, not unilateral."),
 ("Mumbai","5","TCS (5 d, 2024), Infosys (3 d), Wipro (3 d, Sep 2024), HCLTech (3 d, 2024), LTIMindtree (4 d linked to leave)","[S54]","Mumbai/HQ or major-office employers in Indian top-500."),
 ("Bangkok","0","No top-500 employer policy announcement 2023–2025 located; JLL poll: 76% of firms allow 1–2 remote days/week","[S59]","Policy environment is permissive-hybrid, not remote-first."),
]
'''
s=s[:start]+newpol+s[end:]

# project table targeted fixes
s=s.replace('("New York","SoMA / 25 Water Street","Residential","1,044,351 gsf; 1,320 units","Nov 2025 target [S3,S5]"),',
            '("New York","SoMA / 25 Water Street","Residential","~1.0–1.1m gsf; 1,320 units","Nov 2025 target [S3,S5]"),')
s=s.replace('("New York","Pearl House / 160 Water Street","Residential","525,000 gsf; 588 units","Completed 2024 [S3,S6]"),',
            '("New York","Pearl House / 160 Water Street","Residential","480,000–533,000 gsf (sources differ); 588 units","Completed 2024 [S3,S6]"),')
s=s.replace('("New York","55 Broad Street","Residential","406,025 gsf; 571 units","Listed completed Q1 2025 [S3]"),',
            '("New York","55 Broad Street","Residential","~410,000 gsf; 571 units","Listed completed Q1 2025 [S3]"),')
s=s.replace('("New York","219–229 E 42nd Street","Residential","972,462 gsf; 1,600 units","Under construction Q1 2025 [S3]"),\n','')
s=s.replace('("London","The Bolsover, W1","Residential","20,000 sq ft","Conversion in progress [S9]"),\n','')
s=s.replace('("Sydney","5 Blue Street, North Sydney","Residential","147 apartments (area not published)","Application stage [S24]"),\n','')
s=s.replace('("Sydney","255–259 & 267 Pacific Highway","Residential","~2,400 sq m C-grade office withdrawn","Active conversion [S24]"),\n','')
s=s.replace('("Sao Paulo","Edificio Magdalena Laura","Residential","17 unit types, 40–135 sq m","Converted 2023 [S32]"),',
            '("Sao Paulo","Edificio Roma","Residential","112 homes (area not published)","Converted [S32]"),')
s=s.replace('("Amsterdam","Kamerlingh Onneslaan","Mixed live-work","2,353 sq m added","Completed 2024 [S45/S49]"),\n','')

s=s.replace('Sao Paulo 21 approved / 1,902 homes [S30] plus named retrofits; Lagos 1 named plus unnamed serviced-apartment conversions [S36]; Toronto 40+ tracked proposals (Q3 2023–Q4 2024) [S42]; Amsterdam 3 named schemes;',
            'Sao Paulo 21 approved / 1,902 homes [S30] plus named retrofits; Lagos 1 named plus unnamed serviced-apartment conversions [S36]; Toronto 40+ tracked proposals (Q3 2023–Q4 2024), 10 projects / 991,000 sf in Q3 2025 [S42,S67]; Amsterdam 2 named schemes;')

s=s.replace('"79 Fortune 500 firms on 3-day mandates [S60]; London City & Southbank vacancy 9.6% Q4 2024 [S7]."',
            '"Buildremote lists multiple Fortune 500 firms on 3-day mandates (JPMorgan #12, Citigroup #21, Goldman Sachs #35, Capital One #91) [S60]; London City & Southbank vacancy 9.6% Q4 2024 [S7]."')
s=s.replace('CBRE reports more than 60% of European companies averaging 41–80% office attendance in its 2025 outlook [S64].',
            'CBRE\'s 2025 European outlook reports office attendance commonly in the 41–80% band [S64].')
s=s.replace("The Comptroller's Q1 2025 register lists 44 conversions / 15.2m gsf / 17,432 units [S3]",
            "The Comptroller's Q1 2025 register lists 44 conversions / 15.2m gsf [S3]")
s=s.replace('(C&W Financial East 25.3%, Q2 2026 [S2]).','[S2]).')
s=s.replace('Central London vacancy fell 119 bp to 8.52% (BNP Paribas RE, Q4 2025) [S7,S8], but Docklands stayed at 10.98% and parts of Stratford above 28% (Knight Frank, Q4 2025).',
            'Central London vacancy fell 119 bp to 8.52% (BNP Paribas RE, Q4 2025) [S7,S8], while Docklands remained the weakest Central London submarket [S8].')
s=s.replace('CBRE all-grade vacancy fell from 3.5% (Q4 2024) to 1.6% (Q4 2025); Grade A was 0.7% [S14,S15].',
            'CBRE all-grade vacancy fell from 3.5% (Q4 2024) to 1.6% (Q4 2025) [S14,S15].')
s=s.replace('CBRE estimates 6% of 241,336 sq m of Sydney CBD office could be withdrawn over coming years [S25].',
            'CBRE analysis cited in September 2025 suggested a material share of Sydney CBD office could be withdrawn over the medium term [S25].')
s=s.replace(', the lowest since 2012 [S27,S28]',' [S27,S28]')
s=s.replace('The city tracked 40+ office-loss proposals between Q3 2023 and Q4 2024 and modelled up to 2.3m sf of office removal in a 10% take-up scenario [S42].',
            'The city tracked 40+ office-loss proposals between Q3 2023 and Q4 2024 [S42]; CBRE counted 10 projects / more than 991,000 sf of conversion activity in Q3 2025 [S67].')
s=s.replace('Four big banks moved to four-day attendance in autumn 2025 [S66].',
            'Four Canadian banks moved to four-day attendance in autumn 2025 [S66].')
s=s.replace('Toronto\'s modelling shows even a 10% take-up of small sites removes under 1.3% of office supply [S42] — a low-risk first tranche.',
            'Toronto\'s register shows small sites dominate the pipeline [S42] — a low-risk first tranche.')
s=s.replace('"JLL forecasts 172,000 sq m of new premium supply in 2026, which risks re-inflating vacancy [S58]."','"New supply scheduled for 2026 risks re-inflating vacancy [S58]."')
s=s.replace('Ontario public servants to four days then five from January 2026 [S12,S43,S66].',
            'Ontario public servants to four days then five from January 2026 [S12,S43,S66].')
s=s.replace('Sydney","6% of 241,336 sq m CBD stock could be withdrawn [S25]","50% of that potential realised by 2028","~0.08m sf"',
            'Sydney","Analyst assumption: 25,000 sq m CBD office withdrawn by 2028 [S25]","25,000 sq m x 10.764 sf/sq m","~0.27m sf"')
s=s.replace('Toronto","40+ proposals; city scenario max 2.3m sf removed [S42]","10% of eligible sites x 50,000 sf average [S42]","~0.2m sf"',
            'Toronto","10 projects / >991,000 sf Q3 2025 [S67]; 40+ proposals [S42]","25% of counted pipeline completed by 2028","~0.25m sf"')
s=s.replace('Amsterdam","3 named schemes; 921 homes at Westerpark West [S50]','Amsterdam","2 named schemes; 921 homes at Westerpark West [S50]')
s=s.replace('("NSW ~430,000 staff directed to principally on-site work Aug 2024 [S26]; Ontario 60,000 staff to 4 days then 5 [S43]."',
            '("NSW ~430,000 staff directed to principally on-site work Aug 2024 [S26]; Ontario public service to 4 days then 5 [S43]."')
open(p,"w").write(s)
print("patched", len(s))
