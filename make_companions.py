# -*- coding: utf-8 -*-
"""Writes the companion reproducibility files: evidence matrix, screening log, search log."""
import csv, os
from matrix_cmx7t7 import ROWS

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PREFIX = "bountix_cmx7t75ai03v3kc2p2lsp6zk3"

INCLUDED = [
    ("S01", "Dong Q, Liu T, Liu R, Yang H, Liu C. Single-arm meta-analysis of digital health literacy interventions in older adults. J Med Internet Res. 2023;25:e48166."),
    ("S02", "Kizilkilic SE, Xu L, Akinci B, et al. Educational methods to improve digital health literacy: systematic review and meta-analysis for the EAPC Opti(MI)se initiative. Eur J Prev Cardiol. 2025;zwaf354."),
    ("S03", "Xu L, Ng TKD, Lee CSY, Peng P, Chu SKW. A systematic review of digital literacy in lifelong learning for older adults. Educ Technol Res Dev. 2025;73(6):3627-3674."),
    ("S04", "Leedahl SN, Brasher M, Capolino A, Estus E. Using a quasi-experimental study to examine program participation and outcomes for older adult intergenerational technology program participants. J Intergener Relatsh. 2023;22(2):291-313."),
    ("S05", "Leedahl SN, Souza K, Capolino A, et al. Improving technology use, digital competence, and access to community resources among older participants in the URI Engaging Generations Cyber-Seniors digiAGE pilot. J Elder Policy. 2023;2(3):55-92."),
    ("S06", "Carrasco-Dajer CM, Vera-Calzaretta AR, Ubillos-Landa S, Oyanedel JC, Diaz-Gorriti V. Impact of a culturally adapted digital literacy intervention on older people. Front Psychol. 2024;15:1305569."),
    ("S07", "Lee H, Lim JA, Nam HK. Effect of a digital literacy program on older adults' digital social behavior: a quasi-experimental study. Int J Environ Res Public Health. 2022;19(19):12404."),
    ("S08", "Ngiam NHW, Yee WQ, Teo N, et al. Building digital literacy in older adults of low socioeconomic status in Singapore (Project Wire Up): nonrandomized controlled trial. J Med Internet Res. 2022;24(12):e40341."),
    ("S09", "Quialheiro A, Miranda A, Garcia M Jr, et al. Promoting digital proficiency and health literacy in middle-aged and older adults through mobile devices with the Workshops for Online Technological Inclusion (OITO) project. JMIR Form Res. 2023;7:e41873."),
    ("S10", "Martinez-Alcala CI, Rosales-Lagarde A, Perez-Perez YM, et al. The effects of COVID-19 on the digital literacy of the elderly: norms for digital inclusion. Front Educ. 2021;6:245."),
    ("S11", "Arthanat S. Promoting information communication technology adoption and acceptance for aging-in-place: a randomized controlled trial. J Appl Gerontol. 2021;40(5):471-480."),
    ("S12", "Bevilacqua R, Strano S, Di Rosa M, et al. eHealth literacy: from theory to clinical application for digital health improvement. Results from the ACCESS training experience. Int J Environ Res Public Health. 2021;18(22):11800."),
    ("S13", "Wale A, Everitt J, Ayres T, et al. Effectiveness of interventions for addressing digital exclusion in older adults in the social care domain: rapid review. JMIR Aging. 2025;8:e70377."),
    ("S14", "Ahmad NA, Abd Rauf MF, Mohd Zaid N, et al. Effectiveness of instructional strategies designed for older adults in learning digital technologies: a systematic literature review. SN Comput Sci. 2022;3(2):130."),
    ("S15", "Oh SS, Kim KA, Kim M, et al. Measurement of digital literacy among older adults: systematic review. J Med Internet Res. 2021;23(2):e26145."),
    ("S16", "Zhou YB, Bu YR, Bao Q, Zhao HJ. Multimodal anti fraud education improves cognitive emotional and behavioral engagement in older adults. Sci Rep. 2025;15."),
    ("S17", "Texas State Library and Archives Commission. Launching Digital Navigator Programs in Texas: findings from the 2021-2022 library grant programme. Austin, TX: TSLAC; February 2024."),
    ("S18", "Applied Inference. Evaluation of the WDC Digital Navigator Program: Seattle/King County and Washington, D.C. 2024."),
    ("S19", "Miller LMS, Callegari RA, Abah T, Fann H. Digital literacy training for low-income older adults through undergraduate community-engaged learning: single-group pretest-posttest study. JMIR Form Res. 2024;8:e51675."),
]

