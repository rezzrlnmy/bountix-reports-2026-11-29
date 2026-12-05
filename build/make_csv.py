import csv, os

out = "/root/.hermes/cache/scratch/bountix-reports"
os.makedirs(out, exist_ok=True)

sources = [
    ("Bloom, N., Liang, J., Roberts, J., & Ying, Z. J. (2015)", "Bloom et al.", "peer-reviewed article", "2015", "Remote-work RCT, Ctrip, 249 employees", "13% performance gain (9% minutes, 4% calls/min); attrition halved; promotion rate fell; 22% after reselection"),
    ("Yang, L., Holtz, D., Jaffe, S., et al. (2022)", "Yang et al.", "peer-reviewed article", "2022", "Longitudinal telemetry, Microsoft, 61,182 employees, Jan-Jun 2020", "More static and siloed networks; fewer bridges; synchronous fell, asynchronous rose"),
    ("Baym, N., Bergmann, R., Coleman, A., et al. (2021)", "Microsoft WorkLab", "industry research", "2021", "Microsoft research synthesis, global", "94% more post-meeting follow-up; 63% more chat; 40% more meetings; 50% wanted hybrid"),
    ("Wang, R., Qiu, L., Cranshaw, J., & Zhang, A. X. (2024)", "Wang et al.", "peer-reviewed article", "2024", "13 interviews, survey of 198, five co-design groups", "Meeting-to-async bridging artifacts; five post-meeting information uses"),
    ("Microsoft WorkLab (2022)", "Microsoft WorkLab", "industry research", "2022", "Work Trend Index, 31,102 workers, 31 markets, Jan-Feb 2022", "53% prioritise wellbeing; 52% of Gen Z/Millennials likely to change employers; 43% consider job change"),
    ("Emanuel, N., Harrington, E., & Pallais, A. (2026)", "Emanuel et al.", "peer-reviewed article", "2026", "Randomised field experiment, software engineers, 2019-2022", "18.3% more coding feedback; gains concentrated among less-tenured; experienced engineers write less; proximity complements"),
    ("Mang, C. F., & Anwar, A. (2026)", "Mang & Anwar", "peer-reviewed meta-analysis", "2026", "Meta-analysis, 3,574 estimates, 82 studies", "Small positive average WFH productivity effect; hybrid gains; variation by sex, parental status, region"),
    ("Maity, R., & Lee, K. L. (2025)", "Maity & Lee", "peer-reviewed review", "2025", "Systematic literature review, 12 studies, 2020-2024", "Hybrid most effective for SMEs; digital infrastructure, communication, cybersecurity constraints"),
    ("Atlassian (2024)", "Atlassian", "industry research", "2024", "State of Teams 2024, 5,000 workers, 100 executives, 1M users", "65% respond fast over progress; 50% more time in unnecessary meetings; 5,000 hours freed by one Loom substitution"),
    ("Gallup (2024)", "Gallup", "research institute", "2024", "State of the Global Workplace 2024, 183,000+ business units, 53 industries, 90 countries", "20% loneliness; 25% remote vs 16% onsite; 41% reported a lot of stress"),
    ("Gallup (2025)", "Gallup", "research institute", "2025", "Remote-work paradox analysis", "31% engaged fully remote vs 23% hybrid; 36% thriving remote vs 42% hybrid; stress 45% vs 39%"),
    ("Eurofound (2026)", "Eurofound", "institutional report", "2026", "EU survey and policy analysis", "Flexible work improves working-time quality; frequent out-of-hours contact is a strong negative stressor"),
    ("Eurofound (2021)", "Eurofound", "institutional report", "2021", "Company practice survey", "Home-based teleworkers twice as likely to exceed 48 hours; more free-time work"),
    ("International Labour Organization (2021)", "ILO", "institutional report", "2021", "Global working-from-home analysis", "560 million people working from home in 2020; 25% with children under 12 reported concentration difficulties vs 5%"),
    ("GitLab (2020)", "GitLab", "industry research", "2020", "Remote Work Report, 3,000 professionals, 30 Jan-10 Feb 2020", "56% fully remote, 12% synced to one time zone; 50% default to documents; 87% satisfied with tools"),
    ("Cucolaş, A.-A., & Russo, D. (2023)", "Cucolaş & Russo", "peer-reviewed article", "2023", "Multi-method Scrum project study", "Scrum mediates WFH success; async made meetings formal; response-time uncertainty; inconclusive on async outcomes"),
    ("Ishikura, H. (2026)", "Ishikura", "peer-reviewed article", "2026", "Full remote company, Japan", "Experienced teammates increase productivity in fully remote work"),
    ("Rishani, M., Hoever, I. J., & van Dierendonck, D. (2025)", "Rishani et al.", "peer-reviewed article", "2025", "176 student teams", "Higher multiteaming demands -> more asynchronous communication -> lower creativity via information elaboration (r=-0.23, p=0.003)"),
    ("Sustainability (2025)", "Sustainability (MDPI)", "peer-reviewed article", "2025", "Survey of 447 US remote workers", "Communication technology use relates to role clarity, coworker support and overload; demands-resources mediation"),
    ("Journal of General Internal Medicine (2025)", "JGIM", "peer-reviewed article", "2025", "Ambient/async work-time intervention in ambulatory practices", "Scheduled async time improved satisfaction and retention without reducing care quality; modest visit-volume decline"),
    ("Advancing virtual and hybrid team well-being through a job demand-resources lens (2025)", "PMC11916424", "peer-reviewed article", "2025", "Team-level JD-R analysis, PubMed Central", "Gain/loss cycles at team level; communication charters; replace inefficient sync formats with async updates"),
]
with open(os.path.join(out, "sources.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source", "short_name", "type", "year", "design_sample", "figures_attributed"])
    w.writerows(sources)

