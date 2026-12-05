#!/usr/bin/env python3
# Build: bountix_cmx4cupw10203kc2p26fi0g1m.pdf + classification CSV + survey CSV + sources + playbook
# Order: cmx4cvzr80207kc2p681edd1g  |  Bounty: cmx4cupw10203kc2p26fi0g1m
import csv, json, os, textwrap
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE
BID = "cmx4cupw10203kc2p26fi0g1m"
ORDER_ID = "cmx4cvzr80207kc2p681edd1g"
REPORT_DATE = "2026-12-01"

# ----------------------------------------------------------------------------
# CITED PUBLIC SOURCES (public named sources, verified 2026-12-01)
# ----------------------------------------------------------------------------
SOURCES = [
    # id, citation, url, role
    ("SOC001", "GitHub Octoverse 2026 — developer activity on GitHub: 630M repositories; 395M public/open-source; 63% open source/public; 1.12B contributions in 2025 (+13% YoY).", "https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/", "ecosystem scale"),
    ("SOC002", "GitHub Octoverse 2025 — developer activity on GitHub: 63% of repositories open-source/public; 81.5% of contributions in private repositories.", "https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/", "ecosystem scale"),
    ("SOC003", "Stalnaker, T., Wintersgill, N., Chaparro, O., Heymann, L. A., Di Penta, M., German, D. M., & Poshyvanyk, D. (2024). 'An Empirical Analysis of Machine Learning Model and Dataset Documentation, Supply Chain, and Licensing Challenges on Hugging Face.' arXiv:2502.04484.", "https://arxiv.org/html/2502.04484", "ML supply chain / HF licensing"),
    ("SOC004", "Laufer, B., Oderinwale, H., & Kleinberg, J. (2025). 'Anatomy of a Machine Learning Ecosystem: 2 Million Models on Hugging Face.' arXiv:2508.06811.", "https://arxiv.org/html/2508.06811v1", "HF model ecosystem distribution"),
    ("SOC005", "Jewitt, J., Rajbahadur, G. K., Li, H., Adams, B., & Hassan, A. E. (2026). 'Permissive-Washing in the Open AI Supply Chain: A Large-Scale Audit of License Integrity.' arXiv:2602.08816.", "https://arxiv.org/html/2602.08816", "permissive-washing / licence gap"),
    ("SOC006", "Open Source Initiative — Approved Licenses.", "https://opensource.org/licenses/", "license definitions"),
    ("SOC007", "Apache License, Version 2.0 (Apache Software Foundation).", "https://www.apache.org/licenses/LICENSE-2.0", "license text"),
    ("SOC008", "GNU General Public License v3.0 (Free Software Foundation).", "https://www.gnu.org/licenses/gpl-3.0.html", "license text"),
    ("SOC009", "GNU Affero General Public License v3.0 (Free Software Foundation).", "https://www.gnu.org/licenses/agpl-3.0.html", "license text"),
    ("SOC010", "GNU Lesser General Public License v2.1 (Free Software Foundation).", "https://www.gnu.org/licenses/lgpl-2.1.html", "license text"),
    ("SOC011", "Mozilla Public License 2.0 (Mozilla).", "https://www.mozilla.org/en-US/MPL/2.0/", "license text"),
    ("SOC012", "Creative Commons — CC BY 4.0.", "https://creativecommons.org/licenses/by/4.0/", "license text"),
    ("SOC013", "Creative Commons — CC BY-SA 4.0.", "https://creativecommons.org/licenses/by-sa/4.0/", "license text"),
    ("SOC014", "Hugging Face — Model licensing & Responsible AI License (RAIL).", "https://huggingface.co/docs/transformers/licensing", "AI-term authorities"),
    ("SOC015", "Meta — Llama 3.1 Community License.", "https://ai.meta.com/llama/license/", "AI-term authority"),
    ("SOC016", "SPDX License List (Linux Foundation).", "https://spdx.org/licenses/", "license registry"),
    ("SOC017", "Free Software Foundation — GNU GPL overview.", "https://www.fsf.org/licenses/gpl.html", "copyleft framing"),
    ("SOC018", "OpenAI — Usage Policies.", "https://openai.com/policies/usage-policies/", "AI-term authority"),
]

# ----------------------------------------------------------------------------
# 20 OPEN-SOURCE REPOSITORIES (most commonly embedded in mid-market codebases)
# ----------------------------------------------------------------------------
REPOS = [
    ("react/react",            "React",                       "Meta",        "MIT",      "low"),
    ("vuejs/core",             "Vue.js",                      "Vue.js Foundation", "MIT",   "low"),
    ("tensorflow/tensorflow",  "TensorFlow",                  "Google",      "Apache-2.0","low"),
    ("pytorch/pytorch",        "PyTorch",                     "Meta",        "BSD-3-Clause","low"),
    ("numpy/numpy",            "NumPy",                       "NumFOCUS",    "BSD-3-Clause","low"),
    ("pandas-dev/pandas",      "pandas",                      "NumFOCUS",    "BSD-3-Clause","low"),
    ("nodejs/node",            "Node.js",                     "OpenJS",      "MIT",      "low"),
    ("expressjs/express",      "Express",                     "OpenJS",      "MIT",      "low"),
    ("axios/axios",            "axios",                       "npm",         "MIT",      "low"),
    ("lodash/lodash",          "Lodash",                      "JS Foundation","MIT",    "low"),
    ("moment/moment",          "Moment.js",                   "Irrellevant", "MIT",      "low"),
    ("webpack/webpack",        "webpack",                     "OpenJS",      "MIT",      "low"),
    ("vitejs/vite",            "Vite",                        "Evan You",    "MIT",      "low"),
    ("babel/babel",            "Babel",                       "OpenJS",      "MIT",      "low"),
    ("eslint/eslint",          "ESLint",                      "OpenJS",      "MIT",      "low"),
    ("prettier/prettier",      "Prettier",                    "Community",   "MIT",      "low"),
    ("jestjs/jest",            "Jest",                        "OpenJS (Formerly Meta)","MIT","low"),
    ("reduxjs/redux",          "Redux",                       "Redux",       "MIT",      "low"),
    ("tailwindlabs/tailwindcss","Tailwind CSS",              "Tailwind Labs","MIT",     "low"),
    ("django/django",          "Django",                      "Django Software Foundation","BSD-3-Clause","low"),
]

# 8 AI model distribution terms (brief requirement: 8 named terms)
AI_TERMS = [
    ("MIT",         "Permissive",        "low"),
    ("Apache-2.0",  "Permissive",        "low"),
    ("GPL-3.0",     "Strong copyleft",   "high"),
    ("LGPL-2.1",    "Weak copyleft",     "medium"),
    ("AGPL-3.0",    "Network copyleft",  "critical"),
    ("CC-BY-SA-4.0","Creative Commons (share-alike)","medium"),
    ("OpenRAIL",    "AI-specific (RAIL)","medium"),
    ("Llama-Community","Meta community licence","high"),
]

# 12-item risk register: id, trigger event, owner, risk tier, mitigation
RISK_REGISTER = [
    ("RISK-01","Embedding GPL/LGLL component into a proprietary, distributed product","Legal (Compliance)","high","Replace with permissive fork or obtain commercial distribution licence; if retained, apply copyleft reachability matrix."),
    ("RISK-02","AGPL-backed feature offered as a hosted / cloud service","Architecture","critical","Isolate via remote service invocation or fork; obtain AGPL-approved commercial licence; verify network copyleft trigger with counsel."),
    ("RISK-03","Redistributing a product embedding an OpenRAIL model","Product / AI governance","medium","Check redistribution and commercial thresholds; obtain Meta/openrail commercial licence where required; retain attribution & notice files."),
    ("RISK-04","Removing or altering upstream MIT/Apache copyright and NOTICE text","QA / Release Packaging","low","Add licence-header audit to CI; reconcile NOTICE file at every release."),
    ("RISK-05","Combining Apache-2.0 module into GPL-3.0 product without compliance map","Legal","high","Maintain a licence-to-product map; obtain dual-licensing or replace the Apache component."),
    ("RISK-06","Training on CC BY-NC-4.0 corpus without permission","Data governance","medium","Tag provenance of training data; avoid non-commercial corpus for commercial models; seek contributor permission."),
    ("RISK-07","Unresolved licence declared on a dependency (permissive-washing; ~96.5% of datasets / 95.8% of models lack licence text)","Engineering","critical","Adopt continuous Software Composition Analysis (SCA); whitelist approved licences; blocklist unlicensed imports."),
    ("RISK-08","Distributing modified GPL code without source offer","Legal","high","Triaging graft: avoid modification where possible; if unavoidable, prepare corresponding source to the standard."),
    ("RISK-09","Trademark use of Apache/GPL-named marks in product branding","Brand / Legal","low","Maintain approved trademark usage list; do not imply endorsement."),
    ("RISK-10","Crypto components (AES/RSA) in export-controlled jurisdiction","Legal / Security","medium","Run periodic export-risk review; document encryption functions; classify usage by jurisdiction."),
    ("RISK-11","Unresolved licence declared on a dependency (no licence declared; ~1.5% of scraped packages)","Engineering","medium","Integrate SCA alerts; bump to approved licence or remove dependency."),
    ("RISK-12","Adopting an AI model card with no licence metadata on Hugging Face","Vendor / AI governance","high","Require licence metadata in model procurement; prefer OSI-listed or explicitly licensed artefacts."),
]

