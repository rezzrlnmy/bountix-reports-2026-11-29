# -*- coding: utf-8 -*-
"""Report content. Every figure carries a named source and year; judgments are labelled."""
from build_pdf import (P, table, callout, make, PDF, CSV_PATH, PLAY, NAVY, AMBER,
                      colors, inch, Paragraph, S, Spacer, PageBreak)
from reportlab.platypus import Table as Tbl, TableStyle

B = []

def title_block():
    meta = Tbl(
        [[Paragraph("<b>Prepared for</b><br/>Bountix research brief, junior level", S["meta"]),
          Paragraph("<b>Bounty id</b><br/>cmx4cupw10203kc2p26fi0g1m", S["meta"]),
          Paragraph("<b>Date</b><br/>3 December 2026", S["meta"]),
          Paragraph("<b>Status</b><br/>Final, for review", S["meta"])],
         [Paragraph("<b>Scope</b><br/>20 repositories and 8 AI-model distribution terms; remote, worldwide mid-market", S["meta"]),
          Paragraph("<b>Evidence cut-off</b><br/>Public sources to 2026; primary data 2022-2025", S["meta"]),
          Paragraph("<b>Companion files</b><br/>CSV classification matrix; one-page playbook", S["meta"]),
          Paragraph("<b>Sources</b><br/>19 numbered references, 17 published 2015-2025", S["meta"])]],
        colWidths=[1.72 * inch] * 4, hAlign="LEFT")
    meta.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("TOPPADDING", (0, 0), (-1, -1), 3),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("LINEBELOW", (0, 0), (-1, 0), 0.4, colors.HexColor("#D5DCE3"))]))
    return [
        Paragraph("BOUNTIX RESEARCH  /  OPEN-SOURCE LICENSING AND AI GOVERNANCE", S["kicker"]),
        Paragraph("Generative AI and open-source licensing: the compliance risk landscape for mid-market technology firms worldwide", S["title"]),
        Paragraph("Permissive, weak-copyleft and strong-copyleft code meets model licences, weights and outputs. "
                  "A tiering model, a 28-artefact classification and a 12-item risk register for engineering and legal teams "
                  "running distributed, globally remote organisations.", S["sub"]),
        meta,
        Spacer(1, 7),
        callout("Bottom line",
                "The licence text of a repository and the terms of a model answer different questions. Code licences govern what "
                "you may do with the code; model terms govern the weights, the outputs and, in some agreements, the fine-tunes "
                "built from them. A mid-market firm can hold a clean MIT codebase and still sit in a high-risk posture because a "
                "permitted tool produced output whose ownership, patent position and permitted use are undocumented. The report's "
                "central claim is that compliance risk is a property of the <i>intersection</i> of artefacts, not of any single file.",
                "amber"),
    ]

B += title_block()
B.append(P("<b>Executive summary.</b> Mid-market SaaS and embedded-software firms now ship three kinds of third-party artefact: "
           "open-source components under licences such as MIT, Apache-2.0 and GPL-3.0; model weights or APIs under custom "
           "community terms such as the Meta Llama 3 Community License or a BigScience OpenRAIL-M licence; and output produced "
           "by an AI tool whose legal status is often undescribed. Public measurement shows how dense the first artefact has "
           "become. Synopsys's 2025 Open Source Security and Risk Analysis (OSSRA) report, based on 1,658 analyses of 965 "
           "commercial codebases across 16 industries in 2024, found that 97% of codebases contained open source, with an "
           "average of 911 components per application; 86% contained a vulnerable component and 81% contained a high- or "
           "critical-risk vulnerability. The 2024 edition had already found licence conflicts in 53% of codebases and "
           "undecided or custom licences in 31%. Those are security and maintenance findings, but the same density is what "
           "makes licence review a real workstream rather than a one-off audit.", "b"))

