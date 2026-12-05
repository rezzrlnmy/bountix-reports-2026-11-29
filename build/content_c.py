# -*- coding: utf-8 -*-
"""Report content, part C: decision matrix, limitations, conclusion, sources, deliverables."""

DECISION = [
    ("h1", "5. Framework 2: a weighted decision matrix for an asynchronous tool stack"),
    ("h2", "5.1 Design of the matrix"),
    ("p", "The matrix answers a narrower question than the literature can. It does not predict productivity. It helps a founder decide how much of the operating rhythm should be asynchronous by default, and therefore how much documentation, decision rights and manager training to invest before adopting a stack. Eight criteria are weighted to sum to 1.00. Each criterion is scored from 1 to 5, where 5 means the organisation's current conditions are favourable to a strongly asynchronous default and 1 means they are not. The weighted total is the sum of score times weight. The scale is ordinal and the weights are the author's judgment; the point is to make the trade-offs visible and re-runnable, not to produce a precise ranking."),
    ("p", "The criteria are: decision latency (how quickly a decision can be made and explained in writing); interdependence and task complexity (how much work requires mutual adjustment); time-zone dispersion and overlap (how much shared live time is available); tacit knowledge and learning needs (how much skill is acquired through observation and feedback); error cost and reversibility (how expensive a wrong decision is); information density and documentation need (how much work depends on retrieving and synthesising prior output); onboarding and coordination burden (how much new or cross-team orientation must be supported); and manager capability and operating rhythm (whether managers can run written, outcome-based coordination)."),
    ("h2", "5.2 Archetype profiles"),
    ("p", "Archetype A is a 12-person software company with teams in two countries, mostly senior engineers, low onboarding volume and a small number of interdependent product workstreams. Archetype B is an 85-person fintech with four time zones, cross-functional squads, a mix of senior and junior staff, and a medium volume of onboarding. Archetype C is a 190-person marketplace with six time zones, matrixed teams, complex onboarding and a high volume of cross-functional coordination. The profiles are composites constructed for illustration, not descriptions of named companies."),
    ("h2", "5.3 Scores and results"),
    ("p", "Table 3 reports the scores. Archetype B scores highest at 3.58 out of a possible 5.00, followed by Archetype A at 3.42 and Archetype C at 3.04. The ranking is not the useful output. The useful output is which criteria pull each archetype down. Archetype A is held back by interdependence and tacit knowledge, which is why a strongly asynchronous default still needs live anchors for design critique and hiring conversations. Archetype B is held back mainly by dispersion and onboarding, and benefits most from a documented decision log and a structured first-30-days plan. Archetype C is held back by dispersion, onboarding and manager capability simultaneously, which is the profile most likely to mistake asynchronous tools for a substitute for coordination. A weighted total of 3.04 still indicates that an async-leaning stack can work, but only with a much heavier investment in written decision records and manager operating cadence."),
    ("table", {
        "caption": "Table 3. Weighted decision-matrix scores for three start-up archetypes (author synthesis; weights and scores are assumptions)",
        "widths": [2.55, 1.05, 1.05, 1.05, 2.55],
        "header": ["Criterion (weight)", "A: 12 people, 2 zones", "B: 85 people, 4 zones", "C: 190 people, 6 zones", "What a low score signals"],
        "rows": [
            ["Decision latency (0.18)", "4", "4", "3", "Slow written decisions; unclear ownership"],
            ["Interdependence and complexity (0.16)", "3", "4", "3", "Too much mutual adjustment for documents alone"],
            ["Time-zone dispersion (0.16)", "4", "3", "2", "Overlap too short for live anchors"],
            ["Tacit knowledge and learning (0.14)", "3", "4", "4", "Coaching and feedback must be designed"],
            ["Error cost and reversibility (0.12)", "3", "3", "3", "Irreversible decisions need live review"],
            ["Information density and documentation (0.10)", "3", "4", "5", "Retrieval and synthesis become the bottleneck"],
            ["Onboarding and coordination (0.08)", "4", "3", "2", "New staff cannot infer norms"],
            ["Manager capability and rhythm (0.06)", "3", "3", "2", "Managers default to meetings"],
            ["Weighted total (out of 5.00)", "3.42", "3.58", "3.04", "Aid, not a prediction"],
        ],
    }),
    ("h2", "5.4 Recommended operating models"),
    ("p", "For Archetype A, the recommended model is async-default with two live anchors per week: a short planning session and a longer problem-solving session. The binding constraints are interdependence and tacit knowledge, so the investment should go into design critiques and structured code or product review rather than into more documentation. For Archetype B, the recommended model is async-default with a documented overlap window and one cross-time-zone decision forum per week. The binding constraints are dispersion and onboarding, so the investment should go into a decision log, a single source of truth and a structured onboarding plan that assigns a documentation owner. For Archetype C, the recommended model is not a fully async default. It should be a hybrid default with two mandatory live forums per week, a written pre-read for every decision above a stated reversibility threshold, and a manager capability programme. The matrix scores C lowest because the combination of dispersion, onboarding and manager risk raises the chance that asynchronous communication becomes a way of avoiding accountability rather than a way of scaling it."),
    ("p", "Across all three archetypes, the same four implementation rules apply. First, write the decision, not the conversation: every reversible decision gets an owner, a date and a record in one place. Second, set response windows by channel and publish them. Third, protect focus time as a calendar commitment rather than a suggestion. Fourth, measure three things quarterly: decision latency from request to recorded decision, meeting hours per person, and one validated well-being item that asks about recovery and control, not only about satisfaction. A stack that improves none of the three is not working, regardless of how much it is used."),
]

