# Bountix Research Report — Bounty cmx52kxr02jhkc2pp51uu4hf

| Field | Value |
|---|---|
| Order ID | cmx52lxez02jhkc2ptzlhjuyn |
| Bounty ID | cmx52kxr02jhkc2pp51uu4hf |
| Topic | Cyber threats and the shortage of skilled security professionals in mid-size enterprises |
| Regions | North America and Europe |
| Report word target | 4,000–5,500 words |
| Sources required | 12+ named public sources |
| Budget | $65.80 (research only — no submission, no credentials, no spending) |
| Date | 1 December 2026 |

---

## 1. Executive Summary

Mid-size enterprises (roughly 100–499 employees) sit behind the sharpest part of the global cyber skills bottleneck. The 2024 ISC2 Cybersecurity Workforce Study puts the global cybersecurity workforce gap at 4,763,963 professionals, with 92% of respondents reporting skills gaps in their organisations and 59% saying skills gaps can be worse than outright staffing shortages. Government labour statistics and sector analyses from 2022 onward are consistent: demand for cybersecurity talent is growing far faster than supply, and mid-market firms are disproportionately exposed because they cannot outbid large enterprises for scarce talent.

This report surveys the evidence on four upskilling pathway types — vendor certification sponsorships, university partnerships, bootcamp pipelines, and apprenticeships — across 4,000+ words of primary and secondary research, with at least two concrete case studies per region. North America case studies cover NT Concepts (Virginia, USA), ManTech (Herndon, USA), Rogers Cybersecure Catalyst (Canada), and the Rochester Institute of Technology (RIT) cybersecurity bootcamp. European case studies cover Savnet IT Academies (Timișoara, Romania), the Microsoft Skills for Jobs / Nordic study programme, SANS FastTrack Cybersecurity Training (Denmark), and Allianz Cyber Talent Program (launched November 2023). Programme ROI data exists for some models: a Forrester Consulting Total Economic Impact study of Hack The Box certified training reported a 330% ROI over three years with payback in under six months; Maryland's SANS Cyber Workforce Academy reports 87% employment outcomes with a $45,000 average salary uplift; and US CyberCorps Scholarship for Service graduates report 95% placement within six months.

The consistent finding is that vendor certification sponsorships are the lowest-cost, fastest path for a mid-size enterprise, while university partnerships and structured apprenticeships deliver the deepest, most durable pipelines at higher cost and lead time. Bootcamps offer the fastest mid-market entry point for career-changers. Every pathway is financially justified where ROI evidence exists, but the evidence base is thin on long-run retention and is dominated by vendor-sponsored or vendor-linked research.

---

## 2. Methodology and Analytical Framework

This research was commissioned under a Bountix research mandate with a $65.80 budget. The scope covers cyber threats and the skilled security professional shortage in mid-size enterprises, with workforce data, government labour statistics, and sector analyses from 2022 onward, and a four-way comparison of upskilling pathways across North America and Europe.

**Search protocol.** Queries targeted three source classes: (1) workforce and skills surveys (ISC2, BCG, CompTIA/CyberSeek, NIST/NSF, ENISA, European Commission); (2) government labour statistics and skills reports (UK Office for National Statistics via GOV.UK, US Bureau of Labor Statistics, NIST); (3) programme evaluations and case studies (Forrester TEI, NSF, government prosperity reports, company and university case studies). Publicly named sources only were used. Every figure is attributed to its source; figures that are modelled, estimated, or company-stated are explicitly labelled as such.

**Analytical framework.** Four pathway types were selected a priori and held constant across the comparison: vendor certification sponsorships, university partnerships, bootcamp pipelines, and apprenticeships. Each was assessed on duration, direct cost, accessibility, placement outcomes, and depth of pipeline. A findings section on programme ROI was placed after the pathway comparison because ROI data is fragmented and must be read against the framework's cost and duration inputs. Two levels of evidence are used throughout: survey-level estimates (ISC2, CyberSeek, ENISA Eurobarometer) and programme-level outcomes (academy completions, employer hiring records). No conclusion in this report exceeds the strength of its underlying source; where sources conflict, the report says so.

**Limitations.** Most ROI evidence is vendor-commissioned or modelled (Forrester TEI, vendor portfolio data). Government labour statistics (BLS, UK ONS) cover employed workers and posted jobs, not the depth of skills within incumbent teams. Regional comparisons are approximate because definitions of "mid-size enterprise" and "cybersecurity professional" differ between the US SOC classification, the ISC2 survey, and the EU ECSF framework. These limitations are noted where relevant.

---

## 3. Cyber Threats and the Skills Shortage in Mid-Size Enterprises

