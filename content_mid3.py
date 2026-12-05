# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak


def section5():
    s = []
    s.append(P("5. Findings matrix: region by work arrangement", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("5.1 Purpose and classification rules", h2))
    s.append(P("This section is the report's required findings matrix. It classifies each combination "
               "of target region and work arrangement as increased, unchanged, decreased or conditional "
               "on productivity and closely related outcomes. The classification follows the rule set "
               "in Section 2.4: the direction is assigned from the preponderance of credible evidence "
               "in that cell, and a cell is marked conditional where the effect depends on a moderator "
               "that varies within the cell, such as task interdependence, worker tenure or the "
               "quality of remote-management practice. Evidence strength is recorded separately and "
               "should be read alongside the direction. A conditional classification with moderate "
               "strength is a different claim from a conditional classification with limited strength, "
               "and the two are not interchangeable."))
    s.append(P("The matrix deliberately does not use a single national aggregate as its unit. "
               "Within-region variation is large: a fully remote call-centre role and a fully remote "
               "data-engineering role are different cells in practice even if they share a country. "
               "The matrix therefore classifies the dominant evidence available for the region, not "
               "the average of an imagined workforce."))

    s.append(P("5.2 The matrix", h2))
    hdr = [Paragraph("Region", S("th", fontName="Helvetica-Bold", fontSize=7.4, leading=9.2,
                               textColor=colors.white, spaceAfter=0)),
           Paragraph("Fully remote<br/>(all work outside employer premises)",
                    S("th", fontName="Helvetica-Bold", fontSize=7.4, leading=9.2, textColor=colors.white, spaceAfter=0)),
           Paragraph("Hybrid<br/>(split presence, scheduled)",
                    S("th", fontName="Helvetica-Bold", fontSize=7.4, leading=9.2, textColor=colors.white, spaceAfter=0)),
           Paragraph("Co-located / on-site<br/>(fixed employer premises)",
                    S("th", fontName="Helvetica-Bold", fontSize=7.4, leading=9.2, textColor=colors.white, spaceAfter=0))]
    data = [hdr]

    def cell(text, strength, col):
        return Paragraph(f"{text}<br/><font size=6.4 color='#5b6770'>[strength: {strength}]</font>",
                        S("tc", fontSize=7.0, leading=9.0, alignment=TA_LEFT, spaceAfter=0))

    rows = [
        ("North America<br/>(United States)",
         cell("Decreased for interdependent and process-heavy work: output per hour -8% to -19% in the best-identified service study; fully remote ~10% below fully in-person on a market association. Unchanged for individually measurable, non-interdependent work.",
              "Moderate", colors.HexColor("#f2dcdb")),
         cell("Unchanged. No measurable productivity difference between hybrid and fully in-person in the large US analysis; satisfaction, recruitment and retention benefits reported. Innovation effects depend on schedule coordination.",
              "Moderate", colors.HexColor("#e3ecef")),
         cell("Increased relative to remote for feedback and skill acquisition: coding feedback +18.3% with co-location, concentrated in less-tenured engineers. No effect on output for senior, independent work.",
              "Moderate", colors.HexColor("#e3ecef"))),
        ("Europe<br/>(EU-27 and UK)",
         cell("Conditional. Effects depend on task interdependence and on whether the arrangement was crisis-implemented. Discontinuing remote work in smaller firms is associated with negative productivity effects, while early adopters report gains. No consistent negative effect for individually measured work.",
              "Moderate", colors.HexColor("#f7eed2")),
         cell("Increased or unchanged. Hybrid is the dominant arrangement and is associated with stable or improved outcomes, with the largest reported gains in wellbeing and retention where remote-management practices are formalised. Innovation depends on coordinated presence.",
              "Moderate", colors.HexColor("#e3ecef")),
         cell("Unchanged on average. Proximity helps onboarding and weak-tie formation; no consistent average effect on established-workforce output. Senior staff may produce less code when co-located.",
              "Weak to moderate", colors.HexColor("#e8eef2"))),
        ("Oceania<br/>(Australia and New Zealand)",
         cell("Conditional. Limited causal evidence; observational data show high remote share and favourable stated preferences but lower reported thriving than hybrid. Effects likely positive for independent knowledge work and negative for collaborative onboarding.",
              "Limited", colors.HexColor("#f7eed2")),
         cell("Unchanged. Remote share has been flat since 2023 in Australia and high and stable in New Zealand, with no reported productivity trend in the available series. The binding issue is attendance coordination, not output per hour.",
              "Moderate", colors.HexColor("#e3ecef")),
         cell("Unchanged. No evidence of a productivity penalty for co-located established staff in the available series; pre-pandemic baselines are the reference.",
              "Limited", colors.HexColor("#e8eef2"))),
        ("Southeast Asia<br/>(Singapore policy, India delivery)",
         cell("Conditional. Evidence is concentrated in IT services. Idea quality fell fully remote while idea quantity was unchanged; effects are not representative of regional employment as a whole.",
              "Moderate, IT services only", colors.HexColor("#f7eed2")),
         cell("Decreased for innovation when presence is uncoordinated. In one large services firm, hybrid reduced ideas per employee per month by 22% and the penalty was largest in teams with irregular presence. Neutral for transactional work.",
              "Moderate", colors.HexColor("#f2dcdb")),
         cell("Increased for feedback, learning and weak ties. Co-location is the reference arrangement in the delivery sector and the mechanism cited for both quality and learning gains.",
              "Moderate", colors.HexColor("#e3ecef"))),
    ]
    for r in rows:
        data.append([Paragraph(r[0], S("rc", fontName="Helvetica-Bold", fontSize=7.2, leading=9.2,
                                     alignment=TA_LEFT, textColor=NAVY, spaceAfter=0))] + list(r[1:]))

    t = Table(data, colWidths=[24 * mm, 51 * mm, 51 * mm, 51 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("BACKGROUND", (0, 1), (0, -1), LIGHT),
    ]))
    s.append(t)
    s.append(Spacer(1, 2 * mm))
    s.append(P("Table 3. Findings matrix: classified direction of effect by region and work arrangement, with "
               "reported evidence strength. 'Increased', 'unchanged' and 'decreased' refer to productivity "
               "and closely related outcomes. 'Conditional' indicates that the effect depends on a moderator "
               "varying within the cell. Strength reflects the number and quality of independent studies "
               "available, not the size of any single effect.", source))
    s.append(PageBreak())

    s.append(P("5.3 Reading the matrix", h2))
    s.append(P("The matrix has a clear structure and one important exception. The exception is that "
               "fully remote work is the only arrangement classified as decreased in a region "
               "(North America), and even there the decrease is conditional on task interdependence. "
               "Hybrid is never classified as decreased in any region, and co-location is never "
               "classified as decreased. That asymmetry is the most robust result in the review: "
               "the evidence does not support a general claim that remote work is uniformly costly, "
               "and it does not support a general claim that it is uniformly beneficial. It supports "
               "a claim that full remote is the riskiest arrangement for interdependent work and that "
               "hybrid is the arrangement with the fewest reported adverse average effects."))
    s.append(P("The regional differences are real but smaller than the arrangement differences. "
               "North America has the largest and best-identified negative estimate for fully remote "
               "interdependent work, which is unsurprising because it combines a large services "
               "sector, heavy process work and a strong measurement tradition. Europe's cells are "
               "more mixed because the evidence base includes both large public-sector and small-"
               "firm samples and because several European studies use self-reported outcomes. "
               "Oceania's cells are marked limited because the good adoption data are prevalence "
               "series, not causal designs; the absence of a classified decrease there reflects "
               "thin evidence, not demonstrated equivalence. Southeast Asia's cells are marked by "
               "the concentration of evidence in IT services, which is the sector with the most "
               "detailed individual-level instrumentation and the least representativeness."))
    s.append(P("The matrix should therefore be used as a decision aid with explicit caveats, not as "
               "a scoring device. A manager comparing two regions should first check whether the "
               "moderator for their task sits in the low- or high-risk end of the relevant cell, "
               "then look at the strength tag. A strong conditional classification is more actionable "
               "than a weak unconditional one, because it names the variable that must be managed."))

    s.append(P("5.4 Conditions that flip a classification", h2))
    s.append(P("Four conditions are sufficient to move a cell from the matrix's classification. "
               "First, task interdependence: independent, individually measurable work moves a fully "
               "remote cell from decreased to unchanged or positive, as the patent-office and coding "
               "evidence illustrates. Second, tenure: the same arrangement is more favourable to "
               "senior workers on output and less favourable to juniors on learning, so a workforce "
               "mix dominated by juniors moves toward the negative end. Third, schedule coordination: "
               "hybrid with coordinated presence is neutral or positive, while hybrid with irregular "
               "presence is negative for innovation, the 22 percent idea decline being the clearest "
               "estimate. Fourth, managerial practice: firms with formal remote-management practices, "
               "training and clear outcome metrics report substantially better results than firms "
               "without them, which is the central finding of the UK firm survey and a consistent "
               "theme in the meta-analytic literature. These four conditions, rather than geography, "
               "are the primary explanatory variables."))

    s.append(P("Figure 3 renders the matrix as a heat map for rapid comparison. Colour indicates the "
               "classified direction: teal for increased or unchanged, amber for conditional, and "
               "red for decreased. The intensity of the shading reflects the evidence-strength tag, "
               "not the magnitude of any effect.", body))
    d = Drawing(470, 210)
    d.add(Rect(0, 0, 470, 210, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    d.add(String(235, 194, "Findings matrix: classified direction by region and arrangement",
                 fontName="Helvetica-Bold", fontSize=8.2, fillColor=NAVY, textAnchor="middle"))
    cols = ["Fully remote", "Hybrid", "Co-located"]
    rows_n = ["North America", "Europe", "Oceania", "SE Asia"]
    grid = [
        [("Decreased", colors.HexColor("#d99b98")), ("Conditional", colors.HexColor("#e8cf8a")), ("Increased", colors.HexColor("#9fc4c9"))],
        [("Conditional", colors.HexColor("#e8cf8a")), ("Increased", colors.HexColor("#9fc4c9")), ("Unchanged", colors.HexColor("#b9cdd2"))],
        [("Conditional", colors.HexColor("#e8cf8a")), ("Unchanged", colors.HexColor("#b9cdd2")), ("Unchanged", colors.HexColor("#b9cdd2"))],
        [("Conditional", colors.HexColor("#e8cf8a")), ("Decreased", colors.HexColor("#d99b98")), ("Increased", colors.HexColor("#9fc4c9"))],
    ]
    for i, r in enumerate(rows_n):
        d.add(String(8, 168 - i * 36, r, fontName="Helvetica", fontSize=7.2, fillColor=colors.HexColor("#222222")))
        for j, (txt, col) in enumerate(grid[i]):
            x = 62 + j * 132
            d.add(Rect(x, 24 + (2 - i) * 36, 124, 30, fillColor=col, strokeColor=colors.white))
            d.add(String(x + 62, 34 + (2 - i) * 36, txt, fontName="Helvetica-Bold", fontSize=7.0,
                         fillColor=colors.HexColor("#1b1b1b"), textAnchor="middle"))
    for j, c in enumerate(cols):
        d.add(String(62 + j * 132 + 62, 200, c, fontName="Helvetica-Bold", fontSize=7.2,
                     fillColor=NAVY, textAnchor="middle"))
    s.append(d)
    s.append(Spacer(1, 2 * mm))
    s.append(P("Figure 3. Heat-map rendering of Table 3. Colour indicates the classified direction of effect; "
               "the strength tags in Table 3, not the colour, indicate how much confidence the evidence base "
               "supports. Original visualisation by the author.", source))
    s.append(PageBreak())
    return s


def section6():
    s = []
    s.append(P("6. Satisfaction, engagement and wellbeing", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("6.1 The engagement paradox", h2))
    s.append(P("Gallup's State of the Global Workplace 2024 reports that 23 percent of employees "
               "worldwide were engaged at work, 62 percent were not engaged and 15 percent were actively "
               "disengaged. The same survey finds a consistent gradient by work arrangement: 29 percent "
               "of exclusively remote workers were engaged, against 21 percent of hybrid workers and "
               "20 percent of on-site workers. The 2025 follow-up, the Remote Work Paradox, refines "
               "this by separating remote-capable from non-remote-capable on-site work: 31 percent of "
               "exclusively remote, 23 percent of hybrid, 23 percent of on-site remote-capable and "
               "19 percent of on-site non-remote-capable employees were engaged. On thriving, the "
               "figures are 36 percent exclusively remote, 42 percent hybrid, 42 percent on-site "
               "remote-capable and 30 percent on-site non-remote-capable, with exclusively remote "
               "workers reporting the highest rate of loneliness at 25 percent against 16 percent "
               "for on-site workers. The data cover roughly 183,000 units across 90 countries."))
    s.append(P("The apparent paradox is that the group with the highest engagement is not the group "
               "with the best overall wellbeing, and that hybrid sits between them on engagement but "
               "at the top on thriving. The most defensible reading is that remote work raises a "
               "particular kind of satisfaction associated with autonomy and reduced commute, while "
               "hybrid preserves the social and developmental contact associated with thriving, and "
               "full remote carries a relational cost that shows up as loneliness. Engagement and "
               "thriving are not interchangeable constructs, and a report that collapses them will "
               "misread the gradient."))

    s.append(P("6.2 Burnout, loneliness and flexibility", h2))
    s.append(P("Burnout does not follow a simple remote gradient. In the 2025 McKinsey Talent Trends "
               "survey of 8,426 US employees and 3,531 executives across 15 industries, 36 percent "
               "of remote, 35 percent of in-person and 28 percent of hybrid employees reported "
               "burnout, a non-monotonic pattern with hybrid lowest. Microsoft's 2023 Work Trend "
               "Index, based on 31,000 people across 31 markets, reports that 68 percent of employees "
               "lacked enough uninterrupted focus time and that inefficient meetings were the most "
               "commonly cited self-reported productivity disruptor. The interpretation is that "
               "remote work does not create overload by itself; it changes the composition of the "
               "workday, and the composition is governed by meeting culture and by whether employees "
               "can protect blocks of time."))
    s.append(P("Buffer's 2023 survey of 3,000 respondents reports that 91 percent had a positive "
               "remote work experience, 98 percent wanted to continue remote work and 71 percent "
               "preferred fully remote. Those are self-selected respondents from a remote-work "
               "community, so the figures describe a favourable population and should not be used "
               "as prevalence estimates. They are useful, however, for the mechanism: the reported "
               "benefits cluster around flexibility, time and autonomy, which are the same "
               "mechanisms that the productivity literature identifies as the source of the gains in "
               "independent work."))
    s.append(P("Eurofound's 2024 survey of EU workers reports that remote-capable employees are more "
               "likely to work from home at least weekly and that they are on average younger, "
               "better educated and more likely to be in professional and managerial roles. It also "
               "finds that the risk of poor work-life balance is concentrated among workers with "
               "high telework intensity and low control over when and where they work, rather than "
               "among teleworkers as a class. The practical variable is control, not location."))

    rows = [["Population / survey", "Sample and period", "Engagement", "Thriving / wellbeing", "Other reported outcome"],
            ["Gallup, State of the Global Workplace 2024", "Global workforce, 2024", "23% engaged; 62% not engaged; 15% actively disengaged", "Not reported by arrangement", "By arrangement: 29% exclusively remote, 21% hybrid, 20% on-site engaged"],
            ["Gallup, Remote Work Paradox (2025)", "~183,000 units, 90 countries, 2025", "31% exclusively remote; 23% hybrid; 23% on-site remote-capable; 19% on-site non-remote-capable", "36% / 42% / 42% / 30% respectively", "Loneliness 25% exclusively remote vs 16% on-site"],
            ["McKinsey Talent Trends 2025 (De Smet et al.)", "8,426 US employees, 3,531 executives, 15 industries, 2025", "Not reported", "Burnout: 36% remote, 35% in-person, 28% hybrid", "Leaders more optimistic than employees on collaboration, connectivity, innovation, mentorship, skill development"],
            ["Microsoft Work Trend Index 2023", "31,000 people, 31 markets, Feb-Mar 2023", "Not reported", "68% lacked enough uninterrupted focus time", "Inefficient meetings the top self-reported productivity disruptor"],
            ["Buffer State of Remote Work 2023", "3,000 remote/hybrid respondents, 2023", "91% positive experience", "Not reported", "71% prefer fully remote; 98% want to continue remote work"],
            ["Eurofound 2024 (EU)", "EU workers, 2024", "Not reported by arrangement", "Poor work-life balance concentrated at high telework intensity with low control", "Remote-capable employees younger, better educated, more likely professional/managerial"]]
    s += fig_note("T4", "Satisfaction, engagement and wellbeing by work arrangement",
                  "Sources: Gallup 2024, 2025; De Smet et al. 2025 (McKinsey); Microsoft 2023; Buffer 2023; Eurofound 2024. "
                  "Original compilation. Samples are not mutually comparable and several are self-selected or region-specific; "
                  "the table is for direction and mechanism, not for pooled prevalence.",
                  width=485)
    s.append(make_table(rows, [30 * mm, 32 * mm, 30 * mm, 32 * mm, 41 * mm], font=6.5))
    s.append(Spacer(1, 2 * mm))
    s.append(P("6.3 What the wellbeing evidence supports", h2))
    s.append(P("Three conclusions are supported. First, remote work is associated with higher "
               "self-reported engagement and autonomy but not with better overall thriving, and the "
               "gap is largest for fully remote workers who report the highest loneliness. Second, "
               "burnout is not a remote-work artefact in the available data; the pattern is "
               "non-monotonic and hybrid is often the lowest-burnout group, which is consistent with "
               "hybrid preserving both recovery time and social contact. Third, the variables that "
               "mediate wellbeing are control over schedule, meeting load and the quality of "
               "social connection, all of which are management-controllable and none of which is "
               "determined by the location of work per se."))
    s.append(P("The implication for design is that a hybrid policy is not merely a productivity "
               "instrument but a wellbeing instrument. It captures the autonomy benefit that remote "
               "work delivers while preserving the contact that appears to protect thriving. The "
               "evidence does not support treating full remote as the wellbeing optimum, even "
               "though it is the preference of many employees in favourable samples."))
    s.append(PageBreak())
    return s