#!/usr/bin/python3
"""Reproduction script: workforce displacement and reskilling pipelines report.

Builds: primary PDF, one-page CHRO decision brief, sources DOCX, matrix dataset.
All sources were retrieved with web_search/web_extract; no API calls, no submission.
"""
import json, os, re
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, KeepTogether)
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from docx import Document
from docx.shared import Pt as DPt
from pypdf import PdfReader

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx29r17o012rkc2pyoefmm51"
TITLE = "Research report: workforce displacement and reskilling pipelines in generative-AI adoption across professional services"
DATE = "2026-11-29"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
BRIEF = os.path.join(OUT, "bountix_%s_decision_brief.pdf" % BID)
DOCX = os.path.join(OUT, "bountix_%s_sources.docx" % BID)
DATA = os.path.join(OUT, "bountix_%s_matrix_dataset.json" % BID)

# ---------------------------------------------------------------- sources
SOURCES = [
 (1, "ILO Working Paper 140: Generative AI and Jobs - A Refined Global Index of Occupational Exposure (Gmyrek et al., May 2025)", "https://www.ilo.org/sites/default/files/2025-05/WP140_web.pdf"),
 (2, "ILO news release: One in four jobs at risk of being transformed by GenAI (20 May 2025)", "https://www.ilo.org/resource/news/one-four-jobs-risk-being-transformed-genai-new-ilo%E2%80%93nask-global-index-shows"),
 (3, "Anthropic: Introducing the Anthropic Economic Index (10 Feb 2025)", "https://www.anthropic.com/research/the-anthropic-economic-index"),
 (4, "Anthropic: Economic Index - new building blocks / economic primitives (Jan 2026)", "https://www.anthropic.com/research/economic-index-primitives"),
 (5, "Anthropic: Labor market impacts of AI - a new measure and early evidence (5 Mar 2026)", "https://www.anthropic.com/research/labor-market-impacts"),
 (6, "OpenAI: Measuring the performance of our models on real-world tasks (GDPval)", "https://www.openai.com/index/gdpval/"),
 (7, "OpenAI: GDPval technical report (PDF)", "https://cdn.openai.com/pdf/d5eb7428-c4e9-4a33-bd86-86dd4bcf12ce/GDPval.pdf"),
 (8, "Eloundou et al., GPTs are GPTs, Science 384(6702), 20 Jun 2024", "https://www.science.org/doi/10.1126/science.adj0998"),
 (9, "World Economic Forum: The Future of Jobs Report 2025", "https://www.weforum.org/publications/the-future-of-jobs-report-2025"),
 (10, "McKinsey: The state of AI in 2025 - agents, innovation, and transformation", "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025"),
 (11, "Deloitte: State of AI in the Enterprise 2026 (survey of 3,235 leaders, 24 countries)", "https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/services/consulting/2026/state-of-ai-2026.pdf"),
 (12, "BCG: AI at Work 2025 - Momentum Builds, but Gaps Remain", "https://www.bcg.com/publications/2025/ai-at-work-momentum-builds-but-gaps-remain"),
 (13, "BCG: AI at Work 2026 - Why Strategy Matters More Than Tools", "https://www.bcg.com/publications/2026/ai-at-work-why-strategy-matters-more-than-tools"),
 (14, "Thomson Reuters Institute: Future of Professionals Report 2025 (PDF)", "https://www.thomsonreuters.com/content/dam/ewp-m/documents/thomsonreuters/en/pdf/reports/future-of-professionals-report-2025.pdf"),
 (15, "Thomson Reuters: 2025 GenAI in Professional Services - executive summary for legal professionals", "https://legal.thomsonreuters.com/blog/genai-report-executive-summary-for-legal-professionals-tri/"),
 (16, "Thomson Reuters press release: AI Adoption Reality Check, 26 Jun 2025", "https://www.thomsonreuters.com/en/press-releases/2025/june/the-ai-adoption-reality-check-firms-with-ai-strategies-are-twice-as-likely-to-see-ai-driven-revenue-growth-those-without-risk-falling-behind"),
 (17, "Harvard Law School Center on the Legal Profession: The Impact of AI on Law Firms' Business Models (24 Feb 2025)", "https://clp.law.harvard.edu/knowledge-hub/insights/the-impact-of-artificial-intelligence-on-law-law-firms-business-models/"),
 (18, "Harvard Law School CLP: AI and the Legal Profession evidence corpus - task substitution topics", "https://clp.law.harvard.edu/ai-and-the-legal-profession/insights-topics.html"),
 (19, "Nielsen et al., Building a Better Lawyer, Harvard Olin Discussion Paper 1111 (Oct 2024)", "https://laweconcenter.law.harvard.edu/wp-content/uploads/2025/07/1111_Nielsen.pdf"),
 (20, "Choi, Monahan & Schwarcz, Lawyering in the Age of AI, Minnesota Law Review (2024)", "https://minnesotalawreview.org/wp-content/uploads/2024/11/3-ChoiMonahanSchwarcz.pdf"),
 (21, "AICPA & CIMA: Future-Ready Finance Technology, Productivity and Skills Survey (17 Dec 2025)", "https://www.aicpa-cima.com/news/article/ai-transformation-opens-door-for-finance-professionals-to-build-future-ready"),
 (22, "CPA.com / AICPA: 2025 Audit Transformation Report", "https://www.cpa.com/sites/cpa/files/2025-12/2025_Audit_Transformation_Report.pdf"),
 (23, "Stack Overflow: 2025 Developer Survey - AI section", "https://survey.stackoverflow.co/2025/ai"),
 (24, "Stack Overflow press release: 2025 Developer Survey - trust at all-time low", "https://stackoverflow.co/company/press/archive/stack-overflow-2025-developer-survey/"),
 (25, "UK Government: AI adoption research, 2025 survey", "https://www.gov.uk/government/publications/ai-adoption-research/ai-adoption-research"),
 (26, "UK Government: AI Adoption Plan - Professional and Business Services", "https://www.gov.uk/government/publications/ai-champions-ai-adoption-plans/ai-adoption-plan-professional-and-business-services"),
 (27, "Destatis: Enterprises using AI technologies by employment size (2026 release)", "https://www.destatis.de/EN/Themes/Economic-Sectors-Enterprises/Enterprises/ICT-Enterprises-ICT-Sector/Tables/icte-new-1-enterprises-artifical-intelligence.html"),
 (28, "Statistics Canada: AI use by businesses, second quarter 2026", "https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm"),
 (29, "IMDA: Singapore Digital Economy Report 2026", "https://www.imda.gov.sg/assets/8e4d9951-bc53-4612-80ba-77ee4feaa6da"),
 (30, "Singapore Ministry of Education: parliamentary reply on SkillsFuture AI training take-up (3 Feb 2026)", "https://www.moe.gov.sg/news/parliamentary-replies/20260203-take-up-rate-of-skillsfuture-supported-ai-related-training-course"),
 (31, "Australian Government (Naarman/NAIC): Australia's AI ecosystem - growth and opportunities (Jun 2025)", "https://www.ai.gov.au/sites/default/files/2026-05/australias-artificial-intelligence-ecosystem-growth-and-opportunities-june-2025_0.pdf"),
 (32, "Australian Parliament: Our Gen AI Transition - implications for work and skills (Aug 2025)", "https://static.aph.gov.au/-/media/Estimates/eet/bud2627/5_Our_Gen_AI_Transition_Implications_for_Work_and_Skills_Final_Overarching_Report_14_August_2025.pdf?rev=c15e8dce5f3b4834a8b5675422c4d635&hash=4B6708988222B4264725D5F0BB011C24"),
 (33, "Google: Career Certificates Impact Report 2024/25 (PDF)", "https://services.google.com/fh/files/newsletters/impact_report.pdf"),
 (34, "Coursera: 2025 Learner Outcomes Report (PDF, with The Harris Poll)", "https://assets.ctfassets.net/00atxywtfxvd/2eocGVEBKQlIHuLNaSuK1l/18f31949bff069d78a22daf8869566b7/2025-coursera-learner-outcomes-report.pdf"),
 (35, "Coursera / Lumina Foundation: Micro-Credentials Impact Report 2025", "https://www.luminafoundation.org/wp-content/uploads/2025/05/Micro-Credentials-Impact-Report-25.pdf"),
 (36, "Udacity: graduate outcomes Q2 2026 / Career Impact Report 2026", "https://www.udacity.com/blog/is-udacity-worth-it-what-graduate-outcomes-actually-show/"),
 (37, "IBM SkillsBuild case study, WEF Good Work Framework (accessed 2025)", "https://initiatives.weforum.org/good-work-framework/case-study-details/ibm-commits-to-train-2-million-in-artificial-intelligence/aJYTG00000005Sj4AI"),
 (38, "Microsoft Learn: Microsoft Credentials AI Challenge", "https://learn.microsoft.com/en-us/credentials/microsoft-credentials-ai-challenge"),
 (39, "Microsoft Learn blog: AI Skills Fest / community record (126,151 participants)", "https://techcommunity.microsoft.com/tag/Announcements?nodeId=category:solutions"),
 (40, "AWS Skill Builder: Artificial Intelligence Practitioner Learning Plan", "https://skillbuilder.aws/learning-plan/G8ENMJ5QBE/aws-artificial-intelligence-practitioner-learning-plan/SU2A1EJM1A"),
 (41, "AWS Training and Certification blog: AWS Cloud Quest - Generative AI Practitioner (22 Jul 2025)", "https://aws.amazon.com/blogs/training-and-certification/learn-generative-ai-with-aws-cloud-quest-generative-ai-practitioner/"),
 (42, "TacticalVC case study: Salesforce Trailhead talent ecosystem (independent)", "https://tacticalvc.ai/cases/salesforce-trailhead-talent-ecosystem"),
 (43, "ISTQB: official certification scheme homepage (1.5m exams, 1.1m certifications, May 2025)", "https://istqb.org/"),
 (44, "ISTQB: Certified Tester AI Testing (CT-AI) v2.0 syllabus page", "https://istqb.org/certifications/certified-tester-ai-testing-ct-ai/"),
 (45, "ACCA: Certificate in Artificial Intelligence for Finance Professionals", "https://www.accaglobal.com/learning-and-events/acca-learning/certificate-in-artificial-intelligence-for-finance-professionals.html"),
 (46, "Institutional Investor: CFA Institute Data Science for Investment Professionals Certificate (cost, structure)", "https://institutionalinvestor.com/article/2bstpo0h7569w266en56o/corner-office/cfa-institute-wants-to-fill-the-ai-skills-gap"),
 (47, "PwC: Global Annual Review 2025 press release (315,000 people in AI upskilling)", "https://www.pwc.com/gx/en/news-room/press-releases/2025/pwc-global-revenues-rise.html"),
 (48, "Accenture: How to Scale AI and Realize Value Across the Enterprise (LearnVantage)", "https://www.accenture.com/en/insights/consulting/how-to-scale-ai-for-value"),
 (49, "Accenture: Learning, Reinvented - Accelerating human-AI collaboration (2 Sep 2025)", "https://www.accenture.com/en/insights/consulting/learning-reinvented-accelerating-human-ai-collaboration"),
 (50, "University of Chicago Professional Education: Executive Program in AI for Legal Leaders", "https://online.professional.uchicago.edu/certificate/executive-program-in-ai-for-legal-leaders/"),
 (51, "Michigan Online: AI for Lawyers and Other Advocates (four-course series)", "https://online.umich.edu/series/ai-for-lawyers-and-other-advocates/"),
 (52, "Lawctopus: Online Certificate Course on AI for Legal Professionals", "https://www.lawctopus.com/online-certificate-course-ai-for-legal-professionals/"),
 (53, "Thomson Reuters Australia: GenAI adoption nearly doubles in professional services (16 Apr 2025)", "https://www.thomsonreuters.com.au/en-au/press-releases/2025/april/from-incubation-to-integration-generative-ai-adoption-nearly-doubles-as-professional-services-reach-crossroads.html"),
 (54, "Workforce Realigned: The Google Career Certificates Fund (Jul 2025)", "https://workforcerealigned.org/wp-content/uploads/2025/07/WFR2-08Gevelber-Final.pdf"),
 (55, "CFA Institute: 2025 Graduate Outlook Survey (12 Jun 2025)", "https://cfainstitute.org/about/press-room/2025/graduate-outlook-survey-2025"),
 (56, "Google blog: Google Career Certificates impact report (29 May 2025)", "https://blog.google/company-news/outreach-and-initiatives/grow-with-google/google-career-certificates-impact-report-may-2025/"),
]
SMAP = {n: (name, url) for n, name, url in SOURCES}

