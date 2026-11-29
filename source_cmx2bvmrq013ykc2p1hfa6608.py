#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Bountix literature-review deliverables (main PDF + matrix PDF).

Bounty: cmx2bvmrq013ykc2p1hfa6608 | Order: cmx2bxyt4014kkc2pqjbbr479
All peer-reviewed DOIs below were resolved against Crossref before inclusion.
"""

import os
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, KeepTogether, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)
from pypdf import PdfReader

OUTDIR = "/root/.hermes/cache/scratch/bountix-reports"
BOUNTY = "cmx2bvmrq013ykc2p1hfa6608"
ORDER = "cmx2bxyt4014kkc2pqjbbr479"
MAIN_PDF = os.path.join(OUTDIR, "bountix_%s.pdf" % BOUNTY)
MATRIX_PDF = os.path.join(OUTDIR, "bountix_%s_matrix.pdf" % BOUNTY)
TITLE = "Literature Review: Employee Onboarding Experience Design in Fully Remote Organizations"
DATE = "29 November 2026"

os.makedirs(OUTDIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Source records. (id, short, type, year, theme scores A/B/C, annotation)
# Theme marks: "Primary", "Secondary", "-" (used in the one-page matrix).
# ---------------------------------------------------------------------------
SOURCES = [
    dict(id="P01", short="Bauer et al. (2025a), J Manage",
         full='Bauer, T. N., Erdogan, B., Ellis, A. M., Truxillo, D. M., Brady, G. M., & Bodner, T. (2025). '
              'New Horizons for Newcomer Organizational Socialization: A Review, Meta-Analysis, and Future Research Directions. '
              'Journal of Management, 51(1), 344–382.',
         doi="10.1177/01492063241277168",
         kind="Peer-reviewed / meta-analysis", year="2025", A="Secondary", B="Secondary", C="Primary",
         note='Updated meta-analysis of 256 eligible socialization studies (183 in the quantitative synthesis). Reaffirms role clarity, task mastery and social acceptance as the three proximal adjustment indicators, adds well-being and perceived fit as outcomes, and shows that social acceptance is central. Useful baseline for any remote-specific claims: it is mostly pre-remote evidence, so treat it as a reference model, not direct remote proof.'),
    dict(id="P02", short="Bauer et al. (2025b), Hum Resour Manage",
         full='Bauer, T. N., Erdogan, B., Ellis, A. M., Truxillo, D. M., Brady, G. M., & McCarthy, J. M. (2025). '
              'The Evolving Future of Work: Implications for Newcomer Adaptability and Connectivity During Organizational Socialization. '
              'Human Resource Management, 64(6), 1651–1668.',
         doi="10.1002/hrm.70008",
         kind="Peer-reviewed / review", year="2025", A="Primary", B="Secondary", C="Secondary",
         note='Conceptual review of four trends – technology, remote work, loneliness and an ageing workforce. Argues that work now pulls people toward disconnection and individualisation, so connection and adaptability must be deliberately engineered. Explicitly calls for re-examining classical socialization tactics in tech-mediated onboarding and for studying which digital cues signal inclusion.'),
    dict(id="P03", short="Liu et al. (2024), Psychol Bull",
         full='Liu, S., Watts, D., Feng, J., Wu, Y., & Yin, J. (2024). Unpacking the effects of socialization programs on newcomer '
              'retention: A meta-analytic review of field experiments. Psychological Bulletin, 150(1), 1–26.',
         doi="10.1037/bul0000422",
         kind="Peer-reviewed / meta-analysis", year="2024", A="Primary", B="Primary", C="Primary",
         note='Strongest causal evidence in the set: 168 effect sizes from 83 field experiments; retention odds 1.46 times higher (95% CI 1.33–1.60) for programme participants. Effects are larger when programmes identify effective task behaviours, encourage proactivity and facilitate social integration. Delivery was stronger in person and in staggered cohorts – an important caveat when transferring the result to fully remote settings.'),
    dict(id="P04", short="Frögéli et al. (2023), PLoS One",
         full='Frögéli, E., Jenner, B., & Gustavsson, P. (2023). Effectiveness of formal onboarding for facilitating organizational '
              'socialization: A systematic review. PLOS ONE, 18(2), e0281823.',
         doi="10.1371/journal.pone.0281823",
         kind="Peer-reviewed / systematic review", year="2023", A="Secondary", B="Primary", C="Secondary",
         note='Only five studies met the review\'s controlled-design criteria; three showed significant effects (Cohen\'s d 0.13–1.35). Structured, supported on-the-job training had the strongest support. The small evidence base is itself a finding: confident claims about onboarding "best practice" outrun the controlled studies behind them.'),
    dict(id="P05", short="Zhao et al. (2023), J Occup Organ Psychol",
         full='Zhao, T., Liu, J., Zawacki, A. M., Michel, J. S., & Li, H. (2023). The effects of newcomer proactive behaviours on '
              'socialization outcomes: A meta-analysis. Journal of Occupational and Organizational Psychology, 96, 1–32.',
         doi="10.1111/joop.12407",
         kind="Peer-reviewed / meta-analysis", year="2023", A="Primary", B="Secondary", C="Primary",
         note='Meta-analysis of 45 independent samples (N = 11,508). Sensemaking, relationship building, positive framing and job-change negotiation generally help; positive framing is the strongest predictor of five of seven outcomes, relationship building of social integration. Shows why a remote programme must create room for newcomer initiative rather than only push content.'),
    dict(id="P06", short="Gupta et al. (2022), Technol Forecast Soc Chang",
         full='Gupta, P., Prashar, A., Giannakis, M., Dutot, V., & Dwivedi, Y. K. (2022). How organizational socialization occurring in '
              'virtual setting unique: A longitudinal study of socialization. Technological Forecasting and Social Change, 185, 122097.',
         doi="10.1016/j.techfore.2022.122097",
         kind="Peer-reviewed / longitudinal", year="2022", A="Secondary", B="Primary", C="Secondary",
         note='Time-lagged study of 373 MBA students in online groups. Pre-entry experience predicted involvement; information delivered only through communication technology was insufficient without peer contact; role conflict was the strongest predictor of outcomes. Demonstrates that "content available online" is not the same as "knowledge transferred".'),
    dict(id="P07", short="Myers et al. (2025), Manage Commun Q",
         full='Myers, K. K., Endacott, C. G., & Snyder, J. (2025). "Your Connection is Unstable": Remote Socialization and Effects on '
              'Organizational Assimilation. Management Communication Quarterly, 39(2), 199–229.',
         doi="10.1177/08933189241259163",
         kind="Peer-reviewed / longitudinal qualitative", year="2025", A="Primary", B="Secondary", C="Primary",
         note='Interviews with 21 remote-starting knowledge workers soon after entry and about a year later. Competence and recognition were least affected; involvement and acculturation were most affected. Weak connection reduced organizational identification and was linked to turnover; early-career hires reported more psychological-contract disappointment and premature exits.'),
    dict(id="P08", short="Karlsson et al. (2025), J Workplace Learn",
         full='Karlsson, M., Zaar Mårs, O., Jenner, B., & Frögéli, E. (2025). Effect of working remotely on new professionals’ learning '
              'and adjustment during the first five weeks after professional entry. Journal of Workplace Learning, 37, 93–113.',
         doi="10.1108/JWL-04-2024-0079",
         kind="Peer-reviewed / longitudinal", year="2025", A="Secondary", B="Primary", C="Primary",
         note='Weekly data from 242 graduates over five weeks comparing on-site, hybrid and fully remote entrants. No significant group-by-time differences in role clarity, task mastery or social acceptance; remote workers showed a marginal advantage in task-mastery growth. A useful counterweight to deficit-only narratives, but only five weeks long.'),
    dict(id="P09", short="Somu & Ali (2025), J Econ Manage",
         full='Somu, S., & Ali, N. A. (2025). Remote onboarding and beyond: Fostering organizational citizenship behavior through '
              'psychological channels. Journal of Economics and Management, 47, 413–448.',
         doi="10.22367/jem.2025.47.16",
         kind="Peer-reviewed / survey", year="2025", A="Primary", B="Secondary", C="Secondary",
         note='Survey of 608 respondents; serial mediation suggests remote onboarding relates to organizational citizenship behaviour through psychological contract and psychological ownership. Supports the idea that onboarding shapes the employee\'s sense of "I belong here and this is mine", while remaining cross-sectional self-report evidence.'),
    dict(id="P10", short="Yarberry & Sims (2021), Adv Dev Hum Resour",
         full='Yarberry, S., & Sims, C. (2021). The Impact of COVID-19-Prompted Virtual/Remote Work Environments on Employees’ '
              'Career Development: Social Learning Theory, Belongingness, and Self-Empowerment. Advances in Developing Human '
              'Resources, 23(3), 237–252.',
         doi="10.1177/15234223211017850",
         kind="Peer-reviewed / conceptual-review", year="2021", A="Primary", B="Secondary", C="-",
         note='Argues that virtual mentoring supplies emotional support, dialogue and belonging when physical contact disappears, and links this to self-efficacy and career development. Best used as a rationale for mentoring rituals; it does not report an intervention trial.'),
    dict(id="P11", short="Campuzano (2022), New Horizons Adult Educ",
         full='Campuzano, M. V. (2022). Virtually new: A case description of a health system’s new employee orientation COVID-19 '
              'response plan. New Horizons in Adult Education and Human Resource Development, 34(2), 5–15.',
         doi="10.1002/nha3.20346",
         kind="Peer-reviewed / case description", year="2022", A="Secondary", B="Primary", C="Secondary",
         note='Documents how a health system moved new-employee orientation online. Three lessons: virtual onboarding is iterative, must be intentional, and must address the technology divide. A rare peer-reviewed implementation account that names what broke during the switch, not just what was planned.'),
    dict(id="P12", short="Sharma & Stol (2020), J Syst Softw",
         full='Sharma, G. G., & Stol, K.-J. (2020). Exploring onboarding success, organizational fit, and turnover intention of '
              'software professionals. Journal of Systems and Software, 159, 110442.',
         doi="10.1016/j.jss.2019.110442",
         kind="Peer-reviewed / survey", year="2020", A="Secondary", B="Primary", C="Primary",
         note='PLS-SEM on 102 software professionals. Support to newcomers was the largest contributor to onboarding success; training was less important. Job satisfaction, not workplace relationship quality, mediated the link to turnover intention. A useful warning that "more content" is not the same as "more support".'),
    dict(id="P13", short="Alexander (2021), Public Serv Q",
         full='Alexander, A. (2021). Virtual onboarding: lessons from the pandemic. Public Services Quarterly, 17(3), 208–211.',
         doi="10.1080/15228959.2021.1915913",
         kind="Peer-reviewed / practice note", year="2021", A="Primary", B="Primary", C="Secondary",
         note='Short lessons-from-the-pandemic article on onboarding library staff remotely. Value lies in its practice-facing format and public-sector setting; treat it as experiential guidance with limited methodological detail rather than a strong empirical test.'),
    dict(id="P14", short="Woodrow & Guest (2020), J Occup Organ Psychol",
         full='Woodrow, C., & Guest, D. E. (2020). Pathways through organizational socialization: A longitudinal qualitative study '
              'based on the psychological contract. Journal of Occupational and Organizational Psychology, 93(1), 110–133.',
         doi="10.1111/joop.12285",
         kind="Peer-reviewed / longitudinal qualitative", year="2020", A="Secondary", B="Secondary", C="Primary",
         note='112 critical-incident interviews with 27 newcomers over their first year identify five psychological-contract pathways. Fulfilment opens up learning and integration; perceived breach disrupts adjustment. Explains why day-one promises and later reality must match, and why first-year trajectories are not uniform.'),
    dict(id="P15", short="Rodeghero et al. (2021), ICSE-SEIP",
         full='Rodeghero, P., Zimmermann, T., Houck, B., & Ford, D. (2021). Please Turn Your Cameras on: Remote Onboarding of '
              'Software Developers During a Pandemic. In Proceedings of the IEEE/ACM 43rd International Conference on Software '
              'Engineering: Software Engineering in Practice (ICSE-SEIP) (pp. 41–50). IEEE.',
         doi="10.1109/ICSE-SEIP52600.2021.00013",
         kind="Peer-reviewed conference paper", year="2021", A="Primary", B="Primary", C="Secondary",
         note='Survey of 267 Microsoft developers hired remotely during the pandemic. Six recurring challenges: communication/collaboration, asking for help, building team connections, finding documentation, technical issues, hardware and permissions. Directly links camera use and informal contact to social connection, and documentation gaps to slower ramp-up.'),
    dict(id="P16", short="Carlos & Muralles (2022), IFLA J",
         full='Carlos, A. R., & Muralles, D. C. (2022). Onboarding in the age of COVID-19. IFLA Journal, 48(1), 33–40.',
         doi="10.1177/03400352211035413",
         kind="Peer-reviewed / case + autoethnography", year="2022", A="Primary", B="Primary", C="-",
         note='Reviews a mid-sized academic library\'s shift to virtual onboarding and adds a new hire\'s autoethnographic reflection. Notes that formal and informal socialization deliberately had to be rebuilt, and that rituals such as virtual lunches are weaker substitutes for co-located ones.'),
    dict(id="C01", short="GitLab Handbook (n.d.)",
         full='GitLab. (n.d.). The complete guide to remote onboarding for new-hires. GitLab Handbook. '
              'https://handbook.gitlab.com/handbook/company/culture/all-remote/onboarding/ (accessed 29 November 2026).',
         doi="", kind="Practitioner case / open playbook", year="Living document", A="Primary", B="Primary", C="Primary",
         note='Public operating manual: two full weeks of general onboarding before team-specific training, a standard onboarding issue with 30-day tasks, an onboarding buddy, and explicit organizational / technical / social dimensions. Shows how documentation, buddying and deadlines can be built into one workflow.'),
    dict(id="C02", short="Buffer (2020), onboarding evolution",
         full='Miller, N. (2020, April 10). The Evolution of Onboarding at Buffer: How We Welcome New Teammates. Buffer. '
              'https://buffer.com/resources/onboarding/',
         doi="", kind="Practitioner case / public post-mortem", year="2020", A="Primary", B="Primary", C="Primary",
         note='Candid account of retiring a 45-day "bootcamp", centralising a fragmented process, and adopting a hiring manager plus role buddy and culture buddy. Describes feedback at 30, 60 and 90 days and the problem of information overload – a useful failure-and-fix narrative.'),
    dict(id="C03", short="Zapier (2020), remote onboarding guide",
         full='Brown, A. P. (2020, March 23). A guide to onboarding remote employees. Zapier. '
              'https://zapier.com/blog/onboarding-remote-employees/',
         doi="", kind="Practitioner case / company playbook", year="2020", A="Primary", B="Primary", C="Secondary",
         note='Describes fully remote onboarding with asynchronous tasks plus live cohort sessions, a founders\' welcome call, breakout rooms and the "Zap Pal" buddy who checks in during the first month. Four stated pillars include connection to community and learning through active practice.'),
    dict(id="C04", short="Arc Summit (2020), panel",
         full='Arc Team. (2020; updated 2025). Remote Operations at Distributed Companies: Automattic, Buffer & GitLab '
              '[Arc Remote Career Summit 2020 panel with Zandy Ring, Kevan Lee and Darren Murph]. '
              'https://arc.dev/employer-blog/remote-operations-automattic-buffer-gitlab/',
         doi="", kind="Practitioner case / conference talk summary", year="2020", A="Primary", B="Primary", C="-",
         note='Panel report on hiring and onboarding at three fully distributed firms. Highlights that onboarding starts in hiring (Automattic job trial, Buffer written exercises), that text-first documentation is the default, and that buddies are assigned from outside the immediate team.'),
    dict(id="C05", short="Automattic Field Guide (n.d.)",
         full='Automattic. (n.d.). First Day at Automattic. Automattic Field Guide. '
              'https://automattic.com/fieldguide/welcome-to-your-first-day/ (accessed 29 November 2026).',
         doi="", kind="Practitioner case / open playbook", year="Living document", A="Primary", B="Primary", C="Secondary",
         note='Public Field Guide: two-week support rotation for every new hire, self-paced learning, ride-alongs, a shared Slack channel for newcomers, then a Universal Onboarding programme explicitly designed for belonging and productivity. Strong example of a common task doubling as knowledge transfer and social integration.'),
]

# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=11, leading=18.6,
                      alignment=TA_JUSTIFY, spaceAfter=8, textColor=colors.HexColor("#1c2430"))
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16, leading=20,
                    spaceBefore=19, spaceAfter=9, textColor=colors.HexColor("#12324f"))
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=16,
                    spaceBefore=13, spaceAfter=6, textColor=colors.HexColor("#1f5673"))
LEAD = ParagraphStyle("lead", parent=BODY, fontSize=11.6, leading=19, spaceAfter=10)
REF = ParagraphStyle("ref", fontName="Helvetica", fontSize=9.7, leading=14.8,
                     alignment=TA_JUSTIFY, spaceAfter=7, textColor=colors.HexColor("#1c2430"))
REFHEAD = ParagraphStyle("refhead", fontName="Helvetica-Bold", fontSize=9.8, leading=14,
                         spaceBefore=6, spaceAfter=3, textColor=colors.HexColor("#12324f"))
COVER_T = ParagraphStyle("coverT", fontName="Helvetica-Bold", fontSize=22, leading=28,
                         alignment=TA_CENTER, textColor=colors.HexColor("#12324f"), spaceAfter=18)
COVER_S = ParagraphStyle("coverS", fontName="Helvetica", fontSize=12, leading=18,
                         alignment=TA_CENTER, textColor=colors.HexColor("#3c4a5a"), spaceAfter=9)
COVER_ID = ParagraphStyle("coverID", fontName="Helvetica-Bold", fontSize=11, leading=17,
                          alignment=TA_CENTER, textColor=colors.HexColor("#1f5673"), spaceAfter=6)
SMALL = ParagraphStyle("small", fontName="Helvetica", fontSize=8.5, leading=11.5,
                       alignment=TA_LEFT, textColor=colors.HexColor("#526172"))

body_texts = []
ref_texts = []
flow = []


def add(text, style=BODY, bag=None):
    p = Paragraph(text, style)
    flow.append(p)
    if bag is None:
        bag = body_texts
    bag.append(re.sub(r"<[^>]+>", " ", text))
    return p


def words(s):
    return len(re.findall(r"[A-Za-z0-9’'\-]+", s))


# ---------------------------------------------------------------------------
# Cover
# ---------------------------------------------------------------------------
cover_words = [
    "Literature Review Employee Onboarding Experience Design in Fully Remote Organizations",
    "Bounty ID " + BOUNTY,
    "Order ID " + ORDER,
    "Prepared for Bountix Research report 29 November 2026",
    "Sixteen peer-reviewed sources with verified DOIs and five practitioner case studies. Search window 2018 to 2025.",
]
body_texts.extend(cover_words)
flow.extend([
    Spacer(1, 62 * mm),
    Paragraph("LITERATURE REVIEW", ParagraphStyle("kt", parent=COVER_S, fontSize=10.5)),
    Paragraph(TITLE, COVER_T),
    Paragraph("Evidence on social belonging, knowledge transfer and first-90-day outcomes", COVER_S),
    Spacer(1, 14 * mm),
    Paragraph("Bounty ID: " + BOUNTY, COVER_ID),
    Paragraph("Order ID: " + ORDER, COVER_ID),
    Paragraph("Prepared for Bountix  |  Research report  |  " + DATE, COVER_S),
    Spacer(1, 24 * mm),
    Paragraph("16 peer-reviewed sources, every DOI verified against Crossref; 5 practitioner cases from public post-mortems, conference panels and open HR playbooks. Search window 2018–2025.", COVER_S),
    PageBreak(),
])

# ---------------------------------------------------------------------------
# Front matter
# ---------------------------------------------------------------------------
add("How to read this review", H1)
add("This report is written for a founder, product lead or engineer who has been handed an onboarding problem and does not want a HR dictionary. Every claim is tied to a source you can look up. Where the evidence is strong, the text says so. Where it is a single small study or an opinion piece, the text says that too. The reference list at the back is annotated: each entry tells you what the source actually found and why it is included.", LEAD)
add("Two words need a working definition. <b>Onboarding</b> here means the whole transition from outsider to functioning insider, not the first-day checklist. <b>Fully remote</b> means the team has no routine shared office and day-to-day work happens through screens and written tools; a company that flew everyone together for a week still counts as remote if that week is the exception. Most studies reviewed here were run in 2020–2023 conditions, often in organisations that switched to remote work quickly rather than choosing it from the start. Keep that context in mind when applying the findings to a deliberately distributed company.", BODY)
add("Three questions organise the report. Who helps a newcomer feel they belong? How does know-how move when nobody sits next to them? And how would we know, by day 90, whether any of it worked? Those are the three themes in the brief: (a) social-belonging rituals, (b) structured knowledge-transfer scaffolding, (c) measurement of 90-day outcomes.", BODY)

add("Executive summary", H1)
add("The evidence converges on a practical idea: remote onboarding fails less because of missing information than because of missing relationships and missing structure around that information. Meta-analytic work finds that formal onboarding programmes improve retention on average, with retention odds about 1.46 times higher for participants than for comparison groups, and that the strongest programmes bundle three ingredients – showing newcomers effective task behaviour, encouraging them to act proactively, and helping them build social connections (Liu et al., 2024). Frögéli et al. (2023) reach a similar conclusion from a smaller set of controlled studies: supported, structured on-the-job training has the best evidence base, not more orientation slides.", BODY)
add("Remote-specific studies qualify that picture rather than overturning it. Newcomers who start remotely can reach task competence while still feeling ambiguous about whether they really belong; insider support arrives late, and newcomers compensate by being proactive (Myers et al., 2025; Rodeghero et al., 2021). In a five-week study, fully remote graduates developed role clarity, task mastery and social acceptance at much the same rate as on-site peers, with a marginal advantage in task mastery – so the problem is not remote work itself but the design around it (Karlsson et al., 2025).", BODY)
add("For practitioners, three moves recur across research and company playbooks. First, make belonging a scheduled activity with named people: a buddy, a cohort, a first real task reviewed by a human. Second, treat documentation as a product with an owner, not a folder: a single starting issue or checklist, staged over two to four weeks, with shadowing and small real tasks. Third, measure at 30, 60 and 90 days with a short, fixed set of questions and behavioural signals, then compare cohorts. GitLab, Buffer, Zapier and Automattic all publish versions of this pattern; none of them publish a controlled trial, so treat their results as design examples, not proof of causality.", BODY)

# ---------------------------------------------------------------------------
# Section 1
# ---------------------------------------------------------------------------
add("1. Why a fully remote organisation is a different onboarding problem", H1)
add("In an office, much onboarding happens without anybody planning it. A new hire overhears how a decision was made, sees which words people use for a customer problem, follows someone to a meeting, and learns who to ask by watching who gets asked. None of that appears in a checklist, yet it is how a person becomes competent and comfortable. Remove the office and those signals disappear at the same moment the newcomer most needs them.", BODY)
add("Rodeghero et al. (2021) surveyed 267 software developers hired remotely at Microsoft during the pandemic and asked what went wrong. Six recurring problems appeared: communication and collaboration, asking for help, building team connections, finding documentation, technical setup, and hardware or permissions. Notice the mix. Three are social, two are information problems, and two are logistics. A programme that only fixes logistics – laptop shipped, accounts created, handbook link sent – leaves the hardest half untouched. The same study found that cameras-off meetings made collaboration and connection harder, and that many hires never met teammates in person.", BODY)
add("A second difference is visibility. In a co-located team, a manager sees a confused newcomer within minutes. Remotely, confusion is cheaper to hide and easier to miss. Myers et al. (2025) interviewed 21 knowledge workers who began remotely and then re-interviewed them roughly a year later. Job competence and recognition were the least damaged outcomes; involvement and acculturation were the most damaged. Weak connection lowered organizational identification, which was linked to turnover, and early-career hires reported more disappointments and premature exits. In plain terms: the newcomer can do the work and still leave, because nothing made them feel like a member.", BODY)
add("Third, remote work changes the default from synchronous to written. That is a genuine advantage – written decisions are searchable, and an asynchronous new hire can work through them at their own pace. GitLab's public handbook makes this explicit: onboarding has an organisational, a technical and a social dimension, and the handbook is the single source of truth (GitLab, n.d.). But writing things down is not the same as transferring knowledge. Gupta et al. (2022) followed 373 online learners and found that pre-entry information delivered only through communication technology did not produce the expected adjustment unless it was complemented by contact with peers and other stakeholders. Role conflict, not a lack of documents, was the strongest predictor of outcomes.", BODY)
add("Finally, the pandemic-era evidence may exaggerate the problem. Karlsson et al. (2025) tracked 242 graduates weekly for their first five weeks and found no significant differences in role clarity, task mastery or social acceptance between on-site, hybrid and fully remote groups; remote participants even showed a marginal gain in task mastery. Deliberate remote firms have had years to build the practices that rushed transitions lacked. The fair conclusion is that remote onboarding is not inherently worse – it is less forgiving of vague design.", BODY)

# ---------------------------------------------------------------------------
# Section 2
# ---------------------------------------------------------------------------
add("2. A small frame: three themes and four outcomes", H1)
add("The research uses terms like organisational socialisation, newcomer adjustment and psychological contract. They all point to the same practical question: what does a new person need in order to work well here and want to stay? A widely used answer breaks early adjustment into three proximal outcomes – role clarity (what am I supposed to do?), task mastery (can I do it?), and social acceptance (do people here want me here?) – which then feed job satisfaction, commitment, performance and staying (Bauer et al., 2025a).", BODY)
add("This review adds a fourth lens that matters for retention: the psychological contract, meaning the unwritten promises a hire believes the organisation made. Woodrow and Guest (2020) followed 27 newcomers through their first year and found five different pathways: fulfilled promises opened up learning and integration, while perceived breaches disrupted adjustment. Myers et al. (2025) observed the same mechanism in remote hires, where unmet early expectations contributed to premature turnover. For a non-HR reader, the practical translation is simple: what you promise in recruiting and on day one will be checked against reality in week six.", BODY)
add("The three themes map onto those outcomes as follows. Social-belonging rituals mostly target social acceptance and the psychological contract. Knowledge-transfer scaffolding targets role clarity and task mastery. Measurement tells you whether either of the first two actually worked. None of the three is optional: a generous buddy system with no clear work is pleasant but useless; a perfect handbook with no human contact produces competent loners; and no measurement means you cannot tell which of your changes helped.", BODY)
add("A note on evidence strength before the detailed sections. The strongest design in this collection is Liu et al. (2024), a meta-analysis of 83 field experiments. Next come longitudinal studies and reviews, then surveys, then case descriptions and practitioner accounts. When a practitioner source and a meta-analysis disagree, the meta-analysis wins on average effect; when they disagree because the settings differ, the practitioner source may still be the better guide to implementation detail. The annotations in the reference list flag this throughout.", BODY)

# ---------------------------------------------------------------------------
# Section 3
# ---------------------------------------------------------------------------
flow.append(PageBreak())
add("3. Theme A: social-belonging rituals", H1)
add("Belonging is not a mood that a welcome message creates. In the studies reviewed, it is an outcome of repeated contact with identifiable people. Three mechanisms show up again and again: a named insider, a peer cohort, and a shared task or ritual that makes the newcomer visibly part of the team.", BODY)

add("3.1 A named insider: the buddy as infrastructure", H2)
add("The buddy is the most consistent remote-specific intervention in the evidence and in practice. Rodeghero et al. (2021) found that asking for help was a real problem for remotely hired developers: without hallway encounters, newcomers hesitated to interrupt people they had never met. A buddy converts an anonymous question into a relationship with a person who has agreed to be asked. Yarberry and Sims (2021) make the broader case that virtual mentoring supplies emotional support, dialogue and belonging when physical contact is absent, which in turn supports self-efficacy and career development.", BODY)
add("The company accounts are unusually concrete about design. GitLab assigns every new team member a buddy, asks the buddy to schedule a call before the start date, tries to match time zones so the buddy is available when the newcomer logs on, and recommends pairing new hires with each other through a group call to replace early bonding they may miss (GitLab, n.d.). Buffer went further and split the role: a role buddy for job questions, a culture buddy on a different team for history and norms, and the hiring manager for 30/60/90-day goals (Miller, 2020). Automattic assigns buddies during the hiring trial as well as after joining, so the first relationship predates the first day (Automattic, n.d.).", BODY)
add("What makes this more than folklore is that it matches the meta-analytic ingredients. Liu et al. (2024) found that programmes work better when they facilitate social integration and encourage proactivity. A buddy does both: they are a low-cost target for proactive behaviour and a bridge into the informal network. Zhao et al. (2023) found relationship building particularly important for social integration, and positive framing – the habit of treating demands as challenges – predictive across outcomes. A good buddy models both. The practical implication is to give buddies a short written brief: first contact before day one, a weekly call for four weeks, an introduction to three other people, and an explicit invitation to ask 'obvious' questions.", BODY)
add("Buddy programmes also fail in predictable ways. If the buddy is the newcomer's direct manager, status differences suppress questions. If the buddy is overloaded and unnamed, the arrangement exists only on paper. Buffer's own retrospective describes retiring a 45-day bootcamp because it felt like being under a microscope (Miller, 2020) – a reminder that surveillance-style check-ins can damage the belonging they are meant to create. GitLab's handbook therefore asks managers to appoint the buddy as the first pre-start task and to name a backup when the buddy is away (GitLab, n.d.).", BODY)

add("3.2 Cohorts and repeated rituals", H2)
add("A second mechanism is the cohort. Zapier runs live sessions for each group of new hires, uses breakout rooms for small-group conversation, and includes a founders' welcome call so newcomers meet senior people early (Brown, 2020). Carlos and Muralles (2022) deliberately rebuilt both formal and informal socialization when their library moved online, including virtual social events, while noting that a virtual lunch is not equivalent to sharing a table. Their honesty is useful: a ritual's value comes from repeat contact and mutual recognition, not from the calendar invite.", BODY)
add("The research supports that reading. Bauer et al. (2025a) identify social acceptance as central to newcomer adjustment and add well-being as an outcome worth tracking. Bauer et al. (2025b) argue that modern work pulls toward disconnection and individualisation, so connection must be engineered rather than assumed, and they name technology-mediated relationship building as a priority research gap. Somu and Ali (2025), drawing on 608 survey responses, link remote onboarding to organizational citizenship behaviour through psychological contract and psychological ownership – the sense that the company's problems are mine too. That is a plausible mechanism, though the cross-sectional design cannot prove direction.", BODY)
add("A third mechanism is making contribution visible. Automattic's two-week customer support rotation is instructive: every new hire, regardless of role, answers real customer questions, learns the tools, and joins a shared newcomer channel (Automattic, n.d.). It is simultaneously knowledge transfer and belonging – the newcomer is not watching the organisation, they are participating in it and can see that their work matters. Zapier likewise describes learning through active practice as one of its four onboarding pillars (Brown, 2020). This is the practical answer to a common failure mode: endless orientation content that never lets the new person contribute.", BODY)
add("Caveats matter. Liu et al. (2024) found retention benefits were larger when programmes were delivered in person and in staggered cohorts. Fully remote firms cannot easily reproduce physical presence, but they can reproduce the staggered cohort: hire in small groups, run the same live sessions for each group, and let cohorts overlap so newcomers meet people a few weeks ahead of them. The evidence does not say that remote rituals are worthless; it says remote programmes must work harder to obtain the social-ingredient effect.", BODY)

add("3.3 What to copy, and what to avoid", H2)
add("A defensible minimum package from these sources is: one named buddy outside the reporting line; one cohort of peers starting within a few weeks; one scheduled live contact with a senior person; one shared task with a visible outcome; and one check-in explicitly about belonging rather than status. Avoid mandatory after-hours socialising, avoid cameras-on rules applied without reason, and avoid treating the buddy as a substitute for the manager. The last point is underscored by Sharma and Stol (2020): support was the largest contributor to onboarding success among software professionals, but support here means accessible help with real work, not a friendly face attached to an unhelpful process.", BODY)

add("3.4 Who benefits most, and who is missed", H2)
add("Remote onboarding research tends to speak about 'newcomers' as if they were interchangeable, but the studies suggest otherwise. Myers et al. (2025) found that early-career workers reported more disappointments than mid-career hires when they started remotely, and that these disappointments sometimes became psychological-contract breaches and early exits. Bauer et al. (2025b) go further, arguing that an ageing workforce changes what connection and adaptability mean during entry. A ritual designed for a graduate hired into their first job – nightly cohort calls, lots of explicit explanation – may feel patronising to a senior engineer who joined with twenty years of remote experience.", BODY)
add("This has two design consequences. Segment the metrics by career stage and role, because a single average can hide a struggling subgroup, as section 5 argues. And offer a choice of social routes: a buddy for direct questions, a cohort for shared discovery, a cross-team pairing for context, and an option to opt out of the most performative rituals. Zapier's small breakout sessions and Buffer's separate role and culture buddies are useful here because they give different kinds of contact rather than one compulsory format (Brown, 2020; Miller, 2020). The evidence does not tell us which subgroup prefers which route; it tells us that one format does not fit every newcomer.", BODY)

# ---------------------------------------------------------------------------
# Section 4
# ---------------------------------------------------------------------------
add("4. Theme B: structured knowledge-transfer scaffolding", H1)
add("If theme A is about people, theme B is about path: how a newcomer moves from 'I can't find it' to 'I can do it without asking'. The evidence here is less glamorous and more consistent than the evidence on rituals. Structured, supported practice beats more information delivered faster.", BODY)

add("4.1 One entry point, staged over time", H2)
add("Frögéli et al. (2023) found supported on-the-job training to be the onboarding strategy with the strongest support in their systematic review. Liu et al. (2024) similarly found that identifying effective task behaviour was one of the three components that strengthened the retention effect. Both findings point away from the 'firehose' model of onboarding – a week of lectures, links and policy documents – and toward a sequence of small, real tasks with feedback.", BODY)
add("GitLab operationalises this as an onboarding issue: a standard template with tasks, owners and a 30-day due date, opened before the start date, with two full weeks reserved for general onboarding and a third for team-specific training (GitLab, n.d.). The work is self-paced and asynchronous by design, so a newcomer can progress without waiting for a meeting, but there is a named place to ask questions. Buffer's revision followed the same logic: centralise ownership in the People team, document equipment, logins, expectations and day-one meetings, then deliberately control timing to avoid overload (Miller, 2020). Automattic stages the first two weeks around a support rotation, then moves into a Universal Onboarding programme with the stated goals of belonging and productivity (Automattic, n.d.).", BODY)
add("Notice the shared design grammar: a single entry point, a time-boxed period, visible progress, and a human who reviews the work. That grammar matches what Rodeghero et al. (2021) asked for after finding that documentation was often missing, outdated or scattered across locations. Their respondents also struggled with development environments, hardware and permissions – the unglamorous prerequisites that block practice. A knowledge-transfer plan that starts with a wiki page but ignores access provisioning has already failed for a remote hire.", BODY)

add("4.2 Shadowing, small tasks and the limits of documents alone", H2)
add("Gupta et al. (2022) provide the clearest caution about over-reliance on technology. In their virtual groups, pre-entry information on its own did not produce the expected adjustment; peer contact mattered, and role conflict was the strongest predictor of later outcomes. Campuzano (2022) reached a similar practical conclusion while moving a health system's orientation online: the process had to be iterative and intentional, and the technology divide had to be addressed explicitly. Alexander (2021) makes the same point in a shorter, practice-facing format.", BODY)
add("The mechanism is that tacit knowledge – how this team actually decides, what 'done' means here, which user complaints are treated as urgent – travels through people, not files. Woodrow and Guest (2020) add a temporal wrinkle: newcomers' psychological contracts change over the first year, so a promise made during onboarding can be reinterpreted later. Clear written expectations reduce, but do not eliminate, that drift. Carlos and Muralles (2022) describe rebuilding formal and informal socialization together, precisely because one without the other leaves the newcomer with information but no context.", BODY)
add("A workable scaffolding pattern, drawn from the case studies, has five steps. Prepare access and equipment before day one. Give one checklist with short tasks and named owners. Pair each task with a small real deliverable that somebody reads. Schedule shadowing of two or three colleagues at work, not just introductions. Review progress at day 14 in writing, so questions can be answered before they become blockers. Zapier's engineering account adds a final element: a first small assigned task in week one and a support rotation that exposes newcomers to real user problems (Brown, 2020).", BODY)
add("Two limits on this pattern. First, almost all of the implementation detail comes from a handful of well-resourced technology companies; a 150-person firm cannot copy a 2,000-page handbook, and should not try. The transferable unit is the mechanism – one entry point, staged tasks, named reviewers – not the artefact. Second, Frögéli et al. (2023) found only five controlled studies, so the confidence interval around 'best practice' is wide. Treat the sequence above as a design hypothesis to test, not a recipe with guaranteed yield.", BODY)

add("4.3 Proactivity is part of the design, not a personality trait", H2)
add("Zhao et al. (2023) found that newcomer proactive behaviours generally improve adjustment, with relationship building especially important for social integration and job-change negotiation the weakest predictor. Liu et al. (2024) found that programmes encouraging proactivity retained more people. These findings matter because remote onboarding is often self-service: the newcomer must seek out information and people. A programme that simply publishes documents and waits is implicitly assuming a highly proactive newcomer. The remedy is to script the proactivity – scheduled question slots, a list of who owns which domain, and an invitation to propose one small improvement in the first month.", BODY)

add("4.4 Four cases, four variations on the same mechanism", H2)
add("Putting the public playbooks side by side makes the underlying pattern easier to see. GitLab emphasises the written record: one handbook, one onboarding issue, two protected weeks, a buddy matched by time zone (GitLab, n.d.). Buffer emphasises role clarity and overload control: a manager plus two distinct buddies, a documented 30/60/90 plan, and reviews at each boundary (Miller, 2020). Zapier emphasises cohort energy and automation: live sessions, founders' welcome, a buddy matched by a workflow, and a month-long ramp (Brown, 2020). Automattic emphasises shared practice: every new hire does two weeks of customer support, then a belonging-oriented programme (Automattic, n.d.).", BODY)
add("All four solve the same three engineering problems – where do I start, who do I ask, and how do I know I am making progress? – with different local materials. That is why copying a single artefact rarely works. A company without a culture of writing cannot adopt GitLab's handbook in a quarter, but it can adopt the rule that every onboarding task has one owner and one due date. A company without Zapier's automation staff cannot match buddies with a workflow, but it can ask a manager to name a buddy before the start date. The transferable elements are the function, not the tool. The Arc Remote Career Summit panel makes the same point from three company perspectives: onboarding starts during hiring, text-first communication is the default, and buddies often come from outside the immediate team (Arc Team, 2020).", BODY)

# ---------------------------------------------------------------------------
# Section 5
# ---------------------------------------------------------------------------
flow.append(PageBreak())
add("5. Theme C: measurement of first-90-day outcomes", H1)
add("Most onboarding programmes are measured by completion: did the new hire finish the checklist? That is an activity metric, not an outcome. The sources in this review point to a different question: by day 90, is this person clear on their role, able to do the work, connected to people, and still intending to stay?", BODY)

add("5.1 What the literature says to measure", H2)
add("The three proximal indicators – role clarity, task mastery and social acceptance – recur from Bauer et al. (2025a) through Karlsson et al. (2025). They are attractive because they can be asked directly in a short pulse survey and tracked weekly, as Karlsson et al. did. They also predict more distant outcomes: meta-analytic work links them to satisfaction, commitment, performance and turnover intentions (Bauer et al., 2025a). Liu et al. (2024) adds retention itself as the downstream outcome, and finds that programmes with social-integration components retain better.", BODY)
add("Two further signals are worth adding. The first is psychological-contract fulfilment: do new hires feel that what was described to them matches what they got? Woodrow and Guest (2020) show that perceived breach changes the trajectory of adjustment over the first year, and Myers et al. (2025) observed the same in remote hires. The second is early contribution: has the newcomer shipped, closed or published something real? Automattic's support rotation and Zapier's small first task are built around this idea (Automattic, n.d.; Brown, 2020). Contribution is a behavioural check that complements self-report.", BODY)
add("Somu and Ali (2025) would add psychological ownership and citizenship behaviour as later indicators, but their cross-sectional survey cannot show that onboarding caused them. Treat these as exploratory metrics, not targets. The same caution applies to attrition: first-year turnover is influenced by pay, management, market conditions and role design, so an onboarding programme should not be credited or blamed for it without comparison data.", BODY)

add("5.2 A 30/60/90 measurement rhythm", H2)
add("Practitioner sources converge on 30/60/90 checkpoints. Buffer documents expectations for each period and holds a review at every boundary with the manager and buddies (Miller, 2020). GitLab's onboarding issue has a 30-day deadline and is automatically closed at 60 days if still open, which is a crude but visible signal that something is stuck (GitLab, n.d.). Zapier's buddy checks in through the first month, and its engineering programme uses a two-month in-person or virtual intensive as a capstone (Brown, 2020). These are not rigorous evaluations; they are operating rhythms that make problems visible early.", BODY)
add("A minimal measurement set for a remote-first firm could be five items at day 14, 30, 60 and 90: (1) 'I know what is expected of me' (role clarity); (2) 'I can do my main tasks without help' (task mastery); (3) 'I have at least three people I can ask for help' (social acceptance); (4) 'What was described to me matches what I found' (contract fulfilment); and (5) one behavioural line – a shipped change, closed customer ticket or documented decision. Add 'I intend to be here in six months' at day 90 if you want an intention measure, but do not confuse it with actual retention.", BODY)
add("Three rules make the data usable. Keep the questions identical across cohorts so that changes can be compared. Publish the results to the people who own the process, not only to HR. And segment by starter cohort and role, because a single average hides the early-career group that Myers et al. (2025) found to be most vulnerable. If a cohort's social-acceptance score drops while task mastery rises, that is a belonging problem with competent employees – exactly the pattern that is easiest to miss in a completion-only dashboard.", BODY)
add("Campuzano (2022) offers a final practical note: virtual onboarding is iterative. Measurement is what makes iteration possible. Without it, each new cohort is an uncontrolled experiment and each policy change is an argument rather than a test.", BODY)

add("5.3 Three ways measurement misleads", H2)
add("The first trap is confusing the average with the individual. A programme can raise role clarity for most hires while leaving a small group of early-career remote starters disconnected – exactly the pattern Myers et al. (2025) describe. Report distributions or subgroup counts, not only a mean. The second trap is treating a survey score as proof of performance. Task mastery measured by a question is a perception; it should be checked against a shipped change, a closed ticket or a reviewed decision. This is the gap between what Karlsson et al. (2025) measured over five weeks and what a manager needs to know at day 90.", BODY)
add("The third trap is attributing retention to onboarding. Liu et al. (2024) found a retention effect across field experiments, but their programmes often included in-person and staggered elements that a fully remote firm cannot copy. Woodrow and Guest (2020) show that later events can rewrite the newcomer's psychological contract, so a good start does not guarantee a good first year. A defensible internal evaluation compares cohorts that started under different versions of the programme, keeps the questions constant, and treats attrition as a slow-moving outcome to be interpreted alongside the early indicators rather than on its own.", BODY)

# ---------------------------------------------------------------------------
# Section 6
# ---------------------------------------------------------------------------
flow.append(PageBreak())
add("6. Putting the three themes together", H1)
add("Read as a sequence, the evidence suggests a simple operating model. Before day one, fix the prerequisites: equipment, accounts, a named buddy, a start-date cohort, and one honest preview of the role. Weeks one and two belong to scaffolding: a single checklist with staged real tasks, shadowing, and a first small deliverable. Social rituals should be attached to that work rather than bolted on – the buddy reviews the first task, the cohort shares what it learned, and a senior person asks about the work rather than telling a company story.", BODY)
add("Days 30 to 60 are for widening the network and increasing autonomy: a second reviewer from another team, a cross-team contribution, and an explicit check on whether the original promises still match reality. By day 90 the question changes from 'are they settled?' to 'what did we learn?': compare the five metrics against the previous cohort, identify which step produced the biggest movement, and change one thing. This is deliberately modest. The literature does not support a universal 90-day package; it supports a cycle of design, measurement and revision.", BODY)
add("For a founder with limited time, the highest-leverage single change is usually to name a buddy outside the reporting line and give that buddy a two-week brief. It addresses asking-for-help, social acceptance and proactivity at once, and it costs hours rather than budget. The second is to put every onboarding task in one place with an owner and a date, because scattered documentation was one of the clearest complaints in the developer survey (Rodeghero et al., 2021). The third is to ask five identical questions at day 30 and day 90. Everything else can wait until the data says otherwise.", BODY)

flow.append(PageBreak())
add("7. How much confidence to place in this picture", H1)
add("The evidence has real limits. Most remote-onboarding studies were conducted during the 2020–2022 emergency transition, in organisations that had to improvise; deliberately remote firms may differ in selection, seniority and resources. Many samples are small or concentrated in technology, libraries, healthcare and new-graduate programmes, which limits generalisation to a 100–2,000-person remote company. Liu et al. (2024) explicitly found stronger effects for in-person and staggered delivery, so the size of the average effect may not transfer cleanly to fully remote settings.", BODY)
add("Measurement is another weak point. Outcomes are often self-reported, cross-sectional and collected from the same person at the same moment; only a few studies follow newcomers beyond a few months, and fewer still compare cohorts. Practitioner accounts are candid and detailed but uncontrolled, written by companies with unusual resources and a public incentive to look competent. They are best read as implementation examples. The annotated reference list marks each source's design so that a reader can see where strong claims are and where they are not.", BODY)
add("Even with those limits, the direction is consistent across methods: structured practice, an identifiable insider, deliberate social contact, and measurement that separates competence from belonging. Where the studies disagree, it is mostly about magnitude and timing – whether five weeks is long enough to see harm, or whether the effect of weak connection appears only a year later. That disagreement is itself useful: it tells a practitioner to check both early and late.", BODY)
add("A simple rule for weighing the sources: a meta-analysis tells you what tends to work on average; a longitudinal study tells you when an effect appears; a case study tells you how somebody actually implemented it and what went wrong. This review uses all three. Where a case study reports a practice that no peer-reviewed study supports – such as a specific number of buddy calls or a particular automated workflow – the text describes it as a design example, not a finding. That distinction matters because the gap between a plausible mechanism and a proven intervention is exactly where many onboarding programmes lose money.", BODY)

# ---------------------------------------------------------------------------
# Annotated reference list (excluded from body word count)
# ---------------------------------------------------------------------------
flow.append(PageBreak())
add("Annotated reference list", H1, bag=ref_texts)
add("All 16 peer-reviewed entries carry a DOI that was resolved against Crossref before inclusion. Practitioner entries give a stable public URL. Annotations state what each source contributes and where its evidence is weak.", REF, bag=ref_texts)

for s in SOURCES:
    head = "%s  %s" % (s["id"], s["full"])
    if s["doi"]:
        head += "  https://doi.org/" + s["doi"]
    add("<b>%s</b>" % head.replace("&", "&amp;"), REFHEAD, bag=ref_texts)
    add("<b>Type:</b> %s. <b>Theme use:</b> A %s / B %s / C %s. <b>Annotation:</b> %s" %
        (s["kind"], s["A"], s["B"], s["C"], s["note"]), REF, bag=ref_texts)

# ---------------------------------------------------------------------------
# Gaps paragraph — physically the final section of the PDF, max 150 words.
# ---------------------------------------------------------------------------
GAPS = ('Gaps and future research. The field still lacks controlled trials of onboarding interventions delivered inside deliberately remote, non-technology organisations, and almost nothing is known about which buddy, cohort or documentation designs work for non-software roles and mid-career hires. Most studies follow newcomers for weeks, while the clearest social costs appear a year later; longer, multi-cohort designs are needed. Measurement is inconsistent, with self-report dominating and little linkage between early adjustment, actual retention and performance. Researchers should test whether staggered cohorts recover the social benefits that meta-analyses attribute to in-person delivery, compare camera-on and camera-off rituals, and examine how much of the observed effect is proactivity by the newcomer rather than support from the organisation. Practitioners need published, anonymised 90-day datasets with cost data, not more unchecked playbooks.')

add("Gaps and future research", H1, bag=ref_texts)  # heading lives in reference-side bag
gaps_p = add(GAPS, BODY, bag=[])                   # rendered after the reference list
body_texts.append(GAPS)                             # counted as narrative, not references
assert words(GAPS) <= 150, "Gaps paragraph exceeds 150 words: %d" % words(GAPS)

# ---------------------------------------------------------------------------
# Build documents
# ---------------------------------------------------------------------------
def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#6b7787"))
    canvas.drawString(22 * mm, 12 * mm, "Bountix | " + BOUNTY)
    canvas.drawRightString(A4[0] - 22 * mm, 12 * mm, "Page %d" % doc.page)
    canvas.restoreState()


doc = BaseDocTemplate(MAIN_PDF, pagesize=A4, leftMargin=25 * mm, rightMargin=25 * mm,
                      topMargin=20 * mm, bottomMargin=22 * mm,
                      title=TITLE, author="Literature review", subject="Bounty " + BOUNTY)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=footer)])

# Cover gets no footer number; simple approach: one template for all is acceptable,
# cover page number is harmless and remains verifiable.
doc.build(flow)

# ----- One-page synthesis matrix: single table, no merged cells -----
MW, MH = landscape(A4)
m = BaseDocTemplate(MATRIX_PDF, pagesize=landscape(A4), leftMargin=7 * mm, rightMargin=7 * mm,
                    topMargin=7 * mm, bottomMargin=7 * mm, title="Synthesis matrix | " + BOUNTY)
mframe = Frame(m.leftMargin, m.bottomMargin, m.width, m.height, id="matrix")
m.addPageTemplates([PageTemplate(id="matrix", frames=[mframe])])

cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=6.2, leading=7.5,
                      textColor=colors.HexColor("#1c2430"))
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
headc = ParagraphStyle("headc", parent=cell, fontName="Helvetica-Bold", fontSize=6.7,
                       leading=8, textColor=colors.white)

data = [[Paragraph(h, headc) for h in
         ["ID", "Source", "Type / year",
          "A: Social-belonging rituals",
          "B: Knowledge-transfer scaffolding",
          "C: 90-day outcome measurement",
          "What it adds / evidence strength"]]]
for s in SOURCES:
    note = s["note"]
    note = note[:92].rsplit(" ", 1)[0] + "…" if len(note) > 92 else note
    data.append([
        Paragraph(s["id"], cellb),
        Paragraph(s["short"], cell),
        Paragraph(s["kind"].replace("Peer-reviewed / ", "PR / ").replace("Practitioner case / ", "Case / ") + "<br/>" + s["year"], cell),
        Paragraph(s["A"], cell),
        Paragraph(s["B"], cell),
        Paragraph(s["C"], cell),
        Paragraph(note, cell),
    ])

widths = [26, 140, 80, 90, 95, 90, 281]
assert abs(sum(widths) - (MW - 14 * mm)) < 12, sum(widths)
tbl = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
style = [
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12324f")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9fb0bf")),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 1.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef3f7")]),
]
for i, s in enumerate(SOURCES, start=1):
    if s["id"].startswith("C"):
        style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#fdf3e3")))
tbl.setStyle(TableStyle(style))
mtitle = Paragraph("Synthesis matrix — Employee onboarding in fully remote organizations | Bounty " + BOUNTY,
                   ParagraphStyle("mt", fontName="Helvetica-Bold", fontSize=8.6, leading=11,
                                  textColor=colors.HexColor("#12324f"), spaceAfter=3))
m.build([mtitle, tbl])

# ---------------------------------------------------------------------------
# Verification with pypdf
# ---------------------------------------------------------------------------
r = PdfReader(MAIN_PDF)
text_pages = [p.extract_text() or "" for p in r.pages]
full = "\n".join(text_pages)
body_count = words(" ".join(body_texts))
ref_count = words(" ".join(ref_texts))
gap_count = words(GAPS)

norm = lambda s: re.sub(r"\s+", " ", s)
nf = norm(full)
cover_ok = (BOUNTY in nf) and ("Literature Review" in nf) and ("Employee Onboarding Experience Design" in nf)
gap_in_pdf = norm(GAPS)[:90] in nf
matrix_pages = len(PdfReader(MATRIX_PDF).pages)

# Independent pypdf text-based counts: strip repeated footer, then count only
# narrative text (before the annotated reference list) plus the final gaps paragraph.
clean = re.sub(r"Bountix\|" + re.escape(BOUNTY) + r"\s*Page\s*\d+", " ", nf)
clean = re.sub(r"\bPage\s*\d+\b", " ", clean)
i_ref = clean.find("Annotated reference list")
i_gap = clean.rfind("Gaps and future research")
extracted_body = clean[:i_ref] + " " + clean[i_gap:]
extracted_body_count = words(extracted_body)
extracted_gap_count = words(clean[i_gap:]) if i_gap >= 0 else -1
no_spans = len(data) == len(SOURCES) + 1 and all(len(row) == 7 for row in data)

print("MAIN PDF:", MAIN_PDF)
print("MATRIX PDF:", MATRIX_PDF)
print("Main pages:", len(r.pages), "| Matrix pages:", matrix_pages)
print("Body words, internal tally:", body_count)
print("Body words, pypdf extraction:", extracted_body_count)
print("Reference-section words:", ref_count)
print("Gaps words, internal / pypdf:", gap_count, "/", extracted_gap_count)
print("Sources: peer-reviewed =", len([s for s in SOURCES if s["id"].startswith("P")]),
      "| practitioner =", len([s for s in SOURCES if s["id"].startswith("C")]))
print("Cover check:", cover_ok, "| Gaps paragraph present:", gap_in_pdf,
      "| Matrix single table, no merged cells:", no_spans)
assert cover_ok, "Cover missing bounty ID or title"
assert 5000 <= body_count <= 7000, "Internal body word count outside 5,000–7,000"
assert 5000 <= extracted_body_count <= 7000, "pypdf body word count outside 5,000–7,000"
assert gap_count <= 150 and extracted_gap_count <= 150, "Gaps paragraph over 150 words"
assert gap_in_pdf, "Gaps paragraph not found in PDF text"
assert matrix_pages == 1 and no_spans, "Matrix is not a single one-page table"
print("ALL CHECKS PASSED")
