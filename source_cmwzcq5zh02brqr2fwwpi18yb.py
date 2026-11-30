#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: policy brief on global regulatory frameworks for
autonomous delivery drones in urban and suburban airspace (as of 31 Dec 2025).

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmwzcq5zh02brqr2fwwpi18yb.py
Outputs: main PDF, one-page checklist PDF, literature appendix PDF.
"""
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmwzcq5zh02brqr2fwwpi18yb"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
CHECK = os.path.join(OUT, "bountix_%s_checklist.pdf" % BID)
LIT = os.path.join(OUT, "bountix_%s_literature_appendix.pdf" % BID)

# ---------------------------------------------------------------------------
# Source register. Primary instruments P1-P28, official guidance G1-G15,
# analyses A1-A5. Every entry was opened or resolved from a public web source.
# ---------------------------------------------------------------------------
PREG = [
 ("P1", "Federal Aviation Administration & US Department of Transportation (2016). Operation and Certification of Small Unmanned Aircraft Systems, final rule, 81 FR 42209 (28 June 2016); effective 29 August 2016. https://www.govinfo.gov/content/pkg/FR-2016-06-28/html/2016-15079.htm"),
 ("P2", "Federal Aviation Administration (2025, current eCFR). 14 CFR Part 107, Small Unmanned Aircraft Systems; §107.31 VLOS, §107.41 airspace authorisation, §107.200-107.205 waivers. https://www.ecfr.gov/current/title-14/chapter-II/subchapter-C/part-107"),
 ("P3", "Federal Aviation Administration & Transportation Security Administration (2025). Normalizing Unmanned Aircraft Systems Beyond Visual Line of Sight Operations, notice of proposed rulemaking, 90 FR 38212 (7 August 2025); comment period closed 7 October 2025; not a final rule in 2025. https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations"),
 ("P4", "Federal Aviation Administration (2021). Remote Identification of Unmanned Aircraft, final rule, 86 FR 4390 (15 January 2021); effective date delayed to 21 April 2021 by 86 FR 13629 (10 March 2021). https://www.govinfo.gov/content/pkg/FR-2021-01-15/html/2020-28948.htm ; https://www.govinfo.gov/content/pkg/FR-2021-03-10/html/2021-04882.htm"),
 ("P7", "European Commission (2019). Commission Implementing Regulation (EU) 2019/947 on the rules and procedures for the operation of unmanned aircraft, OJ L 152 (11 June 2019); applicable from 31 December 2020. https://eur-lex.europa.eu/eli/reg_impl/2019/947/oj/eng"),
 ("P8", "European Commission (2020). Commission Implementing Regulation (EU) 2020/639 amending 2019/947 as regards standard scenarios STS-01 and STS-02, OJ L 150 (13 May 2020). https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:32020R0639"),
 ("P9", "European Commission (2021). Commission Implementing Regulation (EU) 2021/664 on a regulatory framework for the U-space, OJ L 139, p. 161 (23 April 2021); applies from 26 January 2023. https://eur-lex.europa.eu/eli/reg_impl/2021/664/oj/eng"),
 ("P10", "European Parliament & Council of the EU (2016). Regulation (EU) 2016/679 (General Data Protection Regulation), OJ L 119, p. 1 (4 May 2016). https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng"),
 ("P12", "European Parliament & Council of the EU (2004). Regulation (EC) No 785/2004 on insurance requirements for air carriers and aircraft operators, OJ L 138, p. 1 (30 April 2004), Article 7: 0.75 million SDR third-party cover for MTOM < 500 kg. https://eur-lex.europa.eu/eli/reg/2004/785/oj/eng"),
 ("P14", "UK Parliament (2016). The Air Navigation Order 2016, SI 2016/765 (as amended). https://www.legislation.gov.uk/uksi/2016/765/contents/made"),
 ("P17", "UK Parliament (2005). The Civil Aviation (Insurance) Regulations 2005, SI 2005/1089; in force 30 April 2005. https://www.legislation.gov.uk/uksi/2005/1089/made"),
 ("P18", "UK Parliament (2018). Data Protection Act 2018 (UK GDPR framework). https://www.legislation.gov.uk/ukpga/2018/12/contents/enacted"),
 ("P19", "Japan (1952). Civil Aeronautics Act, Act No. 231 of 15 July 1952 (official English translation). https://www.japaneselawtranslation.go.jp/en/laws/view/4039/en"),
 ("P22", "Japan (2003). Act on the Protection of Personal Information, Act No. 57 of 2003 (official English translation). https://www.japaneselawtranslation.go.jp/en/laws/view/2616/en"),
 ("P24", "Australia (1998). Civil Aviation Safety Regulations 1998, Part 101 - Unmanned aircraft and rockets (Federal Register of Legislation). https://www.legislation.gov.au/F1998B00220"),
 ("P25", "Civil Aviation Safety Authority (2019). Part 101 (Unmanned Aircraft and Rockets) Manual of Standards 2019, registered 9 April 2019. https://www.legislation.gov.au/F2019L00593/latest/text"),
 ("P28", "Australia (1988). Privacy Act 1988 (Cth), Australian Privacy Principles. https://www.legislation.gov.au/C2004A03712/latest/text"),
]
GREL = [
 ("G1", "Federal Aviation Administration (2021). Advisory Circular AC 107-2A, Small Unmanned Aircraft Systems, 1 February 2021 (§1.1.3 on privacy-related laws). https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_107-2A.pdf"),
 ("G2", "Federal Aviation Administration (2025). UAS Facility Maps and UAS Data Exchange (LAANC) pages; airspace authorisations under §107.41. https://www.faa.gov/uas/commercial_operators/uas_facility_maps ; https://faa.gov/uas/getting_started/laanc"),
 ("G3", "Federal Aviation Administration (2025). 'What To Know About Drones' - 'The FAA does not regulate privacy, but local privacy laws may apply'. https://www.faa.gov/newsroom/what-know-about-drones"),
 ("G4", "European Data Protection Board (2020). Guidelines 3/2019 on processing of personal data through video devices, version 2.0, adopted 29 January 2020. https://www.edpb.europa.eu/documents/guideline/guidelines-32019-on-processing-of-personal-data-through-video-devices_en"),
 ("G5", "European Aviation Safety Agency (2025). FAQ n.116469, 'Do I need insurance?' - insurance mandatory above 20 kg; lighter drones governed by national law. https://www.easa.europa.eu/en/faq/116469"),
 ("G6", "UK Civil Aviation Authority (2025). Specific Category overview - Operational Authorisation, PDRA01 and UK SORA from 23 April 2025; BVLOS requires authorisation. https://www.caa.co.uk/drones/specific-category/specific-category-overview ; https://www.caa.co.uk/drones/open-category/moving-on-to-more-advanced-flying/beyond-visual-line-of-sight-bvlos/"),
 ("G7", "UK Civil Aviation Authority (2025). Insurance requirements - third-party insurance for all commercial flights; policy must comply with assimilated Regulation (EU) 785/2004. https://caa.co.uk/drones/open-category/moving-on-to-more-advanced-flying/insurance-requirements"),
 ("G8", "UK Information Commissioner's Office (2024). Unmanned Aerial Systems (UAS) / Drones - DPIA, privacy notice, necessity and proportionality under UK GDPR and DPA 2018. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/cctv-and-video-surveillance/guidance-on-video-surveillance-including-cctv/additional-considerations-for-technologies-other-than-cctv/unmanned-aerial-systems-uas-drones/"),
 ("G9", "Japan Civil Aviation Bureau, MLIT (2022). Categories for UAS operation in Japan - Level 4 BVLOS over populated areas inaugurated 5 December 2022. https://www.mlit.go.jp/en/koku/content/001713050.pdf"),
 ("G10", "Japan Civil Aviation Bureau, MLIT (2023). Guidelines for the Safe Flight of Unmanned Aircraft System / UAS, 26 January 2023 (registration, prohibited airspace, privacy of third parties). https://www.mlit.go.jp/en/koku/content/001883935.pdf"),
 ("G11", "ICAO Asia-Pacific Office / Japan Civil Aviation Bureau (2025). Legal framework and status of sUAS, RPAS and AAM in Japan - third-party liability insurance mandatory in principle for specified flights with drones of 25 kg or more from 1 October 2025. https://icao.int/sites/default/files/APAC/Meetings/2025/2025%20UAS%20WS/02-Presentation/Day%201/Day%201%20-%204.Legal%20framework%20and%20status%20of%20sUAS%20RPAS%20AAM%20in%20Japan.pdf"),
 ("G12", "Civil Aviation Safety Authority (2024). Part 101 Micro and excluded RPA operations - Plain English Guide, version 2.2, December 2024; 'no aviation rules that require the owner or operator of an RPA to hold public liability insurance'. https://www.casa.gov.au/sites/default/files/2021-08/part-101-micro-excluded-rpa-operations-plain-english-guide.pdf"),
 ("G13", "Civil Aviation Safety Authority (2025). TMI 2025-03, Broad Area BVLOS Operations, September 2025; four approval pathways commence 15 October 2025; ReOC, RePL and BVLOS flight approval required. https://www.casa.gov.au/broad-area-bvlos-operations ; https://www.casa.gov.au/drones/flight-authorisations/beyond-visual-line-sight-operations"),
 ("G14", "Office of the Australian Information Commissioner (2022/2025). 'Drones' guidance - Privacy Act 1988 and Australian Privacy Principles apply to covered organisations. https://www.oaic.gov.au/privacy/your-privacy-rights/surveillance-and-monitoring/drones"),
 ("G15", "International Civil Aviation Organization APAC / Japan Civil Aviation Bureau (2023). UAS/Drone and AAM Policy in Japan presentation - first Level 4 flight by Japan Post on 24 March 2023, approximately 4.5 km, Okutama Post Office delivery. https://www.icao.int/sites/default/files/APAC/Meetings/2023/2023%20UAS-RPAS%20Webinar/5-Presentations/-Japan-UAS-Drone-and-AAM-Policy-in-Japan.pdf"),
]
ANA = [
 ("A1", "Lee, D., Hess, D.J. & Heldeweg, M.A. (2022). Safety and privacy regulations for unmanned aerial vehicles: a multiple comparative analysis. Technology in Society, 71, 102079. doi:10.1016/j.techsoc.2022.102079. Open copy: https://par.nsf.gov/servlets/purl/10488283"),
 ("A2", "Lieb, T.J. & Sievers, T.F. (2024). A Comparative Analysis of the European U-Space Framework and the US-American UAS Traffic Management (UTM) System. 2024 AIAA DATC/IEEE 43rd Digital Avionics Systems Conference (DASC), pp. 1-9. doi:10.1109/DASC62030.2024.10749258"),
 ("A3", "Wiedemann, M., Liang, M., Keremane, G.B. & Quigley, K. (2024). Advanced Air Mobility: a comparative review of policies from around the world - lessons for Australia. Transportation Research Interdisciplinary Perspectives, 24, 100988. doi:10.1016/j.trip.2023.100988"),
 ("A4", "Tsotra, A. (2024). Critical Comparative Analysis of UAS Legislative Developments. ISPRS Annals of Photogrammetry, Remote Sensing and Spatial Information Sciences, X-4/W4-2024, 223-230. doi:10.5194/isprs-annals-X-4-W4-2024-223-2024"),
 ("A5", "McTegg, S.J., Tarsha Kurdi, F., Simmons, S. & Gharineiat, Z. (2022). Comparative Approach of Unmanned Aerial Vehicle Restrictions in Controlled Airspaces. Remote Sensing, 14(4), 822. doi:10.3390/rs14040822"),
]

# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
ss = getSampleStyleSheet()
NAVY = colors.HexColor("#123047")
TEAL = colors.HexColor("#17607A")
GREY = colors.HexColor("#3C4A55")
LIGHT = colors.HexColor("#F2F6F8")
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9, leading=12.3, spaceAfter=5)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.5, leading=9.7, textColor=GREY)
TINY = ParagraphStyle("tiny", parent=BODY, fontSize=6.4, leading=8.0, spaceAfter=0)
TH = ParagraphStyle("th", parent=TINY, fontName="Helvetica-Bold", textColor=colors.white)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=19.5, textColor=NAVY, spaceAfter=8)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=TEAL, spaceBefore=7, spaceAfter=4)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21, leading=26, textColor=NAVY)
SUB = ParagraphStyle("sub", parent=BODY, fontSize=12, leading=16, textColor=TEAL)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=8.2, leading=10.8, textColor=GREY, leftIndent=8, borderPadding=3)

story = []
def P(t, s=BODY): story.append(Paragraph(t, s))
def H(t): P(t, H1)
def S(t): P(t, H2)
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())
def BUL(items, style=BODY):
    for it in items:
        story.append(Paragraph(it, style, bulletText="•"))

def tbl(data, widths, font=7.2, header=True, zebra=True):
    body = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            st = TH if (header and i == 0) else ParagraphStyle("c", parent=TINY, fontSize=font, leading=font*1.24)
            rr.append(Paragraph(str(cell), st))
        body.append(rr)
    t = Table(body, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#B9C7D0")),
            ("VALIGN",(0,0),(-1,-1),"TOP"),
            ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
            ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]
    if header:
        cmds.append(("BACKGROUND",(0,0),(-1,0),TEAL))
        if zebra:
            for i in range(2, len(data), 2):
                cmds.append(("BACKGROUND",(0,i),(-1,i),LIGHT))
    elif zebra:
        for i in range(1, len(data), 2):
            cmds.append(("BACKGROUND",(0,i),(-1,i),LIGHT))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def decorate(canv, doc, label):
    canv.saveState()
    canv.setStrokeColor(TEAL); canv.setLineWidth(0.6)
    canv.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    canv.setFont("Helvetica", 7); canv.setFillColor(GREY)
    canv.drawString(45, A4[1]-33, label)
    canv.drawRightString(A4[0]-45, A4[1]-33, BID)
    canv.line(45, 32, A4[0]-45, 32)
    canv.drawString(45, 22, "Status as of 31 December 2025 - named public sources - no Bountix submission")
    canv.drawRightString(A4[0]-45, 22, "Page %d" % doc.page)
    canv.restoreState()

def build(path, flow, title, label):
    d = BaseDocTemplate(path, pagesize=A4, leftMargin=45, rightMargin=45,
                        topMargin=52, bottomMargin=42, title=title, author="Policy brief generator")
    f = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
    d.addPageTemplates([PageTemplate(id="all", frames=[f],
                                     onPage=lambda c, doc: decorate(c, doc, label))])
    d.build(flow)

# ===========================================================================
# MAIN BRIEF
# ===========================================================================
SP(38)
P("GLOBAL RULES FOR AUTONOMOUS PARCEL DELIVERY DRONES", TITLE)
SP(6)
P("A plain-language policy brief comparing five jurisdictions, and what one logistics operator must do to comply in two markets", SUB)
SP(18)
tbl([["Field", "Value"],
     ["Bounty reference", BID],
     ["Report date", "30 November 2026"],
     ["Regulatory cut-off", "31 December 2025. Later material is excluded from the comparison and noted only where relevant."],
     ["Scope", "Sub-25 kg autonomous parcel-delivery drones in urban and suburban airspace"],
     ["Jurisdictions", "United States; European Union member states; United Kingdom; Japan; Australia"],
     ["Audience", "Non-specialist managers and policy readers; no aviation law background assumed"],
     ["Citation format", "[Pn] = binding or proposed regulatory instrument; [Gn] = official guidance; [An] = published analysis. Full list in Section 12."],
     ["Companion files", "bountix_%s_checklist.pdf; bountix_%s_literature_appendix.pdf" % (BID, BID)],
     ["Generator", "source_%s.py (reportlab 5.1.0); verified with pypdf 7.2.0" % BID],
     ["Integrity note", "Public sources only. No Bountix submission, no credentials, no personal data, no funds spent."]],
    [122, 383], font=8)
SP(12)
P("<b>Bottom line.</b> All five authorities allow small commercial drones, but none of them treats routine beyond-visual-line-of-sight (BVLOS) parcel delivery as an ordinary permission. The operator must normally add a safety case or risk assessment, an airspace authorisation, a data-protection assessment and an insurance policy. The paperwork differs by country even where the aircraft is identical.")
PB()

# --- Page 2: executive summary ---
H("Executive summary")
BUL([
 "<b>Same technology, different legal doors.</b> A sub-25 kg delivery drone is a 'small UAS' in the United States [P2], sits mainly in the EU 'specific' category [P7], needs a CAA Operational Authorisation in the UK [G6], is a 'Level 4' case in Japan [G9], and is an 'included' remotely piloted aircraft in Australia [P24, G13].",
 "<b>BVLOS is a permission, not a right.</b> Part 107 requires visual line of sight unless the FAA grants a waiver [P2]; the FAA's 2025 proposed Part 108 rule would create a standing route to low-altitude BVLOS but was not final in 2025 [P3]. EU and UK use risk-based authorisations [P7, G6]; Japan licenses Class 1 aircraft and pilots for Level 4 flights [G9, G10]; CASA uses Area Approval pathways and AusSORA [G13].",
 "<b>No-fly zones are layered.</b> Airspace limits sit on top of safety rules. Examples: FAA airspace authorisation via LAANC [G2], EU geographical zones and U-space airspace [P7, P9], UK flight restriction zones and CAA authorisation [P14, G6], Japanese prohibited airspace [P19, G10], and Australian controlled and prescribed areas [P24, G13].",
 "<b>Privacy rules are general, not drone-specific, in most markets.</b> The FAA states plainly that it does not regulate privacy [G3]; EU and UK operators handle identifiable camera or location data under GDPR / UK GDPR [P10, P18, G4, G8]; Japan applies its personal-information statute [P22, G10]; Australia applies the Privacy Act 1988 to covered organisations [P28, G14].",
 "<b>Insurance minima are not comparable at face value.</b> The EU mandates cover above 20 kg and leaves lighter drones to Member States [G5, P7]; the UK requires third-party cover for commercial flights with a statutory floor of 0.75 million SDR for aircraft under 500 kg [G7, P12, P17]; the US and Australia impose no federal aviation insurance minimum [P2, G12]; Japan added a 25 kg threshold from 1 October 2025 [G11].",
 "<b>The compliance burden is front-loaded.</b> Certification, safety case, airspace and privacy work happens before the first paid delivery; thereafter the recurring tasks are flight logs, maintenance, reporting and authorisation renewals [P2, P7, G6, G13].",
 "<b>Comparative research agrees on the gap.</b> Published analyses find safety rules far more developed than privacy rules, and little convergence between regimes [A1, A4, A5]. U-space and US UTM are converging technically but remain separate legal systems [A2].",
 "<b>Practical answer for a two-market operator.</b> Build one global safety management system, then keep two separate authorisation files and two privacy records. The checklist companion lists the concrete steps.",
])
S("How to read this brief")
P("Terms appear in plain language the first time. '[Pn]' points to a law, regulation or official rule; '[Gn]' to official guidance; '[An]' to an independent published analysis. Section 12 lists every source with a public link. No figure in this brief is presented without a named source and year. Where a number is assumed for the worked example, it is labelled 'ASSUMPTION' and shown in Section 10.")
PB()

# --- Page 3: background and method ---
H("1. What these rules actually govern")
P("A delivery drone system has three parts the law treats separately: the <b>aircraft</b> (weight, class, airworthiness or 'acceptance'), the <b>pilot or automation</b> (licence or qualification), and the <b>operation</b> (where, how far, over whom, and with what risk controls). A company may own a compliant aircraft and still lack permission for the trip it wants to fly.")
tbl([["Plain term", "What it means here", "Why it matters"],
     ["VLOS", "Visual line of sight: the pilot can see the drone with unaided eyes [P2, G10].", "The default limit in several regimes."],
     ["BVLOS", "Beyond visual line of sight: the drone flies out of the pilot's direct view.", "Nearly all useful parcel routes need it; almost always needs specific approval."],
     ["Risk assessment", "A written explanation of hazards and controls, e.g. SAIL (EU), UK SORA, AusSORA [P7, G6, G13].", "This is the core document an authority assesses."],
     ["Geofence", "A software boundary that keeps the drone inside a mapped area.", "A useful control, but it does not replace airspace authorisation."],
     ["Operator", "The legal person responsible for the flight, often the company, not the pilot [P14, P24].", "The company holds the certificate, insurance and records."],
     ["Personal data", "Any information about an identifiable person, including a face in camera footage or a traceable flight log [P10, P28].", "Triggers privacy duties even if the cargo is only a parcel."]],
    [78, 230, 197], font=7.4)
S("2. Method and limits")
P("The comparison uses only public, named sources: statutes and regulations on official legislative sites, official regulator pages, and peer-reviewed comparative studies. Status is stated as at 31 December 2025, the cut-off in the brief. The 'authority' column names the body that issues or supervises the permission. The 'class' column names the regulatory category, not a marketing label. Insurance figures are copied in the units used by the source (SDR = Special Drawing Right, an International Monetary Fund unit of account); no currency conversion is assumed.")
P("<b>Limits.</b> This is a policy brief, not legal advice. National implementations inside the EU differ, especially on insurance below 20 kg [G5], so the operator example uses one named Member State (Germany) rather than pretending the EU is uniform. Local rules, state rules and landowner permissions can add duties not captured here. No China-specific framework is used as a primary example; the five named jurisdictions are the whole comparison set.")
PB()

# --- Page 4: matrix ---
H("3. Jurisdiction comparison matrix")
P("Table 1. Regulatory status as at 31 December 2025. Columns follow the brief's required fields. Source codes are defined on page 2 and listed in Section 12.")
matrix = [["Jurisdiction / authority", "Class", "BVLOS status", "Data-privacy rule", "Insurance minimum", "Effective date"],
 ["United States\nFAA; TSA for security [P1-P4]",
  "Small UAS under 25 kg under 14 CFR Part 107; proposed Part 108 adds risk tiers [P2, P3].",
  "Not allowed under the basic rule (§107.31); case-by-case waiver under §107.200; Part 108 BVLOS rule proposed 7 Aug 2025, still not final at cut-off [P2, P3].",
  "FAA does not regulate privacy; state/local law and voluntary best practices apply [G1, G3].",
  "No federal minimum in Part 107; state law may add duties (analyst finding from the rule text [P2, 2025]).",
  "Part 107: 29 Aug 2016 [P1]. Remote ID: 21 Apr 2021 [P4]. Part 108: proposed only [P3]."],
 ["European Union (member states)\nEuropean Commission; EASA; national competent authorities [P7-P9]",
  "Open A1/A2/A3; Specific category with SAIL-based authorisation or STS declaration; Certified; CE classes C0-C6 [P7, P8].",
  "Outside 'open' in practice; Specific authorisation or Light UAS Operator Certificate with BVLOS privileges; STS-02 covers BVLOS to 2 km with limits [P7, P8].",
  "GDPR applies to identifiable imagery, logs and location data; lawful basis, minimisation, DPIA for systematic monitoring [P10, G4].",
  "Mandatory above 20 kg MTOM; below that, national law varies and there is no single EU-wide figure [P7 Art. 14(2)(d), G5].",
  "2019/947 applies from 31 Dec 2020 [P7]; STS from 2020 amendment [P8]; U-space from 26 Jan 2023 [P9]."],
 ["United Kingdom\nCAA; Parliament [P14, P17, P18]",
  "Open, Specific and Certified; PDRA01 covers 250 g-25 kg VLOS; UK SORA for higher risk [G6].",
  "Only with an Operational Authorisation; BVLOS explicitly needs UK SORA-based authorisation from 23 Apr 2025 [G6].",
  "UK GDPR + Data Protection Act 2018; ICO expects DPIA, privacy notice, necessity and limits on continuous recording [P18, G8].",
  "Third-party insurance compulsory for commercial flights; statutory floor 0.75 million SDR for MTOM < 500 kg [G7, P12, P17].",
  "ANO 2016 as amended [P14]; assimilated 2019/947 from 31 Dec 2020; UK SORA route from 23 Apr 2025 [G6]."],
 ["Japan\nMLIT / JCAB; MIC for privacy [P19, P22]",
  "Categories I-III; Level 4 = BVLOS over people; Class 1/2 aircraft certificates and pilot qualifications; 100 g+ registration [G9, G10].",
  "Level 4 permitted since 5 Dec 2022 with Class 1 certified aircraft, Class 1 pilot and flight permission; Japan Post demo flight 24 Mar 2023 [G9].",
  "Act on Protection of Personal Information; MLIT points operators to MIC guidance on drone footage and third-party privacy [P22, G10].",
  "No general mandate below 25 kg; third-party liability required for new permission/approval applications at 25 kg+ from 1 Oct 2025 [G11].",
  "Registration: 20 Jun 2022. Level 4 / certification: 5 Dec 2022 [G9]. Insurance threshold: 1 Oct 2025 [G11]."],
 ["Australia\nCASA; OAIC for privacy [P24, P28]",
  "Micro up to 250 g; excluded up to 2 kg or landholder up to 25 kg; included operations need ReOC + RePL [P24, P25, G12].",
  "BVLOS needs ReOC, RePL with BVLOS/IREX competence and flight approval; four broad-area pathways trialled from 15 Oct 2025 [G13].",
  "Privacy Act 1988 and APPs apply to covered organisations; OAIC guidance addresses drone images [P28, G14].",
  "No aviation rule requires public liability insurance; CASA strongly recommends cover and does not count it as a risk control [G12].",
  "CASR Part 101 / MOS 2019 [P24, P25]; CASA 20/25 from 1 Apr 2025; broad-area BVLOS pathways from 15 Oct 2025 [G13]."]]
tbl(matrix, [84, 90, 104, 92, 82, 53], font=5.45)
SP(7)
P("<b>Read-across.</b> The patterns are similar but the legal hooks differ: the US uses waivers and proposed performance rules; EU/UK use risk-based authorisation; Japan uses category-and-equipment certification; Australia uses operator certification plus area approvals. Comparative studies reach the same conclusion: classification and over-flight rules exist everywhere, but privacy and cross-border consistency lag [A1, A4, A5].", SMALL)
PB()

# --- Page 5: BVLOS ---
H("4. How BVLOS approval works, market by market")
P("For a delivery company, BVLOS is the single most important permission. It is also the least uniform. Regulators ask the same question - can the drone be kept safe when nobody is watching it? - but accept different evidence.")
S("United States: waiver now, rule later")
P("Under Part 107 the pilot must keep the aircraft in visual line of sight [P2]. A certificate of waiver under §107.200 can authorise deviation from §107.31, granted case by case. In August 2025 the FAA and TSA proposed a new Part 108 for low-altitude BVLOS and supporting UTM services, with lighter operations under simpler rules and higher-risk ones needing operational certification [P3]. The proposal closed for comment in October 2025 and was <b>not</b> a final rule by the cut-off; any business case built on it should be labelled as dependent on a future rule.")
S("European Union: risk score plus airspace service")
P("Delivery flights that leave 'open' conditions need a Specific-category operational authorisation based on a risk assessment [P7]. The two standard scenarios add a declaration route: STS-01 for VLOS over a controlled ground area, STS-02 for BVLOS up to 2 km with a visual observer and airspace constraints [P8]. Where a Member State designates U-space airspace, the operator also interacts with U-space services [P9]. Lieb and Sievers (2024) compare this framework directly with US UTM and note converging concepts but separate legal authority [A2].")
S("United Kingdom: one authorisation, two routes")
P("PDRA01 is the simple route for 250 g-25 kg aircraft within VLOS. Anything beyond it - dropping items, BVLOS, crowds - needs a UK SORA-based Operational Authorisation from the CAA, a route that replaced the older Operating Safety Case method on 23 April 2025 [G6]. The Air Navigation Order 2016 supplies the underlying duties [P14].")
S("Japan and Australia: certification plus controlled areas")
P("Japan's 2022 amendment created Level 4 flights over populated areas with a Class 1 certified drone and Class 1 pilot [G9, G10]. The first demonstrated Level 4 delivery was by Japan Post in March 2023 over roughly 4.5 km (figure attributed to ICAO/JCAB, 2023 [G15]). Australia requires a ReOC for included operations, a RePL with BVLOS competence and a flight approval; CASA's TMI 2025-03 added four broad-area pathways for ReOC holders from 15 October 2025, with aircraft under 25 kg among the conditions [G13].")
PB()

# --- Page 6: airspace / no-fly ---
H("5. No-fly zones and access to urban airspace")
P("A no-fly rule is not one map. It is a stack: permanent restricted areas, temporary restrictions, airport-controlled airspace, and local landowner or land-use limits. A geofence can enforce the operator's own boundaries but cannot create legal access.")
tbl([["Jurisdiction", "Where the limits come from", "Practical tool for a delivery operator", "Sources"],
     ["United States", "14 CFR §107.41 requires airspace authorisation in controlled airspace; NOTAMs and temporary flight restrictions sit above it [P2, G2].", "LAANC gives near-real-time authorisation at or below UAS Facility Map altitudes; higher requests go through further coordination [G2].", "P2, G2 (FAA, 2021/2025)"],
     ["European Union", "Member States designate UAS geographical zones; U-space airspace adds service and flight-authorisation duties [P7, P9].", "Check the national zone map and U-space designation for each city; the authorisation must match the zone rules [P7, P9].", "P7, P9 (EC, 2019/2021)"],
     ["United Kingdom", "Air Navigation Order 2016 plus CAA airspace restrictions, including flight restriction zones around protected sites [P14, G6].", "CAA Operational Authorisation sets the geographic scope; segregated danger areas may be used for higher-risk trials [G6].", "P14, G6 (UK Parliament/CAA, 2016/2025)"],
     ["Japan", "Civil Aeronautics Act prohibits flight in defined airspace without permission; densely inhabited areas need approval [P19, G10].", "Use the MLIT drone information system for flight plans and check prohibited airspace before route design [G10].", "P19, G10 (Japan/MLIT, 1952/2023)"],
     ["Australia", "CASR Part 101 controls prescribed and controlled airspace; approvals are needed outside standard conditions [P24, P25].", "ReOC plus airspace or area approvals; broad-area BVLOS pathways exclude operations near controlled aerodromes [G13].", "P24, P25, G13 (CASA, 1998-2025)"]],
    [70, 155, 190, 90], font=6.8)
SP(6)
P("<b>Plain-language warning.</b> A parcel route through a city centre will usually cross several of these layers at once. McTegg and colleagues (2022) compared controlled-airspace rules in five countries and found that most regimes leave gaps in how restrictions are expressed and enforced [A5]. Route design therefore starts with the airspace map, not with the drone.")
PB()

# --- Page 7: data privacy ---
H("6. Privacy for geofenced flight paths and cameras")
P("Geofencing is an aviation control, but the data it creates can be personal data. A route log tied to a named pilot, a camera frame showing a pedestrian, or a delivery photo at a doorstep may all identify a person. The regulator responsible for flight safety is usually <b>not</b> the regulator responsible for that data.")
tbl([["Market", "Legal rule", "What the operator must do", "Source"],
     ["United States", "No FAA privacy regulation; state and local privacy laws, plus voluntary best practices [G1, G3].", "Map privacy laws for each state and city; set a retention rule and a camera-off policy even though no federal aviation rule demands it.", "FAA 2021/2025 [G1, G3]"],
     ["European Union", "GDPR applies to processing of identifiable personal data; systematic monitoring may require a Data Protection Impact Assessment [P10, G4].", "Record a lawful basis, minimise capture, define retention, publish a privacy notice, and complete a DPIA where monitoring is systematic.", "European Parliament & Council 2016 [P10]; EDPB 2020 [G4]"],
     ["United Kingdom", "UK GDPR and Data Protection Act 2018; ICO drone guidance calls for necessity checks, DPIA and privacy notices [P18, G8].", "Show why a drone is needed instead of a ground method; assess bystander capture at altitude; avoid continuous recording without strong justification.", "UK Parliament 2018 [P18]; ICO 2024 [G8]"],
     ["Japan", "Act on the Protection of Personal Information; MLIT cites MIC guidance on publishing drone footage [P22, G10].", "Handle identifiable footage lawfully, state purpose of use, secure the data, and respect third-party privacy and portrait rights.", "Japan 2003 [P22]; MLIT 2023 [G10]"],
     ["Australia", "Privacy Act 1988 and Australian Privacy Principles for covered organisations; OAIC 'Drones' guidance [P28, G14].", "Tell people before capture where required, secure data, and destroy or de-identify it when no longer needed; note the small-business exemption.", "Australia 1988 [P28]; OAIC 2022 [G14]"]],
    [62, 165, 188, 90], font=6.7)
SP(6)
P("<b>What the research says.</b> Lee, Hess and Heldeweg (2022) compared the US, EU and Japan and found safety regulation much more developed than privacy regulation, with many privacy rules borrowed from general digital policy rather than designed for drones [A1]. Tsotra (2024) reached a similar finding across the US, EASA, Japan and Australia [A4]. For a manager this means privacy compliance cannot be copied from the aviation manual; it needs its own owner and records.")
PB()

# --- Page 8: insurance ---
H("7. Insurance mandates compared")
P("Insurance is the most misunderstood item in drone compliance. Some regimes set a statutory floor, some require cover only above a weight threshold, and some leave the choice to the operator. A policy that satisfies one market may not satisfy another.")
tbl([["Market", "Legally required?", "Named minimum or threshold", "Source"],
     ["United States", "No federal insurance requirement in Part 107 [P2].", "None in the federal rule; state law and customer contracts may impose cover (analyst finding from rule text, 2025).", "FAA/eCFR 2025 [P2]"],
     ["European Union", "Yes above 20 kg MTOM; below that, Member States decide [G5, P7].", "EU-level trigger is 20 kg MTOM; no single EU-wide euro amount for lighter aircraft [G5].", "EASA 2025 [G5]; EC 2019 [P7]"],
     ["United Kingdom", "Yes for any commercial flight, and always at 20 kg and above [G7].", "0.75 million SDR third-party cover for aircraft with MTOM under 500 kg, set by Regulation (EC) 785/2004 Article 7 and applied through SI 2005/1089 [P12, P17].", "CAA 2025 [G7]; EU 2004 [P12]; UK 2005 [P17]"],
     ["Japan", "No general mandate; conditional requirement for larger aircraft [G10, G11].", "Third-party liability required for new permission/approval applications involving aircraft of 25 kg or more from 1 October 2025; details declared for higher-risk flights [G11].", "JCAB/ICAO 2025 [G11]; MLIT 2023 [G10]"],
     ["Australia", "No aviation rule requires public liability insurance [G12].", "No statutory minimum; CASA strongly recommends cover and will not treat a policy as a risk-control measure in an application [G12].", "CASA 2024 [G12]"]],
    [68, 142, 190, 105], font=6.8)
SP(6)
P("<b>How to read the numbers.</b> The UK figure is expressed in SDR, not pounds; converting it would be an estimate and is deliberately not done here. The EU and Japanese thresholds are weight triggers, not cover amounts. The US and Australian entries are 'no statutory minimum' findings, not statements that insurance is unnecessary - a crash with a parcel drone can still create very large civil liability.")
PB()

# --- Page 9: operator case US ---
H("8. Compliance impact: mid-sized logistics operator, Market 1 - United States")
P("<b>Hypothetical operator (ASSUMPTION A1, analyst-defined, not a source-derived figure).</b> A regional parcel company runs 12 sub-25 kg drones from two depots, aiming for 60 deliveries per day across suburban and light urban airspace, with a camera used only for navigation and proof of delivery. It has no existing air operator certificate. All numbers in this section that describe the company are assumptions; regulatory requirements are cited.")
S("Certification and operating structure")
tbl([["Step", "What the company must put in place", "Authority / source"],
     ["1. Register and qualify", "Register each aircraft as required; employ or contract a certificated remote pilot in command for each Part 107 flight [P2].", "FAA [P2, 2016/2025]"],
     ["2. Define the concept of operations", "Write routes, altitude, emergency procedure, lost-link behaviour, and maintenance and inspection intervals; this becomes the evidence base for any waiver [P2].", "FAA [P2]"],
     ["3. Obtain airspace access", "Use LAANC for controlled airspace at or below Facility Map altitudes; use further coordination or DroneZone for other requests [G2].", "FAA [G2, 2025]"],
     ["4. Seek BVLOS authority", "Apply for a §107.200 waiver with a safety case; track the proposed Part 108 but do not rely on it as law at the 2025 cut-off [P2, P3].", "FAA [P2, P3]"],
     ["5. Meet Remote ID", "Equip aircraft to meet 14 CFR Part 89 requirements; final rule effective 21 April 2021 [P4].", "FAA [P4, 2021]"],
     ["6. Handle privacy locally", "Because the FAA does not regulate privacy, map state and city rules before each service area and set retention and camera policies [G1, G3].", "FAA guidance [G1, G3]"],
     ["7. Insurance decision", "No federal minimum; set a commercial cover level with the insurer and check state requirements [P2].", "FAA rule text [P2]"]],
    [96, 305, 104], font=7.0)
S("Operational consequence")
P("The company cannot simply 'switch on' BVLOS. Until a waiver is granted, each route must stay inside visual line of sight or be redesigned. A waiver application is an evidence exercise: the authority wants to see how the drone detects other aircraft, what happens after a link loss, and how the ground risk is controlled [P2]. <b>Analyst estimate (labelled):</b> the first market entry is document-heavy, with the highest effort in steps 2, 4 and 6; recurring effort after launch is log keeping, maintenance and renewal of airspace permissions. No time or cost figure is asserted because no cited source supplies one.")
PB()

# --- Page 10: operator case EU + structure ---
H("9. Compliance impact: Market 2 - European Union (Germany), and the two-market structure")
P("Germany is used as the named Member State so that the example does not hide national variation. The EU framework applies across member states, but insurance below 20 kg and geographical zones are national decisions [G5, P7].")
tbl([["Step", "What the company must put in place", "Authority / source"],
     ["1. Choose the category", "A 12 kg parcel drone flying BVLOS over populated areas falls outside 'open'; prepare a Specific-category file [P7].", "EC 2019 [P7]"],
     ["2. Risk assessment", "Produce a SAIL-based safety risk assessment or use a standard scenario if its limits fit; STS-02 permits limited BVLOS only [P7, P8].", "EC 2019/2020 [P7, P8]"],
     ["3. Authorisation or LUC", "Obtain an operational authorisation from the competent national authority, or an LUC with matching privileges for a multi-site operator [P7].", "EC 2019 [P7]"],
     ["4. Airspace and zones", "Check German geographical zones and any U-space designation; align the geofence with the authorised volume [P7, P9].", "EC 2019/2021 [P7, P9]"],
     ["5. Privacy file", "Document lawful basis, data minimisation, retention and a DPIA where camera use amounts to systematic monitoring [P10, G4].", "European Parliament & Council 2016 [P10]; EDPB 2020 [G4]"],
     ["6. Insurance", "Confirm German national requirements for a sub-20 kg commercial drone; the EU mandate alone does not answer this [G5, P7].", "EASA 2025 [G5]"],
     ["7. Registration and pilot", "Register the operator and aircraft and train remote pilots under the applicable national implementation of 2019/947 [P7].", "EC 2019 [P7]"]],
    [96, 305, 104], font=7.0)
S("One safety system, two legal files")
P("The efficient structure is a single company-wide safety management system: one aircraft standard, one maintenance process, one incident-reporting process, one training curriculum. On top of it sit two separate legal files - a US waiver/Part 107 file with LAANC permissions and local privacy mapping; an EU/German Specific-category file with SAIL assessment, German zone checks and a GDPR record. Copying one file into the other market will fail because the legal question each answers is different.")
P("<b>Derived figure (ASSUMPTION A1 + analyst arithmetic).</b> 12 drones x 2 markets = 24 aircraft-side registry entries if the fleet is not transferable between the two legal systems (analyst estimate, not a regulatory requirement). <b>Assumption A2:</b> no aircraft is moved between markets; if one is moved, registration, insurance and authorisation must be re-checked in the destination market.")
PB()

# --- Page 11: risks and plan ---
H("10. Risks, gaps and a practical action plan")
tbl([["Risk", "Why it matters", "Control", "Source"],
     ["BVLOS rule changes", "US Part 108 was still proposed at the 2025 cut-off [P3].", "Keep the waiver file current; revisit the business case when a final rule appears.", "P3 (FAA/TSA, 2025)"],
     ["National variation inside the EU", "Insurance below 20 kg and zone maps are national [G5, P7].", "Maintain a country annex for every market entered.", "G5, P7 (EASA/EC, 2019/2025)"],
     ["Privacy-by-bystander capture", "Camera footage can include people who are not customers [G4, G8].", "Narrow the camera field, shorten retention, document the DPIA.", "EDPB 2020 [G4]; ICO 2024 [G8]"],
     ["Insurance mismatch", "UK statutory floor in SDR is not the same as EU or US practice [P12, G7, P2].", "Buy per-market cover and verify the policy wording against the local rule.", "P12, G7, P2"],
     ["Airspace friction", "Urban routes cross controlled and restricted layers [G2, P9, G13].", "Design routes from the airspace map outward; automate permission checks.", "G2, P9, G13"],
     ["Unverified public claims", "Studies show regulation lags technology and privacy rules are uneven [A1, A4].", "Do not advertise 'fully compliant globally'; claim only named-market compliance.", "A1, A4 (2022/2024)"]],
    [95, 150, 155, 105], font=6.9)
S("Policy recommendations")
BUL([
 "<b>For regulators:</b> publish machine-readable zone maps and a single BVLOS application template per market; keep safety and privacy review separate but simultaneous.",
 "<b>For industry:</b> treat the risk assessment as a living document; record every route change and camera setting change against the authorisation.",
 "<b>For insurers:</b> quote in the local legal unit and state explicitly which regime the policy satisfies; do not assume a generic public-liability form meets aviation rules [G7, G12].",
 "<b>For managers:</b> appoint one named accountable operator per market; the regulator addresses the operator, not the software vendor [P14, P24].",
])
PB()

# --- Page 12: primary references ---
H("11. References - primary regulatory instruments and official guidance")
P("Consistent citation format: [code] issuing body (year), title, identifier or public URL. Codes P = binding or proposed instrument; G = official guidance. All links were public at the time of writing. Section 12 continues with published analyses and assumptions.")
S("Binding or proposed instruments (P)")
for code, txt in PREG:
    P("<b>[%s]</b> %s" % (code, txt.replace("&", "&amp;")), SMALL)
    SP(2)
S("Official guidance and agency materials (G)")
for code, txt in GREL:
    P("<b>[%s]</b> %s" % (code, txt.replace("&", "&amp;")), SMALL)
    SP(2)
PB()

# --- Page 13: literature appendix + assumptions + reproduce ---
H("12. Literature appendix, assumptions and reproducibility")
S("Independent analyses (A)")
for code, txt in ANA:
    P("<b>[%s]</b> %s" % (code, txt), SMALL)
    SP(3)
S("Assumptions and estimates used in this brief")
tbl([["Label", "Statement", "Status"],
     ["ASSUMPTION A1", "12 sub-25 kg drones, two depots, 60 deliveries per day, camera for navigation and proof of delivery (used in Sections 8-9).", "Analyst-defined scenario; not from any cited source."],
     ["ASSUMPTION A2", "No aircraft is transferred between the US and EU/German markets.", "Analyst-defined scenario."],
     ["Derived figure", "12 drones x 2 markets = 24 aircraft-side registry entries.", "Arithmetic on ASSUMPTION A1/A2 only; not a legal requirement."],
     ["Status statement", "US Part 108 was a proposal, not a final rule, at 31 December 2025.", "Directly sourced [P3]."],
     ["No conversion", "UK 0.75 million SDR minimum quoted in SDR; no pound or dollar conversion made.", "Deliberate: conversion would be an uncited estimate."]],
    [82, 270, 153], font=7.1)
S("Reproducibility and verification")
P("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_%s.py</font>" % BID, SMALL)
P("The script builds the main brief and both companions, then opens the main PDF with pypdf and asserts the 10-14 page range and the presence of key section headings; the result is printed to stdout.", SMALL)
P("Companion deliverables: <b>bountix_%s_checklist.pdf</b> (one page) and <b>bountix_%s_literature_appendix.pdf</b> (source register). End of brief." % (BID, BID), SMALL)
build(PDF, story, "Global rules for autonomous delivery drones - policy brief", "Autonomous delivery drones - global regulatory policy brief")
print("WROTE", PDF)

# ===========================================================================
# COMPANION 1: one-page compliance checklist
# ===========================================================================
c = []
def CP(t, s=BODY): c.append(Paragraph(t, s))
def CT(data, widths, font=7.3):
    body=[]
    for i,row in enumerate(data):
        body.append([Paragraph(str(x), TH if i==0 else ParagraphStyle("cc",parent=TINY,fontSize=font,leading=font*1.25)) for x in row])
    t=Table(body,colWidths=widths,repeatRows=1)
    cmds=[("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#B9C7D0")),("VALIGN",(0,0),(-1,-1),"TOP"),
          ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
          ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
          ("BACKGROUND",(0,0),(-1,0),TEAL)]
    for i in range(2,len(data),2): cmds.append(("BACKGROUND",(0,i),(-1,i),LIGHT))
    t.setStyle(TableStyle(cmds)); c.append(t)

CP("ONE-PAGE COMPLIANCE CHECKLIST", TITLE)
CP("Hypothetical mid-sized logistics operator - United States and European Union (Germany). Status as at 31 December 2025. Tick boxes are operational prompts, not legal findings.", SUB)
SP(8)
CT([["#", "Check before first paid flight", "US [source]", "EU / Germany [source]", "Evidence to keep"],
    ["1", "Register operator and each aircraft", "FAA registration under Part 107 [P2]", "National registration under 2019/947 [P7]", "Registration receipts"],
    ["2", "Pilot or automation qualified", "Certificated remote pilot in command [P2]", "Remote pilot training under national rules [P7]", "Licences / training records"],
    ["3", "Aircraft class and category match the mission", "Small UAS <25 kg [P2]", "Specific category (BVLOS over populated areas) [P7]", "Conformance file"],
    ["4", "Written concept of operations", "Routes, altitudes, lost-link and emergency plan [P2]", "Operations manual with SAIL assessment [P7]", "Signed operations manual"],
    ["5", "BVLOS permission", "§107.200 waiver; Part 108 only proposed in 2025 [P2, P3]", "Operational authorisation or LUC; STS-02 only within limits [P7, P8]", "Approval document + conditions"],
    ["6", "Airspace and no-fly check", "LAANC / airspace authorisation; NOTAMs [G2]", "Geographical zones; U-space where designated [P7, P9]", "Route permission log"],
    ["7", "Geofence matches the approval", "Set internal boundaries to the waiver area [P2]", "Match the authorised operational volume [P7]", "Configuration screenshot"],
    ["8", "Remote identification / electronic conspicuity", "14 CFR Part 89 Remote ID [P4]", "Follow authorisation and U-space requirements [P7, P9]", "Equipment records"],
    ["9", "Privacy assessment", "State/city privacy laws; no FAA privacy rule [G1, G3]", "Lawful basis, retention, DPIA if systematic [P10, G4]", "Privacy notice + DPIA"],
    ["10", "Insurance", "No federal minimum; check state law [P2]", "Check German rule below 20 kg; EU mandate applies above 20 kg [G5, P7]", "Certificate of insurance"],
    ["11", "Maintenance and defect log", "Part 107 aircraft condition duty [P2]", "Authorisation conditions and manual [P7]", "Maintenance logbook"],
    ["12", "Incident and change control", "Report and record incidents; re-check waiver after route change [P2]", "Report and record; re-check authorisation after change [P7]", "Incident register"],
    ["13", "Market-specific annexes", "Local privacy by state and city [G3]", "National insurance and zone annex [G5, P7]", "Country/state annexes"]],
    [16, 128, 110, 126, 125], font=6.5)
SP(6)
CP("<b>Assumption:</b> 12 sub-25 kg drones, two depots, camera for navigation and proof of delivery (ASSUMPTION A1 in the main brief). <b>Not legal advice.</b> Codes [P]/[G] refer to the source register in the main brief and in the literature appendix companion.", SMALL)
build(CHECK, c, "Compliance checklist - US and EU/Germany", "Compliance checklist - US and EU/Germany")
print("WROTE", CHECK)

# ===========================================================================
# COMPANION 2: literature appendix
# ===========================================================================
l = []
def LP(t, s=BODY): l.append(Paragraph(t, s))
LP("LITERATURE APPENDIX - SOURCE REGISTER", TITLE)
LP("Policy brief: global regulatory frameworks for autonomous delivery drones (BOUNTIX_%s). Status as at 31 December 2025." % BID.upper(), SUB)
SP(8)
LP("Count check: %d binding or proposed regulatory instruments [P], %d official guidance documents [G], %d independent analyses [A]. All entries carry a public URL or DOI; none is paywall-only." % (len(PREG), len(GREL), len(ANA)))
SP(5)
for heading, rows in [("A. Primary regulatory instruments (%d)" % len(PREG), PREG),
                      ("B. Official guidance (%d)" % len(GREL), GREL),
                      ("C. Academic and industry analyses (%d)" % len(ANA), ANA)]:
    LP(heading, H2)
    for code, txt in rows:
        LP("<b>[%s]</b> %s" % (code, txt.replace("&", "&amp;")), SMALL)
        SP(2)
    SP(5)
LP("Citation format used throughout: [code] issuing body (year), title, identifier or public URL. DOI links resolve to publisher records; open copies are supplied where available.", SMALL)
build(LIT, l, "Literature appendix - drone regulation sources", "Literature appendix - source register")
print("WROTE", LIT)

# ===========================================================================
# VERIFICATION (real PDF read-back)
# ===========================================================================
from pypdf import PdfReader
r = PdfReader(PDF)
n = len(r.pages)
all_text = "\n".join((pg.extract_text() or "") for pg in r.pages)
needed = ["Jurisdiction comparison matrix", "BVLOS", "No-fly zones", "Privacy for geofenced",
          "Insurance mandates compared", "Compliance impact", "References", "Literature appendix"]
missing = [s for s in needed if s.lower() not in all_text.lower()]
assert 10 <= n <= 14, "Page count %d outside 10-14" % n
assert not missing, "Missing sections: %s" % missing
assert len(PdfReader(CHECK).pages) == 1, "Checklist is not one page"
flat = all_text
for code in ["P1", "P7", "P14", "P19", "P24", "A1", "A5"]:
    assert code in flat, "Reference code %s absent" % code
print("VERIFICATION PASS | main_pages=%d | checklist_pages=1 | sections=%d/%d | instruments=%d | guidance=%d | analyses=%d"
      % (n, len(needed)-len(missing), len(needed), len(PREG), len(GREL), len(ANA)))