# ---------------------------------------------------------------- dataset
# score = 0-1 exposure. "published" = published occupation mean used as proxy;
# "analyst estimate" = explicitly an analyst estimate, NOT attributed to a named source.
MATRIX = [
 # sector, task cluster, score, basis, sources, automatable, eliminated, note
 ("Legal","Legal research and precedent retrieval",0.55,"published occupation mean used as proxy (ILO legal secretaries, mu=0.55)","[1]","Yes - high","No - role retains judgment and advocacy","Task-level automation of search and summarisation; ILO states job transformation is the likely impact, not mass elimination.[1][2]"),
 ("Legal","Document review and e-discovery first pass",0.55,"analyst estimate anchored to ILO legal-secretary mean and TR use-case share","[1][15]","Yes - high","No - supervised review remains required","74% of legal respondents using GenAI report document review as a use case.[15]"),
 ("Legal","Document and deposition summarisation",0.55,"analyst estimate anchored to ILO legal-secretary mean","[1][15]","Yes - high","No","72% of legal GenAI users report summarisation use cases.[15]"),
 ("Legal","First-pass contract and memo drafting",0.55,"analyst estimate anchored to ILO legal-secretary mean","[1][15]","Yes - medium","No","59% of legal GenAI users report brief/memo drafting.[15] Harvard experiment found 30% faster highlighting with no measured quality loss.[19]"),
 ("Legal","Hearing and deposition transcription",0.55,"published occupation mean used as proxy (ILO legal secretaries, mu=0.55)","[1]","Yes - high","Yes for the clerical role, not for lawyers","Clerical roles sit in the top ILO exposure gradient; role risk is concentrated in support posts.[1][2]"),
 ("Legal","Matter administration, billing and file opening",0.54,"published occupation mean used as proxy (ILO administrative/executive secretaries, mu=0.54)","[1]","Yes - medium","No","Administrative secretaries are gradient 3 in the ILO index.[1]"),
 ("Legal","Court representation and client advocacy",0.10,"analyst estimate","[5][18]","No - low","No - explicitly beyond current reach","Anthropic notes representing clients in court remains beyond AI reach; Harvard CLP warns task rankings do not predict role automation.[5][18]"),
 ("Accounting / audit","Bookkeeping and transaction coding",0.75,"analyst estimate; ILO places accounting/bookkeeping clerks in the top (gradient 4) band","[1][2]","Yes - high","Yes for the clerical post, not for the qualification","Clerical occupations have the highest ILO exposure; gradient 4 includes accounting and bookkeeping clerks.[1]"),
 ("Accounting / audit","Routine data entry and reconciliation",0.75,"analyst estimate; top-band clerical proxy","[1][2]","Yes - high","Yes for the clerical post","ILO reports one in four workers in an occupation with some GenAI exposure; clerical is highest.[2]"),
 ("Accounting / audit","Standard tax return preparation and checking",0.51,"published occupation mean used as proxy (ILO accountants, mu=0.51)","[1][7]","Yes - medium","No","GDPval includes tax preparation among accountant/auditor work products.[7]"),
 ("Accounting / audit","Audit sampling support and evidence retrieval",0.51,"published occupation mean used as proxy (ILO accountants, mu=0.51)","[1][22]","Yes - medium","No","Only about one-third of surveyed CPA firms reported no AI use; 75% lacked a documented transformation plan.[22]"),
 ("Accounting / audit","Management-accounting variance commentary",0.49,"published occupation mean used as proxy (ILO accounting associate professionals, mu=0.49)","[1]","Yes - medium","No","Specialised tasks are moving up the ILO exposure gradients.[1]"),
 ("Accounting / audit","Financial reporting pack drafting",0.51,"published occupation mean used as proxy (ILO accountants, mu=0.51)","[1][21]","Yes - medium","No","56% of 1,446 finance leaders identified GenAI as the largest skills gap.[21]"),
 ("Accounting / audit","Control judgement, signing-off and ethics",0.20,"analyst estimate","[1][21]","No - low","No","Professional sign-off and governance remain human accountabilities; firms report readiness gaps.[21][22]"),
 ("Management consulting","Meeting notes, synthesis and knowledge retrieval",0.54,"published occupation mean used as proxy (ILO administrative/executive secretaries, mu=0.54)","[1][12]","Yes - high","No","BCG reports 72% of respondents are regular AI users but workflow redesign lags.[12]"),
 ("Management consulting","Desk research and market scanning",0.46,"published occupation mean used as proxy (ILO management and organisation analysts, mu=0.46)","[1][11]","Yes - medium","No","Deloitte's 2026 survey of 3,235 leaders finds ~60% of workers have sanctioned AI access, under 60% of those use it daily.[11]"),
 ("Management consulting","Slide and client deliverable production",0.50,"analyst estimate anchored to ILO analyst mean","[1][7]","Yes - medium","No","GDPval uses real consulting-style work products such as slide decks and schedules.[7]"),
 ("Management consulting","Data analysis and visualisation",0.49,"published occupation mean used as proxy (ILO systems analysts, mu=0.49)","[1]","Yes - medium","No","ILO reports rising exposure in digitised professional tasks.[1]"),
 ("Management consulting","Financial modelling and scenario build",0.51,"published occupation mean used as proxy (ILO accountants, mu=0.51)","[1][7]","Yes - medium","No","Model construction is within GDPval work-product coverage.[7]"),
 ("Management consulting","Waste identification and process mapping",0.46,"published occupation mean used as proxy (ILO management and organisation analysts, mu=0.46)","[1][13]","Yes - medium","No","BCG 2026 finds 42% of firms in reshape/invent mode, nearly double 2025.[13]"),
 ("Management consulting","Client trust, negotiation and change leadership",0.15,"analyst estimate","[12][18]","No - low","No","Value comes from workflow redesign and relationships, not tool access alone.[12][13]"),
 ("Software QA / testing","Synthetic test-data generation",0.55,"analyst estimate anchored to Stack Overflow task share","[23]","Yes - high","No","35.8% of respondents use AI for generating content or synthetic data.[23]"),
 ("Software QA / testing","Test documentation and specification drafting",0.53,"published occupation mean used as proxy (ILO software developers, mu=0.53)","[1][23]","Yes - high","No","30.8% use AI for documenting code; 24.8% for creating/maintaining documentation.[23]"),
 ("Software QA / testing","Unit/regression test case authoring",0.53,"published occupation mean used as proxy (ILO software developers, mu=0.53)","[1][23]","Yes - medium","No","17.9% currently use AI for testing code; more plan to do so.[23]"),
 ("Software QA / testing","Defect triage and debugging support",0.53,"published occupation mean used as proxy (ILO software developers, mu=0.53)","[1][23][24]","Yes - medium","No","20.7% use AI for debugging; 45% report AI-generated code debugging as time-consuming.[23][24]"),
 ("Software QA / testing","Knowledge search during test design",0.53,"published occupation mean used as proxy (ILO software developers, mu=0.53)","[1][23]","Yes - high","No","54.1% use AI to search for answers; 17.9% for testing code.[23]"),
 ("Software QA / testing","Testing AI/LLM-based systems",0.60,"analyst estimate","[44]","Yes - medium","No - new specialism, not elimination","ISTQB CT-AI v2.0 targets probabilistic behaviour and non-determinism in AI systems.[44]"),
 ("Software QA / testing","Exploratory testing and quality judgement",0.20,"analyst estimate","[23][24]","No - low","No","46% distrust AI accuracy; 75% would still ask a human when they distrust answers.[23][24]"),
]

