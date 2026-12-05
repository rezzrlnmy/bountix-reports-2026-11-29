## 6. Counter-consensus, limitations and recommendations

The strongest counter-consensus is that open-weight deployment is not cheaper, safer or more transparent merely because the weights are downloadable. The Stanford Index's finding that 81 of 102 notable 2025 models were released without training code undercuts the transparency claim at the ecosystem level (Stanford HAI, "Research and Development"). McKinsey's survey shows broad use but minority scaling, with nearly two-thirds of organisations still not scaling AI across the enterprise (McKinsey & Company, "State of AI 2025"). IBM's governance data shows that most organisations have only moderate or limited risk coverage, which means the operational controls that make self-hosting defensible are often the missing ingredient (IBM). Futurum's evidence is explicit that self-hosting now holds up half of pilots and that only 10 per cent of in-house builds report sustained ROI at scale, while 52 per cent of non-users lack the required skills (Express Computer). On cost, list prices show a nine-fold gap between median closed and open-weight models, but that gap excludes engineering, idle capacity and governance, and it can narrow or reverse at low utilisation (Software Strategies). On capability, the best open-weight models trailed the closed frontier by four months and eight points as of early 2026, even after a two-year closure of a twelve-month gap (Software Strategies), while the Stanford Index puts the top closed model's lead over the top open model at 3.3 per cent, up from 0.5 per cent in August 2024 (Stanford HAI, "Technical Performance"). The 90 per cent of agentic workflow steps claim is a strategic planning assumption from Gartner analysts, and their own caveat reduces the realistic saving to five or six times, not twenty (The Register).

The limitations are equally important. The survey evidence relies on self-reporting and on samples that are not random; McKinsey's 2025 survey drew 1,993 participants in 105 countries, and the open-source survey drew 703 participants with AI experience (McKinsey & Company, "State of AI 2025"; McKinsey & Company, "Open Source Technology in the Age of AI"). Vendor case studies, including Pinterest's and AWS's published deployments, are selected for success and do not disclose fully the engineering or governance costs. Licensing texts are authoritative for what they say, but they do not resolve how a court would interpret derivative works, outputs or use restrictions in a given jurisdiction. The report did not conduct a licence-by-licence legal review, and it should not be read as one. The adoption figures also cover AI generally as well as open-weight models; the 42 per cent production figure and the 34 per cent token share are open-weight-specific, while the 88 per cent AI-use figure is not.

The recommendations follow the gates rather than a preferred licence. First, classify the deployment by decision consequence: research, internal knowledge work, customer-facing advice, or regulated high-stakes determination. Second, map the licence against the five gates, recording the commercial threshold, the permitted and prohibited uses, the derivative and sublicensing rights, the training-data position, and the indemnity position. Third, require provenance and output-review evidence proportionate to the classification. Fourth, pilot with a managed open-weight endpoint and a measured cost per successful business task before committing to self-hosting; require a named engineering owner, a model registry and an exit test. Fifth, map the deployment against sector and jurisdiction obligations, including the EU AI Act timelines, export controls and customer contract flow-downs. Sixth, review at each model or licence change, because a licence that was acceptable at a 100-million-user scale may not be at 800 million, and a permissive licence may become a liability if the use changes.

On the question of a single recommended licence, the evidence does not support one. Apache 2.0 and MIT offer the greatest freedom and the least contractual friction, but they provide no behavioural controls and no indemnity. Llama 3 offers a familiar governance model and derivative ownership, but its 700-million-user gate, acceptable-use policy, prohibition on using outputs to improve other models and litigation-termination clause create ongoing obligations (Meta Platforms). Gemma offers broad commercial rights with flow-down and remote enforcement (Google). NVIDIA's Open Model Agreement is commercially permissive with no user gate, but its Community Model License gates production behind a subscription in many configurations (NVIDIA). OpenRAIL-M adds behavioural restrictions that can disqualify high-risk uses but can also provide a ready-made responsible-use framework (BigScience). The right answer depends on whether the enterprise is buying freedom, control or compliance, those are different purchases. A knowledge-intensive organisation should choose the least restrictive licence that satisfies its gates, then add contractual protections the licence does not contain.

The conclusion is that open-source LLM licensing is a maturation of the open-source software model under a heavier regulatory and commercial load. The licences are more detailed, the use policies are more enforceable and the commercial gates are more common. Adoption is real but uneven: open weights are present in production and carry a growing share of tokens, yet most organisations remain in pilot or experimentation, and the ones that scale report hybrid architectures, strong governance and a deliberate choice about which tasks deserve frontier models. For law, finance, healthcare administration and engineering, the decisive questions are not whether a model is open, but who may modify and redistribute it, what it may be used for, what data trained it, who can run it, and who absorbs the risk when it fails. Those questions can be answered with the framework in this report,