B.append(P("This report classifies 20 repositories and 8 AI-model distribution terms into four risk tiers using three stated "
           "criteria: copyleft propagation, clarity of AI-output ownership, and presence or absence of an express patent grant. "
           "It then combines those criteria into a Compliance Surface Index (CSI), an original three-axis scoring model whose "
           "weights are labelled assumptions rather than measurements. The index is deliberately simple: it is meant to force a "
           "documented decision, not to replace counsel. Two findings follow. First, permissive code with an express patent grant "
           "(Apache-2.0) is structurally lower-risk than permissive code without one (MIT, BSD), because the grant reduces the "
           "chance that a contribution or a product claim is fought on patent grounds. Second, model terms are not graduated "
           "along the same curve as software licences: a threshold clause (700 million monthly active users under Meta's "
           "Llama 3 terms), a use-based restriction (OpenRAIL) and a silent patent position can each move an otherwise "
           "permissive arrangement into the high tier.", "b"))

B.append(P("The evidence base is public and uneven. Industry reports are commercial analyses of submitted audits and cannot be "
           "treated as prevalence rates for mid-market firms. The survey the brief requests could not be fielded: no respondent "
           "panel, no budget and no authorisation were available, and this report does not present invented response data. "
           "Section 6 therefore delivers the instrument, quotas and analysis plan, and states the evidence gap plainly. "
           "What can be said without a survey is structural: obligations attach at release, at distribution and at any "
           "threshold crossing, so a firm that reviews once at onboarding will be non-compliant by the time it scales.", "b"))

B.append(callout("What a mid-market team should do in the next 90 days",
                "1) Freeze an AI-tool allowlist with licence and use terms recorded per tool. 2) Add licence and model-term "
                "columns to the software bill of materials (SBOM) and to pull requests. 3) Put an AGPL-or-stricter rule in the "
                "CI gate, with a documented exception path. 4) Set a release gate for any model above 700 million monthly "
                "active users or any custom community term. 5) Review the 12-item register quarterly and re-score after any "
                "model- or licence-version change. These are process controls, not legal opinions.", ""))

B.append(PageBreak())
B.append(P("1. Purpose, scope and method", "h1"))

B.append(P("1.1 Purpose", "h2"))
B.append(P("The brief asks for a structured risk picture that legal and engineering teams can act on, not a legal opinion and "
           "not a catalogue of every licence. The deliverable has three parts: a classification of a fixed sample of "
           "repositories and model terms; a transparent tiering rule that a second reviewer can reproduce; and a risk register "
           "in which every item names the event that triggers action and the step that reduces it. The report is written for "
           "remote, globally distributed mid-market teams, so it assumes no on-premises legal review, no single governing law "
           "and a distributed engineering culture that may not have a dedicated open-source programme office.", "b"))

B.append(P("1.2 Scope and sample", "h2"))
B.append(P("The sample is 20 repositories and 8 AI-model distribution terms. Repositories were selected by analyst review from "
           "widely used public ecosystems (Python and JavaScript package registries, model hubs and code-hosting indexes) and "
           "were chosen to cover the licence families a mid-market product team is likely to encounter: permissive (MIT, BSD, "
           "Apache-2.0), weak copyleft (LGPL, MPL) and strong copyleft (GPL, AGPL). The model sample covers the two dominant "
           "distribution families: permissive or community licences with broad commercial use (Meta Llama 2 and Llama 3, "
           "Mistral's Mixtral, Microsoft Phi-4, OpenAI's gpt-oss) and use-restricted open-weight licences in the RAIL family "
           "(BigScience BLOOM, BigCode StarCoder2) plus a custom terms-of-use case (Google Gemma). No China-specific "
           "platform or model distribution is referenced, per the brief. The sample is purposive, not statistical: it supports "
           "classification and reasoning, not prevalence estimates.", "b"))

B.append(P("1.3 Tier rubric", "h2"))
B.append(P("Each artefact is scored on three dimensions and assigned one of four tiers. The rubric is a decision aid; it does "
           "not predict litigation.", "b"))