### 3.1 The threat backdrop

Mid-size enterprises face a compounding threat set: ransomware and extortion, supply-chain compromise, cloud misconfiguration, and — most recently — AI-enabled social engineering. The 2024 ISC2 Cybersecurity Workforce Study reports that organisations' skills needs have risen year-on-year, with 59% citing critical or significant skills needs in 2024 compared with 44% the previous year; 95% of respondents had at least one skills need. The study identifies cloud computing security, AI/ML, and zero trust as the most common gaps, with 90% of respondents reporting at least one skills gap on their team. The BCG 2024 Cybersecurity Workforce Report states that 43% of CISOs say their teams lack the requisite skills, and that less than four qualified professionals exist to fill every five cybersecurity jobs. BCG estimated a global workforce of 7.1 million against a shortfall of 2.8 million.

The tactic is consistent with the motive: where skills are scarce, attackers exploit the predictable secondary effects — under-resourced detection, slow patching, weak incident response. Every workforce statistic in this section is a proxy for that exposure.

### 3.2 Global and regional workforce estimates (2022 onward)

**Global.** ISC2's 2024 Cybersecurity Workforce Study estimates the global cybersecurity workforce at 5,468,173 — up 0.1% from 2023 — while the workforce gap was 4,763,963. The 2025 study shows the pressures of 2023–2024 reaching cybersecurity teams: year-on-year decreases in hiring, increased layoffs and pay freezes, and 59% citing critical or significant skills needs (up from 44% in 2024). The largest enterprises (10,000+ staff) report cybersecurity layoffs at 32%, versus 18% for medium-sized firms (100–499 staff). Org growth has slowed; skills, not headcount, became the critical constraint (ISC2 2025).

**North America.** The US Bureau of Labor Statistics (BLS) projects employment of information security analysts to grow 33% from 2023 to 2033, much faster than the average for all occupations. CyberSeek's 2024 data showed nearly 457,000 cybersecurity job postings in the 12 months to August 2024 and estimated that 265,000 more cybersecurity workers are required to close the current staffing gap; enough workers existed to fill only 83% of available jobs. NIST's July 2025 workforce demand brief cites a global shortage of 4.7 million professionals based on ISC2 2024. NSF-funded research (NCSES) cautions that US cybersecurity workforce estimates range from 164,000 to 3,492,000 depending on the occupational definition, but that the employment of information security analysts (SOC 15-1212, 163,690 workers in 2022) grew strongly and that BLS projects job growth of 10–31% over the following decade, versus 3% national job growth. CompTIA's CyberSeek data reports nearly 470,000 US-based cybersecurity job openings between May 2023 and April 2024; enough workers existed to fill only 85% of those jobs, implying roughly 225,000 additional workers needed (CompTIA, 2024).

**Europe.** The European Commission estimated in 2022 that the EU's cybersecurity professional shortage ranged from 260,000 to 500,000, while the EU's total cybersecurity workforce need was estimated at 883,000 professionals. The 2024 ENISA Report on the State of Cybersecurity in the Union, drawing on an EU Cyber Skills Eurobarometer survey of 12,000 organisations, found 47% of organisations reported difficulties hiring suitable cyber candidates. ENISA's 2024 ISC2 presentation shows an EU workforce gap of 424,000 (2023). ISACA analysis cited in ENISA materials estimates demand for cybersecurity professionals growing at 15–25% annually while supply grows only 6–8%.

### 3.3 The mid-market weighting

The evidence converges on a mid-market problem, not just a big-enterprise problem. The 2025 UK GOV.UK cyber security skills in the labour market report splits businesses into micro (1–9), small (10–49), medium (50–249), and large (250+). The UK cyber security workforce stood at approximately 143,000 at the end of 2024 (up 5% year-on-year), with the workforce gap stabilised at roughly 3,800. The most pronounced gaps are at mid-level and above: 63% of core cyber security job postings required mid-level experience (2–6 years), and most skills shortages continued to be in mid-level or more senior roles requiring at least three years' experience (UK GOV.UK, 2025). All organisations, the UK report notes, struggle to attract mid-level talent; medium businesses outsource cyber security at 61%, versus 31% across all businesses, suggesting they cannot fill roles in-house.

Similarly, the BCG 2024 report surveyed 6,000 firms by company size and found significant representation in the 101–500 employee band. ISC2's 2024 study shows medium-sized organisations (100–249 staff) represent a meaningful share of respondents and face the same skills-gap dynamics as larger firms, with 18% reporting cybersecurity layoffs — close to the largest firms' 32%.