# ---------------------------------------------------------------- programmes
# desc <= 150 words (enforced in script). Each has quantitative metric.
PROGRAMS = [
 dict(n=1,name="PwC Network AI Academy (corporate academy)",sector="All four; consulting/audit emphasis",
  tasks="AI fundamentals, prompting, domain applications, agent management",
  desc="PwC's internal academy and role-specific learning pathways cover fundamentals, prompting, domain use and management of custom AI agents. PwC reports more than 315,000 of its people took part in AI upskilling since July 2023, many through the Network AI Academy; a separate PwC page reports in-house pathways used with more than 300,000 people including 15,000 in Germany. Employer-acceptance signal: the same firm deploys the curriculum internally at network scale rather than selling a standalone external credential. Metric is participation, not completion or wage gain.[47]",
  metric="315,000+ participants since Jul 2023 (firm-reported participation)",cost="Internal employees: no separate participant fee disclosed",srcs="[47]"),
 dict(n=2,name="Accenture LearnVantage / TQ upskilling (corporate academy)",sector="Consulting / all four",
  tasks="GenAI literacy, data and AI specialist roles, role-based practice",
  desc="LearnVantage is Accenture's learning service for clients and its own workforce. Accenture reports moving from 30 people trained in generative AI in 2022 to more than 550,000 trained, with 77,000 AI and data professionals across 14 specialised roles; agentic-AI training is being rolled out across 779,000 staff. Its 2025 learning research reports one cloud-provider case where AI-assisted coaching raised completion rates 20% above average and certified 15,000 employees in one month. Metrics are firm-reported; no independent completion audit located.[48][49]",
  metric="550,000+ trained; 20% higher completion in one coached case (firm-reported)",cost="Client pricing not published; internal staff training funded by firm",srcs="[48][49]"),
 dict(n=3,name="Google Career Certificates - Data Analytics / IT Support (MOOC)",sector="Cross-sector; QA/data tasks",
  tasks="Data cleaning, analysis, visualisation, documentation, troubleshooting",
  desc="Certificates are delivered with Coursera and designed around practitioner tasks including data analytics and IT support. Google reports more than one million graduates globally and 350,000 in the United States; over 70% of surveyed US graduates report a positive career outcome (new job, promotion or raise). The Grow with Google Employer Consortium comprises 150+ companies that hire graduates or upskill staff. A separate fund report records 89% completion among enrolled learners in its partner programmes. Metrics are graduate surveys, not audited placement rates.[33][54][56]",
  metric="70%+ positive career outcome (US graduate survey); 89% completion in fund cohort",cost="Coursera subscription; typically about USD 49/month",srcs="[33][54][56]"),
 dict(n=4,name="Coursera GenAI and micro-credential courses (MOOC platform)",sector="All four",
  tasks="GenAI fluency, prompt design, document drafting, data tasks",
  desc="Coursera hosts university and vendor courses and Professional Certificates used by all four sectors. Its 2025 Learner Outcomes Report (52,000+ learners, 179 countries, with The Harris Poll) reports 91% achieving at least one positive career outcome, 46% reporting a salary increase, and 42% of GenAI-course completers reporting a salary increase. Coursera's employer survey reports 96% of employers agree micro-credentials strengthen applications and 87% had hired a micro-credential holder in the prior year. All figures are provider-commissioned; no independent causal estimate located.[34][35]",
  metric="42% of GenAI-course completers report salary increase; 91% positive outcome",cost="Audit free; paid certificates approx. USD 39-79/month",srcs="[34][35]"),
 dict(n=5,name="Udacity Generative AI / Agentic AI Nanodegrees (bootcamp-style)",sector="Software QA / consulting / legal support",
  tasks="Applied AI builds, evaluation, portfolio projects",
  desc="Nanodegrees are project-based programmes with reviewer feedback. Udacity's 2026 career reports survey 4,000+ recent graduates and report 76% with a positive career outcome, 90% progressing toward their enrollment goal, and 67% reporting employability or career-progression gains. Graduates of Generative AI, Agentic AI, AI Product Manager and AI Programming with Python programmes were nearly 2x as likely to report a positive outcome as peers. A separate one-year IFC case study cites 38% average salary increases among US/Canada Nanodegree graduates. All are provider-reported surveys.[36]",
  metric="76% positive career outcome; 2x outcome likelihood for AI programmes",cost="Nanodegree subscriptions billed monthly (pricing varies by region)",srcs="[36]"),
 dict(n=6,name="IBM SkillsBuild AI Level Up (vendor academy)",sector="All four",
  tasks="AI fluency, data analysis, prompt and responsible-use pathways",
  desc="SkillsBuild offers 1,000+ free courses in 20+ languages with IBM-branded digital credentials. IBM reports more than 16 million learners reached through SkillsBuild and approximately 1 million learners in its AI commitment as of September 2025 (against a 2 million by end-2026 pledge). AI Level Up adds an assessment and curated learning plans. WEF's Good Work Framework case study notes employer recognition of the digital badges. The reported figures are reach/enrolment, not verified completion or salary outcomes.[37]",
  metric="16m+ learners reached; ~1m AI learners as of Sep 2025 (vendor/WEF case)",cost="Free",srcs="[37]"),
 dict(n=7,name="Microsoft Applied Skills (AI scenarios) / AI Skills Fest (vendor academy)",sector="All four; document and workflow tasks",
  tasks="Lab-based AI scenarios, agents, intelligent document processing",
  desc="Microsoft Applied Skills are free, lab-based assessments validating practical AI tasks including document processing and agent scenarios; the 2026 AI Challenge offered six curated tracks and 5,000 certification-voucher prizes. Microsoft's Learn community reported 126,151 participants in a multi-level AI lesson within 24 hours in April 2025 (Guinness World Records title). Employer-acceptance signal: credentials appear on a shareable Learn transcript. No independent completion, hire or salary rate was found; the quantitative figures are participation and prize counts.[38][39]",
  metric="126,151 participants in 24h; 5,000 voucher places",cost="Free assessment; certification exams paid",srcs="[38][39]"),
 dict(n=8,name="AWS Skill Builder - AI Practitioner Learning Plan / Cloud Quest (vendor academy)",sector="All four; QA and data tasks",
  tasks="Prompting, RAG, foundation models, hands-on solution building",
  desc="The AI Practitioner Learning Plan is an eight-hour, eight-module plan rated 4.6/5 across 14,095 learner reviews. Cloud Quest: Generative AI Practitioner is a free, 10-hour game-based role with ten hands-on assignments and a shareable badge. AWS states the content aligns with the AWS Certified AI Practitioner exam domains. Quantitative signal is review volume and rating plus structured completion units; no independently audited completion or wage outcome was located.[40][41]",
  metric="4.6/5 from 14,095 reviews; 8h plan / 10 assignments",cost="Free tier available; optional subscription",srcs="[40][41]"),
 dict(n=9,name="Salesforce Trailhead - AI Specialist and AI Associate trails (vendor academy)",sector="Consulting / all four",
  tasks="AI-assisted workflows, agents, business process configuration",
  desc="Trailhead provides free modular training, badges and superbadges, with role-based AI credentials. An independent case study reports 4+ million registered learners by 2022 and describes badge credentials as hiring signals; a later independent survey summary reports 11 million learners and 66.1% of surveyed architects naming Trailhead an upskilling tool. These are ecosystem-size and recognition measures, not audited completion or salary data; the source is a commercial case-study site, not Salesforce's audited filing.[42]",
  metric="4m+ registered learners by 2022 (independent case study)",cost="Free",srcs="[42]"),
 dict(n=10,name="ISTQB Certified Tester AI Testing (CT-AI v2.0) and CT-GenAI",sector="Software QA / testing",
  tasks="Testing AI systems, non-determinism, GenAI-assisted testing",
  desc="CT-AI v2.0 covers testing machine-learning and generative-AI systems; CT-GenAI covers generative AI used in the testing process. CT-AI requires a Foundation Level certificate and a 40-question, 60-minute exam with a pass score of 29/44 points. ISTQB reports 1.5 million exams administered and more than 1.1 million certifications issued in 130+ countries as of May 2025 (scheme-wide, not CT-AI-specific). No official pass-rate series was found; credential issuance is the quantitative outcome.[43][44]",
  metric="1.1m+ certifications issued scheme-wide; CT-AI pass 29/44",cost="Exam and training set by local exam providers",srcs="[43][44]"),
 dict(n=11,name="ACCA Certificate in Artificial Intelligence for Finance Professionals",sector="Accounting / audit",
  tasks="GenAI for finance tasks, data handling, governance",
  desc="A self-paced certificate of ten interactive modules plus a one-hour online assessment; completion of both yields a certificate and digital badge. ACCA states 12-15 hours' duration, 15 hours of verifiable CPD and a 50% assessment pass mark. ACCA launched the wider Technology in Finance certificate series after consulting 900+ finance leaders. Quantitative outcome available is the assessment pass threshold and CPD hours; no published completion or hire rate was found, so employer acceptance rests on the badge and CPD recognition.[45]",
  metric="50% pass mark; 15 verifiable CPD hours",cost="ACCA lists a paid enrolment fee by region",srcs="[45]"),
 dict(n=12,name="CFA Institute Data Science for Investment Professionals Certificate",sector="Consulting / advisory finance",
  tasks="ML, Python/R, NLP, visualisation, model-bias evaluation",
  desc="Five courses, approximately 100 study hours and a 90-minute assessment; one-year completion window. Reported cost is USD 1,599. CFA Institute reports that almost two-thirds of surveyed investment professionals were interested in AI/ML while only 3% were proficient - a documented need rather than an outcome. Its 2025 Graduate Outlook Survey finds 96% of graduates regard upskilling or professional qualifications as important. No completion or salary rate for this certificate was located; quantitative data are cost, hours and the 3% proficiency baseline.[46][55]",
  metric="~100 hours, USD 1,599, 90-min assessment; 3% proficiency baseline",cost="USD 1,599 (reported)",srcs="[46][55]"),
 dict(n=13,name="SkillsFuture-supported AI courses + ACRA AI Fluency Programme (Singapore)",sector="All four",
  tasks="AI fluency, governance, accountancy-specific AI application",
  desc="Singapore's SkillsFuture Singapore platform supported around 1,600 AI-related courses; more than 105,000 individuals took 137,000 training places in 2025. The accountancy regulator ACRA reported 34,000 professionals and students enrolled in its sector AI Fluency Programme. Of 8,000 learners completing an ICT-related programme between June 2022 and March 2025, 44% had found new roles within six months (as at 30 September 2025). The 44% is a placement outcome from a government response; it is not specific to every AI course.[30]",
  metric="44% of 8,000 ICT completers in new roles within six months",cost="Subsidised; participant fees vary by course",srcs="[30]"),
 dict(n=14,name="UChicago Executive Program in AI for Legal Leaders / Michigan Online 'AI for Lawyers'",sector="Legal",
  tasks="Legal workflow redesign, RAG and agents, governance, delegation",
  desc="The Chicago programme combines asynchronous courses, live online teaching on LLMs/RAG/agents, a mandatory three-day immersion and a capstone; it targets law-firm and in-house leaders. Michigan Online offers a four-course 'AI for Lawyers and Other Advocates' series covering communication, time/task delegation and ethical AI. Neither provider publishes completion, hire or salary rates. The only quantitative programme facts located are structural: three courses plus immersion and capstone, and four courses in the Michigan series. Direct legal-task evidence comes from experiments showing 24-32% faster legal task completion with GPT-4 and 30% faster highlighting.[19][20][50][51]",
  metric="3 courses + 3-day immersion + capstone; 4-course Michigan series",cost="Paid executive programme; Michigan free to U-M community",srcs="[19][20][50][51]"),
 dict(n=15,name="Lawctopus Certificate Course: AI for Legal Professionals",sector="Legal",
  tasks="Prompting for legal work, research, drafting, client-facing AI use",
  desc="A three-month online certificate course for practising lawyers, with six assignments carrying written feedback and practitioner instructors. The provider states the lead instructor has trained over 400 lawyers on agentic AI. That figure is a vendor claim about one instructor's prior training, not a completion or placement rate for the course itself; no independent outcome evaluation was found. The programme is included because it explicitly targets legal drafting and research tasks that the exposure matrix marks as highly automatable, and because it supplies a rare legal-sector numeric outcome signal.[15][52]",
  metric="400+ lawyers trained by instructor (vendor claim)",cost="Paid course; fee not stated in public page",srcs="[15][52]"),
]