evidence = [
    ("E1", "Bloom et al. 2015", "individual output", "randomised trial", "strong for the setting", "13% performance increase; 9% from minutes, 4% from calls per minute; attrition halved; promotion rate fell; 22% after self-selection"),
    ("E2", "Yang et al. 2022", "collaboration structure", "observational telemetry", "moderate", "61,182 employees; networks more static and siloed; fewer bridges; synchronous communication decreased and asynchronous increased"),
    ("E3", "Microsoft WorkLab 2021", "meeting and follow-up load", "internal research synthesis", "weak (self-report, no control)", "94% report more post-meeting follow-up; 63% more personal chat; 40% more additional meetings; over half spent more time preparing"),
    ("E4", "Wang et al. 2024", "meeting-to-async bridging", "qualitative + design", "emerging", "13 interviews; survey of 198; five co-design groups; five post-meeting information uses"),
    ("E5", "Microsoft WorkLab 2022", "priorities and expectations", "survey", "weak (vendor)", "31,102 workers, 31 markets; 53% prioritise health and wellbeing; 52% of Gen Z/Millennials likely to change employers"),
    ("E6", "Emanuel et al. 2026", "individual and team output", "randomised field experiment", "strong", "18.3% more coding feedback; gains concentrated among less-tenured; experienced engineers write less; proximity complements rather than substitutes"),
    ("E7", "Mang & Anwar 2026", "productivity (aggregate)", "meta-analysis", "moderate (heterogeneous)", "3,574 estimates, 82 studies; small positive average effect; hybrid benefits concentrated; variation by sex, parental status, region"),
    ("E8", "Maity & Lee 2025", "SME productivity", "systematic review", "moderate (12 studies)", "hybrid most effective; digital infrastructure, communication and cybersecurity constraints"),
    ("E9", "Atlassian 2024", "meeting behaviour", "vendor survey + case", "weak (vendor)", "65% prioritise fast response over progress; 50% more time in unnecessary meetings; 43% replaced a meeting with a Loom, 5,000 hours freed"),
    ("E10", "Gallup 2024", "well-being and loneliness", "survey + meta-analysis", "moderate", "20% reported a lot of loneliness; 25% remote vs 16% onsite; 41% reported a lot of stress"),
    ("E11", "Gallup 2025", "engagement and well-being", "survey", "moderate (cross-sectional)", "31% engaged fully remote vs 23% hybrid; 36% thriving vs 42% hybrid; stress 45% vs 39%; loneliness 27% vs 23%"),
    ("E12", "Eurofound 2026", "working-time quality and stress", "survey + policy analysis", "moderate", "flexible work associated with better working-time quality and lower burnout; frequent out-of-hours contact a strong negative stressor"),
    ("E13", "Eurofound 2021", "working time limits", "company survey", "weak-moderate", "home-based teleworkers twice as likely to exceed 48 hours; more free-time work"),
    ("E14", "ILO 2021", "home work prevalence and burden", "analysis of surveys", "moderate", "560 million working from home in 2020; 25% with children under 12 reported concentration difficulties vs 5%"),
    ("E15", "GitLab 2020", "adoption practices", "survey", "weak (self-selected)", "3,000 professionals; 56% fully remote and 12% synced to one time zone; 50% default to shared documents; 87% satisfied with tools"),
    ("E16", "Cucolaş & Russo 2023", "project success and communication", "multi-method", "moderate", "WFH and Scrum contribute to success with Scrum as mediator; async made meetings formal; response-time uncertainty; inconclusive on async"),
    ("E17", "Ishikura 2026", "individual productivity", "company study", "weak-moderate (single firm)", "Experienced teammates increase productivity in a fully remote company"),
    ("E18", "Rishani et al. 2025", "team creativity", "experiment/observation", "moderate", "176 student teams; multiteaming demands -> more async -> lower creativity via information elaboration (r=-0.23, p=0.003)"),
    ("E19", "Sustainability 2025", "communication technology and overload", "survey", "moderate (cross-sectional)", "447 US remote workers; demands-resources mediation; piled-up tasks and information to manage"),
    ("E20", "JGIM 2025", "satisfaction and retention", "practice intervention", "moderate", "Scheduled async time improved satisfaction and retention without reducing care quality; modest visit-volume and access declines"),
    ("E21", "PMC11916424 2025", "team well-being", "team-level analysis", "moderate", "Gain/loss cycles; communication charters; replace inefficient sync formats with async updates"),
]
with open(os.path.join(out, "evidence_register.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "source", "outcome_domain", "design", "grade", "claim"])
    w.writerows(evidence)

print("sources.csv rows:", len(sources), "evidence rows:", len(evidence))