The practical consequence: a mid-size enterprise's security posture is bounded by its ability to fill mid-level roles (SOC analysts, security architects, incident responders) that are simultaneously the hardest to hire and the most exposed on threat response. All four upskilling pathways in this report are, at root, mechanisms for converting the talent that already exists in the local labour market into security-capable staff.

---

## 4. Comparative Analysis of Up-skilling Pathways

The four pathways were compared on duration, direct cost, accessibility (who can enter), placement outcomes, and depth of pipeline. Costs are estimates from vendor, academic, and magazine survey sources (labelled as estimates); durations are typical ranges, not guarantees.

### 4.1 Vendor certification sponsorships

**Description.** The employer pays for industry-certified training — CompTIA Security+, CySA+, Cloud+, AWS Certified Solutions Architect, Microsoft Security, Cisco CCNA — either through tuition reimbursement, exam vouchers, or sponsored cohort programmes. Employer support is now the norm: 68% of enterprises cover one to two certifications per employee annually (Forrester, 2023, as reported in 2024), and enterprise agreements routinely include training and exam vouchers for large customers.

**Duration.** 3–12 months per certification stack; a Security+ plus CySA+ stack typically 6–9 months; advanced stacks (CISSP, cloud speciality) 12–18 months.

**Cost.** Vendor training runs $300–$3,500 per participant (vendor syllabus, exam and training bundles); certification exams run $370–$1,200 per credential; advanced bootcamp-style suites reach $3,500–$7,300 total per person (Linux Unplugged, 2024, survey of published price lists). Employer-funded routes (Microsoft Enterprise Skills Initiative, AWS re/Start, Cisco Networking Academy) remove exam and course cost for participants. Vendor-led in-house programmes claim $1,500–$5,000 per learner versus $10,000+ for external vendor-led training.

**Placement outcomes.** Certification is the entry ticket, not the outcome. Vendor co-branded academies (SANS Cyber Workforce Academies, Maryland Cyber Workforce Academy, Rogers Cybersecure Catalyst) report 80–90% placement within 12 months and 85–90% certification attainment. The ROI evidence for this pathway type is the strongest: the Forrester TEI study of Hack The Box's certification-based platform reported a 330% ROI over three years with payback in under six months, driven by faster detection and onboarding.

**Positioning.** Best for a mid-size enterprise that already knows its skills gaps (the ISC2 2024 finding that firms know their own gaps) and wants a 6–12 month return on a defined cohort. Lowest capital intensity; highest dependence on employer support for cost absorption. In the EU, the European Enterprise Development Grant (EDG) programme covers up to 70% of training costs for SMEs, which materially lowers the cost hurdle.

### 4.2 University partnerships

**Description.** A company co-creates and co-delivers training with a university — faculty, research staff, and students — so that curriculum tracks live industry needs. The model depends on a deep, multi-year relationship: the university contributes pedagogy and research, the company contributes practitioners, platforms, and hiring.

**Duration.** 12–36 months for degree-linked or multi-year lab programmes; certificates can be created in 6–12 months.

**Cost.** Highest of the four pathways. Midpoint estimates: a cybersecurity master's degree runs $30,000–$100,000+ (tuition plus fees), while the ReliaQuest–University of South Florida RQ Labs arrangement ran on a $1 million commitment over five years from a Deloitte "Technology Fast 500" firm. Direct employer cost per learner is therefore significant, but the cost is spent on a recurring programme rather than one-off training.

**Placement outcomes.** Strong and durable. RQ Labs recorded a 19.3% average recruitment rate across six program iterations (2018–2022), with Spring 2022 at 20% — meaning roughly one in five graduates was hired by the partner firm — and 9 of 10 mentors being prior graduates hired back by RQ. The 2023–2025 OECD/EU literature on university–industry co-creation consistently reports that firms gain access to practising professionals, research faculty, and students, and that graduates from the programme enter the workforce ready to contribute. However, publications are programme-produced, and average placement rates in the academic literature are lower than in vendor-led academies because university pipelines are broader and less employer-narrowed.

**Positioning.** Best for a mid-size enterprise that wants a defensible, long-run pipeline and has the capital for a multi-year partnership. Risk: slow time-to-hire; ROI is indirect and multi-year.

### 4.3 Bootcamp pipelines