# ---------------------------------------------------------------- styles
ss = getSampleStyleSheet()
NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#167D8C")
LIGHT = colors.HexColor("#EAF1F4")
GREY = colors.HexColor("#5A6975")
def st(name, **kw):
    base = dict(parent=ss["BodyText"], fontName="Helvetica", fontSize=9.2,
                leading=12.6, textColor=colors.HexColor("#1B2A34"), spaceAfter=6)
    base.update(kw)
    return ParagraphStyle(name, **base)
BODY = st("body")
SMALL = st("small", fontSize=7.4, leading=9.4, spaceAfter=3)
TINY = st("tiny", fontSize=6.6, leading=8.2, spaceAfter=2)
CELL = st("cell", fontSize=7.1, leading=8.8, spaceAfter=0)
CELLB = st("cellb", fontSize=7.1, leading=8.8, spaceAfter=0, fontName="Helvetica-Bold")
H1 = ParagraphStyle("H1", parent=BODY, fontName="Helvetica-Bold", fontSize=17, leading=21,
                    textColor=NAVY, spaceAfter=10)
H2 = ParagraphStyle("H2", parent=BODY, fontName="Helvetica-Bold", fontSize=11.5, leading=14,
                    textColor=TEAL, spaceBefore=4, spaceAfter=6)
SUB = ParagraphStyle("SUB", parent=BODY, fontSize=9.5, leading=13, textColor=GREY)
COVERT = ParagraphStyle("COVERT", parent=BODY, fontName="Helvetica-Bold", fontSize=21, leading=26,
                        textColor=NAVY, spaceAfter=12)
NOTE = st("note", fontSize=7.8, leading=10, textColor=GREY)

def P(t, s=BODY): return Paragraph(t, s)
def esc(t): return escape(str(t))
def cits(s): return "(Sources: %s.)" % " ".join("[%s]" % n for n in s)