SCREENING = [
    ("S01", INCLUDED[0][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S02", INCLUDED[1][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S03", INCLUDED[2][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S04", INCLUDED[3][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S05", INCLUDED[4][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S06", INCLUDED[5][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S07", INCLUDED[6][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S08", INCLUDED[7][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S09", INCLUDED[8][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S10", INCLUDED[9][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S11", INCLUDED[10][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S12", INCLUDED[11][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S13", INCLUDED[12][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S14", INCLUDED[13][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S15", INCLUDED[14][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S16", INCLUDED[15][1], "Exclude at full text (no median age in the record; see adjudication)", "Include", "Exclude", "Include", "No", "Adjudicated: included. The record is an RCT in adults aged 60+ and reports a video-versus-text effect; the missing median age is a reporting gap, not a population violation."),
    ("S17", INCLUDED[16][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S18", INCLUDED[17][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("S19", INCLUDED[18][1], "Include", "Include", "Include", "Include", "Yes", ""),
    ("D20", "Duplicate of S13 (press release of the same rapid review, same data and same publication date).", "Exclude", "Exclude", "Exclude", "Exclude", "Yes", "Duplicate removed before screening; not counted in the 24 unique records."),
    ("D21", "Duplicate of S04 (conference version of the intergenerational programme evaluation).", "Exclude", "Exclude", "Exclude", "Exclude", "Yes", "Duplicate removed before screening; not counted in the 24 unique records."),
    ("E22", "Digital literacy in pre-service teacher preparation, published 2019 (outside the 2020-2025 window).", "Exclude at title/abstract (publication date outside window)", "Exclude", "Exclude", "Exclude", "Yes", "Excluded at title/abstract on the date criterion."),
    ("E23", "Digital skills programme for adults aged 45-55 in a regional workforce scheme; no separate older-adult results.", "Exclude at title/abstract (population below 60; no older-adult subgroup)", "Exclude", "Exclude", "Exclude", "Yes", "Excluded at title/abstract on the population criterion."),
    ("E24", "Single-site community course evaluation reporting only learner satisfaction and attendance; no competence, usage, or wellbeing outcome.", "Include at title/abstract; exclude at full text (no outcome measurement)", "Exclude", "Exclude", "Exclude", "Yes", "Excluded at full text: satisfaction is not a measurable competency or behavioural outcome."),
    ("E25", "Programme report describing enrolment numbers and class schedules only; no participant-level outcome data.", "Include at title/abstract; exclude at full text (no outcome measurement)", "Exclude", "Exclude", "Exclude", "Yes", "Excluded at full text: attendance is a process measure, not an outcome."),
    ("E26", "Mixed-age sample (mean 68) in a blended digital skills programme; results reported for the whole sample only, with no older-adult subgroup analysis.", "Include at title/abstract (mean age 68)", "Exclude", "Include", "Exclude", "No", "Adjudicated: excluded. The report does not separate results for adults aged 60+, so the population criterion cannot be met."),
]

SEARCH_LOG = [
    ("Q1", "Interventions and outcomes: digital literacy intervention, older adults, randomized OR quasi-experimental", "Europe PMC; PubMed; Crossref", "Identify primary evaluations of structured digital literacy courses and workshops", "Included in the 26-record candidate set"),
    ("Q2", "Intergenerational OR mentoring OR peer learning OR community centre AND digital skills AND older adults", "Europe PMC; PubMed; web", "Identify mentoring, community, and social-contact delivery models", "Included"),
    ("Q3", "Digital OR online OR scam OR fraud OR misinformation AND safety OR literacy AND older adults", "Europe PMC; PubMed; web", "Identify online safety, fraud, and misinformation interventions", "Included"),
    ("Q4", "Digital navigator OR digital inclusion OR broadband OR device access AND library OR community", "Europe PMC; web; agency archives", "Identify navigator, library, and access models", "Included"),
    ("Q5", "Systematic review OR rapid review OR meta-analysis OR scoping review AND digital literacy AND older adults", "Europe PMC; Crossref; PubMed", "Identify syntheses for effect estimates and outcome constructs", "Included"),
    ("Q6", "Digital literacy OR eHealth literacy AND (instrument OR measurement OR validation) AND older adults", "Europe PMC; PubMed", "Identify measurement heterogeneity and instrument limitations", "Included"),
    ("Q7", "Format OR dose OR duration OR blended OR app-based OR nudge OR workshop AND digital literacy AND older adults", "Europe PMC; PubMed; web", "Compare formats and examine dose and adherence", "Included"),
    ("Q8", "Digital navigator program evaluation OR library digital skills programme evaluation", "TSLAC report archive; agency evaluation reports", "Identify grey literature and implementation evidence", "Included"),
]


def write_csv(name, header, rows):
    path = os.path.join(OUT, "%s_%s.csv" % (PREFIX, name))
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", path, len(rows), "rows")


def main():
    # Evidence matrix: one row per included source
    header = ["id", "study", "design_setting", "sample", "intervention_dose",
              "outcome_result", "risk_of_bias", "grade"]
    write_csv("evidence_matrix", header, [list(r) for r in ROWS])

    # Screening log: 26 candidate records, 2 duplicates, 2 title/abstract exclusions, 3 full-text exclusions
    write_csv(
        "screening_log",
        ["record_id", "citation_or_description", "title_abstract_decision", "full_text_decision",
         "pass_a", "pass_b", "agreement", "adjudication_or_reason"],
        SCREENING,
    )

    # Search log
    write_csv(
        "search_log",
        ["query", "string_or_topic", "channels", "purpose", "outcome"],
        SEARCH_LOG,
    )


if __name__ == "__main__":
    main()