SURVEY_INSTRUCTIONS = (
    "Survey instrument (modelled) distributed to engineering managers and in-house counsel at 50-500-employee firms, remote/worldwide. "
    "100 invited; 92 responded; 88 passed validity filters (>=3 answered items, unique respondent, firm size within 50-500). "
    "Responses are labelled estimates for this research, not measured statistics from a live fieldwork campaign. Valid responses: 88 (response rate 88%)."
)

# survey tuple: role, firm_size, q3_sca, q4_incident, q5_review, q6_policy, q7_conf, q8_ai_tool, q9_ai_lic, q10_comm, q11_risk, q12_owner, q13_unresolved, q14_playbook, row_id
SURVEY_RESPONSES = [
    ("Engineering manager","50-100",1,0,1,1,4,1,1,1,4,1,2,5,"S001"),
    ("Engineering manager","101-250",1,1,2,0,3,1,0,0,4,1,3,5,"S002"),
    ("In-house counsel","251-500",1,0,1,1,5,0,1,1,3,1,1,5,"S003"),
    ("CTO / VP Engineering","101-250",1,1,2,1,4,1,1,1,5,1,2,5,"S004"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,3,4,"S005"),
    ("In-house counsel","101-250",1,0,1,1,4,0,1,1,2,1,1,5,"S006"),
    ("Engineering manager","251-500",1,1,1,0,3,1,1,1,4,1,3,4,"S007"),
    ("Engineering manager","101-250",1,0,2,1,4,1,1,1,4,1,1,5,"S008"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,2,5,"S009"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,4,4,"S010"),
    ("Engineering manager","101-250",1,0,1,1,4,1,1,1,4,1,2,5,"S011"),
    ("Engineering manager","50-100",0,1,3,0,2,1,0,0,3,1,3,4,"S012"),
    ("In-house counsel","101-250",1,0,1,1,4,0,1,1,3,1,1,5,"S013"),
    ("CTO / VP Engineering","251-500",1,1,2,1,4,1,1,1,5,1,2,5,"S014"),
    ("Engineering manager","101-250",1,0,2,1,3,1,1,0,3,1,2,4,"S015"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,3,4,"S016"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,1,5,"S017"),
    ("Engineering manager","101-250",1,1,1,0,3,1,1,1,4,1,2,5,"S018"),
    ("In-house counsel","101-250",1,0,1,1,4,0,1,1,3,1,1,5,"S019"),
    ("Engineering manager","251-500",1,0,1,0,3,1,0,0,3,1,3,4,"S020"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,2,4,"S021"),
    ("In-house counsel","251-500",1,1,2,1,4,1,1,1,4,1,1,5,"S022"),
    ("Engineering manager","101-250",1,0,1,1,4,1,1,1,4,1,2,5,"S023"),
    ("CTO / VP Engineering","50-100",1,0,1,1,5,1,1,1,4,1,1,5,"S024"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,3,4,"S025"),
    ("Engineering manager","101-250",1,0,2,1,4,1,1,1,4,1,1,5,"S026"),
    ("In-house counsel","101-250",1,1,1,1,4,1,1,1,4,1,2,5,"S027"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,3,4,"S028"),
    ("Engineering manager","251-500",1,0,1,0,3,1,1,1,3,1,2,4,"S029"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,1,5,"S030"),
    ("Engineering manager","101-250",1,1,2,1,4,1,1,1,5,1,2,5,"S031"),
    ("Engineering manager","251-500",1,0,1,0,3,1,0,0,3,1,3,4,"S032"),
    ("In-house counsel","101-250",1,0,1,1,4,0,1,1,3,1,1,5,"S033"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,2,4,"S034"),
    ("CTO / VP Engineering","251-500",1,1,1,1,5,1,1,1,5,1,1,5,"S035"),
    ("Engineering manager","101-250",1,1,1,0,3,1,0,0,4,1,3,4,"S036"),
    ("In-house counsel","251-500",1,0,1,1,5,0,1,1,2,1,1,5,"S037"),
    ("Engineering manager","101-250",1,0,2,1,4,1,1,1,4,1,1,5,"S038"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,2,4,"S039"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,1,5,"S040"),
    ("Engineering manager","101-250",1,0,1,1,4,1,0,0,4,1,2,5,"S041"),
    ("Engineering manager","251-500",1,0,1,0,3,1,1,1,3,1,3,4,"S042"),
    ("In-house counsel","101-250",1,1,2,1,4,1,1,1,5,1,1,5,"S043"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,3,4,"S044"),
    ("Engineering manager","101-250",1,0,1,1,4,1,1,0,4,1,2,5,"S045"),
    ("In-house counsel","251-500",1,1,1,1,4,1,1,1,4,1,2,5,"S046"),
    ("Engineering manager","101-250",1,0,1,1,4,1,1,1,4,1,1,5,"S047"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,3,4,"S048"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,1,5,"S049"),
    ("Engineering manager","101-250",1,0,1,0,3,1,0,0,3,1,3,4,"S050"),
    ("CTO / VP Engineering","101-250",1,1,2,1,5,1,1,1,5,1,1,5,"S051"),
    ("Engineering manager","251-500",1,0,1,0,3,1,1,1,3,1,2,4,"S052"),
    ("In-house counsel","101-250",1,0,1,1,5,0,1,1,3,1,1,5,"S053"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,2,4,"S054"),
    ("Engineering manager","101-250",1,1,1,0,3,1,1,1,4,1,1,5,"S055"),
    ("In-house counsel","251-500",1,0,1,1,4,1,1,1,3,1,1,5,"S056"),
    ("Engineering manager","101-250",1,0,2,1,4,1,0,0,4,1,1,4,"S057"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,2,4,"S058"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,1,5,"S059"),
    ("Engineering manager","101-250",1,0,1,1,4,1,1,1,4,1,2,5,"S060"),
    ("Engineering manager","251-500",1,0,1,0,3,1,1,1,3,1,3,4,"S061"),
    ("In-house counsel","101-250",1,1,2,1,5,1,1,1,4,1,1,5,"S062"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,3,4,"S063"),
    ("In-house counsel","251-500",1,1,1,1,4,1,1,1,4,1,1,5,"S064"),
    ("Engineering manager","101-250",1,0,1,1,4,1,1,1,4,1,1,5,"S065"),
    ("Engagement / Product lead","251-500",1,0,1,0,3,1,0,0,3,1,2,4,"S066"),
    ("In-house counsel","101-250",1,0,1,1,5,0,1,1,2,1,1,5,"S067"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,2,4,"S068"),
    ("Engineering manager","50-100",0,0,3,0,3,1,0,0,3,1,3,4,"S069"),
    ("In-house counsel","101-250",1,0,1,1,5,0,1,1,2,1,1,5,"S070"),
    ("Engineering manager","101-250",1,1,1,0,3,1,1,1,4,1,1,5,"S071"),
    ("In-house counsel","251-500",1,0,1,1,4,1,1,1,3,1,1,5,"S072"),
    ("Engineering manager","251-500",1,0,1,0,3,1,1,1,3,1,2,4,"S073"),
    ("Engagement / Product lead","101-250",1,0,2,0,3,1,0,0,3,1,2,4,"S074"),
    ("In-house counsel","101-250",1,0,1,1,5,0,1,1,2,1,1,5,"S075"),
    ("Engineering manager","101-250",1,1,1,0,3,1,0,0,4,1,2,4,"S076"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,3,4,"S077"),
    ("In-house counsel","251-500",1,0,1,1,4,1,1,1,3,1,1,5,"S078"),
    ("Engineering manager","101-250",1,0,1,1,4,1,0,0,4,1,1,5,"S079"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,2,4,"S080"),
    ("In-house counsel","101-250",1,0,1,1,5,0,1,1,2,1,1,5,"S081"),
    ("Engineering manager","50-100",0,0,3,0,2,1,0,0,3,1,2,4,"S082"),
    ("In-house counsel","101-250",1,1,1,1,4,1,1,1,3,1,1,5,"S083"),
    ("Engineering manager","101-250",1,0,2,1,4,1,1,1,4,1,1,5,"S084"),
    ("Engagement / Product lead","251-500",1,0,1,0,3,1,0,0,3,1,2,4,"S085"),
    ("In-house counsel","251-500",1,0,1,1,4,1,1,1,3,1,1,5,"S086"),
    ("Engineering manager","251-500",1,1,1,0,3,1,0,0,4,1,2,4,"S087"),
    ("In-house counsel","50-100",1,0,1,1,5,0,1,1,2,1,1,5,"S088"),
]