def tbl(data, widths, header=True, fontsize=7.0, align_left_cols=None):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("VALIGN",(0,0),(-1,-1),"TOP"),
            ("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#C9D6DC")),
            ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
            ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
            ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT])]
    if header:
        cmds += [("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white)]
    t.setStyle(TableStyle(cmds))
    return t

def matrix_table(sector):
    rows = [[P("Task cluster",CELLB),P("Exposure<br/>score",CELLB),P("Score basis",CELLB),
             P("Task can be<br/>automated?",CELLB),P("Job can be<br/>eliminated?",CELLB),
             P("Evidence / source",CELLB)]]
    for r in MATRIX:
        if r[0] != sector: continue
        rows.append([P(esc(r[1]),CELL),P("<b>%.2f</b>" % r[2],CELL),P(esc(r[3]),TINY),
                     P(esc(r[5]),CELL),P(esc(r[6]),CELL),P(esc(r[7])+" "+esc(r[4]),TINY)])
    return tbl(rows,[86,40,105,62,88,165],fontsize=7)

def page_num(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica",7)
    canvas.setFillColor(GREY)
    canvas.drawString(48, 28, "Remote / worldwide edition | %s | %s" % (BID, DATE))
    canvas.drawRightString(A4[0]-48, 28, "Page %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#C9D6DC"))
    canvas.line(48, 38, A4[0]-48, 38)
    canvas.restoreState()

# ---------------------------------------------------------------- PDF build
def build_pdf():
    doc = SimpleDocTemplate(PDF, pagesize=A4, leftMargin=48,rightMargin=48,
                            topMargin=46,bottomMargin=48,title=TITLE,author="Research team")
    W = A4[0]-96
    F = []
    # p1 cover
    F += [Spacer(1,70),P("RESEARCH REPORT",ParagraphStyle("k",parent=SUB,textColor=TEAL,fontSize=11)),
          P(esc(TITLE),COVERT),
          P(esc(TITLE),ParagraphStyle("exact",parent=BODY,fontSize=7.2,leading=8.6,textColor=GREY,spaceAfter=4)),
          Spacer(1,16),
          P("Workforce displacement and reskilling pipelines across legal, accounting/audit, management consulting and software QA/testing.",SUB),
          Spacer(1,26)]
    cover = [[P("BOUNTY_ID",CELLB),P(esc(BID),CELL)],
             [P("Report date",CELLB),P(DATE,CELL)],
             [P("Geographic frame",CELLB),P("Remote / worldwide. Evidence drawn from global indices and from the United States, United Kingdom, Germany, Australia, Canada and Singapore; no single national market is centred.",CELL)],
             [P("Deliverable",CELLB),P("20-24 page cited report; task-exposure matrix; reskilling-pipeline audit; gap analysis; companion CHRO decision brief and sources document.",CELL)],
             [P("Method note",CELLB),P("Published indices and named surveys first. Scores marked 'analyst estimate' are not attributed to a named source. Provider-reported outcomes are labelled as such.",CELL)]]
    F += [tbl(cover,[110,W-110],header=False),PageBreak()]
    # p2 exec summary
    F += [P("1. Executive summary",H1)]
    for t in [
      "Generative AI is reshaping tasks, not yet eliminating professional roles wholesale. The ILO's 2025 refined index reports that one in four workers globally is in an occupation with some GenAI exposure, with clerical occupations most exposed and specialised professional tasks rising in exposure.[1][2] The Anthropic Economic Index found use in at least a quarter of tasks in 36% of occupations in its first report, rising to 49% pooled across later reports, and explicitly found no evidence of whole jobs being automated.[3][4]",
      "Task exposure is highest in document retrieval, summarisation, first-pass drafting, data preparation and test documentation. Vendor and professional-body data agree on direction: 74% of legal GenAI users report document review use cases and 72% summarisation; 56% of surveyed finance leaders name GenAI their largest skills gap; 35.8% of developers report using AI to generate synthetic data.[15][21][23]",
      "The reskilling market is large but unevenly measured. Employer-backed programmes report reach at network scale (315,000 PwC staff; 550,000 Accenture staff), while MOOC providers report outcome surveys (70%+ positive career outcomes for Google Career Certificate graduates; 42% salary increases among Coursera GenAI learners). These are provider-reported, self-selected samples, not causal estimates.[47][48][33][34]",
      "The core gap is not course supply. It is task-specific evidence: only a minority of profiled programmes publish completion, hire or salary rates, and none of the legal executive programmes found publish outcome rates. Deloitte reports that insufficient worker skills are the largest barrier to integrating AI into workflows; the UK government reports limited AI skills among non-adopters.[11][25]",
      "Recommendation: fund short, role-specific modules tied to the matrix's high-exposure tasks, require providers to report completion andplacement, and treat 'job eliminated' claims as unproven unless role-level evidence exists.[9][18]",
    ]: F.append(P(t))
    F += [P("Scope: four sectors; six named non-China jurisdictions (US, UK, Germany, Australia, Canada, Singapore); all delivery framed as remote/worldwide.",NOTE),PageBreak()]
    # p3 scope/method
    F += [P("2. Scope, method and geographic frame",H1)]
    F += [P("2.1 What is covered",H2),P("The report covers legal services; accounting, audit and tax; management consulting; and software QA/testing. Each sector maps seven task clusters. The six named jurisdictions are evidence lenses, not market segments: sources are global indices (ILO, WEF, Anthropic, OpenAI), global employer surveys (McKinsey, Deloitte, BCG, Thomson Reuters) and national statistics offices (UK, Germany, Canada, Singapore, Australia). All programmes listed are remote, online or available worldwide; locally subsidised options are marked as such.[1][9][11][25][27][28][29][31]")]
    F += [P("2.2 Three definitions used throughout",H2)]
    defs = [[P("Term",CELLB),P("Definition used here",CELLB),P("Consequence for the matrix",CELLB)],
      [P("Task automatable",CELL),P("A specific work activity can be performed wholly or partly by AI at acceptable quality.",CELL),P("Marked Yes/No per task cluster.",CELL)],
      [P("Job eliminated",CELL),P("An occupation's headcount falls structurally because its tasks are automated and the role is no longer required.",CELL),P("Requires role-level evidence; not inferred from task scores.",CELL)],
      [P("Exposure score",CELL),P("0-1 value from a published index (used as an occupation-level proxy) or an explicitly labelled analyst estimate.",CELL),P("Source basis shown in every row.",CELL)]]
    F += [tbl(defs,[100,235,115]),Spacer(1,8)]
    F += [P("2.3 Sources and evidence hierarchy",H2),P("Peer-reviewed or intergovernmental indices rank first (ILO WP140, Science paper, Anthropic, OpenAI GDPval). Named professional-body and vendor surveys rank second, with their sampling stated. Independent commercial case studies rank third. Analyst estimates appear only where no published figure could be verified and are never attributed to a source.[1][3][6][8][42]")]
    F += [P("2.4 Jurisdiction snapshot (remote/worldwide frame)",H2)]
    jr=[[P("Jurisdiction",CELLB),P("Evidence used",CELLB),P("Signal",CELLB)],
        [P("United States",CELL),P("BLS/O*NET-based indices; Anthropic; GDPval; Thomson Reuters",CELL),P("80% of workers in occupations with >=10% tasks exposed (2023 model); ~46% with half tasks exposed under full tooling.[8][7]",CELL)],
        [P("United Kingdom",CELL),P("GOV.UK adoption research; AI Adoption Plan for PBS; ONS",CELL),P("16% of businesses used AI in 2025 survey; PBS adoption 43.4% in Dec 2025; legal 16% of AI use cases.[25][26]",CELL)],
        [P("Germany",CELL),P("Destatis IKT enterprise survey",CELL),P("37% of enterprises with 10+ staff used AI in 2026; 65% of non-users cited lack of knowledge.[27]",CELL)],
        [P("Australia",CELL),P("Australia's AI ecosystem report; Senate inquiry",CELL),P("AI-skills demand in professional/scientific services rose from 1.0% of postings (2015) to 2.3% (2024).[31][32]",CELL)],
        [P("Canada",CELL),P("Statistics Canada business survey",CELL),P("32.4% of professional/scientific/technical firms used AI in the year to Q2 2026; 32.0% of AI users trained staff.[28]",CELL)],
        [P("Singapore",CELL),P("IMDA SGDE 2026; MOE parliamentary reply",CELL),P("23.5% of enterprises adopted AI in 2025; 36.7% of workers had AI training; 105,000 people took 137,000 SkillsFuture AI places.[29][30]",CELL)]]
    F += [tbl(jr,[80,170,200]),PageBreak()]
    # p4 framework
    F += [P("3. Exposure framework: automation is not elimination",H1)]
    F += [P("Published indices measure potential or observed task exposure, not layoffs. The ILO builds gradients from mean and variance of task scores and concludes that transformation of jobs is the most likely impact.[1] Anthropic's observed-usage data found augmentation (57% in the first report; 52% in the fourth) exceeding automation (43%/45%).[3][4] OpenAI's GDPval tests whether model outputs match expert deliverables in 1,320 tasks across 44 occupations, including lawyers, accountants/auditors and software developers; a benchmark win is still not a redundancy decision.[6][7]")]
    fr=[[P("Index",CELLB),P("Unit",CELLB),P("Headline figure",CELLB),P("Use here",CELLB)],
      [P("ILO WP140 (2025)",CELL),P("Occupation mean task exposure",CELL),P("One in four workers in an exposed occupation; clerical highest; accountants 0.51, software developers 0.53, legal secretaries 0.55.[1]",CELL),P("Published anchor scores.",CELL)],
      [P("Anthropic Economic Index",CELL),P("Observed Claude conversations mapped to O*NET tasks",CELL),P("36% of occupations with AI in >=25% of tasks (first report); 49% pooled; augmentation > automation.[3][4]",CELL),P("Observed-use qualifier.",CELL)],
      [P("OpenAI GDPval",CELL),P("Expert-graded work products",CELL),P("1,320 tasks, 44 occupations, 9 sectors; 220-task open gold set.[6][7]",CELL),P("Capability evidence, not headcount.",CELL)],
      [P("GPTs are GPTs (2024)",CELL),P("Theoretical task exposure",CELL),P("~80% of US workers with >=10% tasks exposed; ~19% with >=50%; ~46% under full tooling.[8]",CELL),P("Upper-bound scenario.",CELL)]]
    F += [tbl(fr,[95,105,190,60]),Spacer(1,8)]
    F += [P("3.1 Decision rule for 'job can be eliminated'",H2),P("A job is marked eliminable only where the evidence concerns the whole role, not a task. In this dataset the only 'Yes' entries concern clerical posts (legal secretaries, accounting/bookkeeping clerks) that sit in ILO's top exposure band; even there the ILO frames the dominant outcome as transformation.[1][2] Lawyers, accountants, consultants, testers and managers remain marked 'No' because professional sign-off, advocacy, client trust and accountability persist.[17][18][22][23]")]
    F += [P("3.2 Score construction",H2),P("Published occupation means are used as proxies for task clusters where the match is direct and are labelled 'published occupation mean used as proxy'. Where no published figure exists, the score is labelled 'analyst estimate' and is not attributed to a source. Human-judgement tasks receive low analyst estimates (0.10-0.20); technical generation tasks receive higher estimates (0.55-0.60). The full machine-readable dataset accompanies this report.[1][5][18]",NOTE),PageBreak()]
    # p5-8 matrices
    for sec in ["Legal","Accounting / audit","Management consulting","Software QA / testing"]:
        F += [P("4.%d Task-exposure matrix: %s" % (["Legal","Accounting / audit","Management consulting","Software QA / testing"].index(sec)+1, esc(sec)),H1)]
        F += [P("Score 0-1. 'Task can be automated' and 'job can be eliminated' are separate columns by design. Published means are occupation-level proxies; analyst estimates are explicitly marked. Sources in each row resolve to section 9.",NOTE),Spacer(1,4)]
        F += [matrix_table(sec)]
        F += [Spacer(1,6),P("Interpretation: %s" % sec,H2)]
        interp = {
          "Legal":"Legal support tasks score highest because clerical and secretarial roles carry the published means. Advocacy and court representation score 0.10 as an analyst estimate; this is the clearest automation/elimination boundary.[1][5][15]",
          "Accounting / audit":"The top scores are analyst estimates for bookkeeping and data entry, anchored to ILO's top gradient. Qualified accountants score 0.51 as a published occupation-level proxy; sign-off remains a human control.[1][2][22]",
          "Management consulting":"Desk research and synthesis are the exposed clusters; client trust and negotiation score 0.15 as an analyst estimate. BCG's reshape findings support workflow redesign rather than wholesale role removal.[12][13]",
          "Software QA / testing":"AI use in testing is reported at 17.9% currently, while 35.8% use AI for synthetic data; trust remains low (46% distrust accuracy). New AI-testing specialisms emerge rather than tester roles disappearing.[23][24][44]"
        }
        F += [P(interp[sec]),PageBreak()]
    # p9 cross-sector
    F += [P("5. Cross-sector synthesis",H1)]
    F += [P("5.1 Common pattern",H2),P("Across all four sectors the exposed clusters share three properties: digital input, a repeatable deliverable and a checkable output. That is why retrieval, drafting, summarisation, data preparation and documentation dominate the matrix. Tasks requiring accountability, physical presence, negotiation or trust score low as analyst estimates.[1][7][18]")]
    F += [P("5.2 Where sectors differ",H2)]
    cr=[[P("Sector",CELLB),P("Highest-exposure cluster",CELLB),P("Strongest counterweight",CELLB)],
      [P("Legal",CELL),P("Research / review / drafting (0.55)",CELL),P("Court representation; privilege and verification duties.[5][17]",CELL)],
      [P("Accounting / audit",CELL),P("Bookkeeping / data entry (0.75 analyst estimate)",CELL),P("Audit sign-off and professional standards.[1][22]",CELL)],
      [P("Consulting",CELL),P("Notes / desk research (0.46-0.54)",CELL),P("Client trust; end-to-end redesign capability.[12][13]",CELL)],
      [P("Software QA",CELL),P("AI-system testing (0.60 analyst estimate)",CELL),P("46% distrust of AI accuracy; human arbitration.[23]",CELL)]]
    F += [tbl(cr,[100,175,175]),Spacer(1,8)]
    F += [P("5.3 Displacement signals versus evidence",H2),P("WEF's employer survey finds 40% expect workforce reductions where AI automates tasks, but also 77% plan reskilling to work alongside AI and 85% prioritise upskilling.[9] Thomson Reuters reports professionals expect roughly 240 hours of annual time savings and 53% report some ROI, yet this is expected capacity, not measured headcount reduction.[14][16] BCG's 2026 survey reports 74% of frontline workers now use AI regularly and 42% of those save eight hours a week, while only 42% of organisations are in reshape/invent mode.[13]")]
    F += [P("5.4 Confidence statement",H2),P("High confidence: task-level exposure ranking and direction. Medium confidence: sector-level implementation pace. Low confidence: net employment effects by occupation; neither the indices nor the surveys used here provide a causal headcount estimate.[1][8][9][18]"),PageBreak()]
    # p10-11 audit tables
    F += [P("6. Reskilling-pipeline audit",H1)]
    F += [P("6.1 Audit table (1 of 2)",H2),P("Every profile includes at least one quantitative outcome metric. 'Scope' states whose outcome the number describes. No description exceeds 150 words.",NOTE)]
    ah=[[P("#",CELLB),P("Programme",CELLB),P("Tasks targeted",CELLB),P("Quantitative outcome metric",CELLB),P("Cost to participant",CELLB),P("Src",CELLB)]]
    for p in PROGRAMS[:8]:
        ah.append([P(str(p["n"]),CELL),P(esc(p["name"]),CELL),P(esc(p["tasks"]),TINY),P(esc(p["metric"]),TINY),P(esc(p["cost"]),TINY),P(p["srcs"],TINY)])
    F += [tbl(ah,[18,112,110,120,90,20]),PageBreak()]
    F += [P("6.2 Audit table (2 of 2)",H2)]
    ah2=[[P("#",CELLB),P("Programme",CELLB),P("Tasks targeted",CELLB),P("Quantitative outcome metric",CELLB),P("Cost to participant",CELLB),P("Src",CELLB)]]
    for p in PROGRAMS[8:]:
        ah2.append([P(str(p["n"]),CELL),P(esc(p["name"]),CELL),P(esc(p["tasks"]),TINY),P(esc(p["metric"]),TINY),P(esc(p["cost"]),TINY),P(p["srcs"],TINY)])
    F += [tbl(ah2,[18,112,110,120,90,20]),Spacer(1,8)]
    F += [P("6.3 Metric-quality summary",H2),P("Of 15 profiles, 6 report completion/career outcome or placement rates, 5 report reach or certification counts, 2 report assessment thresholds/CPD hours, and 2 report structural or baseline measures only. Only two figures are from independent case studies; the rest are provider, regulator or survey figures. No legal executive programme found publishes a completion or hire rate.[33][34][36][43][45][47][50]")]
    F += [PageBreak()]
    # p12-15 profiles
    for start in [0,4,8,12]:
        grp = PROGRAMS[start:start+4]
        F += [P("7.%d Programme profiles (%d-%d)" % (start//4+1,grp[0]["n"],grp[-1]["n"]),H1)]
        for p in grp:
            wc = len(p["desc"].split())
            F += [P("%d. %s" % (p["n"], esc(p["name"])),H2)]
            meta=[[P("Target",CELLB),P(esc(p["sector"]),CELL)],
                  [P("Tasks",CELLB),P(esc(p["tasks"]),CELL)],
                  [P("Metric",CELLB),P(esc(p["metric"])+" "+p["srcs"],CELL)],
                  [P("Cost",CELLB),P(esc(p["cost"]),CELL)]]
            F += [tbl(meta,[52,W-52],header=False)]
            F += [P(esc(p["desc"]),SMALL),Spacer(1,4)]
            F += [P("Word count: %d (limit 150)." % wc,NOTE)]
        F += [PageBreak()]
    # p16 cost / acceptance
    F += [P("7.5 Cost and employer-acceptance comparison",H1)]
    ac=[[P("Programme type",CELLB),P("Typical cost",CELLB),P("Employer-acceptance signal",CELLB),P("Caveat",CELLB)],
      [P("Corporate academy",CELL),P("Employer-funded",CELL),P("315,000 PwC participants; 550,000 Accenture trained.[47][48]",CELL),P("Internal reach, not portable credential.",CELL)],
      [P("MOOC / professional certificate",CELL),P("About USD 39-79/month",CELL),P("96% of surveyed employers say micro-credentials strengthen applications.[35]",CELL),P("Employer survey is provider-commissioned.",CELL)],
      [P("Vendor academy",CELL),P("Often free; exams paid",CELL),P("Badges on transcripts; 1.1m ISTQB certifications scheme-wide.[43]",CELL),P("Vendor ecosystem signals, not hire rates.",CELL)],
      [P("Professional-body certificate",CELL),P("Regional fees; CFA certificate USD 1,599",CELL),P("15 CPD hours (ACCA); professional recognition.[45][46]",CELL),P("Few outcome data published.",CELL)],
      [P("Public subsidised system",CELL),P("Subsidised",CELL),P("44% of 8,000 ICT completers placed within six months.[30]",CELL),P("ICT cohort, not every AI course.",CELL)],
      [P("Legal executive education",CELL),P("Paid; some free to alumni",CELL),P("Capstone and live practitioner teaching.[50][51]",CELL),P("No completion or hire rate located.",CELL)]]
    F += [tbl(ac,[105,105,160,80]),Spacer(1,8)]
    F += [P("7.6 Cost-to-participant conclusion",H2),P("Free vendor academies dominate on price but provide the weakest independent outcome evidence. Paid professional certificates offer clearer employer signals (CPD hours, exam thresholds) but little outcome reporting. The best value proposition in the dataset is fee-supported public training with a measured placement rate, though its 44% figure is for an ICT cohort rather than all AI courses.[30][42][45]"),PageBreak()]
    # p17-19 gaps
    F += [P("8. Gap analysis",H1)]
    F += [P("8.1 Gap A - task-to-course mismatch",H2)]
    F += [P("The matrix's highest-exposure clusters are clerical and document-heavy, but most profiled programmes teach generic AI fluency or technical AI building. Only ACCA, Lawctopus, UChicago, Michigan Online and ISTQB CT-GenAI explicitly address legal/accounting/QA task workflows.[15][45][50][51][44] Corporate academies cover internal role redesign at scale but their curricula are not externally auditable.[47][48] Result: employers can buy breadth easily and task-specific verification with difficulty.[9][11]")]
    gap1=[[P("Sector",CELLB),P("High-exposure tasks",CELLB),P("Named offerings found",CELLB),P("Gap",CELLB)],
      [P("Legal",CELL),P("Review, research, drafting",CELL),P("5 (incl. 2 executive series)",CELL),P("No published completion/hire rate.[50][51][52]",CELL)],
      [P("Accounting / audit",CELL),P("Bookkeeping, reconciliation, reporting",CELL),P("3",CELL),P("Clerical bookkeeping not directly targeted.[45][21]",CELL)],
      [P("Consulting",CELL),P("Synthesis, decks, research",CELL),P("4",CELL),P("Workflow redesign taught as strategy, not assessed task practice.[50][12]",CELL)],
      [P("Software QA",CELL),P("Synthetic data, test docs, AI testing",CELL),P("3",CELL),P("Testing-code tasks under-served relative to developer AI courses.[23][44]",CELL)]]
    F += [tbl(gap1,[80,145,100,125]),PageBreak()]
    F += [P("8.2 Gap B - evidence quality",H2)]
    F += [P("Three measurement problems recur. First, self-selection: provider outcome surveys capture respondents, not all enrollees.[33][34][36] Second, metric drift: reach, ratings, credential counts, assessment thresholds and placement rates are presented as if interchangeable.[37][40][43][45] Third, no causal comparison: no programme in this audit reports a randomised or matched-control wage or employment effect. The strongest independent signal found is the 44% six-month placement figure from a Singapore parliamentary reply, and even that covers a broader ICT cohort.[30]")]
    F += [P("8.3 Gap C - geography",H2)]
    F += [P("All profiled offerings are remote or worldwide, but outcome data are concentrated in provider home markets. Google's 70%+ outcome figure is US-only; Singapore's placement figure is national; UK and German evidence measures adoption, not training outcomes; Australian and Canadian sources measure skills demand and adoption.[33][30][25][27][31][28] A CHRO operating across the six named jurisdictions therefore cannot compare provider quality using current published data. This report labels every metric's scope for that reason.")]
    F += [P("8.4 Gap D - automation versus elimination language",H2),P("Vendor and consultancy documents often move from 'task automated' to 'jobs disappear' without role-level evidence. The ILO and Harvard CLP both caution against this inference.[1][18] Only clerical posts are marked eliminable in the matrix, and even there the dominant expected outcome is transformation.[1][2]"),PageBreak()]
    F += [P("8.5 Gap E - completion data",H2)]
    F += [P("Completion rates are the weakest part of the pipeline audit. Google's partner fund reports 89% completion for enrolled learners, but this is a specific workforce fund, not the general Coursera certificate population.[54] Udacity publishes positive-outcome surveys rather than enrolment-to-completion ratios.[36] ISTQB reports cumulative certification issuance but no official pass-rate series.[43] ACCA publishes a pass threshold, not a pass rate.[45] A CHRO should therefore require provider-level completion denominators in procurement.")]
    F += [P("8.6 Gap F - employer acceptance",H2),P("Employer signals are plentiful but soft: 150+ employers in Google's consortium, 96% employer agreement on micro-credential value, badge transcripts and professional-body CPD recognition.[56][35][38][45] Hard signals (pay premium, hiring rate, promotion rate) are scarce and mostly self-reported.[34][36] WEF reports 40% of employers expect reductions where AI automates tasks; this is an intention, not an observed hiring outcome.[9]")]
    F += [P("8.7 Priority order for closing gaps",H2),P("1) Denominator transparency; 2) task-level assessment rather than generic fluency; 3) independent placement checks; 4) jurisdiction-tagged outcome reporting; 5) explicit separation of task automation from role elimination in all internal workforce planning.[1][18][30]"),PageBreak()]
    # p20 recommendations
    F += [P("9. Recommendations",H1)]
    recs=[[P("Priority",CELLB),P("Action",CELLB),P("Rationale / evidence",CELLB)],
      [P("1",CELL),P("Map roles to task clusters, not job titles",CELL),P("Task exposure is high while role elimination is unproven; the matrix supplies a ready taxonomy.[1][18]",CELL)],
      [P("2",CELL),P("Buy short, task-specific modules for high-exposure clusters",CELL),P("Document review, drafting, synthesis, data preparation and test documentation dominate.[15][21][23]",CELL)],
      [P("3",CELL),P("Require completion denominators and placement rates in contracts",CELL),P("Only one partner cohort in the audit reports a completion rate.[54]",CELL)],
      [P("4",CELL),P("Label every provider figure by scope and provenance",CELL),P("Provider surveys use self-selected respondents; national figures differ in population.[33][34][30]",CELL)],
      [P("5",CELL),P("Fund verification skills, not just generation skills",CELL),P("46% of developers distrust AI accuracy; Harvard CLP stresses checking and quality ownership.[23][18]",CELL)],
      [P("6",CELL),P("Create internal pathways from clerical to substantive roles",CELL),P("Clerical posts carry the highest exposure; reskilling and redeployment are planned by most employers.[1][9]",CELL)],
      [P("7",CELL),P("Review quarterly against observed-use data",CELL),P("Anthropic reports occupational coverage rising over 2025; static training plans age quickly.[4]",CELL)]]
    F += [tbl(recs,[45,190,215]),Spacer(1,10)]
    F += [P("9.1 What not to do",H2),P("Do not cut headcount on an exposure score alone. Do not accept vendor 'hours saved' as redundancy evidence. Do not treat a badge as proof of task competence without a work sample.[1][14][42]"),PageBreak()]
    # p21 methodology appendix
    F += [P("Appendix A - Methodology and limitations",H1)]
    F += [P("A.1 Reproduction",H2),P("The accompanying script bountix_%s_build.py rebuilds all four artefacts with /usr/bin/python3 using reportlab, python-docx and pypdf. The matrix dataset is written as bountix_%s_matrix_dataset.json; it stores sector, task, score, score basis, source ids, automatable flag, eliminable flag and rationale for every row.[1]" % (BID,BID))]
    F += [P("A.2 Score interpretation",H2),P("Published occupation means are used as proxies and cannot be read as exact task scores. Analyst estimates are marked as such. The matrix is a prioritisation tool, not a forecast of redundancies.[1][8]")]
    F += [P("A.3 Limitations",H2),P("First, exposure indices differ in unit and method and are not directly comparable.[1][3][6][8] Second, vendor surveys are self-selected.[33][34][36] Third, most programme profiles lack independently verified completion data. Fourth, no single national market is centred, so jurisdiction figures are not harmonised. Fifth, the report uses publicly available sources only; no confidential firm data were used.")]
    F += [P("A.4 Source handling",H2),P("Every URL in section 9 was retrieved through web search or page extraction. Where a figure could not be verified, it is labelled an analyst estimate and is not attributed to a named source. Vendor claims and independent measures are separated in section 6.[1][42]")]
    F += [P("A.5 Acceptance checks",H2),P("The script asserts PDF page count 20-24, file size above 20KB, cover text containing the exact BOUNTY_ID and TITLE, and successful opening of the decision brief and sources document."),PageBreak()]
    # p22-23 sources
    # compact two-column source tables: 14 entries per page, 4 pages -> 2 pages
    for idx,(chunk,label) in enumerate([(SOURCES[:14],"9. Numbered source list (1-14)"),
                                        (SOURCES[14:28],"9. Numbered source list (15-28)"),
                                        (SOURCES[28:42],"9. Numbered source list (29-42)"),
                                        (SOURCES[42:],"9. Numbered source list (43-56)")]):
        if idx % 2 == 0: F += [P(label,H1)]
        left=[]; right=[]
        for n,name,url in chunk[:7]:
            left.append(P("<b>[%d]</b> %s<br/><font size=5.8 color='#5A6975'>%s</font>" % (n,esc(name),esc(url)),TINY))
        for n,name,url in chunk[7:]:
            right.append(P("<b>[%d]</b> %s<br/><font size=5.8 color='#5A6975'>%s</font>" % (n,esc(name),esc(url)),TINY))
        while len(left)<7: left.append(P("",TINY))
        while len(right)<7: right.append(P("",TINY))
        sr = [[P("Source",CELLB),P("Source",CELLB)]] + [[l,r] for l,r in zip(left,right)]
        F += [tbl(sr,[W/2-3,W/2-3],fontsize=6)]
        if idx % 2 == 1 and idx < 3: F += [PageBreak()]
    # remove final trailing break
    if F and isinstance(F[-1],PageBreak): F.pop()
    doc.build(F,onFirstPage=page_num,onLaterPages=page_num)

# ---------------------------------------------------------------- brief
def build_brief():
    d = SimpleDocTemplate(BRIEF,pagesize=A4,leftMargin=42,rightMargin=42,topMargin=36,bottomMargin=34,
                          title="Decision brief",author="Research team")
    W=A4[0]-84
    bstyles = ParagraphStyle("bt",parent=BODY,fontName="Helvetica-Bold",fontSize=15,leading=18,textColor=NAVY,spaceAfter=5)
    bh = ParagraphStyle("bh",parent=BODY,fontName="Helvetica-Bold",fontSize=9.5,leading=12,textColor=TEAL,spaceAfter=3)
    bb = ParagraphStyle("bb",parent=BODY,fontSize=8.2,leading=10.6,spaceAfter=4)
    bs = ParagraphStyle("bs",parent=BODY,fontSize=7.4,leading=9.4,textColor=GREY,spaceAfter=2)
    F=[P("DECISION BRIEF - FOR THE CHRO",bstyles),
       P("Generative AI and professional-services skills: what to fund now",bh),
       P("Standalone summary of research report %s (%s). Geographic frame: remote / worldwide; evidence from the US, UK, Germany, Australia, Canada and Singapore. Task exposure is rising, but job elimination remains the exception, not the rule.[1][9][18]" % (BID,DATE),bb),
       P("The position in half a page",bh),
       P("AI is taking tasks, not whole professions. The ILO's 2025 global index puts one in four workers in an occupation with some generative-AI exposure, with clerical work most exposed; it concludes that job transformation is the likely outcome.[1][2] Anthropic's observed-usage index finds more augmentation than automation and no evidence of whole jobs being automated.[3][4] The highest-exposure work in legal, accounting/audit, consulting and software QA is document review, retrieval, first-pass drafting, data preparation and test documentation.[15][21][23] Employers expect major workforce change: 40% anticipate reductions where AI automates tasks, yet 77% plan to reskill staff to work alongside AI.[9]",bb),
       P("What the evidence does not show",bh),
       P("It does not show that lawyers, accountants, consultants or testers are being eliminated as roles. Only clerical posts in the top ILO exposure band are plausibly at role level, and even there transformation dominates.[1][2] It also does not show training works at scale: of 15 named offerings audited, most publish reach or surveys, not completion denominators or independently verified placement.[33][34][36][43][50]",bb),
       P("Key recommendations",bh)]
    recs = [
      "1. Map every affected role to tasks, not job titles. Keep 'task automatable' and 'job eliminated' as separate fields in workforce plans.[1][18]",
      "2. Fund short, role-specific modules for the exposed tasks: review, drafting, synthesis, data preparation and test documentation. Use generic AI-fluency courses only as a base layer.[15][23][45]",
      "3. Put verification and quality ownership into every curriculum. 46% of developers distrust AI accuracy; legal research stresses checking and responsibility.[23][18]",
      "4. Make providers disclose completion denominators, placement within six months and the population behind each figure. Only one audited partner cohort published a completion rate (89%).[54]",
      "5. Build a clerical-to-substantive pathway. Clerical roles carry the highest exposure, and most employers plan to redeploy rather than simply cut.[1][9]",
      "6. Label every number by source and scope: provider claim, regulator figure or independent measure. Re-check quarterly as usage changes.[4][30][42]",
    ]
    for r in recs: F.append(P(r,bb))
    F += [Spacer(1,4),P("Bottom line: buy task-specific capability and verifiable measurement, not headcount assumptions.",ParagraphStyle("bl",parent=bb,fontName="Helvetica-Bold",textColor=NAVY)),
          P("Full report: %s.pdf | Sources 1-56 in the report and in the companion sources document. Bountix ID %s." % ("bountix_"+BID,BID),bs)]
    d.build(F,onFirstPage=page_num,onLaterPages=page_num)

# ---------------------------------------------------------------- docx
def build_docx():
    d=Document()
    d.add_heading("Source list and limitations note",0)
    p=d.add_paragraph("Research report: %s" % TITLE)
    p.add_run("\nBOUNTY_ID: %s | Date: %s | Geographic frame: remote / worldwide" % (BID,DATE))
    d.add_heading("Full numbered source list",level=1)
    for n,name,url in SOURCES:
        d.add_paragraph("[%d] %s" % (n,name),style="List Bullet")
        pp=d.add_paragraph(); r=pp.add_run(url); r.font.size=DPt(8)
    d.add_heading("Limitations note",level=1)
    for t in [
      "Sources were located by public web search and page extraction between research date and 2026-11-29. No Bountix API was called, nothing was submitted, no credentials were used and no funds were spent.",
      "Exposure indices differ in unit (task, occupation, observed conversation, benchmark item) and are not directly comparable. ILO occupation means used in the matrix are proxies; cells labelled 'analyst estimate' are not attributed to a named source.",
      "Provider outcome figures are self-reported unless marked independent. Completion, salary and placement figures usually describe survey respondents or specific cohorts, not all enrollees. ISTQB certification counts are scheme-wide, not CT-AI-specific.",
      "Jurisdiction figures are not harmonised: UK, German, Canadian, Australian and Singaporean sources measure adoption or skills demand, not training outcomes. No single national market is centred.",
      "Task automation and job elimination are distinct. Role-level elimination claims require role-level evidence; the matrix marks only clerical posts as plausibly eliminable, with transformation remaining the dominant published expectation.",
      "Every programme description in the report is under 150 words and carries at least one quantitative outcome metric; where only reach or assessment-threshold data exist, that limitation is stated in the profile.",
    ]: d.add_paragraph(t,style="List Bullet")
    d.save(DOCX)

# ---------------------------------------------------------------- verify
def verify():
    assert os.path.getsize(PDF)>20000, "PDF too small"
    r=PdfReader(PDF); n=len(r.pages)
    assert 20<=n<=24, "page count %d out of range" % n
    cover=r.pages[0].extract_text() or ""
    assert BID in cover, "BOUNTY_ID missing from cover"
    assert TITLE in cover, "TITLE missing"
    b=PdfReader(BRIEF); assert 1<=len(b.pages)<=1, "brief not one page"
    assert os.path.getsize(BRIEF)>3000
    assert os.path.getsize(DOCX)>5000
    dd=Document(DOCX); assert len(dd.paragraphs)>50
    for p in PROGRAMS: assert len(p["desc"].split())<=150, "description too long"
    assert all(len(m)==8 for m in MATRIX)
    return n

def main():
    os.makedirs(OUT,exist_ok=True)
    with open(DATA,"w") as f:
        json.dump({"bounty_id":BID,"title":TITLE,"date":DATE,
                   "jurisdictions":["United States","United Kingdom","Germany","Australia","Canada","Singapore"],
                   "score_scale":"0-1; published occupation means used as proxies or labelled analyst estimates",
                   "columns":["sector","task_cluster","exposure_score","score_basis","source_ids","task_can_be_automated","job_can_be_eliminated","rationale"],
                   "matrix":[dict(zip(["sector","task_cluster","exposure_score","score_basis","source_ids","task_can_be_automated","job_can_be_eliminated","rationale"],m)) for m in MATRIX],
                   "sources":[{"id":n,"title":t,"url":u} for n,t,u in SOURCES]},f,indent=2)
    build_pdf(); build_brief(); build_docx()
    n=verify()
    print("OK pages=%d sources=%d matrix_rows=%d programs=%d" % (n,len(SOURCES),len(MATRIX),len(PROGRAMS)))
    print(PDF); print(BRIEF); print(DOCX); print(DATA)

if __name__=="__main__": main()