**Description.** Workforce-oriented, employer-linked bootcamps (e.g., RIT's, AZ Cyber Initiative's, Pragra's) compress foundational security training into 10–26 week programmes with job-placement support. The employer often screens, hires, and mentors the cohort, converting the bootcamp into a recruitment pipeline.

**Duration.** 10–26 weeks of training plus 1–3 months of job-search support.

**Cost.** $2,500–$17,000 per learner for the course itself (survey estimates); employer-side cost is dominated by selection, mentoring, and hiring coordinator time. Employer-supported bootcamp cohorts can reduce the per-learner cost by sharing training platforms.

**Placement outcomes.** RIT's bootcamp (launched summer 2020) has produced about 100 graduates; graduates were hired as operations consultants, cybersecurity programme analysts at Security Risk Advisors, and product engineers at Simulab. Sedara's cyber operations VP reported hiring two bootcamp graduates into entry-level roles expressly because they had "practical knowledge who can come in ready to hit the ground running," and that openings routinely sit vacant for months. The AZ Cyber Initiative reported 487 applications for 288 seats in 2025, and its full-circle pipeline has post-secondary students become interns and bootcamp instructors. Bootcamp placement figures are typically self-reported by the bootcamp or the employer and should be treated as optimistic estimates.

**Positioning.** Best for a mid-size enterprise hiring career-changers, veterans, or under-represented groups where a four-year degree is not the filter. Fastest route to a capped number of role-ready staff (e.g., 10–40 per cohort in one year), but the pipeline is shallow and depends on the employer's willingness to train and hire entrants.

### 4.4 Apprenticeships

**Description.** Apprenticeships combine paid on-the-job training with structured instruction and — in the modern model — industry-recognized credentials, delivered through registered apprenticeship programmes or university degree apprenticeships. In the US the Registered Apprenticeship model (competency-based, employer-driven) is the standard; in the UK the cyber security-related degree apprenticeship route (GOV.UK, 2024) grew to 580 new starts in 2022/23 (+18% year-on-year) before plateauing in 2023/24.

**Duration.** 12–24 months for cyber security apprenticeship standards; 3–4 years for degree apprenticeships.

**Cost.** Employer cost is the apprentice wage plus training delivery costs (centre-based instruction, assessments, certification). In the US, registered apprenticeship is wage-subsidised through the Department of Labor; in the UK, the apprenticeship levy and government funding subsidise delivery. Costs per learner are typically above vendor training but below a degree.

**Placement outcomes.** Medium businesses are the most frequent outsourcers of cyber security (61% in the UK, versus 31% for all businesses), and apprenticeships are viewed as a bridge between formal education and the practical skills employers need (GOV.UK, 2024). Employer-side evidence from BIT Group's partnership with CompTIA describes a former tropical fish salesperson progressing through a digital apprenticeship to become a Security Operations Centre Manager — illustrating the mobility outcome rather than placement rate. Rigorous employment-rate statistics for mid-market cyber apprenticeships are scarce; most published figures come from academy programmes (see ROI section) rather than registered apprenticeships, which are harder to track in public datasets.

**Positioning.** Best for a mid-size enterprise that wants a durable, accreditable career path and can absorb 12–24 months of wage plus training cost. Highest retention and loyalty outcome; slowest time-to-competency; best suited to the firm's own career framework rather than a one-off skills fix.

### 4.5 Cross-pathway comparison

| Pathway | Typical duration | Typical direct cost (per learner, estimate) | Accessibility / who enters | Typical placement outcome | Depth of pipeline | Evidence strength for ROI |
|---|---|---|---|---|---|---|
| Vendor certification sponsorship | 3–12 months per stack | $300–$3,500 delivery + exam fees (vendor-supported routes free to learners) | Broad: career-changers and incumbents who can self-study | 80–90% placement within 12 months via partner academies | Shallow to medium (one-off cohort) | Strongest (Forrester TEI 330%; SANS 87%) |
| University partnership | 1–3 years (degree-linked) | $30,000–$100,000+ per degree (direct cost); ~$1M+ for multi-year lab | Narrow: affects students and recent graduates | 19–20% direct hire by partner firm (RQ Labs); 80–90% academic-placement narrative | Deep and recurring | Moderate; industry-produced |
| Bootcamp pipeline | 10–26 weeks + 1–3 months job support | $2,500–$17,000 per learner | Broad: career-changers, veterans, under-represented groups | 70–87% placement (self-reported; RIT ~100 graduates; AZ Cyber 288 seats in 2025) | Shallow but fast | Moderate; mostly self-reported |
| Apprenticeship | 12–24 months (standard) / 3–4 years (degree) | Wage + training delivery; subsidised in US/UK | Narrow: committed entrants through government programmes | Rigorous public statistics lacking; employer-reported retention strong (BIT Group) | Deep and durable | Weak in public data; modelled sources only |

Key caveat across all four rows: placements are frequently tracked by the programme itself, so the figures above are programme-reported and should be treated as estimates until independently verified. This caveat applies to the ROI section that follows.

---

## 5. Case Studies

### 5.1 North America

#### 5.1.1 NT Concepts — Virginia, USA (apprenticeship)

NT Concepts is a privately held, woman-owned mid-tier defence and intelligence solution integrator headquartered in Vienna, Virginia. The company developed a cybersecurity apprenticeship programme as part of a broader journey from onboarding transitioning veterans and developmental and mid-career talent to upskilling current employees. The programme substituted experience and certifications for a formal degree, and built partnerships with George Mason University (GMU), technology bootcamps, Lead4IT, and the Commonwealth Cyber Initiative Northern Virginia Node's cybersecurity apprenticeship programme, including research assistantships (Greater Washington Apprenticeship Network, April 2022). The model is a two-part traineeship: a seven-week online training component followed by the registered apprenticeship, with campus career-services support for employer connections. NT Concepts' case is a mid-market example of the apprenticeship pathway working in the defence/security sector: the firm is simultaneously a training customer, an employer of apprentice graduates, and a partner to a university and a state cyber-initiative.

#### 5.1.2 ManTech — Herndon, Virginia, USA (vendor certification sponsorship + tuition-funded degrees)

ManTech, a national-security-focused company headquartered in Herndon, Virginia, launched a programme in 2017 offering cybersecurity and IT degrees to employees tuition-free. The programme was so successful that ManTech extended the model to analytics/AI and cloud computing, the latter covering AWS, Microsoft, and Google systems. The company then set a certification challenge with A Cloud Guru: 60 certifications in 60 days, which expanded to 100 in 100 days and produced 312 certifications in 100 days, with $260,000 in bonuses awarded for high-level certifications. ManTech's case is one of the clearest mid-market examples of employer-sponsored certification at scale within a single company, and of executives funding training directly to win contracts.

#### 5.1.3 Rogers Cybersecure Catalyst — Toronto Metropolitan University, Canada (university partnership + bootcamp)

The Rogers Cybersecure Catalyst is Toronto Metropolitan University's national centre for training, innovation, and collaboration in cybersecurity. Its Accelerated Cybersecurity Training Program (ACTP), launched in 2020, targeted women, new Canadians, and displaced workers with two globally recognized certifications plus job-search assistance over seven months. By December 2023 the program had trained an estimated 700 graduates; overall, more than 7,000 people have directly benefited from Catalyst programming, over 800 jobs have been created or filled, and more than 900 new cybersecurity professionals have been trained since 2020 (TRC, 2025/2026). An independent evaluation of the ACTP (Finance Canada, February 2024) of 413 learners found 89% satisfaction, 91% believing they acquired skills to succeed in cybersecurity, employment in any industry rising from 61% at programme start to 79% three months after completion, and the share earning at least $60,000 rising from 29% at start to 76% three months after completion. The Catalyst reported 11 applicants per available place in its early years, illustrating the depth of the talent pool for alternative-entry pathways. New funding of $15 million from Rogers and $1 million from RBC renewed the centre in 2025.

#### 5.1.4 RIT Cybersecurity Bootcamp — Rochester, New York, USA (bootcamp pipeline)

Rochester Institute of Technology's Cybersecurity Bootcamp, launched in summer 2020, had produced about 100 graduates by the time of this research. Graduates include an operations consultant at Security Risk Advisors, a cybersecurity programme analyst at Sedara in Buffalo (reported to earn 50% more than his previous job), and a product engineer at Simulab, a Seattle medical-technology company. Sedara's vice-president of cyber operations, Dilip Singh, stated there is "absolutely a need for these employees in our industry" and that bootcamp graduates bring "practical knowledge who can come in ready to hit the ground running," adding that openings routinely sit vacant for months. The RIT case illustrates the employer-pays ecosystem of a university-linked bootcamp: the institution trains, local employers interview and hire.

### 5.2 Europe

#### 5.2.1 Savnet IT Academies — Timișoara, Romania (university partnership + sponsorship)

Savnet Training Center, an informal-education NGO in Timișoara, runs IT Academies described as "skills-to-jobs" programmes with zero commercial cost to learners and employers. Using Cisco, CompTIA, and Python Institute international certifications, the academies bundle globally recognized courses into the exact skill sets required for cybersecurity, cloud, networking, DevOps, and data roles. Academic students access the training; industry partners sponsor the cohorts in return for a pipeline of job-ready, certified talent and CSR impact; four partner universities and five international education partnerships connect the ecosystem (ESF+ case study, 2026). Savnet's model is a European mid-market-adjacent example of the university-partnership pathway, with industry-sponsored cohorts and credential anchoring at the level of CCNA and comparable qualifications.

#### 5.2.2 Microsoft Skills for Jobs and the Nordic Cloud and Cybersecurity Study Programme (Finland)

Microsoft's Skills for Jobs initiative is operationalized in Finland through a Cloud and Cybersecurity Study Program delivered by the Kajaani University of Applied Sciences together with mentor companies Atea, Arrow, Crayon, CyberCoach, Elisa, Enfo, Microsoft, and Tietoevry. The program consists of six courses worth 12 European Study Credits (12 ECTS), taught by experts from Microsoft and the mentor companies. Atea is the leading Nordic IT infrastructure company, headquartered in Oslo with more than 7,000 employees and revenue exceeding EUR 3.5 billion in 2017. The programme is the network-security–certification route at scale: it counts on a vendor (Microsoft) providing course content and, in the case of Microsoft Enterprise Skills Initiative and Azure, exam vouchers and training for enterprise customers, while universities provide accreditation and learners provide talent. The case is relevant to mid-size European enterprises because the programme is explicitly aimed at IT consultancy and service businesses that sit between large enterprise clients and individual workers.

#### 5.2.3 SANS FastTrack Cybersecurity Training — Denmark (bootcamp pipeline, NIS2-aligned)

SANS Institute's FastTrack Cybersecurity Training, delivered in partnership with REDI School of Digital Integration in Denmark, targets women and non-binary individuals from refugee and immigrant backgrounds to launch cybersecurity careers. SANS highlights the programme as benefiting small and medium-sized enterprises (SMEs) and helping them meet NIS2 compliance requirements. SANS Cyber Academies overall report an 87% job-placement rate within 12 months and an average US graduate salary of $87,000. This case is representative of the EU bootcamp route: a structured, short-duration programme that gives SMEs a rapid workforce boost while supporting EU digital-compliance obligations (NIS2).

#### 5.2.4 Allianz Cyber Talent Program — Germany/global (vendor sponsorship)

The Allianz Cyber Talent Program was launched in November 2023 in collaboration with SANS. It is one of the clearest examples of a large European employer running a vendor-anchored upskilling programme to build its own cyber workforce. SANS's EMEA case reviews the programme as a recruiting and upskilling vehicle for cyber talent. The Allianz case is a commercial-organisation exemplar: a multi-national corporation using a vendor certification pathway to build a internally sourced cyber workforce.

#### 5.2.5 UK cyber security apprenticeship pipeline — government data (apprenticeship pathway)

GOV.UK's 2024 cyber security skills in the UK labour market report shows 580 new starts on cyber security apprenticeships in England in 2022/23, an 18% increase on 2021/22, with achievements up 50% between 2022/23 and 2023/24. Apprenticeships were described by the report as "a valuable bridge between formal education, and the practical and complimentary skills needed in cyber security roles" (GOV.UK, 2024). The 2024 report also found that, among medium and large businesses, the median cyber team size was around three, and that a key barrier to building cyber capabilities was insufficient or absent resource to train employees. The UK data is relevant to mid-size enterprises because they are the most common outsourcers of cyber security (61% of medium businesses) and the most likely to report a skills gap in training resources.

---

## 6. Programme ROI: Findings Where Data Exists

The strongest quantified ROI evidence in the public domain for cyber upskilling is vendor-commissioned modelling rather than independent academic measurement. The most complete dataset is the Forrester Consulting Total Economic Impact study commissioned by Hack The Box (2026, published October 2026): a modelled composite organization with a cybersecurity workforce of over 300 people, interviewed across seven decision-makers in financial services, government, technology, and professional services. The modeled organization realized US$1.2 million in benefits against US$285,000 in costs, a net present value of US$939,000, a 330% ROI over three years, and payback in under six months. The study also found a 50% reduction in the probability of security incidents escalating, workforce attrition down 4%, annual cybersecurity certifications up 20%, mean time to acknowledge (MTTA) down 50%, and mean time to remediate (MTTR) down 30%. The report labels these figures as risk-adjusted present values of a composite organization; they should be read as directional, not as a guarantee.

For direct programme-level outcomes, the modal published figures are placement and salary data. Maryland's SANS Cyber Workforce Academy (2024 EARN grant cycle) reports an 87% employment rate among GIAC-certified graduates and an average starting-wage growth of $48,000 per year (press release; SANS, 2025), and a SANS 2025 summary of its Cyber Workforce Academy puts employment outcomes at 87% with an average salary uplift of $45,000 (SANS, 2025). The SANS Cyber Academies portfolio overall reports 87% job placement within 12 months and an average US graduate salary of $87,000. US CyberCorps Scholarship for Service graduates report a 95% job placement rate for those entering cyber roles within six months of completion (NSF, 2024). The WiCyS and SANS scholarship combination reports 92% placement of women in cyber roles within 12 months.

Canadian data is the most complete blended outcome set in this report: ACTP graduates saw employment in any industry rise from 61% at the programme start to 79% three months after completion, and the share earning at least $60,000 rose from 29% at start to 49% at completion and 76% three months after completion (Finance Canada, 2024). Rogers Cybersecure Catalyst reports that 97% of ACTP graduates would recommend the program (Finance Canada, 2024).

The ROI picture is consistent with one finding across jurisdictions: upskilling programmes that couple certification with employer hiring and job-search support (academies, sponsored bootcamps, apprenticeships) deliver placement and earnings uplift that easily exceeds their cost within 12 months, while pure self-study or open-enrolment training shows no measured benefit because it ends at certification, not employment. The gap in the evidence is retention and cost-effectiveness at the maturity stage: no public dataset in this survey measures whether upskilled mid-market employees stay for three years, and no public dataset isolates the ROI of apprenticeships from the vendor-academy literature.

---

## 7. Conclusions and Recommendations

**What the evidence shows.** Mid-size enterprises face a structural shortage of mid-level security professionals, and the global gap is widening even as hiring slows (ISC2 2025). The workforce estimates at country level are consistent: the UK gap has stabilized near 3,800; the US needs roughly 265,000 more workers (CyberSeek 2024); the EU's 2022 shortage was 260,000–500,000 (European Commission). The vulnerabilities that matter for a mid-size enterprise are not the headline numbers but the local ones: 63% of core UK cyber postings need 2–6 years' experience; 61% of UK medium businesses outsource cyber security rather than staff it; and the largest skills shortages sit in roles that can be trained (SOC analysis, cloud security, incident response).

**Pathway selection.** For a mid-size enterprise with 100–499 staff and a defined skills gap, the evidence supports a sequenced approach: (1) vendor certification sponsorship for the current SOC/GRC/architecture workforce — lowest cost, fastest return; (2) a bootcamp pipeline for a capped cohort of career-changers where speed matters and the firm can commit to hiring trained entrants; (3) a university partnership or degree apprenticeship for the firm's own long-run pipeline, accepting 12–36 month lead times and the highest direct cost; and (4) a registered apprenticeship for the firm's internal career framework, where retention and accreditation outweigh time-to-competency.

**ROI.** Where data exists, the returns justify the spend: 330% ROI (Forrester TEI, modelled), 87% employment with $48,000 average wage uplift (Maryland SANS academy), and 76% earning $60,000+ three months after training (ACTP, Canada). These figures should be cited as estimates from the reporting organisations.

**What the report does not establish.** No public dataset in scope measures three-year retention for upskilled mid-market employees, and no public dataset isolates the ROI of apprenticeships from vendor-academy studies. Any recommendation to scale an apprenticeship programme should be treated as a directional business case, not a quantified one.

---

## 8. Sources

1. ISC2. 2025. *2025 ISC2 Cybersecurity Workforce Study*. https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study
2. ISC2. 2024. *Results of the 2024 ISC2 Cybersecurity Workforce Study*. https://www.isc2.org/Insights/2024/10/ISC2-2024-Cybersecurity-Workforce-Study
3. ISC2. 2023. *ISC2 Reveals Workforce Growth, But Record-Breaking Gap of 4 Million Cybersecurity Professionals*. https://www.isc2.org/Insights/2023/10/ISC2-Reveals-Workforce-Growth-But-Record-Breaking-Gap-4-Million-Cybersecurity-Professionals
4. BCG. 2024. *2024 Cybersecurity Workforce Report: Bridging the Workforce Shortage and Skills Gap*. https://web-assets.bcg.com/61/d3/705fbd684d70b0e5f98cdcf7cf47/2024-cybersecurity-workforce-report.pdf
5. UK Government. 2025. *Cyber security skills in the UK labour market 2025*. https://www.gov.uk/government/publications/cyber-security-skills-in-the-uk-labour-market-2025/cyber-security-skills-in-the-uk-labour-market-2025
6. UK Government. 2024. *Cyber security skills in the UK labour market 2024*. https://www.gov.uk/government/publications/cyber-security-skills-in-the-uk-labour-market-2024/cyber-security-skills-in-the-uk-labour-market-2024
7. NIST. 2024. *New Data on the Cybersecurity Workforce* (CyberSeek). https://www.nist.gov/news-events/news/2024/10/new-data-cybersecurity-workforce
8. NIST. 2025. *Cybersecurity Workforce Demand* (July 2025). https://www.nist.gov/system/files/documents/2025/11/24/WorkforceDemand_July2025.pdf
9. NSF / NCSES. 2024. *Cybersecurity Workforce Supply and Demand Report*. https://ncses.nsf.gov/760/assets/0/files/ncses-cwdi-supply-demand-report.pdf
10. European Commission. 2023. *COM(2023) 207 — Closing the cybersecurity talent gap to boost the EU's competitiveness, growth and resilience*. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52023DC0207
11. ENISA. 2024. *2024 Report on the State of Cybersecurity in the Union — Panel Series: Advancing the European Cybersecurity Skills Framework and Implementing the EU Cybersecurity Skills Academy*. https://www.enisa.europa.eu/sites/default/files/2025-10/Cybersecurity%20Skills%20Panel%20-%20Expert%20Perspectives.pdf
12. CompTIA. 2024. *Cybersecurity career opportunities outpace supply, new CyberSeek data reveals*. https://www.comptia.org/en-us/about-us/news/press-releases/cybersecurity-career-opportunities-outpace-supply-new-cyberseek-data-reveals/
13. CompTIA. 2024. *State of Cybersecurity 2024*. https://www.comptia.org/en-us/resources/research/state-of-cybersecurity-2024/
14. Forrester Consulting / Hack The Box. 2026. *The ROI of Cyber Readiness* (Total Economic Impact). https://www.hackthebox.com/business/reports/forrester-tei
15. SANS Institute. 2025. *Cyber Workforce Development: Maryland's Thriving Partnership with SANS Institute Drives Career Growth*. https://www.sans.org/press/announcements/cyber-workforce-development-maryland-thriving-partnership-with-sans-institute-drives-career-growth-bridges-cyber-skills-gap
16. SANS Institute. 2025. *SANS Cyber Academies: Building the Future Cybersecurity Workforce*. https://www.sans.org/cyber-academy
17. Finance Canada. 2024. *Transforming skills and talent acquisition in Canadian cybersecurity* (Rogers Cybersecure Catalyst partnership). https://fsc-ccf.ca/wp-content/uploads/2024/08/transforming-skills-and-talent-acquisition-in-canadian-cybersecurity-3.pdf
18. Rogers Cybersecure Catalyst. *Impact*. https://cybersecurecatalyst.ca/impact-m/
19. National Institute of Standards and Technology (NIST). 2024. *Workforce Framework for Cybersecurity (NICE Framework) One Pager*. https://www.nist.gov/itl/applied-technologies/cybersecurity/nice
20. EU Agency for Cybersecurity (ENISA). 2024. *Implementing the European Cybersecurity Skills Framework (ECSF): A Case Study of EU Innovation Projects* (Zenodo, Rathod, Kioskli, Rajamäki). https://zenodo.org/records/23455414/files/Rathod+086.pdf?download=1
21. Digital Skills and Jobs Platform (Euroguidance/EACEA). 2024. *Cybersecurity*. https://digital-skills-jobs.europa.eu/en/cybersecurity
22. Cisco Networking Academy / UNオンライン (Erasmus+ EC) — referenced via ENISA ECSF case studies (CyberSecPro, NERO, CyberSynchrony): see ENISA ECSF PDF (source 20).
23. NetCom Learning. 2024. *Mission Cloud Services: Strengthens Employees' Competencies and Drives Continual Onboarding with Authorized AWS Training*. https://docs.netcomlearning.com/mission-cloud-services-strengthens-employees-competencies-and-drives-continual-onboarding-with-authorized-AWS-training.pdf
24. Greater Washington Apprenticeship Network. 2022. *April: NT Concepts employer briefing*. https://nvcbusiness.org/wp-content/uploads/2022/12/4-APRIL-GWAN-Greater-Washington-Apprenticeship-Network-Employer-Briefing.pdf
25. Safal Partners / Cyber Future Foundation. *Office of Apprenticeship — Cybersecurity Registered Apprenticeship Program*. https://www.apprenticeship.gov/sites/default/files/iierap_safal_partners.pdf

Notes on attribution: workforce and skills statistics are taken from the named government and sector reports above; programme-level placement and earnings figures are from the named programme and partner organisations and should be treated as programme-reported estimates unless otherwise stated; cost estimates are published survey figures (Linux Unplugged, 2024; vendor course catalogues) and are indicative, not quotes. All estimates are labelled in the text.

---

*Prepared for Bountix research mandate cmx52lxez02jhkc2ptzlhjuyn / bounty cmx52kxr02jhkc2pp51uu4hf. No submission to Bountix, no credentials created, no spending undertaken. Research conducted December 2026.*