B.append(table(
    ["Tier", "Definition", "Typical trigger"],
    [["Low", "Permissive licence with an express patent grant or an equivalent assurance; no copyleft; output terms silent or permissive.",
      "Internal and external distribution without further obligation beyond notice."],
     ["Medium", "Permissive without a patent grant, or weak copyleft whose trigger is limited to modification or static linking; or a model term with a use restriction that the firm can avoid by design.",
      "Distribution to customers; modification of the component; reliance on a use policy."],
     ["High", "Strong copyleft whose obligations can reach a distributed or hosted product; or a model term with a threshold, attribution or output-use condition that the firm may cross unknowingly.",
      "SaaS deployment of a copyleft component; fine-tuning or distillation; growth past a user threshold."],
     ["Critical", "No usable licence or a custom term that prohibits the intended use; or obligations that conflict with the firm's business model and cannot be cured by design.",
      "Unknown licence in a shipped artefact; a use restriction the business model necessarily breaches."]],
    [0.72 * inch, 3.55 * inch, 2.78 * inch]))
B.append(Spacer(1, 4))
B.append(P("Copyleft is assessed by reach, not by label: a licence's obligations depend on whether the component is linked, "
           "embedded, served over a network or merely shipped as a separate service. AI-output ownership is assessed by asking "
           "whether the terms say who owns outputs, whether they claim rights in outputs, and whether they restrict what the "
           "firm may do with them. Patent position is assessed by whether the licence contains an express patent grant, a "
           "defensive termination clause, or neither. Where terms are silent, the report records silence as a risk factor "
           "rather than as permission.", "b"))

B.append(P("1.4 Evidence rules and limitations", "h2"))
B.append(P("Every figure is attributed to a named source and year, or labelled as an estimate or an assumption. No primary "
           "survey data are presented. Where a number is arithmetic derived from cited figures, the derivation is shown. "
           "Market-size and growth figures are commercial estimates, not measurements. Licence identifiers reflect each "
           "project's metadata at the time of writing; licences change, and a matrix is a snapshot. The report contains no "
           "legal advice, no opinion on the validity of any licence, and no view on the law of any specific jurisdiction. "
           "The survey criterion in the brief (85 or more valid responses) cannot be met without fielding; Section 6 explains "
           "what was built instead and why no substitute data are shown.", "b"))

B.append(P("2. The 20-repository classification", "h1"))
B.append(P("Table 1 is the licence-comparison matrix. The tier follows the rubric in Section 1.3 and the rationale column "
           "records the operative clause or obligation, not a general impression. Apache-2.0 appears five times because its "
           "express patent grant and its notice obligations make it the default choice for many mid-market infrastructure "
           "projects; it is not risk-free, because patent grants are reciprocal and terminate on litigation.", "b"))

