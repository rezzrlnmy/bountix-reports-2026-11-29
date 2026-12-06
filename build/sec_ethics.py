"""Section 4: privacy, ethics, regulatory map, risk register and trust."""
from report_kit import *


def section4():
    story = []
    story.append(Paragraph("4. Privacy, ethics and trust", S["H1x"]))
    story.append(P(
        "Consumer neurotechnology is unusual because the raw signal is low-dimensional but the inferences are "
        "high-dimensional. A headband can measure attention, relaxation or sleep propensity from a few electrodes, "
        "and those inferences can be combined with purchase history, location, voice and app behaviour. The risk is "
        "not only that someone steals a file; it is that a company learns things about a person that the person did "
        "not knowingly disclose and cannot easily contest. This section maps the data, applies bioethical and "
        "regulatory frameworks, registers the risks and reviews what trust studies actually show."))

    story.append(Paragraph("4.1 What counts as neural data", S["H2x"]))
    story.append(P(
        "The European Data Protection Supervisor's 2024 TechDispatch notes that neurodata often constitute special "
        "categories of personal data, for example as biometric data or data concerning health, and that processing "
        "is in principle prohibited unless a limited exception applies. The French data protection authority (CNIL) "
        "adds an important nuance: neurodata derived from neurotechnologies are not explicitly named in GDPR "
        "Article 9, but the GDPR still applies where the data can identify a person. The practical consequence is "
        "that most consumer devices should assume special-category treatment, not ordinary personal-data treatment."))
    rows = [["Data layer", "Examples", "Why it is sensitive", "Inference risk"],
            ["Raw neural signal", "EEG time series, fNIRS haemoglobin changes", "Reflects ongoing brain activity; can support identity or state inference", "Re-identification; mood, cognitive and health inference"],
            ["Signal features", "Band power, connectivity, asymmetry, entropy", "Compact summaries still carry state information", "Decoding attention, fatigue, emotion"],
            ["Inferred mental states", "Relaxation, focus, stress, sleep propensity", "Directly about mental life and health", "Surveillance, insurance, employment, targeted persuasion"],
            ["Biometric identifiers", "Patterns usable to single out a person", "GDPR Article 4 biometric data; Article 9 health/biometric exceptions", "Permanent identifiers; hard to reset"],
            ["Context and behaviour", "App usage, purchase, location, voice, sleep schedule", "Combines with neural data to build a profile", "Function creep; profiling; price or eligibility discrimination"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [92, 126, 132, 153], header=True, zebra=True))
    story.append(source_note("Table 4.1. Data layers and inference risk. Framework references: GDPR Articles 4, 5, 6 and 9; EDPS TechDispatch 1/2024; "
                            "CNIL guidance as summarised in public commentary."))
    story.append(P(
        "A useful distinction for product teams is between <b>data minimisation</b> (collect only what the feature needs) "
        "and <b>inference minimisation</b> (do not derive or store states the user did not ask about). Many privacy "
        "failures are not breaches of storage but extensions of use: a relaxation score becomes a stress score becomes "
        "an eligibility score. The second is harder to see in a privacy policy and harder to unwind."))

    story.append(Paragraph("4.2 Data flows and threat model", S["H2x"]))
    rows = [["Actor", "Data it can access", "Incentive", "User control today", "Principal risk"],
            ["Device and app operator", "Raw signal, features, account, device identifiers, usage", "Product improvement, advertising, subscription retention", "Account deletion, privacy settings (often buried)", "Secondary use; unclear retention"],
            ["Cloud / analytics provider", "Data in transit and at rest; logs", "Cost optimisation, model training, resale contracts", "Limited; often bundled in terms", "Re-identification; jurisdiction and subpoena exposure"],
            ["Advertising or data partners", "Inferred attributes, event streams, look-alike audiences", "Targeted revenue", "Usually opt-out, not opt-in", "Profiling; manipulation; loss of trust"],
            ["Insurers or employers (secondary)", "Aggregated or inferred wellness/health signals", "Risk selection, productivity claims", "Rarely direct; often via wellness programmes", "Discrimination; coercion; confidentiality breach"],
            ["Researchers", "De-identified or consented datasets", "Publication, grants, product research", "Broad consent models; limited granular control", "Re-identification; scope drift; commercial reuse"],
            ["Malicious or insider threat", "Any stored or intercepted data", "Theft, extortion, reputational damage", "None once compromised", "Breach; extortion; long-term identity harm"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [92, 112, 92, 112, 187], header=True, zebra=True))
    story.append(source_note("Table 4.2. Data-flow threat model. Actors and controls are illustrative of the consumer neurotech value chain; "
                            "specific vendor practices must be checked in each product's privacy notice and security documentation."))
    story.append(P(
        "The most important control is architectural: process on the device where possible, send only what the "
        "feature requires, and separate identity from signal. A device that computes a relaxation index locally and "
        "uploads a single number is not inherently private, but it reduces the blast radius of a breach and the "
        "surface area for secondary use. That is a concrete design choice, not a policy promise."))

    story.append(Paragraph("4.3 Bioethical principles and how they apply", S["H2x"]))
    story.append(P(
        "The report uses the four principles of biomedical ethics (autonomy, beneficence, non-maleficence and justice) "
        "as a common language, then maps them to the UNESCO Recommendation on the Ethics of Neurotechnology (adopted "
        "11 November 2025), the first global standard-setting instrument in the field. The Recommendation treats "
        "neural data as sensitive personal data, requires prior, free and informed consent, and addresses mental "
        "privacy, freedom of thought, trustworthiness, epistemic and global justice, and the best interests of the child."))
    rows = [["Principle", "Core idea", "Application to consumer BCI", "Common failure"],
            ["Autonomy", "People should make free, informed and voluntary decisions about their own nervous system and mental health", "Explicit, granular consent; easy withdrawal; no covert inference; protection from coercion", "Bundled terms; dark patterns; 'free' service in exchange for data"],
            ["Beneficence", "Technology should promote health and well-being and empower understanding", "Demonstrated benefit for the claimed outcome; useful feedback; clinical pathways where needed", "Wellness claims outrunning evidence; 'neuro" hype" without outcomes"],
            ["Non-maleficence", "Avoid avoidable physical, psychological, social, economic or mental harm", "Security by design; accurate uncertainty; safeguards for vulnerable users; redress", "Breach, misinference, overdiagnosis, unwanted insight into mental state"],
            ["Justice", "Fair, equitable access; no discrimination or stigmatisation; attention to marginalised groups", "Inclusive validation across skin, hair, age, sex and ability; affordable tiers; global access", "Biased models; premium-only benefits; regional data exploitation"],
            ["Trustworthiness and mental privacy (UNESCO)", "Transparency, traceability, explainability; protection of mental privacy and neural data", "Clear data roles; independent audit; on-device processing; purpose limitation", "Opaque inference; unexplained scores; third-party sharing"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [92, 126, 150, 135], header=True, zebra=True))
    story.append(source_note("Table 4.3. Bioethical mapping. Beauchamp TL, Childress JF. Principles of Biomedical Ethics, 8th ed., Oxford University Press, 2019; "
                            "UNESCO Recommendation on the Ethics of Neurotechnology, 11 November 2025."))

    story.append(Paragraph("4.4 Regulatory map", S["H2x"]))
    rows = [["Instrument", "Jurisdiction", "Status / date", "Relevant obligation or prohibition", "Consumer implication"],
            ["GDPR (EU) 2016/679, Articles 4, 5, 6, 9", "EU/EEA (and effects extraterritorially)", "In force since 2018", "Lawful basis; data minimisation; purpose limitation; special-category conditions; rights of access, correction, erasure; security", "Special-category analysis; explicit consent often needed; deletion and access must work in practice"],
            ["UNESCO Recommendation on the Ethics of Neurotechnology", "194 member states (standard-setting, not directly binding)", "Adopted 11 November 2025", "Neural data as sensitive; prior free informed consent; mental privacy; no coercion; child protection; enhancement cautions", "Shapes national law and procurement; a benchmark for trust claims"],
            ["EU AI Act (Regulation (EU) 2024/1689)", "EU", "Prohibitions from 2 February 2025; high-risk obligations from 2 December 2027 (certain uses) or 2 August 2028 (product-embedded)", "Prohibits manipulative techniques and emotion recognition in workplaces and education; high-risk obligations for biometric categorisation and certain emotion uses", "Higher compliance cost for devices that infer emotion or categorise; documentation, testing, human oversight"],
            ["EU Charter for the Responsible Development of NeuroTechnologies", "EU industry and research stakeholders", "2025 (voluntary)", "Commitments on rights, privacy by design, high-risk AI compliance, transparency", "Market signalling; useful procurement and partnership language"],
            ["US FDA device pathway / FTC Act Section 5", "United States", "Case-by-case; FTC enforcement ongoing", "Device clearance or authorisation if marketed for a medical purpose; prohibition of deceptive or unfair practices", "Claims must match evidence; 'wellness' positioning affects regulatory route"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [104, 74, 104, 138, 153], header=True, zebra=True))
    story.append(source_note("Table 4.4. Regulatory map. Dates reflect the instruments' published application timelines as of 6 December 2026; "
                            "national implementations and guidance may differ."))
    story.append(P(
        "Two points deserve emphasis. First, the law is mostly <b>general-purpose</b>: GDPR and the AI Act protect "
        "people through categories such as health data, biometrics and high-risk systems rather than a dedicated "
        "'neural data' statute in most jurisdictions. Second, classification is fact-specific. A device marketed only "
        "for relaxation may sit outside medical-device rules but still inside data-protection law; a device that "
        "infers emotion at work may face the AI Act's prohibited-practice rules. Companies should document the "
        "classification rationale rather than assume the wellness label avoids regulation."))

    story.append(Paragraph("4.5 Ethical risk register", S["H2x"]))
    story.append(P(
        "The register uses a 5x5 matrix: likelihood (1 rare to 5 almost certain) and impact (1 minor to 5 severe). "
        "Scores are the product. Bands: 15-25 critical, 10-14 high, 5-9 medium, 1-4 low. Residual risk reflects "
        "the controls a well-resourced consumer wellness team should have in place; it is a target, not a guarantee."))
    rows = [["ID", "Risk", "L", "I", "Score", "Principle / framework", "Existing or required controls", "Residual L/I (score)", "Owner"],
            ["R1", "Unauthorised secondary use of neural or inferred data (advertising, insurers, employers)", "4", "5", "20", "Autonomy; GDPR Arts 5-6, 9; UNESCO 49-50", "Purpose limitation; on-device scoring; opt-in secondary use; independent audit", "2/3 (6)", "CPO / legal"],
            ["R2", "Re-identification from neural signatures or combined datasets", "3", "5", "15", "Autonomy; mental privacy; GDPR Art 9; UNESCO 49", "Aggregation; no raw upload; k-anonymity checks; separate identifiers", "2/4 (8)", "Security"],
            ["R3", "Misleading efficacy or cognitive-enhancement claims", "4", "4", "16", "Beneficence/non-maleficence; FTC Act; UNESCO 40-42", "Claims review; evidence dossiers; clinical advisory; clear uncertainty", "2/3 (6)", "Marketing / clinical"],
            ["R4", "Consent failure, bundled permissions or dark patterns", "3", "4", "12", "Autonomy; GDPR Arts 4, 7; UNESCO 45-46", "Layered plain-language consent; one-step withdrawal; just-in-time permissions", "2/3 (6)", "Product / legal"],
            ["R5", "Algorithmic bias across skin, hair, age, sex or ability", "2", "4", "8", "Justice; UNESCO 27-30; AI Act data governance", "Diverse validation; fairness and calibration testing; fallback signals", "1/3 (3)", "R&D"],
            ["R6", "Data breach, insecure transmission or excessive retention", "4", "3", "12", "Non-maleficence; GDPR Art 32; UNESCO 50", "Encryption; minimal retention; penetration testing; incident drills", "3/3 (9)", "Security"],
            ["R7", "Exploitation of vulnerable users (children, cognitive impairment, mental health)", "2", "5", "10", "Beneficence; best interests of the child; UNESCO 45, 156", "Age gates; default-off; clinical oversight; no advertising to minors", "1/4 (4)", "Product / legal"],
            ["R8", "Workplace or education coercion, productivity monitoring or emotion inference", "3", "3", "9", "Autonomy; AI Act prohibitions; UNESCO 45", "Procurement rules; explicit opt-in; blocked use cases; worker consultation", "2/2 (4)", "Legal / comms"],
            ["R9", "Function creep into insurance pricing or eligibility decisions", "4", "2", "8", "Justice; non-discrimination; UNESCO 30", "Contractual bars; purpose limitation; transparency; audit logs", "2/2 (4)", "Legal"],
            ["R10", "Artifact-driven wrong inference (signal quality misread as a mental state)", "3", "2", "6", "Non-maleficence; AI Act accuracy/robustness", "Signal-quality flags; calibration; disclaimers; human review for high-stakes uses", "2/2 (4)", "Engineering"],
            ["R11", "Lock-in and service withdrawal leaving users without data or support", "2", "3", "6", "Autonomy; consumer protection", "Export standards; escrow; continuity commitments", "1/2 (2)", "Product"],
            ["R12", "E-waste, materials and supply-chain impacts", "1", "2", "2", "Environment; UNESCO environment provisions", "Repairability; recycling; material disclosure; responsible sourcing", "1/1 (1)", "Sustainability"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [22, 112, 16, 16, 28, 86, 112, 62, 45], header=True, zebra=True, size=6.9))
    story.append(source_note("Table 4.5. Ethical risk register. L = likelihood, I = impact, both on 1-5 scales; score = L x I. "
                            "Residual risk assumes the listed controls are implemented and audited. Ratings are author judgements, not measurements."))
    story.append(Fig(fig5, 470, 300))
    story.append(caption(5, "Ethical risk heat map for risks R1-R12.",
                        "Author assessment using the 5x5 matrix in Table 4.5; positions indicate likelihood (x-axis) and impact (y-axis)."))
    story.append(P(
        "The register is deliberately front-loaded about misuse and inference rather than about cybersecurity alone. "
        "A breach is dramatic but usually detectable and remediable; a decade of quiet secondary use or a biased "
        "inference that shapes someone's insurance or employment is slower, harder to prove and harder to undo. "
        "The highest-scoring risks are therefore those that combine sensitive data with weak visibility: R1 "
        "(secondary use), R3 (claims) and R2 (re-identification)."))

    story.append(Paragraph("4.6 What trust studies show", S["H2x"]))
    rows = [["Study", "Design and sample", "Key finding", "Limitation"],
            ["Duke University consumer brain-wearable survey (2018)", "Survey 1: n = 526 (MTurk); Survey 2: n = 1,513 nationally representative panel", "58% were not comfortable sharing brain-wearable data with third parties even when they controlled sharing preferences; thoughts and specific mental content ranked among the most sensitive concepts", "2018 data; pre-dates current AI inference and subscription models; self-reported intent"],
            ["U.S. brain-data sensitivity survey (Journal of Law and the Biosciences, 2024)", "Nationwide survey, n = 2,576; fielded 1-7 December 2017", "About a third rated concentration (37.8%), alertness (36.3%), drowsiness (34.2%) and focus (32.8%) as 'very sensitive'; sleep patterns 24.3%; brain data sat between private identifiers and public preferences", "Fielded in 2017; conceptual scale, not a product-specific trial"],
            ["Spanish neuroprivacy user study (AEPD, 2024)", "User study, n = 287; Contextual Integrity framework", "77.6% positive and 33.9% negative attitudes (some both); 51% assumed consent was given when answering data-flow questions; 43% were wearable users and showed greater willingness to share; advertising use drew strong concern", "Single country; convenience sample; consent assumptions are indirect"],
            ["Qualitative study of consumer health technologies (2025)", "Guided interviews plus pre-interview questionnaires; n reported only in the full article", "Participants generally preferred sharing with research institutions over corporations or insurers; were sceptical of broad consent; raised data security, behavioural pressure and normalisation of self-optimisation", "Qualitative; not generalisable to prevalence; n not stated in the abstract used here"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [112, 118, 170, 115], header=True, zebra=True))
    story.append(source_note("Table 4.6. Consumer trust and sensitivity studies. Full citations in References; details of the 2025 qualitative study "
                            "should be checked in the full text."))
    story.append(P(
        "The studies converge on a counterintuitive pattern: interest is high, but trust is conditional and "
        "comprehension is low. People want the technology and also want control; they often do not understand what "
        "they have consented to; and they distinguish sharply between research and commercial uses. For a consumer "
        "product, that argues for a trust architecture that is visible at the point of use, not buried in a policy: "
        "what is measured, where it goes, who can see it, how long it is kept and how to stop it."))

    story.append(Paragraph("4.7 Designing for trust: six testable commitments", S["H2x"]))
    rows = [["Commitment", "Design requirement", "User-visible test"],
            ["Minimise", "Collect the minimum signal and derive the minimum state needed for the feature", "Can the user see and delete the raw data? Is any inferred score used for a purpose they did not request?"],
            ["Process locally where possible", "On-device feature extraction; encrypted transit; minimal cloud payload", "Does the app work offline? What exactly is uploaded? Can the user inspect the data flow?"],
            ["Explain in plain language", "What is measured, what is inferred, how confident the system is, and what it cannot do", "Can a non-expert explain the score after one reading? Are limitations displayed?"],
            ["Control by default", "Granular, revocable permissions; no secondary use unless separately opted in", "Can the user change or withdraw consent in one step and see the effect?"],
            ["Independent assurance", "Third-party security and fairness audits; transparent incident history", "Are audit summaries available? Are material breaches disclosed?"],
            ["Exit with dignity", "Data export, device resale or wipe, continued access to history where reasonable", "Can the user leave with their data and a clear path? Is support guaranteed?"]]
    story.append(table([[Paragraph(a, S["TblH"] if i == 0 else S["Cell"]) for a in r] for i, r in enumerate(rows)],
                       [110, 220, 173], header=True, zebra=True))
    story.append(source_note("Table 4.7. Trust-by-design commitments. The tests are author-defined questions for procurement and product review; "
                            "they are not a certified compliance standard."))
    story.append(PageBreak())
    return story