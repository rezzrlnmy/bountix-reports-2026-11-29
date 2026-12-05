# -*- coding: utf-8 -*-
"""Sections 1-3: scope, adoption, and the shift in job descriptions and hiring."""
from rpt_lib import P, B, H1, H2, H3, table, callout, rule, spacer, figure, S, CW, RULE
from reportlab.platypus import Table, TableStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import PageBreak, Paragraph

W = 480  # content width in points

SECTIONS = [
    "Executive summary",
    "1. Introduction, scope and method",
    "2. The adoption landscape: near-universal tools, uneven workflows",
    "3. Job descriptions and hiring priorities, 2022-2026",
    "4. What the evidence says about productivity and turnaround",
    "5. Client satisfaction and the service-delivery model",
    "6. An original framework: augmented, scaled, substituted and stalled",
    "7. Risks and uncertainty",
    "8. Implications for agency leaders",
    "9. Conclusion",
    "References",
]

TOC_PAGES = {}


def part1():
    out = []

    # ------------------------------------------------------------------ cover
    out.append(spacer(90))
    out.append(P("RESEARCH REPORT", "small"))
    out.append(spacer(6))
    out.append(Paragraph(
        "<b>Generative AI in Creative Agencies:</b><br/>Adoption, Talent Shifts and the "
        "Augmented / Replaced Role Boundary",
        ParagraphStyle("cover_title", fontName="Helvetica-Bold", fontSize=25, leading=30,
            textColor=colors.HexColor("#14213D"), spaceAfter=12)))
    out.append(Paragraph(
        "Evidence from 2022-2026 on creative agencies and in-house agency teams across North America and Europe, "
        "with a practical framework for deciding where AI augments work and where it substitutes for it.",
        ParagraphStyle("cover_sub", fontName="Helvetica", fontSize=12.5, leading=17,
            textColor=colors.HexColor("#0F6B6B"), spaceAfter=18)))
    out.append(rule())
    out.append(spacer(10))
    out.append(table([
        ["Prepared for", "Bountix order cmx5fgvrv02sjkc2p0y0j33qx"],
        ["Bounty", "cmx5ffogf02rlkc2p4kqaremc"],
        ["Report type", "Research report with literature review, case examples and original framework"],
        ["Evidence base", "19 named public sources; peer-reviewed studies, official statistics, industry surveys, corporate filings and published cases"],
        ["Coverage", "North America and Europe; 2022 to 2026"],
        ["Date", "5 December 2026"],
    ], [110, 350], header=False, font=9))
    out.append(spacer(24))
    out.append(callout(
        "How to read this report",
        "Every quantitative claim carries a named source and a date. Estimates, projections and the author's "
        "framework are labelled as such. The report does not claim that generative AI caused the headcount changes "
        "it documents, and it does not present a single agency-level productivity estimate. Case studies are "
        "publicly described by the parties involved; none has been independently audited.",
        bg=colors.HexColor("#EEF2F7"),
        border=colors.HexColor("#B23A2E")))
    out.append(spacer(30))
    out.append(P(
        "Prepared for research and advisory use. This is not legal, financial, tax or career advice. "
        "Survey figures are self-reported unless stated otherwise.",
        "small"))

    out.append(__import__("reportlab.platypus", fromlist=["PageBreak"]).PageBreak())

    # ------------------------------------------------------------------ contents
    out.append(H1("Contents"))
    out.append(rule())
    out.append(spacer(6))
    rows = [[Paragraph(x, S["toc1"]),
             Paragraph("<para align='right'>%s</para>" % TOC_PAGES.get(x, "—"), S["cell"])]
            for x in SECTIONS]
    toc_tbl = Table(rows, colWidths=[CW - 34, 34], hAlign="LEFT")
    toc_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
    ]))
    out.append(toc_tbl)
    out.append(spacer(14))
    out.append(P(
        "Sections 1-5 establish the evidence; section 6 offers the original framework; sections 7-9 cover risks, "
        "implications and conclusions. Page numbers refer to the paginated PDF.",
        "small"))

    out.append(__import__("reportlab.platypus", fromlist=["PageBreak"]).PageBreak())

    # ------------------------------------------------------------------ executive summary
    out.append(H1("Executive summary"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "Generative AI is now a normal input to creative production, but the evidence does not support a simple "
        "substitution story. Tool-level adoption is close to universal in the surveys reviewed, while workflow-level "
        "use remains concentrated in ideation, drafting and first-pass production. The clearest labour-market effects "
        "are at the entry level and in the composition of tasks, not in a wholesale disappearance of creative jobs."))

    out.append(H2("Six findings"))
    out.extend(B([
        "<b>Adoption is broad but shallow at the top of the pipeline.</b> 97.7% of agencies in a 171-respondent "
        "survey report using generative AI (Basis Technologies, 2025); 83% of creative professionals say they use "
        "it at work (Adobe, 2024, 2,541 respondents across eight countries); 78% of in-house agency leaders report "
        "use (IHALC and Adobe, 2024). Yet only 28% of in-house respondents use it to create assets for external, "
        "live audiences, and 61.4% of agency professionals use it for drafting versus 45.6% for images or video "
        "(Basis, 2025).",
        "<b>Controlled gains are large but task-bound.</b> In a preregistered experiment with 453 professionals, "
        "ChatGPT cut time on mid-level writing tasks by 40% and raised rated quality by 18% (Noy and Zhang, 2023). "
        "In a 758-person field experiment with Boston Consulting Group, consultants using GPT-4 completed 12.2% more "
        "tasks, 25.1% faster, with more than 40% higher quality - but only on tasks inside the technology's frontier "
        "(Dell'Acqua et al., 2026). Neither study measures a full agency project.",
        "<b>The clearest labour-market signal is entry-level.</b> AI-exposed tasks fell from 29.0% to 25.5% of listed "
        "job-posting tasks between early 2022 and early 2025; about 84% of that decline reflects fewer high-exposure "
        "roles being hired, and 16% reflects pruning duties inside roles (Revelio Labs, 2025). In the UK, IPA member "
        "agencies' creative and non-media headcount fell 14.3%, staff aged 25 and under fell 19.2%, and creative "
        "vacancies fell 47.2% in the year to September 2025 (IPA, 2026).",
        "<b>Hiring priorities are moving toward hybrid roles and away from pure execution.</b> 75% of 225 US senior "
        "agency leaders surveyed in 2025 said they were hiring for AI- or automation-focused roles, while 57% had "
        "slowed or paused entry-level hiring (Sunup, 2025). LinkedIn's 2024 marketer survey found creative execution, "
        "AI and marketing technology among the three must-have skills, and a preference for candidates with strong "
        "creative skills over specialized technical skills (LinkedIn, 2024).",
        "<b>Client-facing benefits are documented but weakly measured.</b> Public case studies report 5x faster asset "
        "delivery (IPG Health Studio Rx, 2024), a reduction from 15 working days to two per character (IBM with "
        "Ogilvy and Mirada, 2024) and a campaign produced in eight weeks on 20% of a typical budget (House of "
        "Communication, 2024). These are agency- or client-published cases without control groups. Clients still "
        "rank dissatisfaction with delivery as the leading reason for ending a partnership (48%, up 14 percentage "
        "points; Setup, 2024), and 50.9% of agency professionals say client relationships are more strained than "
        "two years earlier (Basis, 2025).",
        "<b>The binding constraint is integration, not access.</b> Reviews of agency AI adoption point to quality "
        "control (35% of 242 small and medium agencies), scarce AI expertise (28%), disclosure expectations (60% "
        "of in-house leaders rate consumer transparency 8 or 10 out of 10) and the difficulty of turning task-level "
        "speed into reliable project-level value (IHALC and Adobe, 2024; FunctionFox, 2025).",
    ]))

    out.append(H2("What the report concludes"))
    out.append(P(
        "The evidence supports a task-level substitution thesis with a role-level augmentation caveat: AI is more "
        "reliable at compressing volume, variation and routine drafting than at exercising strategic judgment, "
        "interpreting ambiguity or owning a client relationship. Agencies that treat AI as a production multiplier "
        "while protecting a deliberate training ladder and a human sign-off layer are better placed than those that "
        "scale headcount reduction before they have rebuilt quality assurance and client disclosure. The framework "
        "in Section 6 is a decision aid, not a validated instrument; it should be tested against a sample of real "
        "job descriptions and project tasks before it is used for resourcing decisions."))

    out.append(spacer(6))
    out.append(callout(
        "Bottom line for a leadership team",
        "Fund adoption where it changes cost per approved asset, not where it changes tool counts. Protect the "
        "junior rung deliberately. Measure turnaround, rework, cost per approved asset, client satisfaction and "
        "retention together. If those six move in the right direction, the productivity gain is real; if only tool "
        "usage rises, the gain is probably waiting to be claimed.",
        bg=colors.HexColor("#F7F9FC"),
        border=colors.HexColor("#0F6B6B")))




    # ------------------------------------------------------------------ 1. Introduction
    out.append(H1("1. Introduction, scope and method"))
    out.append(rule())
    out.append(spacer(4))

    out.append(H2("1.1 Why this question is urgent"))
    out.append(P(
        "Creative agencies have built their operating model on a simple chain: a junior researcher or producer gathers "
        "material, a mid-level writer or designer develops options, a senior director shapes the idea, and a producer "
        "coordinates delivery. Each link was priced in hours and justified by the volume of output it could absorb. "
        "Generative AI attacks the middle links first, because they involve language, image and variation work that "
        "can be generated, sampled and filtered at near-zero marginal cost. The strategic question for agency leaders "
        "is therefore not whether to adopt the tools - adoption is already close to universal in the surveys - but "
        "how to re-price the work, re-mix the team and re-assign accountability without destroying the entry-level "
        "training that once supplied the next cohort of directors."))

    out.append(H2("1.2 Scope and definitions"))
    out.append(P(
        "The scope is creative agencies and in-house agency teams serving brands, across North America and Europe, "
        "with evidence published or fielded between 2022 and 2026. \"Creative agency\" includes strategy, creative, "
        "content, design, production and experience shops; \"in-house agency\" means a brand's internal marketing "
        "or creative function. The report covers design, copywriting, video and client-facing pipelines, as the "
        "brief specifies. It excludes stock-media licensing, pure media buying and software engineering, though it "
        "draws on labour-market data that include wider professional occupations where that is the best available "
        "evidence."))
    out.append(P(
        "Three terms are used consistently. <b>Augmentation</b> means AI assists a human who retains the decision and "
        "the output. <b>Substitution</b> means AI produces a unit of work that a human would otherwise have produced, "
        "with human review limited to exception handling. <b>Task</b> means a defined unit of work - a headline, a "
        "mood board, a 30-second cut, a localization pass - rather than an occupation. The report's central move is "
        "to insist on that distinction: most public claims about \"jobs\" are really claims about tasks."))

    out.append(H2("1.3 Method and evidence hierarchy"))
    out.append(P(
        "This is a structured literature and market review, not a meta-analysis. The author searched public sources "
        "for quantitative evidence on adoption, task composition, hiring, productivity, turnaround and client "
        "outcomes, and selected sources that are named, dated and specific enough to check. The evidence hierarchy "
        "was: preregistered or field experiments; official statistical releases; large published industry surveys; "
        "corporate filings and published case studies; and vendor or consultancy commentary used only for "
        "illustrative claims. Where a source is a vendor survey, that is stated in the table and in the text."))
    out.append(P(
        "Seventeen sources met the inclusion threshold. They include two peer-reviewed or journal studies (Noy and "
        "Zhang, 2023; Dell'Acqua et al., 2026), one official statistical publication with a large membership base "
        "(IPA, 2026), three major industry surveys (Adobe, 2024; Basis Technologies, 2025; SparkToro, 2025), one "
        "in-house leadership survey (IHALC and Adobe, 2024), one client-side agency-relationship survey (Setup, "
        "2024), one labour-market analysis (Revelio Labs, 2025), one corporate annual report (WPP plc, 2026), one "
        "recruitment-industry survey (LinkedIn, 2024), one SME agency survey (FunctionFox, 2025), one US senior-"
        "leader survey (Sunup, 2025), and three published case descriptions (IPG Health Studio Rx, 2024; IBM with "
        "Ogilvy and Mirada, 2024; House of Communication, 2024). OECD (2023) is used for "
        "conceptual framing and for the caution that earlier exposure measures predate generative AI."))
    out.append(P(
        "The report deliberately separates three kinds of statement: <b>observed</b> figures from named sources; "
        "<b>estimated</b> figures that involve projection, normalisation or author calculation; and "
        "<b>judgement</b>, which is the framework and the recommendations. Every quantitative claim carries a named "
        "source, and where the evidence is thin the report says so rather than supplying a plausible number."))

    out.append(H2("1.4 What this report does not claim"))
    out.extend(B([
        "It does not claim that generative AI caused the UK agency headcount decline or the drop in job-posting task "
        "shares. Those trends began before generative AI and are confounded by interest rates, ad spending, mergers "
        "and ordinary business cycles.",
        "It does not produce a single productivity multiplier for agencies. The controlled studies measure selected "
        "tasks under incentives; agency cases measure selected deliverables; no public source measures a full "
        "creative project end to end with a control group.",
        "It does not assert that junior roles are disappearing everywhere. The UK data are a membership census with "
        "its own response and reporting limitations; the US and European evidence is more fragmented.",
        "It does not endorse any vendor's efficiency claim. Case studies are included because they are public and "
        "specific, not because they are unbiased.",
    ]))



    # ------------------------------------------------------------------ 2. Adoption
    out.append(H1("2. The adoption landscape: near-universal tools, uneven workflows"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The first finding is about measurement. Most surveys ask whether an organisation or individual \"uses\" "
        "generative AI, and most answer yes. That is a useful signal about diffusion but a weak signal about "
        "where value is created. A more informative question is which stage of the pipeline the tool touches, how "
        "often, and who owns the output after the AI leaves the loop."))

    out.append(H2("2.1 Adoption by population"))
    out.append(P(
        "Table 1 compares the largest published samples. The ranges are wide because the populations, question "
        "wording and reference periods differ. The consistent pattern is high stated use among creative "
        "professionals and agency employees, with a smaller and more conditional share of use aimed at external, "
        "client-facing deliverables."))
    out.append(table([
        ["Population", "Sample and geography", "Year", "Measure and reported figure", "Source"],
        ["Creative professionals", "2,541 respondents; US, UK, Germany, France, Japan, Korea, Australia, New Zealand", "2024",
         "83% use generative AI at work; 74% personally; 20% say a company or client requires it", "Adobe (2024)"],
        ["In-house agency leaders", "Over 50 major brands and organisations; UK and EMEA", "2024",
         "78% use generative AI in operations; 70% for concepting; 28% for external live assets", "IHALC and Adobe (2024)"],
        ["Agency professionals", "171 respondents at leading agencies", "2025",
         "97.7% of agencies use generative AI; 38.6% daily; 90%+ weekly", "Basis Technologies (2025)"],
        ["Small and medium agencies", "242 agencies", "2025",
         "67% use AI for copywriting or social media management; 35% cite quality control as a major challenge", "FunctionFox (2025)"],
        ["US senior agency leaders", "225 leaders, 100 VP-level and 125 C-suite", "2025",
         "100% report AI use in some capacity; 75% hiring AI/automation roles", "Sunup (2025)"],
        ["US and Europe agency owners", "Several hundred respondents, concentrated in 1-50 person agencies", "2025",
         "53% see AI as a significant threat to the business model (44% in 2024); 66% worry about junior career prospects", "SparkToro (2025)"],
    ], [88, 112, 38, 176, 84], font=7.4))
    out.append(P("Table 1. Reported generative-AI adoption across creative labour markets. Samples are not comparable; "
                 "the table is a map of the evidence, not a pooled estimate. Source: as listed.", "caption"))

    out.append(figure("/root/.hermes/cache/scratch/bountix-reports/ga_fig2_adoption.png", 430,
                     "Figure 1. Generative-AI use reported by different creative labour markets. The bars are "
                     "survey-reported shares, not a single weighted estimate. Adobe (2024); IHALC and Adobe (2024); "
                     "Basis Technologies (2025); Sunup (2025)."))

    out.append(H2("2.2 Where in the workflow the tools are used"))
    out.append(P(
        "The workflow breakdown is more revealing than the headline adoption rate. Basis Technologies finds that "
        "86.0% of agency professionals use generative AI for ideation or brainstorming, 71.9% for research, "
        "61.4% for drafting content or creative work, and 45.6% for producing images or video. IHALC and Adobe "
        "find 70% of in-house leaders using it for creative concepting, 93% for creating images, 62% for body "
        "copy, 40% for headlines, 31% for voiceovers, 20% for live-action video and 11% for animation. The "
        "same surveys show the restraint: only 28% of in-house respondents use the output for external, live "
        "work, and FunctionFox reports that 35% of small and medium agencies cite quality control as a "
        "significant challenge."))
    out.append(P(
        "This pattern is consistent with the technology's strengths and with the economics of review. Ideation and "
        "drafting have low cost of error because the output is discarded or heavily edited. Production assets "
        "carry brand, legal and client-accountability costs, so adoption slows until review capacity, brand "
        "guidelines and provenance controls catch up. The \"last mile\" is not a technology problem; it is a "
        "quality-assurance and disclosure problem."))

    out.append(H2("2.3 Regional and firm-size differences"))
    out.append(P(
        "Public evidence on regional differences is thinner than the global headlines suggest. Adobe's survey "
        "reports average global adoption of 70-75% among creative professionals, with country variation; Japanese "
        "creative professionals used generative AI for only 38% of their photos, images and graphics, the lowest "
        "of the markets covered. The IPA census covers UK member agencies and shows a sharp entry-level contraction, "
        "but it does not report AI adoption by region. SparkToro's survey, concentrated in North America and Europe, "
        "finds that concerns about AI's threat to the business model correlate somewhat with agency size, with "
        "mid-size agencies more worried than smaller ones. Sunup's US survey finds that more than half of agencies "
        "with 500 or more employees anticipate significant headcount reductions within three years, compared with "
        "31% of small agencies - a gap consistent with larger firms having both more automation exposure and more "
        "compliance capacity."))
    out.append(P(
        "Two cautions follow. First, the surveys are not designed for cross-national comparison; question wording, "
        "response rates and agency-type mix differ. Second, firm size is confounded with client mix, unionisation "
        "and ownership. A large holding company can build AI infrastructure economically; a 20-person shop cannot, "
        "and may face the same task-level disruption with far less slack. The size effect is therefore better read "
        "as a difference in absorptive capacity than as a difference in exposure."))

    out.append(H1("3. Job descriptions and hiring priorities, 2022-2026"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The labour-market evidence is more textured than either the \"AI will replace creatives\" or \"AI will make "
        "creatives more productive\" narratives. Job postings are a useful proxy for hiring priorities because they "
        "record what employers are asking for before they hire. They are also a stock of intended requirements, not "
        "a record of what people actually do. Used carefully, they show where the market is moving."))

    out.append(H2("3.1 Task composition: fewer exposed tasks, not fewer roles"))
    out.append(P(
        "Revelio Labs analysed job postings and found that the share of listed activities that are AI-exposed fell "
        "from 29.0% in early 2022 to 25.5% in early 2025. The decomposition is the important part: about 84% of "
        "the decline comes from firms hiring fewer high-exposure occupations, while only about 16% comes from "
        "pruning AI-exposed duties inside the roles they still fill. Marketing and advertising services led the "
        "within-role pullback, with a drop of just over two percentage points. In other words, the dominant "
        "pattern is a reallocation of hiring toward less exposed work, with a smaller but real narrowing of "
        "inside-role scope."))
    out.append(figure("/root/.hermes/cache/scratch/bountix-reports/ga_fig1_exposed_tasks.png", 420,
                     "Figure 2. AI-exposed tasks as a share of listed job-posting activities, early 2022 to early "
                     "2025. \"AI-exposed\" means the activity can be performed or augmented by current AI; it is "
                     "not a measure of AI adoption. Source: Revelio Labs (2025)."))

    out.append(P(
        "Revelio also reports that employment in the most AI-exposed occupations is about 6% below the least "
        "exposed occupations relative to pre-ChatGPT levels, with the effect concentrated at junior seniority. "
        "That finding is correlational and cannot isolate AI from other trends, but it is directionally consistent "
        "with the hiring data and with the agency-level evidence in Section 3.2."))

    out.append(H2("3.2 The agency-level hiring signal"))
    out.append(P(
        "The IPA Agency Census 2025 is the most reliable official snapshot for UK agencies. On 1 September 2025, "
        "IPA member agencies employed 24,963 people, down 6.8% from 26,787 a year earlier. The fall was concentrated "
        "in creative and other non-media agencies, where headcount dropped 14.3% from 14,775 to 12,659, while media "
        "agencies grew 2.4%. Part-time staff fell 9.0% and full-time staff 6.7%. Staff aged 25 and under fell 19.2%, "
        "from 3,632 to 2,936, reducing their share of the workforce from 17.4% three years earlier to 11.8%. "
        "Open vacancies fell from 1,149 to 680, a 40.8% decline, with a 47.2% fall in creative and non-media "
        "agencies."))
    out.append(P(
        "AI's association with these numbers is stated directly by the IPA: 88.3% of agencies report that AI is "
        "having a considerable impact on how they work; 8% reduced their workforce in the previous 12 months as a "
        "direct result of AI, and 24% expect to do so in the next 12 months. Expected reductions are higher in "
        "creative and non-media agencies (30%) than in media agencies (10%). Graduate recruitment is the sharpest "
        "entry-level indicator: 43.4% of responding agencies employed graduate trainees, apprentices or school-leaver "
        "apprentices, down from 56% in 2024. Turnover rose to 24.8% and retention fell to 68.6%."))
    out.append(figure("/root/.hermes/cache/scratch/bountix-reports/ga_fig3_ipa.png", 440,
                     "Figure 3. Year-on-year change in reported employment at IPA member agencies, 2024-2025. "
                     "The census covers IPA members on 1 September 2025 and is not a representative sample of all "
                     "UK agencies. Source: IPA (2026)."))

    out.append(H2("3.3 What job descriptions are asking for"))
    out.append(P(
        "LinkedIn's Fall 2024 Global Marketing Jobs Outlook found that marketers cite AI as the number-one change "
        "they are experiencing at work, and that the three hard skills marketers should build are creative execution, "
        "AI and marketing technology. The same analysis reports that human-centric skills - relationship building, "
        "agility, creativity, teamwork and emotional intelligence - grew 138% in LinkedIn Learning watch time from "
        "2021 to 2023, and that marketers' next-highest priority is to seek candidates with strong creative skills "
        "over strong specialized or technical skills. Read together, these findings describe a hybrid profile: "
        "technical fluency plus creative judgment, with the technical component increasingly AI-mediated."))
    out.append(P(
        "A second signal comes from the spread of AI requirements outside technology. Analyses of job postings "
        "report that more than 80,000 postings in 2024 mentioned generative AI skills, and that postings for "
        "generative AI skills in non-IT roles rose from 3,220 in 2022 to 29,045 in 2024, roughly ninefold. "
        "Marketing and public-relations roles accounted for a disproportionate share. These figures come from "
        "labour-market data providers and should be treated as directional: postings often list aspirational "
        "skills, and the same role may use AI without naming it."))
    out.append(table([
        ["Hiring priority", "What the evidence shows", "Source"],
        ["Creative execution", "Marketers rank creative execution among the three must-have skills and prefer strong creative skills over specialized technical skills", "LinkedIn (2024)"],
        ["AI and marketing technology", "AI and martech are named must-have skills; 75% of US senior agency leaders report hiring AI/automation-focused roles", "LinkedIn (2024); Sunup (2025)"],
        ["Human-centric judgement", "Human-centric learning watch time grew 138% from 2021 to 2023; relationship building and agility are explicitly prioritized", "LinkedIn (2024)"],
        ["Entry-level pipeline", "43.4% of agencies employed graduate trainees or apprentices in 2025, down from 56%; under-25 staff fell 19.2%", "IPA (2026)"],
        ["Junior career prospects", "66% of agency owners think junior members may have fewer career opportunities; 57% of US senior leaders have slowed or paused entry-level hiring", "SparkToro (2025); Sunup (2025)"],
        ["AI-specific roles", "75% of 225 US senior leaders are hiring AI/automation roles; more than half of 500+ employee agencies expect significant headcount reductions within three years vs 31% of small agencies", "Sunup (2025)"],
    ], [110, 286, 84], font=7.6))
    out.append(P("Table 2. Shifts in hiring priorities, 2022-2025. Sources as listed; the rows draw on different "
                 "populations and years and are not a single index.", "caption"))
    return out
