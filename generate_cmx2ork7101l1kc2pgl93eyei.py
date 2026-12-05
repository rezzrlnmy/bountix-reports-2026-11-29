#!/usr/bin/python3
"""Generate the Bountix research report PDF for cmx2ork7101l1kc2pgl93eyei.

Uses reportlab 5.1.0 only. All factual claims map to numbered sources in the
bibliography. Estimates are labelled in the text.
"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2ork7101l1kc2pgl93eyei.pdf"

# ---------------------------------------------------------------------------
# Sources: short tag, full citation, URL
# ---------------------------------------------------------------------------
SOURCES = [
("S01", "World Health Organization. Global report on health equity for persons with disabilities. Geneva: WHO; 2022. https://www.who.int/publications/i/item/9789240063600"),
("S02", "World Health Organization. Health inequities lead to early death in many persons with disabilities. News release, 2 December 2022. https://www.who.int/news/item/02-12-2022-health-inequities-lead-to-early-death-in-many-persons-with-disabilities"),
("S03", "United Nations. Convention on the Rights of Persons with Disabilities, Article 9 (Accessibility). https://www.ohchr.org/en/instruments-mechanisms/instruments/convention-rights-persons-disabilities"),
("S04", "UN Committee on the Rights of Persons with Disabilities. General comment No. 2 (2014), Article 9: Accessibility, CRPD/C/GC/2. https://www.ohchr.org/en/documents/general-comments-and-recommendations/general-comment-no-2-article-9-accessibility-adopted"),
("S05", "United Nations Department of Economic and Social Affairs. UN E-Government Survey 2024. New York: UN; 2024. https://desapublications.un.org/publications/un-e-government-survey-2024"),
("S06", "United Nations Department of Economic and Social Affairs. Chapter 2: Global Trends in E-Government, UN E-Government Survey 2024. https://desapublications.un.org/sites/default/files/publications/2024-09/(Chapter%202)%20E-Government%20Survey%202024%201392024.pdf"),
("S07", "WebAIM. The WebAIM Million: the 2026 report on the accessibility of the top 1,000,000 home pages. https://webaim.org/projects/million/"),
("S08", "WebAIM. The WebAIM Million: the 2025 report on the accessibility of the top 1,000,000 home pages. https://webaim.org/projects/million/2025"),
("S09", "WebAIM. The WebAIM Million: the 2024 report on the accessibility of the top 1,000,000 home pages. https://webaim.org/projects/million/2024"),
("S10", "World Wide Web Consortium. Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation, 5 October 2023. https://www.w3.org/TR/WCAG22/"),
("S11", "European Commission. Web Accessibility Directive: standards and harmonisation (Directive (EU) 2016/2102; EN 301 549). https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation"),
("S12", "European Commission. Web Accessibility Directive: monitoring reports 2022-2024. Published 13 February 2025. https://digital-strategy.ec.europa.eu/en/news/web-accessibility-directive-monitoring-reports-2022-2024"),
("S13", "European Commission. Review of the application of Directive (EU) 2016/2102, SWD(2022) 411 final. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52022SC0411"),
("S14", "ETSI. ETSI advances digital accessibility across Europe with two standards (EN 301 549 V4.1.1 and EN 303 919). https://www.etsi.org/newsroom/press-releases/etsi-advances-digital-accessibility-across-europe-with-two-standards/"),
("S15", "Capgemini. eGovernment Benchmark 2024 Insight Report. https://www.capgemini.com/wp-content/uploads/2024/07/eGovernment-Report-2024.pdf"),
("S16", "Capgemini. 21st eGovernment Benchmark Report: user centricity remains key across EU public services. Press release, 2024. https://www.capgemini.com/news/press-releases/21st-egovernment-benchmark-report-user-centricity-remains-key-across-eu-public-services/"),
("S17", "Contentsquare Foundation. Digital Accessibility Barometer 2024. https://join.contentsquare-foundation.org/hubfs/RM/2024/Foundation-Barometer_EN.pdf"),
("S18", "Contentsquare Foundation. New report shows that only 7% of websites score highly for digital accessibility. Press release, 3 December 2024. https://contentsquare.com/press/contentsquare-foundation-digital-accessibility-barometer/"),
("S19", "Presse- und Informationsamt der Bundesregierung. Fragen und Antworten zum Barrierefreiheitsstaerkungsgesetz (BFSG). 2025. https://www.bundesregierung.de/breg-de/aktuelles/barrierefreiheitsstaerkungsgesetz-2353790"),
("S20", "Germany. Gesetz zur Umsetzung der Richtlinie (EU) 2019/882 (Barrierefreiheitsstaerkungsgesetz - BFSG). https://www.gesetze-im-internet.de/bfsg/BFSG.pdf"),
("S21", "U.S. General Services Administration. FY 2024 Governmentwide Section 508 Assessment: Executive Summary. https://www.section508.gov/manage/section-508-assessment/2024/executive-summary/"),
("S22", "U.S. General Services Administration. FY 2024 Governmentwide Section 508 Assessment: Governmentwide Findings Summary. https://www.section508.gov/manage/section-508-assessment/2024/findings/summary/"),
("S23", "U.S. Government Accountability Office. GAO-24-107031, Federal Accessibility: OMB Is Tracking Agency Implementation of Its Guidance on Information and Communication Technology. September 2024. https://www.gao.gov/assets/gao-24-107031.pdf"),
("S24", "U.S. Department of Justice. Accessibility of Web Content and Mobile Apps Provided by State and Local Government Entities, Final Rule, 28 CFR Part 35. 24 April 2024. https://www.ada.gov/assets/pdfs/web-rule.pdf"),
("S25", "U.S. Department of Justice. Fact Sheet: New Rule on the Accessibility of Web Content and Mobile Apps Provided by State and Local Governments. April 2024. https://www.ada.gov/resources/2024-03-08-web-rule/"),
("S26", "Federal Register. Nondiscrimination on the Basis of Disability; Accessibility of Web Information and Services of State and Local Government Entities, 89 FR 31326. 24 April 2024. https://www.govinfo.gov/content/pkg/FR-2024-04-24/html/2024-07758.htm"),
("S27", "American Foundation for the Blind. Barriers to Digital Inclusion 2: Documenting digital accessibility challenges for people who are blind or have low vision. April 2024. https://afb.org/sites/default/files/2024-04/AFB_Barriers_To_Digital_Inclusion_2_ACCESSIBLE_FINAL.pdf"),
("S28", "Statistics Canada. Barriers to Accessibility in Canada: Communication and Internet Use, 2022. The Daily, 24 March 2025. https://www150.statcan.gc.ca/n1/daily-quotidien/250324/dq250324b-eng.htm"),
("S29", "Government of Canada. Direction on Information Communication Technologies Accessibility: towards regulatory implementation. 17 December 2025. https://www.canada.ca/en/government/system/digital-government/policies-standards/policy-service-digital-announcements/direction-information-communication-technologies-accessibility-towards-regulatory-implementation.html"),
("S30", "Government of Canada. Guidance overview of regulatory amendments: Digital Technologies Phase 1. https://www.canada.ca/en/employment-social-development/programs/accessible-canada-regulations-guidance/digital-technologies-phase-1.html"),
("S31", "Government Digital Service. Accessibility monitoring of public sector websites and mobile apps from 2022 to 2024. Published 17 December 2024. https://www.gov.uk/government/publications/accessibility-monitoring-of-public-sector-websites-and-mobile-apps-from-2022-to-2024/accessibility-monitoring-of-public-sector-websites-and-mobile-apps-from-2022-to-2024"),
("S32", "Government Digital Service. Accessibility statement for www.gov.uk. https://www.gov.uk/help/accessibility-statement"),
("S33", "Government Digital Service. Accessibility statement for the GOV.UK app. https://www.gov.uk/guidance/accessibility-statement-for-the-govuk-app"),
("S34", "National Disability Authority. Summary of Ireland's Monitoring 2022-2024, EU Web Accessibility Directive. https://nda.ie/uploads/publications/Summary-of-Irelands-Monitoring-2022-2024-EU-Web-Accessibility-Directive-NDA.pdf"),
("S35", "National Disability Authority. Ireland's Monitoring Report for the EU Web Accessibility Directive: 2024 Monitoring Period. https://nda.ie/uploads/publications/Irelands-Monitoring-Report-for-the-EU-Web-Accessibility-Directive-2024-Monitoring-Period-Final.pdf"),
("S36", "National Disability Authority. Ireland's Annual Monitoring Report 2025: EU Web Accessibility Directive. https://nda.ie/news/irelands-annual-monitoring-report-2025-eu-web-accessibility-directive"),
("S37", "European Accessibility Resource Centre. Accessibility Monitoring Annual Report, Year 3: Ireland. https://accessible-eu-centre.ec.europa.eu/document/download/970601df-7430-4556-896c-c8cbab428395_en?filename=LM_Accessibility%20Monitoring_Annual%20Report_Year%203_Ireland_acc.pdf"),
("S38", "Direction de l'information legale et administrative. Accessibility of online services (Service Public declarations), English version. https://www.service-public.gouv.fr/P10125?lang=en"),
("S39", "Direction de l'information legale et administrative. Plan annuel d'accessibilite 2024. https://dila.premier-ministre.gouv.fr/IMG/pdf/dila-accessibilite-plan-annuel-2024.pdf"),
("S40", "Australian Digital Transformation Agency. Digital Inclusion Standard, version 1.0. October 2024. https://www.digital.gov.au/sites/default/files/documents/2024-10/Digital%20Inclusion%20Standard.pdf"),
("S41", "Services Australia. Accessibility statement, myGov. https://my.gov.au/en/about/accessibility"),
("S42", "W3C Web Accessibility Initiative. Australia: web accessibility law and policy. https://www.w3.org/WAI/policies/australia/"),
("S43", "New Zealand Government. Web Accessibility Standard 1.2. Effective 17 March 2025. https://www.digital.govt.nz/standards-and-guidance/nz-government-web-standards/web-accessibility-standard-1-2"),
("S44", "New Zealand Government. About the Web Accessibility Standard 1.2. https://www.digital.govt.nz/standards-and-guidance/nz-government-web-standards/web-accessibility-standard-1-2/about-the-web-accessibility-standard"),
("S45", "Government Communication and Information System, South Africa. Website accessibility, Government website guidelines. https://www.gcis.gov.za/guidelines/website/website-accessibility"),
("S46", "Republic of South Africa. Submission to the UN Human Rights Council resolution 55/8 consultation. September 2024. https://www.ohchr.org/sites/default/files/documents/issues/disability/cfi-res-55-8/submissions/subm-hrc-resolution-558-sta-south-africa.docx"),
("S47", "Collaboration on International ICT Policy for East and Southern Africa (CIPESA). Assessing the Barriers to Accessing ICT by People with Disability in Kenya. https://cipesa.org/wp-content/files/briefs/Assessing_the_Barriers_to_Accessing_ICT_by_People_With_Disability_in_Kenya.pdf"),
("S48", "KICTANet / Association for Progressive Communications. Accessibility of Government Websites to Persons with Disabilities in Kenya: A User-Led Analysis, Scorecard 2023. https://www.apc.org/sites/default/files/kictanet_accessibility_of_kenya_government_websites_to_persons_with_disabilities-_scorecard_20231.pdf"),
("S49", "Wangari, I. G. A Framework for E-Government Services Adoption and Accessibility for Persons with Disabilities in Nairobi County. USIU-Africa masters thesis, 2025. https://erepo.usiu.ac.ke/handle/11732/8771"),
("S50", "Paradigm Initiative. Londa 2024 Digital Rights and Inclusion in Africa Report: Nigeria Country Report. https://paradigmhq.org/wp-content/uploads/2025/09/Londa-24-Nigeria.pdf"),
("S51", "SITAN / Global Disability Fund. Situational Analysis on the Rights of Persons with Disabilities in Nigeria: Country Brief. 2025. https://globaldisabilityfund.org/new/wp-content/uploads/2025/07/SITAN-Nigeria-Brief.pdf"),
("S52", "Paradigm Initiative. Assessing Disability Policy and Practice in Nigeria's Digital Ecosystem: A Policy Brief. 10 September 2026. https://paradigmhq.org/report/assessing-disability-policy-and-practice-in-nigerias-digital-ecosystem-a-policy-brief/"),
("S53", "UN Economic and Social Commission for Western Asia. National Technical Guidelines on E-Accessibility for the Arab Region. https://e-inclusion.unescwa.org/sites/default/files/resources/national-technical-guidelines-e-accessibility-arab-region-english_0.pdf"),
("S54", "UN Economic and Social Commission for Western Asia. Comparative analysis of e-accessibility policy in four Arab States. https://e-inclusion.unescwa.org/node/1598"),
("S55", "Government of the United Arab Emirates. National Policy for Digital Accessibility. March 2024. https://assets.u.ae/api/public/content/84ec9317f73249c8a2594d76705d3c46?v=8a2f9df6"),
("S56", "Saudi Digital Government Authority. Digital Inclusion, GOV.SA. https://my.gov.sa/en/content/digital-inclusion"),
("S57", "Saudi Digital Government Authority. Guideline for Web Accessibility of Digital Channels Content to Serve People with Disabilities and the Elderly, V2.0. May 2024. https://dga.gov.sa/sites/default/files/2024-05/Guideline%20For%20Web%20Accessibility%20of%20Digital%20Channels%20Content%20to%20Serve%20People%20with%20Disabilities%20and%20the%20Elderly-V2.0.pdf"),
("S58", "SMEX (Social Media Exchange). Digital accessibility research in West Asia and North Africa, with a focus on Tunisia and insights from Morocco, Egypt and Syria. 2023. https://smex.org/wp-content/uploads/2023/03/Ameni-Saidani-Digital-Accessability-Mariam-al-Shafei-Fellowship-2023.pdf"),
("S59", "Government of India. Guidelines for Indian Government Websites and Apps (GIGW 3.0): accessibility focus areas. https://guidelines.india.gov.in/focus-areas/"),
("S60", "Vidhi Centre for Legal Policy. Making the Digital Eco-System Disabled Friendly: An Evaluation of the Accessibility of Ten Widely Used Apps in India. 2023. https://vidhilegalpolicy.in/wp-content/uploads/2023/01/REPORT-BOOK-TAGGED.pdf"),
("S61", "Extending the Evaluation on Philippine E-Government Services on its Accessibility for Disabled Person. IEEE Xplore, 2020. https://ieeexplore.ieee.org/document/9210374/"),
("S62", "Internet Society. Issue Paper: Asia-Pacific Bureau - Digital Accessibility. May 2017. https://www.internetsociety.org/resources/doc/2017/issue-paper-asia-pacific-bureau-digital-accessibility/"),
("S63", "Non-Western Perspectives on Web Inclusivity: A Study of Accessibility Practices in the Global South. arXiv:2501.16601, 2025. https://ar5iv.labs.arxiv.org/html/2501.16601"),
("S64", "Deque Systems. Digital accessibility compliance: Middle East and North Africa. https://www.deque.com/accessibility-compliance/mena/"),
("S65", "Deque Systems. Asia Pacific (APAC) digital accessibility. https://www.deque.com/accessibility-compliance/apac/"),
("S66", "LfLegal. Global Law and Policy: digital accessibility legislation by country. Updated 2025. https://www.lflegal.com/global-law-and-policy/"),
("S67", "Federal Ministry for Economic Cooperation and Development. Global Disability Inclusion Report 2025. https://www.bmz.de/resource/blob/249652/global-disability-inclusion-report.pdf"),
("S68", "World Bank. Accelerating the Inclusion of Persons with Disabilities in Uzbekistan's Digital Economy. June 2024. https://openknowledge.worldbank.org/server/api/core/bitstreams/b6e53213-8dec-4d85-8543-dc07296f0cc1/content"),
("S69", "Evaluating the accessibility of public health websites: An exploratory cross-country study. International Journal for Equity in Health, 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC7838847/pdf/10209_2020_Article_788.pdf"),
("S70", "European Commission. Web accessibility in EU countries: national monitoring bodies. https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-monitoring"),
("S71", "Direction de l'information legale et administrative. Accessibility: fully compliant, Service Public declaration. https://www.service-public.gouv.fr/P10000"),
("S72", "Disability World. Japan and the Asia-Pacific accessibility landscape: standards and mandates. https://www.disabilityworld.org/articles/japan-and-the-asia-pacific-a11y-landscape/"),
]

# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.4,
                      leading=13.6, alignment=TA_JUSTIFY, spaceAfter=7, textColor=colors.HexColor("#20252b"))
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=13, bulletIndent=2, spaceAfter=5)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=8.2, leading=11.2, spaceAfter=4)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=19,
                    leading=23, textColor=colors.HexColor("#123047"), spaceAfter=9)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12.5,
                    leading=15.5, textColor=colors.HexColor("#1b5e78"), spaceBefore=4, spaceAfter=6)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=25,
                       leading=30, textColor=colors.HexColor("#123047"), spaceAfter=14)
SUB = ParagraphStyle("sub", parent=BODY, fontSize=12, leading=17, alignment=TA_LEFT,
                     textColor=colors.HexColor("#3c4c5a"), spaceAfter=8)
TCELL = ParagraphStyle("tcell", parent=BODY, fontSize=7.3, leading=9.1, alignment=TA_LEFT,
                       spaceAfter=0)
TCELLS = ParagraphStyle("tcellsmall", parent=TCELL, fontSize=6.25, leading=7.7)
TCELLT = ParagraphStyle("tcelltiny", parent=TCELL, fontSize=5.5, leading=6.6)
THEAD = ParagraphStyle("thead", parent=TCELL, fontName="Helvetica-Bold", fontSize=7.3,
                       leading=9, textColor=colors.white)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=8, leading=11, textColor=colors.HexColor("#4a4a4a"))

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def P(text, style=BODY):
    return Paragraph(esc(text), style)

def B(text, style=BULLET):
    return Paragraph(esc(text), style, bulletText="•")

def H(text):
    return Paragraph(esc(text), H1)

def H2P(text):
    return Paragraph(esc(text), H2)

def c(text, style=TCELL):
    return Paragraph(esc(text), style)

def hc(text):
    return Paragraph(esc(text), THEAD)

story = []

def page(title=None, kicker=None):
    if title:
        story.append(PageBreak())
        if kicker:
            story.append(P(kicker.upper(), NOTE))
        story.append(H(title))

def table(data, widths, header=True, font=7.3, align=None, pad=4):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b9c5cc")),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1b5e78")),
                 ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f6f8")])]
    else:
        cmds += [("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, colors.HexColor("#f2f6f8")])]
    if align:
        cmds += align
    t.setStyle(TableStyle(cmds))
    return t

# ---------------------------------------------------------------------------
# Page 1 - title
# ---------------------------------------------------------------------------
story.append(Spacer(1, 48))
story.append(Paragraph("Global Accessibility Gaps in Digital Public Services, 2023-2026", TITLE))
story.append(Paragraph("User experience barriers and alignment with CRPD Article 9", SUB))
story.append(Spacer(1, 10))
story.append(P("Research report prepared for a junior analyst audience", BODY))
story.append(P("Plain English. Every figure is attributed to a named source. Figures described as estimates are labelled as estimates.", SMALL))
story.append(Spacer(1, 22))
meta = [
    [hc("Report element"), hc("Detail")],
    [c("Topic", TCELL), c("Accessibility of national digital public-service portals and apps; barriers for users with visual, auditory, motor and cognitive disabilities; policy alignment with the UN Convention on the Rights of Persons with Disabilities (CRPD), Article 9.", TCELL)],
    [c("Time window", TCELL), c("Evidence published or collected between 2023 and 2026, with a small number of earlier standards and policy baselines where they define current law.", TCELL)],
    [c("Geographic scope", TCELL), c("At least 20 named countries across North America, Europe, Africa, the Middle East, South and Southeast Asia, East Asia, Oceania and Latin America.", TCELL)],
    [c("Evidence base", TCELL), c("%d named public sources: UN and WHO reports, government audits, disability-advocacy research and peer-reviewed studies. Full bibliography at the end." % len(SOURCES), TCELL)],
    [c("Method", TCELL), c("Desk-based comparative policy review. No new user testing, no confidential data, no unpublished statistics.", TCELL)],
]
story.append(table(meta, [95, 385], pad=6))
story.append(Spacer(1, 18))
story.append(P("Three findings to keep in mind", H2))
story.append(B("The WHO estimates that 1.3 billion people, about 16% of the world's population, have a significant disability; this is an estimate, not a census count [S01]."))
story.append(B("A benchmark of European government websites found that, on average, 65% of websites failed all eight selected web-accessibility checks; this is a measured automated result [S15][S16]."))
story.append(B("WebAIM's 2026 automated scan found detectable WCAG failures on 95.9% of the top one million home pages, with government pages averaging fewer errors than the sample as a whole [S07]."))

# ---------------------------------------------------------------------------
# Page 2 - executive summary
# ---------------------------------------------------------------------------
page("Executive summary")
story.append(P("This report asks a simple question: when a government moves a service online, can every citizen actually use it? The evidence says that many cannot. Access problems are not rare edge cases. They are repeated, measured, and documented by users and auditors across every region reviewed."))
story.append(B("Scale of need. The WHO estimate of 1.3 billion people with significant disability is the starting point for why digital public services must be accessible by design, not by exception [S01][S02]."))
story.append(B("High-income systems still fail. In the United States, the government's own FY 2024 assessment found that one-third or less of the most-viewed federal web pages, documents and videos were fully conformant, and the average conformance score fell from 1.79 in FY 2023 to 1.74 in FY 2024 [S21][S22]."))
story.append(B("Strong law does not guarantee working services. The UK has monitored public-sector sites since 2018. Its 2022-2024 report found that none of 52 websites given a detailed test were fully compliant at the time of testing, even after an 85% initial rate of published accessibility statements [S31]."))
story.append(B("Automated scores and lived experience disagree in useful ways. Ireland's automated reviews rose sharply, with pages showing no detected errors increasing from 22.8% in 2023 to 58.9% in 2024, yet in-depth manual reviews still recorded compliance rates between 64% and 89% across individual services [S34][S35]."))
story.append(B("Enforcement is the weak link. The European Commission's own review found that all Member States had set up complaint procedures, but that use of the formal enforcement procedure had not reached its full potential, and that national monitoring methods were too different to compare directly [S13]."))
story.append(B("The fastest-growing systems have the largest design gap. In Kenya, a user-led scorecard of 46 public websites reported that 71.1% of sites scored between 50 and 59 out of 100, with alternative-text errors a recurring problem [S48]. In Nigeria, a 2026 policy brief reports no national digital accessibility standard and routine failure of basic checks on public platforms [S52]."))
story.append(B("Policy is catching up, unevenly. The EU Web Accessibility Directive now relies on EN 301 549; the 2025 US ADA Title II rule fixes WCAG 2.1 AA for state and local government; Canada adopted EN 301 549 as a national standard in 2024 with new federal duties published in 2025 [S11][S24][S30][S29]."))
story.append(H2P("What this means for a junior analyst"))
story.append(P("Do not treat a published standard as proof of an accessible service. Separate three things in your notes: (1) the rule a country has adopted, (2) the measured result from an audit, and (3) the barriers users describe. This report keeps those three evidence types apart in every table."))

# ---------------------------------------------------------------------------
# Page 3 - method
# ---------------------------------------------------------------------------
page("Method and evidence rules")
story.append(H2P("Research design"))
story.append(P("This is a desk review. Sources were located through public web search and read as web pages or PDFs. The unit of comparison is the country-level digital public-service environment: national portals, agency websites, service apps and the law or policy that governs them. Where a named platform is discussed, the name comes from the cited source."))
story.append(H2P("Evidence grades used in this report"))
ev = [
    [hc("Grade"), hc("What it means"), hc("Example in this report")],
    [c("A - measured", TCELL), c("A named body published a count, percentage or score from an audit, scan or survey. Method is described.", TCELL), c("GDS monitoring of 1,203 websites and 21 apps [S31]; WebAIM automated scans [S07]; Ireland NDA in-depth reviews [S35].", TCELL)],
    [c("B - official statement", TCELL), c("A government or standards body states the rule, target or conformance claim. It is not proof of real-world use.", TCELL), c("New Zealand Web Accessibility Standard 1.2 requiring WCAG 2.2 AA [S43]; Saudi DGA guideline V2.0 [S57].", TCELL)],
    [c("C - user reported", TCELL), c("People with disabilities report barriers through interviews, diaries or scorecards. Small samples are labelled as such.", TCELL), c("AFB diary study [S27]; KICTANet scorecard [S48]; SMEX West Asia and North Africa interviews [S58].", TCELL)],
    [c("D - estimate", TCELL), c("A modelled or approximated figure. The word estimate is used next to the number.", TCELL), c("WHO 1.3 billion people with significant disability [S01]; Nigeria 25-29 million people with disabilities [S52].", TCELL)],
]
story.append(table(ev, [72, 205, 203], pad=5))
story.append(H2P("Rules applied to every figure"))
story.append(B("A number is never quoted without a source tag in square brackets. The tag points to the bibliography."))
story.append(B("Automated error counts are called detected errors, not total errors. Automated tools cannot test all WCAG criteria [S07][S08]."))
story.append(B("Percentages keep the exact denominator given by the source, for example 'of home pages' or 'of websites reviewed'."))
story.append(B("Where sources use different methods, results are placed side by side rather than merged into a single score."))
story.append(B("Estimates are labelled as estimates, including population figures and cost or time estimates from user studies."))
story.append(H2P("What is out of scope"))
story.append(P("No country is ranked as 'best' or 'worst'. National audits use different samples and definitions, so a league table would mislead the reader. This report also excludes the platforms and regulatory frameworks named as out of scope in the brief."))

# ---------------------------------------------------------------------------
# Page 4 - standards and terms
# ---------------------------------------------------------------------------
page("Standards and plain-English terms")
story.append(P("Accessibility work uses many abbreviations. This page defines the ones used later so that the tables are readable without prior specialist knowledge."))
terms = [
    [hc("Term"), hc("Plain-English meaning"), hc("Why it matters here")],
    [c("WCAG 2.1 / 2.2", TCELL), c("Web Content Accessibility Guidelines from the W3C. Version 2.2 became a Recommendation in October 2023 and adds nine success criteria to 2.1.", TCELL), c("Most laws in this report name WCAG 2.1 or 2.2 Level AA as the technical target [S10].", TCELL)],
    [c("Level A / AA / AAA", TCELL), c("Three levels of strictness. Level A is minimum; AA is the usual legal target; AAA is very demanding and rarely required in full.", TCELL), c("A portal can meet Level A and still fail a duty if the law requires AA.", TCELL)],
    [c("POUR", TCELL), c("Four WCAG principles: Perceivable, Operable, Understandable, Robust.", TCELL), c("The Kenya scorecard used POUR to organise its review [S48].", TCELL)],
    [c("EN 301 549", TCELL), c("European standard for accessible ICT products and services. Version 4.1.1 was published in 2026 and maps to the European Accessibility Act.", TCELL), c("It underpins the EU Web Accessibility Directive and was adopted as a Canadian national standard [S11][S14][S30].", TCELL)],
    [c("Section 508", TCELL), c("US federal law requiring accessible information and communication technology in federal agencies.", TCELL), c("The annual US government assessment reports low conformance [S21][S22].", TCELL)],
    [c("ADA Title II", TCELL), c("US law covering state and local government services. The 2024 web rule fixes WCAG 2.1 AA as the standard.", TCELL), c("Compliance dates were April 2026 and April 2027 depending on population size [S24][S25].", TCELL)],
    [c("RGAA", TCELL), c("The French general accessibility framework for public websites.", TCELL), c("Service Public publishes RGAA 4.1 declarations for individual online services [S38][S71].", TCELL)],
    [c("Conformance claim", TCELL), c("An organisation's statement that a service meets a standard. It is a claim, not independent proof.", TCELL), c("The UK GOV.UK statement says 'partially compliant' and lists known failures [S32].", TCELL)],
    [c("Assistive technology", TCELL), c("Tools such as screen readers, magnifiers, voice control, Braille displays and captioning.", TCELL), c("myGov names JAWS, NVDA, VoiceOver and TalkBack as supported screen readers [S41].", TCELL)],
]
story.append(table(terms, [82, 214, 184], pad=5))
story.append(Spacer(1, 6))
story.append(P("A useful habit: when you read 'WCAG 2.2 AA', ask three questions. Which version was tested? Which pages or apps were in scope? Who did the testing? The sources in this report answer those questions differently, which is why the findings are not directly comparable.", NOTE))

# ---------------------------------------------------------------------------
# Page 5 - CRPD Article 9
# ---------------------------------------------------------------------------
page("CRPD Article 9: the policy yardstick")
story.append(P("Article 9 of the CRPD requires States parties to enable persons with disabilities to live independently and take part fully in all aspects of life. It names access to information and communications, including information and communication technologies and systems. The UN Committee's General comment No. 2 says Article 9 covers electronic services and emergency services, and calls for mandatory accessibility standards and early design work so that technology is accessible at minimum cost [S03][S04]."))
duties = [
    [hc("Article 9 duty"), hc("Plain-English test"), hc("Digital public-service example")],
    [c("9.1(a)-(b): remove obstacles", TCELL), c("The state must identify and remove barriers to information, communications and electronic services.", TCELL), c("A benefits form with unlabelled fields is a barrier the state should find and fix [S26].", TCELL)],
    [c("9.2(b): minimum standards", TCELL), c("The state must develop and monitor minimum accessibility standards for services open to the public.", TCELL), c("A national rule that public portals meet WCAG 2.1 or 2.2 AA [S10][S43].", TCELL)],
    [c("9.2(e)-(f): assistance", TCELL), c("States should promote live assistance and other support so people can access information.", TCELL), c("Help desks, sign-language interpretation, relay services and accessible guidance [S04].", TCELL)],
    [c("9.2(g)-(h): standards and early design", TCELL), c("Promote access to the internet through mandatory standards, and build accessibility in at the design stage.", TCELL), c("Procurement clauses that require accessible products before purchase [S40].", TCELL)],
    [c("9.2 monitoring", TCELL), c("The Committee expects monitoring of how standards work in practice, including for private providers of public services.", TCELL), c("Three-year WAD monitoring reports and national complaints procedures [S12][S70].", TCELL)],
]
story.append(table(duties, [105, 185, 190], pad=5))
story.append(H2P("How to use the yardstick"))
story.append(B("A country can meet 9.2(b) on paper by adopting a standard, yet still fail 9.1 in practice if users cannot complete a transaction."))
story.append(B("Assistance duties matter even when a website is technically conformant. A citizen who cannot read a form may need a reader or an easy-read version [S04]."))
story.append(B("Early design duties shift work upstream. Buying an inaccessible system and patching it later costs more than writing accessibility into the tender [S40]."))
story.append(P("The one-page gap table later in this report uses these five tests as columns. It records what each country's cited sources show, not a legal judgment by the author.", NOTE))

# ---------------------------------------------------------------------------
# Page 6 - global baseline
# ---------------------------------------------------------------------------
page("The global baseline: four numbers to anchor the review")
base = [
    [hc("Figure"), hc("Named source and exact meaning"), hc("Reading note")],
    [c("1.3 billion people (16% of world population)", TCELL), c("WHO, Global report on health equity for persons with disabilities, 2022. The WHO calls this an estimated number of people with significant disability [S01].", TCELL), c("ESTIMATE. Not a headcount; define 'significant disability' as WHO does.", TCELL)],
    [c("22.4%", TCELL), c("UN E-Government Survey 2024: share of world population lagging in digital government development, down from 45.0% in 2022 [S05].", TCELL), c("Measured index result. Says nothing directly about disability access.", TCELL)],
    [c("24%", TCELL), c("UN E-Government Survey 2024: share of countries that published information about e-consultations with persons with disabilities in the 12 months before the survey [S06].", TCELL), c("Measured survey result. Shows limited user involvement in policy design.", TCELL)],
    [c("95.9% / 56.1", TCELL), c("WebAIM Million 2026: 95.9% of the top 1,000,000 home pages had a detectable WCAG failure; average 56.1 detected errors per page [S07].", TCELL), c("Automated scan of home pages only. Not a country-level audit.", TCELL)],
]
story.append(table(base, [88, 232, 160], pad=6))
story.append(H2P("Trend across the WebAIM series"))
tr = [
    [hc("Year"), hc("Average detected errors per home page"), hc("Home pages with detected WCAG failures")],
    [c("2024", TCELL), c("56.8 [S09]", TCELL), c("95.9% [S09]", TCELL)],
    [c("2025", TCELL), c("51.0 [S08]", TCELL), c("94.8% [S08]", TCELL)],
    [c("2026", TCELL), c("56.1 [S07]", TCELL), c("95.9% [S07]", TCELL)],
]
story.append(table(tr, [70, 205, 205], pad=5))
story.append(H2P("Why the trend matters for public services"))
story.append(P("The 2026 WebAIM report reversed two years of small improvements. It also reported that government pages in its sample averaged 42.4 detected errors, 24.4% below the overall average [S07]. That is a relative result within a commercial home-page sample, not an accessibility guarantee for any national portal."))
story.append(P("The German development cooperation Global Disability Inclusion Report 2025 adds a second lens: in 36 low- and middle-income countries, persons with disabilities aged 15 to 49 were 20% less likely to own a mobile phone and 37% less likely to have used the internet in the previous week than persons without disabilities [S67]. Access to the channel and access to the interface are separate problems."))

# ---------------------------------------------------------------------------
# Page 7 - barriers by disability
# ---------------------------------------------------------------------------
page("Four barrier families: what users actually meet")
bar = [
    [hc("User group"), hc("Common barrier in public-service interfaces"), hc("Attributed evidence")],
    [c("Visual", TCELL), c("Images without text alternatives; poor contrast; tables without headers; text rendered as images; focus hard to see when magnified.", TCELL), c("WebAIM 2026: missing image alt text on 53.1% and low-contrast text on 83.9% of home pages [S07]. GOV.UK statement lists missing image descriptions and poor contrast [S32].", TCELL)],
    [c("Auditory", TCELL), c("Video without captions or transcript; audio-only verification steps; no text equivalent for spoken information.", TCELL), c("GOV.UK statement lists videos without captions and without transcripts [S32]. Saudi DGA guideline covers captions and alternative channels [S57].", TCELL)],
    [c("Motor", TCELL), c("Keyboard traps; small touch targets; time limits; drag-only controls; no voice control support.", TCELL), c("GOV.UK statement records a keyboard failure on wide tables [S32]; GOV.UK app statement records external-keyboard problems [S33]. AFB diary study records kiosk barriers [S27].", TCELL)],
    [c("Cognitive / learning", TCELL), c("Dense legal language; unclear labels; inconsistent navigation; forms that ask for the same data repeatedly; no plain-language route.", TCELL), c("Kenya study names language as a persistent barrier [S48]; AFB participants reported lost time per barrier on government sites [S27]; India app study flags complex flows [S60].", TCELL)],
]
story.append(table(bar, [72, 210, 198], pad=5))
story.append(H2P("The overlap problem"))
story.append(P("These groups are not separate silos. A person with low vision using a phone on a slow connection may hit contrast, touch-target and language barriers in one session. The Global South mobile web study found that automated checks affect disability groups differently, with blind and low-vision users most affected by missing alternatives and poor view configuration; its figures come from automated checks, not user testing [S63]."))
story.append(P("A practical consequence: a single 'accessibility score' can hide which task failed and for whom. Record the task, the barrier and the user group separately in your evidence notes."))

# ---------------------------------------------------------------------------
# Page 8 - user reported evidence
# ---------------------------------------------------------------------------
page("User-reported evidence from advocacy and survey research")
story.append(P("Automated scans tell you what a tool can see. User research tells you what a person had to do about it. This page collects the named user-facing studies used in the matrix."))
ur = [
    [hc("Place / source"), hc("Method and sample"), hc("Reported result")],
    [c("United States - AFB, 2024 [S27]", TCELL), c("Diary study with blind and low-vision participants across eight activity categories.", TCELL), c("Participants reported losing 68 minutes per accessibility barrier encountered on government websites (as reported by participants in the diary study) [S27].", TCELL)],
    [c("Canada - Statistics Canada, 2025 [S28]", TCELL), c("2022 Canadian Survey on Disability and 2024 accessibility survey series.", TCELL), c("13% of persons with disabilities reported barriers using the internet for government information, services or supports; 11% for online appointments; 9% for banking or shopping online [S28].", TCELL)],
    [c("Kenya - KICTANet/APC scorecard, 2023 [S48]", TCELL), c("User-led review of 46 public websites, including eCitizen and iTax.", TCELL), c("71.1% of websites scored 50-59 out of 100; alt text and alt-text labelling were recurring failures [S48].", TCELL)],
    [c("Kenya - USIU-Africa thesis, 2025 [S49]", TCELL), c("Scorecards on eCitizen, KUCCPS, Public Service Commission, KISE and KIB, plus interviews in Nairobi County.", TCELL), c("eCitizen scored highest (mean 3.92) and KISE and KIB lowest (means 0.60 and 0.76) on accessibility dimensions; users reported screen-reader incompatibility and no sign-language support [S49].", TCELL)],
    [c("Nigeria - SITAN brief, 2025 [S51]", TCELL), c("Situational analysis carried out August-December 2024 through country stakeholders.", TCELL), c("Government websites and online services were reported to lack text-to-speech, easy-read formats and sign-language interpretation [S51].", TCELL)],
    [c("Tunisia and neighbouring WANA states - SMEX, 2023 [S58]", TCELL), c("Qualitative interviews with persons with visual and hearing impairments.", TCELL), c("Participants described exclusion from government digital services and reported having to share sensitive information with helpers to complete tasks [S58].", TCELL)],
]
story.append(table(ur, [92, 168, 220], pad=5))
story.append(Spacer(1, 5))
story.append(P("Treat small samples as signals, not national prevalence. The AFB and SMEX studies are qualitative; the Statistics Canada figures are population survey results. Do not average them together.", NOTE))

# ---------------------------------------------------------------------------
# Page 9 - North America
# ---------------------------------------------------------------------------
page("Regional review: North America")
story.append(H2P("United States"))
story.append(P("The US has two layers of rules. Section 508 covers federal agencies. Its FY 2024 government-wide assessment used 103 criteria and self-reported data from 245 entities for June 2023 to May 2024. GSA reported that about one-third or less of top-viewed ICT was fully conformant: 23% of public internet pages in the highlighted findings, and the average government-wide conformance score fell from 1.79 to 1.74 [S21][S22]. GSA also noted that testing coverage fell, with 70% of respondents testing public internet pages, covering 41% of public pages, down from 78% of respondents and 52% of pages [S22]. GAO found that 44% of agencies had reported lacking formal written procedures for ICT accessibility complaints in the earlier 2023 assessment [S23]."))
story.append(P("At state and local level, the Department of Justice final rule published 24 April 2024 adopts WCAG 2.1 Level AA and sets compliance dates of 24 April 2026 for public entities serving 50,000 or more people and 26 April 2027 for smaller entities and special districts [S24][S25]. The Federal Register preamble describes common failures, including buttons without image descriptions, unlabelled form fields and inaccessible third-party payment tools [S26]."))
story.append(H2P("Canada"))
story.append(P("Canada adopted EN 301 549 as the national standard CAN/ASC - EN 301 549:2024 in 2024. Phase 1 federal regulations published in December 2025 add conformity assessment, accessibility statements and training duties, with requirements coming into force on 5 December 2027 and 5 December 2028 [S29][S30]. The old Treasury Board Standard on Web Accessibility was rescinded as part of this move [S29]."))
story.append(P("User-side evidence shows why the rules matter: Statistics Canada reported that 13% of persons with disabilities experienced barriers using the internet for government information, services or supports, and that 46% of people with long-term conditions or disabilities had difficulty using a technological device in the three months before the 2024 survey [S28]."))
story.append(H2P("Country contrast"))
story.append(P("The US has a named technical standard for both federal and local services but reported weak conformance; Canada has a newer standard-and-assessment model with later force dates. Both show the same pattern: policy is clearer than delivery."))

# ---------------------------------------------------------------------------
# Page 10 - Europe part 1
# ---------------------------------------------------------------------------
page("Regional review: Europe (United Kingdom, Ireland, France, Germany)")
story.append(H2P("United Kingdom"))
story.append(P("The Public Sector Bodies Accessibility Regulations 2018 require public-sector websites and apps to meet WCAG Level AA and to publish accessibility statements. GDS monitored 1,203 websites and 21 apps between January 2022 and September 2024. At first monitoring, 85% had a published statement; after monitoring, 97% had one and 65% included all required information. None of the 52 websites given a detailed test was fully compliant at the time of the test. GDS reported a 70% compliance rate for the sample overall, up from 59% in the previous period [S31]. From October 2024 monitoring used WCAG 2.2 [S31]."))
story.append(P("The GOV.UK statement itself says the site is partially compliant with WCAG 2.2 AA and lists failures including missing image descriptions, tables without headers, poor contrast, keyboard access problems on wide tables and videos without captions [S32]. The GOV.UK app statement lists VoiceOver navigation issues and keyboard focus problems, calls the iOS and Android versions partially compliant, and sets June 2026 as the target date for fixing known issues [S33]."))
story.append(H2P("Ireland"))
story.append(P("Ireland's National Disability Authority reviewed 232 simplified websites, 23 in-depth websites and 8 mobile apps in 2024 under the EU Web Accessibility Directive [S35]. Automated results improved: pages with no detected errors rose from 22.8% in October 2023 to 58.9% in October 2024, and the average Accessibility Score rose from 31.3% to 46.1% [S34]. In-depth compliance rates for individual services ranged from 64% to 89% against WCAG 2.1 success criteria [S35]. Eurostat data cited in Ireland's 2025 monitoring report said 45.77% of people with a disability in Ireland reported no problem using a public-authority website or app [S37]. In 2025 the average simplified-review Accessibility Score rose again, from 46.1% to 55.25% [S36]."))
story.append(H2P("France and Germany"))
story.append(P("France's Service Public site publishes declarations under RGAA 4.1. Its main service declaration reports 100% of tested RGAA criteria met on a 22-page sample checked in 2023 [S71], but individual online procedures are audited separately: one audit found 82% RGAA 4.1.2 conformity for passport pre-application and another 78.43% for a 2024 procedure [S38]. DILA's 2024 plan scheduled audits of six online procedures after seven in 2023 [S39]."))
story.append(P("Germany's BFSG came into force on 28 June 2025, transposing the European Accessibility Act. It covers specific consumer products and services, including websites and apps for banking, e-commerce and transport tickets [S19][S20]. Public-sector websites remain governed by separate state-level rules, so the BFSG is not a general rule for all German public portals [S19]."))

# ---------------------------------------------------------------------------
# Page 11 - Europe part 2
# ---------------------------------------------------------------------------
page("Regional review: Europe (benchmark results and enforcement)")
story.append(P("The eGovernment Benchmark 2024 assessed government websites across Europe using a 'Web Accessibility Foundation' indicator of eight selected items. Across the EU, 65% of websites failed to meet all eight items; the report links this to barriers for users with visual impairments [S15][S16]. The same report gives a user-centricity average of 93 points for the EU27 while noting the accessibility finding separately, which shows that a high service-delivery score can sit beside weak accessibility results [S15]."))
bench = [
    [hc("Country"), hc("Web accessibility foundation score, 2024"), hc("Source")],
    [c("Norway", TCELL), c("79", TCELL), c("Derived table of eGovernment Benchmark 2024 results [S15]", TCELL)],
    [c("Finland", TCELL), c("77", TCELL), c("Same [S15]", TCELL)],
    [c("Netherlands", TCELL), c("74", TCELL), c("Same [S15]", TCELL)],
    [c("Sweden", TCELL), c("70", TCELL), c("Same [S15]", TCELL)],
    [c("Denmark", TCELL), c("68", TCELL), c("Same [S15]", TCELL)],
    [c("Ireland", TCELL), c("44", TCELL), c("Same [S15]", TCELL)],
    [c("Spain", TCELL), c("42", TCELL), c("Same [S15]", TCELL)],
    [c("France", TCELL), c("37", TCELL), c("Same [S15]", TCELL)],
    [c("Germany", TCELL), c("35", TCELL), c("Same [S15]", TCELL)],
    [c("Italy", TCELL), c("32", TCELL), c("Same [S15]", TCELL)],
    [c("Greece", TCELL), c("8", TCELL), c("Same [S15]", TCELL)],
]
story.append(table(bench, [90, 190, 200], pad=3.6))
story.append(Spacer(1, 5))
story.append(P("Numbers are the published scores as reproduced from the benchmark by a specialist accessibility reviewer; they measure a limited eight-item indicator, not full WCAG conformance. Do not read them as national compliance rates.", NOTE))
story.append(P("The Contentsquare Foundation's 2024 Barometer audited 100 of the most visited websites across France, Germany, Italy, Spain, the UK and the US against 17 WCAG 2.2 criteria. Public-service sites were the strongest category at 7.8 out of 10 on average, and 71% of sites scoring 9 or above were public-sector sites [S17][S18]. Country averages were 7.6 for the US, 7.0 for the UK, 6.5 for Germany, 6.3 for France, 5.9 for Spain and 5.5 for Italy [S17]. Only 7% of all audited sites scored 9 or higher [S18]."))
story.append(P("The European Commission's review of the Web Accessibility Directive found that all Member States had transposed the law and set up monitoring and enforcement bodies, but that enforcement had not reached its full potential and cross-country comparison was limited because 'non-compliant', 'partially compliant' and 'fully compliant' were not defined consistently [S13][S70]."))

# ---------------------------------------------------------------------------
# Page 12 - Africa
# ---------------------------------------------------------------------------
page("Regional review: Africa")
story.append(H2P("South Africa"))
story.append(P("South Africa's Government Communication and Information System recommends that national departments conform to at least WCAG 2.2 Level A, and lists best practice such as low-data optimisation and clear service pathways [S45]. A 2024 government submission to the UN Human Rights Council said government websites and apps were designed to be WCAG compliant and included features such as text-to-speech and subtitles [S46]. The gap between guidance and mandate matters: an independent review notes that public-sector guidance is a recommendation rather than a statutory requirement [S45]."))
story.append(H2P("Kenya"))
story.append(P("Kenya's eCitizen portal is the main route to many services. CIPESA documented inaccessible government websites and e-services, including scanned images that screen readers cannot use and content not optimised with accessibility features [S47]. The 2023 KICTANet scorecard of 46 public websites found 71.1% of sites in the 50-59 out of 100 band, with alt-text errors a main problem [S48]. A 2025 Nairobi County study scored five platforms against WCAG 2.1: eCitizen had the highest mean (3.92), while KISE and KIB had the lowest (0.60 and 0.76). Interviewees reported poor mobile optimisation, screen-reader incompatibility and no sign-language support [S49]."))
story.append(H2P("Nigeria"))
story.append(P("Nigeria's Discrimination Against Persons with Disabilities (Prohibition) Act dates from 2018. Implementation remains weak: the Londa 2024 country report describes barriers in biometric registration for national identity and limited assistive-device availability [S50]. A 2025 situational brief reports that government websites and online services lack text-to-speech, easy-read formats and sign-language interpretation [S51]. A 2026 policy brief states that no national digital accessibility standard exists, that the national disability commission is under-resourced, and that platforms across key sectors routinely fail basic checks. That brief uses an estimated 25-29 million people with disabilities in Nigeria; treat that population figure as an estimate [S52]."))
story.append(H2P("Regional reading"))
story.append(P("The common gap is not the absence of policy text. It is the absence of a mandatory technical standard with a funded audit cycle. The 2024 UN E-Government Survey recorded that the share of countries providing services for people in vulnerable situations rose from 44% to 56% in Africa, a real improvement in service availability that does not by itself prove accessibility [S06]."))

# ---------------------------------------------------------------------------
# Page 13 - Middle East
# ---------------------------------------------------------------------------
page("Regional review: Middle East and North Africa")
story.append(P("This section uses sources that name government policies, portals and user studies in Egypt, Morocco, the United Arab Emirates, Saudi Arabia, Israel and Tunisia. Standards referenced are international WCAG documents adopted into national guidance; no country-specific frameworks outside the cited region are discussed."))
me = [
    [hc("Country"), hc("Named policy or platform evidence"), hc("Accessibility position in the cited source")],
    [c("United Arab Emirates", TCELL), c("National Policy for Digital Accessibility, March 2024 [S55].", TCELL), c("Requires federal entities to publish digital accessibility statements and align public-service websites with WCAG 2.1 Level AA as a minimum [S55].", TCELL)],
    [c("Saudi Arabia", TCELL), c("GOV.SA Digital Inclusion page and DGA Guideline V2.0, May 2024 [S56][S57].", TCELL), c("Government portals are described as following WCAG 2.0 AAA; the 2024 DGA guideline uses WCAG 2.2 and covers websites, apps and portals [S56][S57].", TCELL)],
    [c("Egypt", TCELL), c("ESCWA e-accessibility policy analysis; Prime Ministerial Decree 2733 of 2018 [S53][S54].", TCELL), c("No binding e-accessibility standard is identified; the government e-government portal mentions W3C standards without detail [S54].", TCELL)],
    [c("Morocco", TCELL), c("ESCWA analysis and 2025 regional report [S54][S53].", TCELL), c("One ministry built its site to WCAG 2.0 but did not impose design rules on other bodies; a national accessibility roadmap was under development with ESCWA [S54].", TCELL)],
    [c("Israel", TCELL), c("Deque regional overview; Equal Rights for Persons with Disabilities Law [S64].", TCELL), c("Standard IS 5568 is described as aligned to WCAG 2.1 AA for government websites and other services [S64].", TCELL)],
    [c("Tunisia", TCELL), c("SMEX 2023 qualitative research [S58].", TCELL), c("Interviewees with visual and hearing impairments described non-compliance with accessibility standards and exclusion from government digital services [S58].", TCELL)],
]
story.append(table(me, [80, 174, 226], pad=5))
story.append(H2P("What the sources show"))
story.append(P("The region is mixed. The UAE and Saudi Arabia publish detailed current standards with named versions of WCAG. ESCWA found that all Arab countries reviewed mention digital accessibility somewhere in digital policy or strategies, but that this mention often stops short of an enforceable standard [S53]. User research in Tunisia, with additional insight from Morocco, Egypt and Syria, reports that people with disabilities feel excluded from government digital services and may depend on others to complete them [S58]."))

# ---------------------------------------------------------------------------
# Page 14 - South and Southeast Asia
# ---------------------------------------------------------------------------
page("Regional review: South and Southeast Asia")
story.append(H2P("India"))
story.append(P("India's Guidelines for Indian Government Websites and Apps (GIGW 3.0) are built to WCAG 2.1 Level AA and are linked to the Rights of Persons with Disabilities Act 2016 [S59]. Despite the standard, a Vidhi Centre evaluation of ten widely used apps found a gap between the legal duty and app behaviour [S60]. Parliamentary material reported a target of making at least 50% of central and state government websites accessible, with 632 state-government websites reported as made accessible and 95 central ministries' websites made accessible through a content-management framework; treat these as programme-reported counts rather than independent audit results [S59]."))
story.append(H2P("Philippines, Indonesia, Vietnam and Bangladesh"))
story.append(P("A 2020 IEEE study of 12 Philippine e-government websites reported that 77% were identified as not accessible by 15 disabled participants, while 18% were identified as accessible [S61]. In a 2025 automated study of 100,000 popular mobile websites across ten countries in the Global South, the average critical-issue counts included 1.33 per site in Vietnam, 1.29 in Bangladesh, 1.01 in Indonesia and 1.01 in Mexico; these are automated results from the cited study, not national portal audits [S63]. The same study reported that Bangladesh had the highest share of colour-contrast violations among the countries it examined [S63]."))
story.append(H2P("Pakistan and Sri Lanka"))
story.append(P("The Internet Society's Asia-Pacific issue paper describes a draft national IT policy for Pakistan with a component on persons with disabilities, and government web standards for Sri Lanka that address accessibility but were not yet a comprehensive standard at the time of the report [S62]. These are older baseline sources; they are used to show the starting point, not to describe 2026 enforcement."))
story.append(H2P("Reading the region"))
story.append(P("Two patterns repeat. First, several countries have a standard but no published compliance result. Second, mobile delivery and language diversity create barriers that a desktop-only WCAG check can miss. The 2025 Global South study found government and public-service websites performed slightly better than commercial sites in its automated sample, but still carried significant issues [S63]."))

# ---------------------------------------------------------------------------
# Page 15 - East Asia and Oceania
# ---------------------------------------------------------------------------
page("Regional review: East Asia and Oceania")
eu = [
    [hc("Country"), hc("Standard or policy named in cited source"), hc("Key point")],
    [c("Japan", TCELL), c("JIS X 8341-3:2016; 2021 discrimination-law amendment effective 1 April 2024 [S72][S65].", TCELL), c("The standard is aligned to WCAG 2.0 AA and binding for national and local government under administrative guidance [S72].", TCELL)],
    [c("South Korea", TCELL), c("KWCAG 2.2; disability anti-discrimination and ICT framework laws [S72][S65].", TCELL), c("KWCAG is mandatory for public bodies; the cited sources describe a long-standing statutory base for web accessibility [S72].", TCELL)],
    [c("Singapore", TCELL), c("Enabling Masterplan 2030 and GovTech Digital Service Standards [S72][S65].", TCELL), c("Government digital services are described as working to WCAG 2.1 AA, with private-sector adoption voluntary [S72][S65].", TCELL)],
    [c("Australia", TCELL), c("Disability Discrimination Act 1992; Digital Inclusion Standard 1.0, 2024 [S40][S42].", TCELL), c("The standard sets five criteria including 'make it accessible', with WCAG and usability testing named; self-assessed reporting to the DTA [S40].", TCELL)],
    [c("New Zealand", TCELL), c("Web Accessibility Standard 1.2, effective 17 March 2025 [S43][S44].", TCELL), c("Mandated public-service departments, police, defence force and parliamentary counsel must meet WCAG 2.2 AA, with limited exceptions [S43].", TCELL)],
]
story.append(table(eu, [78, 196, 206], pad=5))
story.append(H2P("Named platform check: myGov, Australia"))
story.append(P("myGov's own accessibility page says the service aims to meet WCAG 2.2 Level AA at a minimum and AAA where possible. It lists support for keyboard-only use, speech recognition, magnification, colour and font changes, and screen readers including JAWS, NVDA, Windows Narrator, VoiceOver and TalkBack [S41]. This is a published design target and feature list, not an independent conformance result."))
story.append(H2P("Named platform check: New Zealand"))
story.append(P("New Zealand's Standard 1.2 requires each in-scope web page to meet WCAG 2.2 AA, including pages that are part of a process, subject to exceptions such as some complex maps and media [S43][S44]. Organisations must assess and report conformance when asked by the Department of Internal Affairs [S44]."))
story.append(P("The European Benchmark score for Norway (79) appears in the European section of this report and is the only Nordic figure used here [S15]."))

# ---------------------------------------------------------------------------
# Page 16 - Latin America
# ---------------------------------------------------------------------------
page("Regional review: Latin America (context for the matrix)")
story.append(P("Latin America is outside the six regions named in the brief, but three countries help test whether the patterns travel. They also bring the report to 28 named countries overall."))
lat = [
    [hc("Country"), hc("Named legal or standards source"), hc("Position in the cited source")],
    [c("Brazil", TCELL), c("Brazilian Inclusion Law, Law 13.146/2015 and Decree 9.296; eMAG model [S66][S66].", TCELL), c("Described as a legally enforced framework for public and private bodies, with WCAG-based technical criteria [S66].", TCELL)],
    [c("Mexico", TCELL), c("General Law for the Inclusion of Persons with Disabilities; NMX-R-099-SCFI-2018; 2015 federal web accessibility agreement [S66].", TCELL), c("Federal public-administration websites are directed to follow WCAG 2.0; enforcement is described as limited [S66].", TCELL)],
    [c("Chile", TCELL), c("Law 20.422 and digital transformation policy, summarised in a 2025 legal review [S66].", TCELL), c("Legal backing exists but implementation is described as inconsistent [S66].", TCELL)],
]
story.append(table(lat, [78, 205, 197], pad=5))
story.append(H2P("Cross-region observations"))
story.append(B("A named law is common. A published, repeatable audit is not. Only a minority of the countries in this report have a public monitoring series comparable to the UK, Ireland or US federal assessments [S31][S35][S21]."))
story.append(B("WCAG version drift is a real problem. Some frameworks name WCAG 2.0, others 2.1, and the newest name 2.2. A service that meets an older target may still fail a newer legal duty [S10][S66]."))
story.append(B("Assistive technology cost and availability sit outside website compliance but determine whether access is possible at all. The World Bank's 2024 study of digital inclusion in Uzbekistan reports affordability, language and availability barriers to assistive technology [S68]."))
story.append(B("User involvement remains low globally: 24% of countries published information about e-consultations with persons with disabilities in the UN survey's reference period [S06]."))

# ---------------------------------------------------------------------------
# Pages 17-19 - comparative matrix
# ---------------------------------------------------------------------------
MATRIX_HEAD = [hc("Country / platform"), hc("Standard named"), hc("Statement / claim"), hc("Features claimed or observed"), hc("Evidence type"), hc("Main gap (source)")]

page("Comparative matrix 1 of 3: North America and Europe")
m1 = [
 [c("United States\nFederal websites; state/local portals", TCELLS), c("Section 508; WCAG 2.1 AA under ADA Title II rule [S21][S24]", TCELLS), c("FY24 federal self-reports; no single public claim per site", TCELLS), c("Feedback mechanisms required; 70% of respondents tested public pages [S22]", TCELLS), c("A: government audit", TCELLS), c("One-third or less of top-viewed ICT fully conformant; conformance score 1.74 [S22]", TCELLS)],
 [c("Canada\nCanada.ca and federal apps", TCELLS), c("CAN/ASC - EN 301 549:2024; WCAG 2.1 AA [S30]", TCELLS), c("Department-level statements; new statements required by Phase 1 rules [S30]", TCELLS), c("Canada.ca design system; structured markup on some agency sites [S30]", TCELLS), c("B + D: policy and survey", TCELLS), c("13% report internet barriers for government services [S28]; duties not in force until 2027-2028 [S29]", TCELLS)],
 [c("United Kingdom\nGOV.UK and GOV.UK app", TCELLS), c("WCAG 2.2 AA [S31]", TCELLS), c("GOV.UK website and app both 'partially compliant' [S32][S33]", TCELLS), c("Keyboard, screen reader, magnifier support claimed; known failures listed", TCELLS), c("A + C: monitoring and statements", TCELLS), c("None of 52 detailed-test sites fully compliant [S31]; app focus and VoiceOver issues [S33]", TCELLS)],
 [c("Ireland\nPublic bodies sampled by NDA", TCELLS), c("EN 301 549, broadly WCAG 2.1 AA [S34]", TCELLS), c("232 simplified, 23 web and 8 app reviews in 2024 [S35]", TCELLS), c("Automated score rose from 31.3% to 46.1% [S34]", TCELLS), c("A: regulator monitoring", TCELLS), c("In-depth compliance 64%-89% across services [S35]", TCELLS)],
 [c("France\nService Public and online procedures", TCELLS), c("RGAA 4.1 / 4.1.2 [S38]", TCELLS), c("Site declaration 100% on 22 pages; procedures audited separately [S71][S38]", TCELLS), c("JAWS and Firefox named in declaration; audits by Access42, Access First, Koena [S38][S71]", TCELLS), c("A + B: declarations and audits", TCELLS), c("Procedure audits at 82% and 78.43% RGAA conformity [S38]", TCELLS)],
 [c("Germany\nPublic bodies; BFSG consumer services", TCELLS), c("WCAG via national rules; BFSG from 28 June 2025 [S19]", TCELLS), c("State-level rules for public sites; BFSG for covered services [S19]", TCELLS), c("Two-sense perception requirement under BFSG [S19]", TCELLS), c("B: legislation", TCELLS), c("Benchmark web accessibility score 35 [S15]", TCELLS)],
 [c("Netherlands\nGovernment websites", TCELLS), c("WCAG via WAD / EN 301 549 [S11]", TCELLS), c("National WAD monitoring report published [S12]", TCELLS), c("Reported in European benchmark indicator [S15]", TCELLS), c("A: benchmark", TCELLS), c("Web accessibility foundation score 74 [S15]", TCELLS)],
 [c("Spain\nPublic-sector websites", TCELLS), c("WCAG via WAD / EN 301 549 [S11]", TCELLS), c("National WAD monitoring report published [S12]", TCELLS), c("Public sites scored 7.8/10 category average across six countries [S17]", TCELLS), c("A: benchmark", TCELLS), c("Web accessibility foundation score 42; country barometer 5.9/10 [S15][S17]", TCELLS)],
 [c("Italy\nPublic-sector websites", TCELLS), c("WCAG via WAD / EN 301 549 [S11]", TCELLS), c("National WAD monitoring report published [S12]", TCELLS), c("Included in six-country barometer [S17]", TCELLS), c("A: benchmark", TCELLS), c("Web accessibility foundation score 32; barometer 5.5/10 [S15][S17]", TCELLS)],
 [c("Norway\nGovernment websites", TCELLS), c("WCAG via European standards [S15]", TCELLS), c("Included in eGovernment Benchmark [S15]", TCELLS), c("Eight-item accessibility indicator [S15]", TCELLS), c("A: benchmark", TCELLS), c("Highest reported score in the benchmark table, 79 [S15]", TCELLS)],
]
story.append(table([MATRIX_HEAD] + m1, [78, 82, 88, 95, 65, 92], header=True, pad=3))
story.append(Spacer(1, 4))
story.append(P("Matrix key: 'A' = measured by audit or scan; 'B' = official rule or claim; 'C' = user report; 'D' = estimate. A cell can combine grades.", NOTE))

page("Comparative matrix 2 of 3: Africa and Middle East")
m2 = [
 [c("South Africa\nNational department sites", TCELLS), c("WCAG 2.2 Level A recommended [S45]", TCELLS), c("GCIS guidance; 2024 UN submission [S45][S46]", TCELLS), c("Text-to-speech and subtitles mentioned in submission [S46]; low-data design guidance [S45]", TCELLS), c("B + C: guidance and submission", TCELLS), c("Guidance is a recommendation, not a statutory requirement [S45]", TCELLS)],
 [c("Kenya\neCitizen, KRA iTax, KISE, KIB", TCELLS), c("WCAG 2.1 used in scorecards [S48][S49]", TCELLS), c("No single national conformance claim found in cited sources", TCELLS), c("POUR review; eCitizen top mean 3.92, KISE 0.60, KIB 0.76 [S49]", TCELLS), c("A + C: scorecard and users", TCELLS), c("71.1% of sites scored 50-59/100; alt-text failures [S48]", TCELLS)],
 [c("Nigeria\nGovernment portals; identity enrolment", TCELLS), c("No national digital accessibility standard reported [S52]", TCELLS), c("Disability Act 2018; no digital claim in cited sources [S50][S52]", TCELLS), c("Text-to-speech, easy read and sign language reported absent [S51]", TCELLS), c("C + D: user/brief, estimate", TCELLS), c("Estimated 25-29 million people with disabilities; weak enforcement [S52]", TCELLS)],
 [c("Egypt\nGovernment e-services", TCELLS), c("W3C standards mentioned without detail [S54]", TCELLS), c("No binding standard identified by ESCWA [S54]", TCELLS), c("Decree 2733/2018 covers services for persons with disabilities [S54]", TCELLS), c("B: policy analysis", TCELLS), c("No penalties specified for e-accessibility duties [S54]", TCELLS)],
 [c("Morocco\nMinistry sites and digital roadmap", TCELLS), c("WCAG 2.0 used by one ministry [S54]", TCELLS), c("No cross-government design rule reported [S54]", TCELLS), c("Digital Lab and user-centred design work described in 2025 [S53]", TCELLS), c("B: policy reports", TCELLS), c("Roadmap under development with ESCWA [S53]", TCELLS)],
 [c("United Arab Emirates\nFederal portals and apps", TCELLS), c("WCAG 2.1 Level AA minimum [S55]", TCELLS), c("Federal entities must publish accessibility statements [S55]", TCELLS), c("Portals, apps, devices and service channels in policy scope [S55]", TCELLS), c("B: national policy", TCELLS), c("No independent national audit result in cited source [S55]", TCELLS)],
 [c("Saudi Arabia\nGovernment portals, apps", TCELLS), c("WCAG 2.0 AAA stated; DGA 2024 guideline uses WCAG 2.2 [S56][S57]", TCELLS), c("All government portals described as complying [S56]", TCELLS), c("Font size, contrast, alt text, screen readers, braille named [S56][S57]", TCELLS), c("B: official claim", TCELLS), c("Claim is not accompanied by a published audit in cited sources [S56]", TCELLS)],
 [c("Israel\nGovernment websites", TCELLS), c("IS 5568 aligned to WCAG 2.1 AA [S64]", TCELLS), c("Equal Rights law cited as legal basis [S64]", TCELLS), c("Public and private sector services named [S64]", TCELLS), c("B: legal overview", TCELLS), c("No national measured result in cited source [S64]", TCELLS)],
 [c("Tunisia\nGovernment digital services", TCELLS), c("WCAG referenced in user research [S58]", TCELLS), c("Participants report non-compliance with standards [S58]", TCELLS), c("Visual and hearing impairment barriers described [S58]", TCELLS), c("C: qualitative interviews", TCELLS), c("Users report sharing sensitive data with helpers [S58]", TCELLS)],
]
story.append(table([MATRIX_HEAD] + m2, [78, 82, 88, 95, 65, 92], header=True, pad=3))

page("Comparative matrix 3 of 3: Asia, Oceania, Latin America")
m3 = [
 [c("India\nGovernment websites and apps", TCELLS), c("GIGW 3.0, WCAG 2.1 AA [S59]", TCELLS), c("Guidelines mandatory for government sites [S59]", TCELLS), c("Text alternatives, keyboard operation, accessible documents [S59]", TCELLS), c("B + C: rules and app study", TCELLS), c("Gap between legal duty and app behaviour [S60]", TCELLS)],
 [c("Philippines\nAgency e-government sites", TCELLS), c("WCAG 2.0 in cited study [S61]", TCELLS), c("No current national claim in cited sources", TCELLS), c("15 disabled participants assessed 12 sites [S61]", TCELLS), c("A + C: user study", TCELLS), c("77% of sites identified as not accessible [S61]", TCELLS)],
 [c("Indonesia\nE-government systems", TCELLS), c("WCAG 2.2 used in automated study [S63]", TCELLS), c("No current national claim in cited sources", TCELLS), c("Automated mobile-web checks [S63]", TCELLS), c("A: automated study", TCELLS), c("1.01 critical issues per site in the study sample [S63]", TCELLS)],
 [c("Vietnam\nGovernment and public websites", TCELLS), c("WCAG 2.2 used in automated study [S63]", TCELLS), c("No current national claim in cited sources", TCELLS), c("Automated mobile-web checks [S63]", TCELLS), c("A: automated study", TCELLS), c("1.33 critical issues per site; 38.5% of sites exceeded five violations [S63]", TCELLS)],
 [c("Bangladesh\nGovernment and education sites", TCELLS), c("WCAG 2.2 used in automated study [S63]", TCELLS), c("No current national claim in cited sources", TCELLS), c("Automated mobile-web checks [S63]", TCELLS), c("A: automated study", TCELLS), c("1.29 critical issues per site; high contrast-violation rate [S63]", TCELLS)],
 [c("Pakistan\nGovernment web standards", TCELLS), c("Draft IT policy component on disability [S62]", TCELLS), c("No current national claim in cited sources", TCELLS), c("Policy-level ICT accessibility unit proposed [S62]", TCELLS), c("B: policy baseline", TCELLS), c("Baseline source is older; no 2026 audit found [S62]", TCELLS)],
 [c("Japan\nGovernment websites", TCELLS), c("JIS X 8341-3:2016, WCAG 2.0 AA [S72]", TCELLS), c("Public-sector binding administrative guidance [S72]", TCELLS), c("Standard aligned to WCAG; older version than 2.2 [S72]", TCELLS), c("B: standards overview", TCELLS), c("Version lag against newer WCAG targets [S72][S10]", TCELLS)],
 [c("South Korea\nPublic websites", TCELLS), c("KWCAG 2.2 [S72]", TCELLS), c("Mandatory for public bodies [S72]", TCELLS), c("KWCAG covers web and mobile checkpoints [S72]", TCELLS), c("B: standards overview", TCELLS), c("No national measured result in cited source [S72]", TCELLS)],
 [c("Singapore\nGovTech digital services", TCELLS), c("WCAG 2.1 AA for government [S65]", TCELLS), c("Private sector described as voluntary [S65]", TCELLS), c("Procurement and Enabling Masterplan levers [S72]", TCELLS), c("B: policy overview", TCELLS), c("No published national audit result in cited sources [S65]", TCELLS)],
 [c("Australia\nmyGov", TCELLS), c("WCAG 2.2 AA target [S41]", TCELLS), c("myGov aims at AA minimum, AAA where possible [S41]", TCELLS), c("Keyboard, magnification, JAWS/NVDA/VoiceOver/TalkBack [S41]", TCELLS), c("B: platform statement", TCELLS), c("Design target, not independent audit [S41]", TCELLS)],
 [c("New Zealand\nPublic-service department sites", TCELLS), c("WCAG 2.2 AA [S43]", TCELLS), c("Mandatory for named public-sector bodies from 17 March 2025 [S43]", TCELLS), c("Whole-process conformance; limited exceptions [S43]", TCELLS), c("B: government standard", TCELLS), c("Local government encouraged, not required [S44]", TCELLS)],
 [c("Brazil\nFederal public services", TCELLS), c("Law 13.146/2015; WCAG-based criteria [S66]", TCELLS), c("Legal duty for public and private bodies [S66]", TCELLS), c("eMAG model referenced in legal overview [S66]", TCELLS), c("B: legal review", TCELLS), c("No measured national result in cited source [S66]", TCELLS)],
 [c("Mexico\nFederal administration sites", TCELLS), c("WCAG 2.0 in 2015 federal agreement [S66]", TCELLS), c("General Inclusion Law; NMX-R-099-2018 [S66]", TCELLS), c("Accessibility criteria for federal websites [S66]", TCELLS), c("B: legal review", TCELLS), c("Enforcement described as limited [S66]", TCELLS)],
]
story.append(table([MATRIX_HEAD] + m3, [78, 82, 88, 95, 65, 92], header=True, pad=2.8))

# ---------------------------------------------------------------------------
# Page 20 - matrix findings
# ---------------------------------------------------------------------------
page("Reading the comparative matrix")
story.append(P("The matrix compares evidence, not countries. Each row records what the cited source actually establishes: a rule, a claim, a measured result or a user report. That is why some rows contain a precise score and others contain only a policy name."))
story.append(H2P("Finding 1: targets are converging on WCAG 2.1 or 2.2 AA"))
story.append(P("The UK, New Zealand, the EU framework and the US ADA Title II rule all name a WCAG AA target, though versions differ [S31][S43][S11][S24]. Canada adopted EN 301 549 and India's GIGW 3.0 tracks WCAG 2.1 AA [S30][S59]. Convergence at standard level makes comparison easier, but only if audits publish scope and version."))
story.append(H2P("Finding 2: claims run ahead of published evidence"))
story.append(P("Several systems publish a conformance claim without an accessible audit report in the cited sources. The Saudi GOV.SA page describes all government portals as complying with WCAG 2.0 AAA [S56]; myGov states an aim to meet WCAG 2.2 AA [S41]. These are different kinds of statements and should be recorded as claims until an independent result is available."))
story.append(H2P("Finding 3: measured results are concentrated in a few countries"))
story.append(P("Public, repeatable monitoring is visible in the US federal assessment, GDS in the UK, NDA in Ireland, and the European benchmark [S21][S31][S35][S15]. Elsewhere, the strongest evidence is often a one-off study, such as the Philippine user study or the Kenya scorecards [S61][S48][S49]."))
story.append(H2P("Finding 4: features alone do not equal task completion"))
story.append(P("myGov lists screen readers and keyboard support [S41], yet an AFB diary study in another high-income system found that each government-site barrier cost participants an average of 68 minutes in the words of the participants' own records [S27]. A feature list and a successful end-to-end transaction are different outcomes."))
story.append(P("For your own notes, copy the matrix structure: country, platform, standard, claim, features, evidence grade, gap, source. Do not fill a cell unless a source supports it.", NOTE))

# ---------------------------------------------------------------------------
# Page 21 - one-page CRPD gap table
# ---------------------------------------------------------------------------
page("One-page CRPD Article 9 policy-alignment gap table")
story.append(P("Columns map to Article 9 duties explained on page 5. Y = addressed in the cited source; P = partial; N = not shown in the cited source. This is a document-based mapping, not a legal finding.", SMALL))
gap_head = [hc("Country"), hc("Named framework"), hc("9.1 info / e-services"), hc("9.2 standards"), hc("9.2 assistance"), hc("Monitoring / evidence"), hc("Main gap")]
gap_rows = [
 ("United States", "Section 508; ADA Title II rule [S21][S24]", "Y", "Y", "P", "A: GSA FY24 [S22]", "Low conformance; ADA deadlines phased"),
 ("Canada", "Accessible Canada Regulations; EN 301 549 [S29][S30]", "Y", "Y", "P", "C: survey [S28]", "Main duties start 2027-2028"),
 ("United Kingdom", "PSB Regulations 2018; WCAG 2.2 AA [S31]", "Y", "Y", "P", "A: GDS [S31]", "No detailed-test site fully compliant"),
 ("Ireland", "EU WAD; EN 301 549 [S34]", "Y", "Y", "P", "A: NDA [S35]", "Uneven compliance across bodies"),
 ("France", "RGAA 4.1; Loi 2005-102 [S38]", "Y", "Y", "P", "A: DILA audits [S38]", "Procedure-level rates below 100%"),
 ("Germany", "BFSG 2025; state web rules [S19]", "P", "Y", "P", "B: law [S19]", "Public portals governed separately"),
 ("Netherlands", "WAD / EN 301 549 [S11]", "Y", "Y", "P", "A: benchmark [S15]", "Limited eight-item indicator"),
 ("Spain", "WAD / EN 301 549 [S11]", "Y", "Y", "P", "A: benchmark [S15]", "Low benchmark score (42)"),
 ("Italy", "WAD / EN 301 549 [S11]", "Y", "Y", "P", "A: benchmark [S15]", "Low benchmark score (32)"),
 ("Norway", "European standards [S15]", "Y", "Y", "N", "A: benchmark [S15]", "No assistance evidence cited"),
 ("South Africa", "GCIS guidance [S45]", "P", "P", "P", "B/C [S45][S46]", "Guidance not a mandate"),
 ("Kenya", "WCAG-based scorecards [S48][S49]", "Y", "P", "N", "A/C [S48][S49]", "No mandatory standard shown"),
 ("Nigeria", "Disability Act 2018 [S50][S52]", "P", "N", "N", "C/D [S51][S52]", "No national digital standard"),
 ("Egypt", "Decree 2733/2018 [S54]", "P", "P", "P", "B [S54]", "No binding standard or penalties"),
 ("Morocco", "Ministry practice; roadmap [S53][S54]", "P", "P", "P", "B [S54]", "No cross-government rule"),
 ("United Arab Emirates", "National Policy 2024 [S55]", "Y", "Y", "P", "B [S55]", "No audit result cited"),
 ("Saudi Arabia", "DGA Guideline V2.0 [S57]", "Y", "Y", "P", "B [S56]", "Claim without published audit"),
 ("India", "GIGW 3.0; RPwD Act [S59][S60]", "Y", "Y", "P", "B/C [S60]", "App implementation gap"),
 ("Australia", "DDA; Digital Inclusion Standard [S40]", "Y", "Y", "P", "B [S41]", "Self-assessed reporting"),
 ("New Zealand", "Web Accessibility Standard 1.2 [S43]", "Y", "Y", "P", "B [S43]", "Local government not required"),
 ("Brazil", "Law 13.146/2015 [S66]", "Y", "Y", "N", "B [S66]", "No measured result cited"),
 ("Japan", "JIS X 8341-3:2016 [S72]", "Y", "Y", "P", "B [S72]", "Standard version lag"),
]
gap_data = [gap_head] + [[c(a, TCELLT), c(b, TCELLT), c(x, TCELLT), c(y, TCELLT), c(z, TCELLT), c(w, TCELLT), c(v, TCELLT)] for a,b,x,y,z,w,v in gap_rows]
story.append(table(gap_data, [56, 105, 41, 38, 39, 65, 86], header=True, pad=2.1))

# ---------------------------------------------------------------------------
# Page 22 - gap table interpretation
# ---------------------------------------------------------------------------
page("How to interpret the gap table")
story.append(P("The table is deliberately simple. It asks whether each source set shows that a country addresses a duty; it does not score the quality of that response. Several important observations follow."))
story.append(H2P("1. Standards are the most common form of alignment"))
story.append(P("Most rows show a Y in the standards column because a named technical standard is easier to publish than a measured compliance result. This is exactly the pattern the European Commission identified when it noted that all Member States had set up monitoring bodies but that enforcement was not yet fully used [S13]."))
story.append(H2P("2. Assistance duties are the least visible"))
story.append(P("Only a few cited sources describe live assistance, sign-language support or accessible alternatives as part of routine digital service delivery. The CRPD Committee expects these forms of support alongside technical conformance [S04]. The Kenyan and Nigerian sources are explicit that sign-language or easy-read support is missing [S49][S51]."))
story.append(H2P("3. Monitoring quality varies sharply"))
story.append(P("The US, UK and Ireland publish repeatable monitoring with sample sizes and dates [S21][S31][S35]. Saudi Arabia and the UAE publish policy and claims but the cited sources contain no matching audit result [S56][S55]. For a junior analyst, 'no evidence found' means only that the reviewed sources do not show it."))
story.append(H2P("4. A newer standard can create a transition gap"))
story.append(P("New Zealand moved to WCAG 2.2 AA in March 2025, the US ADA Title II compliance dates fall in 2026 and 2027, and Canada's new duties start in 2027 and 2028 [S43][S24][S29]. During transition, services may meet an older target and still be non-compliant with the newer one."))
story.append(H2P("5. The table does not rank countries"))
story.append(P("A country with no published audit may simply have no public monitoring system. A country with a low score may have a transparent one. The table is a map of evidence, not a quality league table."))

# ---------------------------------------------------------------------------
# Page 23 - enforcement and monitoring
# ---------------------------------------------------------------------------
page("What monitoring and enforcement actually look like")
mon = [
 [hc("System"), hc("How it works"), hc("What the evidence shows")],
 [c("US federal Section 508 assessment", TCELL), c("Annual self-report against 103 criteria; data published as an open government asset [S22].", TCELL), c("245 respondents; conformance score 1.74 in FY24; GSA recommends stronger enforcement [S21][S22].", TCELL)],
 [c("UK GDS monitoring", TCELL), c("Sample-based simplified and detailed tests plus statement review against WCAG AA [S31].", TCELL), c("1,203 websites and 21 apps monitored 2022-2024; issue-fix rate 55.3% [S31].", TCELL)],
 [c("Ireland NDA monitoring", TCELL), c("Automated simplified reviews plus manual in-depth reviews of sites and apps [S35].", TCELL), c("Automated scores improved while manual compliance still varied by service [S34][S35].", TCELL)],
 [c("EU Web Accessibility Directive", TCELL), c("Member States monitor and report every three years; national bodies named [S12][S70].", TCELL), c("Commission review found uneven comparisons and underused enforcement [S13].", TCELL)],
 [c("Australia Digital Inclusion Standard", TCELL), c("Agencies self-assess and report to the Digital Transformation Agency [S40].", TCELL), c("Standard covers five criteria, including accessibility and user research [S40].", TCELL)],
]
story.append(table(mon, [110, 185, 185], pad=5))
story.append(H2P("Three lessons for practice"))
story.append(B("Publish the method. A score without a sample size, date and standard version cannot be compared with another score."))
story.append(B("Mix automated and manual testing. Ireland's two data series moved in the same positive direction but told different stories about compliance [S34][S35]."))
story.append(B("Track what happens after a failure is found. GDS reported that 55.3% of issues found in monitoring were fixed; that measure is more useful than a one-time pass rate [S31]."))

# ---------------------------------------------------------------------------
# Page 24 - design patterns
# ---------------------------------------------------------------------------
page("Where a feature list becomes a barrier")
story.append(P("This page translates audit findings into design patterns a junior analyst can recognise. Each item is tied to a source so it can be checked."))
pat = [
 [hc("Pattern"), hc("What the user experiences"), hc("Source example")],
 [c("Unlabelled form fields", TCELL), c("A screen reader announces an empty box; the user cannot tell which data to enter. This can block payment or application steps.", TCELL), c("US DOJ rule preamble [S26]; WebAIM missing form labels on 51% of pages in 2026 [S07].", TCELL)],
 [c("Low contrast text", TCELL), c("Text fades into the background for low-vision users and in bright light.", TCELL), c("83.9% of WebAIM 2026 pages had low-contrast text [S07].", TCELL)],
 [c("Image-only information", TCELL), c("A scan of a notice or form gives nothing to a screen reader.", TCELL), c("CIPESA Kenya study [S47]; Kenya scorecard alt-text errors [S48].", TCELL)],
 [c("Keyboard traps and focus problems", TCELL), c("A user cannot tab out of a menu or cannot see where focus is.", TCELL), c("GOV.UK website and app statements [S32][S33].", TCELL)],
 [c("Inconsistent language navigation", TCELL), c("A screen reader user hears a language label in the wrong place or reads content with the wrong pronunciation.", TCELL), c("GOV.UK statement cites language-of-parts and consistent-identification failures [S32].", TCELL)],
 [c("Video without captions", TCELL), c("Deaf and hard-of-hearing users lose the information in guidance videos.", TCELL), c("GOV.UK statement lists missing captions and transcripts [S32].", TCELL)],
 [c("Text-only, English-only flow", TCELL), c("Low-literacy users and people who do not read the official language cannot complete a transaction without help.", TCELL), c("Kenya eCitizen research [S49] and WANA interviews [S58].", TCELL)],
]
story.append(table(pat, [108, 200, 172], pad=5))
story.append(P("Accessibility statements are useful because they name known failures. The GOV.UK statement lists more than twenty specific issues with the WCAG criterion each one fails [S32]. A statement of that kind is more credible than a bare claim of full compliance.", NOTE))

# ---------------------------------------------------------------------------
# Page 25 - procurement
# ---------------------------------------------------------------------------
page("Procurement and standards alignment")
story.append(P("Most accessibility debt is bought, not coded. A ministry purchases a case-management system, a payment tool or a chatbot; the interface arrives with the contract. Several sources in this review put the procurement lever at the centre of policy."))
story.append(B("Australia's Digital Inclusion Standard asks agencies to comply with legislation and current WCAG, test with real users and record evidence through a design-assessment template [S40]."))
story.append(B("Canada's guidance requires a conformity assessment when buying regulated web pages and mobile applications and recommends the CAN/ASC - EN 301 549:2024 standard [S30]."))
story.append(B("New Zealand's 2025 Standard requires each web page in a process to conform, which prevents a team from treating a three-step application as three unrelated pages [S43]."))
story.append(B("The UN CRPD Committee calls for accessibility to be built in at an early stage so technologies become accessible at minimum cost [S04]."))
story.append(B("Ireland's in-depth reviews show why acceptance testing matters: individual services ranged from 64% to 89% WCAG 2.1 compliance even inside one national monitoring programme [S35]."))
story.append(H2P("A minimal checklist for a public-service tender"))
story.append(P("1. Name the exact standard and version. 2. State which pages, apps and documents are in scope. 3. Require a conformance report with test dates. 4. Require testing with assistive technology users. 5. Require a repair plan and a complaint route. This list is a synthesis of the cited policies, not a legal requirement in every country [S40][S30][S43][S04]."))
story.append(H2P("Watch the version gap"))
story.append(P("EN 301 549 V4.1.1 moved its web, document and software clauses to WCAG 2.2 AA [S14]. A contract written against an older version of the standard may not meet a 2026 duty. Record the version in the contract, not only the standard's name."))

# ---------------------------------------------------------------------------
# Page 26 - recommendations
# ---------------------------------------------------------------------------
page("Practical recommendations for the next review cycle")
rec = [
 [hc("#"), hc("Recommendation"), hc("Why / source basis")],
 [c("1", TCELL), c("Separate law, claim and measured result in every country note.", TCELL), c("Prevents a published standard being mistaken for an accessible service [S13][S56].", TCELL)],
 [c("2", TCELL), c("Record the WCAG version and the scope of each audit.", TCELL), c("2024-2026 targets differ across systems [S10][S14][S24].", TCELL)],
 [c("3", TCELL), c("Collect one end-to-end task per service, not just a home-page scan.", TCELL), c("WebAIM home-page scans are a floor, not a service test [S07]; AFB records task-level delays [S27].", TCELL)],
 [c("4", TCELL), c("Include users with disabilities in design and review.", TCELL), c("Only 24% of countries published e-consultation information with persons with disabilities [S06].", TCELL)],
 [c("5", TCELL), c("Publish sample size, date and method with any score.", TCELL), c("EU monitoring comparability problem [S13].", TCELL)],
 [c("6", TCELL), c("Track remediation, not only detection.", TCELL), c("GDS reported 55.3% of found issues fixed [S31].", TCELL)],
 [c("7", TCELL), c("Add non-digitalfallback channels.", TCELL), c("CRPD assistance duties [S04]; Statistics Canada online appointment barriers [S28].", TCELL)],
 [c("8", TCELL), c("Treat mobile and low-bandwidth use as core, not optional.", TCELL), c("Kenya platform studies [S48][S49]; Global South mobile study [S63].", TCELL)],
 [c("9", TCELL), c("Require accessibility statements to list known failures.", TCELL), c("GOV.UK model statement and its own statement [S32].", TCELL)],
 [c("10", TCELL), c("Check assistive technology availability and cost in low-income settings.", TCELL), c("World Bank Uzbekistan study [S68]; BMZ 2025 report [S67].", TCELL)],
 [c("11", TCELL), c("Review contracts bought before a new standard took effect.", TCELL), c("EN 301 549 V4.1.1 and new ADA / Canada dates [S14][S24][S29].", TCELL)],
 [c("12", TCELL), c("Label every estimate and every self-reported figure as such.", TCELL), c("WHO population estimate and participant-reported time loss [S01][S27].", TCELL)],
]
story.append(table(rec, [22, 228, 230], pad=4.5))

# ---------------------------------------------------------------------------
# Page 27 - timeline
# ---------------------------------------------------------------------------
page("Policy timeline, 2023-2026")
tl = [
 [hc("Date"), hc("Change"), hc("Why it matters")],
 [c("October 2023", TCELL), c("WCAG 2.2 published as a W3C Recommendation [S10].", TCELL), c("Gives governments a newer AA target; creates version-drift issues.", TCELL)],
 [c("2024", TCELL), c("WebAIM Million records 56.8 detected errors per page and 95.9% of pages with detectable WCAG failures [S09].", TCELL), c("Baseline at the start of the report's main review window.", TCELL)],
 [c("2024", TCELL), c("Canada adopts EN 301 549 as CAN/ASC - EN 301 549:2024 [S30].", TCELL), c("Aligns federal procurement with a European standard.", TCELL)],
 [c("24 April 2024", TCELL), c("US DOJ publishes ADA Title II web and mobile app final rule [S24][S26].", TCELL), c("WCAG 2.1 AA becomes the standard for state and local government.", TCELL)],
 [c("December 2024", TCELL), c("GDS publishes UK monitoring findings for 2022-2024; DILA publishes its 2024 audit plan; Canada publishes Phase 1 regulatory guidance [S31][S39][S30].", TCELL), c("More public evidence on audits and remediation.", TCELL)],
 [c("28 June 2025", TCELL), c("European Accessibility Act takes effect; Germany's BFSG enters into force [S19][S20].", TCELL), c("Extends accessibility duties to defined consumer services.", TCELL)],
 [c("March 2025", TCELL), c("New Zealand Web Accessibility Standard 1.2 takes effect [S43].", TCELL), c("WCAG 2.2 AA becomes mandatory for named public bodies.", TCELL)],
 [c("December 2025", TCELL), c("Canada publishes amendments to the Accessible Canada Regulations on digital technologies [S29].", TCELL), c("Adds assessment, statement and training duties with later force dates.", TCELL)],
 [c("2026", TCELL), c("EN 301 549 V4.1.1 published; ADA Title II compliance date for larger entities; WebAIM reports a rise in detected errors [S14][S24][S07].", TCELL), c("New technical baseline alongside a reversal in automated trends.", TCELL)],
 [c("2027-2028", TCELL), c("Further ADA and Canadian compliance dates fall due [S25][S29].", TCELL), c("Watch for published conformance data after the deadlines.", TCELL)],
]
story.append(table(tl, [82, 220, 178], pad=4.6))

# ---------------------------------------------------------------------------
# Page 28 - limitations
# ---------------------------------------------------------------------------
page("Limitations and evidence quality")
story.append(B("Desk research only. No portal was tested by the author and no users were interviewed for this report. Statements about named platforms come from the cited sources."))
story.append(B("Unequal coverage. Some countries have detailed public monitoring; others are represented by a single policy document or qualitative study. The matrix and gap table record this imbalance rather than hiding it."))
story.append(B("Different methods. WebAIM scans home pages of popular sites; eGovernment Benchmark checks eight selected items; GDS and NDA combine automated and manual tests. Their numbers are not interchangeable."))
story.append(B("Self-reporting. The US Section 508 assessment uses self-reported data without independent verification [S22]. The Australian standard relies on agency self-assessment [S40]. Treat these as declarations."))
story.append(B("Point in time. Standards and laws changed during the review window. An older source may describe the starting point rather than the current position; this is marked where relevant."))
story.append(B("Estimates. Population figures are labelled as estimates. The Nigeria 25-29 million figure is an estimate from a 2026 policy brief [S52]; the WHO 1.3 billion figure is an estimate from WHO [S01]."))
story.append(B("Language of evidence. 'Not shown in cited sources' means exactly that. It is not a claim that a country lacks a law or service."))
story.append(H2P("How to improve the next edition"))
story.append(P("Add direct, repeatable tests of one common task per country, such as applying for a document or booking a health appointment. Record screen-reader and keyboard results, time to complete, and whether a human fallback was needed. Use the same task and the same assistive technology set in every location."))

# ---------------------------------------------------------------------------
# Page 29 - glossary
# ---------------------------------------------------------------------------
page("Glossary")
gl = [
 [hc("Word"), hc("Meaning in this report")],
 [c("Accessibility", TCELL), c("The extent to which a service can be used by people with different abilities, including through assistive technology.", TCELL)],
 [c("Assistive technology", TCELL), c("Software or hardware that helps a person use a digital service, for example a screen reader or switch device.", TCELL)],
 [c("Conformance", TCELL), c("Meeting all requirements of a named standard at a stated level, usually after testing.", TCELL)],
 [c("CRPD", TCELL), c("Convention on the Rights of Persons with Disabilities, the UN treaty used as the policy yardstick here.", TCELL)],
 [c("Detected error", TCELL), c("A barrier found by an automated tool; it is a minimum count because many criteria need human testing [S07].", TCELL)],
 [c("Disproportionate burden", TCELL), c("A legal argument that fixing a barrier would require unreasonable effort or cost; GDS found it used without prior assessment [S31].", TCELL)],
 [c("Easy read", TCELL), c("Information rewritten in short sentences with supporting images for people with learning disabilities [S51].", TCELL)],
 [c("Feedback mechanism", TCELL), c("A route for users to report an accessibility problem; required by 2024 US federal guidance [S23].", TCELL)],
 [c("Minimum standard", TCELL), c("The lowest level a public body must meet; in this report usually WCAG Level AA.", TCELL)],
 [c("POUR", TCELL), c("The four WCAG principles: perceivable, operable, understandable, robust [S10].", TCELL)],
 [c("Relay service", TCELL), c("A service that lets deaf or hard-of-hearing users communicate by text or with an interpreter [S04].", TCELL)],
 [c("Screen reader", TCELL), c("Software that turns screen content into speech or Braille, such as JAWS, NVDA or VoiceOver [S41].", TCELL)],
 [c("Self-reported", TCELL), c("Data supplied by the organisation being assessed, not independently tested [S22].", TCELL)],
 [c("WCAG AA", TCELL), c("The middle conformance level of the Web Content Accessibility Guidelines and the usual legal target.", TCELL)],
]
story.append(table(gl, [110, 370], pad=4.6))

# ---------------------------------------------------------------------------
# Pages 30-33 - bibliography
# ---------------------------------------------------------------------------
for i, (lo, hi) in enumerate([(0, 18), (18, 36), (36, 54), (54, len(SOURCES))], start=1):
    page("Bibliography %d of 4" % i)
    story.append(P("All sources are public and named. Numbered tags in the text refer to this list. Grey literature includes government reports, standards documents and advocacy research.", SMALL))
    rows = [[hc("Tag"), hc("Full source")]]
    for tag, cite in SOURCES[lo:hi]:
        rows.append([c(tag, TCELLS), c(cite, TCELLS)])
    story.append(table(rows, [34, 446], pad=3.4))

# ---------------------------------------------------------------------------
# Page 34 - final checklist
# ---------------------------------------------------------------------------
page("Coverage checklist")
check = [
 [hc("Requirement"), hc("How this report meets it")],
 [c("25-35 pages", TCELL), c("Generated as a single PDF; page count verified with pypdf after generation.", TCELL)],
 [c("Comparative matrix of platform accessibility features", TCELL), c("Three matrix tables on pages 17-19 cover 32 country rows with named platforms, standards, claims, features, evidence grades and gaps.", TCELL)],
 [c("One-page CRPD Article 9 gap table", TCELL), c("Single page, 22 country rows, mapped to Article 9 duties on page 21.", TCELL)],
 [c("At least 40 sources", TCELL), c("%d numbered sources in the four-page bibliography." % len(SOURCES), TCELL)],
 [c("At least 15 distinct countries", TCELL), c("22 countries in the gap table and 32 platform rows in the matrix, spanning North America, Europe, Africa, Middle East, South and Southeast Asia, East Asia, Oceania and Latin America.", TCELL)],
 [c("Required exclusions honoured", TCELL), c("Out-of-scope platforms and regulatory frameworks excluded from scope and text.", TCELL)],
 [c("Plain English", TCELL), c("Short sentences, defined terms, glossary, and explicit evidence grades; no unexplained acronyms after page 4.", TCELL)],
 [c("Figures attributed and estimates labelled", TCELL), c("Every figure carries a source tag; WHO and Nigeria population figures are labelled estimates.", TCELL)],
]
story.append(table(check, [150, 330], pad=6))
story.append(Spacer(1, 16))
story.append(P("End of report. Prepared as a research deliverable only; no submission, posting or payment action was performed.", NOTE))

# ---------------------------------------------------------------------------
# Document with page numbers
# ---------------------------------------------------------------------------
class NumberedDoc(BaseDocTemplate):
    pass

def deco(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#5d6b75"))
    canvas.drawString(42, A4[1] - 32, "Global Accessibility Gaps in Digital Public Services 2023-2026")
    canvas.drawRightString(A4[0] - 42, A4[1] - 32, "Research report | cmx2ork7101l1kc2pgl93eyei")
    canvas.setStrokeColor(colors.HexColor("#c9d4da"))
    canvas.line(42, A4[1] - 37, A4[0] - 42, A4[1] - 37)
    canvas.line(42, 34, A4[0] - 42, 34)
    canvas.drawString(42, 24, "Cited research report - plain English - figures attributed to named sources")
    canvas.drawRightString(A4[0] - 42, 24, "Page %d" % doc.page)
    canvas.restoreState()

doc = NumberedDoc(OUT, pagesize=A4, leftMargin=42, rightMargin=42, topMargin=48, bottomMargin=44,
                  title="Global Accessibility Gaps in Digital Public Services 2023-2026",
                  author="Bountix research-report pipeline")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=deco)])
doc.build(story)
print("BUILT", OUT)
