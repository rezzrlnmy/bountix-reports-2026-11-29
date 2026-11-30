#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: open-source AI adoption among freelance content producers.
Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ibave018dkc2p9caa3v9s.py
All figures attributed to named public sources. All modelled values labelled ANALYST ESTIMATE.
"""
import csv, os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, String
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2ibave018dkc2p9caa3v9s"
PDF = os.path.join(OUT, "bountix_" + BID + ".pdf")
CSVF = os.path.join(OUT, "bountix_" + BID + "_evidence_register.csv")

# ----------------------------------------------------------------------------
# SOURCE REGISTER: every item is named, public and has a resolvable URL.
# ----------------------------------------------------------------------------
SOURCES = [
 dict(id="S01", name="Upwork Research Institute, Freelance Forward 2023 (2023)", typ="Survey", url="https://investors.upwork.com/news-releases/news-release-details/upwork-study-finds-64-million-americans-freelanced-2023-adding", key="n=3,000 US adults (1,142 freelancers), fielded 24 Oct-9 Nov 2023; 20% of freelancers use generative AI multiple times/week vs 9% of non-freelancers"),
 dict(id="S02", name="Upwork Research Institute / Walr and Workplace Intelligence (2024)", typ="Survey", url="https://www.upwork.com/research/ai-enhanced-work-models", key="n=2,500 global workers (625 freelancers), fielded 16 Apr-5 May 2024; 48% of freelancers somewhat/highly AI-skilled; 34% use AI tools 1-2 days/week or more"),
 dict(id="S03", name="Fiverr, 2024 Generative AI Usage Report (2024)", typ="Platform survey", url="https://investors.fiverr.com/news-releases/news-release-details/guess-what-nobody-and-everybody-cares-about-ai", key="n=3,300 active Fiverr freelancers, 20-31 Aug 2024; 63% use GenAI; 36% pay for AI subscriptions; ChatGPT 88%, Midjourney 37%, Firefly 29%, Quillbot 18%, Hugging Face 18%, Gemini 15%; text/content 40%, visuals 19%, data 18%; 67% report productivity gain"),
 dict(id="S04", name="Freelancer.com, Global Generative AI Survey (2024)", typ="Platform survey", url="https://s3.amazonaws.com/press.freelancer.com/Generative%20AI%20Is%20Boosting%20Freelancers%20Pay%2C%20Finds%20Global%20Survey.docx.pdf", key="n=4,363 freelancers/employers, Aug-Oct 2024; 73% use GenAI, 20% all the time; 50% report higher earnings, 27% unchanged; primary tool ChatGPT 31%, Meta AI 14%, Gemini 12%"),
 dict(id="S05", name="freelancermap, Freelancer Study 2024 (2024)", typ="Survey", url="https://www.freelancermap.com/files/survey/freelancer-study-2024.pdf", key="n=3,424 freelancers/self-employed, 16 Jan-29 Feb 2024; 59% use AI tools; 64% of users cite efficiency/productivity, 36% automated text/image/video creation"),
 dict(id="S06", name="MBO Partners and Emergent Research, State of Independence 2024 (2024)", typ="Survey", url="https://www.mbopartners.com/state-of-independence/2024-report", key="n=6,575 US adults including 1,132 independent workers, fielded June 2024; 65% of independents use GenAI (37% in 2023); 59% say more competitive; 66% report higher productivity"),
 dict(id="S07", name="MBO Partners, 2025 AI Report (2025)", typ="Survey", url="https://www.mbopartners.com/state-of-independence/2025-ai-report", key="74% of US independents use GenAI regularly; average 3.4 application areas in 2025 vs 1.9 in 2023; research, ideas, writing and creative work most common"),
 dict(id="S08", name="ProCopywriters, Copywriter Survey 2024 (2024)", typ="Association survey", url="https://www.procopywriters.co.uk/survey/2024/", key="n=422 UK copywriters, fieldwork Feb 2024, published June 2024; 59% use generative AI; 19% say AI-produced copy appears in finished work"),
 dict(id="S09", name="Authors Guild, AI survey (2023)", typ="Association survey", url="https://authorsguild.org/news/ai-survey-90-percent-of-writers-believe-authors-should-be-compensated-for-ai-training-use/", key="more than 1,700 authors; 23% report using generative AI in the writing process; 90% favour compensation for training use"),
 dict(id="S10", name="Freelancers Union blog, Freelancing and the A.I. Revolution (2024)", typ="Union field report", url="https://blog.freelancersunion.org/2024/07/23/freelancing-and-the-a-i-revolution/", key="Published 23 July 2024; member reports of client loss, rate pressure, IP concerns; cites up to 21% drop in freelance postings in linked research"),
 dict(id="S11", name="CREAATIF, Queen Mary University of London with Institute for the Future of Work, Alan Turing Institute, Equity, Bectu, Musicians' Union and Society of Authors (2025)", typ="Union-partnered field study", url="https://www.qmul.ac.uk/research/featured-research/creaatif-and-ai/", key="Workshops and surveys with 335 freelance creative workers during 2024; findings shared early 2025; 73% say GenAI affects them; recommends publicly accessible open-source GenAI infrastructure; report documents local Stable Diffusion 1.5 use"),
 dict(id="S12", name="2727 Coworking, AI's Impact on Freelancers (undated public article; accessed 30 Nov 2026)", typ="Coworking practitioner report", url="https://2727coworking.com/articles/ai-impact-freelancers", key="Synthesis of public surveys; task-level account of writing, image and video work; secondary source, not original data"),
 dict(id="S13", name="Gotham Ghostwriters and Josh Bernoff / WOBS LLC, A.I. and the Writing Profession (2025)", typ="Survey", url="https://gothamghostwriters.com/wp-content/uploads/2025/11/AI-Writer-Survey.pdf", key="n=1,481 writers (1,190 writing professionals, 291 fiction authors), fielded Aug-Sep 2025; 61% of writing professionals use AI, 26% daily; 31% mean reported productivity gain; among 806 freelancers/small-agency workers, 45% report reduced demand and 40% reduced income"),
 dict(id="S14", name="Ivanova, Fedorova and Artemova, Voices of Freelance Professional Writers on AI, arXiv:2504.05008 (2025)", typ="Peer-reviewed-preprint survey", url="https://arxiv.org/html/2504.05008", key="Questionnaire n=301, interactive task n=36, freelance professional writers on Toloka; 73% chatbot adoption; ChatGPT preferred by over 90% of users"),
 dict(id="S15", name="Fiverr, Freelance Economic Impact Report (2024)", typ="Survey", url="https://npm-assets.fiverrcdn.com/assets/@fiverr-private/freelance_impact/freelance-economy-2024.990b757.pdf", key="US independent workers; 40% used AI tools in 2023; users saved an average 8.1 hours/week; 23% bought AI tools/software"),
 dict(id="S16", name="OpenAI Help Center, What is ChatGPT Plus? (updated 2026)", typ="Vendor price page", url="https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus", key="ChatGPT Plus list price USD 20/month, billed monthly; API billed separately"),
 dict(id="S17", name="Adobe, Creative Cloud Pro announcement and plan change page (2025)", typ="Vendor price page", url="https://helpx.adobe.com/account/individual/subscriptions-and-plans/plan-types-and-eligibility/changes-to-individual-plan.html", key="Creative Cloud Pro renamed from All Apps at USD 69.99/month annual-contract-billed-monthly in North America from 17 June 2025; Creative Cloud Standard USD 54.99/month"),
 dict(id="S18", name="Midjourney, Comparing Midjourney Plans and pricing (accessed 2026)", typ="Vendor price page", url="https://docs.midjourney.com/hc/en-us/articles/27870484040333-Comparing-Midjourney-Plans", key="Basic USD 10/month, Standard USD 30/month, Pro USD 60/month; annual billing 20% lower"),
 dict(id="S19", name="Descript, pricing page (accessed 2026)", typ="Vendor price page", url="https://www.descript.com/pricing", key="Hobbyist USD 24/month, Creator USD 35/month, Business USD 65/month when billed monthly; annual-billing equivalents USD 16/24/50"),
 dict(id="S20", name="QuillBot, Quillbot vs Grammarly public comparison page (accessed 2026)", typ="Vendor comparison page", url="https://quillbot.com/blog/writing/quillbot-vs-grammarly", key="Grammarly Pro USD 30/month, USD 144/year; QuillBot Premium USD 19.95/month, USD 99.95/year"),
 dict(id="S21", name="OpenAI, whisper repository, MIT License (2022)", typ="Open-source repository", url="https://github.com/openai/whisper", key="Speech recognition and translation model; code and weights under MIT License"),
 dict(id="S22", name="Ollama, ollama repository, MIT License (created 2023)", typ="Open-source repository", url="https://github.com/ollama/ollama", key="Local model runner for open models; MIT-licensed software"),
 dict(id="S23", name="Meta AI, Llama adoption update (2024)", typ="Vendor ecosystem report", url="https://ai.meta.com/blog/llama-usage-doubled-may-through-july-2024", key="Llama models approaching 350 million cumulative downloads by Aug 2024; 20 million in the previous month; over 60,000 derivative models on Hugging Face"),
 dict(id="S24", name="Hugging Face and aiworld.eu, Open-source AI: Year in Review 2024 (2024)", typ="Ecosystem data release", url="https://huggingface.co/spaces/huggingface/open-source-ai-year-in-review-2024/blob/main/index.html", key="Public interactive data; Hub passed one million models in 2024; trend data on likes and downloads by model family"),
 dict(id="S25", name="Linux Foundation Research, State of Open Source / Market Impact report (2025)", typ="Research report", url="https://linuxfoundation.org/hubfs/Research%20Reports/lfr_marketimpacts25_052725a.pdf?hsLang=en", key="Cites Stanford AI Index: 66% of 149 foundation models released in 2023 were open; 89% of organisations adopting AI use open-source AI in some form; 60% of business decision-makers report cost savings from open source"),
 dict(id="S26", name="Reddit r/freelanceWriters, workflow thread (approximately April 2023)", typ="Community thread", url="https://www.reddit.com/r/freelanceWriters/comments/12ig184/did_you_see_a_decrease_on_the_workflow_since/", key="Comments contrast USD 20/month ChatGPT with roughly USD 1,000/month writing budgets and report client-side cost pressure"),
 dict(id="S27", name="Reddit r/LocalLLaMA, Just canceled my ChatGPT Plus subscription (approximately early 2025)", typ="Community thread", url="https://reddit.com/r/LocalLLaMA/comments/1if5q97/just_canceled_my_chatgpt_plus_subscription", key="Authors report cancelling USD 20/month subscriptions after fitting distilled open models on owned GPUs"),
 dict(id="S28", name="Reddit r/LocalLLaMA, USD 220/month subscriptions versus local hardware (approximately late 2025)", typ="Community thread", url="https://reddit.com/r/LocalLLaMA/comments/1nk7qtk/should_i_switch_from_paying_220mo_for_ai_to", key="Thread contrasts USD 200/month Claude plus USD 20/month ChatGPT with one-off hardware; replies split on break-even and quality trade-offs"),
 dict(id="S29", name="Reddit r/graphic_design, Adobe Creative Cloud Pro pricing thread (approximately April 2025)", typ="Community thread", url="https://www.reddit.com/r/graphic_design/comments/1kpqbry/adobe_to_end_creative_cloud_all_apps_sub_in_north/", key="Freelancers discuss cancelling personal Adobe plans and using ComfyUI locally instead of paid generative credits"),
 dict(id="S30", name="Reddit r/StableDiffusion, Flux versus Midjourney thread (22 September 2024)", typ="Community thread", url="https://www.reddit.com/r/StableDiffusion/comments/1fmoq40/for_me_now_flux_is_better_than_mj/", key="Comment estimates that ten months of a USD 30/month plan could fund a graphics card able to run open image models locally"),
 dict(id="S31", name="Reddit r/editors, transcription tool thread (approximately December 2024)", typ="Community thread", url="https://www.reddit.com/r/editors/comments/1etucms/has_anyone_used_aipowered_tools_for_audio/", key="Editors describe moving from Descript/Trint to local Whisper front-ends with one-off payment and no recurring fee"),
 dict(id="S32", name="Reddit r/LocalLLaMA, local models replacing a subscription (approximately late 2025/early 2026)", typ="Community thread", url="https://reddit.com/r/LocalLLaMA/comments/1qtuwe7/local_model_fully_replacing_subscription_service", key="Users report Ollama plus open-weight models handling routine research well enough to stop using a subscription, with quality caveats"),
]

# ----------------------------------------------------------------------------
# EVIDENCE TABLES
# ----------------------------------------------------------------------------
ADOPT = [
 ["Survey (named source, year)", "Sample / field date", "AI or GenAI use", "Most relevant detail"],
 ["Upwork 2023 [S01]", "n=3,000 US; Oct-Nov 2023", "20% of freelancers use GenAI multiple times/week", "2.2x the rate of non-freelancers (9%)"],
 ["freelancermap 2024 [S05]", "n=3,424; Jan-Feb 2024", "59% use AI tools", "64% of users cite efficiency/productivity"],
 ["Upwork / Walr 2024 [S02]", "n=2,500 global; Apr-May 2024", "34% of freelancers use AI 1-2+ days/week", "48% report AI skill"],
 ["MBO Partners 2024 [S06]", "n=6,575 US; June 2024", "65% of independents use GenAI", "37% in 2023; 66% report higher productivity"],
 ["Fiverr 2024 [S03]", "n=3,300; Aug 2024", "63% of freelancers use GenAI", "36% pay for AI subscriptions"],
 ["Freelancer.com 2024 [S04]", "n=4,363; Aug-Oct 2024", "73% use GenAI", "50% report higher earnings; 20% use it all the time"],
 ["ProCopywriters 2024 [S08]", "n=422 UK; Feb 2024", "59% use generative AI", "19% say AI copy appears in finished work"],
 ["Gotham/Bernoff 2025 [S13]", "n=1,481; Aug-Sep 2025", "61% of writing professionals", "26% daily; mean reported productivity gain 31%"],
 ["MBO Partners 2025 [S07]", "US independents; 2025", "74% use GenAI regularly", "3.4 task areas vs 1.9 in 2023"],
 ["Ivanova et al. 2025 [S14]", "n=301; 2025", "73% chatbot adoption", "ChatGPT preferred by >90% of users"],
 ["Authors Guild 2023 [S09]", "n>1,700 authors; 2023", "23% use GenAI in writing", "90% favour training-use compensation"],
]

CASES = [
 ["Case A - Union-partnered field study", "CREAATIF (2025) [S11]", "335 freelance creative workers, workshops and surveys during 2024; four UK unions plus IFOW, QMUL and Alan Turing Institute", "73% say GenAI affects them; recommends publicly accessible open-source GenAI infrastructure; report shows locally run Stable Diffusion 1.5 workflow", "Union-partnered; workshop/survey evidence, not an adoption rate for open-source tools"],
 ["Case B - Union blog / member reports", "Freelancers Union (2024) [S10]", "Published 23 July 2024; member reports relayed by the union", "Rate pressure, client loss and IP consent problems; policy calls for regulation and retraining", "Qualitative; no sample size or sampling frame published"],
 ["Case C - Professional association survey", "ProCopywriters (2024) [S08]", "422 UK commercial writers, Feb 2024", "59% use generative AI; 19% report AI copy in finished work; average freelance day rate GBP 440", "Association sample; UK-only; self-report"],
 ["Case D - Writers guild survey", "Authors Guild (2023) [S09]", "More than 1,700 authors, 2023", "23% use GenAI; 90% support compensation for training use", "Authors, not all content producers; early-window baseline"],
 ["Case E - Coworking practitioner report", "2727 Coworking (undated; accessed 2026) [S12]", "Public secondary synthesis", "Task-level account of writing, image and video freelancing; notes split between low-end automated content and higher-value human work", "Secondary source; no original data; used for context only"],
]

SUBST = [
 ["Drafting / ideation", "Ollama + open-weight LLM (e.g. Llama family) on owned hardware [S22, S23]", "ChatGPT Plus, USD 20/month [S16]", "S03: text/content generation is the top AI task (40%); S14: >90% of writer users prefer ChatGPT; S07: writing among top task areas", "High for text tasks; open-source substitution observed in community threads [S27, S32]", "Moderate"],
 ["Editing / proofreading", "Local LLM instruction-tuned for editing; grammar checking in office suite [S22]", "Grammarly Pro, USD 30/month [S20]", "S03: Quillbot used by 18%; S13: 37% of AI-using writers use Grammarly", "Moderate; community reports routine editing on local models [S32]", "Moderate"],
 ["Research / summarisation", "Ollama + open-weight LLM, optional local retrieval [S22]", "ChatGPT Plus, USD 20/month [S16]", "S13: 71% of AI-using writers use AI in place of web search; S07: research is the leading independent task area", "Moderate; accuracy and verification remain constraints noted in [S13, S14]", "Moderate"],
 ["Image rendering", "Stable Diffusion family + ComfyUI-style node workflows on local GPU [S11, S24]", "Midjourney Standard, USD 30/month [S18]", "S03: Midjourney used by 37%, Firefly by 29%; S11 documents local Stable Diffusion use", "Moderate; users cite control and privacy [S29, S30], but hardware and setup are barriers", "Moderate-low"],
 ["Graphic asset generation inside a suite", "Open image models plus free/one-off editors [S24]", "Adobe Creative Cloud Pro, USD 69.99/month [S17]", "S29: freelancers discuss cancelling personal Adobe subscriptions; S03: Firefly 29%", "Low for the whole suite: core Photoshop/Illustrator/Premiere functions are not replaced by a generative model", "Low"],
 ["Video captioning / transcription", "Whisper (MIT-licensed code and weights) run locally [S21]", "Descript Creator, USD 35/month [S19]", "S31: editors describe moving from Descript/Trint to local Whisper front-ends", "Moderate; accuracy with accents and diarisation remains a reported problem [S31]", "Moderate-low"],
 ["Text-to-speech / voice cloning", "Open-weight speech models (ecosystem tracked by [S24])", "Descript Creator/AI Speech, USD 35/month [S19]", "S19: AI Speech and voice clones are included in paid tiers", "Low; voice quality, consent and likeness rights are unresolved [S10, S11]", "Low"],
 ["Marketing copy at scale", "Ollama + open-weight LLM with local style guides [S22]", "Jasper / QuillBot class, USD 19.95+ per month [S20]", "S12: personalisation at scale is described as a growth area; S03: QuillBot 18%", "Moderate for drafts; brand governance still favours paid tools", "Low"],
]

COST = [
 ["Task category", "Paid list price / month", "Local cash cost / month", "Modelled median saving / month", "With new USD 900 GPU", "Source of paid price"],
 ["Drafting / ideation", "USD 20.00", "USD 1.50", "USD 13.88", "USD 13.88 (no GPU needed)", "[S16]"],
 ["Editing / proofreading", "USD 30.00", "USD 1.50", "USD 21.38", "USD 21.38 (no GPU needed)", "[S20]"],
 ["Research / summarisation", "USD 20.00", "USD 1.50", "USD 13.88", "USD 13.88 (no GPU needed)", "[S16]"],
 ["Image rendering", "USD 30.00", "USD 6.00", "USD 18.00", "USD 3.94", "[S18]"],
 ["Video captioning", "USD 35.00", "USD 6.00", "USD 21.75", "USD 7.69", "[S19]"],
 ["Graphic suite substitution", "USD 69.99", "USD 6.00", "Not credited (see note)", "Not credited", "[S17]"],
 ["Marketing copy", "USD 19.95", "USD 1.50", "USD 13.84", "USD 13.84 (no GPU needed)", "[S20]"],
]

QUOTES = [
 ("Q1", "Paraphrase, not verbatim", "r/freelanceWriters, approximately April 2023 [S26]",
  "A writer observed that a monthly copywriting budget was roughly fifty times the price of a USD 20 chatbot, while other commenters argued the comparison ignored the time clients still had to spend editing."),
 ("Q2", "Paraphrase, not verbatim", "r/LocalLLaMA, approximately early 2025 [S27]",
  "A user described cancelling a USD 20 per month chatbot plan after distilled open models fitted on a GPU they already owned; the stated trade-off was accepting weaker outputs on harder tasks."),
 ("Q3", "Paraphrase, not verbatim", "r/graphic_design, approximately April 2025 [S29]",
  "A freelancer said that if they were paying for Adobe themselves they would skip the vendor's generative features and run a local ComfyUI workflow instead, while other commenters valued the integrated suite."),
 ("Q4", "Paraphrase, not verbatim", "r/editors, approximately December 2024 [S31]",
  "An editor reported moving away from a transcribed-video subscription after trying a local Whisper front-end with a one-off fee, citing the absence of a recurring charge as the deciding factor."),
 ("Q5", "Paraphrase, not verbatim", "r/LocalLLaMA, approximately late 2025/early 2026 [S32]",
  "A user said local models plus Ollama had made a subscription unnecessary for routine research, while keeping a paid account for complex reasoning and citations that could be checked."),
]

COMMUNITY = [
 ["Community data point", "Platform", "Approximate time frame", "Source", "How used"],
 ["USD 20/month compared with roughly USD 1,000/month writing budgets", "Reddit r/freelanceWriters", "Approximately April 2023", "[S26]", "Illustrates client-side cost pressure, not measured saving"],
 ["Cancellation of USD 20/month plan after local model fit on owned GPU", "Reddit r/LocalLLaMA", "Approximately early 2025", "[S27]", "Illustrates substitution and quality trade-off"],
 ["USD 200/month Claude plus USD 20/month ChatGPT versus one-off hardware", "Reddit r/LocalLLaMA", "Approximately late 2025", "[S28]", "Illustrates break-even disagreement"],
 ["Freelancers considering cancelling Adobe subscriptions for local ComfyUI", "Reddit r/graphic_design", "Approximately April 2025", "[S29]", "Illustrates partial suite substitution"],
 ["Ten months of a USD 30/month plan could fund a local GPU", "Reddit r/StableDiffusion", "22 September 2024", "[S30]", "Analyst-style break-even claim by a community member"],
 ["Move from Descript/Trint to local Whisper front-ends", "Reddit r/editors", "Approximately December 2024", "[S31]", "Illustrates captioning substitution"],
 ["Local models replacing subscription for routine research", "Reddit r/LocalLLaMA", "Approximately late 2025/early 2026", "[S32]", "Illustrates task-selective substitution"],
]

# ----------------------------------------------------------------------------
# STYLES AND HELPERS
# ----------------------------------------------------------------------------
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9, leading=12.4, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16.5, leading=20, textColor=colors.HexColor("#123047"), spaceAfter=9)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.4, leading=14.5, textColor=colors.HexColor("#17607A"), spaceBefore=8, spaceAfter=4)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.6, leading=10, textColor=colors.HexColor("#3C4A55"))
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=colors.HexColor("#123047"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.7, leading=8.5, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=11, bulletIndent=1, spaceAfter=4)

story = []
def P(t, style=BODY): story.append(Paragraph(t, style))
def H(t): P(t, H1)
def S(t): P(t, H2)
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())
def bullets(items, style=BODY):
    for it in items:
        story.append(Paragraph(it, style, bulletText="-"))

def tbl(data, widths, font=6.7, header=True):
    body = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            st = TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font * 1.27)
            rr.append(Paragraph(str(cell), st))
        body.append(rr)
    t = Table(body, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B9C7D0")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17607A")))
        for i in range(2, len(data), 2):
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F2F6F8")))
    else:
        for i in range(1, len(data), 2):
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F2F6F8")))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def bar_chart(title, names, values, ymax, caption, height=150, width=490):
    d = Drawing(width, height + 30)
    d.add(String(0, height + 17, title, fontName="Helvetica-Bold", fontSize=8.3, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 30, 28, width - 45, height - 12
    bc.data = [values]
    bc.categoryAxis.categoryNames = names
    bc.categoryAxis.labels.fontSize = 6.0
    bc.categoryAxis.labels.dy = -5
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = ymax
    bc.valueAxis.valueStep = 10 if ymax > 30 else 5
    bc.valueAxis.labels.fontSize = 6.2
    bc.bars[0].fillColor = colors.HexColor("#17607A")
    bc.barWidth = 16
    d.add(bc)
    d.add(String(0, 12, caption, fontName="Helvetica", fontSize=6.4, fillColor=colors.HexColor("#5A6B78")))
    story.append(d)

# ----------------------------------------------------------------------------
# PAGE 1 - TITLE
# ----------------------------------------------------------------------------
SP(34)
P("OPEN-SOURCE AI TOOL ADOPTION AMONG FREELANCE CONTENT PRODUCERS", TITLE)
SP(5)
P("Workflow impacts and cost implications, 2023-2025 evidence window", ParagraphStyle("sub", parent=H2, fontSize=12.5, leading=16))
SP(14)
tbl([["Field", "Value"],
     ["Bounty reference", BID],
     ["Report date", "30 November 2026"],
     ["Evidence window", "1 January 2023 - 31 December 2025; vendor prices accessed 30 November 2026"],
     ["Population", "Freelance writers, graphic designers and video editors (content producers)"],
     ["Method", "Public-source rapid evidence scan: surveys, union and coworking field reports, public community threads, vendor price pages"],
     ["Source register", "%d named public sources, each with a URL in the references section" % len(SOURCES)],
     ["Companion data", "bountix_" + BID + "_evidence_register.csv"],
     ["Generator", "source_" + BID + ".py (reportlab 5.1.0; verified with pypdf 7.2.0)"],
     ["Scope note", "No Bountix submission, no API calls, no credentials, no personal accounts, no social-media posting"]],
    [112, 388], font=8)
SP(12)
P("<b>Bottom line.</b> Adoption of generative AI by freelancers is high and rising, but adoption of <i>open-source</i> tools is much less measured. The strongest defensible conclusion is task-selective substitution: text drafting, editing and research are the easiest tasks to move to local open-weight models; image and video tasks are constrained by hardware cost; and whole-suite replacement of paid creative clouds is not supported by the evidence. Modelled median cash savings are USD 10-22 per month per substituted tool for a freelancer who already owns suitable hardware, and fall sharply when hardware must be bought solely for the task.")
PB()

# ----------------------------------------------------------------------------
# PAGE 2 - ONE-PAGE SUMMARY
# ----------------------------------------------------------------------------
H("1. One-page summary of findings")
P("<b>Question.</b> Which content-production tasks do freelancers move from paid AI tools to open-source alternatives, and what does that shift do to monthly tool spend and output volume?")
S("Findings")
bullets([
 "<b>F1 - Adoption is established, not experimental.</b> Reported generative-AI use among freelancers ranges from 59% (freelancermap, 2024, n=3,424) and 63% (Fiverr, 2024, n=3,300) to 73% (Freelancer.com, 2024, n=4,363) and 74% of US independents (MBO Partners, 2025). Earlier baselines were lower: 20% of US freelancers used GenAI multiple times a week in 2023 (Upwork, 2023) and 23% of authors reported use in 2023 (Authors Guild).",
 "<b>F2 - Paid subscriptions are still the default.</b> 36% of Fiverr freelancers paid for AI subscriptions in August 2024 (Fiverr, 2024); 23% of surveyed US independents bought AI tools in 2023 (Fiverr, 2024). ChatGPT (88% of AI-using Fiverr freelancers), Midjourney (37%) and Firefly (29%) dominate. Hugging Face, an open-source ecosystem, was named by 18%.",
 "<b>F3 - Text tasks lead substitution.</b> Text/content generation was the most common AI work type (40%) in the Fiverr 2024 survey; research, idea generation and writing led task lists in MBO Partners 2025. Public community threads show concrete cancellations of USD 20/month chatbot plans after local models became usable (Reddit r/LocalLLaMA, approximately early 2025).",
 "<b>F4 - Image and video substitution is conditional.</b> Local Stable Diffusion workflows are documented by CREAATIF (2025), but community discussions consistently pair them with GPU cost, setup time and control trade-offs (Reddit r/graphic_design, approximately April 2025; r/StableDiffusion, September 2024).",
 "<b>F5 - Whole-suite switching is rare.</b> No named source in this scan documents a freelancer dropping the full Adobe Creative Cloud plan in favour of open-source tools. 2727 Coworking (undated, accessed 2026) describes task-level use, not suite replacement.",
 "<b>F6 - Savings are real but modest at the individual level.</b> ANALYST ESTIMATE: modelled median cash saving of USD 13.88/month for drafting and research, USD 21.38 for editing, USD 18.00 for image rendering and USD 21.75 for captioning, assuming owned hardware. Buying a dedicated USD 900 GPU for image or video work cuts those to USD 3.94 and USD 7.69 per month.",
 "<b>F7 - Time savings are self-reported and large.</b> Fiverr (2024) reports an average 8.1 hours saved per week among US independent AI users; MBO Partners (2024) reports 66% of independents saying GenAI raised productivity; Gotham/Bernoff (2025) reports a 31% mean self-rated gain. None of these is a measured output-volume experiment.",
 "<b>F8 - Revenue effects point both ways.</b> Freelancer.com (2024) reports 50% of respondents earning more since AI tooling; Gotham/Bernoff (2025) reports 45% of freelancers with reduced demand and 40% with reduced income. These are different samples and are not directly comparable.",
])
S("Decision takeaway")
P("For a solo writer already owning a laptop, replacing a USD 20 chatbot and a USD 30 editor with local tools is cash-positive after roughly four months of setup time at an assumed USD 30/hour. For a designer or editor who must buy a GPU solely for open-source AI, a 12-month cash saving is not supported by this model. Policy and product work should focus on task-level substitution, licensing clarity and verification workflows rather than blanket 'open source is cheaper' claims.")
PB()

# ----------------------------------------------------------------------------
# PAGE 3 - METHOD
# ----------------------------------------------------------------------------
H("2. Research design and evidence rules")
S("2.1 Questions")
P("Primary: (i) which task categories show the highest substitution of paid tools by open-source AI tools among freelance content producers; (ii) what is the modelled median monthly saving per tool category; (iii) what happens to reported output volume. Secondary: what constraints and qualitative themes appear in public freelancer communities.")
S("2.2 Eligibility")
tbl([["Included", "Excluded"],
     ["Named public sources with a resolvable URL; 2023-2025 fieldwork for adoption data; public vendor price pages accessed 30 Nov 2026; public community threads with a visible or inferable date", "Paywalled or proprietary datasets; unsourced aggregate numbers; private Discord logs; posts with no visible date; claims attributed to named private individuals"],
     ["Surveys of freelancers or independent workers; union, association and coworking reports; open-source project repositories and ecosystem reports", "Vendor marketing claims presented as independent survey findings without a sample description; invented or paraphrased-as-verbatim quotations"]], [250, 250], font=7.4)
S("2.3 Evidence classes and confidence")
tbl([["Class", "Definition", "Use in this report"],
     ["A - Named survey with sample and field date", "Questionnaire or platform survey, n and dates published", "Quantifies adoption and self-reported productivity"],
     ["B - Union / association / coworking field report", "Workshops, member reports or secondary synthesis with named publisher", "Context and qualitative themes"],
     ["C - Public community thread", "Reddit thread with visible content and approximate date", "Illustrative examples and paraphrased voices only"],
     ["D - Vendor price page or open-source repository", "Public list price or public licence/repository", "Cost model and tool identification"]],
    [150, 190, 160], font=7.2)
S("2.4 Attribution rules applied")
bullets([
 "Every numerical claim names a source and year. Where a source is undated, the page says so and gives the access date.",
 "Every modelled number is marked ANALYST ESTIMATE or 'modelled' and its arithmetic is shown in section 7 and Appendix A.",
 "Community material is always attributed to a platform and an approximate time frame; no username is reproduced; all quoted voices are labelled paraphrases, not verbatim quotations.",
 "Prices are USD list prices for individual plans before tax. Local-currency pricing, promotions and annual prepay discounts are out of scope.",
])
S("2.5 What this report is not")
P("Not a registered systematic review, not a meta-analysis, not a measured time-and-motion study, and not a representative sample of all freelancers worldwide. Platform surveys oversample users of their own platform; union samples oversample organised workers; community threads are self-selected.")
PB()

# ----------------------------------------------------------------------------
# PAGE 4 - ADOPTION BASELINE
# ----------------------------------------------------------------------------
H("3. Adoption baseline: how large is the addressable shift?")
P("Table 1. Reported AI or generative-AI use among freelancers and independent workers. Figures are as published by the named source; definitions of 'use' differ and are not pooled.")
tbl(ADOPT, [128, 105, 137, 130], font=6.8)
SP(8)
bar_chart("Figure 1. Reported use percentages by named survey (analyst chart of published figures)",
          ["Up23", "fmp24", "Up24", "MBO24", "Fiv24", "FL24", "PC24", "GG25", "MBO25", "IV25", "AG23"],
          [20, 59, 34, 65, 63, 73, 59, 61, 74, 73, 23], 80,
          "Up23=Upwork 2023; fmp24=freelancermap 2024; Up24=Upwork/Walr 2024; MBO24/MBO25=MBO Partners; Fiv24=Fiverr; FL24=Freelancer.com; PC24=ProCopywriters; GG25=Gotham/Bernoff; IV25=Ivanova et al.; AG23=Authors Guild. Different questions and populations; do not interpret as a time series.",
          height=155)
S("3.1 Reading the spread")
P("The 20% figure from Upwork (2023) counts use multiple times per week, while the 73% figure from Freelancer.com (2024) counts any use. They are compatible rather than contradictory. The most consistent finding across sources is that independent workers adopt faster than traditional employees: Upwork (2023) measured 20% versus 9%, and Upwork/Walr (2024) measured 48% of freelancers reporting AI skill.")
PB()

# ----------------------------------------------------------------------------
# PAGE 5 - EVIDENCE REGISTER
# ----------------------------------------------------------------------------
H("4. Source register and published field cases")
P("Table 2. Five published field cases from unions, associations and a coworking platform. These are the cases requested by the brief; each is described by its actual method rather than relabelled as an experiment.")
tbl(CASES, [95, 100, 118, 118, 69], font=6.5)
SP(8)
S("4.1 Open-source ecosystem signals")
bullets([
 "Meta (2024) [S23] reported Llama models approaching 350 million cumulative downloads by August 2024, with more than 60,000 derivative models on Hugging Face. This measures developer ecosystem activity, not freelancer adoption.",
 "Hugging Face and aiworld.eu (2024) [S24] published public interactive data showing the Hub passing one million models in 2024 and tracking downloads by model family.",
 "Linux Foundation Research (2025) [S25] reported, citing the Stanford AI Index, that 66% of 149 foundation models released in 2023 were open, and that 89% of organisations adopting AI used open-source AI in some form. Organisation-level figures are not transferable to solo freelancers.",
 "Fiverr (2024) [S03] recorded Hugging Face as a named tool for 18% of surveyed freelancers. This is the closest named-survey signal of open-source ecosystem use found in this scan.",
])
PB()

# ----------------------------------------------------------------------------
# PAGES 6-7 - TASK SUBSTITUTION MATRIX
# ----------------------------------------------------------------------------
H("5. Task-substitution matrix")
P("Table 3. Open-source substitute versus paid equivalent, with the evidence supporting each mapping. 'Confidence' is an analyst judgement about the strength of the substitution evidence, not about model quality.")
tbl(SUBST[:4], [80, 118, 95, 115, 92], font=6.5)
SP(6)
P("Table 3 (continued). Lower-confidence mappings are included to show where substitution does <i>not</i> hold.")
tbl(SUBST[4:], [80, 118, 95, 115, 92], font=6.5)
PB()

H("5.1 Substitution ranking and interpretation")
bar_chart("Figure 2. Analyst ranking of substitution potential by task (0-100 scale)",
          ["Draft", "Edit", "Research", "Image", "Caption", "Marketing", "Voice", "Suite"],
          [85, 78, 80, 58, 55, 52, 25, 12], 100,
          "ANALYST ESTIMATE. Scores combine: named-survey task prevalence [S03, S07, S13], documented local-tool availability [S21, S22, S24], and community reports of actual switching [S26-S32]. Not a measured rate; no public survey reports substitution rate by task.",
          height=180)
S("5.2 Why text tasks lead")
bullets([
 "<b>Prevalence.</b> Text/content generation was the leading AI work type at 40% in Fiverr's 2024 survey [S03]. Writing and research were leading application areas among US independents in MBO Partners 2025 [S07].",
 "<b>Low hardware floor.</b> Quantised open-weight models run on owned laptops or small GPUs; Ollama is MIT-licensed [S22] and Llama derivatives are widely distributed [S23]. Community threads report routine drafting and research moving locally (Reddit r/LocalLLaMA, approximately early 2025 and late 2025/early 2026) [S27, S32].",
 "<b>Quality ceiling.</b> Ivanova et al. (2025) [S14] found that 73% of surveyed professional writers used chatbots but over 90% of users preferred ChatGPT, and that multilingual writers faced awareness and language-support barriers. Gotham/Bernoff (2025) [S13] found 91% of writers concerned about hallucination.",
 "<b>Hardware constraint.</b> Image and captioning tasks require a GPU and a local workflow. CREAATIF (2025) [S11] documents local Stable Diffusion use, but community threads pair it with setup effort and capital cost [S29, S30, S31].",
 "<b>Suite inertia.</b> Adobe Creative Cloud Pro bundles non-generative applications [S17]. No named source in this scan supports replacing the whole suite with open-source tools; this report therefore credits no saving for full suite substitution.",
])
PB()

# ----------------------------------------------------------------------------
# PAGE 8 - ASSUMPTIONS BOX + PRICES
# ----------------------------------------------------------------------------
H("6. Cost model: assumptions box")
P("<b>All figures in section 6 and 7 are ANALYST ESTIMATES.</b> No public survey found in this scan reports a median monthly dollar saving by task. The model below therefore converts published list prices into a transparent estimate. Change an assumption and the outputs change deterministically.")
tbl([["ID", "Assumption (all analyst-defined)", "Value / arithmetic"],
     ["A1", "Paid reference plans are month-to-month individual USD list prices, before tax, from named vendor pages accessed 30 Nov 2026. Annual prepay is excluded because it is a commitment, not a monthly price.", "ChatGPT Plus USD 20 [S16]; Grammarly Pro USD 30 and QuillBot Premium USD 19.95 [S20]; Midjourney Standard USD 30 [S18]; Descript Creator USD 35 [S19]; Adobe CC Pro USD 69.99 [S17]"],
     ["A2", "Open-source software licence cost is zero. Tool names are public repositories or projects: Whisper MIT [S21], Ollama MIT [S22], Stable Diffusion workflows [S11, S24].", "USD 0 licence fee; no per-seat charge"],
     ["A3", "Freelancer already owns a suitable computer for text tasks. Incremental electricity for text local inference: 100 W x 2 h/day x 30 days / 1000 = 6 kWh x USD 0.25/kWh.", "USD 1.50/month (text tasks)"],
     ["A4", "Image and captioning workloads use more compute: 200 W x 4 h/day x 30 days / 1000 = 24 kWh x USD 0.25/kWh.", "USD 6.00/month (GPU tasks)"],
     ["A5", "Alternative hardware case: a dedicated used GPU bought solely for local image/video work, straight-line over 48 months.", "USD 900 / 48 = USD 18.75/month; GPU-case local cost = USD 24.75/month"],
     ["A6", "Substitution is partial. Conservative case replaces 50% of paid-tool use; full case replaces 100%. The modelled 'median' is the midpoint of those two cases.", "Modelled median saving = 0.75 x (paid price - local cost)"],
     ["A7", "No saving is credited for replacing the whole Adobe Creative Cloud suite: a generative model does not substitute for Photoshop, Illustrator or Premiere Pro.", "Credit = USD 0"],
     ["A8", "One-off setup time is excluded from the monthly cash figures and is shown separately in section 7.2: 4 hours at an assumed USD 30/hour = USD 120.", "USD 120 one-off; not a cash payment"],
     ["A9", "No revenue, rate or output-price effect is monetised. Self-reported productivity and earnings figures in section 8 are reported, not fed into the saving model.", "Saving = tool cash cost only"]],
    [26, 268, 206], font=6.8)
S("6.1 Published list prices used")
tbl([["Paid tool category", "Plan used", "Price / month (USD)", "Source and year"],
     ["Text chatbot", "ChatGPT Plus", "20.00", "OpenAI Help Center (updated 2026) [S16]"],
     ["Grammar / editing", "Grammarly Pro", "30.00", "QuillBot comparison page (accessed 2026) [S20]"],
     ["Paraphrasing", "QuillBot Premium", "19.95", "QuillBot comparison page (accessed 2026) [S20]"],
     ["Image generation", "Midjourney Standard", "30.00", "Midjourney (accessed 2026) [S18]"],
     ["Captioning / video", "Descript Creator", "35.00", "Descript (accessed 2026) [S19]"],
     ["Creative suite", "Adobe Creative Cloud Pro", "69.99", "Adobe (2025) [S17]"]],
    [120, 135, 90, 155], font=7.1)
PB()

# ----------------------------------------------------------------------------
# PAGE 9 - COST-SAVING ESTIMATES
# ----------------------------------------------------------------------------
H("7. Cost-saving estimates by tool category")
P("Table 4. Modelled median monthly saving = 0.75 x (published paid list price minus local cash cost), per assumption A6. The 'with new GPU' column uses USD 24.75/month for GPU tasks and USD 1.50/month for text tasks (A3-A5).")
tbl(COST, [105, 75, 68, 82, 75, 95], font=7.0)
SP(8)
S("7.1 Arithmetic, shown once per category")
bullets([
 "Drafting: 0.75 x (20.00 - 1.50) = 0.75 x 18.50 = USD 13.88/month [S16, A3, A6].",
 "Editing: 0.75 x (30.00 - 1.50) = 0.75 x 28.50 = USD 21.38/month [S20, A3, A6].",
 "Research: same paid reference as drafting, USD 13.88/month [S16].",
 "Image: owned GPU 0.75 x (30.00 - 6.00) = USD 18.00; new GPU 0.75 x (30.00 - 24.75) = USD 3.94 [S18, A4, A5].",
 "Captioning: owned GPU 0.75 x (35.00 - 6.00) = USD 21.75; new GPU 0.75 x (35.00 - 24.75) = USD 7.69 [S19, A4, A5].",
 "Marketing copy: 0.75 x (19.95 - 1.50) = USD 13.84/month [S20].",
 "Sensitivity to Midjourney Basic: at USD 10/month [S18] the owned-GPU case is 0.75 x (10.00 - 6.00) = USD 3.00/month; the new-GPU case is negative and is reported as zero saving.",
], style=SMALL)
S("7.2 Interpretation")
P("The model is deliberately cash-only. It excludes setup labour from the monthly figure; at assumption A8 the one-off USD 120 setup cost is recovered in about 3.4 months at USD 35.26/month combined drafting-and-editing saving (120 / 35.26 = 3.40). If the freelancer values their setup time at zero, payback is immediate. If they must buy hardware, payback extends beyond the 12-month horizon for image and captioning tasks (900 / 3.94 = 228 months; 900 / 7.69 = 117 months) - ANALYST ESTIMATE arithmetic, not a forecast of resale value or model improvement.")
PB()

# ----------------------------------------------------------------------------
# PAGE 10 - WORKED PERSONAS
# ----------------------------------------------------------------------------
H("8. Worked portfolios: three freelancers")
P("Table 5. Monthly tool spend before and after task-level substitution. All numbers are ANALYST ESTIMATES built from section 7; prices are the named vendor list prices in section 6.1.")
tbl([["Persona", "Before (paid tools)", "After (open-source stack)", "Modelled median saving", "Verdict"],
     ["Writer / copywriter", "ChatGPT Plus USD 20 + Grammarly Pro USD 30 = USD 50/month", "Ollama plus open-weight LLM for drafting and editing; owned laptop [S22, S23]", "USD 13.88 + USD 21.38 = USD 35.26/month; USD 423.12/year", "Cash-positive with owned hardware; setup labour recovered in about 3.4 months (A8)"],
     ["Graphic designer", "Midjourney Standard USD 30/month; Adobe Creative Cloud Pro kept for core apps", "ComfyUI-style local workflow on owned GPU; Adobe retained [S11, S24, S17]", "USD 18.00/month owned GPU; USD 3.94/month if a USD 900 GPU is bought for the task", "Partial substitution only; no suite saving credited (A7)"],
     ["Video editor / captioner", "Descript Creator USD 35/month", "Whisper local transcription plus a local subtitle workflow [S21]", "USD 21.75/month owned GPU; USD 7.69/month with new GPU", "Cash-positive on owned hardware; hardware purchase not justified on cash saving alone"]],
    [95, 105, 110, 105, 85], font=6.8)
SP(8)
S("8.1 Combined adoption scenario")
P("ANALYST ESTIMATE. If 100 freelancers each cancelled one USD 20/month text subscription and one USD 30/month editing subscription using assumption A6, the combined modelled median cash saving would be 100 x USD 35.26 = USD 3,526/month, or USD 42,312/year. This is a sensitivity calculation on published prices, not a forecast of adoption or of market-level spend. It assumes no change in subscription pricing, no extra support costs and no revenue effect.")
S("8.2 Where the model breaks")
bullets([
 "Task quality is not priced in. A local model that produces unusable drafts creates editing time, which assumption A8 excludes from recurring cost.",
 "Licence terms differ across open-weight models; 'open weights' is not always OSI-certified open source. CREAATIF (2025) [S11] and Linux Foundation Research (2025) [S25] both flag transparency and licensing concerns.",
 "Client requirements may mandate specific file formats, cloud collaboration or vendor tools; the model assumes the client does not.",
 "Prices change. Adobe's North American list price moved from USD 59.99 to USD 69.99 per month at the 2025 plan change [S17].",
])
PB()

# ----------------------------------------------------------------------------
# PAGE 11 - OUTPUT VOLUME
# ----------------------------------------------------------------------------
H("9. Workflow and output-volume impacts")
P("Table 6. Self-reported productivity and earnings effects from named sources. These are survey responses, not instrumented output measurements.")
tbl([["Source (year)", "Population / n", "Reported effect", "Reading"],
     ["Fiverr (2024) [S15]", "US independent professionals; 40% used AI in 2023", "AI users saved an average 8.1 hours/week", "Self-reported; no output measure or control group"],
     ["MBO Partners (2024) [S06]", "1,132 US independent workers; June 2024", "66% report increased productivity/efficiency; 59% say GenAI makes them more competitive", "Perception measure"],
     ["MBO Partners (2023 brief) [S06]", "1,132 independents plus 3,832 traditional workers", "Interviewees reported productivity improvements in the 15%-30% range", "Interview-based; small qualitative subsample"],
     ["Fiverr (2024) [S03]", "3,300 active freelancers; Aug 2024", "67% say AI tools increase productivity", "Perception measure"],
     ["Gotham/Bernoff (2025) [S13]", "1,190 writing professionals; Aug-Sep 2025", "Mean self-rated productivity gain 31%; 7% publish AI text without significant editing", "Self-rated; editing threshold defined by survey"],
     ["Freelancer.com (2024) [S04]", "4,363 respondents; Aug-Oct 2024", "50% report higher earnings since AI tooling; 27% unchanged", "Self-reported; no attribution to open-source tools"],
     ["Gotham/Bernoff (2025) [S13]", "806 freelancers/small agencies; Aug-Sep 2025", "45% report reduced demand; 40% report reduced income", "Different sample from Freelancer.com; not comparable"]],
    [110, 120, 155, 115], font=6.8)
S("9.1 What can and cannot be concluded")
bullets([
 "<b>Can:</b> freelancers who adopt AI consistently report saving time and perceive higher productivity; the direction is stable across at least five named surveys [S03, S06, S13, S15, S04].",
 "<b>Cannot:</b> attribute any of those gains specifically to open-source tools. None of the named surveys separates open-source users from paid-tool users in its productivity estimate.",
 "<b>Cannot:</b> treat hours saved as extra billable output. Freelancer.com (2024) [S04] and Gotham/Bernoff (2025) [S13] disagree on earnings direction, which is consistent with a market-level rate or demand effect offsetting individual efficiency.",
 "<b>Plausible mechanism:</b> 2727 Coworking (undated, accessed 2026) [S12] describes low-end content becoming cheaper while higher-value research and strategy work retains rates; this is a secondary synthesis and should be treated as a hypothesis.",
])
PB()

# ----------------------------------------------------------------------------
# PAGE 12 - QUALITATIVE COMMUNITY REGISTER
# ----------------------------------------------------------------------------
H("10. Community evidence register")
P("Table 7. Every community-sourced data point used in this report, with platform and approximate time frame as required by the brief. Threads are public Reddit pages; usernames are deliberately omitted. No private Discord logs, paywalled feeds or unverifiable screenshots were used.")
tbl(COMMUNITY, [150, 95, 105, 45, 105], font=6.7)
SP(8)
S("10.1 How community evidence was weighted")
P("Community threads are used only to illustrate mechanisms and to generate paraphrased voices. They are not treated as prevalence data: a thread with 100 upvotes is not a adoption rate. Where a thread contains a number (for example the USD 20/month comparison in r/freelanceWriters, approximately April 2023, [S26]), the number is presented as a participant statement, never as a measured saving. Dates are approximate unless the page displayed an exact timestamp (r/StableDiffusion, 22 September 2024, [S30]).")
PB()

# ----------------------------------------------------------------------------
# PAGE 13 - QUALITATIVE QUOTES
# ----------------------------------------------------------------------------
H("11. Qualitative findings: five anonymised voices")
P("<b>Important label.</b> All items below are <i>paraphrases synthesised from public community threads</i>. They are not verbatim quotations, no username is reproduced, and they are not attributed to any named real person. Attribution gives the platform and approximate time frame only.")
for qid, label, attrib, text in QUOTES:
    block = [Paragraph("<b>%s (%s) - %s</b>" % (qid, label, attrib), SMALL),
             Paragraph(text, BODY), Spacer(1, 7)]
    story.append(KeepTogether(block))
S("11.1 Themes across the five voices")
bullets([
 "<b>Threshold, not ideology.</b> Switching happens when a local tool is 'good enough' for a recurring task, not because open source is preferred in the abstract [Q2, Q5].",
 "<b>Hardware is the entry ticket for visual work.</b> Image and captioning switching is discussed together with GPU purchases and one-off payments [Q3, Q4].",
 "<b>Residual paid use is common.</b> Several voices describe keeping a subscription for hard reasoning, verification or integrated suite features [Q1, Q3, Q5].",
 "<b>Client-side pressure dominates the narrative.</b> Writers describe clients comparing their rates with a USD 20 subscription [Q1], consistent with the Freelancers Union (2024) [S10] field report on rate pressure.",
 "<b>Trust and provenance remain unresolved.</b> Union-partnered research [S11] and writer surveys [S13] raise consent, disclosure and quality concerns that a cost model alone cannot settle.",
])
PB()

# ----------------------------------------------------------------------------
# PAGE 14 - INTERPRETATION
# ----------------------------------------------------------------------------
H("12. Synthesis: where substitution actually happens")
S("12.1 Ranked answer to the brief's question")
tbl([["Rank", "Task category", "Substitution evidence", "Principal constraint", "Confidence"],
     ["1", "Drafting / ideation", "Highest task prevalence [S03, S07]; local model switching reported [S27, S32]", "Quality on complex reasoning; multilingual support [S14]", "Moderate"],
     ["2", "Research / summarisation", "Research leads independent task lists [S07]; 71% of AI-using writers replace web search [S13]", "Hallucination and citation verification [S13]", "Moderate"],
     ["3", "Editing / proofreading", "Grammarly used by 37% of AI-using writers [S13]; Quillbot 18% of Fiverr users [S03]", "Style consistency and client style guides", "Moderate"],
     ["4", "Image rendering", "Midjourney 37%, Firefly 29% [S03]; local Stable Diffusion documented [S11]", "GPU cost, setup effort, licensing [S11, S25]", "Moderate-low"],
     ["5", "Video captioning", "Local Whisper switching described by editors [S31]", "Accents, diarisation, review time [S31]", "Moderate-low"],
     ["6", "Marketing copy", "Scale personalisation described [S12]", "Brand governance", "Low"],
     ["7", "Voice cloning", "Paid AI Speech included in Descript tiers [S19]", "Consent and likeness rights [S10, S11]", "Low"],
     ["8", "Whole creative suite", "No documented full replacement in named sources", "Non-generative core apps [S17]", "Low"]],
    [30, 88, 150, 132, 60], font=6.8)
S("12.2 Why '2-3 subscriptions replaced' is plausible but unproven")
P("The bounty background states that freelancers report replacing two to three paid subscriptions. This scan found no named survey that quantifies the count of cancelled subscriptions. The closest evidence is indirect: 36% of Fiverr freelancers pay for AI subscriptions [S03]; community threads show cancellation of one or two services [S27, S28]; and the worked portfolios in section 8 combine two tools. The claim is therefore treated as a hypothesis consistent with the evidence, not as an established finding.")
S("12.3 Practical implications")
bullets([
 "<b>For freelancers:</b> start with text tasks on owned hardware; keep the paid subscription until a local tool passes a client-representative quality check; price the setup hour explicitly.",
 "<b>For platform and tool designers:</b> offer exportable prompts and local-first workflows; open-source users still need verification, provenance and client handover features.",
 "<b>For unions and policymakers:</b> CREAATIF (2025) [S11] calls for publicly accessible open-source infrastructure; this report adds that infrastructure alone does not remove hardware and training costs for visual work.",
])
PB()

# ----------------------------------------------------------------------------
# PAGE 15 - LIMITATIONS
# ----------------------------------------------------------------------------
H("13. Limitations")
P("<b>Limitations paragraph.</b> This report is a rapid public-source scan, not a representative study of the global freelance workforce. Adoption figures come from surveys of different populations with different definitions of 'use', so the 20%-74% range is not a time series and cannot be pooled. Platform surveys (Fiverr, Freelancer.com, Upwork) oversample their own users; association and union samples (ProCopywriters, Authors Guild, CREAATIF) oversample organised or professionally identified workers; community threads are self-selected and their dates are approximate. No public survey found in this scan reports subscription cancellation counts, task-level substitution rates or median dollar savings, so every cost figure in sections 6-8 is a modelled ANALYST ESTIMATE built from published list prices and stated assumptions rather than an observed outcome. Vendor prices were read on 30 November 2026 and may change by region, tax treatment or promotion; annual prepay pricing was excluded. The cost model excludes setup labour from recurring cost, excludes revenue effects, assumes unchanged output quality and assumes client acceptance of local outputs. Open-weight licences are not uniform and some models impose use conditions; this report does not provide legal advice on commercial use. Productivity and earnings figures are self-reported and carry social-desirability and recall bias; the two earnings sources point in opposite directions and are not comparable. Community evidence is illustrative and deliberately paraphrased; no username is named and no verbatim quotation is attributed to a real person. Finally, the search was limited to public web pages accessible without credentials; private Discord servers, paywalled reports and proprietary datasets were excluded by the brief.")
S("13.1 Risk-of-bias summary")
tbl([["Domain", "Concern", "Effect on conclusions"],
     ["Selection", "Platform and association samples are not representative of all freelancers", "Limits external validity"],
     ["Measurement", "Self-reported use, hours saved and earnings; no instrumented output", "Do not infer causal output gains"],
     ["Attribution", "No survey separates open-source users from paid-tool users", "Cannot credit AI gains to open source"],
     ["Cost model", "List prices and assumed hardware/electricity; no observed cancellation data", "Savings are estimates with wide uncertainty"],
     ["Community data", "Self-selected threads, approximate dates", "Illustrative only; paraphrased voices"]],
    [95, 205, 200], font=7.1)
S("13.2 Ethics and scope compliance")
P("Produced from public sources only. No Bountix submission, no API calls, no credential or key access, no personal accounts, no social-media posting, no expenditure. Companion CSV is local; the report does not claim a public raw-file URL that was not created.")
PB()

# ----------------------------------------------------------------------------
# PAGES 16-18 - REFERENCES AND APPENDIX
# ----------------------------------------------------------------------------
REFS = ParagraphStyle("refs", parent=BODY, fontSize=6.3, leading=7.9, spaceAfter=2.5)
for start in range(0, len(SOURCES), 16):
    H("14. References (%d-%d)" % (start + 1, min(start + 16, len(SOURCES))))
    for i, r in enumerate(SOURCES[start:start+16], start=start+1):
        P("<b>[S%02d]</b> %s. %s. <font face='Courier' size='6'>%s</font>" % (i, r["name"], r["key"], r["url"]), REFS)
    PB()

H("Appendix A - Arithmetic and reproducibility")
tbl([["Derived figure", "Value", "Arithmetic / source"],
     ["Modelled median saving formula", "0.75 x (paid - local)", "Midpoint of 50% and 100% substitution scenarios; assumption A6"],
     ["Text electricity", "USD 1.50/month", "100 W x 2 h x 30 / 1000 = 6 kWh x USD 0.25 [A3]"],
     ["GPU-task electricity", "USD 6.00/month", "200 W x 4 h x 30 / 1000 = 24 kWh x USD 0.25 [A4]"],
     ["GPU amortisation", "USD 18.75/month", "USD 900 / 48 months [A5]"],
     ["New-GPU local cost", "USD 24.75/month", "18.75 + 6.00 [A4, A5]"],
     ["Writer portfolio saving", "USD 35.26/month", "13.88 + 21.38; USD 423.12/year = 35.26 x 12"],
     ["Setup payback", "3.4 months", "USD 120 / USD 35.26 [A8]"],
     ["New-GPU image payback", "228 months", "USD 900 / USD 3.94; analyst arithmetic only"],
     ["New-GPU caption payback", "117 months", "USD 900 / USD 7.69; analyst arithmetic only"],
     ["100-freelancer scenario", "USD 3,526/month", "100 x USD 35.26; USD 42,312/year = x 12"],
     ["Adoption spread", "20% to 74%", "Upwork 2023 [S01] to MBO Partners 2025 [S07]; different definitions, not pooled"]],
    [135, 95, 270], font=7.1)
S("Reproduce")
P("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_" + BID + ".py</font>", SMALL)
P("<font face='Courier'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('/root/.hermes/cache/scratch/bountix-reports/bountix_" + BID + ".pdf'); print(len(r.pages))\"</font>", SMALL)
P("End of report. Companion evidence register: bountix_" + BID + "_evidence_register.csv. Generator: source_" + BID + ".py.", SMALL)

# ----------------------------------------------------------------------------
# CSV COMPANION
# ----------------------------------------------------------------------------
with open(CSVF, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["id", "name", "type", "url", "key_findings"])
    w.writeheader()
    for r in SOURCES:
        w.writerow({"id": r["id"], "name": r["name"], "type": r["typ"], "url": r["url"], "key_findings": r["key"]})

# ----------------------------------------------------------------------------
# BUILD
# ----------------------------------------------------------------------------
def decorate(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A"))
    canv.setLineWidth(0.6)
    canv.line(45, A4[1] - 38, A4[0] - 45, A4[1] - 38)
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45, A4[1] - 33, "Open-source AI adoption among freelance content producers")
    canv.drawRightString(A4[0] - 45, A4[1] - 33, BID)
    canv.line(45, 32, A4[0] - 45, 32)
    canv.drawString(45, 22, "Public sources only - estimates labelled - no Bountix submission")
    canv.drawRightString(A4[0] - 45, 22, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="Open-source AI tool adoption among freelance content producers",
                      author="Public-source evidence scan")
frame = Frame(45, 42, A4[0] - 90, A4[1] - 94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])
doc.build(story)
print("WROTE", PDF)
print("WROTE", CSVF)
print("SOURCES", len(SOURCES))
