# -*- coding: utf-8 -*-
"""Section 5: annotated catalog of seven implemented models."""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors


def _model(st, num, title, family, grade, blocks):
    out = [Paragraph("%d. %s" % (num, title), st["h2"]),
           Paragraph("<b>Family:</b> %s &nbsp;&nbsp; <b>Evidence grade:</b> %s" % (family, grade), st["small"])]
    for text in blocks:
        out.append(Paragraph(text, st["model"]))
    out.append(Spacer(1, 3))
    return out


def models(S):
    st = S
    story = [Paragraph("5. Annotated catalog of seven implemented models", st["h1"])]
    story.append(Paragraph(
        "Each entry states objectives, mechanism, features, reach or outcomes, grade and limitations.",
        st["body"]))

    story += _model(st, 1, "Japan's statutory stress-check programme", "Statutory surveillance and environment",
        "C (retrospective cohort)",
        ["<b>Objectives and mechanism.</b> Reduce work-related distress by mandating annual screening, doctor "
         "interviews for highly stressed workers, and team analysis and work-environment improvement. The mandate "
         "creates universal reach; the survey identifies risk, the interview offers individual help, and team "
         "analysis is meant to trigger organisational change.",
         "<b>Design, reach and outcomes.</b> Introduced nationally in 2015 for employers with 50 or more workers. A "
         "2017 government report found 82.9% implementation, 78.0% survey participation and 78.3% team analysis; by "
         "2020 the Ministry of Health, Labour and Welfare reported 84.9% implementation among workplaces with 50 or "
         "more employees, with about two-thirds using the data (MHLW, 2020). In a 1-year cohort of 2,492 workers "
         "(1,342 neither, 1,009 survey only, 76 environment only, 65 both), the both-group improved more than the "
         "neither-group (p = 0.02) but only slightly (d = -0.14); the programme as a whole was not effective "
         "(Kawakami et al., 2018).",
         "<b>Grade and limitations.</b> Grade C: observational, self-reported exposure and a small both-group. High "
         "survey participation coexists with low uptake of the doctor interview. Screening alone cannot be shown "
         "to help, and gig workers fall outside the 50-employee framework."])

    story += _model(st, 2, "Employer-funded employee assistance programmes", "Employer-funded clinical navigation",
        "B (meta-analysis of 14 studies; inconsistent trials)",
        ["<b>Objectives and mechanism.</b> Provide confidential, usually 24/7 short-term counselling, crisis support "
         "and referral to specialist care for employees and often their families at little or no individual cost. "
         "An external provider contracts with the employer; workers self-refer by phone, app or portal; the employer "
         "pays per employee or claim and generally does not know who used the service.",
         "<b>Design, reach and outcomes.</b> US utilisation has been reported at about 5.5% of employees (Society for "
         "Human Resource Management, 2019, cited in Long, 2024), a wide reach-into-use gap. A meta-analysis of 14 "
         "quantitative studies found EAPs negatively associated with work stress and positively with commitment, job "
         "satisfaction and social support (Chen et al., 2021). A systematic review found benefits for presenteeism, "
         "functioning and performance, with inconsistent results (Joseph et al., 2018). No reviewed study gave a "
         "population-level symptom or cost-effectiveness estimate.",
         "<b>Grade and limitations.</b> Grade B: real but heterogeneous evidence, mostly short-term and self-reported, "
         "with inconsistent trials. Low uptake, stigma, manager attitudes and selection mean users are not a random "
         "sample; services are short-term and usually exclude gig workers. Cost per employee is known; cost per "
         "outcome usually is not."])

    story += _model(st, 3, "Platform-embedded EAP for food-delivery riders in Qingdao", "Platform-embedded clinical care",
        "D (cross-sectional, no control)",
        ["<b>Objectives and mechanism.</b> Identify and support riders at a platform distribution station, using the "
         "trade union and the station as access points. A platform-funded EAP was delivered through the trade union, "
         "with services at least twice per rider. The union supplies legitimacy with riders; the clinical provider "
         "supplies screening and counselling, removing the employer-HR gate.",
         "<b>Design, reach and outcomes.</b> The fieldwork covered 220 riders at a Meituan-affiliated station in "
         "Qingdao; 52 (23.6%, an estimate from the published counts) received mental counselling. Mean scores were "
         "perceived social support 56.28 (SD 16.26), burnout 32.79 (SD 12.07), psychological capital 92.36 "
         "(SD 19.53) and GHQ-12 39.71 (SD 8.06). Perceived social support significantly predicted mental health "
         "(direct effect 0.195). There was no pre-post comparison, control group or clinical outcome (Sun, 2023).",
         "<b>Grade and limitations.</b> Grade D: cross-sectional, single-site, convenience sample, self-report and no "
         "comparison. It can describe the programme and correlations, not show that the EAP improved mental health. "
         "Selection into the 220 and into the 52 counselled is unknown, and cost and coverage data are absent."])

    story += _model(st, 4, "Guided digital CBT for UK working adults (Unmind)", "Digital, guided",
        "C (pilot RCT, waitlist, manufacturer authors)",
        ["<b>Objectives and mechanism.</b> Reduce mild-to-moderate depressive symptoms and improve wellbeing, "
         "functioning and work impairment through brief self-guided sessions with structure and signposting. Three "
         "three-week courses based on behavioural activation, CBT and acceptance and commitment therapy delivered "
         "six to eight short sessions in a commercial app; there was no therapist-delivered arm.",
         "<b>Design, reach and outcomes.</b> In a pilot RCT, 2,003 people were screened and 405 randomised to one of "
         "three active interventions or a waitlist control. Of 303 allocated to an active group, 97.4% (295) started "
         "and 66.3% (201) completed all sessions; 92% (373) were retained at four weeks. Satisfaction was high "
         "(79.6% satisfied or very satisfied; 80.6% rated quality excellent or good). All active groups improved "
         "more than control on depression, anxiety, wellbeing and functioning, with Hedges g for depressive symptoms "
         "from -0.53 (95% CI -0.25 to -0.81) to -0.74 (-0.45 to -1.03), maintained at four weeks (Taylor et al., "
         "2023).",
         "<b>Grade and limitations.</b> Grade C: randomised pilot, but underpowered for definitive testing, four-week "
         "follow-up, online recruitment of motivated adults, and all five authors affiliated with Unmind Ltd. "
         "Waitlist controls inflate effects versus usual care; 97.4% initiation masks a one-third completion loss; "
         "no cost, absence or turnover outcome was reported."])

    story += _model(st, 5, "Self-guided digital CBT: MoodGYM", "Digital, self-guided",
        "B (workplace RCT, null) and C (clinical trial, completers only)",
        ["<b>Objectives and mechanism.</b> Deliver automated CBT for depression and anxiety through a website with no "
         "therapist, at low cost and scale. The user works alone through structured lessons and exercises; value "
         "depends on self-motivation, comprehension and the absence of crisis.",
         "<b>Design, reach and outcomes.</b> In a workplace RCT, 9,305 visits led to 1,111 screenings and 637 "
         "randomised participants (319 control, 318 MoodGYM). Attrition was high: 359 completed the six-week and "
         "231 the 12-week assessment. MoodGYM showed no advantage over information websites on the Work and Social "
         "Adjustment Scale or any secondary outcome (Phillips et al., 2013). In a trial of 149 public mental health "
         "service users, the completers analysis included 28 MoodGYM and 38 control participants; MoodGYM reduced "
         "general distress and stress but not depression, anxiety or functioning (Twomey et al., 2014).",
         "<b>Grade and limitations.</b> Grade B for the 637-person workplace RCT, but the finding is null; C for the "
         "149-person clinical trial, which reports completers only. High attrition, self-report and an information "
         "control that may itself help limit inference. The authors conclude self-help CBT should not be front-line "
         "treatment, though it may suit some users. Neither model reports reach by employment status."])

    story += _model(st, 6, "Work-focused digital CBT for insomnia (Behrendt et al., 2020)", "Digital, self-guided, work-tailored",
        "B (RCT with control)",
        ["<b>Objectives and mechanism.</b> Reduce insomnia severity in the general working population through a "
         "six-module, self-help internet-delivered CBT for insomnia programme tailored to the work-life domain. "
         "Modules cover sleep restriction, stimulus control, cognitive restructuring and relapse prevention, with "
         "work-related content on recovery and rumination. Targeting a specific, measurable behaviour may make "
         "change easier to detect than general distress.",
         "<b>Design, reach and outcomes.</b> 177 workers were randomised to iCBT-I (88) or control (89), with the "
         "control receiving training after six months. Insomnia severity was lower by 4.36 points (95% CI -5.59 to "
         "-3.03; d = 0.97) post-treatment and 3.64 points (-4.89 to -2.39; d = 0.86) at six months (Behrendt "
         "et al., 2020).",
         "<b>Grade and limitations.</b> Grade B: randomisation, credible control and six-month follow-up. The outcome "
         "is a validated symptom scale, not diagnosis or work absence. Participants self-selected with sleep "
         "concerns; the study does not test anxiety, loneliness or precarity, six months is short for a recurring "
         "condition, and it says little about workers who cannot disengage from work to sleep."])

    story += _model(st, 7, "Gig-driver resilience and community programme in Singapore (Grab, Intellect, Ngee Ann Polytechnic)",
        "Platform-delivered community and education",
        "D (programme description; no outcome data)",
        ["<b>Objectives and mechanism.</b> Improve gig workers' mental resilience and wellbeing knowledge through a "
         "structured, platform-brokered course, creating a routine point of contact outside the platform's algorithm. "
         "Grab Singapore partnered with Intellect and Ngee Ann Polytechnic to adapt an existing curriculum into a "
         "monthly course. It is education and community, not clinical care.",
         "<b>Design, reach and outcomes.</b> The inaugural session in February 2022 was oversubscribed, with close to "
         "70 gig workers signing up, and the course was planned to run monthly (500 Global, 16 March 2022). No "
         "eligible-driver denominator, attendance, completion or outcome measure was published. The available "
         "evidence is a demand signal and programme design; improved knowledge or help-seeking is an inference, "
         "not a finding.",
         "<b>Grade and limitations.</b> Grade D: a description and sign-up count cannot support an effectiveness "
         "claim, and sign-ups measure reach rather than engagement or benefit. There is no control, validated "
         "measure or follow-up; self-selection favours motivated drivers; and the model does not address the "
         "workload, pay or algorithmic-management drivers identified in the observational studies."])

    story.append(PageBreak())
    return story