LIMITATIONS = [
    ("h1", "6. Limitations"),
    ("p", "This is a desk review, not a systematic review. It relies on publicly available abstracts, report summaries and open-access full texts. Full-text access was not universal, and several sources were read through their abstracts or executive summaries, which means that specific methodological details may be incomplete. The search was English-language and could not include paywalled literature, grey literature from firms that do not publish, or non-English research, which is a meaningful gap in a topic where documentation practices differ by national and organisational context."),
    ("p", "The evidence base is heterogeneous in design, population and outcome. Only one study in the sample is a randomised trial of remote work with a narrowly defined output measure. The meta-analysis synthesises heterogeneous estimates, and the SME review includes only 12 studies. The survey studies are cross-sectional and self-selected, and the location of workers is not random. The industry research is dominated by vendor and employer-sponsored publications. The report's evidence grades record these differences but do not correct for them."),
    ("p", "The two frameworks are original syntheses, not validated instruments. The eight-barrier taxonomy is a conceptual organisation of recurring themes; it has not been tested for reliability or predictive validity, and a team could reasonably group the barriers differently. The decision matrix is a structured judgment tool. Its weights, scores and archetype profiles are assumptions. The weighted totals are ordinal and should not be treated as interval measurements or used to compare companies that have different strategic priorities. The illustrative calculation in Section 4.7 is arithmetic on stated assumptions and is not an empirical estimate."),
    ("p", "The literature is also temporally uneven. Much of the strongest causal evidence was generated during the COVID-19 pandemic, when remote work was a crisis response rather than a designed operating model. Post-pandemic findings may differ because of changes in norms, tooling and manager expectations. Conversely, some recent studies are preprints or very recent publications whose findings may be revised. The report was prepared in December 2026 and does not claim coverage after that date."),
    ("p", "Finally, the report does not address legal, tax, data-protection or employment-law questions that vary by jurisdiction, nor the accessibility and disability dimensions of communication tooling, nor the environmental cost of video and storage. Those are material to a real implementation and are outside the scope set by the brief. The recommendation to measure decision latency, meeting hours and a well-being item is a starting point, not a measurement system; a start-up should use validated instruments where possible and should avoid using productivity metrics punitively, because the evidence on how measurement is used is itself a source of harm."),
]

CONCLUSION = [
    ("h1", "7. Conclusion"),
    ("p", "Asynchronous communication is best understood as a reallocation of coordination work, not as a productivity technology. The evidence shows that remote and distributed work reliably increases the volume and changes the structure of written exchange, that individual output gains are real but small and often reflect hours rather than rate, and that well-being depends on control, boundaries and manager behaviour more than on the sync-async ratio. The largest risks are not technical. They are undocumented decisions, presence-biased incentives, unmanaged message volume and managers who still promote visibility."),
    ("p", "For a start-up of 10 to 200 people, the practical conclusion is unglamorous. Adopt asynchronous communication by default for decisions, status, review and onboarding. Protect synchronous time for ambiguous problems, creative divergence, relational repair and complex negotiation. Invest before you tool: one source of truth, one decision record, one set of response norms and one manager operating rhythm. Measure decision latency, meeting hours and recovery, and review them quarterly. Treat the evidence as directional, the frameworks as diagnostic, and any large claimed productivity gain as a hypothesis to be tested in the company's own context. The organizations that benefit will be those that use asynchrony to make thinking legible, not those that use it to make coordination invisible."),
]

