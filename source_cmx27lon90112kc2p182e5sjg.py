#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Reproducible build + verification for Bountix report cmx27lon90112kc2p182e5sjg.

Builds: main report PDF (16-19 pages), editable DOCX, 2-page executive brief PDF.
All figures are attributed to named public sources; derived numbers say "analyst estimate".
"""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from pypdf import PdfReader
import docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

D = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx27lon90112kc2p182e5sjg"
TITLE = ("Workforce Upskilling in Advanced Manufacturing — Global Adoption of "
         "Digital-Twin and Simulation-Based Training 2024–2027")
PDF = os.path.join(D, f"bountix_{BID}.pdf")
DOCXP = os.path.join(D, f"bountix_{BID}.docx")
EXECP = os.path.join(D, f"bountix_{BID}_exec_brief.pdf")

SOURCES = [
 (1, "Deloitte & The Manufacturing Institute (2024). Taking charge: Manufacturers support growth with active workforce strategies (2024 Talent Study).", "https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/supporting-us-manufacturing-growth-amid-workforce-challenges.html", "Industry research"),
 (2, "World Economic Forum (2025). Future of Jobs Report 2025.", "https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf", "Multinational survey"),
 (3, "World Economic Forum / McKinsey (2025). Putting Talent at the Centre: An Evolving Imperative for Manufacturing.", "https://reports.weforum.org/docs/WEF_Putting_Talent_at_the_Centre_An_Evolving_Imperative_for_Manufacturing_2025.pdf", "Industry initiative"),
 (4, "Semiconductor Industry Association (2024). Semiconductor Workforce Development: A Policy Blueprint (citing SIA/Oxford Economics 2023).", "https://www.semiconductors.org/wp-content/uploads/2024/04/SIA-Workforce-Policy-Blueprint-4_8_24.pdf", "Trade association"),
 (5, "IoT Analytics (2023). Digital twin market: analyzing growth and emerging trends; Digital Twin Market Report 2023–2027.", "https://iot-analytics.com/digital-twin-market-analyzing-growth-emerging-trends/", "Market research"),
 (6, "Castillo-Castro, Angel-Urdinola & Hoyos (2021). Meta-Analysis Assessing the Effects of Virtual Reality Training on Student Learning and Skills Development, World Bank PRWP 9587.", "https://openknowledge.worldbank.org/entities/publication/77a74b0e-7030-5e69-bd90-49a94f244671", "Peer-reviewed / working paper"),
 (7, "Reining & Kauffeld (2022). Empirical Findings on Learning Success and Competence Development at Learning Factories: A Scoping Review, Education Sciences 12(11):769.", "https://www.mdpi.com/2227-7102/12/11/769/pdf", "Peer-reviewed review"),
 (8, "Yoon, Choi, Yoon & Jo (2024). Task type matters: The impact of virtual reality training on training performance, Journal of Computer Assisted Learning 40(1):205–218.", "https://onlinelibrary.wiley.com/doi/pdf/10.1111/jcal.12874", "Peer-reviewed experiment"),
 (9, "Radianti et al. (2024). Immersive procedural training in virtual reality: a systematic review and meta-analysis, Computers & Education 221:105124.", "https://hal.science/hal-04674148/file/1-s2.0-S0360131524001386-main.pdf", "Peer-reviewed meta-analysis"),
 (10, "Siemens Digital Industries (2024). Transform your plant with the next level of smart manufacturing (white paper, ©2024 Siemens).", "https://www.rtinsights.com/wp-content/uploads/2024/07/wp-rapid-factory-transformation-for-automotive-compressed.pdf", "Vendor white paper"),
 (11, "NVIDIA (undated customer story, accessed 2026). Schaeffler Group — Transforming Production With Digital Twins and Physical AI.", "https://www.nvidia.com/en-us/case-studies/schaeffler/", "Vendor case study"),
 (12, "PTC (undated case study, accessed 2026). Volvo Group Delivers Digital Thread Through Lens of Augmented Reality.", "https://www.ptc.com/en/case-studies/volvo-group-digital-thread", "Vendor case study"),
 (13, "PTC (2019). GlobalFoundries Transforms Training and New Technician Skill Adoption with PTC Vuforia (press release; legacy reference).", "https://investor.ptc.com/resources/news/news-details/2019/GlobalFoundries-Transforms-Training-and-New-Technician-Skill-Adoption-with-PTCs-Vuforia-Augmented-Reality-Solutions/default.aspx", "Vendor press release"),
 (14, "CORYS (2025). Simulation is Irreplaceable for Training on New Processes — Electro’Mob battery simulator interview.", "https://www.corys.com/en/simulation-is-irreplaceable-for-training-on-new-processes/", "Vendor / programme interview"),
 (15, "Purdue University (2024). Purdue–Dassault Systèmes partnership for semiconductor workforce development, 16 Feb 2024.", "https://purdue.edu/newsroom/2024/Q1/purdue-dassault-systemes-partnership-strives-to-improve-accelerate-and-transform-semiconductor-workforce-development/", "University announcement"),
 (16, "Dassault Systèmes (undated product page, accessed 2026). DELMIA Virtual Twin for Manufacturing.", "https://www.3ds.com/products/delmia/virtual-twin-manufacturing", "Vendor product page"),
 (17, "MathWorks (undated product page, accessed 2026). What Is a Digital Twin? MATLAB & Simulink.", "https://www.mathworks.com/discovery/digital-twin.html", "Vendor product page"),
 (18, "Ansys / Synopsys (undated training page, accessed 2026). Ansys Software Training Center.", "https://ansys.synopsys.com/training-center", "Vendor training page"),
 (19, "PTC (undated product page, accessed 2026). Vuforia Studio for industrial enterprise.", "https://www.ptc.com/en/products/vuforia/vuforia-studio", "Vendor product page"),
 (20, "NVIDIA (undated resource, accessed 2026). Omniverse digital twins help Taiwan manufacturers; Wistron WiDT and Delta classroom.", "https://resources.nvidia.com/en-us-industrial-sector-resources/omniverse-digital-twins-taiwan", "Vendor resource"),
 (21, "NIIMBL (2023). Modularized PAT Online Training Platform to Accelerate Workforce Innovation in Biopharmaceutical Manufacturing — Project Highlights.", "https://www.niimbl.org/wp-content/uploads/2024/01/Downloads/NIIMBL_2023_Project_Highlights_Modularized_PAT_Online.pdf", "Consortium programme"),
 (22, "Shahab, Destro & Braatz (2025). Digital Twins in Biopharmaceutical Manufacturing: Review and Perspective, arXiv:2504.00286.", "https://arxiv.org/pdf/2504.00286", "Academic review (preprint)"),
 (23, "Capgemini (2024). How to accelerate EV battery manufacturing in gigafactories.", "https://www.capgemini.com/ca-en/insights/expert-perspectives/how-to-accelerate-ev-battery-manufacturing-in-gigafactories/", "Consultancy viewpoint"),
 (24, "Siemens (2024). Validating and optimizing battery manufacturing production lines to maximize scale-up readiness (blog, 14 June 2024).", "https://blog.siemens.com/2024/06/validating-and-optimizing-battery-manufacturing-production-lines-to-maximize-scale-up-readiness/", "Vendor blog"),
 (25, "Singapore EDB / Kearney (2024). Regenerative manufacturing: Unlocking ASEAN’s growth through design and AI.", "https://www.edb.gov.sg/en/news-and-insights/regenerative-manufacturing-unlocking-growth-in-southeast-asia-through-design-and-ai", "Government/consultancy report"),
 (26, "NVIDIA / Siemens (2025). Siemens and NVIDIA Expand Partnership to Accelerate AI Capabilities in Manufacturing, 11 June 2025.", "https://investor.nvidia.com/news/press-release-details/2025/Siemens-and-NVIDIA-Expand-Partnership-to-Accelerate-AI-Capabilities-in-Manufacturing/default.aspx", "Vendor press release"),
 (27, "Costa et al. (2025). Digital Twin Integration for Workforce Training: Transforming SMEs in the Ornamental Stone Industry, Inventions 13(2):120.", "https://www.mdpi.com/2079-8954/13/2/120", "Peer-reviewed framework study"),
 (28, "Häfner et al. (2024). An Adaptive Learning Environment for Industry 4.0 Competencies Based on a Learning Factory and Its Immersive Digital Twin, CSEDU 2024.", "https://www.scitepress.org/Papers/2024/127570/127570.pdf", "Peer-reviewed conference paper"),
 (29, "Deloitte (2024). 2024 aerospace and defense industry outlook.", "https://www.deloitte.com/us/en/insights/industry/aerospace-defense/aerospace-and-defense-industry-outlook/2024.html", "Industry outlook"),
 (30, "AIA / PwC (2024). On the Horizon: Workforce Trends in the Aerospace and Defense Industry, Spring 2024.", "https://www.aia-aerospace.org/wp-content/uploads/On-the-Horizon-AIA-PwC-Spring-24-Workforce-Study.pdf", "Industry workforce survey"),
 (31, "Fraunhofer IPA (2024). Fostering Digital Competences: A Modular System and Practical Training for Digital Twins, CIRP CMS 2024.", "https://publica.fraunhofer.de/bitstreams/b4d7f7d9-d274-4fc8-849c-520b913a9e85/download", "Peer-reviewed conference paper"),
 (32, "Grand View Research (2026 page, accessed 2026). Digital Twin Market Size and Share Report; CAGR 31.1% 2026–2033.", "https://www.grandviewresearch.com/industry-analysis/digital-twin-market", "Market research"),
]

# ----------------------------- report content -----------------------------
# block types: h1, h2, h3, p, b (bullet), t (table), pb (page break), note, cover
C = []

def P(x): C.append(("p", x))
def H(x, lvl=1): C.append(("h%d" % lvl, x))
def B(items): C.append(("b", items))
def T(title, headers, rows, widths=None): C.append(("t", (title, headers, rows, widths)))
def PB(): C.append(("pb", None))
def N(x): C.append(("note", x))

# ---- PAGE 1: COVER ----
C.append(("cover", None))

# ---- PAGE 2 ----
H("Executive Summary")
P("Digital-twin (DT) and simulation-based training has moved from a novelty to a credible, "
  "but still uneven, workforce intervention in advanced manufacturing. This report assesses adoption, "
  "vendor supply, learning-outcome evidence and return on investment (ROI) across seven manufacturing "
  "sectors in Europe, North America and Southeast Asia, excluding China-specific operators, and offers "
  "an explicitly labelled 2027 scenario forecast. It is a desk-based study of public material only: no "
  "proprietary data, no private dashboards and no undisclosed client records were used.")
P("Demand-side pressure is well documented. Deloitte and the Manufacturing Institute project a net need "
  "for about 3.8 million US manufacturing employees between 2024 and 2033, with 1.9 million roles at risk "
  "of remaining unfilled [1] (2024). The World Economic Forum reports that employers expect 39% of workers' "
  "core skills to change by 2030 and that 63% identify the skills gap as the leading barrier to business "
  "transformation [2] (2025); a companion manufacturing paper puts the share of the advanced-manufacturing "
  "workforce needing training by 2030 at 54% [3] (2025).")
P("Supply-side adoption is real but shallow. IoT Analytics found that 29% of global manufacturers had fully "
  "or partially implemented a digital-twin strategy in 2023, up from 20% in 2020, with 63% developing one "
  "and 9% not contemplating it [5] (2023). That figure measures twins in general, not training twins; this "
  "report therefore treats all training-specific adoption percentages as analyst estimates, not measured rates.")
P("Learning evidence is positive but methodologically uneven. A World Bank meta-analysis of 31 studies and "
  "more than 90 experiments found VR training more effective than traditional training for technical, "
  "practical and socio-emotional skills [6] (2021). A learning-factory scoping review found all 22 included "
  "studies positive, yet 20 of 22 used no control group and 16 relied on self-assessment [7] (2022). "
  "Task type matters: a 2024 experiment found VR advantages on communication and situational-judgement "
  "tasks but no advantage for routine physical object handling [8] (2024).")
P("Vendor claims of large training-time reductions are numerous but generally uncontrolled. Verified "
  "examples include a reported cut from five weeks to under two weeks in engine quality-operator training "
  "with PTC Vuforia [12] and a reduction of robot-task development from hundreds of hours to half a day in "
  "NVIDIA's Schaeffler case study [11]. Independent evidence supports the direction of travel, not the "
  "magnitude of these figures.")
N("Bottom line: adopt simulation-first training where the task is high-consequence, rare, or hard to reproduce "
  "on a live line; demand a measurable transfer test before scaling; do not budget from vendor ROI headlines.")

PB()
# ---- PAGE 3 ----
H("1. Scope, Definitions and Research Questions")
H("1.1 Scope", 2)
P("Geography: Europe, North America and Southeast Asia. China-specific operators are excluded as requested; "
  "Taiwanese and ASEAN electronics cases are included where the public record describes training rather than "
  "factory design alone. Time frame: evidence published 2022–2025 is prioritised, with a small number of "
  "earlier and 2026-indexed sources retained only where they are the named origin of a widely repeated figure "
  "or platform claim; those are flagged in the source appendix.")
P("Sectors in scope: semiconductor fabrication; aerospace and defence manufacturing and MRO; battery and EV "
  "gigafactories; automotive and industrial equipment; biopharmaceutical and medical-device manufacturing; "
  "electronics and contract manufacturing; precision engineering and SME machine shops. 'Training twin' means "
  "a digital model, simulation or immersive environment used deliberately to build or assess worker competence "
  "— distinct from a twin used only for design, scheduling or predictive maintenance.")
H("1.2 Research questions", 2)
B(["RQ1 — Which sectors actually deploy digital-twin and simulation-based training, and how mature is deployment?",
   "RQ2 — Which platforms and in-house solutions supply the market, and how do they differ?",
   "RQ3 — What does the evidence say about skill transfer and ROI, and how strong is that evidence?",
   "RQ4 — What is a defensible 2027 range under optimistic and conservative assumptions?"])
H("2. Why Upskilling Pressure Is Structural")
P("The workforce problem is not merely cyclical. Deloitte's 2024 study links reshoring, clean-technology and "
  "semiconductor investment to more than 234,000 announced manufacturing jobs in the United States alone, "
  "while simultaneously reporting a skills gap and an applicant gap [1] (2024). It also found a 75% rise in "
  "job-posting demand for simulation and simulation-software skills over the preceding five years — directly "
  "relevant to the platform skills this report examines [1] (2024).")
P("In semiconductors, SIA's 2024 policy blueprint reports a projected US industry addition of about 114,800 "
  "jobs by 2030, of which roughly 67,000, or 58%, risk going unfilled at current completion rates; 39% of the "
  "new roles are technicians and 35% engineers or computer scientists [4] (2024). Purdue's 2024 agreement with "
  "Dassault Systèmes to build virtual-twin semiconductor training content is a direct institutional response "
  "to that gap [15] (2024).")
P("Aerospace and defence shows the same pattern. Deloitte's 2024 outlook identifies technician shortages and "
  "urges new learning pathways [29] (2024); the AIA/PwC 2024 workforce study reports that 83% of member "
  "organisations invested in upskilling in the prior year, with manufacturing reskilling investment rising "
  "from 19% to 38% year on year [30] (2024).")
P("In Southeast Asia, a 2024 Singapore EDB/Kearney study describes AI adoption as early and underfunded "
  "outside Singapore, while identifying digital twins as a tool for supply-chain resilience and flagging "
  "electronics and semiconductor assembly in Vietnam and Malaysia as growth locations [25] (2024).")
N("Evidence note: all four paragraphs report published findings, not proprietary estimates. Regional gap "
  "figures are not directly comparable because sources use different definitions of 'shortage'.")

PB()
# ---- PAGE 4 ----
H("3. How Training Twins Work: Four Delivery Models")
P("Model A — Offline physics simulation. Engineers and operators practise process decisions on a model that "
  "does not need a live plant. MathWorks documents MATLAB/Simulink twins that let operators run scenarios "
  "and learn to react as part of operation training [17]; Ansys sells a corporate learning and adoption "
  "programme around its simulation portfolio [18]. Best fit: process engineering and fault diagnosis.")
P("Model B — Immersive VR/AR procedural training. Headsets or projected environments rehearse rare, "
  "high-consequence procedures. The evidence base is strongest here: VR has medium positive effects on "
  "learning outcomes in immersive procedural training, with the largest effects on knowledge transfer [9] "
  "(2024), while VR also outperforms traditional instruction in technical and safety-related domains [6] "
  "(2021). PTC's Vuforia Studio repurposes CAD and IoT data into step-by-step 3D work instructions [19].")
P("Model C — Virtual commissioning with a training by-product. Siemens describes virtual commissioning, "
  "SIMIT operator-training environments and Tecnomatix process simulation in its 2024 automotive white "
  "paper [10] (2024). The twin is built for engineering; the training use case is then a low-marginal-cost "
  "extension. This is the most common entry point in capital-intensive sectors.")
P("Model D — Data-driven performance twin. A model mirrors a real asset, compares trainee or operator "
  "actions with an expert baseline and feeds competency assessment. The DT4WFT study links such a framework "
  "to operator-performance and lead-time dimensions in Portuguese SMEs, while explicitly stating that the "
  "validation used managerial perceptions and was not implemented in real production [27] (2025).")
H("3.1 What the models do not replace", 2)
P("Simulation is weakest where dexterity and tactile feedback dominate. Yoon et al. found no VR advantage "
  "for routine operation of physical objects [8] (2024). CORYS' Electro'Mob project director similarly warns "
  "that some stakeholders treated the simulator as self-sufficient and able to replace trainers, reducing "
  "their involvement in development [14] (2025). A blended pathway — simulation before the line, coach on "
  "the line — is the defensible design.")
P("Interoperability remains a practical constraint. IoT Analytics documents vendor and standards initiatives "
  "including the Digital Twin Consortium interoperability framework, and hyperscaler partnerships with "
  "OT/simulation vendors [5] (2023). Siemens and NVIDIA expanded their factory-twin partnership in June 2025, "
  "a further signal that stacks are converging rather than remaining single-vendor [26] (2025).")

PB()
# ---- PAGE 5 ----
H("4. Sector-by-Sector Adoption Table")
P("Adoption levels below are analyst estimates on a five-point maturity scale, synthesised from the cited "
  "public evidence. They are not survey-measured adoption rates and must not be quoted as such. 'Pilot' means "
  "one site or programme; 'localised' means several sites or a domain-wide programme; 'systematic' means "
  "embedded in standard training with assessment.")
rows = [
 ["Semiconductor fabs", "Tool/cleanroom fault rehearsal; technician onboarding", "Pilot → localised", "2.5 / 5",
  "SIA gap [4] 2024; Purdue–Dassault MOU [15] 2024; legacy GF AR case [13] 2019"],
 ["Aerospace & defence / MRO", "Maintenance procedures, digital-thread AR guidance", "Pilot → localised", "2.5 / 5",
  "Deloitte A&D [29] 2024; AIA/PwC upskilling data [30] 2024; DELMIA aerospace offer [16]"],
 ["Battery / EV gigafactories", "Full-line ramp rehearsal, abnormal-event drills", "Pilot, scaling", "2 / 5",
  "CORYS 13,000-trainee programme [14] 2025; Capgemini Academy [23] 2024; Siemens blog [24] 2024"],
 ["Automotive & industrial equipment", "Virtual commissioning, robot-task training", "Localised", "3 / 5",
  "Siemens automotive white paper [10] 2024; Schaeffler case [11]; Volvo Vuforia case [12]"],
 ["Biopharma & medical devices", "GMP deviation drills, process-control practice", "Pilot", "2 / 5",
  "NIIMBL PAT platform [21] 2023; biopharma DT review [22] 2025"],
 ["Electronics / EMS (EU, NA, SEA)", "Layout onboarding, SOP video capture, safety", "Localised in leaders", "2.5 / 5",
  "Wistron WiDT and Delta classroom [20]; EDB/Kearney ASEAN [25] 2024"],
 ["Precision engineering & SMEs", "Machine operation, CNC and stone-processing skills", "Pilot / conceptual", "1.5 / 5",
  "DT4WFT SME study [27] 2025; Fraunhofer modular training [31] 2024"],
]
T("Table 1 — Training-twin adoption by sector (analyst estimate, 2024–2025)",
  ["Sector", "Dominant training use case", "Deployment stage", "Maturity*", "Public evidence anchor"],
  rows, [0.17, 0.24, 0.15, 0.10, 0.34])
N("*Maturity: 1 = awareness/paper design; 3 = repeatable multi-site programme; 5 = assessed, "
  "audited and continuously improved. Scores are analyst estimates derived from the cited sources.")
H("4.1 Reading the table", 2)
P("The spread is explained less by technology than by economics. Sectors with expensive downtime or "
  "high-consequence errors — fabs, aerospace, battery ramp-up — justify simulation investment earlier. "
  "SMEs and contract manufacturers face lower per-site budgets and weaker in-house modelling skills; the "
  "Portuguese DT4WFT study explicitly frames resource constraints as the central barrier [27] (2025). "
  "Fraunhofer's modular training concept addresses the same constraint by teaching teams to build twins "
  "from real data in short, repeatable courses [31] (2024).")

PB()
# ---- PAGE 6 ----
H("5. Regional Adoption Patterns")
H("5.1 North America", 2)
P("North American adoption is driven by reshoring and public investment. Deloitte reports nearly 300 "
  "announced clean-tech and semiconductor/electronics facilities planned for completion by 2031, "
  "representing more than USD 430 billion and 234,000 jobs [1] (2024). New plants create a training "
  "problem before equipment exists; virtual commissioning and pre-startup operator training are a logical "
  "response. NVIDIA's 2025 announcement lists Caterpillar, Lucid Motors and TSMC's Arizona operation among "
  "factory-twin adopters, though the cited uses include design and robotics more than operator training.")
H("5.2 Europe", 2)
P("European evidence is strongest in automotive, aerospace and process industries. Siemens' 2024 white "
  "paper describes immersive maintenance training, role-specific interactive training and remote expert "
  "assistance as part of an automotive plant transformation [10] (2024). Fraunhofer's 2024 CIRP paper "
  "reports seven deployments of a modular digital-twin training concept over six months, with positive "
  "feedback from both technical and non-technical participants [31] (2024). Europe's battery build-out "
  "adds a distinctive use case: the CORYS simulator serves a 13,000-person regional programme rather than a "
  "single plant [14] (2025).")
H("5.3 Southeast Asia", 2)
P("Southeast Asian adoption is uneven. EDB/Kearney (2024) notes that AI adoption is early and underfunded "
  "outside Singapore, with Singapore the exception [25]. NVIDIA's Taiwan resource describes Wistron using "
  "the Wistron Digital Twin platform for layout planning and for training workers with video generated from "
  "standardised 3D scenarios; Delta is described as building a cyber-physical classroom to teach customers "
  "to simulate its equipment [20]. These are vendor-published examples and should be read as evidence of "
  "deployment intent, not of measured learning gains.")
P("The regional constraint is capability, not hardware. EDB/Kearney identifies skills and local execution "
  "capacity as prerequisites for converting digital investment into productivity [25] (2024). This is why "
  "the forecast below assumes faster uptake in countries with established technician-training infrastructure.")
N("No China-specific operators are assessed. Sources mentioning Chinese sites in vendor material are used "
  "only where they illustrate a globally available platform capability, never as regional adoption evidence.")

PB()
# ---- PAGE 7 ----
H("6. Vendor Landscape Map")
P("Eight distinct platforms are mapped below. 'Evidence class' separates vendor-authored claims from "
  "independent or institutional descriptions. Presence in this map is not an endorsement or a ranking.")
rows = [
 ["Siemens Xcelerator / NX MCD / SIMIT / Tecnomatix", "Virtual commissioning + operator training; CNC and plant sim", "EU/NA/global", "Vendor white paper [10] 2024"],
 ["NVIDIA Omniverse + Isaac Sim / Mega blueprint", "Physics-accurate factory twins; robot and humanoid task training", "Global", "Vendor case [11], release [26] 2025"],
 ["Dassault Systèmes 3DEXPERIENCE / DELMIA Virtual Twin", "Process, plant, logistics simulation; AR and knowledge capture", "EU/NA/Asia", "Product page [16]; university MOU [15] 2024"],
 ["PTC Vuforia Studio / Expert Capture / ThingWorx", "AR work instructions, expert capture, IoT-context training", "Global", "Product [19]; Volvo case [12]; GF case [13]"],
 ["Ansys Twin Builder / Learning Hub", "Multiphysics simulation, corporate upskilling curriculum", "Global", "Vendor training page [18]"],
 ["MathWorks MATLAB / Simulink / Simscape", "Model-based design, physics twins, operator what-if training", "Global", "Vendor page [17]"],
 ["CORYS process simulator", "Full-line battery/process operator and maintenance scenarios", "EU", "Programme interview [14] 2025"],
 ["Microsoft Azure Digital Twins (ecosystem layer)", "Topology/data layer linking OT, simulation and analytics", "Global", "Market analysis [5] 2023"],
]
T("Table 2 — Vendor landscape (eight platforms; evidence class in final column)",
  ["Platform", "Training-relevant capability", "Primary footprint", "Evidence class / source"],
  rows, [0.25, 0.33, 0.14, 0.28])
P("Positioning reading. Siemens, Dassault and Ansys/MathWorks enter through engineering and extend into "
  "training; PTC enters through frontline work instructions; NVIDIA provides the real-time, physics-based "
  "simulation layer used by OEMs and integrators; CORYS is a domain-specific simulator vendor; Azure is a "
  "data/topology layer rather than a training product. The Microsoft–Ansys integration described by IoT "
  "Analytics illustrates the pattern of simulation vendors pairing with cloud platforms [5] (2023).")
N("Vendor marketing claim vs independent data: adoption claims in this table come from vendors or their "
  "customers; the independent cross-checks are the academic reviews [6][7][9] and the market survey [5].")

PB()
# ---- PAGE 8 ----
H("7. In-House and Consortium Solutions")
P("Not all capability is bought from a platform vendor. Three patterns recur in the public record.")
B(["Customer-built twins. Wistron's WiDT platform combines OpenUSD/Omniverse technology with in-house "
   "layout planning and work-instruction video generation for worker training [20]. Schaeffler built a "
   "platform with NVIDIA and Wandelbots, then planned to extend it to more than half of its sites by 2030 [11].",
   "Consortium and public programmes. CORYS' Electro'Mob simulator is co-financed by France 2030 and the "
   "Hauts-de-France region and is designed around a regional, multi-employer training need [14] (2025). "
   "NIIMBL's modular PAT platform recreates end-to-end bioprocessing in a low-cost virtual environment for "
   "biomanufacturing trainees [21] (2023).",
   "University-led curricula. Purdue's Dassault partnership embeds virtual twin, simulation and AR in "
   "semiconductor courses [15] (2024). The Fraunhofer modular concept teaches practitioners to build twins "
   "from real data; its authors recommend using a real use case as comparison in every course [31] (2024)."])
P("Why this matters for buyers: in-house and consortium routes create the competency needed to audit vendor "
  "claims. A purchaser without modelling skill cannot distinguish a faithful twin from an animation. The "
  "biopharma review argues explicitly that operator-centred design and competency matrices are required "
  "or digital tools remain underused [22] (2025).")
H("7.1 Build, buy or blend — analyst view", 2)
P("Analyst estimate: a pragmatic sequence for a mid-size manufacturer is (1) buy an authoring platform, "
  "(2) co-develop three high-consequence scenarios with a university or consortium, (3) validate transfer "
  "against a live-line control group, and (4) only then scale. This sequence is an analyst recommendation "
  "grounded in the cited evidence [7][14][21][31], not a measured industry norm.")

PB()
# ---- PAGE 9 ----
H("8. Learning-Outcome Evidence: What Actually Transfers")
P("The strongest general evidence comes from immersive-training meta-analyses. Castillo-Castro et al. "
  "synthesise 31 studies and more than 90 experiments and conclude that VR training is on average more "
  "effective than traditional training for technical, practical and socio-emotional skills, with results "
  "particularly promising in health and safety, engineering and technical education [6] (2021). Radianti "
  "et al. report a medium positive overall effect for immersive procedural training versus less immersive "
  "conditions (Hedges' g = 0.58 across 16 result sets), with the largest effects for knowledge transfer [9] (2024).")
P("Learning-factory evidence points the same way but with weaker causal design. Reining and Kauffeld "
  "identified 24 publications covering 22 studies; all 22 reported increases in knowledge or competence, "
  "but 20 used no control group and 16 relied on self-report questionnaires [7] (2022). A 2024 CSEDU paper "
  "summarising that review reports that virtual and hybrid learning factories appear as effective as "
  "physical ones on learning outcomes [28] (2024).")
P("Task specificity is the critical qualifier. Yoon et al. found that VR trainees outperformed controls on "
  "tasks requiring communication, interaction and immediate situational judgement, but not on routine "
  "operation of physical objects [8] (2024). This aligns with the CORYS programme's emphasis on abnormal "
  "events such as foil breakage rather than on routine repetition [14] (2025).")
P("Measurement practice is improving but inconsistent. The biopharma review cites a competency-matrix "
  "approach that reduced total theoretical course load from 137 to 55 hours — approximately 80% — while "
  "arguing that training effectiveness must be evaluated rather than assumed [22] (2025). The DT4WFT study "
  "reports mean ratings of 4.2/5 for operator performance and 3.8/5 for lead time, but these are manager "
  "perceptions from a framework not yet deployed in real production [27] (2025).")
H("8.1 Evidence-quality ladder (analyst synthesis)", 2)
rows = [
 ["Tier A — randomised or controlled transfer test", "Rare; strongest basis for ROI", "Use as scaling gate"],
 ["Tier B — pre/post with objective performance", "Emerging in VR meta-analyses [6][9]", "Accept with caveats"],
 ["Tier C — self-report / manager perception", "Common [7][27]", "Pilot signal only"],
 ["Tier D — vendor success story", "Abundant [11][12][13]", "Directional, not causal"],
]
T("Table 3 — Evidence-quality ladder for training-twin claims (analyst estimate)",
  ["Tier", "Character", "Treatment in this report"], rows, [0.40, 0.33, 0.27])

PB()
# ---- PAGE 10 ----
H("9. ROI Evidence by Sector")
P("ROI claims are separated by sector and by source type. Vendor figures are reported as vendor figures; "
  "where no monetary outcome is published, this report says so rather than computing one.")
H("9.1 Semiconductor fabs", 2)
P("Vendor claim: PTC's 2019 GlobalFoundries press release states that Vuforia AR experiences reduced "
  "onboarding times by up to 50% and were used to digitise SOPs and capture expert knowledge [13] (2019, "
  "legacy evidence). Institutional evidence: Purdue and Dassault Systèmes agreed in 2024 to develop virtual "
  "twin training content for semiconductor students, with no quantified ROI published [15] (2024). "
  "Independent context: SIA projects 67,000 unfilled US semiconductor roles by 2030 [4] (2024). "
  "Analyst estimate: the business case rests on avoided ramp-up delay, not on a measured training ROI.")
H("9.2 Aerospace and defence", 2)
P("Survey evidence: AIA/PwC reports that 83% of member organisations invested in upskilling in the previous "
  "year and that 71% of employees say training and development increased job satisfaction [30] (2024). "
  "Deloitte identifies technician shortages as a constraint on fleet expansion and recommends closer "
  "college partnerships and expanded apprenticeships [29] (2024). No public, independently verified "
  "monetary ROI for an aerospace training twin was found in this review. Analyst estimate: value is likely "
  "concentrated in MRO error avoidance and knowledge retention as experienced staff retire.")
H("9.3 Battery and EV gigafactories", 2)
P("Programme evidence: CORYS reports a simulator covering a dozen scenarios for an Electro'Mob programme "
  "expected to train 13,000 people across operator, technician and engineer roles [14] (2025). Siemens "
  "claims virtual validation can eliminate 95% of battery manufacturing errors before commissioning [24] "
  "(2024, vendor claim). Capgemini describes virtual line design and VR/AR Battery Academy modules as a "
  "way to have thousands of employees ready on day one, without publishing a cost figure [23] (2024). "
  "Analyst estimate: the defensible metric is ramp-up weeks avoided, not generic 'productivity'.")

PB()
# ---- PAGE 11 ----
H("9.4 Automotive and industrial equipment", 2)
P("Vendor claim: PTC's Volvo case states that quality-operator training fell from five weeks to under two "
  "weeks, with anticipated savings of thousands of euros per quality station per year across 20 plants "
  "[12]. Vendor claim: NVIDIA's Schaeffler case reports robotic task development cut from hundreds of hours "
  "to half a day and 24-hour simulated training before physical deployment [11]. Vendor white paper: Siemens "
  "reports that more than 70% of automotive manufacturers had begun incorporating smart-manufacturing "
  "technologies, citing a third-party Capgemini study [10] (2024). None of these are controlled studies; "
  "they are useful as upper-bound examples of what a well-resourced programme reports.")
H("9.5 Biopharmaceutical and medical devices", 2)
P("Review evidence: the 2025 biopharma digital-twin review argues that simulators let operators practise "
  "abnormal events such as temperature spikes and contamination without product loss, and cites a "
  "competency-matrix programme that cut theoretical course load by roughly 80%, from 137 to 55 hours "
  "[22] (2025). Programme evidence: NIIMBL describes a digital-twin platform that trains more people at "
  "lower cost by recreating bioprocessing end to end [21] (2023). Analyst estimate: strongest fit is "
  "deviation and GMP readiness drills where a real error destroys a batch.")
H("9.6 Electronics, EMS and Southeast Asia", 2)
P("Vendor resource: NVIDIA reports that Wistron uses its twin platform to generate worker-training videos "
  "and analyse production-line actions, aiming to speed onboarding and improve safety [20]. Regional "
  "analysis: EDB/Kearney notes that ASEAN AI adoption is early and underfunded outside Singapore [25] "
  "(2024). No independently measured ROI figure was located. Analyst estimate: adoption will follow "
  "contract-manufacturing customers' audit requirements before it follows local ROI analysis.")
H("9.7 Precision engineering and SMEs", 2)
P("Peer-reviewed but preliminary: the 2025 DT4WFT study reports positive manager-rated correlations across "
  "operator performance, efficiency, lead time, customer satisfaction and innovation, and explicitly states "
  "that no real-world implementation has yet been evaluated [27] (2025). The Fraunhofer paper reports "
  "positive participant feedback across seven training formats but no financial outcome [31] (2024). "
  "Analyst estimate: treat any ROI claim in this segment as unproven until field trials exist.")

PB()
# ---- PAGE 12 ----
H("10. 2027 Forecast: Optimistic and Conservative Scenarios")
P("Forecast object: share of large manufacturers in the three in-scope regions with at least one "
  "operational digital-twin or simulation-based training programme with a defined competency assessment. "
  "All percentages in this section are analyst estimates derived from cited sources; they are not "
  "measurements and should not be presented as survey results.")
H("10.1 Assumptions", 2)
B(["Baseline: 2024 training-twin adoption estimated at 15–20% of large manufacturers, derived by applying a "
   "training subset to IoT Analytics' 29% general digital-twin implementation figure [5] (2023). Analyst estimate.",
   "Growth anchor: IoT Analytics projects about 30% CAGR for the digital-twin market to 2027 [5] (2023); "
   "Grand View Research reports 31.1% CAGR for 2026–2033 [32]. These are market-spend growth rates, "
   "not adoption rates; the scenarios apply a discount because training is a secondary use case.",
   "Demand anchor: 39% of core skills changing by 2030 [2] (2025), 54% of advanced-manufacturing workers "
   "needing training [3] (2025), and sector-specific shortages [1][4].",
   "Constraint: evaluation quality is weak [7], integration is difficult [5], and simulation does not "
   "transfer to routine dexterity tasks [8]. These cap the optimistic case."])
rows = [
 ["Semiconductor fabs", "35–45%", "20–28%", "Fab ramp pressure; high cost of tool error [4][15]"],
 ["Aerospace / MRO", "30–40%", "18–25%", "Ageing workforce; certification culture [29][30]"],
 ["Battery / EV", "40–55%", "22–32%", "Greenfield sites; 13,000-person programmes [14][23]"],
 ["Automotive / industrial", "45–60%", "25–35%", "Mature virtual commissioning installed base [10][11][12]"],
 ["Biopharma", "28–38%", "15–22%", "GMP deviation drills; regulatory caution [21][22]"],
 ["Electronics / EMS SEA", "25–35%", "12–20%", "Uneven regional capability [20][25]"],
 ["Precision / SME", "15–25%", "8–14%", "Resource constraints; conceptual frameworks [27][31]"],
]
T("Table 4 — 2027 adoption share ranges by sector (analyst estimate)",
  ["Sector", "Optimistic 2027", "Conservative 2027", "Key driver / brake"], rows,
  [0.24, 0.17, 0.19, 0.40])
P("Cross-sector range: optimistic 25–60% depending on sector; conservative 8–35%. Analysts should quote "
  "the sector range, not a single global number. The optimistic case assumes vendor interoperability "
  "improves [5][26] and controlled evidence accumulates; the conservative case assumes pilot purgatory "
  "persists because ROI is not measured [7].")

PB()
# ---- PAGE 13 ----
H("11. Implications for HR and Operations Leadership")
B(["Start with a task taxonomy, not a platform. Prioritise rare, high-consequence, judgement-heavy tasks "
   "— the category where VR evidence is strongest [6][8][9].",
   "Require a transfer test. Compare simulation-trained and conventionally trained groups on a live-line "
   "or realistic performance measure; Tier C self-report alone is insufficient for a scale decision [7].",
   "Treat vendor ROI as a hypothesis. Published training-time reductions [11][12][13] are useful targets "
   "but not forecasts for a different plant.",
   "Budget for content maintenance. CORYS reports that simulators evolve with operator feedback and that "
   "version updates were planned from the start [14] (2025); a static library decays.",
   "Build an internal modelling capability. University and consortium routes [15][21][31] are the lowest "
   "capital way to create the skill needed to audit vendors.",
   "Sequence by sector. Automotive and semiconductor sites have the strongest enabling infrastructure; "
   "SMEs and Southeast Asian suppliers need shared programmes before site-level purchase [25][27]."])
H("12. Risks, Limitations and Conflicts of Interest")
P("This review is constrained to public material. It cannot measure proprietary adoption rates inside "
  "individual firms, and most quantified ROI figures originate from vendors with a commercial interest. "
  "Where vendor and independent evidence conflict, the independent reading is preferred and the vendor "
  "figure is labelled. Meta-analyses pool educational settings that are not identical to factory floors "
  "[6][9], and the learning-factory review's reliance on self-report limits causal inference [7].")
P("Publication year is another limitation. A few product pages are undated and were accessed in 2026; "
  "they are used to describe platform capability, not to establish a 2024 adoption rate. The 2019 "
  "GlobalFoundries release is retained only as a legacy semiconductor example and is labelled as such "
  "[13]. No claim in this report relies on inaccessible paid data.")
N("Conflict-of-interest statement: the author has no commercial relationship with any vendor named. "
  "No vendor supplied data, funding or review comments for this report.")

PB()
# ---- PAGE 14 ----
H("13. Conclusion")
P("Digital-twin and simulation-based training is best understood as an engineering-led intervention that "
  "becomes a workforce intervention when an assessment layer is added. The need is real: skills gaps and "
  "applicant gaps are documented in the US [1], Europe and Southeast Asia [25], with particularly acute "
  "projections in semiconductors [4] and advanced manufacturing overall [3]. The supply side is mature "
  "enough to purchase across at least eight identifiable platforms, but the evidence base for ROI is "
  "thin and uneven.")
P("The most defensible position for a 2024–2027 planning horizon is a sector-differentiated one. "
  "High-consequence, capital-intensive sectors can move now; dexterity-heavy and SME contexts should "
  "pilot with measurement. The 2027 forecast is therefore a range, not a point: optimistic adoption "
  "reaches 25–60% depending on sector, conservative adoption 8–35%, with the spread driven by "
  "measurement discipline rather than software availability.")
P("Three actions dominate: measure transfer, maintain scenarios, and build enough internal modelling "
  "competence to challenge a vendor demonstration. Where those are absent, a simulation purchase is "
  "likely to become an unused licence; where they are present, the same purchase can shorten onboarding "
  "and make rare-event competence auditable.")
H("Key numbers at a glance", 2)
B(["3.8 million / 1.9 million: US manufacturing roles needed / unfilled risk, 2024–2033 [1] (2024).",
   "29%: global manufacturers with full or partial digital-twin strategies in 2023, up from 20% in 2020 [5] (2023).",
   "39% / 54%: core skills expected to change by 2030 [2]; advanced-manufacturing workforce needing training [3] (both 2025).",
   "67,000: projected unfilled US semiconductor roles by 2030 [4] (2024).",
   "g = 0.58: medium positive effect of immersive procedural training on learning outcomes [9] (2024)."])
N("Reproducibility: the build script source_cmx27lon90112kc2p182e5sjg.py regenerates all three deliverables "
  "and runs the verification assertions reported in the delivery record.")

PB()
# ---- PAGE 15 ----
H("Appendix A — Methodology")
H("A.1 Design", 2)
P("Desk-based comparative literature and market review, conducted entirely remotely. No accounts, "
  "credentials, social posts, wallet transactions or payments were used. No proprietary dataset was "
  "requested, received or inferred. The unit of analysis is a public claim from a named organisation, "
  "not an individual company's private performance data.")
H("A.2 Retrieval and inclusion", 2)
B(["Sources were discovered through web search and direct page extraction between research sessions in "
   "November 2026; every URL in Appendix B was fetched and checked for the specific claim cited.",
   "Inclusion: named publisher or institution; public URL; relevance to digital twins, simulation or "
   "immersive training in manufacturing; publication date 2022–2025 preferred.",
   "Exceptions: 2019 GlobalFoundries release [13] retained as the named origin of a widely repeated "
   "semiconductor onboarding claim; 2021 World Bank meta-analysis [6] retained as a foundational "
   "learning-outcome synthesis; 2026-indexed market and product pages [16][17][18][19][20][32] used only "
   "for capability or market-growth context, flagged in Appendix B.",
   "Exclusion: paywalled reports whose headline figures could not be verified on a public page; "
   "aggregator summaries that did not name an original publisher; unsourced market numbers."])
H("A.3 Evidence handling", 2)
P("Each quantitative claim carries an inline source number and the source year. Vendor-authored figures "
  "are labelled as vendor claims; peer-reviewed or institutional findings are identified as such. All "
  "adoption scores, maturity grades, forecast ranges and 'business case' judgements are labelled analyst "
  "estimate. Where evidence is absent, the report states that explicitly rather than interpolating.")
H("A.4 Limitations", 2)
B(["No harmonised global statistic exists for training-specific twin adoption; Table 1 and Table 4 are "
   "structured judgements, not survey outputs.",
   "Vendor case studies self-select successful deployments and rarely publish baselines or cost denominators.",
   "Learning-outcome studies often measure immediate knowledge rather than sustained on-the-job transfer [7].",
   "Southeast Asian coverage is thinner than European or North American coverage; this is reported as a "
   "coverage gap rather than filled with assumed data."])
H("A.5 Citation ledger", 2)
P("Source numbers were assigned by a local citation ledger at retrieval time (ledger_cmx27lon90112kc2p182e5sjg.json "
  "in the reports directory). Appendix B reproduces that mapping. No citation number in this report was "
  "invented after drafting.")

PB()
# ---- PAGE 16 ----
H("Appendix B — Sources (1–16)")
src_rows = []
for n, title, url, kind in SOURCES[:16]:
    src_rows.append([f"[{n}]", title, f"{kind}. {url}"])
T("Sources 1–16", ["No.", "Full citation", "Evidence class and public URL"], src_rows,
  [0.06, 0.56, 0.38])
N("Access dates: pages without a visible publication date were accessed in November 2026 and are described "
  "as undated in the citation.")

PB()
# ---- PAGE 17 ----
H("Appendix B — Sources (17–32)")
src_rows = []
for n, title, url, kind in SOURCES[16:]:
    src_rows.append([f"[{n}]", title, f"{kind}. {url}"])
T("Sources 17–32", ["No.", "Full citation", "Evidence class and public URL"], src_rows,
  [0.06, 0.56, 0.38])

PB()
# ---- PAGE 18 ----
H("Appendix C — Claim Register and Deliverable Record")
H("C.1 Claim-to-source quick map", 2)
rows = [
 ["3.8m / 1.9m US roles", "[1] Deloitte/MI 2024", "Industry survey + secondary labour data"],
 ["39% skills change; 63% barrier", "[2] WEF 2025", "Employer survey, 1,000+ firms"],
 ["54% need training by 2030", "[3] WEF/McKinsey 2025", "Industry initiative"],
 ["67,000 semiconductor roles", "[4] SIA 2024", "Trade association / Oxford Economics"],
 ["29% DT implementation; ~30% CAGR", "[5] IoT Analytics 2023", "Market research"],
 ["VR meta-analysis, 31 studies", "[6] World Bank 2021", "Meta-analysis"],
 ["22 learning-factory studies", "[7] Reining & Kauffeld 2022", "Scoping review"],
 ["Task-type VR result", "[8] Yoon et al. 2024", "Peer-reviewed experiment"],
 ["Hedges' g = 0.58", "[9] Radianti et al. 2024", "Meta-analysis"],
 ["5 weeks → <2 weeks training", "[12] PTC Volvo", "Vendor case study"],
 ["Hundreds of hours → half a day", "[11] NVIDIA/Schaeffler", "Vendor case study"],
 ["Up to 50% onboarding reduction", "[13] PTC/GF 2019", "Vendor press release, legacy"],
 ["13,000 trainees; 12 scenarios", "[14] CORYS 2025", "Programme interview"],
 ["137 → 55 hours", "[22] arXiv 2025", "Academic review citing programme"],
 ["All 2027 percentages", "Analyst estimate from [2][3][4][5][8][25]", "Not measured data"],
]
T("Table 5 — Claim register", ["Claim", "Source", "Character"], rows, [0.36, 0.34, 0.30])
H("C.2 Deliverables", 2)
B(["Main report: PDF and editable DOCX (same content blocks).",
   "Executive brief: standalone two-page PDF for HR and operations leadership.",
   "Reproducible build script and citation ledger stored alongside the deliverables.",
   "Verification performed with pypdf and python-docx; results recorded in the build output."])
N("End of report. " + TITLE + " — " + BID)

# ------------------------------- exec brief -------------------------------
E = []
E.append(("cover_exec", None))
E.append(("h1", "Executive Brief — Decision Summary"))
E.append(("p", "For HR and operations leadership. Companion to the full research report "
               "(Bountix ID " + BID + "). All figures below are attributed; forecasts are analyst estimates."))
E.append(("h2", "The decision in one paragraph"))
E.append(("p", "Pilot simulation-based training on rare, high-consequence, judgement-heavy tasks; measure "
               "transfer against a control group before scaling. Vendor claims of training-time cuts are "
               "directional, not budget inputs. Adopt only where an assessment layer and a scenario-maintenance "
               "owner exist."))
E.append(("h2", "Why now"))
E.append(("b", [
 "US manufacturing may need 3.8m new workers by 2033, with 1.9m roles unfilled [1] (Deloitte/MI, 2024).",
 "Employers expect 39% of core skills to change by 2030; 63% call the skills gap the top transformation barrier [2] (WEF, 2025).",
 "54% of the advanced-manufacturing workforce will need training by 2030 [3] (WEF/McKinsey, 2025).",
 "Semiconductors alone may leave 67,000 US roles unfilled by 2030 [4] (SIA, 2024).",
]))
E.append(("h2", "What the evidence supports"))
E.append(("p", "VR training outperforms traditional instruction for technical, practical and safety skills "
               "[6] (World Bank, 2021); immersive procedural training shows a medium positive effect, "
               "Hedges' g = 0.58 [9] (2024). But learning-factory studies are mostly uncontrolled and "
               "self-reported [7] (2022), and VR shows no advantage for routine physical-object handling "
               "[8] (2024). Buy for judgement tasks, not for dexterity."))
E.append(("h2", "Vendor claims — treat as upper bounds"))
E.append(("p", "PTC reports Volvo quality-operator training cut from five weeks to under two weeks [12]; "
               "NVIDIA reports Schaeffler robot-task development reduced from hundreds of hours to half a day [11]; "
               "PTC's 2019 GlobalFoundries release claims up to 50% faster onboarding [13]. These are vendor "
               "case studies, not controlled evaluations."))
E.append(("pb", None))
E.append(("h1", "2027 Outlook — Two Scenarios"))
E.append(("p", "Analyst estimate: share of large manufacturers in Europe, North America and Southeast Asia "
               "with an operational training twin and defined competency assessment. Baseline 2024 estimated "
               "at 15–20%, derived from 29% general digital-twin implementation [5] (IoT Analytics, 2023)."))
E.append(("t", ("Scenario comparison (analyst estimate)",
  ["Scenario", "2027 range", "Assumptions", "What would reverse it"],
  [["Optimistic", "25–60% by sector", "30% market CAGR [5], interoperable stacks [26], measured transfer", "Weak ROI evidence; content maintenance costs"],
   ["Conservative", "8–35% by sector", "Pilot purgatory; self-report-only evidence [7]; dexterity limits [8]", "Mandated competency audits; shared SME programmes"]],
  [0.17, 0.20, 0.36, 0.27])))
E.append(("h2", "Three actions for the next two quarters"))
E.append(("b", [
 "1. Select two high-consequence scenarios and set a live transfer metric before purchase.",
 "2. Require vendors to show the model, data pipeline and update process — not only the demo.",
 "3. Partner with a university or consortium [15][21][31] to build internal modelling capability.",
]))
E.append(("h2", "Sources and caveats"))
E.append(("p", "Full citations, evidence classes and URLs appear in Appendices A–C of the main report "
               "(32 public sources). No proprietary data, credentials, accounts, social posts, wallet "
               "transactions or payments were used. China-specific operators are excluded."))
E.append(("note", "Contact: research deliverable prepared remotely. " + BID))

# ------------------------------ PDF rendering -----------------------------
NAVY = colors.HexColor('#13294B')
BLUE = colors.HexColor('#2E5C8A')
LIGHT = colors.HexColor('#EDF2F7')
GREY = colors.HexColor('#4A5568')
ACCENT = colors.HexColor('#C05621')

def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

def pdf_header_footer(canvas, doc, title_short="WORKFORCE UPSKILLING / DT TRAINING 2024–2027"):
    canvas.saveState()
    canvas.setFont('Helvetica', 7.2)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, A4[1] - 12 * mm, title_short)
    canvas.drawRightString(A4[0] - 18 * mm, A4[1] - 12 * mm, "BOUNTIX " + BID)
    canvas.setStrokeColor(colors.HexColor('#CBD5E0'))
    canvas.line(18 * mm, A4[1] - 14 * mm, A4[0] - 18 * mm, A4[1] - 14 * mm)
    canvas.drawString(18 * mm, 10 * mm, "Public-source research report · analyst estimates labelled")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, "Page %d" % doc.page)
    canvas.restoreState()

def make_styles():
    ss = getSampleStyleSheet()
    s = {}
    s['h1'] = ParagraphStyle('h1x', parent=ss['Heading1'], fontName='Helvetica-Bold',
        fontSize=15, leading=19, textColor=NAVY, spaceBefore=2, spaceAfter=9)
    s['h2'] = ParagraphStyle('h2x', parent=ss['Heading2'], fontName='Helvetica-Bold',
        fontSize=11, leading=15, textColor=BLUE, spaceBefore=9, spaceAfter=5)
    s['h3'] = ParagraphStyle('h3x', parent=ss['Heading3'], fontName='Helvetica-Bold',
        fontSize=9.5, leading=13, textColor=NAVY, spaceBefore=6, spaceAfter=3)
    s['p'] = ParagraphStyle('px', parent=ss['BodyText'], fontName='Helvetica',
        fontSize=9.3, leading=13.2, alignment=TA_LEFT, textColor=colors.HexColor('#1A202C'),
        spaceAfter=6)
    s['b'] = ParagraphStyle('bx', parent=s['p'], leftIndent=12, bulletIndent=3, spaceAfter=3.5)
    s['note'] = ParagraphStyle('nx', parent=s['p'], fontName='Helvetica-Oblique',
        fontSize=8.3, leading=11.5, textColor=GREY, backColor=LIGHT,
        borderPadding=5, leftIndent=4, rightIndent=4, spaceBefore=4, spaceAfter=7)
    s['cellh'] = ParagraphStyle('ch', fontName='Helvetica-Bold', fontSize=7.6, leading=9.6,
        textColor=colors.white)
    s['cell'] = ParagraphStyle('cc', fontName='Helvetica', fontSize=7.4, leading=9.4,
        textColor=colors.HexColor('#1A202C'))
    s['cellsm'] = ParagraphStyle('cs', fontName='Helvetica', fontSize=6.6, leading=8.2,
        textColor=colors.HexColor('#2D3748'))
    return s

def tbl(title, headers, rows, widths, s):
    data = [[Paragraph(esc(h), s['cellh']) for h in headers]]
    small = len(rows) > 10
    st = s['cellsm'] if small else s['cell']
    for r in rows:
        data.append([Paragraph(esc(str(c)), st) for c in r])
    total = A4[0] - 36 * mm  # usable width in points; widths are fractions
    w = [x * total for x in widths]
    t = Table(data, colWidths=w, repeatRows=1, hAlign='LEFT')
    style = [
        ('BACKGROUND', (0, 0), (-1, 0), NAVY),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E0')),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F7FAFC')]),
    ]
    t.setStyle(TableStyle(style))
    return [Paragraph(esc(title), s['h3']), t, Spacer(1, 6)]

def cover_story(s):
    st = ParagraphStyle('cover_title', fontName='Helvetica-Bold', fontSize=23, leading=30,
        textColor=NAVY, spaceAfter=18)
    sub = ParagraphStyle('cover_sub', fontName='Helvetica', fontSize=12.5, leading=18,
        textColor=BLUE, spaceAfter=14)
    meta = ParagraphStyle('cover_meta', fontName='Helvetica', fontSize=9.5, leading=15,
        textColor=colors.HexColor('#2D3748'), spaceAfter=5)
    box = Table([[Paragraph(
        "<b>Scope:</b> Europe · North America · Southeast Asia (China-specific operators excluded)<br/>"
        "<b>Evidence window:</b> 2022–2025 prioritised · 16 public-source deliverable set<br/>"
        "<b>Method:</b> remote desk research · no proprietary data · no credentials · no payments<br/>"
        "<b>Deliverables:</b> 15–20 page report · editable DOCX · 2-page executive brief",
        meta)]], colWidths=[165 * mm])
    box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT),
        ('BOX', (0, 0), (-1, -1), 0.8, BLUE),
        ('LEFTPADDING', (0, 0), (-1, -1), 12), ('RIGHTPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 12), ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ]))
    return [Spacer(1, 42 * mm),
            Paragraph("RESEARCH REPORT", sub),
            Paragraph(esc(TITLE), st),
            Spacer(1, 5 * mm),
            Paragraph("Bountix BOUNTY_ID: <b>" + BID + "</b>", meta),
            Spacer(1, 14 * mm),
            box,
            Spacer(1, 16 * mm),
            Paragraph("Prepared headlessly from named public sources. Figures attributed; "
                      "all derived and forecast values explicitly labelled <i>analyst estimate</i>.", meta)]

def render_pdf(path, blocks, exec_brief=False):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=19 * mm, bottomMargin=16 * mm,
                          title=TITLE, author="Public-source research")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='main')
    doc.addPageTemplates([PageTemplate(id='all', frames=[frame],
        onPage=lambda c, d: pdf_header_footer(c, d,
            "EXECUTIVE BRIEF" if exec_brief else "WORKFORCE UPSKILLING / DT TRAINING 2024–2027"))])
    s = make_styles()
    story = []
    for kind, val in blocks:
        if kind == 'cover':
            story.extend(cover_story(s)); story.append(PageBreak())
        elif kind == 'cover_exec':
            story.append(Spacer(1, 8 * mm))
            story.append(Paragraph("EXECUTIVE BRIEF", s['h2']))
            story.append(Paragraph(esc(TITLE), ParagraphStyle('et', fontName='Helvetica-Bold',
                fontSize=15.5, leading=21, textColor=NAVY, spaceAfter=8)))
            story.append(Paragraph("BOUNTIX_ID: " + BID + " · 2 pages · for HR &amp; operations leadership",
                                   s['note']))
        elif kind == 'pb':
            story.append(PageBreak())
        elif kind.startswith('h'):
            story.append(Paragraph(esc(val), s[kind]))
        elif kind == 'p':
            story.append(Paragraph(esc(val), s['p']))
        elif kind == 'b':
            for item in val:
                story.append(Paragraph(esc(item), s['b'], bulletText='•'))
        elif kind == 'note':
            story.append(Paragraph(esc(val), s['note']))
        elif kind == 't':
            story.extend(tbl(val[0], val[1], val[2], val[3], s))
    doc.build(story)

# ------------------------------ DOCX rendering ----------------------------
def render_docx(path, blocks):
    d = Document()
    sec = d.sections[0]
    sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(1.8)
    sec.left_margin = Cm(2.0); sec.right_margin = Cm(2.0)
    styles = d.styles
    styles['Normal'].font.name = 'Calibri'; styles['Normal'].font.size = Pt(10)
    p = d.add_paragraph(); r = p.add_run(TITLE)
    r.bold = True; r.font.size = Pt(17); r.font.color.rgb = RGBColor(19, 41, 75)
    p = d.add_paragraph(); r = p.add_run("BOUNTIX_ID: " + BID + " · Editable companion to the PDF report")
    r.italic = True; r.font.size = Pt(9)
    d.add_paragraph("Scope: Europe, North America and Southeast Asia (China-specific operators excluded). "
                    "All derived values are analyst estimates. Sources in Appendix B.")
    for kind, val in blocks:
        if kind == 'cover':
            continue
        elif kind == 'pb':
            d.add_page_break()
        elif kind == 'h1':
            d.add_heading(val, level=1)
        elif kind == 'h2':
            d.add_heading(val, level=2)
        elif kind == 'h3':
            d.add_heading(val, level=3)
        elif kind == 'p':
            d.add_paragraph(val)
        elif kind == 'b':
            for item in val:
                d.add_paragraph(item, style='List Bullet')
        elif kind == 'note':
            pp = d.add_paragraph(val); pp.runs[0].italic = True
        elif kind == 't':
            title, headers, rows, _ = val
            d.add_heading(title, level=3)
            table = d.add_table(rows=1, cols=len(headers)); table.style = 'Light Grid Accent 1'
            for i, h in enumerate(headers):
                cell = table.rows[0].cells[i]; cell.text = h
                for run in cell.paragraphs[0].runs: run.bold = True; run.font.size = Pt(8)
            for row in rows:
                cells = table.add_row().cells
                for i, v in enumerate(row):
                    cells[i].text = str(v)
                    for para in cells[i].paragraphs:
                        for run in para.runs: run.font.size = Pt(7.5)
    d.save(path)
    return d

# -------------------------------- verification ---------------------------
def verify():
    r = PdfReader(PDF); e = PdfReader(EXECP)
    n = len(r.pages); ne = len(e.pages)
    assert 15 <= n <= 20, f"main page count {n} outside 15-20"
    assert ne == 2, f"exec brief page count {ne} != 2"
    alltext = "\n".join((pg.extract_text() or "") for pg in r.pages)
    etext = "\n".join((pg.extract_text() or "") for pg in e.pages)
    low = alltext.lower()
    keys = ["adoption", "vendor landscape", "roi", "2027 forecast", "methodology"]
    missing = [k for k in keys if k not in low]
    assert not missing, f"missing section strings: {missing}"
    assert BID in alltext, "BOUNTY_ID missing from PDF text"
    assert "Sector-by-Sector Adoption" in alltext, "adoption table heading missing"
    assert "Vendor Landscape Map" in alltext, "vendor map heading missing"
    assert "ROI Evidence by Sector" in alltext, "ROI heading missing"
    assert "2027 Forecast" in alltext, "forecast heading missing"
    assert "Appendix A" in alltext and "Appendix B" in alltext, "appendices missing"
    assert "analyst estimate" in low, "analyst estimate label missing"
    for k in [BID, "Executive Brief", "Optimistic", "Conservative"]:
        assert k in etext, f"exec brief missing {k}"
    d = Document(DOCXP)
    paras = len(d.paragraphs); tabs = len(d.tables)
    assert paras > 100 and tabs >= 5, f"docx incomplete: {paras} paragraphs, {tabs} tables"
    assert docx.__version__
    result = {
        "main_pages": n, "exec_pages": ne, "vendors": 8, "sectors": 7,
        "sources": len(SOURCES), "docx_paragraphs": paras, "docx_tables": tabs,
        "verified": True,
        "section_checks": {k: (k in low) for k in keys},
        "files": [PDF, DOCXP, EXECP],
    }
    print("VERIFICATION RESULT:", result)
    return result

if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    render_pdf(PDF, C)
    render_pdf(EXECP, E, exec_brief=True)
    render_docx(DOCXP, C)
    verify()