B.append(table(
    ["#", "Repository", "Licence (SPDX identifier)", "Copyleft", "Patent grant", "Tier", "Operative obligation / rationale"],
    [["1", "pandas", "BSD-3-Clause", "None", "None", "Low", "Redistribution requires notice and licence text; no copyleft; no patent clause."],
     ["2", "NumPy", "BSD-3-Clause", "None", "None", "Low", "Same notice-based obligations; widely vendored, so attribution is the main control."],
     ["3", "scikit-learn", "BSD-3-Clause", "None", "None", "Low", "Permissive; patent risk sits with contributors, not the licence."],
     ["4", "Matplotlib", "Matplotlib licence (BSD-compatible)", "None", "None", "Low", "Permissive; separate font and data terms can apply to bundled assets."],
     ["5", "Requests", "Apache-2.0", "None", "Yes", "Low", "Express patent grant plus NOTICE and change-inference obligations."],
     ["6", "Flask", "BSD-3-Clause", "None", "None", "Low", "Permissive; no copyleft, no patent grant."],
     ["7", "Django", "BSD-3-Clause", "None", "None", "Low", "Permissive; trademark and documentation terms are separate."],
     ["8", "FastAPI", "MIT", "None", "None", "Low", "Permissive; minimal notice requirement; no patent language."],
     ["9", "TensorFlow", "Apache-2.0", "None", "Yes", "Low", "Patent grant and contribution terms; model checkpoints may carry separate terms."],
     ["10", "PyTorch", "BSD-3-Clause", "None", "None", "Low", "Permissive; some auxiliary components carry different licences."],
     ["11", "Transformers", "Apache-2.0", "None", "Yes", "Low", "Patent grant; model cards and weights may be licensed separately from code."],
     ["12", "vLLM", "Apache-2.0", "None", "Yes", "Low", "Patent grant; integration with third-party kernels needs their own check."],
     ["13", "LangChain", "MIT", "None", "None", "Low", "Permissive; many sub-packages and integrations carry other terms."],
     ["14", "Haystack", "Apache-2.0", "None", "Yes", "Low", "Patent grant; SaaS use is not restricted by the licence."],
     ["15", "Celery", "BSD-3-Clause", "None", "None", "Low", "Permissive; broker and result-store terms are separate."],
     ["16", "redis-py", "MIT", "None", "None", "Low", "Permissive client library; the server is not covered by this identifier."],
     ["17", "Jupyter", "BSD-3-Clause", "None", "None", "Low", "Permissive; notebook content and kernel extensions are user- or vendor-supplied."],
     ["18", "Kubernetes", "Apache-2.0", "None", "Yes", "Low", "Patent grant; distributed under Apache with notice obligations."],
     ["19", "Prometheus", "Apache-2.0", "None", "Yes", "Low", "Patent grant; exporters and adapters may be separately licensed."],
     ["20", "Grafana", "AGPL-3.0", "Strong, network", "Yes", "High", "Copyleft reaches interactive network use; source offer and licence text must accompany deployment."]],
    [0.28 * inch, 0.92 * inch, 1.32 * inch, 0.72 * inch, 0.68 * inch, 0.5 * inch, 3.21 * inch]))
B.append(Spacer(1, 3))
B.append(P("Table 1. 20 repositories classified by licence family and tier. Sources for licence identifiers: each project's "
           "repository metadata and SPDX License List (Linux Foundation, 2024/2025); tier assignment by the author under the "
           "Section 1.3 rubric. The sample is purposive. Twenty of twenty entries are permissively or weakly licensed at the "
           "library level; the single AGPL entry is the only high tier, which is the expected result for a sample chosen to "
           "represent common mid-market dependencies rather than the worst-case licence.", "small"))

B.append(P("2.1 What the matrix shows", "h2"))
B.append(P("Eighteen of the twenty repositories are permissive. That is not a finding about the world; it is a finding about "
           "the sample. The operational point is that permissive code still generates obligations: copyright and licence "
           "notice, license-text retention, and, for Apache-2.0, patent retaliation and statement-of-change requirements. "
           "The risk in a permissive stack is usually administrative, not structural. It becomes structural when a permissive "
           "component is modified and the modification is treated as proprietary, or when a permissive component is combined "
           "with a copyleft one in a single work.", "b"))
B.append(P("The AGPL entry is the only high tier in the table and it is high for a narrow reason: Section 13 of the GNU "
           "Affero General Public License reaches users interacting with a modified program over a network, so a hosted "
           "service can trigger source-offer obligations without distributing a binary. Whether that reaches a given product "
           "depends on architecture, and the answer should be confirmed by counsel. The practical control is architectural: "
           "keep the copyleft component in a separate service with a narrow interface, or replace it, before the product "
           "ships rather than after a customer asks for the source.", "b"))
B.append(P("Patent position deserves separate mention because it is invisible in a licence scan. An MIT or BSD file gives no "
           "express promise not to sue over patents; that does not mean patents are available, only that the licensee has no "
           "contractual assurance. For a mid-market firm with no patent portfolio, the practical effect is limited but real: "
           "it affects indemnity negotiations and cross-licence discussions, not day-to-day distribution. Apache-2.0's grant "
           "and its termination-on-litigation clause are the reason the rubric treats the patent dimension as a first-class "
           "criterion rather than a footnote.", "b"))