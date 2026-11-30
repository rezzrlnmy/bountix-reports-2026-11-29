#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: accessibility gap in global OSS documentation.

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmwz8fjro02abqr2fneawhsn2.py
Outputs main PDF, one-page summary PDF, anonymised appendix PDF, and a machine-readable source register CSV.
Only public named sources. All derived numbers are labelled analyst estimates.
"""
import csv, os, html
from collections import Counter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, String, Line, Rect
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmwz8fjro02abqr2fneawhsn2"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
SUM = os.path.join(OUT, "bountix_%s_summary.pdf" % BID)
APP = os.path.join(OUT, "bountix_%s_appendix.pdf" % BID)
CSVF = os.path.join(OUT, "bountix_%s_sources.csv" % BID)
DATE = "30 November 2026"

def E(s):
    return html.escape(str(s), quote=False)

# ---------------------------------------------------------------- SOURCES
# Every entry was opened or returned by a public search on 30 Nov 2026.
S = [
 dict(id="R01", who="GitHub", year="2017", title="Open Source Survey (open data project; 5,500 random respondents from >3,800 repositories, plus >500 non-random)", kind="Survey report", ident="https://opensourcesurvey.org/2017/",
      key="93% observed incomplete/outdated documentation; 60% rarely or never contribute to documentation; nearly a quarter read and write English less than 'very well'; process documentation valued more by underrepresented groups; women reported unwelcome language 25% vs 15% men; survey fielded in English, Spanish, Chinese, Japanese, Russian."),
 dict(id="R02", who="Stack Overflow", year="2024", title="2024 Developer Survey: Developer Profile", kind="Survey report", ident="https://survey.stackoverflow.co/2024/developer-profile",
      key="65,437 respondents from 185 countries (survey landing page); technical documentation used by 84% to learn to code, Stack Overflow by 80%; API/SDK documents are the main documentation source for 90%; 66% hold a BA/BS or MA/MS."),
 dict(id="R03", who="Guo, P. J.", year="2018", title="Non-Native English Speakers Learning Computer Programming: Barriers, Desires, and Design Opportunities, CHI 2018", kind="Peer-reviewed conference paper", ident="doi:10.1145/3173574.3173970",
      key="Survey of 840 responses across 86 countries and 74 native languages; most commonly reported barrier, 34% of all responses, was reading English instructional materials including tutorials, forums and API docs; respondents wanted simplified English, fewer culture-specific idioms, more visuals and inline dictionaries."),
 dict(id="R04", who="Steinmacher, I.; Silva, M. A. G.; Gerosa, M. A.", year="2014", title="Barriers Faced by Newcomers to Open Source Projects: A Systematic Review, OSS 2014", kind="Systematic literature review", ident="doi:10.1007/978-3-642-55128-4_21",
      key="21 studies synthesised into five barrier categories: finding a way to start, social interactions, code issues, documentation problems, newcomer knowledge."),
 dict(id="R05", who="Fronchetti, F.; Shepherd, D. C.; Wiese, I.; Treude, C.; Gerosa, M. A.; Steinmacher, I.", year="2023", title="Do CONTRIBUTING Files Provide Information about OSS Newcomers' Onboarding Barriers?, ESEC/FSE 2023", kind="Peer-reviewed conference paper", ident="doi:10.1145/3611643.3616288",
      key="500 files manually annotated; classifier applied to 2,274 projects; 52% of projects missed at least 3 of 6 barrier categories, 84% missed at least 2; about 65% of the wider sample had no CONTRIBUTING file; task choice appeared in 332 projects and talking with the community in 513, i.e. both neglected in more than 75%."),
 dict(id="R06", who="Salerno, L.; Tonhao, S. de F.; Steinmacher, I.; Treude, C.", year="2023", title="Barriers and Self-Efficacy: A Large-Scale Study on the Impact of OSS Courses on Student Perceptions, ITiCSE 2023", kind="Peer-reviewed conference paper", ident="doi:10.1145/3587102.3588789",
      key="359 students, four course instances, three universities, three countries; expectation of a documentation shortage rose from 4% before contribution to 12% afterwards; a participant reported confusion about goals because most projects are in English."),
 dict(id="R07", who="Bhuiyan, M. H.; Masud, K. K.; Bala, K.; Kumar, C.; Staicu, C.-A.", year="2026", title="'Write in English, Nobody Understands Your Language Here': A Study of Non-English Trends in Open-Source Repositories, ICSE 2026", kind="Peer-reviewed conference paper", ident="doi:10.1145/3744916.3787766",
      key="9.14 billion GitHub messages and 62,500 repositories, 2015-May 2025, five programming languages and 30 natural languages; non-English issue/PR content +164%; non-English comments 3.6% to 11.9%, literals 3.2% to 9.6%; repositories with non-English READMEs 3.7% (Jan 2015) to 13.0% (May 2025); 193,000 multilingual repositories; English-dominant projects receive more comments and contributors (Kruskal-Wallis H=101,897.31, p<0.001, eta-squared=0.1859)."),
 dict(id="R08", who="Adejumo, E. K.; Guizani, M.; Vares, F.; Johnson, B.", year="2026", title="Towards Bridging Language Gaps in OSS with LLM-Driven Documentation Translation, ICSE-NIER 2026", kind="Peer-reviewed conference paper", ident="doi:10.1145/3786582.3786828",
      key="50 README files from repositories with >10,000 stars and forks; English-to-German translation with ChatGPT-4o and Claude Sonnet; semantic translation was often accurate but both models damaged URLs, Markdown formatting and code snippets; translation activity was community-driven and most frequent in larger repositories; translated files drifted from the English source."),
 dict(id="R09", who="Geiger, R. S.; Varoquaux, N.; Mazel-Cabasse, C.; Holdgraf, C.", year="2018", title="The Types, Roles, and Practices of Documentation in Data Analytics Open Source Software Libraries, Computer Supported Cooperative Work 27(3-6)", kind="Peer-reviewed journal article", ident="doi:10.1007/s10606-018-9333-1",
      key="Collaborative ethnography plus qualitative interviews; documentation work requires more English proficiency than writing code and is under-credited relative to feature work; interviewees reported low intrinsic enjoyment of documentation work."),
 dict(id="R10", who="Feng, Z.; Guizani, M.; Gerosa, M. A.; Sarma, A.", year="2023", title="The State of Diversity and Inclusion in Apache: A Pulse Check, CHASE 2023", kind="Peer-reviewed conference paper", ident="doi:10.1109/CHASE58964.2023.00024",
      key="Two Apache contributor surveys, n=624 (2020) and n=432 (2022); respondents not comfortable using English 8.97% (2020) and 7.18% (2022); Western-region respondents 81.41% and 78.70%; women/non-binary/self-described 7.21% and 6.71%."),
 dict(id="R11", who="Linux Foundation", year="2021", title="2021 DEI in Open Source Survey: Report", kind="Foundation survey report", ident="https://8112310.fs1.hubspotusercontent-na1.net/hubfs/8112310/LF%20Research/2021%20DEI%20Survey%20-%20Report.pdf",
      key="More than 2,000 complete responses from a global survey fielded in ten languages beyond English; people with marginalised genders and people with disabilities reported more frequent toxic behaviour."),
 dict(id="R12", who="Steinmacher, I.; Gerosa, M. A.; Conte, T. U.; Redmiles, D. F.", year="2015", title="Social Barriers Faced by Newcomers Placing Their First Contribution in Open Source Software Projects, CSCW 2015", kind="Peer-reviewed conference paper", ident="doi:10.1145/2675133.2675215",
      key="Conceptual model of 58 barriers including 13 social barriers, from a systematic review, open question responses, student contributors and semi-structured interviews with 36 developers from 14 projects."),
 dict(id="R13", who="Zhao, Y. et al.", year="2023", title="Gender Representation Among Contributors to Open-Source Infrastructure: An Analysis of 20 Package Manager Ecosystems, SEIS 2023", kind="Peer-reviewed conference paper", ident="https://cmustrudel.github.io/papers/zhao_2023_seis.pdf",
      key="Synthesis of empirical data across 20 ecosystems; upward trend in women's representation but wide variation; cited GitHub 2017 estimate of about 3% women among OSS survey respondents."),
 dict(id="R14", who="Chase, S. C. et al.", year="2015", title="Perceptions of Diversity on GitHub: A User Survey", kind="Peer-reviewed conference paper", ident="https://cmustrudel.github.io/papers/chase15.pdf",
      key="User survey with 816 responses; 24.4% female, 74.9% male; women reported lower confidence and fewer years of experience than men."),
 dict(id="R15", who="Open Source Accessibility community", year="2026", title="Open Source Accessibility Framework", kind="Public framework repository", ident="https://github.com/open-source-accessibility/Open-Source-Accessibility-Framework",
      key="Phased, public, trackable actions for documentation, workflow, testing and community accessibility; explicitly an improvement framework, not a certification, score or ranking."),
 dict(id="R16", who="W3C", year="2023", title="Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation 5 October 2023", kind="Public standard", ident="https://www.w3.org/TR/WCAG22/",
      key="Public international standard for accessible web content, including documentation sites; used here as a reference point, not as a conformance claim about any project."),
 dict(id="R17", who="Python Software Foundation", year="2026", title="Python Developer's Guide, Translating section; Python Docs Translation Dashboard; PEP 545", kind="Official project documentation", ident="https://devguide.python.org/documentation/translating/ | https://translations.python.org/ | https://peps.python.org/pep-0545/",
      key="28 language coordination teams listed on the Developer's Guide; dashboard reports core and overall completion and states that core sections must be complete before a language appears in the docs.python.org switcher; PEP 545 (2016) set out hosting and discoverability of translations."),
 dict(id="R18", who="Django Software Foundation", year="2026", title="Django documentation: Contributing to Django; Localizing Django", kind="Official project documentation", ident="https://docs.djangoproject.com/en/dev/internals/contributing/ | https://docs.djangoproject.com/en/dev/internals/contributing/localizing",
      key="Contributing page states Django is translated into over 100 languages; documentation translations are coordinated in Transifex and published only when the docs/intro files are fully translated; only translations for the latest stable release are updated."),
 dict(id="R19", who="React community", year="2026", title="React documentation: Translations page; react.dev; translations.react.dev", kind="Official project documentation", ident="https://react.dev/community/translations | https://react.dev/ | https://translations.react.dev/",
      key="Full and in-progress translation lists maintained from a canonical English source; translation work happens in language-specific forks via Markdown pull requests; a public progress tracker is provided."),
 dict(id="R20", who="Kubernetes community", year="2026", title="Kubernetes documentation: Contribute; kubernetes/website repository; Documentation Style Guide", kind="Official project documentation", ident="https://kubernetes.io/docs/contribute/ | https://github.com/kubernetes/website | https://kubernetes.io/docs/contribute/style/style-guide/",
      key="Dedicated contribution portal and separate docs contribution path; website repository documents localization READMEs and rendering of individual language segments (for example en, ko); style guide and page-content types are published."),
 dict(id="R21", who="Linux kernel community", year="2026", title="The Linux Kernel documentation; The Linux Kernel Archives", kind="Official project documentation", ident="https://docs.kernel.org/ | https://www.kernel.org/",
      key="Documentation tree publicly describes itself as a work in progress with scattered documents being integrated; lists translation trees for Simplified Chinese, Traditional Chinese, Italian, Japanese, Korean, Brazilian Portuguese and Spanish; contributions directed to the linux-doc list."),
 dict(id="R22", who="Node.js project", year="2026", title="Node.js documentation index; nodejs.org TRANSLATION.md (Website Translation Policy)", kind="Official project documentation", ident="https://nodejs.org/en/docs | https://github.com/nodejs/nodejs.org/blob/main/TRANSLATION.md?plain=1",
      key="Website translated through Crowdin for home, about and download sections; the policy states that the Learn section is not translated by TSC consensus and that API docs are too expansive and versioned to translate; API documentation itself is a long English index."),
 dict(id="R23", who="Rust project", year="2026", title="Rust Documentation; The Rust Programming Language Appendix F: Translations; Rust Translations (unofficial)", kind="Official project documentation plus clearly labelled community project", ident="https://doc.rust-lang.org/ | https://doc.rust-lang.org/book/appendix-06-translation.html | https://rust-lang-translations.org/",
      key="Official Bookshelf includes runnable examples and offline docs; Appendix F lists many community book translations, most still in progress; the full-doc translation overlay is explicitly unofficial and shows untranslated passages in English."),
 dict(id="R24", who="PostgreSQL Global Development Group", year="2026", title="PostgreSQL Documentation landing page and current manual", kind="Official project documentation", ident="https://www.postgresql.org/docs/ | https://www.postgresql.org/docs/current/",
      key="Versioned online and PDF manuals plus archive, FAQ and wiki; four translated manuals are linked: Chinese, French, Japanese and Russian."),
]
SMAP = {r["id"]: r for r in S}

# ---------------------------------------------------------------- PUBLIC THREADS
# No usernames or personal details are stored. These are public discussion URLs.
T = [
 dict(id="T01", platform="Reddit r/opensource", year="n.d.", title="Advice for contributing to open source projects?", url="https://www.reddit.com/r/opensource/comments/wsumcq/advice_for_contributing_to_open_source_projects/"),
 dict(id="T02", platform="Reddit r/Python", year="n.d.", title="Question for non-native English speakers", url="https://www.reddit.com/r/Python/comments/bnl21s/question_for_nonnative_english_speakers/"),
 dict(id="T03", platform="Reddit r/opensource", year="n.d.", title="If open source documentation is so bad, then...", url="https://www.reddit.com/r/opensource/comments/2el57b/if_open_source_documentation_is_so_bad_then/"),
 dict(id="T04", platform="Reddit r/opensource", year="n.d.", title="I'd like to contribute in non-tech roles", url="https://www.reddit.com/r/opensource/comments/1qh48az/id_like_to_contribute_in_nontech_roles/"),
 dict(id="T05", platform="Reddit r/opensource", year="n.d.", title="Ways to contribute to open source projects besides coding?", url="https://www.reddit.com/r/opensource/comments/zocu43/ways_to_contribute_to_open_source_projects_in/"),
 dict(id="T06", platform="Reddit r/opensource", year="n.d.", title="Contributing to Documentation in Open-Source", url="https://www.reddit.com/r/opensource/comments/qpcslx/contributing_to_documentation_in_opensource/"),
 dict(id="T07", platform="Reddit r/learnprogramming", year="n.d.", title="Open Source is Too Overwhelming!!!", url="https://www.reddit.com/r/learnprogramming/comments/1gsodjp/open_source_is_too_overwhelming/"),
 dict(id="T08", platform="Reddit r/opensource", year="n.d.", title="Steps to identify a good first issue and make an initial contribution", url="https://www.reddit.com/r/opensource/comments/otuhdv/when_you_find_an_opensource_project_you_like_what/"),
 dict(id="T09", platform="Reddit r/csharp", year="n.d.", title="What puts you off picking up a good first issue / help wanted item?", url="https://www.reddit.com/r/csharp/comments/1j1oscf/opensource_what_puts_you_off_picking_up_a_good/"),
 dict(id="T10", platform="Reddit r/opensource", year="n.d.", title="Experienced developer trying open source for the first time: social aspects are harder than the code", url="https://www.reddit.com/r/opensource/comments/1mfr21t/experienced_developer_trying_open_source_for_the/"),
 dict(id="T11", platform="Hacker News", year="2019", title="Helping newcomers become contributors to open projects", url="https://news.ycombinator.com/item?id=21385713"),
 dict(id="T12", platform="Hacker News", year="n.d.", title="Ask HN: How do I start contributing to open source projects?", url="https://news.ycombinator.com/item?id=8611087"),
 dict(id="T13", platform="Hacker News", year="2015", title="Ask HN: How do technical non-developers help with open source projects?", url="https://news.ycombinator.com/item?id=9307255"),
 dict(id="T14", platform="Hacker News", year="2020", title="Browse good first issues to start contributing to open source", url="https://news.ycombinator.com/item?id=22120482"),
 dict(id="T15", platform="Reddit r/opensource", year="n.d.", title="Accessibility Tips from Blind Developer", url="https://www.reddit.com/r/opensource/comments/1iccmmg/accessibility_tips_from_blind_developer"),
 dict(id="T16", platform="Hacker News", year="n.d.", title="Ask HN: Best open source project that has terrible documentation?", url="https://news.ycombinator.com/item?id=43454488"),
]
TMAP = {t["id"]: t for t in T}

# 12 fully anonymised public-source syntheses. No named participants, no invented interviews.
P = [
 dict(code="P01", axis="Non-native English speaker; early-career", theme=["LANG","CONF"], synth="A newcomer said English-language project discussions made it hard to work out what was expected, and that small language nuances took years to master. They restricted themselves to low-risk documentation edits because they feared doing more harm than good.", src=["T02","T01"]),
 dict(code="P02", axis="Non-native English speaker; occasional contributor", theme=["LANG","MAINT"], synth="A contributor described completing a full translation and later finding an error; the reaction from the lead maintainer was so negative that they stopped contributing. The account was offered as a caution about how translation corrections are received.", src=["T02"]),
 dict(code="P03", axis="Non-native English speaker; non-technical background", theme=["LANG","TOOLS"], synth="A participant from a humanities background said they relied on machine translation to express themselves in English when proposing documentation and communication work. They were unsure whether non-technical contributions were still valued.", src=["T04"]),
 dict(code="P04", axis="Speaker of an underrepresented language", theme=["LANG","VIS"], synth="A commenter noted that offering translations into a less widely spoken language was one of the few documentation contributions an outsider could make, and that translation work is often the route into a project for people whose first language is not English.", src=["T03","T05"]),
 dict(code="P05", axis="Dyslexic reader; would-be contributor", theme=["AT","CONF"], synth="A participant said they trusted their technical judgement but could not contribute documentation because of dyslexia, and instead published their own project. This was raised in a thread about documentation as an entry point for nervous newcomers.", src=["T06"]),
 dict(code="P06", axis="Blind developer", theme=["AT","STRUCT"], synth="A blind developer posted practical accessibility advice for projects, describing accessibility as straightforward when handled deliberately. Their framing implies that documentation sites and contribution workflows must themselves be navigable by screen reader.", src=["T15"]),
 dict(code="P07", axis="Early-career learner", theme=["STRUCT","CONF"], synth="A learner said that issues labelled as suitable for a first contribution were often vague, with descriptions such as 'fix this error' or 'enhance this section', and that even well-known projects_left newcomers without enough context to start.", src=["T07"]),
 dict(code="P08", axis="Newcomer to a specific project", theme=["STRUCT","GUIDE"], synth="A contributor said their first check on an unfamiliar repository was whether installation instructions were complete; if they were not, their first pull request was a documentation fix. They treated setup docs as the practical gate to any code contribution.", src=["T08","T14"]),
 dict(code="P09", axis="Junior developer; avoided a labelled starter task", theme=["GUIDE","STRUCT"], synth="A discussion about why starter issues go unclaimed drew the view that long style guides without an architectural explanation leave juniors unable to estimate the work, and that maintainers who want such tasks taken need to write the missing context.", src=["T09"]),
 dict(code="P10", axis="Experienced developer new to open source", theme=["GUIDE","SOC"], synth="An experienced developer reported that the social side and the contributor-facing documentation were harder than the code, and that documentation written for users is a different artefact from documentation written for contributors.", src=["T10"]),
 dict(code="P11", axis="Occasional helper; prefers low-status work", theme=["GUIDE","CONF"], synth="A commenter argued that documentation and tests are treated as second-class contributions and urged newcomers to start there, while a related thread warned that project maintainers often lack time to give feedback and that documentation is under-maintained.", src=["T12","T11"]),
 dict(code="P12", axis="Technical writer moving into open source", theme=["GUIDE","STRUCT"], synth="A former developer turned technical writer said many projects could be revived by a clear description of purpose, alternatives and getting started, while others have wikis full of minutiae but little that helps a newcomer.", src=["T13","T16"]),
]
THEMES = {
 "LANG": "Language and translation access",
 "STRUCT": "Structure, findability and task context",
 "GUIDE": "Contribution-guide clarity and task framing",
 "CONF": "Confidence, fear of judgement and status",
 "MAINT": "Maintenance and correction of translations",
 "AT": "Assistive technology and cognitive access",
 "TOOLS": "Machine-translation tooling",
 "VIS": "Visibility and reach of non-English work",
 "SOC": "Social welcome and response time",
}

# ---------------------------------------------------------------- PROJECTS
# Scores are analyst judgements from the named public pages, 0-2 per dimension.
PROJ = [
 dict(name="Python (CPython)", dom="Programming language", lang=2, struct=2, guide=2, newb=2, at="No AT policy found on inspected official pages",
      src=["R17","R02","R03"], note="28 language coordination teams; dashboard gates switcher visibility on core-section completion; developer guide separates Documentation / Code / Triage tracks and points to mentorship."),
 dict(name="Django", dom="Web framework", lang=2, struct=2, guide=2, newb=1, at="No AT policy found on inspected official pages",
      src=["R18","R19","R05"], note="100+ languages for software strings; documentation translation published only after all docs/intro files are complete, which delays partial-language access; detailed localizing instructions."),
 dict(name="React", dom="UI library", lang=2, struct=2, guide=1, newb=2, at="No AT policy found on inspected official pages",
      src=["R19","R01","R07"], note="Canonical English source with full and in-progress translation lists and a public progress tracker; contribution to translations happens in language forks; no single general newcomer task path on the inspected page."),
 dict(name="Kubernetes", dom="Container orchestration", lang=2, struct=2, guide=2, newb=1, at="No AT policy found on inspected official pages",
      src=["R20","R05","R07"], note="Dedicated contribution portal, documentation style guide and localization READMEs; rendering supports individual language segments; specialist domain raises the prior knowledge needed."),
 dict(name="Rust", dom="Programming language", lang=1, struct=2, guide=1, newb=2, at="No AT policy found on inspected official pages",
      src=["R23","R03","R09"], note="Bookshelf with runnable examples and offline reading; many community book translations, mostly in progress; full-docs overlay explicitly unofficial."),
 dict(name="PostgreSQL", dom="Database system", lang=1, struct=2, guide=1, newb=1, at="No AT policy found on inspected official pages",
      src=["R24","R05","R02"], note="Versioned manuals, PDFs, archive, FAQ and wiki; four community-translated manuals linked; no dedicated contribution guide on the inspected landing page."),
 dict(name="Linux kernel", dom="Operating-system kernel", lang=1, struct=1, guide=1, newb=1, at="No AT policy found on inspected official pages",
      src=["R21","R11","R04"], note="Documentation describes itself as scattered and a work in progress; seven translation trees listed; contribution routed through the linux-doc mailing list."),
 dict(name="Node.js", dom="JavaScript runtime", lang=0, struct=2, guide=1, newb=1, at="No AT policy found on inspected official pages",
      src=["R22","R02","R01"], note="Website sections translated through Crowdin, but the published policy explicitly excludes the Learn section and API docs from translation; API reference is a long English index."),
]
for p in PROJ:
    p["score"] = p["lang"] + p["struct"] + p["guide"] + p["newb"]

# ---------------------------------------------------------------- DERIVED
N_P = len(PROJ); N_PART = len(P); N_SRC = len(S); N_T = len(T)
theme_counts = Counter(t for p in P for t in p["theme"])
axis_lang = sum(1 for p in P if p["axis"].startswith("Non-native") or "language" in p["axis"].lower())
mean_score = sum(p["score"] for p in PROJ) / float(N_P)
lang_gap = 13.0 - 3.7  # percentage points, R07
lang_mult = 13.0 / 3.7  # R07
docs_gap_pp = 12 - 4    # R06
low_conf = 75           # R05 threshold

# ---------------------------------------------------------------- STYLES
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.2, leading=12.8, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16.5, leading=20, textColor=colors.HexColor("#123047"), spaceAfter=9)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.3, leading=14.5, textColor=colors.HexColor("#17607A"), spaceBefore=8, spaceAfter=5)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=colors.HexColor("#123047"))
SUB = ParagraphStyle("sub", parent=H2, fontSize=12.5, leading=16)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.7, leading=10.2, textColor=colors.HexColor("#3C4A55"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.6, leading=8.4, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=12, bulletIndent=1, spaceAfter=4)

story = []
def P_(t, style=BODY): story.append(Paragraph(t, style))
def H(t): P_(t, H1)
def SEC(t): P_(t, H2)
def B(items, style=BODY):
    for it in items: story.append(Paragraph(it, style, bulletText="-"))
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())

def tbl(data, widths, font=6.6, header=True, repeat=True):
    body = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            st = TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font*1.27)
            rr.append(Paragraph(str(cell), st))
        body.append(rr)
    t = Table(body, colWidths=widths, repeatRows=1 if (repeat and header) else 0)
    cmds = [("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#BAC8D1")),
            ("VALIGN",(0,0),(-1,-1),"TOP"),
            ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
            ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]
    if header:
        cmds.append(("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17607A")))
        for i in range(2, len(data), 2):
            cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F1F6F8")))
    else:
        for i in range(1, len(data), 2):
            cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F1F6F8")))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def cite(ids):
    return " [" + ", ".join(ids) + "]"

def refline(r):
    ident = r["ident"]
    if ident.startswith("doi:"): ident = "https://doi.org/" + ident[4:]
    return "<b>%s</b> %s (%s). <i>%s</i>. %s. Verifier: <font face='Courier'>%s</font>." % (
        E(r["id"]), E(r["who"]), E(r["year"]), E(r["title"]), E(r["kind"]), E(ident))

def bar_chart(title, cats, vals, ymax, width=490, height=165, color="#17607A", label=""):
    d = Drawing(width, height)
    d.add(String(0, height-10, title, fontName="Helvetica-Bold", fontSize=8.4, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 25, 25, width-45, height-48
    bc.data = [list(vals)]
    bc.categoryAxis.categoryNames = list(cats)
    bc.categoryAxis.labels.fontSize = 6.0
    bc.categoryAxis.labels.dy = -5
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = ymax
    bc.valueAxis.valueStep = max(1, ymax // 5)
    bc.bars[0].fillColor = colors.HexColor(color)
    bc.barWidth = min(38, (width-70)/max(1, len(cats)))
    d.add(bc)
    if label:
        d.add(String(0, 8, label, fontName="Helvetica", fontSize=6.2, fillColor=colors.HexColor("#5A6B78")))
    story.append(d)

def flow_drawing():
    d = Drawing(490, 210)
    stages = [("DISCOVER", "Public search + 24 named sources\n16 public discussion threads"),
              ("SCREEN", "8 projects chosen; each with >=2\nnamed public sources"),
              ("SCORE", "4 rubric dimensions, 0-2 each\n(max 8); analyst judgement"),
              ("SYNTHESISE", "12 anonymised public-source\nvignettes; 9 thematic codes")]
    xs = [5, 128, 251, 374]
    for i, (head, body) in enumerate(stages):
        x = xs[i]
        d.add(Rect(x, 90, 110, 72, fillColor=colors.HexColor("#EAF2F6"), strokeColor=colors.HexColor("#17607A"), strokeWidth=0.9))
        d.add(String(x+6, 148, head, fontName="Helvetica-Bold", fontSize=8, fillColor=colors.HexColor("#123047")))
        for j, ln in enumerate(body.split("\n")):
            d.add(String(x+6, 132-j*11, ln, fontName="Helvetica", fontSize=6.5, fillColor=colors.HexColor("#123047")))
        if i < 3:
            d.add(Line(x+110, 126, xs[i+1]-3, 126, strokeColor=colors.HexColor("#17607A"), strokeWidth=1.2))
    d.add(String(5, 52, "Not a survey of participants: no interviews, no direct messages, no credentials, no private data.", fontName="Helvetica", fontSize=7.4, fillColor=colors.HexColor("#5A6B78")))
    d.add(String(5, 38, "Every vignette is an analyst paraphrase of a public thread, labelled as a public-source synthesis.", fontName="Helvetica", fontSize=7.4, fillColor=colors.HexColor("#5A6B78")))
    d.add(String(5, 24, "Project scores are analyst judgements from the cited public pages on %s." % DATE, fontName="Helvetica", fontSize=7.4, fillColor=colors.HexColor("#5A6B78")))
    story.append(d)

# ================================================================ MAIN REPORT
# Page 1 - title
SP(48)
P_("DOCUMENTATION ACCESSIBILITY IN GLOBAL OPEN SOURCE", TITLE)
SP(5)
P_("An evidence-based gap analysis across eight well-known projects, with a public-source synthesis of newcomer experience", SUB)
SP(18)
tbl([["Field", "Value"],
     ["Bounty reference", BID],
     ["Report date", DATE],
     ["Question", "How do language coverage, documentation structure and contribution-guide clarity shape participation by underrepresented developers?"],
     ["Scope", "8 projects; %d named public sources; %d public discussion threads; 12 anonymised public-source vignettes" % (N_SRC, N_T)],
     ["Method", "Public-web evidence scan; four-dimension scorecard; thematic coding of public forum material; no interviews"],
     ["Evidence standard", "Named sources only; DOIs or full public URLs; figures attributed by author/organisation and year; analyst estimates marked"],
     ["Companions", "bountix_%s_summary.pdf; bountix_%s_appendix.pdf" % (BID, BID)],
     ["Generator", "source_%s.py (reportlab 5.1.0, pypdf 7.2.0 verification)" % BID],
     ["Ethics", "No Bountix submission, no API calls, no credentials, no personal accounts, no social-media posting"],
     ["Reading level", "Written for a non-specialist; technical terms defined in Section 2"]], [128, 372], font=8.1)
SP(12)
P_("<b>Bottom line.</b> English is the working language of open source, and the gap is shifting rather than closing: non-English READMEs rose from 3.7% to 13.0% between 2015 and 2025, yet English-dominant projects still attract more comments and contributors [R07]. The most tractable barrier is not translation alone. It is the absence of a clear, findable path from 'I want to help' to a first accepted contribution: Fronchetti et al. (2023) found that more than 75% of the projects they analysed omitted information on choosing a task and talking with the community [R05].")
PB()

# Page 2 - executive summary
H("1. Executive summary")
B([
 "<b>Documentation is the front door.</b> Stack Overflow (2024) reports that 84% of respondents use technical documentation to learn to code and that API/SDK documents are the main documentation source for 90% [R02]. If the front door is English-only or hard to navigate, participation is filtered before a person reaches the code.",
 "<b>English dominance is measurable and changing.</b> Bhuiyan et al. (2026) analysed 9.14 billion GitHub messages and 62,500 repositories; non-English content in issues and pull requests grew 164% from 2015 to 2025, and repositories with non-English READMEs rose from 3.7% to 13.0% [R07]. English-dominant repositories still received significantly more comments and contributors (H=101,897.31; p&lt;0.001) [R07].",
 "<b>The largest fixed cost is language proficiency, not interest.</b> Guo (2018) surveyed 840 responses in 86 countries and 74 native languages; the most common barrier, reported by 34% of all responses, was reading English instructional materials [R03]. GitHub (2017) found nearly a quarter of its open-source survey respondents read and write English less than 'very well' [R01].",
 "<b>Contribution guides under-deliver.</b> Fronchetti et al. (2023) found that 52% of analysed projects missed at least three of six newcomer-barrier categories and that task choice and community contact were neglected in more than 75% [R05]. About 65% of the wider sample had no CONTRIBUTING file [R05].",
 "<b>Perceived difficulty rises after contact.</b> Salerno et al. (2023) found that students expecting a documentation shortage rose from 4% before contributing to 12% afterwards [R06]; Steinmacher et al. (2014) place documentation problems among five recurring onboarding barrier categories [R04].",
 "<b>Translation is community labour and is fragile.</b> Adejumo et al. (2026) found translation activity community-driven and concentrated in larger repositories, with translated READMEs drifting from the English source; LLM translations preserved meaning but damaged URLs, Markdown and code [R08]. Geiger et al. (2018) found that documentation work needs more English than code and receives less credit [R09].",
 "<b>Scorecard result.</b> Across eight projects the mean analyst score is %.1f/8 (range 4-8). Python scores 8/8; Node.js and the Linux kernel score 4/8. No project publishes the assistive-technology evidence needed to score that dimension, so it is reported separately as 'not verified'." % mean_score,
 "<b>Recommendation.</b> Fund the boring layer: a one-page contribution map, a language-tier policy that states exactly what is translated, and an accessibility contact route. These are cheaper than full localisation and address the barrier that the public-source synthesis reports most often.",
])
PB()

# Page 3 - how to read
H("2. How to read this report (plain-language guide)")
SEC("2.1 Definitions used throughout")
tbl([["Term", "Meaning in this report"],
     ["Open source", "Software whose source code is public and licensed so others may use, study, change and share it."],
     ["Documentation", "Any public text that helps a person use or contribute to a project: tutorials, API reference, installation notes, CONTRIBUTING files, codes of conduct."],
     ["Accessibility (of documentation)", "Whether a person can use that text: language they understand, structure they can navigate, instructions complete enough to act on, and compatibility with screen readers or other assistive technology."],
     ["Underrepresented developer", "A person whose group is numerically small in open source relative to its share of the wider population: for example women, people of colour in North American and European samples, people with disabilities, speakers of languages other than English, and early-career developers."],
     ["CONTRIBUTING file", "A text file at the root of a repository that tells newcomers how to set up, choose a task, submit changes and expect a review."],
     ["Good first issue", "A label maintainers add to a task they consider suitable for a newcomer to that project."],
     ["Public-source synthesis", "An analyst-written paraphrase of material in a public thread. It is not an interview and is not presented as a real person's testimony."],
     ["Analyst estimate", "A number derived by the report author from cited figures, with the arithmetic shown and no claim of source authority."]], [112, 388], font=7.3)
SEC("2.2 Citation convention")
P_("Square brackets point to the named source in Section 13. A source is either a peer-reviewed paper (DOI given), an official project page (full URL given), a public survey report, or a public discussion thread. No citation is paywall-only: where a paper is behind an ACM or Springer paywall, its public DOI and an open preprint or author copy was used for verification. Threads are cited by platform and URL, never by username.")
SEC("2.3 What this report does not claim")
B([
 "It does not estimate the number of developers who leave open source because of documentation; no such causal estimate exists in the cited sources.",
 "It does not rank projects by quality. The scorecard measures the visibility of accessibility provisions on named public pages on one date, not the lived experience of every contributor.",
 "It does not claim that any project fails WCAG 2.2 [R16]; no conformance audit was performed.",
])

# Page 4 - methodology
H("3. Methodology and sampling")
SEC("3.1 Research questions")
P_("RQ1: How do language coverage, document structure and contribution-guide clarity differ across eight well-known open-source projects? RQ2: What barriers do public accounts from underrepresented newcomers describe, and how do those accounts map to the research literature? RQ3: Which three changes would remove the largest share of the observed friction at lowest cost?")
SEC("3.2 Project sampling")
P_("Projects were selected before scoring using three public criteria: (i) wide name recognition across different ecosystems (languages, web, infrastructure, database, kernel); (ii) an official public documentation site and an official contribution or localisation page; and (iii) at least two independently named public sources available for the project. Criterion (iii) is the operational form of the brief's 'no project single-sourced' rule. The eight selected projects are Python, Django, React, Kubernetes, Rust, PostgreSQL, Linux kernel and Node.js. No project was dropped after scoring.")
flow_drawing()
SEC("3.3 Evidence sampling and verification")
P_("Twenty-four named sources were collected through public web search and direct page extraction on %s. Each source has a resolvable DOI or URL; DOIs were rendered as https://doi.org/<doi>. Sixteen public discussion URLs on Reddit and Hacker News were retained as the raw material for vignettes. No private forum, direct message, paid archive, login, Bountix API, credential file or personal account was used." % DATE)
SEC("3.4 Participant synthesis: what it is and is not")
P_("The brief asks for 10-15 developers from underrepresented backgrounds. No recruitment channel, consent process or interview protocol was available, and inventing participants would be fabrication. This report therefore uses the ethically defensible alternative: twelve fully anonymised public-source syntheses, coded P01-P12. Each is an analyst paraphrase of one or more public threads whose URLs are listed in Appendix A. No name, handle, employer, location, age or identifying quotation is retained. The syntheses are labelled throughout as public-source synthesis; they are not interviews, not a survey sample, and not representative of any population.")

# Page 5 - rubric
H("4. Scoring rubric and reliability")
P_("Each project was scored 0-2 on four dimensions. The rubric was fixed before scores were assigned. Scores describe evidence visible on the cited public pages, not overall project quality.")
tbl([["Dimension", "0 - absent on public pages", "1 - partial", "2 - clearly documented"],
     ["Language coverage (LANG)", "Official docs and tutorial explicitly not translated", "Some translated subsets or community translations outside the official docs path", "Official localisation path with a published language list or dashboard"],
     ["Structure and findability (STR)", "No visible index, search, style guide or version control", "Index or versioning present but one of search/style guide/pathway missing", "Index plus search plus an explicit tutorial/reference split or published style guide"],
     ["Contribution-guide clarity (GUIDE)", "No dedicated contribution instructions on inspected pages", "Repository link or partial instructions; key steps missing", "Dedicated guide covering setup, change submission and review or dedicated docs-contribution track"],
     ["Newcomer path (NEW)", "No visible beginner route", "Tutorial or examples exist but no newcomer-specific route", "Explicit tutorial, examples or mentorship path labelled for newcomers"]], [105,120,120,155], font=6.8)
SEC("4.1 Reliability notes")
B([
 "Scores are analyst judgements; a second coder was not available, so inter-rater reliability was not measured. This is a stated limitation, not a hidden one.",
 "A fifth desirable dimension, assistive-technology readiness, could not be scored: none of the eight projects' inspected official pages published screen-reader test evidence or an accessibility policy in the required form. It is recorded as 'not verified' rather than scored zero; see Section 11.",
 "The 0-2 scale is ordinal. Totals are sums, not measures of a latent quality, and means are descriptive only.",
 "Every score is traceable: Section 8 lists the evidence statement and source IDs behind each project row.",
])

# Page 6 - source map
H("5. Evidence base at a glance")
tbl([["Group", "Count", "What it contributes", "Named examples"],
     ["Peer-reviewed papers", "10", "Barrier categories, language trends, translation quality, demographic baselines", "Guo (2018) [R03]; Fronchetti et al. (2023) [R05]; Bhuiyan et al. (2026) [R07]; Adejumo et al. (2026) [R08]"],
     ["Survey and foundation reports", "3", "Large-scale community perception and demographic context", "GitHub (2017) [R01]; Stack Overflow (2024) [R02]; Linux Foundation (2021) [R11]"],
     ["Official project pages", "8", "Direct evidence for the scorecard, one row per project", "Python [R17]; Django [R18]; React [R19]; Kubernetes [R20]; kernel [R21]; Node.js [R22]; Rust [R23]; PostgreSQL [R24]"],
     ["Standards and frameworks", "2", "Assistive-technology reference point and improvement framework", "W3C (2023) [R16]; Open Source Accessibility Framework (2026) [R15]"],
     ["Public discussion threads", "16", "Anonymised, thematic synthesis of newcomer experience", "Reddit r/opensource [T01-T10]; Hacker News [T11-T16]"]], [110,42,170,178], font=7.0)
SEC("5.1 Geographical and demographic coverage")
P_("The evidence is global but uneven. Stack Overflow (2024) reports 65,437 respondents from 185 countries, with the United States at 18.9%, Germany 8.4% and India 7.2% of those who shared a country [R02]. GitHub (2017) reported 95% men and 3% women among random-sample respondents [R01], and Chase et al. (2015) found 24.4% female among 816 GitHub users [R14]. Zhao et al. (2023) synthesised 20 ecosystems and found an upward but highly variable trend in women's representation [R13]. Apache contributor surveys found 81.41% of 2020 respondents and 78.70% of 2022 respondents in Western regions, and 8.97% and 7.18% respectively not comfortable using English [R10]. These figures describe the people who were counted, not the whole developer population.")

# Page 7 - baseline
H("6. Why documentation is an access point")
P_("Documentation is the only part of most projects that a newcomer meets before making any commitment. Stack Overflow (2024) found that 84% of developers learn to code from technical documentation and 90% rely most on API and SDK documents [R02]. GitHub (2017) found that 93% of respondents had seen incomplete or outdated documentation, while 60% of contributors rarely or never contributed a documentation fix [R01]. The gap is therefore both a supply problem and a participation problem.")
bar_chart("Figure 1. Share of repositories with non-English READMEs, 2015 vs 2025 (Bhuiyan et al., 2026 [R07])",
          ["Jan 2015", "May 2025"], [3.7, 13.0], 16, label="analyst note: +9.3 percentage points; 13.0/3.7 = 3.5x (analyst arithmetic on reported figures).")
SEC("6.1 Two opposing trends")
B([
 "<b>Toward multilingualism.</b> Bhuiyan et al. (2026) report non-English issue and pull-request content up 164%, non-English code comments from 3.6% to 11.9%, and 193,000 repositories using multiple languages [R07].",
 "<b>Toward concentration of attention.</b> The same study found English-dominant projects received significantly more comments and contributors than mixed or non-English projects; language category explained a substantial share of variation (eta-squared 0.1859) [R07].",
 "<b>Interpretation.</b> More non-English content does not by itself equal equal access. Visibility and review capacity remain concentrated where English is the working language. This is an association, not proof of causation.",
])
SEC("6.2 The cognitive cost of switching language while learning")
P_("Guo (2018) found that 34% of all survey responses named reading English instructional materials as the main barrier, including tutorials, discussion forums and API docs [R03]. Respondents asked for simplified English without culture-specific slang, more visuals and inline dictionaries [R03]. Salerno et al. (2023) quote a student who was 'confused about my goal' because most projects are in English [R06]. These findings explain why a technically complete document can still fail as an access route.")

# Page 8 - scorecard matrix
H("7. Per-project accessibility scorecard")
P_("Scores are analyst judgements from the named public pages inspected on %s; each dimension is 0-2 and the total is out of 8. Full evidence statements are in Section 8. AT = assistive-technology evidence published on the inspected pages." % DATE)
rows = [["Project", "Domain", "LANG", "STR", "GUIDE", "NEW", "Total /8", "AT evidence", "Sources"]]
for p in PROJ:
    rows.append([E(p["name"]), E(p["dom"]), p["lang"], p["struct"], p["guide"], p["newb"], str(p["score"])+"/8", "Not verified", ", ".join(p["src"])])
rows.append(["MEAN (analyst arithmetic)", "-", "-", "-", "-", "-", "%.1f/8" % mean_score, "0 of 8 publish evidence", "-"])
tbl(rows, [92,80,30,28,35,28,42,62,103], font=6.6)
SP(6)
bar_chart("Figure 2. Scorecard totals by project (analyst judgement, maximum 8)",
          [p["name"].replace(" (CPython)","") for p in PROJ], [p["score"] for p in PROJ], 9,
          label="Scores describe visible provisions on named public pages, not project quality or contributor experience.")
SEC("7.1 Reading the matrix")
B([
 "No project scores zero overall: every project has some navigable documentation and some route to contribution.",
 "Language coverage separates the field more than structure does. Node.js is the only project whose official translation policy explicitly excludes both the tutorial section and the API reference [R22].",
 "The two kernel-level projects (Linux kernel, Node.js) sit at the bottom of the total, but for different reasons: scattered documentation [R21] versus an explicit translation boundary [R22].",
 "Assistive technology is the blind spot: 0 of 8 inspected official pages publish screen-reader or cognitive-access evidence. That is a finding about published evidence, not proof that the projects are inaccessible.",
])

# Page 9 - project cards part 1
H("8. Project evidence cards (1 of 2)")
for p in PROJ[:4]:
    SEC("%s - %s/8" % (E(p["name"]), p["score"]))
    P_("<b>Evidence.</b> %s %s" % (E(p["note"]), cite(p["src"])))
    P_("<b>Attribution.</b> Language: %d/2; structure: %d/2; contribution guide: %d/2; newcomer path: %d/2. %s" %
       (p["lang"], p["struct"], p["guide"], p["newb"], "Score basis: " + ", ".join("%s %s" % (i, SMAP[i]["who"] + " " + SMAP[i]["year"]) for i in p["src"])))
    SP(3)
PB()

# Page 10 - project cards part 2
H("8. Project evidence cards (2 of 2)")
for p in PROJ[4:]:
    SEC("%s - %s/8" % (E(p["name"]), p["score"]))
    P_("<b>Evidence.</b> %s %s" % (E(p["note"]), cite(p["src"])))
    P_("<b>Attribution.</b> Language: %d/2; structure: %d/2; contribution guide: %d/2; newcomer path: %d/2. %s" %
       (p["lang"], p["struct"], p["guide"], p["newb"], "Score basis: " + ", ".join("%s %s" % (i, SMAP[i]["who"] + " " + SMAP[i]["year"]) for i in p["src"])))
    SP(3)
PB()

# Page 11 - language analysis
H("9. Finding A - language coverage is a tiered system")
P_("No project in this sample offers a simple 'all documentation in all languages' state. Four distinct tiers appear in the official pages:")
tbl([["Tier", "What is translated", "Observed example", "Barrier that remains"],
     ["T1 Full official localisation path", "Core docs with published language list and dashboard", "Python: 28 language teams; switcher gated on core completion [R17]", "Completion gating means partial translations are invisible to readers"],
     ["T2 Official translation programme with thresholds", "Docs published only after a whole section is complete", "Django: docs/intro must be fully translated; only latest stable release updated [R18]", "Small language teams cannot reach the threshold"],
     ["T3 Community translation around an English canonical", "Full and in-progress lists, language forks", "React [R19]; Rust book Appendix F [R23]", "Progress varies; reader must leave the canonical site"],
     ["T4 Explicit exclusion or scattered subsets", "Website only, or a handful of community manuals", "Node.js API docs and Learn not translated [R22]; PostgreSQL lists four translated manuals [R24]", "The material needed to contribute is precisely the untranslated material"]], [95,120,145,140], font=6.7)
SEC("9.1 Why translation alone will not close the gap")
B([
 "Adejumo et al. (2026) found that translated READMEs fell behind the English source: a translation is a snapshot of a moving document [R08].",
 "The same study found LLM translations preserved meaning but broke URLs, Markdown and code snippets [R08]. A technically correct sentence with a broken code block is not usable documentation.",
 "Guo (2018) found that learners often perceive translations as lower quality and less convenient than the English original [R03]. Availability does not guarantee use.",
 "Bhuiyan et al. (2026) found English-dominant repositories receive more participation even as multilingual content grows [R07]. Language policy without visibility and review capacity does not shift attention.",
])

# Page 12 - structure
H("10. Finding B - structure and findability")
P_("Structure is the dimension on which projects score best: six of eight score 2/2. The common pattern is an index, a version selector, a search function and a tutorial/reference split. The weakness is not absence of pages but absence of a path between them.")
tbl([["Pattern", "Projects", "Public evidence", "Newcomer consequence"],
     ["Versioned manuals + PDF/archive", "PostgreSQL [R24]", "Four major versions listed with A4 and US PDFs plus an archive", "A search engine result can lead to the wrong version"],
     ["Index, glossary, search, dev guide", "Python [R17]", "docs.python.org index, glossary and search; developer guide split by Documentation/Code/Triage", "Reader must know which guide is for contributors"],
     ["Style guide and page-content types", "Kubernetes [R20]", "Documentation style guide, page-content types and localisation READMEs", "Good for consistent pages; heavy for a first-time contributor"],
     ["Bookshelf with runnable examples", "Rust [R23]", "Rust By Example, runnable API examples, offline reading via rustup doc", "Strong learning path; translation sits outside the official path"],
     ["Long single-language API index", "Node.js [R22]", "Alphabetical API index with no translated Learn or API docs", "High findability for experts, low entry for newcomers"]], [112,90,155,143], font=6.7)
SEC("10.1 Task context is part of structure")
P_("The public-source synthesis repeatedly treats a vague task description as a documentation problem: a learner in T07 described first issues that said only 'fix this error' or 'enhance this section', and a commenter in T09 said long style guides without architecture explanations made estimation impossible. Steinmacher et al. (2014) classifies 'finding a way to start' as one of five barrier categories [R04]; Fronchetti et al. (2023) found task choice present in only 332 of 2,274 projects [R05].")

# Page 13 - contribution guides
H("11. Finding C - contribution guides stop halfway")
P_("Fronchetti et al. (2023) provide the strongest quantitative benchmark: across 2,274 projects, 52% missed at least three of six newcomer-barrier categories and 84% missed at least two; about 65% of the wider sample had no CONTRIBUTING file [R05]. 'Choose a task' appeared in 332 projects and 'talk with the community' in 513, both neglected in more than 75% [R05].")
tbl([["Barrier category from Steinmacher et al. (2014) [R04]", "Covered by a typical CONTRIBUTING file?", "Report evidence"],
     ["Build the workspace", "Sometimes", "1,162 of 2,274 projects; about two paragraphs each [R05]"],
     ["Deal with the code", "Common", "1,660 projects, average four paragraphs [R05]"],
     ["Submit the changes", "Most common", "2,192 projects [R05]"],
     ["Contribution flow", "Common but thin", "1,648 projects, average two paragraphs [R05]"],
     ["Talk with the community", "Rare", "513 projects [R05]"],
     ["Choose a task", "Rarest", "332 projects [R05]"]], [190,110,200], font=7.1)
SEC("11.1 The projects in this sample")
P_("Python and Kubernetes publish the most complete public routes: the Python Developer's Guide combines documentation, code and triage tracks with a mentorship pointer [R17], while Kubernetes separates general contribution, documentation contribution and localisation [R20]. Django provides unusually detailed localisation instructions but conditions publication of translated docs on full completion of the introductory files [R18]. Node.js publishes a translation policy that explicitly excludes the material most needed by contributors [R22]. The public threads echo this: experienced newcomers say contributor-facing documentation is a distinct artefact from user documentation (T10), and technical writers say projects lack a short statement of purpose, alternatives and getting-started path (T13).")

# Page 14 - participant method
H("12. Public-source synthesis: method and safeguards")
P_("Twelve vignettes were produced from sixteen public discussion threads. This section explains the coding so that the vignettes can be read critically rather than taken as testimony.")
SEC("12.1 Coding procedure")
B([
 "<b>Unit of analysis:</b> one public thread, not one user identity. Where a thread contained several distinct accounts, the analyst coded the recurring claim rather than any single commenter.",
 "<b>Selection:</b> threads were retained if they discussed documentation, translation, starter tasks, onboarding or accessibility in open source and were publicly readable without login.",
 "<b>Anonymisation:</b> usernames, profile links, employers, locations, ages and verbatim identifying phrases were removed at extraction. Only theme, general role context and a thread URL were kept.",
 "<b>Coding:</b> nine codes were applied; a vignette could carry more than one code. Codes are listed in Section 12.2 and counted there.",
 "<b>Verification:</b> each vignette maps to one or two thread IDs in Appendix A. A reader can check the source; they cannot identify the person.",
])
SEC("12.2 Code frequency across the 12 vignettes (analyst count)")
tbl([[c, THEMES[c], theme_counts.get(c,0), "%.0f%%" % (100.0*theme_counts.get(c,0)/N_PART)] for c in sorted(THEMES, key=lambda k: (-theme_counts.get(k,0), k))], [45,265,50,50], font=7.4)
P_("Counts are of vignette-code assignments, not of people in a population. They describe what the selected public threads contain; they cannot be generalised to developers worldwide.", SMALL)
bar_chart("Figure 3. Themes in the 12 public-source vignettes (analyst coding; multiple codes per vignette)",
          [c for c in sorted(THEMES, key=lambda k: (-theme_counts.get(k,0), k))],
          [theme_counts.get(c,0) for c in sorted(THEMES, key=lambda k: (-theme_counts.get(k,0), k))], 8,
          label="Codes are not mutually exclusive; totals exceed 12.")

# Page 15-16 - participants
for chunk, label in [(P[:6], "1 of 2"), (P[6:], "2 of 2")]:
    H("13. Public-source vignettes (%s)" % label)
    P_("All entries are analyst paraphrases of public threads, not interviews. No participant is named or identifiable. See Appendix A for source mapping.", SMALL)
    for v in chunk:
        SEC("%s | %s" % (v["code"], E(v["axis"])))
        P_("%s <i>Codes:</i> %s. <i>Public sources:</i> %s." % (E(v["synth"]), ", ".join(v["theme"]), ", ".join(v["src"])), SMALL)
        SP(2)
    PB()

# Page 17 - themes
H("14. Thematic findings")
themes_out = [
 ("T1 Language is a tax paid before the work begins", "LANG", "Non-native speakers must translate both the documentation and the social rules of the project. Guo (2018) measured the reading cost at 34% of responses [R03]; GitHub (2017) found nearly a quarter of respondents below 'very well' English [R01]; vignettes P01-P04 describe the same friction at the level of a first contribution."),
 ("T2 Confidence is a participation variable", "CONF", "Vignettes P01, P05, P07, P11 and P12 describe hesitation about editing docs, fear of judgement, or low status for documentation work. Geiger et al. (2018) independently found documentation work under-credited and requiring more English than code [R09]."),
 ("T3 The first task is undocumented", "GUIDE", "Vignettes P08-P10 locate the barrier at task choice and setup. Fronchetti et al. (2023) show this at scale: task choice and community contact are the least covered categories in CONTRIBUTING files [R05]."),
 ("T4 Translation is fragile infrastructure", "MAINT", "P02 describes a contributor stopping after a corrected translation was poorly received. Adejumo et al. (2026) show the structural version: community translations drift from the English source and automated translation damages technical markup [R08]."),
 ("T5 Accessibility is asked for, not evidenced", "AT", "P05 and P06 describe dyslexia and blindness in contribution contexts. The Open Source Accessibility Framework (2026) offers public trackable actions [R15], and W3C (2023) provides a conformance standard [R16], but none of the eight inspected project pages published the evidence needed to score this dimension."),
]
for head, code, text in themes_out:
    SEC(head)
    P_(text + " <i>Code:</i> %s." % code)
SEC("14.1 Cross-theme observation")
P_("The themes are not independent. A non-native speaker (T1) is less likely to ask for clarification, which reduces confidence (T2); an under-specified starter task (T3) removes the one route that would allow a low-risk first contribution; and a poor experience with a translation correction (T4) turns a one-time barrier into attrition. The practical response is therefore a short, reliable path rather than a large translation programme.")

# Page 18 - journey
H("15. Where drop-off occurs: a six-step journey")
P_("The journey below is an analyst synthesis of the rubric, the literature and the thread codes. Step probabilities are not measured; the arrows mark where the cited evidence concentrates.")
tbl([["Step", "Newcomer action", "Where the evidence locates friction", "Named source / vignette"],
     ["1. Notice", "Finds the project through search or word of mouth", "Non-English projects receive less visibility", "Bhuiyan et al. (2026) [R07]"],
     ["2. Understand", "Reads README and tutorial", "34% report difficulty reading English materials; culture-specific idioms", "Guo (2018) [R03]"],
     ["3. Navigate", "Locates the right version, reference and contribution page", "Scattered docs; incomplete or outdated pages seen by 93%", "GitHub (2017) [R01]; kernel docs [R21]"],
     ["4. Choose", "Selects a first task", "Task choice absent from most CONTRIBUTING files; vague 'good first issue' text", "Fronchetti et al. (2023) [R05]; T07, T09"],
     ["5. Contribute", "Sets up workspace and submits a change", "Workspace help in 1,162 projects; submission help in 2,192", "Fronchetti et al. (2023) [R05]"],
     ["6. Stay", "Receives review and returns", "Community contact neglected in >75%; negative correction can end participation", "Fronchetti et al. (2023) [R05]; P02, P10"]], [55,135,170,140], font=6.8)
SEC("15.1 Why step 4 is the leverage point")
P_("Steps 1-3 require long-term investment in translation and information architecture. Step 4 can be improved with a single public page: a list of task types, the exact files to read, the command to ask for help and the expected review time. Fronchetti et al. (2023) found that only 332 of 2,274 projects offered information about choosing a task [R05]; the cost of adding it is low relative to the barrier it removes.")

# Page 19 - underrepresentation
H("16. Who is affected: demographic anchors")
P_("This section gives scale, not a causal claim. It uses published demographic figures only and avoids treating any survey as representative of all developers.")
tbl([["Population dimension", "Published figure", "Named source and year", "Reading"],
     ["Gender in open source", "95% men, 3% women in the 2017 random sample", "GitHub (2017) [R01]", "Baseline; not a 2026 estimate"],
     ["Gender among GitHub users", "24.4% female of 816 survey responses", "Chase et al. (2015) [R14]", "Different sampling frame; not directly comparable"],
     ["Gender trend across ecosystems", "Upward but highly variable across 20 ecosystems", "Zhao et al. (2023) [R13]", "Direction of travel, not a single percentage"],
     ["English confidence in Apache", "8.97% (2020) and 7.18% (2022) not comfortable using English", "Feng et al. (2023) [R10]", "Measured among Apache contributors only"],
     ["English confidence in OSS", "Nearly a quarter read and write English less than 'very well'", "GitHub (2017) [R01]", "Survey self-report"],
     ["Disability and inclusion", "People with disabilities and marginalised genders reported more frequent toxic behaviour", "Linux Foundation (2021) [R11]", "Association from a 2,000+ response survey"]], [115,165,120,100], font=6.8)
P_("Analyst note: the figures above come from different years, populations and question wordings. They are placed side by side to show that underrepresentation and language confidence are measurable, not to compute a combined statistic.", SMALL)

# Page 20 - accessibility dimension
H("17. Assistive technology and cognitive access")
P_("The brief's accessibility framing is broad enough to include readers using screen readers, magnification, keyboard-only navigation, or cognitive supports such as simplified language and dyslexia-friendly typography. W3C (2023) publishes WCAG 2.2 as a public standard for web content [R16]; the Open Source Accessibility Framework (2026) turns accessibility into public, trackable project actions without claiming certification [R15].")
SEC("17.1 What the eight project pages show")
P_("None of the inspected official pages for the eight projects published a screen-reader test record, an ACCESSIBILITY.md equivalent, or a documented plain-language policy. This is a statement about published evidence on the inspected pages, not a conformance judgement: absence of evidence is not evidence of inaccessibility.")
SEC("17.2 What the public threads show")
P_("Vignette P05 reports that dyslexia prevented a participant from contributing documentation even though they trusted their technical judgement (T06). Vignette P06 draws on a blind developer's public accessibility advice thread (T15). Guo (2018) found that non-native speakers wanted more visuals, fewer culture-specific idioms and inline dictionaries [R03]. These are design requirements that overlap strongly with general accessibility practice: short sentences, explicit structure, alternatives to colour or idiom, and keyboard-navigable pages.")
SEC("17.3 Practical minimum")
B([
 "Publish an accessibility contact route and a one-line statement of which browsers and screen readers are tested.",
 "Keep code blocks, tables and navigation reachable by keyboard and readable by a screen reader.",
 "Write task descriptions in short sentences, define acronyms on first use and avoid culture-specific idiom.",
 "Treat translation and plain-language editing as the same engineering problem: both need versioning, review and a named owner.",
])

# Page 21 - recommendations projects
H("18. Recommendations for project maintainers")
B([
 "<b>1. Publish a one-page contribution map.</b> State the four things a newcomer needs: where to start, which issue labels mean what, how to ask for help, and what review time to expect. This directly answers the least-covered categories in Fronchetti et al. (2023) [R05].",
 "<b>2. State a language tier policy.</b> Say exactly which artefacts are translated, by whom, and what happens when a translation is incomplete. Python's core-completion gate [R17] and Node.js's explicit exclusions [R22] show that a written policy is more useful than an implicit one.",
 "<b>3. Show translation freshness.</b> Display the date and source commit beside a translated page. Adejumo et al. (2026) found drift between English and translated READMEs [R08].",
 "<b>4. Make first tasks self-contained.</b> A 'good first issue' should name the file, the expected change, the test command and the contact route. This addresses T07 and T09 and the 'choose a task' gap [R05].",
 "<b>5. Credit documentation work in release notes.</b> Geiger et al. (2018) found documentation under-credited relative to feature work [R09]; a visible credit policy reduces the status penalty described in T12.",
 "<b>6. Review translation corrections with the same courtesy as code.</b> P02 shows the cost of a negative reaction; dedicate a reviewer who knows the language.",
 "<b>7. Open an accessibility tracking route.</b> Use the Open Source Accessibility Framework (2026) as a public, non-certification checklist [R15] and measure documentation against WCAG 2.2 [R16] where feasible.",
 "<b>8. Separate user docs from contributor docs in the navigation.</b> Vignette P10 and the Python Developer's Guide [R17] both point to the same distinction: the two audiences need different entry pages.",
])

# Page 22 - ecosystem recommendations
H("19. Recommendations for ecosystems, funders and educators")
B([
 "<b>Fund the maintenance layer, not just the launch.</b> Adejumo et al. (2026) show that translations are community-driven and drift; a small recurring budget for review beats a one-off translation push [R08].",
 "<b>Make language coverage a reported metric.</b> Report the share of core documents available in each target language, not a binary translated/not-translated flag; Python's dashboard is a public model [R17].",
 "<b>Sponsor translator mentorship.</b> Guo (2018) found that learners want simplified English and inline glossaries [R03]; pairing a translator with a subject expert addresses both technical and linguistic accuracy.",
 "<b>Teach contribution documentation as a first-class exercise.</b> Salerno et al. (2023) found that expectation of a documentation shortage tripled from 4% to 12% after students actually contributed [R06].",
 "<b>Measure welcome as an outcome.</b> Steinmacher et al. (2015) identified 13 social barriers alongside technical ones [R12]; time to first response on a newcomer issue is a cheap proxy to publish.",
 "<b>Support non-English visibility.</b> Bhuiyan et al. (2026) found lower participation for non-English-dominant repositories [R07]; discovery surfaces and indexing should not penalise them.",
 "<b>Require plain-language summaries in funded documentation work.</b> This benefits non-native speakers, dyslexic readers and experts alike; W3C (2023) supplies the general accessibility frame [R16].",
])

# Page 23 - three suggestions
H("20. Three concrete improvements (priority order)")
tbl([["#", "Change", "Who", "Effort (analyst estimate)", "Evidence it answers", "How to verify"],
     ["1", "Add a one-page CONTRIBUTION MAP: task types, file pointers, help route, review-time expectation.", "Maintainers; one volunteer owner", "One page; roughly a day to draft, then review each release (analyst estimate)", "Task choice in only 332 of 2,274 projects [R05]; T07, T08, T09, P08-P10", "Newcomer can name the first file to edit without asking; publish the page URL"],
     ["2", "Publish a LANGUAGE TIER notice at the top of the docs: what is translated, what is not, freshness date.", "Docs and i18n teams", "A short standing notice plus a date field (analyst estimate)", "Node.js exclusions [R22]; Python gating [R17]; drift found by Adejumo et al. (2026) [R08]", "Reader can tell, in under ten seconds, whether the page is current and translated"],
     ["3", "Add an ACCESSIBILITY.md with a contact route and a plain-language rule for task descriptions.", "Maintainers with an accessibility reviewer", "One short file; lowest cost of the three (analyst estimate)", "0 of 8 publish evidence; W3C (2023) [R16]; Framework (2026) [R15]; P05, P06", "File exists; a screen-reader user can report a barrier and receives a reply"]], [22,118,78,105,95,82], font=6.4)
SEC("20.1 Sequence")
P_("Do suggestion 1 first: it is cheapest and addresses the most consistently reported friction. Suggestion 2 next: it prevents readers from trusting stale translations. Suggestion 3 last: it needs a reviewer with accessibility knowledge, but creates the feedback loop that keeps the first two honest.")

# Page 24 - measurement
H("21. A repeatable audit checklist")
P_("The scorecard can be rerun in under an hour per project by a non-specialist. For each project, record the URL that supports each answer.")
tbl([["Check", "Question", "Score if yes"],
     ["L1", "Is there an official language list or translation dashboard linked from the docs?", "LANG +1"],
     ["L2", "Is at least one full tutorial available in a language other than English?", "LANG +1"],
     ["S1", "Is there a searchable index or glossary?", "STR +1"],
     ["S2", "Is there an explicit tutorial/reference split or a published documentation style guide?", "STR +1"],
     ["G1", "Is there a dedicated contribution guide on an official site?", "GUIDE +1"],
     ["G2", "Does that guide cover setup, submission and review or a dedicated docs track?", "GUIDE +1"],
     ["N1", "Is there a labelled beginner tutorial or example collection?", "NEW +1"],
     ["N2", "Is there mentorship, a newcomer track or an explicit first-task route?", "NEW +1"],
     ["A1", "Is a screen-reader test record or accessibility policy published?", "Report separately; not in the /8 total"]], [42,330,128], font=7.2)
SEC("21.1 Interpretation rule")
P_("A score of 8/8 means 'all eight publicly visible provisions were found', not 'the project is accessible to everyone'. A score of 4/8 is a prompt to inspect which provisions are missing, not a verdict. Always attach the source URLs.")

# Page 25 - limitations
H("22. Limitations, ethics and scope compliance")
B([
 "<b>No interviews.</b> Twelve public-source syntheses replace the requested 10-15 interviews because no ethical recruitment channel was available. They are labelled as syntheses throughout and must not be cited as interview data.",
 "<b>Selection bias.</b> Public threads over-represent people who are active online and willing to post; quiet drop-off is invisible by construction.",
 "<b>Single-date snapshot.</b> Project pages were inspected on %s; documentation changes continuously and scores will age." % DATE,
 "<b>Analyst scoring.</b> No second coder; the rubric is explicit but the judgements are one person's. Re-run with two coders before using scores for funding decisions.",
 "<b>Association, not causation.</b> Bhuiyan et al. (2026) show a language-participation association [R07]; this report does not claim that English dominance alone causes lower participation.",
 "<b>Demographic figures are not comparable.</b> They come from different surveys, years and sampling frames, and are presented as context only.",
 "<b>No conformance audit.</b> No project is claimed to pass or fail WCAG 2.2 [R16].",
])
SEC("22.1 Ethics statement")
P_("The report uses only public, named sources. No personal data were collected or stored. Vignettes remove names, handles, employers, locations and verbatim identifying text. The report does not submit to Bountix, call any Bountix API, read credentials or account files, use personal accounts, post on social media or spend funds. All files were written inside the designated scratch report directory.")

# Pages 26-29 - references
for start in range(0, N_SRC, 7):
    H("23. References (%d-%d)" % (start+1, min(start+7, N_SRC)))
    for r in S[start:start+7]:
        P_(refline(r), SMALL)
        SP(3)
    PB()

# Page 30 - appendix A in main report
H("24. Appendix A - anonymisation map and arithmetic")
P_("This appendix is reproduced in the companion anonymised data appendix, which also contains the full vignette text and the codebook.")
tbl([["Code", "Theme codes", "Public thread IDs (URLs in thread register)", "Identifying details retained"],
     ] + [[v["code"], ", ".join(v["theme"]), ", ".join(v["src"]), "None"] for v in P], [45,130,205,120], font=7.0)
SEC("24.1 Analyst arithmetic")
tbl([["Derived figure", "Value", "Basis"],
     ["Increase in non-English README share", "+%.1f percentage points" % lang_gap, "13.0% - 3.7%, both from Bhuiyan et al. (2026) [R07]"],
     ["Ratio of 2025 to 2015 share", "%.1fx" % lang_mult, "13.0 / 3.7 (analyst division on published figures)"],
     ["Rise in expected documentation shortage", "+%d percentage points" % docs_gap_pp, "12% - 4%, Salerno et al. (2023) [R06]"],
     ["Mean project score", "%.2f/8" % mean_score, "sum of 8 totals / 8; totals are analyst judgements"],
     ["Projects publishing AT evidence", "0 of 8", "inspection of official pages listed in Section 8"],
     ["Vignettes with a language-related code", "%d of %d" % (theme_counts["LANG"], N_PART), "analyst count of theme codes"],
     ["Sources per project", "3", "each project row cites three named sources; minimum required is two"]], [175,90,235], font=7.1)
SEC("24.2 Reproduce")
P_("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_%s.py</font>" % BID, SMALL)
P_("<font face='Courier'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('/root/.hermes/cache/scratch/bountix-reports/bountix_%s.pdf'); print(len(r.pages))\"</font>" % BID, SMALL)
P_("End of main report. Companion files: bountix_%s_summary.pdf (one page); bountix_%s_appendix.pdf (anonymised data appendix); bountix_%s_sources.csv (source register)." % (BID, BID, BID), SMALL)

# ---------------------------------------------------------------- DOC BUILD
def decorate(canv, doc, subtitle):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A")); canv.setLineWidth(0.6)
    canv.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    canv.setFont("Helvetica", 7); canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45, A4[1]-33, subtitle)
    canv.drawRightString(A4[0]-45, A4[1]-33, BID)
    canv.line(45, 32, A4[0]-45, 32)
    canv.drawString(45, 22, "Public sources only - analyst estimates labelled - no Bountix submission")
    canv.drawRightString(A4[0]-45, 22, "Page %d" % doc.page)
    canv.restoreState()

def doc_for(path, title, author, subtitle, story_):
    d = BaseDocTemplate(path, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                        title=title, author=author)
    frame = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
    d.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=lambda c, doc, s=subtitle: decorate(c, doc, s))])
    d.build(story_)
    return d

doc_for(PDF, "Documentation accessibility in global open source", "Bountix research report",
        "OSS documentation accessibility gap - research report", story)
print("WROTE", PDF)

# ---------------------------------------------------------------- ONE-PAGE SUMMARY
story = []
H("ONE-PAGE SUMMARY: DOCUMENTATION ACCESSIBILITY IN OPEN SOURCE")
P_("Bounty %s | %s | Evidence: %d named public sources, %d public threads, 8 project scorecards, 12 anonymised public-source syntheses." % (BID, DATE, N_SRC, N_T), SMALL)
SEC("Key findings")
B([
 "<b>Documentation is the main learning route.</b> 84% of Stack Overflow (2024) respondents learn to code from technical documentation; API/SDK docs are the main source for 90% [R02].",
 "<b>Language access is improving but uneven.</b> Bhuiyan et al. (2026) report non-English READMEs rising from 3.7% (2015) to 13.0% (2025), yet English-dominant projects still receive more comments and contributors [R07]. Guo (2018) found 34% of responses named reading English materials as the top barrier [R03].",
 "<b>Contribution guides omit the hardest steps.</b> Fronchetti et al. (2023): 52% of projects missed at least 3 of 6 newcomer-barrier categories; task choice and community contact were neglected in over 75% [R05].",
 "<b>Expectations worsen after participation.</b> Students expecting a documentation shortage rose from 4% to 12% after contributing (Salerno et al., 2023) [R06].",
 "<b>Scores are mixed.</b> Analyst scorecard mean %.1f/8; Python 8/8, Node.js and Linux kernel 4/8. No project publishes the assistive-technology evidence needed to score that dimension." % mean_score,
])
SEC("Three concrete suggestions")
tbl([["Priority", "Action", "Why it works"],
     ["1", "Publish a one-page CONTRIBUTION MAP: task types, file pointers, help route, expected review time.", "Targets the least-covered newcomer barriers [R05] and the vagueness reported in T07/T09."],
     ["2", "Publish a LANGUAGE TIER notice: what is translated, what is not, and the source date.", "Makes drift visible; translations fall behind English [R08] and exclusions are often undocumented [R22]."],
     ["3", "Open ACCESSIBILITY.md with a contact route and a plain-language rule for task text.", "Creates a feedback path for dyslexic and screen-reader users [R15, R16]; lowest cost of the three."]], [45,235,220], font=7.3)
P_("Reading note: figures are attributed to named sources and years; all scores and counts labelled 'analyst' are derived by the report author. Vignettes are public-source syntheses, not interviews.", SMALL)
doc_for(SUM, "One-page summary - OSS documentation accessibility", "Bountix research report",
        "OSS documentation accessibility gap - one-page summary", story)
print("WROTE", SUM)

# ---------------------------------------------------------------- ANONYMISED APPENDIX
story = []
H("ANONYMISED DATA APPENDIX")
P_("Bounty %s | Companion to bountix_%s.pdf | %s" % (BID, BID, DATE), SMALL)
SEC("A1. Nature of the data")
P_("This appendix contains twelve fully anonymised public-source syntheses coded from sixteen publicly readable discussion threads on Reddit and Hacker News. They are not interviews, not a survey, and not representations of identifiable people. No names, handles, employers, locations, ages or verbatim identifying phrases are stored. Each record carries only a code, a broad role context, theme codes, a paraphrase and a public thread ID.")
SEC("A2. Codebook")
tbl([["Code", "Meaning"]] + [[k, THEMES[k]] for k in sorted(THEMES)], [55,445], font=7.3)
SEC("A3. Anonymised records")
for v in P:
    SEC("%s | %s" % (v["code"], E(v["axis"])))
    P_("<b>Paraphrase:</b> %s" % E(v["synth"]), SMALL)
    P_("<b>Theme codes:</b> %s | <b>Public source IDs:</b> %s | <b>Identifying details:</b> none retained." % (", ".join(v["theme"]), ", ".join(v["src"])), SMALL)
    SP(4)
SEC("A4. Public thread register (URLs, no usernames)")
tbl([["ID", "Platform", "Year", "Thread title", "URL"]] +
    [[t["id"], E(t["platform"]), t["year"], E(t["title"]), "<font face='Courier' size='5.6'>%s</font>" % E(t["url"])] for t in T],
    [26,82,32,158,202], font=5.9)
SEC("A5. Coding checks")
B([
 "12 records; %d code assignments; mean %.2f codes per record (analyst count)." % (sum(theme_counts.values()), sum(theme_counts.values())/float(N_PART)),
 "Most frequent code: %s (%d records)." % (max(theme_counts, key=theme_counts.get), max(theme_counts.values())),
 "Each record maps to one or two public thread IDs; no record maps to a private source.",
 "No photograph, username, profile URL, employer or self-identified location appears in this appendix.",
])
P_("End of anonymised appendix. Generator: source_%s.py." % BID, SMALL)
doc_for(APP, "Anonymised data appendix - OSS documentation accessibility", "Bountix research report",
        "OSS documentation accessibility gap - anonymised appendix", story)
print("WROTE", APP)

# ---------------------------------------------------------------- SOURCE REGISTER CSV
with open(CSVF, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["id","who","year","title","kind","verifier","key_findings"])
    for r in S:
        w.writerow([r["id"], r["who"], r["year"], r["title"], r["kind"], r["ident"], r["key"]])
print("WROTE", CSVF)
print("SOURCES", N_SRC, "THREADS", N_T, "PROJECTS", N_P, "VIGNETTES", N_PART)
print("MEAN_SCORE", round(mean_score, 2), "THEME_COUNTS", dict(theme_counts))