## Works Cited

Apache Software Foundation. "Apache License 2.0." *Apache Software Foundation*, www.apache.org/licenses/LICENSE-2.0.

BigScience. "BigScience OpenRAIL-M License." *Hugging Face*, bigscience.huggingface.co/blog/bigscience-openrail-m. Accessed 4 Dec. 2026.

Crowell & Moring. "Artificial Intelligence and Open Source Data and Software: Contrasting Perspectives, Legal Risks, and Observations." *Crowell & Moring*, 2025, theaicounsel.net/wp-content/uploads/2025/07/artificial-intelligence-and-open-source-data-and-software-contrasting-perspectives-legal-risks-and-observations.pdf.

European Commission. "AI Act." *Shaping Europe's Digital Future*, 27 Nov. 2026, digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai.

European Parliament and Council of the European Union. Regulation (EU) 2026/1744 of 8 July 2026 amending Regulation (EU) 2024/1689 as regards the adaptation of certain rules for high-risk artificial intelligence systems. *Official Journal of the European Union*, 24 July 2026, eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:02024R1689-20260727.

Express Computer. "The Linux Moment for AI? Open Weight Models Promise 90% of the Performance at a Fraction of the Cost." *Express Computer*, 22 Oct. 2026, expresscomputer.in/artificial-intelligence-ai/the-linux-moment-for-ai-open-weight-models-promise-90-of-the-performance-at-a-fraction-of-the-cost/141981/.

Google. "Gemma Terms of Use." *Gemma*, 1 Apr. 2026, gemma.ai/resources/terms/.

IBM. "CIOs Face a Critical Gap as AI Risk Governance Falls Behind." *IBM Think*, 22 Oct. 2025, ibm.com/think/insights/cios-ai-risk-governance-gap.

IBM Institute for Business Value. "Go Further, Faster with AI." *IBM*, 9 Dec. 2025, ibm.com/thought-leadership/institute-business-value/report/ai-governance-trends.

Knobbe Martens. "Open Source Licensing Considerations for Artificial Intelligence Application." *Law.com Legal Tech News*, 23 Apr. 2025, www.knobbe.com/wp-content/uploads/2025/04/Legaltech-News-Open-Source-Licensing.pdf.

Law Reform Institute. *Export Controls and Open-Weight AI*. Law Reform Institute, 2026, lawreforminstitute.org/openweights081726.pdf.

McKinsey & Company. "Open Source Technology in the Age of AI." *McKinsey & Company*, Apr. 2025, storage.ghost.io/c/44/95/449506ca-034e-480f-9725-fcde08ef1cc1/content/files/2025/04/Open-source-technology-in-the-age-of-AI.pdf.

McKinsey & Company. "The State of AI in 2025: Agents, Innovation, and Transformation." *McKinsey & Company*, 2025, www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025.

McKinsey & Company. "The State of AI in 2026: On the Road to ROI." *McKinsey & Company*, 25 Aug. 2026, www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai.

Meta Platforms. "Meta Llama 3 License." *Meta*, 18 Apr. 2024, dev.meta.ai/llama/llama3/license.

NVIDIA. "NVIDIA Open Model Agreement." *NVIDIA*, 2 Apr. 2026, www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/.

Open Source Initiative. "The Open Source AI Definition 1.0." *Open Source Initiative*, 27 Oct. 2024, opensource.org/ai/open-source-ai-definition.

Open Source Initiative. "The MIT License." *Open Source Initiative*, opensource.org/license/mit. Accessed 4 Dec. 2026.

Software Strategies. "Open-Weight AI Models Are Four Months Behind and 9x Cheaper." *Software Strategies Blog*, 19 Nov. 2026, softwarestrategiesblog.com/2026/11/19/.

Stanford Institute for Human-Centered AI. "Research and Development." *AI Index Report 2026*, Stanford University, 2026, hai.stanford.edu/ai-index/2026-ai-index-report/research-and-development.

Stanford Institute for Human-Centered AI. "Technical Performance." *AI Index Report 2026*, Stanford University, 2026, hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance.

Suarez, Christopher A., and Bill Toth. "The Future of 'Open Source' in the Age of AI." *Landslide*, American Bar Association, Spring 2025, americanbar.org/groups/intellectual_property_law/resources/landslide/2025-spring/future-open-source-age-ai.

The Register. "Open Models Can Do 90% of Agentic Work at a Twentieth of the Cost of a Frontier LLM: Gartner." *The Register*, 3 Nov. 2026, www.theregister.com/ai-and-ml/2026/11/03/open-models-can-do-90-of-agentic-work-at-a-twentieth-of-the-cost-of-a-frontier-llm-gartner/5307132.

U.S. Government Publishing Office. "Revoking Model Weights Controls." *Federal Register*, 19 Nov. 2026, www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm.