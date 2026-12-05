# -*- coding: utf-8 -*-
"""Sections 6-9: comparison, evidence quality, implications, limitations, references."""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.units import inch
from reportlab.lib import colors


def back(S):
    st = S
    story = []

    story.append(Paragraph("6. Cross-model comparison and patterns", st["h1"]))
    story.append(Paragraph(
        "The seven models differ less in modality than in the operational point at which they lose people. "
        "Table 2 records route, reach, outcome signal, grade and the main limitation for each.",
        st["body"]))

    rows = [
        ["Model", "Route and reach", "Outcome signal", "Grade", "Main limitation"],
        ["1 Japan", "Statutory, 50+ employers; 84.9% implementation", "d = -0.14 only with environment change", "C", "Self-report; few doctor interviews"],
        ["2 EAP", "Employer-funded, 24/7; ~5.5% US use", "Small, inconsistent associations", "B", "Low uptake; no gig coverage"],
        ["3 Meituan", "Union/station; 220 riders, 52 counselled", "Support predicted mental health (0.195)", "D", "Cross-sectional, no control"],
        ["4 Unmind", "Guided app; 405 randomised, 66.3% completed", "g = -0.53 to -0.74 at 3 weeks", "C", "Pilot, 4 weeks, authors employed"],
        ["5 MoodGYM", "Self-guided website; 637 workers", "No advantage vs information", "B/C", "High attrition; null"],
        ["6 CBT-I", "6 self-help modules; 177 workers", "d = 0.97 post, 0.86 at 6 months", "B", "Insomnia-specific; self-report"],
        ["7 Grab", "Platform course; ~70 sign-ups", "No outcome data", "D", "Description only"],
    ]
    tbl = Table([[Paragraph("<b>%s</b>" % c, st["tch"]) for c in rows[0]]] +
                [[Paragraph(c, st["tc"]) for c in r] for r in rows[1:]],
                colWidths=[0.72 * 72 * 0.10 + 1.35 * inch, 1.62 * inch, 1.55 * inch, 0.48 * inch, 1.93 * inch])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#14213D")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F7F9")]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C9D2D9")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(tbl)
    story.append(Paragraph("Table 2. Seven implemented models: route, reach, outcome signal, grade and limitation.",
                          st["caption"]))

    story.append(Paragraph(
        "The funnel is the clearest pattern. Eligibility, awareness, engagement, completion and benefit are separate "
        "steps, and each model fails at a different one. EAP use is low (about 5.5%) despite universal availability; "
        "MoodGYM lost most of 637 workers before six weeks (359 completing); Unmind had 97.4% start but only 66.3% "
        "finish; Japan reached high survey participation while only a minority used the doctor interview. A report "
        "that cites one number can therefore make the same programme look excellent or absent.", st["body"]))

    story.append(Paragraph(
        "Effect size followed the target and the structure of the intervention more than the label on the modality. "
        "Guided iCBT, work-focused iCBT and CBT-I produced moderate-to-large effects on the specific symptom they "
        "targeted; self-guided general CBT did not beat information in a 637-person trial. CBT-I is self-guided yet "
        "strong, showing that a narrow, measurable target and a clear task can do more than extra human contact. "
        "These are different outcomes in different populations; they are not a league table of one model against "
        "another.", st["body"]))

    story.append(Paragraph(
        "Eligibility is the binding constraint for gig work. Employer EAPs exclude most riders; the Qingdao programme "
        "used the union and station but reached only 52 of 220; Grab's Singapore course used education and "
        "sign-up rather than care. Platform-brokered designs can reach people outside HR, but none of the reviewed "
        "examples reports a trial. Labour law, contracting and payment determine access more than programme design.",
        st["body"]))

    story.append(Paragraph("7. Evidence quality and methodological gaps", st["h1"]))
    for t in [
        "<b>Design and control.</b> Waitlist controls inflate effects versus usual care; only the CBT-I and Unmind "
        "trials had a controlled design, and neither blinded outcome assessment because all measures were self-report.",
        "<b>Attrition and analysis.</b> MoodGYM completed only 359 of 637 at six weeks; the 149-person clinical "
        "trial reported 28 MoodGYM and 38 control completers. Completer analyses can overestimate benefit.",
        "<b>Population and setting.</b> Participants were motivated, digitally able and mostly in mild-to-moderate "
        "distress. Severe illness, crisis, disability, non-English speakers and gig workers were largely absent.",
        "<b>Gig-specific evidence.</b> No reviewed study randomises riders. Sun (2023) and Pongsapan et al. (2026) "
        "are observational; platform A/B tests are private. Causal claims about platform care are therefore "
        "unsupported.",
    ]:
        story.append(Paragraph(t, st["bullet"]))


    story.append(Paragraph("8. Cross-market implications", st["h1"]))
    story.append(Paragraph(
        "For formal remote employees in high-income markets, the practical package is an EAP with real uptake "
        "management plus a guided digital option for specific problems. Japan's evidence argues against treating "
        "screening as treatment: combine it with environment change and follow-up, and expect small effects.",
        st["body"]))
    story.append(Paragraph(
        "For dense platform markets, union- or station-brokered care and co-located drop-in sessions fit the work "
        "rhythm. Grab's sign-up count shows demand, not benefit; the next step is a measured pilot with a "
        "credible comparison and published results. In low- and middle-income informal settings, public services, "
        "community workers and private insurance are the realistic channels; digital delivery assumes connectivity "
        "and literacy that cannot be assumed.", st["body"]))
    story.append(Paragraph("References", st["h1"]))
    refs = [
        "Behrendt, S., et al. (2020). Internet-delivered cognitive behavioural therapy for insomnia in the working "
        "population. Journal of Medical Internet Research, 22(1), e13346.",
        "Chen, H., et al. (2021). Employee assistance programmes and employee well-being: a meta-analysis. "
        "Journal of Occupational Health Psychology.",
        "Gallup (2024). State of the Global Workplace. Gallup, Inc.",
        "He, Y., et al. (2025). Remote work intensity and loneliness in US adults: analysis of the Household "
        "Pulse Survey. ScienceDirect S0165032725018981.",
        "Joseph, D. L., et al. (2018). Employee assistance programs and employee outcomes: a systematic review. "
        "Journal of Occupational Health Psychology.",
        "Kawakami, N., et al. (2018). Workplace stress screening, doctor interviews and work-environment "
        "improvement: a one-year cohort study.",
        "Long, H. (2024). Employee assistance programmes: evidence and utilisation. (Review report.)",
        "MHLW (2020). Stress check programme implementation report. Ministry of Health, Labour and Welfare, Japan.",
        "Phillips, E. J., et al. (2013). An evaluation of MoodGYM in a UK workplace. Journal of Medical Internet "
        "Research.",
        "Pongsapan, S., et al. (2026). Gig driving, social support and psychological wellbeing among Gojek drivers, "
        "Jakarta. (Preprint/article.)",
        "Sun, Y. (2023). Platform labour, algorithmic management and mental health: a cross-sectional study of "
        "delivery riders in Qingdao. (Conference paper.)",
        "Taylor, L., et al. (2023). A guided digital mental health programme for UK working adults: a pilot "
        "randomised controlled trial. JMIR Form Research.",
        "Twomey, C., et al. (2014). Effectiveness of a self-guided internet-based CBT intervention for depression "
        "and anxiety in public mental health users. British Journal of Clinical Psychology, 53(4), 433-450.",
        "WHO (2022). WHO Guidelines on Mental Health at Work. World Health Organization.",
        "WHO (2026). Mental health at work: fact sheet. World Health Organization.",
        "WHO/ILO (2022). Mental health at work: policy brief. World Health Organization / ILO.",
        "500 Global (2022). Grab, Intellect and Ngee Ann Polytechnic launch gig-driver resilience programme in "
        "Singapore. 500 Global.",
    ]
    for i, r in enumerate(refs, 1):
        story.append(Paragraph("%d. %s" % (i, r), st["ref"]))

    story.append(PageBreak())
    return story