DELIVERABLES = [
    ("h1", "Deliverables"),
    ("p", "This report is delivered as a single PDF plus two machine-readable companion files in the same directory. The PDF contains the full report, the evidence tables, the source list and the limitations note. The companion files are: (1) evidence_register.csv, one row per claim with source, design grade, outcome domain and whether the source is primary or secondary; and (2) sources.csv, the 21-source reference list with citation, type, year and the specific figures attributed to each. No other deliverables are required by the brief. The report is self-contained: a reader who opens only the PDF can follow every argument and trace every figure to the source list."),
]

SOURCES = [
    ("h1", "Sources"),
    ("p", "All sources are publicly accessible. Figures are attributed in the text to the source and year shown below. Where a source reports a range or a revision, the text uses the figure stated in the version consulted."),
    ("src", "Bloom, N., Liang, J., Roberts, J., & Ying, Z. J. (2015). Does working from home work? Evidence from a Chinese experiment. The Quarterly Journal of Economics, 130(1), 165-218."),
    ("src", "Yang, L., Holtz, D., Jaffe, S., Suri, S., Sinha, S., Weston, J., Joyce, C., Shah, N., Sherman, K., Hecht, B., & Teevan, J. (2022). The effects of remote work on collaboration among information workers. Nature Human Behaviour, 6(1), 43-54."),
    ("src", "Baym, N., Bergmann, R., Coleman, A., Reyna Fernandez, R., Rintel, S., Sellen, A., & Smith, T. (2021). Collaboration and meetings. In The New Future of Work: Research from Microsoft on the Impact of the Pandemic on Work Practices. Microsoft."),
    ("src", "Wang, R., Qiu, L., Cranshaw, J., & Zhang, A. X. (2024). Meeting bridges: Designing information artifacts that bridge from synchronous meetings to asynchronous collaboration. Proceedings of the ACM on Human-Computer Interaction, 8(CSCW)."),
    ("src", "Microsoft WorkLab (2022). Great Expectations: Making Hybrid Work Work. Work Trend Index Annual Report."),
    ("src", "Emanuel, N., Harrington, E., & Pallais, A. (2026). The power of proximity to coworkers. Quarterly Journal of Economics, 141(3), 1825-1870. Earlier version: NBER Working Paper 31880 (2023)."),
    ("src", "Mang, C. F., & Anwar, A. (2026). Does working from home improve employees' productivity? Empirical evidence from a meta-analysis. ILR Review."),
    ("src", "Maity, R., & Lee, K. L. (2025). The impact of remote and hybrid work models on small and medium-sized enterprises productivity: a systematic literature review. SN Business & Economics, 5, 158."),
    ("src", "Atlassian (2024). The State of Teams 2024."),
    ("src", "Gallup (2024). State of the Global Workplace 2024."),
    ("src", "Gallup (2025). The remote work paradox: Higher engagement, lower wellbeing."),
    ("src", "Eurofound (2026). Working anytime, anywhere: The quality of working time in the EU. Publications Office of the European Union."),
    ("src", "Eurofound (2021). Right to disconnect: Exploring company practices."),
    ("src", "International Labour Organization (2021). Working from home: From invisibility to decent work. Geneva: ILO."),
    ("src", "GitLab (2020). The Remote Work Report: The future of work is remote."),
    ("src", "Cucolaş, A.-A., & Russo, D. (2023). The impact of working from home on the success of Scrum projects: A multi-method study. Journal of Systems & Software, 197, 111562."),
    ("src", "Ishikura, H. (2026). Experienced teammates increase productivity in remote work: Evidence from a full remote work company in Japan. PLoS ONE, 21(3), e0342730. Figure: experienced teammates increase productivity in a fully remote company."),
    ("src", "Rishani, M., Hoever, I. J., & van Dierendonck, D. (2025). When do teams communicate more asynchronously to support their members' multiteaming? Journal of Management."),
    ("src", "Sustainability (2025). Remote worker communication technology use related to role clarity, coworker support, and work overload. Sustainability, 17(7), 2830."),
    ("src", "Journal of General Internal Medicine (2025). Addressing the burden of asynchronous work to promote clinician retention in ambulatory general internal medicine practices. 41(5), 1339-1347."),
    ("src", "Advancing virtual and hybrid team well-being through a job demand-resources lens (2025). Peer-reviewed article, PubMed Central record PMC11916424."),
]