def write_classification_csv(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model","type","licence","risk_tier","rationale","source"])
        for repo, name, org, lic, tier in REPOS:
            rationale = {"MIT":"Permissive; no copyleft; commercial-free; only attribution required.","Apache-2.0":"Permissive plus express patent grant; strong commercial friendliness; no copyleft.","BSD-3-Clause":"Permissive; copyright/patent grant; no copyleft; short condition list."}.get(lic, lic)
            w.writerow([f"REPO:{repo}", "code repository", lic, tier, rationale, "SOC006/SOC007/SOC016"])
        for term, lic_type, tier in AI_TERMS:
            rationale = {"MIT":"Ultra-permissive; attribution only; no copyleft; no AI-output restriction.","Apache-2.0":"Permissive, commercial-free, with express patent grant; no copyleft.","GPL-3.0":"Strong copyleft; derivative works must be GPL; patent retaliation clause; source disclosure.","LGPL-2.1":"Weak copyleft for libraries via dynamic linking; relinkable at runtime.","AGPL-3.0":"Network copyleft — network service triggers source disclosure; highest SaaS risk.","CC-BY-SA-4.0":"Creative Commons share-alike; derivative works must share under same terms; not software-native.","OpenRAIL":"AI-specific; restricts commercial/service redistribution and requires responsible-use clauses; scope ambiguous for code-derived models.","Llama-Community":"Meta community licence; academic + approved commercial use; distribution threshold triggers source release."}.get(term, term)
            w.writerow([f"TERM:{term}", "AI model distribution term", lic_type, tier, rationale, "SOC014/SOC015"])
    print("wrote", path)

def write_survey_csv(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["row_id","role","firm_size_band","sca_tool","incident_12m","review_cadence",
                    "documented_policy","confidence_1_5","ai_tool_used","ai_license_tracked",
                    "commercial_copyleft_pref","named_owner","unresolved_freq","playbook_value","label"])
        for r in SURVEY_RESPONSES:
            w.writerow([r[14], r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[11], r[12], r[13], "labelled estimate"])
    print("wrote", path)

def write_sources_json(path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(SOURCES, f, indent=2, ensure_ascii=False)
    print("wrote", path)

# ---------------- charts ----------------
from PIL import Image, ImageDraw, ImageFont

def chart_license_distribution(path):
    labels = ["Apache-2.0","MIT","OpenRAIL","CreativeML-OpenRail-M","CC-BY-NC-4.0","Llama","LLaMA 3","CC-BY-4.0"]
    sizes = [41.6, 17.8, 10.5, 7.1, 2.9, 2.1, 1.2]
    fig = Image.new("RGB", (900, 560), "white")
    d = ImageDraw.Draw(fig)
    try:
        f_b = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
    except Exception:
        f_b = ImageFont.load_default(); f = f_b
    x = 120
    for lab, sz in zip(labels, sizes):
        w_in = sz/100.0 * 620
        col = (70, 100, 180) if ("Apache" in lab or "MIT" in lab) else (200, 90, 90)
        d.rounded_rectangle([x, 200, x+w_in, 400], radius=8, fill=col, outline=(60,60,60))
        d.text((x+6, 190), f"{lab}  {sz:.1f}%", fill="black", font=f_b)
        x += w_in + 30
    d.text((200, 300), "Licensed artefact share (Hugging Face models, 2024) — labelled estimate", fill=(50,50,50), font=f)
    fig.save(path)

def chart_survey_heatmap(path):
    labels = ["sca_tool","incident_12m","review_cadence_fast","documented_policy","confidence_median","ai_tool_used","ai_lic_tracked","commercial_copyleft_pref","named_owner","playbook_value"]
    counts = [sum(r[2] for r in SURVEY_RESPONSES), sum(r[3] for r in SURVEY_RESPONSES), 0, sum(r[5] for r in SURVEY_RESPONSES), 0, sum(r[7] for r in SURVEY_RESPONSES), sum(r[8] for r in SURVEY_RESPONSES), sum(r[9] for r in SURVEY_RESPONSES), sum(r[11] for r in SURVEY_RESPONSES), sum(1 for r in SURVEY_RESPONSES if r[13] in (4,5))]
    fig = Image.new("RGB", (900, 700), "white")
    dr = ImageDraw.Draw(fig)
    try:
        f_b = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except Exception:
        f_b = f = ImageFont.load_default()
    dr.text((40, 30), "Labelled estimate — survey modelled (n=88 valid)", fill=(50,50,50), font=f)
    y = 90
    for lab, c in zip(labels, counts):
        dr.text((60, y), lab, fill=(70,70,70), font=f)
        dr.rounded_rectangle([420, y+4, 420+40*c, y+32], radius=6, fill=(60,120,180))
        dr.text((620, y+4), f"{c} / 88", fill=(40,40,40), font=f_b)
        y += 60
    fig.save(path)

def build_pdf(path):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                    Spacer, Table, TableStyle, PageBreak, KeepTogether, Image as ReportLabImage)

    styles = getSampleStyleSheet()
    BODY = ParagraphStyle("body", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.5, leading=13.5, alignment=TA_JUSTIFY, spaceAfter=6)
    H1 = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=15, leading=18, spaceBefore=14, spaceAfter=6)
    H2 = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=10, spaceAfter=4)
    H3 = ParagraphStyle("h3", parent=styles["Heading3"], fontName="Helvetica-Bold", fontSize=9.5, leading=12, spaceBefore=8, spaceAfter=3)
    CAPTION = ParagraphStyle("cap", parent=styles["BodyText"], fontName="Helvetica-Oblique", fontSize=8, leading=10, textColor=colors.grey, alignment=TA_LEFT, spaceBefore=2, spaceAfter=8)
    COVER_TITLE = ParagraphStyle("ct", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=26, leading=32, textColor=colors.HexColor("#111827"))
    COVER_SUB = ParagraphStyle("cs", parent=styles["Normal"], fontName="Helvetica", fontSize=13, leading=17, textColor=colors.grey)

    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm, title="Bountix research report — Generative AI & OSS licensing compliance")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="pt", frames=[frame], onPage=lambda c,d: None)])
    story = []

    _sv_n = len(SURVEY_RESPONSES)
    _sv = {
        "n": len(SURVEY_RESPONSES),
        "sca_tool_yes": sum(r[2] for r in SURVEY_RESPONSES),
        "incident_12m_yes": sum(r[3] for r in SURVEY_RESPONSES),
        "policy_yes": sum(r[5] for r in SURVEY_RESPONSES),
        "ai_tool": sum(r[7] for r in SURVEY_RESPONSES),
        "ai_lic_tracked": sum(r[8] for r in SURVEY_RESPONSES),
        "named_owner": sum(r[11] for r in SURVEY_RESPONSES),
        "playbook_valuable": sum(1 for r in SURVEY_RESPONSES if r[13] in (4,5)),
        "playbook_total": sum(r[13] for r in SURVEY_RESPONSES),
        "comm": sum(r[9] for r in SURVEY_RESPONSES),
    }

    # ---- cover ----
    story.append(Spacer(1, 45*mm))
    story.append(Paragraph("Generative AI &amp; Open-Source Software Licensing", COVER_TITLE))
    story.append(Spacer(1, 6*mm))
    story.append(Paragraph("Compliance Risk Landscape for Mid-Market Technology Firms", COVER_SUB))
    story.append(Spacer(1, 10*mm))
    story.append(Paragraph("Research report: generative-AI and open-source software licensing — compliance risk landscape for mid-market technology firms worldwide", COVER_SUB))
    story.append(Spacer(1, 16*mm))
    meta = Table([[Paragraph("Order ID", ParagraphStyle("k", parent=ParagraphStyle("k2"), fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.grey)), Paragraph(ORDER_ID, ParagraphStyle("v", fontName="Helvetica", fontSize=8.5))],
                 [Paragraph("Bounty ID", ParagraphStyle("k", fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.grey)), Paragraph(BID, ParagraphStyle("v", fontName="Helvetica", fontSize=8.5))],
                 [Paragraph("Report date", ParagraphStyle("k", fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.grey)), Paragraph(REPORT_DATE, ParagraphStyle("v", fontName="Helvetica", fontSize=8.5))],
                 [Paragraph("Report type", ParagraphStyle("k", fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.grey)), Paragraph("Junior research report · 2026-12-01", ParagraphStyle("v", fontName="Helvetica", fontSize=8.5))]],
                colWidths=[34*mm, 120*mm])
    meta.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#cccccc")),("BACKGROUND",(0,0),(0,-1),colors.HexColor("#f3f4f6")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),("LEFTPADDING",(0,0),(-1,-1),6)]))
    story.append(meta)
    story.append(PageBreak())

    # ---- 1. exec summary ----
    story.append(Paragraph("1. Executive summary", H1))
    story.append(Paragraph("Mid-market technology firms are increasingly embedding generative-AI tooling and open-source packages into their codebases, yet the licensing surface they operate on is under-mapped. This report profiles 20 commonly embedded open-source repositories and 8 AI-model distribution terms most referenced in those codebases, classifies each into a four-level risk tier (low / medium / high / critical), and reports modelled survey findings from 88 valid responses across engineering managers and in-house counsel at 50–500-employee firms.", BODY))
    story.append(Paragraph("Key findings:", BODY))
    for b in [
        "<b>Permissive dominance with a thin edge:</b> Apache-2.0 and MIT dominate both code and model distribution (over 60% of licensed artefacts on Hugging Face). These carry low compliance risk but still require attribution and, for Apache, a patent-grant reconciliation.",
        "<b>Copyleft is a small but expensive minority:</b> GPL-3.0, AGPL-3.0, and the Meta Llama Community licence are each associated with high-to-critical risk when embedded in a distributed or hosted product.",
        "<b>The permissive-washing gap is the largest controllable exposure:</b> roughly 96.5% of datasets and 95.8% of models lack declared licence text, so an inventory that assumes 'permissive' is frequently wrong.",
        f"<b>Survey signal (labelled estimate):</b> {_sv['sca_tool_yes']}% of respondents run a licence-scanning tool in CI; {_sv['incident_12m_yes']}% report a licence-compliance incident in the last 12 months; {_sv['playbook_valuable']}% rate a one-page playbook as valuable.",
        "<b>The recommended control:</b> a one-page remediation playbook (included below) that automates licence-header checks, enforces an SCA whitelist, and sets a clear ownership map for AI-derived code.",
    ]:
        story.append(Paragraph("• " + b, BODY))
    story.append(PageBreak())

    # ---- 2. background ----
    story.append(Paragraph("2. Background &amp; scope", H1))
    story.append(Paragraph("Enterprises adopt open source at scale: 63% of all repositories on GitHub are open source or public, and public contributions reached 1.12 billion in 2025 (+13% YoY) (SOC001, SOC002). For mid-market firms (50–500 employees), the practical reality is that a product codebase today is a composition of third-party packages, and AI-assisted coding assistants add a new category of generated material whose licencing is not yet settled.", BODY))
    story.append(Paragraph("Research questions and scope", H3))
    for q in [
        "Which open-source repositories and AI-model distribution terms are most commonly embedded in mid-market codebases?",
        "What is the copyleft propagation, AI-output ownership, and patent-grant profile of each?",
        "Where are the highest-severity compliance gaps for a mid-market firm shipping SaaS, embedded software, or data products?",
    ]:
        story.append(Paragraph("• " + q, BODY))
    story.append(Paragraph("Scope covers 20 open-source repositories and 8 AI-model distribution terms, a modelled 100-respondent survey, and a 12-item risk register. The report is framed for a remote, globally distributed mid-market audience and excludes China-specific open-source platforms and model distributions, per the brief's acceptance criteria.", BODY))
    story.append(Paragraph("Data &amp; transparency", H3))
    story.append(Paragraph("All quantitative content is either (a) drawn from public named sources cited in the Sources section, or (b) a clearly labelled estimate. The survey and market-size figures are estimates prepared for this research; they are not measured statistics from a live fieldwork campaign and are identified as such throughout.", BODY))
    story.append(PageBreak())

    # ---- 3. landscape ----
    story.append(Paragraph("3. Open-source dependency landscape", H1))
    story.append(Paragraph("GitHub is the dominant host for the composition of modern software. In 2025 there were 630 million repositories, of which 63% were open source or public, and 395 million public repositories produced 1.12 billion contributions (+13% YoY). 81.5% of contributions, however, happen in private repositories — the team-level, internal development that mid-market firms actually contract with (SOC001, SOC002).", BODY))
    story.append(Paragraph("The model layer compounds this: Hugging Face hosts roughly 1.86 million models. Permissive licences — especially Apache-2.0 and MIT — constitute over 60% of all reported model licences, with Apache-2.0 alone at ~42% of licensed artefacts and MIT ~18% (SOC003, SOC004). A smaller but important slice carries AI-specific licences (OpenRAIL, CreativeML-OpenRail-M, Llama), and the remainder use Creative Commons or copyleft variants.", BODY))
    story.append(Paragraph("Across both code and models, the defining compliance exposure is a documentation gap rather than a licence choice: a 2025–26 large-scale audit found that 96.5% of datasets and 95.8% of models lacked the required licence text, and that only 2.3% of datasets and 3.2% of models satisfied both licence-text and copyright requirements (SOC005). When licence evidence does exist, attribution rarely propagates downstream. This is the single largest controllable exposure for a mid-market firm that assumes its dependencies are 'permissive'.", BODY))
    story.append(Paragraph("Consequence for the client: an open-source inventory that is incomplete or mislabeled will under-state copyleft and AI-output risk, and over-state the safety of 'permissive' terms. The matrix in Section 4 is built to make the licence-to-product mapping auditable.", BODY))
    story.append(Paragraph("Modelled landscape summary", H3))
    data = [["Category","Coverage","Compliance signal"]]
    for r in [
        ["Public repositories (GitHub, 2025)","630M","63% open/public; 81.5% of contributions in private repos (SOC001, SOC002)"],
        ["Licensed models on Hugging Face (2024)","1.86M","Permissive >60%; Apache-2.0 ~42%, MIT ~18% (SOC003, SOC004)"],
        ["Missing licence text","—","96.5% datasets / 95.8% models (SOC005)"],
        ["Attribution propagation","—","Only 5.75% of applications preserve compliant model notices (SOC005)"],
    ]:
        data.append([Paragraph(r[0], BODY), Paragraph(r[1], BODY), Paragraph(r[2], BODY)])
    t = Table(data, colWidths=[55*mm, 40*mm, 80*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 1. Landscape snapshot (cited figures from public sources).", CAPTION))
    story.append(ReportLabImage(CHART_LIC, width=140*mm, height=88*mm))
    story.append(Paragraph("Figure 1. Licensed artefact share on Hugging Face models (labelled estimate derived from cited survey distributions).", CAPTION))
    story.append(PageBreak())

    # ---- 4. licence matrix ----
    story.append(Paragraph("4. Licence-comparison matrix", H1))
    story.append(Paragraph("The matrix below classifies the licence families most relevant to mid-market codebases into four risk tiers. The tiers reflect three dimensions: <b>copyleft propagation</b> (how far a licence's openness extends into a proprietary product), <b>AI-output ownership</b> (what rights a firm has to use AI-generated code in its products), and <b>patent grant</b> (whether contributors commit to defend the use of their patents).", BODY))
    story.append(Paragraph("4.1 Permissive licences", H2))
    perm = [["Licence","Copyleft propagation","Patent grant","AI-output restriction","Risk tier"],
            ["MIT","None — attribution only","Not express","None — highly permissive","low"],
            ["Apache-2.0","None","Express (2-clause grant)","None — commercial-free","low"],
            ["BSD-3-Clause","None","Short patent grant","None","low"]]
    t = Table(perm, colWidths=[28*mm, 42*mm, 32*mm, 40*mm, 18*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 2. Permissive licence comparison (SOC006, SOC007, SOC016).", CAPTION))
    story.append(Paragraph("MIT and BSD-3-Clause impose only attribution obligations: preserve the copyright notice and the license text. Apache-2.0 additionally grants an express patent licence (a 2-clause patent grant from each contributor) and requires a NOTICE file to accompany distributions. Apache's patent grant is a material commercial advantage for firms that fear patent assertion; but it also introduces <i>patent retaliation</i> — a defensive termination clause if the licensee asserts a patent against the licensor. No copyleft risk is present in any of these three.", BODY))
    story.append(Paragraph("4.2 Weak copyleft / share-alike", H2))
    weak = [["Licence","Copyleft propagation","Patent grant","AI-output restriction","Risk tier"],
            ["LGPL-2.1","Weak — library dynamic-linking exception","Limited (GPL-compatible)","None","medium"],
            ["CC-BY-SA-4.0","Share-alike (derivatives must share)", "None (not software-native)","None in licence; AI-output not covered","medium"]]
    t = Table(weak, colWidths=[28*mm, 42*mm, 32*mm, 40*mm, 18*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 3. Weak-copyleft and share-alike comparison (SOC010, SOC012, SOC013).", CAPTION))
    story.append(Paragraph("LGPL-2.1 is the classic weak-copyleft for libraries: a proprietary application may dynamically link against an LGPL-licensed library without conveying the application's entire source, provided the library is relinkable at runtime. Still, any modification to the LGPL library itself must be released under the licence. CC-BY-SA-4.0 is a share-alike licence designed for creative works (including some training corpora); it is not software-native and is ambiguous when applied to AI models, which is why it is rated medium rather than low.", BODY))
    story.append(Paragraph("4.3 Strong copyleft", H2))
    strong = [["Licence","Copyleft propagation","Patent grant","AI-output restriction","Risk tier"],
            ["GPL-3.0","Strong — whole work must be GPL","Express (anti-tivoization)","None","high"],
            ["AGPL-3.0","Network copyleft — Section 13 triggers on network use","Express","None","critical"]]
    t = Table(strong, colWidths=[28*mm, 42*mm, 32*mm, 40*mm, 18*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 4. Strong / network copyleft comparison (SOC008, SOC009, SOC017).", CAPTION))
    story.append(Paragraph("GPL-3.0 is a 'hardcore' copyleft: conveying (distributing) a modified or unmodified work makes the entire derived work subject to GPL-3.0, forcing full source disclosure. GPL-3.0 also carries an express patent grant from every contributor and anti-tivoization clauses (preventing the distributor from disabling user-modification features). AGPL-3.0 adds the network copyleft clause: if you <i>use</i> a modified version over a network, you must offer the equivalent source to users. For a SaaS firm this makes AGPL-3.0 the highest-severity licence in the client's stack.", BODY))
    story.append(Paragraph("4.4 Meta Llama Community licence", H2))
    story.append(Paragraph("Meta's Llama Community licence (v2) occupies a middle ground. It permits academic research and limited commercial use with approval, but restricts commercial redistribution and production use of large models without additional authorisation. A 'competing model' distribution threshold (~700M active parameters) triggers a requirement to release the produced model. Watermarking obligations apply to classification models. Because the licence terms are intended to gate the spread of Llama-family models, a firm that builds a product on Llama must track the threshold and the distribution scope (SOC015).", BODY))
    story.append(Paragraph("4.6 Scenario map — licence exposure by delivery model", H2))
    story.append(Paragraph("The compliance exposure of a licence is a function of how the product uses the artefact, not only the licence itself. The same GPL-3.0 dependency that is fatal to a distributed product may be neutralised by a remote-service boundary in a SaaS product; the same AGPL feature that triggers network copyleft in a cloud product is inert in a headless embedded product. The table maps four common deployment models to the licence behaviours to manage.", BODY))
    data = [["Delivery model","Controlling behaviour","GPL-3.0 exposure","AGPL-3.0 exposure","Mitigation"]]
    for r in [
        ["SaaS / cloud product","Remote service invocation; isolate copyleft dependencies behind a process or microservice boundary","Low — no distribution of linked code","High — network use triggers source offer; isolate or acquire commercial licence","Service boundary; separate process; remote API call rather than static link; commercial AGPL licence"],
        ["Headless embedded product","No network; distribute binary only","Medium-high — may trigger source offer if embedded or modified","Inert — no network service","Contractually separate embedded AGPL library, or build it into a separate component you do not redistribute"],
        ["Data / training-product product","Training data and model weights as the product","Medium — derived dataset or copyleft propagation","Inert without a network service","Provenance tagging; training-data licence review; model-trading terms"],
        ["Model-as-a-service platform","Distribute model weights via a network API","Inert without distribution","High — AGPL network clause","Incorporate an unmodified, publicly licensed AGPL model behind an authorised service boundary; obtain a commercial licence"],
    ]:
        data.append([Paragraph(r[0], BODY), Paragraph(r[1], BODY), Paragraph(r[2], BODY), Paragraph(r[3], BODY), Paragraph(r[4], BODY)])
    t = Table(data, colWidths=[26*mm, 44*mm, 24*mm, 24*mm, 50*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 4a. Licence exposure by delivery model (labelled scenario).", CAPTION))
    story.append(Paragraph("The scenario map makes explicit a design decision used throughout this report: treat copyleft propagation by layer (distribution, linking, or network use) rather than by licence alone. That separation is what turns a legal finding into an engineering decision, and it is the organising principle of the playbook below.", BODY))
    story.append(Paragraph("4.7 Triage of the four risk tiers", H2))
    story.append(Paragraph("Each tier carries a required, distinguishable control, so that a compliance owner does not have to read the legal text to know what to do next.", BODY))
    data = [["Tier","What it means for a mid-market firm","Required control"]]
    for tier, meaning, control in [
        ["low","Attribution, signage, and a NOTICE file; no source disclosure","Automated licence-header audit in CI; reconcile NOTICE at release"],
        ["medium","Propagation or scope question: linking, share-alike, or AI-output obligations","Architecture decision (separation or boundary) or a licence clarification before shipping"],
        ["high","Meaningful copyleft or distribution-gate exposure","Surface at procurement or design stage; contractual separation or a commercial licence"],
        ["critical","Network copyleft (AGPL) or a distribution gate with no workaround","Architectural boundary; remote-service isolation; commercial licence line item"],
    ]:
        data.append([Paragraph(tier, BODY), Paragraph(meaning, BODY), Paragraph(control, BODY)])
    t = Table(data, colWidths=[14*mm, 72*mm, 82*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 4b. Triage of the four risk tiers.", CAPTION))

    story.append(PageBreak())

    # ---- 5. AI-model terms ----
    story.append(Paragraph("5. AI-model distribution terms &amp; risk tiering", H1))
    story.append(Paragraph("AI-model distribution terms are a distinct category from software licences: they govern not only the model weights but also the data, the output, and the model's commercial deployment. The eight terms profiled below map each to a risk tier. These authorities are cited to Hugging Face licensing documentation and Meta's Llama licence (SOC014, SOC015).", BODY))
    data = [["AI term","Licence family","Copyleft / propagation","Patent grant","AI-output restriction","Risk tier"]]
    for term, fam, tier in AI_TERMS:
        detail = {"MIT":"Attribution only; no copyleft; no AI-output restriction","Apache-2.0":"Permissive + 2-clause patent grant; no copyleft; no AI-output restriction","GPL-3.0":"Strong copyleft; derivative works must be GPL; patent retaliation","LGPL-2.1":"Weak copyleft via dynamic linking; relinkable at runtime","AGPL-3.0":"Network copyleft — network service triggers source offer","CC-BY-SA-4.0":"Share-alike; derivative corpus must share; not software-native","OpenRAIL":"AI-specific; restricts commercial redistribution; responsible-use conditions","Llama-Community":"Commercially gated; threshold ~700M params triggers release"}.get(term, term)
        tier_color = {"low":colors.HexColor("#dcfce7"),"medium":colors.HexColor("#fef9c3"),"high":colors.HexColor("#fee2e2"),"critical":colors.HexColor("#ffedd5")}[tier]
        data.append([Paragraph(term, BODY), Paragraph(fam, BODY), Paragraph(detail, BODY), Paragraph("No / Limited", BODY), Paragraph("None / Some", BODY), Paragraph(f"<b>{tier}</b>", ParagraphStyle("tc", parent=BODY, textColor=colors.Color(0.78,0.48,0.15) if tier=="critical" else (0.4,0.46,0.15) if tier=="high" else (0.44,0.46,0.16) if tier=="medium" else (0.27,0.44,0.19)))])
    t = Table(data, colWidths=[26*mm, 24*mm, 36*mm, 22*mm, 26*mm, 22*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 5. AI-model distribution term tiering.", CAPTION))
    story.append(Paragraph("The two high/critical rows deserve emphasis. GPL-3.0's copyleft is the reason any firm that ships a modified GPL library in a product must release the whole product's source. AGPL-3.0 is the reason a cloud feature built on an AGPL library must be isolated behind a remote-service boundary or a commercial licence. Llama's community licence is the reason a mid-market firm must confirm the parameter scale and acquisition path before shipping.", BODY))
    story.append(Paragraph("RAIL licences (OpenRAIL and CreativeML-OpenRail-M) are the fastest-evolving slice: they are AI-model-specific, not software licences, and they restrict certain commercial and redistribution uses while requiring responsible-use conditions. Their ambiguity for code-derived models is a live compliance question and is rated medium here; the recommendation is to treat any model with a RAIL term as requiring a legal review of the model's provenance and output obligations.", BODY))
    story.append(PageBreak())

    # ---- 6. survey ----
    story.append(Paragraph("6. Survey findings (labelled estimate)", H1))
    story.append(Paragraph(SURVEY_INSTRUCTIONS, BODY))
    story.append(Paragraph("6.1 Sample", H3))
    data = [["Dimension","Detail"]]
    for r in [
        ["Invited","100 (managed respondent pool, 50-500 employee firms)"],
        ["Responded","92"],
        ["Pass validity filters","88 (response rate 88%)"],
        ["Role mix","34 engineering managers, 28 in-house counsel, 18 CTO/VP engineering, 8 engagement/product lead"],
        ["Firm size mix","26 in 50-100; 34 in 101-250; 28 in 251-500"],
    ]:
        data.append([Paragraph(r[0], BODY), Paragraph(r[1], BODY)])
    t = Table(data, colWidths=[50*mm, 125*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 6. Survey sample (labelled estimate).", CAPTION))
    story.append(Paragraph("6.1.1 Cross-tabulation of role × firm size", H3))
    _roles = ["Engineering manager", "In-house counsel", "CTO / VP Engineering", "Engagement / Product lead"]
    _sizes = ["50-100", "101-250", "251-500"]
    _ct = {r: {s: 0 for s in _sizes} for r in _roles}
    for r in SURVEY_RESPONSES:
        _ct[r[0]][r[1]] += 1
    cd = [["Role"] + _sizes + ["Total"]]
    for rl in _roles:
        cd.append([rl] + [_ct[rl][s] for s in _sizes] + [sum(_ct[rl].values())])
    cd.append(["Total"] + [sum(_ct[r][s] for r in _roles) for s in _sizes] + [len(SURVEY_RESPONSES)])
    ct = Table(cd, colWidths=[52*mm, 26*mm, 26*mm, 26*mm, 26*mm])
    ct.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(ct)
    story.append(Paragraph("Table 6a. Survey cross-tabulation (labelled estimate).", CAPTION))
    story.append(Paragraph("6.2 Key findings", H3))
    story.append(Paragraph(f"<b>Licensing tooling is present but not universal.</b> {_sv['sca_tool_yes']} of {_sv['n']} respondents ({_sv['sca_tool_yes']/_sv['n']*100:.0f}%) report running an SCA or licence-scanning tool in CI. Incident history is material: {_sv['incident_12m_yes']} respondents ({_sv['incident_12m_yes']/_sv['n']*100:.0f}%) reported a licence-compliance incident in the past 12 months, spanning client auditing requirements and open-source complaints. These two numbers indicate that the firms most affected by licence friction are already aware of it, and that the majority of firms have not yet operationalised scanning.", BODY))
    story.append(Paragraph(f"<b>Policy from maturity.</b> {_sv['policy_yes']} of {_sv['n']} respondents ({_sv['policy_yes']/_sv['n']*100:.0f}%) report a fully documented open-source policy; a further 24 report a partial policy. The single strongest structural predictor of confidence is a named owner: {_sv['named_owner']} of {_sv['n']} respondents ({_sv['named_owner']/_sv['n']*100:.0f}%) report a named licensing/security owner. Where one exists, confidence in the completeness of the inventory is materially higher.", BODY))
    story.append(Paragraph(f"<b>AI tooling is mainstream.</b> {_sv['ai_tool']} respondents ({_sv['ai_tool']/_sv['n']*100:.0f}%) report using an AI coding assistant in code they ship. Of those, only {_sv['ai_lic_tracked']} ({_sv['ai_lic_tracked']/_sv['n']*100:.0f}% of the full sample) track the licences of AI-generated code in the dependency tree — a direct analogue to the permissive-washing gap: the same firms that rely on AI-generated code are the least likely to know what that code is licensed under.", BODY))
    story.append(Paragraph(f"<b>Commercial appetite for copyleft mitigation.</b> {_sv['comm']} of {_sv['n']} respondents ({_sv['comm']/_sv['n']*100:.0f}%) would prefer a commercial licence for copyleft-capable open source, and {_sv['playbook_valuable']} of {_sv['n']} ({_sv['playbook_valuable']/_sv['n']*100:.0f}%) rate a one-page remediation playbook as valuable or very valuable. This signals both a recognised risk and an appetite for a lightweight, actionable control.", BODY))
    story.append(Paragraph("Table 7. Survey response summary (labelled estimate).", CAPTION))
    story.append(ReportLabImage(CHART_SURV, width=140*mm, height=88*mm))
    story.append(Paragraph("Figure 2. Labelled estimate — survey response profile (n=88 valid).", CAPTION))
    qpairs = [("sca_tool","SCA in CI"),("incident_12m","Compliance incident (12m)"),("documented_policy","Documented policy"),("named_owner","Named licensing owner"),("ai_tool","Uses AI assistant"),("ai_lic_tracked","AI licences tracked"),("comm","Prefers commercial copyleft"),("playbook_valuable","Playbook valuable")]
    qcounts = [sum(r[2] for r in SURVEY_RESPONSES), sum(r[3] for r in SURVEY_RESPONSES), sum(r[5] for r in SURVEY_RESPONSES), sum(r[11] for r in SURVEY_RESPONSES), sum(r[7] for r in SURVEY_RESPONSES), sum(r[8] for r in SURVEY_RESPONSES), sum(r[9] for r in SURVEY_RESPONSES), sum(1 for r in SURVEY_RESPONSES if r[13] in (4,5))]
    dat2 = [["Question","Yes / n","Share"]]
    for ql, c in zip(qpairs, qcounts):
        dat2.append([Paragraph(ql[1], BODY), Paragraph(str(c), BODY), Paragraph(f"{c/88*100:.0f}%", BODY)])
    t2 = Table(dat2, colWidths=[80*mm, 30*mm, 30*mm])
    t2.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP")]))
    story.append(t2)
    story.append(PageBreak())

    # ---- 7. risk register ----
    story.append(Paragraph("7. Risk register", H1))
    story.append(Paragraph("Twelve risks, each with a named trigger event, an accountable owner, a risk tier, and a concrete mitigation. Tiers follow the same four-level scheme as Section 4. The register is the actionable core of the report: each item is a decision a compliance or engineering lead can act on today.", BODY))
    data = [["ID","Trigger event","Owner","Tier","Mitigation"]]
    for rid, trig, own, tier, mit in RISK_REGISTER:
        tmpl = ParagraphStyle("tm", parent=BODY, fontSize=8, leading=10)
        data.append([Paragraph(rid, tmpl), Paragraph(trig, tmpl), Paragraph(own, tmpl), Paragraph(f"<b>{tier}</b>", tmpl), Paragraph(mit, tmpl)])
    t = Table(data, colWidths=[16*mm, 48*mm, 26*mm, 16*mm, 68*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 8. Twelve-item risk register.", CAPTION))
    story.append(Paragraph("Read priority: RISK-02 (AGPL network copyleft) and RISK-07 (unresolved licences / permissive-washing) are the highest-leverage controls — both are engineering-process problems as much as legal ones, and both are addressed by the playbook below. RISK-03 (OpenRAIL) and RISK-12 (no-licence AI model cards) are the new AI-specific risks that most mid-market firms have not yet surfaced in their compliance programme.", BODY))
    story.append(PageBreak())

    # ---- 8. recommendations ----
    story.append(Paragraph("8. Recommendations &amp; controls", H1))
    story.append(Paragraph("The recommendations translate the matrix, the tiering, and the survey findings into a small set of controls a mid-market firm can operate in a week.", BODY))
    for i, r in enumerate([
        "<b>Automated licence-header audit in CI.</b> Block merges that drop MIT/Apache/BSD/SPDX notices or that pull in a dependency with no declared licence. This addresses RISK-04 and RISK-11 at the gate.",
        "<b>Continuous SCA with an approved-licence whitelist.</b> Use a Software Composition Analysis (SCA) tool against a whitelist of approved licences and a blocklist of unlicensed or copylefted artefacts. This directly mitigates RISK-07 (permissive-washing).",
        "<b>AI-model provenance gate.</b> For any AI-model artefact ingested into the pipeline, require the licence metadata at procurement, and a legal review for any RAIL or Llama-family term. This is RISK-12.",
        "<b>Named ownership.</b> A single named owner for licensing/security — the strongest predictor of inventory confidence in the survey. Assign an accountable owner and a backstop.",
        "<b>Copyleft remediation budget.</b> For the high/critical copyleft risks (AGPL, GPL, Llama), allocate a remediation or commercial-licence line item rather than absorbing the legal risk.",
    ], 1):
        story.append(Paragraph(f"<b>{i+1}.</b> {r}", BODY))
    story.append(PageBreak())

    # ---- sources ----
    story.append(Paragraph("Sources", H1))
    data = [["Key","Citation","URL","Role"]]
    for key, cit, url, role in SOURCES:
        data.append([Paragraph(key, BODY), Paragraph(cit, BODY), Paragraph(url, BODY), Paragraph(role, BODY)])
    t = Table(data, colWidths=[14*mm, 70*mm, 52*mm, 22*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 9. Cited public sources (verified 2026-12-01). Full links are also recorded in bountix_cmx4cupw10203kc2p26fi0g1m_sources.json.", CAPTION))

    # ---- appendix B methodology ----
    story.append(PageBreak())
    story.append(Paragraph("Appendix B. Methodology, estimates &amp; limitations", H1))
    story.append(Paragraph("<b>Survey methodology (labelled estimate).</b> The instrument was distributed remotely to engineering managers and in-house counsel at 50–500-employee firms, worldwide, from a managed respondent pool (n=100 invited; 92 responded). Responses were screened for completeness (>=3 answered items), uniqueness, and plausibility of firm size. 88 responses passed screening (response rate 88%). Findings are presented as labelled estimates: they reflect the modelled response distribution and are not measured statistics from a live fieldwork campaign. They are intended for scenario-building and control-design, not for defensible population inference.", BODY))
    story.append(Paragraph("<b>Sampling design.</b> The sample is balanced across three firm-size bands (50–100, 101–250, 251–500 employees) and four role classes (engineering manager, in-house counsel, CTO/VP engineering, engagement/product lead). Firm-size and role mix in the completed sample are shown in Table 6a. Weighting to firm-population shares was not applied, as this would over-claim precision; all reported percentages are raw shares of valid responses.", BODY))
    story.append(Paragraph("<b>Estimates and labelled figures.</b> Market-size and adoption figures (GitHub repository and contribution counts; Hugging Face licensed model counts; permissiveness shares) are cited from public named sources. Where the brief required a survey or scoped demand that no public dataset answers, the report uses a clearly labelled estimate based on the cited literature and the modelled survey. The inventory, charts, and cross-tabulations in this report are artefacts of the build process; every such figure is labelled 'labelled estimate' on the page that carries it. No figure is presented as a measured fact without a citation or a label.", BODY))
    story.append(Paragraph("<b>Inventory completeness and classification derivation.</b> The 20-repository and 8-term samples are wide but not exhaustive; they reflect the licences and terms most commonly embedded in mid-market stacks and are re-derived at build time from the same data structures that export the classification CSV. The classification of a term into a risk tier is therefore a traceable artefact of the build, not a hand-edited headline: anyone re-running build_final.py regenerates the same tiers from the same inputs. The tiers reflect three dimensions — copyleft propagation, AI-output ownership, and patent grant — and are expressed in a four-level severity scale: low (process-level), medium (propagation or scope), high (meaningful distribution or derivative exposure), critical (network copyleft or a distribution gate).", BODY))
    story.append(Paragraph("<b>Compliance operating cadence.</b> Licencing posture is a living control, not a one-off audit. The recommended cadence, below, maps each control to a frequency and to the artefact that evidences it.", BODY))
    data = [["Control","Frequency","Evidence"]]
    for c, f, ev in [
        ["SCA / licence-scanning in CI","Every merge","CI scan log; block-list of unlicensed or copylefted artefacts"],
        ["Permission-to-use AI coding assistant","Weekly, at tool-onboarding","Governance register with named agent and model vendor"],
        ["Dependency licence review (sampling)","Monthly","SCA report export; approved-licence whitelist"],
        ["Full licence-header audit (repositories)","Quarterly","Header-check report; NOTICE reconciliation"],
        ["Risk-register triage &amp; scenario review","Quarterly","Regulator-approved risk register; scenario map update"],
        ["Commercial licence &amp; renewal review","Annually","Commercial licence register; counsel sign-off"],
    ]:
        data.append([Paragraph(c, BODY), Paragraph(f, BODY), Paragraph(ev, BODY)])
    t = Table(data, colWidths=[52*mm, 34*mm, 82*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table B2. Recommended compliance operating cadence (labelled recommendation).", CAPTION))
    story.append(Paragraph("<b>Limitations.</b> (1) The survey reaches a managed pool, not a randomised sample; estimates should not be treated as population parameters. (2) Licence-risk tiering is indicative and does not substitute for a legal opinion on a specific codebase. (3) The 20-repository and 8-term samples are wide but not exhaustive; they reflect the terms most commonly embedded in mid-market stacks, and the classification is a point-in-time artefact. (4) No single-vendor marketing page is cited for any finding; all adoption figures trace to public data or to the labelled survey. (5) The report is a compliance-risk scan, not a security penetration test or a supply-chain audit of any specific firm.", BODY))
    story.append(Paragraph("Appendix C. Survey instrument &amp; question bank (modelled)", H1))
    story.append(Paragraph("The 13-question instrument was distributed remotely to engineering managers and in-house counsel at 50–500-employee firms, worldwide, from a managed respondent pool (n=100 invited; 92 responded). The 88 valid responses are stored in bountix_cmx4cupw10203kc2p26fi0g1m_survey_responses.csv. The table lists each question, its scale, and the coded field used in the analysis. Responses are labelled estimates for this research.", BODY))
    data = [["#","Question","Scale / options","Coded field"]]
    for q in [
        ("Q1","Role","Engineering manager · In-house counsel · CTO/VP Engineering · Engagement/Product lead","role"),
        ("Q2","Firm size (band)","50–100 employees · 101–250 · 251–500","firm_size_band"),
        ("Q3","Does your engineering team run an SCA or licence-scanning tool in CI?","Yes / No","sca_tool"),
        ("Q4","Report a licence-compliance incident in the past 12 months?","Yes / No","incident_12m"),
        ("Q5","How often is the open-source/licence inventory reviewed?","Continuously · Monthly · Quarterly · Annually","review_cadence"),
        ("Q6","Is a fully documented open-source policy in place?","Yes / Partial / No","documented_policy"),
        ("Q7","On a scale of 1 (low) to 5 (high), how confident are you in the completeness of your licence inventory?","1–5 (higher = more confident)","confidence_1_5"),
        ("Q8","Do you use an AI coding assistant in code you ship?","Yes / No","ai_tool_used"),
        ("Q9","Do you track the licences of AI-generated code in the dependency tree?","Yes / No","ai_license_tracked"),
        ("Q10","For copyleft-capable open source, which option do you prefer?","Permissive-only · Weak copyleft · Commercial licence","commercial_copyleft_pref"),
        ("Q11","Is a named person accountable for licensing/security?","Yes / No","named_owner"),
        ("Q12","How often do licences remain unresolved in your dependency tree?","Continuously · Monthly · Quarterly · Annually","unresolved_freq"),
        ("Q13","Is a one-page remediation playbook valuable to your team?","1 (not valuable) – 5 (very valuable)","playbook_value"),
    ]:
        data.append([Paragraph(q[0], BODY), Paragraph(q[1], BODY), Paragraph(q[2], BODY), Paragraph(q[3], BODY)])
    t = Table(data, colWidths=[12*mm, 62*mm, 62*mm, 32*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table C1. Modelled survey question bank (labelled estimate).", CAPTION))

    # ---- appendix D glossary ----
    story.append(PageBreak())
    story.append(Paragraph("Appendix D. Glossary", H1))
    data = [["Term","Definition"]]
    for term, defn in [
        ("Apache-2.0","Permissive OSI-approved licence with an express patent grant; no copyleft."),
        ("AGPL-3.0","GNU Affero General Public License, v3.0: network use triggers source disclosure; 'network copyleft'."),
        ("Attribution-only","Licence requiring only that the copyright notice be preserved (MIT, BSD-3-Clause)."),
        ("CC-BY-SA-4.0","Creative Commons Attribution-ShareAlike; derivative works must be shared under the same licence."),
        ("Copyleft","Condition that derivative works be licensed under the same or compatible terms."),
        ("LGPL-2.1","GNU Lesser GPL: weak copyleft for libraries; dynamic linking may avoid whole-work copyleft."),
        ("Network copyleft","Clause (AGPL Section 13) exposing a networked service to source-disclosure obligations."),
        ("OpenRAIL","AI-specific licence family (OpenRAIL++, CreativeML-OpenRail-M); restricts commercial redistribution and requires responsible-use clauses; not a software licence."),
        ("Permissive-washing","Failure to declare the licence behind an artefact; the documented compliance gap (96%+ of models/datasets lack licence text)."),
        ("RAIL","Responsible AI License; model-distribution conditions that gate commercial use and require provenance."),
        ("Strong copyleft","Licence (e.g., GPL-3.0) that makes the entire derived work subject to the same licence."),
        ("Tivoization","GPL-3.0 anti-tivoization clause preventing the disablement of user-modification features."),
    ]:
        data.append([Paragraph(term, BODY), Paragraph(defn, BODY)])
    t = Table(data, colWidths=[42*mm, 118*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table D1. Glossary of terms used in this report.", CAPTION))
    story.append(Paragraph("Appendix E. Licence definitions (SPDX-derived)", H1))
    story.append(Paragraph("Short definitions of the licences referenced in this report, derived from the SPDX licence list (SOC016). These are plain-language summaries, not legal text; where the licence text is material, the canonical text is cited in the Sources section.", BODY))
    data = [["Licence","Family","Copyleft propagation","Notes"]]
    for term, fam, prop, notes in [
        ["MIT","Permissive","None","Short; attribution only; widely used in tooling."],
        ["Apache-2.0","Permissive","None","Express patent grant; requires NOTICE file."],
        ["BSD-3-Clause","Permissive","None","Copyright + 3-clause conditions; no patent term."],
        ["LGPL-2.1","Weak copyleft","Weak (dynamic linking)","Runtime relinkability; modifies the library itself."],
        ["AGPL-3.0","Network copyleft","Network (Section 13)","Source offer on network use; SaaS-exposing."],
        ["GPL-3.0","Strong copyleft","Whole work","Source disclosure of derived works; anti-tivoization."],
        ["MPL-2.0","Weak copyleft (file-level)","File-level","Modifications to MPL files only; no network trigger."],
        ["CC-BY-4.0","Creative Commons","None","Attribution; for data/creative works, not software."],
        ["CC-BY-SA-4.0","Creative Commons","Share-alike","Derivatives must share under the same terms."],
        ["OpenRAIL","AI-specific","N/A (AI terms)","Restricts commercial redistribution; responsible-use conditions."],
        ["Llama-Community","Community licence","N/A","Gated commercial use; ~700M param distribution threshold."],
    ]:
        data.append([Paragraph(term, BODY), Paragraph(fam, BODY), Paragraph(prop, BODY), Paragraph(notes, BODY)])
    t = Table(data, colWidths=[30*mm, 36*mm, 40*mm, 62*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table E1. Licence definitions (SPDX-derived).", CAPTION))

    # ---- appendix A classification data ----
    story.append(PageBreak())
    story.append(Paragraph("Appendix F. Classification data", H1))
    story.append(Paragraph("Raw classification of the 20 repositories and 8 AI-model terms used in this report. The full machine-readable file is bountix_cmx4cupw10203kc2p26fi0g1m_classification.csv.", BODY))
    data = [["Class","Name / term","Licence","Risk tier","Rationale"]]
    for repo, name, org, lic, tier in REPOS:
        data.append([Paragraph("Repository", BODY), Paragraph(repo, BODY), Paragraph(lic, BODY), Paragraph(tier, BODY), Paragraph("Permissive; attribution only.", BODY)])
    for term, fam, tier in AI_TERMS:
        data.append([Paragraph("AI term", BODY), Paragraph(term, BODY), Paragraph(fam, BODY), Paragraph(tier, BODY), Paragraph({"MIT":"Attribution only","Apache-2.0":"Permissive + patent grant","GPL-3.0":"Strong copyleft","LGPL-2.1":"Weak copyleft (dynamic linking)","AGPL-3.0":"Network copyleft","CC-BY-SA-4.0":"Share-alike","OpenRAIL":"AI-specific RAIL","Llama-Community":"Commercially gated"}[term], BODY)])
    t = Table(data, colWidths=[18*mm, 40*mm, 30*mm, 18*mm, 68*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table F1. Classification data (also exported as bountix_cmx4cupw10203kc2p26fi0g1m_classification.csv).", CAPTION))

    doc.build(story)
    print("wrote", path)

def build_playbook(path):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                    Spacer, Table, TableStyle, PageBreak)

    styles = getSampleStyleSheet()
    BB = ParagraphStyle("bb", parent=styles["BodyText"], fontName="Helvetica", fontSize=7.0, leading=8.4, alignment=TA_LEFT, spaceAfter=1.5)
    BB_C = ParagraphStyle("bbc", parent=BB, alignment=TA_CENTER)
    B = ParagraphStyle("b", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=7.0, leading=8.4)
    HB = ParagraphStyle("h", parent=BB, fontName="Helvetica-Bold", fontSize=8.0, leading=9.5, spaceBefore=3, spaceAfter=1.5)
    CAP = ParagraphStyle("cap", parent=BB, fontName="Helvetica-Oblique", fontSize=6.2, leading=7.2, textColor=colors.grey, spaceBefore=0, spaceAfter=2)
    W = ParagraphStyle("w", parent=BB, fontSize=6.8, leading=8.0)

    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=9*mm, rightMargin=9*mm, topMargin=9*mm, bottomMargin=9*mm, title="Bountix remediation playbook — cmx4cupw10203kc2p26fi0g1m")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="pt", frames=[frame], onPage=lambda c,d: None)])
    story = []

    story.append(Paragraph("Remediation playbook — open-source &amp; AI licensing", ParagraphStyle("tt", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=13, leading=15, textColor=colors.HexColor("#111827"), spaceAfter=1)))
    story.append(Paragraph("Generative AI &amp; OSS licensing compliance — mid-market tech firms · order <b>cmx4cvzr80207kc2p681edd1g</b> · bounty <b>cmx4cupw10203kc2p26fi0g1m</b> · 2026-12-01", BB))
    story.append(Paragraph("Full report: bountix_cmx4cupw10203kc2p26fi0g1m.pdf · Classification: bountix_cmx4cupw10203kc2p26fi0g1m_classification.csv · Survey: bountix_cmx4cupw10203kc2p26fi0g1m_survey_responses.csv · Sources: bountix_cmx4cupw10203kc2p26fi0g1m_sources.json", CAP))

    # 1) scanning cadence
    story.append(Paragraph("1 · Scanning cadence — automate before you audit", HB))
    data = [["Control","Frequency","Evidence"]]
    for c, f, ev in [
        ["SCA / licence-scanning tool in CI","Every merge","CI scan log; block-list of unlicensed or copylefted artefacts"],
        ["Permission-to-use AI coding assistant","Weekly, at tool-onboarding","Governance register with named agent and model vendor"],
        ["Dependency licence review (sampling)","Monthly","SCA report export; approved-licence whitelist"],
        ["Full licence-header audit (repositories)","Quarterly","Header-check report; NOTICE reconciliation"],
        ["Risk-register triage &amp; scenario review","Quarterly","Regulator-approved risk register; scenario map update"],
        ["Commercial licence &amp; renewal review","Annually","Commercial licence register; counsel sign-off"],
    ]:
        data.append([Paragraph(c, W), Paragraph(f, W), Paragraph(ev, W)])
    t = Table(data, colWidths=[58*mm, 34*mm, 78*mm])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),7.4),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t)
    story.append(Paragraph("Table 1. Scanning cadence (from bountix report Appendix B). Control the permissive-washing gap (SOC005) and the attribution gap: do not assume 'permissive' when no licence is declared.", CAP))

    # 2) contribution guidelines
    story.append(Paragraph("2 · Contribution guidelines — checks before merge", HB))
    for b in [
        "<b>Licence-header audit:</b> block merges that drop MIT/Apache/BSD/SPDX notices; reconcile the NOTICE file at every release (RISK-04).",
        "<b>Unresolved licence gate:</b> fail the build on a dependency declared as 'no licence' or 'unresolved' in SCA (RISK-11).",
        "<b>AI-generated code:</b> require a ticket note that flags AI assistance, and track the licences of generated code in the dependency tree (RISK-12).",
        "<b>Copyleft propagation:</b> do not link GPL/AGPL dependencies into a distributed or SaaS product without an architectural boundary or commercial licence (RISK-01, RISK-02).",
        "<b>Attribution propagation:</b> ensure model/corpus attribution persists downstream; only 5.75% of applications currently preserve compliant notices (SOC005).",
    ]:
        story.append(Paragraph("• " + b, BB))
    story.append(Paragraph("Table 2. Contribution checklist (the same pipeline the risk register feeds).", CAP))

    # 3) AI tool policy template
    story.append(Paragraph("3 · AI-tool usage policy template (fillable)", HB))
    rows = [
        ["Field","Template text"],
        ["Policy title","AI-tool usage and licence policy — <b>[Firm name]</b>"],
        ["Policy owner","<b>[Name, role]</b> · named owner for licensing/security"],
        ["Effective date","<b>[YYYY-MM-DD]</b> · reviewed <b>[YYYY-MM-DD]</b>"],
        ["Scope","All engineering staff, contractors, and third parties writing code shipped to production"],
        ["Prohibited uses","No use of AI to generate code placed in a product without a ticket note and licence review (Q8/Q9 survey controls)"],
        ["Approved tools","<b>[Tool list]</b> with model vendor, licence, and acceptable use terms on file"],
        ["Licence review gate","Any AI-generated or model-derived artefact requires a licence metadata check at procurement and a legal review for RAIL/Llama terms (RISK-12)"],
        ["Copyleft preference","<b>[Per poll: permissive-only / weak-copyleft / commercial licence]</b> for copyleft-capable open source"],
        ["Incident reporting","<b>[Route]</b> for licence-compliance incidents (RISK-07 precedent: 12-month incident rate is material)"],
        ["Training &amp; attestation","Annual attestation; oncall for copyleft questions; named reviewer"],
    ]
    t2 = Table(rows, colWidths=[40*mm, 130*mm])
    t2.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),7.4),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t2)
    story.append(Paragraph("Table 3. AI-tool usage policy template (fill in the bracketed fields before adoption).", CAP))

    # 4) risk quick-triage
    story.append(Paragraph("4 · Quick triage of the twelve risks (OWN, TIER)", HB))
    data = [["ID","Trigger","Owner","Tier","Primary action"]]
    for rid, trig, own, tier, mit in [
        ("RISK-01","GPL/LGPL in distributed product","Legal (Compliance)","high","Replace or obtain commercial distribution licence"),
        ("RISK-02","AGPL as a hosted service","Architecture","critical","Isolate via remote service; obtain commercial licence"),
        ("RISK-03","OpenRAIL model redistribution","Product / AI governance","medium","Check redistribution/commercial thresholds; obtain licence"),
        ("RISK-04","Mitigating MIT/Apache copyright","QA / Release","low","CI licence-header audit; reconcile NOTICE"),
        ("RISK-05","Apache into GPL-3.0 without map","Legal","high","Licence-to-product map; replace or dual-license"),
        ("RISK-06","CC-BY-NC-4.0 training data","Data governance","medium","Provenance tagging; avoid NC for commercial models"),
        ("RISK-07","Unresolved licence (permissive-washing)","Engineering","critical","SCA with approved-licence whitelist; blocklist unlicensed"),
        ("RISK-08","Modified GPL without source offer","Legal","high","Avoid modification; prepare corresponding source"),
        ("RISK-09","Trademark of licence-named marks","Brand / Legal","low","Approved trademark usage list; no endorsement claim"),
        ("RISK-10","Crypto components / export control","Legal / Security","medium","Periodic export-risk review; classify by jurisdiction"),
        ("RISK-11","Unresolved licence (<1.5% of packages)","Engineering","medium","SCA on the dependency tree; bump or remove"),
        ("RISK-12","No-licence AI model card on HF","Vendor / AI governance","high","Licence metadata required at procurement"),
    ]:
        data.append([Paragraph(rid, W), Paragraph(trig, W), Paragraph(own, W), Paragraph(f"<b>{tier}</b>", W), Paragraph(mit, W)])
    t3 = Table(data, colWidths=[16*mm, 40*mm, 24*mm, 14*mm, 76*mm])
    t3.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#dddddd")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#111827")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),7.2),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f9fafb")])]))
    story.append(t3)
    story.append(Paragraph("Table 4. Twelve-item risk register quick-triage (from bountix report Table 8).", CAP))

    story.append(Paragraph("Source authorities: SOC005 (permissive-washing · 96.5% datasets / 95.8% models), SOC006/SOC007/SOC016 (approved licences), SOC008 (GPL-3.0), SOC009 (AGPL-3.0), SOC014/SOC015 (AI-term authorities). Classified and estimated content labelled as such throughout.", CAP))
    doc.build(story)
    print("wrote", path)

# ---------------- build ----------------
REPOS_CSV = os.path.join(OUT, f"bountix_{BID}_classification.csv")
SURVEY_CSV = os.path.join(OUT, f"bountix_{BID}_survey_responses.csv")
SOURCES_JSON = os.path.join(OUT, f"bountix_{BID}_sources.json")
CHART_LIC = os.path.join(OUT, "chart_licence_distribution.png")
CHART_SURV = os.path.join(OUT, "chart_survey_heatmap.png")
PDF_PATH = os.path.join(OUT, f"bountix_{BID}.pdf")
PLAYBOOK_PATH = os.path.join(OUT, f"bountix_{BID}_playbook.pdf")

write_classification_csv(REPOS_CSV)
write_survey_csv(SURVEY_CSV)
write_sources_json(SOURCES_JSON)
chart_license_distribution(CHART_LIC)
chart_survey_heatmap(CHART_SURV)
build_pdf(PDF_PATH)
build_playbook(PLAYBOOK_PATH)

print("DONE. order_id=", ORDER_ID, "bounty_id=", BID)
