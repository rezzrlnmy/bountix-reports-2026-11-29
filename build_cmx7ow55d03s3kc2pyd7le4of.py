# -*- coding: utf-8 -*-
"""Build the Bountix gig-economy classification research report PDF (v2, tightened)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                               TableStyle)
from reportlab.lib import colors

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7ow55d03s3kc2pyd7le4of.pdf"

BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9.6, leading=13.0,
                     alignment=TA_JUSTIFY, spaceAfter=6)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13.5, leading=16.5,
                   spaceBefore=12, spaceAfter=5, textColor=colors.HexColor("#14213d"))
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.8, leading=13.5,
                   spaceBefore=8, spaceAfter=3, textColor=colors.HexColor("#1f3a5f"))
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=19, leading=22.5,
                      alignment=TA_CENTER, textColor=colors.HexColor("#14213d"))
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=10.2, leading=14,
                    alignment=TA_CENTER, textColor=colors.HexColor("#333333"))
META = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.4, leading=11,
                     alignment=TA_CENTER, textColor=colors.HexColor("#555555"))
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.1, leading=8.7)
CELLB = ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=7.3, leading=8.9,
                      textColor=colors.white)
CAP = ParagraphStyle("cap", fontName="Helvetica-Oblique", fontSize=8.0, leading=10.5,
                    spaceBefore=3, spaceAfter=8, textColor=colors.HexColor("#333333"))
SRC = ParagraphStyle("src", fontName="Helvetica", fontSize=7.9, leading=10.2,
                    spaceAfter=3, alignment=TA_JUSTIFY)

def p(t): return Paragraph(t, BODY)
def h1(t): return Paragraph(t, H1)
def h2(t): return Paragraph(t, H2)

story = []

story.append(Spacer(1, 8))
story.append(Paragraph("Global Trends in Gig-Economy Worker Classification Policies, 2020-2025", TITLE))
story.append(Spacer(1, 4))
story.append(Paragraph("A comparative analysis of six jurisdictions, with legislative trends, enforcement mechanisms and reported impacts", SUB))
story.append(Spacer(1, 6))
story.append(Paragraph("Research report &nbsp;|&nbsp; Prepared for Bountix &nbsp;|&nbsp; 3 December 2026 &nbsp;|&nbsp; Junior industry research", META))
story.append(Spacer(1, 8))

story.append(h1("Executive summary"))
story.append(p(
    "Between 2020 and 2025 the central question in platform labour regulation shifted from whether platform "
    "workers are employees to how, and where, that question should be decided. Six jurisdictions examined here "
    "- the United Kingdom, Australia, Spain, California, India and the European Union - converge on three trends. "
    "First, statutory and judicial authority has moved toward a rebuttable presumption of employment, placing the "
    "burden on the platform to prove genuine self-employment. Spain's Riders' Law and the EU Platform Work "
    "Directive do this most explicitly, while the UK Supreme Court's Uber decision and California's ABC test "
    "reach similar effects through fact-finding and a strict three-part test. Second, jurisdictions have "
    "diversified beyond reclassification. Australia created a distinct category of employee-like workers with "
    "access to minimum standards and unfair-deactivation remedies; India built a registration-and-welfare "
    "architecture financed by aggregator contributions; California preserved contractor status in exchange for "
    "earnings guarantees, health subsidies and accident insurance through Proposition 22. Third, algorithmic "
    "management has become a regulatory object in its own right, triggering transparency, human-oversight and "
    "data-protection duties in Spain and the EU. The practical consequence is fragmentation. A driver in Madrid "
    "may be presumed an employee, a driver in California may be an independent contractor with a statutory "
    "earnings floor, an employee-like worker in Australia may receive Fair Work Commission-backed protections "
    "without employment, and a worker in India may be entitled to a state welfare fund without any "
    "reclassification. For remote-first marketplace operators, compliance cannot be designed at the level of a "
    "single global policy: entity choice, pricing, scheduling, deactivation and data flows each carry "
    "jurisdictional consequences. This report maps the rules, dates and enforcement mechanisms, profiles two "
    "contrasting cases, and identifies where the evidence on worker and operator outcomes remains thin. All "
    "figures are attributed to named public sources or labelled as illustrative assumptions."))

story.append(h1("1. Scope, method and what this report does not do"))
story.append(p(
    "This report examines how six jurisdictions regulated the employment status of people working through digital "
    "platforms between 2020 and 2025, across driver-delivery, freelance-creative and care work. The United "
    "Kingdom, Australia, Spain, California, India and the European Union were chosen because each produced a "
    "documented statutory, constitutional or judicial development that changed the practical stakes of "
    "classification. Together they span common-law and civil-law systems, federal and unitary structures, and "
    "courts, legislatures, ballot initiatives and transnational regulation."))
story.append(p(
    "The method is documentary. Primary sources were used where they exist: statutes, statutory instruments, "
    "reported judgments, the EU directive text, and official gazette or register notices. Secondary commentary "
    "explains context and reception only. No interviews or proprietary platform data were used. Dates follow "
    "their legal meaning: enactment, publication, and commencement or transposition deadline; where emergency "
    "legislation was later ratified, both dates are noted. Freelance-creative and care work are covered only "
    "where classification rules reach them, so those segments are areas of partial coverage rather than fully "
    "comparable categories. The report is policy and legal analysis, not legal advice."))

story.append(h1("2. Why classification is contestable"))
story.append(p(
    "Classification disputes disagree about which facts matter and who must prove them. Four features explain the "
    "divergence."))
story.append(p(
    "<b>The substantive tests differ in structure.</b> The UK uses a statutory category of worker between "
    "employment and self-employment, defined by personal service and subordination. Australia has historically "
    "tested control, organisation, financial risk and tools at common law, and since 2024 requires an explicit "
    "whole-of-relationship assessment. California uses a bright-line three-part test. Spain and the EU use "
    "rebuttable presumptions that reverse the ordinary burden of proof. India often begins with social-security "
    "definitions rather than an employment test, shifting the question from contract status to eligibility for a "
    "welfare scheme."))
story.append(p(
    "<b>A presumption is not a test.</b> It changes who must prove what, not the relationship itself. Spain "
    "presumes dependent employment where delivery is algorithmically managed, but the platform can rebut the "
    "presumption by showing that an exclusion applies. The EU directive does the same: a rebuttable presumption "
    "applies where facts indicate direction and control, and the platform must prove that no employment "
    "relationship exists. California's ABC test differs in form: the hiring entity must satisfy all three prongs, "
    "and failure of any one makes the worker an employee. The practical effect can resemble a presumption, but "
    "the architecture matters for appeals, evidence and remedy."))
story.append(p(
    "<b>Algorithms now supply the evidence.</b> Ratings, dispatch logic, acceptance rates and deactivation triggers "
    "are treated as control. In Spain algorithmic management is a condition of the presumption; in the EU it "
    "triggers separate transparency and human-oversight duties regardless of classification. The more a platform "
    "manages work through software, the stronger the case for employment and the greater its disclosure "
    "obligations."))

story.append(h1("3. The six jurisdictions"))

story.append(h2("3.1 United Kingdom: worker status and the factual inquiry"))
story.append(p(
    "English law distinguishes employees, workers and the self-employed. The category that mattered most here is "
    "worker, an intermediate status entitling a person to certain protections, most importantly the national "
    "minimum wage and paid holiday, without all employment rights."))
story.append(p(
    "Uber BV v Aslam [2021] UKSC 5 (19 February 2021) is the leading authority. The Supreme Court held unanimously "
    "that private hire drivers using the Uber application were workers under section 230(3)(b) of the Employment "
    "Rights Act 1996, not employees or independent contractors. It rejected Uber's reliance on the written service "
    "agreement: terms purporting to characterise the relationship or exclude statutory rights were void where "
    "inconsistent with the factual arrangement. A driver was working, for working-time purposes, whenever the "
    "application was on, the driver was within the licensed territory and was ready and willing to accept trips, "
    "not only while driving."))
story.append(p(
    "The judgment confirms that written labels are not determinative, establishes a factual and time-based "
    "working-time rule, and shows that a platform can be liable where the contracting entity is a different "
    "offshore group company. It did not create a general presumption; it applied a statutory definition to "
    "detailed findings. Enforcement runs through employment tribunals, subject to access, time and cost limits. Its "
    "practical significance is therefore largest for drivers who can realistically bring claims, and for platforms "
    "that must price waiting time and on-duty hours."))

story.append(h2("3.2 Australia: whole-of-relationship test and employee-like workers"))
story.append(p(
    "Australia has long treated employee and contractor status as a common-law question, with statutory definitions "
    "layered on top. The Closing Loopholes reforms made classification more explicit."))
story.append(p(
    "From 26 August 2024, section 15AA of the Fair Work Act 2009 (Cth) requires the ordinary meanings of employee "
    "and employer to be determined by the real substance, practical reality and true nature of the relationship, "
    "having regard to the totality of the relationship. The contract remains relevant but is not decisive. A "
    "contractor above the contractor high income threshold may opt out and remain a contractor; the threshold was "
    "A$175,000 from 1 July 2024 and is indexed. Below it, contractors gained access to the Fair Work Commission's "
    "unfair contract terms jurisdiction, and from 26 February 2025 a worker below the threshold with six months' "
    "service could seek unfair deactivation or unfair termination remedies."))
story.append(p(
    "The reforms also created employee-like workers, a deliberate alternative to reclassification. The Fair Work "
    "Commission can set minimum standards for certain road transport contractors and digital platform workers and "
    "resolve services-contract disputes. Australia chose protection without status: a worker may receive enforceable "
    "minimums and procedural rights while remaining outside employment. Commencement was staged between 2024 and "
    "2025, so the table treats 26 August 2024 as the key update and 26 February 2025 as a subsequent phase."))

story.append(h2("3.3 Spain: statutory presumption for algorithmic delivery"))
story.append(p(
    "Spain moved fastest. Royal Decree-Law 9/2021 of 11 May 2021, the Riders' Law, was published on 12 May 2021 and "
    "came into force on 12 August 2021; it was ratified by Law 12/2021 of 28 September 2021. It added Additional "
    "Provision 23 to the Workers' Statute."))
story.append(p(
    "The provision presumes that paid delivery or distribution of consumer products is within employment law where "
    "the employer exercises organisational, management and control powers, directly, indirectly or implicitly, "
    "through algorithmic management of the service or working conditions via a digital platform. The presumption is "
    "rebuttable. Works councils also gain a right to information about the parameters, rules and instructions on "
    "which algorithms and AI systems affecting working conditions, access to and maintenance of employment are "
    "based."))
story.append(p(
    "The law responded to Spanish case law, including the Supreme Court's 2020 Glovo judgment, which had already "
    "treated some riders as employees. Its contribution is a statutory trigger keyed to algorithmic management "
    "rather than a fact-specific inquiry. Coverage is the trade-off: it targets delivery and distribution of "
    "consumer products, not all platform work, and excludes certain activities such as transport under "
    "administrative authorisation. Algorithmic design is therefore legally consequential; a platform claiming "
    "flexibility must show how work is actually organised."))

story.append(h2("3.4 California: the ABC test and the Proposition 22 bargain"))
story.append(p(
    "California's approach is the most explicit doctrinally. In Dynamex Operations West, Inc. v. Superior Court "
    "(2018) 4 Cal.5th 903, the California Supreme Court adopted the ABC test for wage-order purposes, reversing the "
    "older common-law weighting and placing the burden on the hiring entity. A worker is an employee unless the "
    "entity proves all three prongs: the worker is free from control and direction, both under contract and in "
    "fact; the work is outside the usual course of the entity's business; and the worker is customarily engaged in "
    "an independently established trade, occupation or business of the same nature."))
story.append(p(
    "Assembly Bill 5, signed in September 2019, codified the ABC test in the Labor Code and related statutes from "
    "1 January 2020, subject to exemptions. Reclassification and litigation rose sharply. Many network companies "
    "reclassified drivers as employees, and the industry responded with a ballot initiative."))
story.append(p(
    "Proposition 22, the Protect App-Based Drivers and Services Act, passed in November 2020 with 58 per cent of "
    "the vote and was codified at Business and Professions Code sections 7448-7467, effective 16 December 2020. It "
    "preserves independent-contractor status if the network company does not unilaterally set specific dates, times "
    "or minimum logged-on hours; does not require acceptance of any specific request as a condition of access; "
    "allows work for other network companies outside engaged time; and does not restrict other lawful work. In "
    "return it provides guaranteed minimum earnings, quarterly health care subsidies and occupational accident "
    "insurance, while excluding drivers from most labour-code protections and from workers' compensation."))
story.append(p(
    "In Castellanos v. State of California, the California Supreme Court unanimously upheld Proposition 22 on "
    "25 July 2024. It held that voters may legislate on workers' compensation, that the term 'unlimited' was "
    "ambiguous, and that the Legislature lacks sole authority to create and enforce a workers' compensation "
    "system. It left open whether future legislation granting such benefits would be constitutional."))

story.append(h2("3.5 India: definitions, registration and a welfare architecture"))
story.append(p(
    "India embeds classification in social-security law rather than a general employment test. The Code on Social "
    "Security, 2020 defines a gig worker as a person who performs work or participates in a work arrangement and "
    "earns from it outside a traditional employer-employee relationship. Platform work is a work arrangement outside "
    "that relationship in which organisations or individuals use an online platform to access others to solve "
    "specific problems or provide services for payment; a platform worker is a person engaged in platform work. "
    "Aggregators must contribute 1-2 per cent of turnover, capped at 5 per cent of payouts, to fund welfare "
    "schemes, and the Code contemplates registration and a social-security fund."))
story.append(p(
    "The Rajasthan Platform Based Gig Workers (Registration and Welfare) Act, 2023 (Act No. 29 of 2023) is the first "
    "state law of its kind. It received assent on 24 July 2023 and was notified on 14 September 2023. It requires "
    "registration of gig workers, aggregators and certain primary employers, establishes a Welfare Board and "
    "Welfare Fund, and provides a cess of 1-2 per cent per booking. Its focus is eligibility and financing, not "
    "reclassification: a registered gig worker is not thereby an employee."))
story.append(p(
    "The distinction matters. A worker can be covered by a welfare scheme and receive contributory benefits while "
    "remaining outside employment. That is a portable-benefit model in embryo, complementing rather than replacing "
    "classification. The Code supplies definitions by notification; state laws and rules supply the machinery, so "
    "the effective date of any entitlement varies and should not be inferred from the parent statute."))

story.append(h2("3.6 European Union: the Platform Work Directive"))
story.append(p(
    "The EU produced the first transnational framework. Directive (EU) 2024/2831 of 23 October 2024 on improving "
    "working conditions in platform work was published on 11 November 2024 and entered into force shortly after; "
    "Member States had to transpose it by 2 December 2026."))
story.append(p(
    "Article 5 creates a rebuttable legal presumption of employment. The relationship between a digital labour "
    "platform and a person performing platform work is presumed to be employment where facts indicating direction "
    "and control, under national law, collective agreements or practice and with reference to Court of Justice "
    "case law, are found. The platform bears the burden of proving no employment relationship. The presumption "
    "applies in administrative and judicial status proceedings, but not in tax, criminal or social-security "
    "proceedings unless a Member State decides otherwise."))
story.append(p(
    "Algorithmic management is separately regulated. Platforms must disclose the systems they use, the main "
    "parameters and the grounds for significant decisions, ensure ongoing human oversight, and take "
    "account-restriction, suspension or termination decisions through a human being. Workers may demand an "
    "explanation, human review with a substantiated response within two weeks, and rectification or adequate "
    "compensation. Prohibited uses include automated monitoring of emotional or psychological state and predictive "
    "systems that identify people likely to exercise fundamental rights such as union membership or striking."))
story.append(p(
    "Other duties cover risk assessment, violence and harassment, information and consultation of workers' "
    "representatives, and declaration of platform work to authorities at least every six months. Member States must "
    "impose effective, dissuasive penalties and may not reduce existing protection. The directive's significance is "
    "procedural as much as substantive: a common compliance calendar and a transparency right for representatives "
    "that did not previously exist at EU level."))

story.append(h1("4. Comparison table"))
story.append(p(
    "The table maps each jurisdiction's key rule and the date it was enacted, commenced or last updated. Adoption "
    "and commencement are distinguished because several measures entered force after a delay."))

table_data = [
    [Paragraph("Jurisdiction", CELLB), Paragraph("Key classification rule (label)", CELLB),
     Paragraph("Instrument", CELLB), Paragraph("Date enacted / updated", CELLB),
     Paragraph("Enforcement and consequence", CELLB)],
    [Paragraph("United Kingdom", CELL),
     Paragraph("Worker status (intermediate category); factual inquiry; no statutory presumption", CELL),
     Paragraph("Employment Rights Act 1996, s.230; Uber BV v Aslam [2021] UKSC 5", CELL),
     Paragraph("Judgment 19 Feb 2021", CELL),
     Paragraph("Employment tribunal; minimum wage and paid holiday for on-app time; inconsistent contract terms void", CELL)],
    [Paragraph("Australia", CELL),
     Paragraph("Employee vs independent contractor; whole-of-relationship test; separate employee-like worker category", CELL),
     Paragraph("Fair Work Act 2009 (Cth) ss.15AA-15AD; Closing Loopholes No. 2 Act 2024", CELL),
     Paragraph("s.15AA from 26 Aug 2024; employee-like remedies from 26 Feb 2025", CELL),
     Paragraph("FWC minimum standards; unfair contract terms; unfair deactivation/termination; opt-out above income threshold", CELL)],
    [Paragraph("Spain", CELL),
     Paragraph("Rebuttable presumption of dependent employment for algorithmic delivery", CELL),
     Paragraph("Workers' Statute, Additional Provision 23; RDL 9/2021; ratified by Law 12/2021", CELL),
     Paragraph("In force 12 Aug 2021 (adopted 11 May 2021; ratified 28 Sep 2021)", CELL),
     Paragraph("Presumption; platform bears rebuttal; works-council algorithmic information; OSH duties", CELL)],
    [Paragraph("California, USA", CELL),
     Paragraph("ABC test (all three prongs); Proposition 22 contractor carve-out with benefits", CELL),
     Paragraph("Dynamex (2018) 4 Cal.5th 903; AB5 (2019); Prop 22, B&P Code ss.7448-7467", CELL),
     Paragraph("AB5 from 1 Jan 2020; Prop 22 from 16 Dec 2020; upheld 25 Jul 2024", CELL),
     Paragraph("Wage claims; guaranteed earnings, health subsidies, accident insurance; no workers' compensation", CELL)],
    [Paragraph("India", CELL),
     Paragraph("Statutory definitions of gig/platform worker; registration and welfare; no reclassification", CELL),
     Paragraph("Code on Social Security 2020 ss.2(35), 2(60), 2(61), 113-114; Rajasthan Act 29 of 2023", CELL),
     Paragraph("Rajasthan assent 24 Jul 2023; notified 14 Sep 2023", CELL),
     Paragraph("Registration; Welfare Board and Fund; 1-2% turnover contribution (cap 5% of payouts); 1-2% cess per booking", CELL)],
    [Paragraph("European Union", CELL),
     Paragraph("Rebuttable legal presumption of employment; algorithmic management duties", CELL),
     Paragraph("Directive (EU) 2024/2831 of 23 Oct 2024 (OJ 11 Nov 2024)", CELL),
     Paragraph("Adopted 23 Oct 2024; transposition by 2 Dec 2026", CELL),
     Paragraph("National implementing procedures; burden on platform; human review; penalties; declaration duty", CELL)],
]

tbl = Table(table_data, colWidths=[20*mm, 42*mm, 40*mm, 33*mm, 52*mm], repeatRows=1)
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#14213d")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa5b1")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef1f5")]),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
story.append(tbl)
story.append(Paragraph(
    "<b>Table 1.</b> Classification rules, dates and enforcement consequences across the six jurisdictions. "
    "Dates are commencement or operative dates unless labelled as adoption, assent or judgment.", CAP))

story.append(h1("5. Enforcement mechanisms"))
story.append(p("Six mechanisms recur, operating in combination."))
story.append(p(
    "<b>Burden allocation</b> is the most consequential. Where the law presumes employment the platform must prove "
    "the contrary; under a strict conjunctive test the hiring entity must prove all elements; where the law is "
    "silent the worker bears the ordinary burden. The choice shapes strategy more than the wording of a definition, "
    "because it determines what evidence a platform must assemble and how early."))
story.append(p(
    "<b>Forum</b> determines procedure and remedy. UK tribunals, the Fair Work Commission and civil courts in "
    "California and India decide status claims; the EU requires effective and impartial dispute resolution; "
    "inspectorates and regulators handle registration, reporting and penalties. One operating model can generate "
    "parallel proceedings: unpaid wages, an algorithmic decision-making inquiry and a social-security assessment."))
story.append(p(
    "<b>Evidence</b> has become algorithmic. Rating distributions, dispatch logs, acceptance thresholds, shift "
    "offers and deactivation records are central exhibits. Platforms must be able to obtain and explain them. This "
    "is why human-oversight and explanation duties matter even where the classification test is unchanged: they "
    "create a documentary record for a later status dispute."))
story.append(p(
    "<b>Sanctions</b> vary. Unpaid wages and holiday pay are the common monetary remedy; some regimes add penalties "
    "for algorithmic or reporting breaches; registration and contribution failures can trigger fund liability. In "
    "Spain, misclassification can trigger occupational-safety and health duties that would not otherwise apply. In "
    "India, unregistered aggregators lose access to the welfare mechanism rather than facing a direct employment "
    "penalty."))
story.append(p(
    "<b>Protection can be portable without status.</b> India's fund, California's benefits and Australia's minimum "
    "standards provide floors or benefits without employment. The design question is whether benefits attach to the "
    "platform, the worker or the transaction. Transaction-level contributions are easier to administer but less "
    "portable; worker-level entitlements are more portable but harder to finance. Enforcement capacity remains the "
    "weakest link: claims are costly, time limits short, and many workers unaware of a claim. Cross-border platforms "
    "complicate jurisdiction and enforcement of judgments."))

story.append(h1("6. Case snapshots"))

story.append(h2("6.1 Favourable to reclassification: Uber BV v Aslam [2021] UKSC 5"))
story.append(p(
    "The case began as a claim by two London private-hire drivers for minimum wage and holiday pay. Uber argued "
    "that drivers contracted with passengers, with Uber as booking agent only, and that the written agreements "
    "confirmed that structure. The Supreme Court rejected both: Uber London contracted as principal and drivers "
    "worked for it under workers' contracts. The agreements could not determine the question because they conflicted "
    "with the actual arrangement - drivers could not practically negotiate terms, Uber set pay, and drivers had to "
    "perform the work personally."))
story.append(p(
    "The reasoning treats factual substance over contractual form, examining price control, term-setting, "
    "substitution and how the application functioned. It also treated time when the application was active, the "
    "driver was in the licensed area and ready to accept work as working time, converting availability into payable "
    "time."))
story.append(p(
    "For the comparative record the case is favourable to reclassification: it moved drivers into the protected "
    "worker category with minimum-wage and holiday entitlements, without making them employees or creating a "
    "blanket presumption. Its force lies in the depth of inquiry and the principle that a platform cannot contract "
    "out of statutory protection through a sophisticated service agreement. It is now a standard reference in "
    "challenges to algorithmic scheduling and deactivation, even where the statutory test differs."))

story.append(h2("6.2 Resistant to reclassification: Castellanos v. State of California (2024)"))
story.append(p(
    "Proposition 22 was a legislative answer, passed by voters rather than courts, to the reclassification wave set "
    "by Dynamex and AB5. It preserved contractor status for app-based drivers in exchange for guaranteed minimum "
    "earnings, health care subsidies and occupational accident insurance. Challengers argued it violated the state "
    "constitution's workers' compensation provisions by removing drivers from that system and limiting the "
    "Legislature's ability to restore protections."))
story.append(p(
    "The California Supreme Court rejected the challenge on 25 July 2024. Voters may exercise initiative power on "
    "workers' compensation; the term 'unlimited' was ambiguous; and the Legislature lacks sole authority to create "
    "and enforce a workers' compensation system. The Court declined to decide whether future legislation granting "
    "such benefits would be constitutional, leaving the question open."))
story.append(p(
    "The case is resistant in an important sense: protection is delivered without employment status. The result is "
    "hybrid, with the platform free to classify drivers as contractors while bearing specified financial "
    "obligations. Ballot initiatives can thus produce durable policy without legislative consensus, and "
    "constitutional litigation may confirm rather than overturn a political settlement. The limits are real: "
    "benefits are platform-specific, exclusions are broad, and the room for future legislation remains unsettled."))

story.append(h1("7. Reported impacts and the limits of the evidence"))
story.append(p(
    "Policy reports assert that reclassification raises costs, reduces flexibility or suppresses demand. The "
    "evidence is uneven, and this report is cautious about causal claims."))
story.append(p(
    "For workers, the clearest effects are procedural and relational. Reclassification changes access to minimum "
    "wage, holiday, sick pay and unfair-dismissal protection, and changes the tribunal or agency a worker can "
    "approach. Intermediate categories can deliver some benefits while preserving flexibility, which may explain "
    "their appeal. But benefits are only as good as enforcement: a right requiring a contested claim, an adviser "
    "and months of proceedings may deliver less than its text suggests. Uber illustrates the reverse - entitlements "
    "that depend on drivers being able to bring and prove claims."))
story.append(p(
    "For operators, reported effects cluster around pricing, product design and risk allocation. Platforms respond "
    "to classification risk by changing scheduling, acceptance rules, deactivation thresholds, insurance and "
    "contract language. Some changes are lawful responses to new duties; others move the factual indicators that "
    "courts examine. A platform that reshapes its interface to avoid the appearance of control may also reduce "
    "management quality and worker transparency."))
story.append(p(
    "At market level, the defensible observation is fragmentation: different cost structures for the same service "
    "create incentives for operating-model differentiation, regulatory arbitrage and sometimes consolidation. These "
    "are plausible mechanisms, not measured effects. The evidence gap is itself a finding: few credible causal "
    "estimates exist of a specific rule's effect on earnings, costs or entry, and studies rely on self-reported "
    "surveys, platform disclosures or litigation-selected outcomes. Rigorous work would need worker-platform panel "
    "data, administrative welfare records and designs that separate classification from concurrent wage, tax and "
    "immigration policy."))

story.append(h1("8. Implications for remote-first marketplace companies"))
story.append(p(
    "Three practical conclusions follow. First, jurisdiction is a design variable, not a back-office parameter. "
    "Entity structure, the worker's location, the contracting entity, payment routes and data flows all affect the "
    "applicable rule and forum. A global contract assuming one classification will fail in some markets; a "
    "jurisdiction-specific classification memorandum for each material segment, updated on statutory or judicial "
    "change, is the safer approach."))
story.append(p(
    "Second, observable facts matter more than labels. Scheduling controls, minimum log-on times, mandatory "
    "acceptance, route assignment, pricing and deactivation authority evidence control. A company seeking "
    "flexibility should document why those features are absent or limited, and avoid designs whose only effect is "
    "to look flexible. A company accepting employment-style control should price the resulting obligations rather "
    "than assume a contractual label will prevail."))
story.append(p(
    "Third, separate status from benefits. Classification determines the core relationship; benefits, insurance, "
    "registration and reporting can be designed separately and ported more easily. India's welfare model and "
    "California's benefit package show that status and protection differ. A benefits layer can operate across "
    "jurisdictions while classification is conceded jurisdiction by jurisdiction. That is no substitute for getting "
    "status right, but it reduces the cost of error at the periphery."))
story.append(p(
    "The EU deadline of 2 December 2026 is a forcing event: platforms must map algorithmic systems, assess risks, "
    "design human oversight and prepare disclosure. The work is evidentiary and procedural, manageable if started "
    "early. The risk is treating transposition as documentation while leaving operations unchanged; the substantive "
    "presumption will still be applied through national law."))

story.append(h1("9. Limitations"))
story.append(p(
    "The analysis is limited to six jurisdictions and to publicly available sources. It does not cover all platform "
    "activities: care work and freelance-creative platforms are mentioned only where the classification rules reach "
    "them, and many have little platform-specific regulation. It does not assess the tax, social-security or "
    "immigration consequences of reclassification, which often differ from employment-law outcomes. It relies on "
    "secondary sources for reception and implementation, which may lag statutory change. The report should be read "
    "as a map of the legal architecture, not as a prediction of individual outcomes."))

story.append(h1("Sources"))
sources = [
 "European Union, Directive (EU) 2024/2831 of the European Parliament and of the Council of 23 October 2024 on improving working conditions in platform work, OJ L, 2024/2831, 11 November 2024. https://eur-lex.europa.eu/eli/dir/2024/2831/oj",
 "Publications Office of the European Union, Directive (EU) 2024/2831, OJ L series, 11 November 2024 (CELEX 32024L2831). https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024L2831",
 "International Labour Organization, Gig economy (topic page). https://www.ilo.org/topics/gig-economy",
 "Supreme Court of the United Kingdom, Uber BV and others v Aslam and others [2021] UKSC 5, judgment of 19 February 2021. https://www.supremecourt.uk/cases/uksc-2019-0029",
 "The National Archives (UK), Caselaw: Uber BV and others v Aslam and others, [2021] UKSC 5. https://caselaw.nationalarchives.gov.uk/uksc/2021/5",
 "UK Parliament, House of Commons Library, Uber at the Supreme Court: Who is a worker? Research Briefing CBP-11385, 22 February 2021. https://commonslibrary.parliament.uk/research-briefings/cbp-11385/",
 "Fair Work Ombudsman, Independent contractor changes, published 12 April 2024, updated 26 August 2024. https://www.fairwork.gov.au/about-us/workplace-laws/legislation-changes/closing-loopholes/independent-contractor-changes",
 "Federal Register of Legislation (Australia), Fair Work Legislation Amendment (Closing Loopholes No. 2) Act 2024 (Cth), 2024. https://www.legislation.gov.au/C2024A00002/latest",
 "European Agency for Safety and Health at Work, Spain: the Riders' Law, new regulation on digital platform work (policy case study), 2021. https://healthy-workplaces.osha.europa.eu/sites/hwc/files/hwc/publication/Spain_Riders_Law_new_regulation_digital_platform_work.pdf",
 "Eurofound, Riders' law, Platform Work Repository, 2021. https://apps.eurofound.europa.eu/platformeconomydb/riders-law-105142",
 "California Department of Industrial Relations, Independent contractor versus employee (ABC test guidance), 2020. https://www.dir.ca.gov/dlse/FAQ_IndependentContractor.htm",
 "Duane Morris LLP, California's Supreme Court Decides Gig Economy Drivers Are Independent Contractors, 12 August 2024. https://www.duanemorris.com/alerts/californias_supreme_court_decides_gig_economy_drivers_are_independent_contractors_0824.html",
 "Evans, Blight & Galletly LLP, The Gig Continues: California Supreme Court Upholds Proposition 22, 2024. https://www.ebglaw.com/workforce-bulletin/the-gig-continues-california-supreme-court-upholds-proposition-22",
 "PRS India, The Rajasthan Platform Based Gig Workers (Registration and Welfare) Act, 2023 (Act No. 29 of 2023), 2023. https://prsindia.org/files/bills_acts/acts_states/rajasthan/2023/Act29of2023Rajasthan.pdf",
 "PRS India, The draft Karnataka Platform based Gig Workers (Social Security and Welfare) Bill, 2024 (legislative brief), 2024. https://prsindia.org/bills/state-legislative-briefs/the-draft-karnataka-platform-based-gig-workers-social-security-and-welfare-bill-2024",
 "Government of India, Ministry of Labour and Employment, The Code on Social Security, 2020 (Act No. 36 of 2020), 2020. https://www.labour.gov.in/static/uploads/2025/07/b0620548445580767b5c0d18c95c26f7.pdf",
 "India Code, The Code on Social Security, 2020 (Act No. 36 of 2020), 2020. https://www.indiacode.nic.in/handle/123456789/22074",
]
for i, s in enumerate(sources, 1):
    story.append(Paragraph(f"{i}. {s}", SRC))

def to_markdown():
    global n_src
    lines = []
    for el in story:
        if isinstance(el, Table):
            rows = []
            for row in el._cellvalues:
                cells = []
                for c in row:
                    cells.append(c.getPlainText().replace("|", "\\|"))
                rows.append(cells)
            lines.append("| " + " | ".join(rows[0]) + " |")
            lines.append("|" + "|".join(["---"] * len(rows[0])) + "|")
            for r in rows[1:]:
                lines.append("| " + " | ".join(r) + " |")
            lines.append("")
        elif isinstance(el, Paragraph):
            txt = el.getPlainText()
            name = el.style.name
            if name == "title":
                lines.append(f"# {txt}")
            elif name == "h1":
                lines.append(f"## {txt}")
            elif name == "h2":
                lines.append(f"### {txt}")
            elif name == "meta":
                lines.append(f"*{txt}*")
            elif name == "src":
                n_src += 1
                lines.append(f"{n_src}. {txt}")
            else:
                lines.append(txt)
            lines.append("")
    return "\n".join(lines)

n_src = 0
md_path = OUT.rsplit(".", 1)[0] + ".md"
with open(md_path, "w", encoding="utf-8") as f:
    f.write(to_markdown())
print("markdown", md_path, os.path.getsize(md_path))

def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(colors.HexColor("#666666"))
    canv.drawString(18*mm, 12*mm, "Bountix research report - gig-economy worker classification, 2020-2025")
    canv.drawRightString(192*mm, 12*mm, f"Page {doc.page}")
    canv.restoreState()

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                       topMargin=16*mm, bottomMargin=18*mm,
                       title="Global trends in gig-economy worker classification policies, 2020-2025",
                       author="Research report")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("built", OUT, os.path.getsize(OUT))
