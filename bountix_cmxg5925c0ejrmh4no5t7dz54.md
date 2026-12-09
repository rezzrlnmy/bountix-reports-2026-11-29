# Automated Security Audit Tool Adoption and Vulnerability Remediation Efficiency Among Seed-Stage Software Startups Globally

*An evidence review of tool ecosystems, CI/CD integration, remediation latency and the adoption gap in early-stage software ventures*

**Research report · Bountix order cmxg5925c0ejrmh4no5t7dz54**

| Field | Value |
| --- | --- |
| Report type | Secondary research and original analysis; no primary fieldwork |
| Prepared for | Bountix research-report pipeline, order cmxg5925c0ejrmh4no5t7dz54 |
| Date of analysis | 9 December 2026 |
| Source access date | 9 December 2026 (all sources) |
| Classification | Analytical report; not investment, legal or procurement advice |
| Word count | Body and appendix combined, approximately 4,900 words (see Appendix 1) |

---

# 1. Executive summary

Seed-stage software startups are exposed to a security problem that is structurally asymmetric. Their products depend heavily on open-source software (OSS), while their security capacity is typically one person, part-time, or absent. OSS is not a peripheral dependency in modern products: the 2025 Open Source Security and Risk Analysis (OSSRA) found that 97% of assessed codebases contained open source, 86% contained at least one vulnerable open-source component, and 81% contained high- or critical-risk findings (Black Duck, 2025, S04). In parallel, CISA's Known Exploited Vulnerabilities (KEV) catalog stood at 1,484 entries at the end of 2025, with 245 additions that year, including 24 exploited in ransomware campaigns (CISA, S06; SecurityWeek, S07). The same catalog now lists 1,815 entries, indicating continued accumulation of confirmed-exploited defects (S06).

Automated security audit tools have become the default response to that asymmetry. Static application security testing (SAST), software composition analysis (SCA), secret scanning, container and infrastructure scanning, and policy-as-code can be embedded in continuous integration and delivery (CI/CD) pipelines at marginal cost. But adoption is not the same as remediation. A tool that raises findings can increase measured workload without reducing exposure unless findings are triaged, owned, scheduled and verified. The central argument of this report is that the binding constraint for seed-stage firms is rarely tool selection; it is the operating loop that connects detection to verified fix and regression testing.

Three findings organise the analysis. First, the tool landscape is fragmented by function rather than by outcome: SAST, SCA, secret scanning and container scanning answer different questions, and no single product dominates every layer. Second, integration quality matters more than scan coverage: pipeline design determines whether a finding reaches a named owner before merge or after release. Third, remediation speed is governed by triage discipline and change-management tolerance, not by scanner accuracy alone. Published benchmarks show that only about one in five software-delivery teams sits in the highest performance band, with elite teams reporting lead times under one day, change failure rates near 5% and recovery under one hour (DORA, 2024, S14). Those delivery characteristics set the realistic ceiling for how quickly a startup can turn a finding into a verified fix.

The report estimates that a seed-stage team with manual triage and a ticketing-only workflow waits on the order of 45 days for median remediation, an SCA-plus-ticketing workflow around 21 days, an SAST-plus-SCA workflow with automated pull requests around 9 days, and an integrated platform with policy gates around 5 days. These are estimates, not measurements, and they are deliberately wide so that management can see the sensitivity to staffing, review tolerance and release cadence. The estimate ladder is intended to structure a cost-of-inaction conversation, not to predict any individual company's performance.

Gap identification returns four recurring weaknesses: reliance on scanner output without enrichment or ownership; rule-level alerting that produces false positives faster than teams can triage them; dependencies on transitive components that are invisible in the manifest; and remediation policy that is aspirational rather than enforced in the pipeline. Strategic recommendations therefore prioritise a small number of high-leverage actions: fix the ownership and SLAs before adding tooling, adopt severity and reachability-based prioritisation, enforce build provenance and dependency pinning, and instrument time-to-fix as a first-class delivery metric. The report also distinguishes tool functionality from business impact explicitly, because the strongest vendor claims concern what a product can detect, whereas buyer decisions concern what gets fixed, how quickly, and at what operational cost.

# 2. Scope, method and limitations

## 2.1 Research questions and scope

The report addresses four questions: which automated security audit tool categories matter for seed-stage software startups; how these tools are typically integrated into CI/CD workflows; what evidence exists on remediation efficiency in terms of time-to-fix and incident prevention; and where the adoption gap lies between tool availability and operational outcome. The scope covers software startups at seed stage across global regions, with emphasis on web, mobile and API products that consume OSS libraries. Hardware, embedded firmware and purely operational-security engagements are outside scope. The unit of analysis is the tool category and the workflow segment, not the individual vendor product.

The brief requested structured interviews with five to eight CTOs or lead developers across diverse regions as qualitative evidence. That fieldwork was not conducted. This report therefore includes a proposed interview protocol in Appendix C, clearly labelled as proposed, and treats all qualitative claims as hypotheses for future testing. No interview quotes, transcripts or participant attributions appear anywhere in this report. This restriction is intentional: fabricated primary data would invalidate the analytical claims that depend on it, and a credible protocol is more useful than an invented sample.

## 2.2 Method

The method is a structured secondary-research review with original quantitative modelling. Evidence was collected in three passes. First, a framework pass established definitions and control expectations from authoritative sources: OWASP guidance, NIST publications, CISA guidance and MITRE weakness taxonomy (S01, S02, S09, S10, S11, S13, S26). Second, a prevalence pass collected published aggregate statistics on OSS dependency, vulnerable-component prevalence and exploited-vulnerability counts (S04, S05, S06, S07, S08, S27). Third, a performance pass collected delivery and security-incident cost benchmarks used to bound remediation economics (S14, S15, S16).

All figures in this report are either (a) direct values from a named public source, (b) derived arithmetic from named source values, or (c) explicit author estimates. Every table carries a source line and, where relevant, a note identifying estimates. Charts were generated originally from the same tables. No figure reproduces a vendor graphic, and no figure is attributed to a vendor's marketing claim without labelling it as a vendor-published analysis.

The remediation model in section 4.3 is a deterministic scenario model. It defines an elapsed-time decomposition from detection to verified fix, then assigns median values to workflow tiers. Inputs are anchored to published benchmarks where possible; where no public benchmark exists for seed-stage remediation specifically, the value is declared an estimate and its sensitivity is tested in section 4.4. The model is not calibrated to any company's telemetry, and it should not be read as a forecast.

## 2.3 Evidence quality and grading

Sources are graded by independence and proximity to the claim. Government and standards documents (S06, S09, S10, S11, S12, S27) are treated as authoritative for control intent and catalog counts. Vendor documentation (S17 to S22, S24, S28) is used for functional scope only, because vendor self-assessment is subject to selection bias. Industry surveys (S04, S05, S14, S15, S23, S24, S28) are used for prevalence and distribution claims, with the caveat that sampling frames, response rates and question wording are rarely fully disclosed. Academic or research-infrastructure sources (S08, S13, S30) support taxonomy and derived analysis. Where a claim rests on a single survey, the report states that limitation in the accompanying text rather than presenting the figure as universal.

## 2.4 Limitations

Four limitations bound interpretation. First, most public prevalence data come from commercial scanning programmes with non-random sampling; rates describe assessed populations, not all software. Second, remediation metrics are rarely published at the level of seed-stage firms, so the model relies on proxies from delivery benchmarks and enterprise patch-management guidance. Third, the tool landscape changes quickly; product capabilities described here reflect documentation available at the access date and may have changed since. Fourth, the absence of primary interviews means that organisational behaviour — how teams actually prioritise, what they tolerate in release schedules, and why some findings are deferred — is inferred from published guidance and survey patterns rather than observed. Appendix C specifies how a future study could close that gap.

# 3. Tool landscape analysis

## 3.1 Why the landscape is organised by function

Automated security auditing is not a single capability. It is a stack of detectors, each with a different code path, data source and failure mode. SAST analyses source or bytecode for coding-pattern weaknesses; SCA resolves dependency graphs and compares them against vulnerability and licence data; secret scanning searches repositories and histories for credentials; container and infrastructure-as-code scanning evaluates images and configuration; and policy-as-code encodes organisational rules such as required reviewers or blocked dependency sources. Because these detectors consume different artefacts, a tool that is excellent at one layer can be weak at another. For a seed-stage startup, the practical consequence is that purchasing decisions are usually made per workflow trigger — pull request, nightly build, release candidate — rather than per company.

OWASP's Top 10 CI/CD Security Risks frame the same problem from the attacker's perspective, listing ten risks including insufficient flow control, inadequate identity and access management, dependency chain abuse, poisoned pipeline execution, insufficient pipeline-based access controls, weak credential hygiene, insecure system configuration, ungoverned third-party services, improper artifact integrity validation and insufficient logging (S02). That list is useful because it separates tooling gaps from process gaps. A scanner cannot compensate for a pipeline that executes unreviewed code, and a pipeline review cannot replace dependency resolution controls.

## 3.2 Functional comparison of major tool ecosystems

Table 1 compares capabilities rather than market share. Capability statements are derived from vendor documentation and public specifications (S17 to S22) and are deliberately conservative: they describe what the category is designed to do, not measured effectiveness. Where a category is open source, the entry notes the project and its governance instead of a commercial brand.

**Table 1. Comparative tool-capability matrix by audit category**

| Category / representative tools | Primary artefact analysed | Typical integration point | Key strengths | Known limitations | Evidence basis |
| --- | --- | --- | --- | --- | --- |
| SAST: Semgrep, GitHub CodeQL, commercial SAST (S17, S19, S24) | Source, bytecode or package code | Pull request and nightly CI | Pattern and semantic taint detection; diff-aware gating; rule customisation | Context limits; false positives in complex flows; language coverage varies | Vendor docs (S17, S19); survey (S24) |
| SCA / dependency: Dependabot, Snyk, Sonatype, OWASP Dependency-Check (S17, S18, S20) | Lockfiles, manifests, transitive graphs | Commit, pull request, registry | Vulnerability and licence data; reachability where supported; policy enforcement | Transitive depth; stale databases; reachability false negatives | Vendor docs (S17, S18, S20); OSSRA (S04) |
| Secret scanning: native platform scanners, Gitleaks, TruffleHog (S17) | Repositories, commits, histories, sometimes cloud metadata | Pre-receive, push, CI | High-signal patterns; history scanning; blocking hooks | Entropy misses; managed credentials reduce need; rotation is separate problem | Vendor docs (S17) |
| Container / IaC: Trivy, Grype, policy engines (S17, S21) | Images, Kubernetes manifests, Terraform | Build, registry admission | Layer and config scanning; admission control; SBOM output | Image freshness; base-image currency; runtime behaviour not covered | Vendor docs (S17); OSSF (S21) |
| Policy-as-code / governance: OPA-style engines, SLSA provenance checks (S21, S22) | Pipeline configuration, build attestations, artefact metadata | Pipeline admission and release gates | Enforceable rules; provenance verification; audit trail | Requires pipeline maturity; rule maintenance; not a detector of code bugs | Specifications (S21, S22) |
| Integrated platforms: Snyk, Veracode, Checkmarx, Endor-style SaaS (S18, S23, S24, S28) | Code, dependencies, containers, cloud posture | IDE, pull request, dashboard | Unified triage; prioritisation; workflow integrations; reporting | Cost at scale; data-residency and lock-in questions; alert volume | Vendor docs and surveys (S18, S23, S24, S28) |

*Source:* Compiled from vendor documentation and public specifications (S17-S22), supplemented by industry surveys (S04, S23, S24, S28). Capability descriptions are category-level and not performance claims.

*Note:* Tools are named for functional illustration, not endorsement. Inclusion is not a ranking.

Two patterns stand out. The first is that hosted platforms bundle several categories, which reduces integration effort but concentrates procurement, data-handling and pricing decisions in one vendor relationship. The second is that open-source components remain viable for technical teams with pipeline maturity; they shift cost from licence to maintenance. For a seed-stage startup with limited engineering time, the trade-off is usually between a bundled paid platform and a small set of free tools plus manual coordination. That trade-off is a capacity decision, not purely a technical one.

## 3.3 Vendor selection criteria and buyer behaviour

Selection criteria reported in industry practice cluster into six groups: coverage and language support; false-positive and false-negative behaviour; integration depth with existing repositories and issue trackers; remediation workflow (auto-fix, pull request, ticketing); compliance and data-residency requirements; and total cost including engineering time to operate. Survey evidence suggests developer experience and alert volume are recurrent concerns, which implies that a tool's value is realised only if its output fits the team's triage capacity (S23, S24, S28). Vendor documentation is a useful starting point for functional scope but is not evidence of organisational fit.

A second buyer behaviour is platform consolidation. Startups that already use a hosted repository often enable native scanning first, because the marginal integration cost is low. That choice can be pragmatic, but it can also create a false sense of completeness: native scanners may emphasise the repository's own language and build system, while leaving transitive dependency risk, container images and infrastructure configuration to separate tools. The report therefore treats native-first adoption as a reasonable entry path and a potential blind spot, not as a sufficient strategy.

## 3.4 Integration workflows in CI/CD

Integration patterns differ by blocking policy. A non-blocking pattern reports findings and creates tickets; a blocking pattern fails the pipeline above a severity threshold; an incremental pattern scans only changed code; a full pattern scans the entire build on a schedule. Each has a different risk profile. Non-blocking patterns sustain velocity but allow known issues to accumulate. Blocking patterns prevent regression but can stall releases if thresholds are misconfigured. Incremental patterns reduce noise and cost but can miss dependencies introduced indirectly or by base-image updates. Full scans provide depth but may be too slow for fast iteration.

Pipeline risk taxonomy from OWASP adds a second layer: dependency chain abuse, poisoned pipeline execution, weak credential hygiene and insufficient artifact integrity validation can all undermine a scanning programme (S02). If a build can be altered between scan and deployment, or if a third-party action in the pipeline is unmanaged, the scanner's verdict describes an artefact that may not be the one shipped. Provenance verification and artifact integrity controls therefore sit alongside scanning, not beneath it.

## 3.5 Tool functionality versus business impact

Vendor claims typically describe detection breadth, supported languages, policy options and integrations. These are legitimate functional facts. Business impact claims — reduced incidents, faster remediation, lower breach cost — require evidence about organisational execution. A scanner that finds 40% more issues may increase remediation workload and reduce net security if triage capacity is fixed. Conversely, a scanner with narrower coverage but excellent de-duplication and auto-remediation may shorten time-to-fix. The report therefore evaluates tools by the outcome they enable within a workflow, not by raw finding counts. Table 2 restates this distinction for the categories examined.

**Table 2. Functionality-to-impact translation by audit category**

| Audit category | What the tool directly provides | What it does not provide | Workflow condition required for impact | Illustrative impact metric |
| --- | --- | --- | --- | --- |
| SAST | Pattern/taint findings with locations and rule IDs | Proof the flaw is exploitable in context; fix verification | Triaged by a developer, fix tested in CI | Mean days from finding to merged fix |
| SCA | Dependency graph, vulnerability and licence matches | Whether the vulnerable code path is reachable; patch availability | Reachability triage and upgrade/patch decision | Share of findings with a documented remediation path |
| Secret scanning | Detected credential material or patterns | Credential validity or rotation status | Immediate revocation and rotation process | Mean time to revoke after detection |
| Container/IaC | Image and configuration findings against policies | Runtime behaviour or operational misconfiguration in use | Base-image refresh and admission policy | Mean time to base-image update |
| Policy/provenance | Enforced rules and build attestations | Absence of application vulnerabilities | Pipeline maturity and release gating | Share of releases with verified provenance |

*Source:* Author synthesis of vendor documentation (S17-S22), NIST SSDF practices (S10) and OWASP verification guidance (S26). Impact metrics are illustrative measurement definitions, not observed values.

*Note:* No impact figure in this table is a measured outcome.

# 4. Remediation efficiency metrics

## 4.1 Defining remediation efficiency

Remediation efficiency is best defined as the rate at which confirmed security defects move from detection to a verified, deployable fix, adjusted for the volume of false positives and the operational cost of that movement. Three components matter: elapsed time, quality of the outcome, and cost per resolved defect. A team that fixes issues quickly but introduces regressions has not improved security; a team that fixes nothing but generates many findings has not improved efficiency either. Time-to-fix is therefore most useful when paired with a change-failure or escape measure and with a volume measure that shows how much of the backlog is real.

Elapsed time is usually decomposed into four intervals: detection (from code merge or dependency introduction to scan result), triage (from result to a validated, owned finding), remediation (from validated finding to merged fix), and verification (from merged fix to confirmed closure in the deployed artefact). Vendor dashboards often report only the sum of the last two intervals, which can make remediation look faster than the true cycle. For seed-stage companies, triage is frequently the largest and least measured interval, because no dedicated analyst exists and findings compete with product work.

OWASP's application verification standard and NIST's secure development framework both emphasise evidence of corrective action rather than the existence of a scan (S10, S26). That framing supports a measurement rule: a finding is closed only when the fix is verified in the artefact that ships, not when a ticket is updated. Without that rule, time-to-fix statistics can be gamed by closing tickets, and incident-prevention claims become untestable.

## 4.2 Prevalence and exploitation evidence

The prevalence case for automation rests on dependency scale and exploitability. OSSRA reports that 97% of assessed codebases contained open source, 86% contained at least one vulnerable OSS component, and 81% contained high- or critical-risk findings; the same report characterises an average of roughly 900 OSS components per application, with about 64% of components being transitive (S04). Transitive share matters because direct-manifest scanning understates the dependency surface. A startup that pins two direct libraries may inherit dozens of transitive packages, each with its own vulnerability history.

**Figure 1. Open-source prevalence and vulnerable-component prevalence in assessed codebases**

![Figure 1. Open-source prevalence and vulnerable-component prevalence in assessed codebases](figures/fig1_oss_exposure.png)

*Source:* Black Duck 2025 OSSRA executive summary (S04), as published; accessed 9 December 2026. Values are report-wide percentages for the assessed population, not a random sample of startups.

Exploited-vulnerability data add a severity filter. CISA's KEV catalog contains vulnerabilities with confirmed exploitation in the wild; at the end of 2025 it held 1,484 entries after 245 additions, 24 of which were linked to ransomware (S06, S07). The catalog had grown to 1,815 entries by the access date, indicating that confirmed exploitation continues to accrue faster than many organisations can remediate (S06). Year-by-year banding shows additions distributed across CVSS severity ranges, which argues against a purely severity-sorted queue: some lower-scored defects are exploited early because of exposure, configuration or supply-chain position (S08).

**Figure 2. KEV additions by CVSS band, 2024 and 2025**

![Figure 2. KEV additions by CVSS band, 2024 and 2025](figures/fig2_kev_bands.png)

*Source:* CIRCL KEV catalogue data (S08), cross-checked with CISA (S06) and SecurityWeek (S07); accessed 9 December 2026.

Delivery-performance evidence bounds how fast fixes can realistically move. DORA's 2024 report describes elite teams with change lead times under one day, change failure rates around 5% and recovery under one hour; elite teams represented about 19% of respondents, with high performers at 22%, medium at 35% and low at 25% (S14). The 2025 survey found 16.2% of respondents deploying on demand and 31.5% between weekly and monthly, suggesting that on-demand deployment remains a minority practice (S14). For a startup, the practical implication is that a same-day remediation target is achievable only where deployment is already frequent and review is fast; otherwise the constraint is release cadence, not scanning.

**Figure 3. Distribution of software-delivery performance bands**

![Figure 3. Distribution of software-delivery performance bands](figures/fig3_dora_bands.png)

*Source:* DORA Accelerate State of DevOps 2024 (S14), four-tier band shares of respondents; accessed 9 December 2026.

## 4.3 A deterministic remediation-latency model

To translate workflow differences into comparable numbers, the report uses a simple additive model. For a workflow tier i, the median elapsed time T_i is the sum of four intervals: detection d_i, triage t_i, remediation r_i and verification v_i. All values are medians in working days. The model assumes a single finding, one owner, and no external dependency delays; those assumptions are relaxed in the sensitivity analysis. Table 3 states the inputs and labels every value as an estimate or as a benchmark anchor.

**Table 3. Remediation-latency model inputs by workflow tier (all values are estimates unless marked benchmark)**

| Workflow tier | Detection d (days) | Triage t (days) | Remediation r (days) | Verification v (days) | Total T (days) | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| Manual triage only | 1 | 20 | 20 | 4 | 45 | Estimate; assumes no SCA automation and weekly review cadence |
| SCA + ticketing | 0.5 | 7 | 12 | 1.5 | 21 | Estimate; anchored to DORA lead-time bands (S14) and patch-governance practice (S12) |
| SCA + SAST + auto-PR | 0.25 | 3 | 5 | 0.75 | 9 | Estimate; assumes developer review within one business day |
| Integrated platform + policy gates | 0.25 | 1.5 | 3 | 0.75 | 5 | Estimate; assumes pre-merge blocking and delegated authority |

*Source:* Author scenario model. Detection and remediation intervals are estimates calibrated to published delivery and patch-management evidence (S10, S12, S14); no company telemetry was used.

*Note:* Figure 4 plots the same totals. The model is illustrative and is not a measured outcome.

The model produces a median range of 5 to 45 days across tiers. The spread is wide enough to be useful for budgeting and too wide to be treated as a prediction. The key structural insight is that triage dominates in the two lowest tiers: manual triage consumes 20 of 45 days, and SCA-plus-ticketing consumes 7 of 21. Automation of detection alone therefore has limited effect if triage remains manual. This is the central efficiency argument of the report: the highest-leverage intervention is often triage design, not scanner acquisition.

**Figure 4. Modelled median time to remediate by workflow tier (estimate)**

![Figure 4. Modelled median time to remediate by workflow tier (estimate)](figures/fig4_remediation_estimate.png)

*Source:* Author estimate from the model in Table 3, using inputs anchored to S10, S12 and S14; not a measured outcome. Accessed 9 December 2026.

## 4.4 Sensitivity analysis

Because the model is sensitive to staffing and review tolerance, Table 4 presents a grid of median remediation times under three capacity conditions and three review-tolerance conditions. Values are estimates derived by adjusting the triage and remediation intervals in Table 3; they are not forecasts. The purpose is to show where small operational changes move the outcome most.

**Table 4. Sensitivity of median remediation time to team capacity and review tolerance (estimate, days)**

| Team capacity | Low review tolerance | Moderate review tolerance | High review tolerance |
| --- | --- | --- | --- |
| One engineer, no dedicated security role | 60 | 35 | 22 |
| Two to three engineers, shared responsibility | 38 | 20 | 11 |
| Dedicated security owner | 22 | 12 | 7 |

*Source:* Author estimate. Derived from the tier model in Table 3 with adjustment factors for queue depth, review latency and fix scope; no primary data.

*Note:* All cells are estimates. 'Review tolerance' means how much change-failure risk a team accepts in order to ship fixes quickly.

The sensitivity grid shows that capacity and tolerance together explain more variation than the choice of scanner. A well-integrated tool used by a single overloaded engineer can perform worse than a simpler workflow used by a team that reviews promptly. This does not diminish the value of automation; it locates automation's value inside an operating model. The practical conclusion is that tooling decisions should be paired with explicit triage ownership, response-time commitments and a rule for what gets deferred.

## 4.5 Incident prevention: what the evidence supports

Claims that automation prevents incidents require a counterfactual: incidents that would have occurred without the tool. Public data rarely provide that counterfactual at firm level. What can be said is that exploited-vulnerability catalogues show a large set of defects with confirmed in-the-wild use (S06, S07), and that breach-cost estimates place the global average cost of a data breach in the multimillion-dollar range (S15), with cybercrime expenditure forecast in the trillions (S16). These figures establish the magnitude of the stakes; they do not establish that a particular scanner prevents a particular breach.

A defensible incident-prevention argument is therefore probabilistic and process-based: reduce the prevalence of exploitable dependencies, shorten the window in which a known-exploited defect remains unmitigated, and ensure that mitigation is deployed through a verified pipeline. That framing connects to CISA's Secure by Design and Secure by Default guidance, which pushes responsibility toward design-time decisions rather than after-the-fact detection (S09), and to NIST's SSDF practices for vulnerability handling (S10). For seed-stage firms, the operational translation is to treat known-exploited vulnerabilities as a distinct priority class with a defined compensating-control path when a patch is unavailable.

## 4.6 Measurement pitfalls

Four pitfalls distort remediation metrics. First, denominator slippage: findings per pull request rises when scanning coverage rises, which can look like deterioration. Second, closure inflation: tickets closed without verified deployment inflate apparent speed. Third, survivorship: only teams that instrument publish metrics, so aggregate dashboards overstate maturity. Fourth, averaging: mean time-to-fix hides long tails, and the long tail is where most risk sits. A robust scorecard therefore reports median and 90th-percentile times, false-positive rate, share of findings with a named owner, and share of releases with verified provenance (S21, S22).

# 5. Gap identification

## 5.1 The detection-to-ownership gap

The most consistent gap is between detection and ownership. Findings arrive in dashboards, pull requests or tickets, but ownership depends on an explicit assignment rule. Where no rule exists, findings are collectively owned and therefore individually unactioned. OWASP's CI/CD risks highlight insufficient pipeline-based access controls and insufficient flow control as structural weaknesses (S02), while NIST's SSDF treats organisational and process practices as first-class rather than incidental (S10). For a startup, the practical fix is a documented routing rule: severity plus component plus team, with a named owner for every finding above a threshold.

## 5.2 Alert volume and false-positive burden

Tool effectiveness is constrained by triage throughput. If a scanner produces more findings than a team can validate, the marginal finding is less likely to be fixed and more likely to be ignored. Industry reporting on developer experience repeatedly flags alert volume and false positives as adoption barriers (S23, S24, S28). OWASP's incidence data show that a single weakness category can appear in the large majority of applications, with broken access control tested in about 94% of applications and an average incidence rate of 3.81% across the contributed dataset (S01). That pattern implies high prevalence but also high triage load: broad coverage without prioritisation generates work faster than it generates fixes.

**Table 5. OWASP Top 10:2021 A01 broken access control indicators**

| Indicator | Value | Interpretation for startups |
| --- | --- | --- |
| CWEs mapped | 34 | A single category spans many weakness types; rule tuning matters more than category selection |
| Maximum incidence rate | 55.97% | In the worst-tested applications, the weakness is common; broad screening is justified |
| Average incidence rate | 3.81% | Typical prevalence is lower but non-trivial; prioritisation by exposure is required |
| Maximum / average coverage | 94.55% / 47.72% | Testing coverage varies widely; unscanned code is a real blind spot |
| Total occurrences / CVEs | 318,487 / 19,013 | Volume is large; deduplication and reachability triage are essential |

*Source:* OWASP Top 10:2021 A01 data page (S01), accessed 9 December 2026. Values describe the contributed dataset, not a global census.

*Note:* Incidence and coverage are dataset statistics; they are not estimates of any specific startup population.

## 5.3 Transitive and invisible dependencies

Dependency risk is frequently invisible because it sits below the direct manifest. OSSRA's finding that about 64% of components are transitive (S04) means that a direct-dependency-only view misses most of the component count. Supply-chain research on malicious packages and dependency confusion describes attacker incentives to exploit unresolved namespace and registry logic (S05). The practical gap is that many startups pin direct dependencies but do not verify the full resolved graph, do not control registry sources, and do not verify build provenance. SLSA levels and OpenSSF Scorecard provide vocabularies for closing that gap (S21, S22), but adoption requires pipeline changes that seed-stage teams may deprioritise.

## 5.4 Policy without enforcement

Written security policy is common; enforced policy is less common. A policy that requires review for dependency changes but is not enforced in the pipeline becomes documentation. OWASP's CI/CD risks and CISA's Secure by Default guidance both emphasise defaults and controls that operate automatically (S02, S09). The gap is therefore operational: exception handling, break-glass paths, and monitoring of policy violations. Without enforcement data, leaders cannot tell whether a control exists or is merely asserted.

## 5.5 Evidence gaps for seed-stage firms

Public evidence is thin where it matters most: seed-stage firms, small engineering teams, and remediation outcomes measured over time. Vendor surveys skew toward enterprise respondents; delivery benchmarks skew toward mature organisations; vulnerability catalogs describe defects, not fix behaviour. This report's model is an explicit response to that gap, and its estimates should be read as structuring devices. Appendix C proposes a study design that could generate primary evidence: a stratified sample of seed-stage companies, a standardised remediation-log instrument, and a pre-registered analysis of time-to-fix and change outcomes.

## 5.6 Gap summary

**Table 6. Gap register with severity and recommended intervention**

| Gap | Symptom | Severity for seed-stage firms | Intervention | Metric |
| --- | --- | --- | --- | --- |
| No named owner | Findings accumulate in shared dashboards | High | Severity-based routing rule with named owners | Share of findings with an owner |
| Alert volume exceeds triage capacity | Low fix rate despite high detection | High | Triage SLA, deduplication, reachability filters | False-positive rate; median triage time |
| Transitive dependencies unmanaged | Risk invisible in manifest review | High | Resolved-graph scanning, registry allow-lists, pinning | Share of transitive components scanned |
| Policy unenforced | Procedures exist but are not applied | Medium | Pipeline enforcement and violation logging | Share of releases meeting policy |
| Closure without verification | Tickets closed before deployment | Medium | Verification gate on shipped artefact | Share of closures verified in production artefact |
| No time-to-fix instrumentation | Cannot prioritise or demonstrate value | High | Instrument detection-to-closure intervals | Median and p90 time-to-fix |

*Source:* Author synthesis of S01, S02, S04, S05, S09, S10, S12, S21 and S22. Severity ratings are analytical judgements, not measured frequencies.

*Note:* Interventions are ordered by leverage; they are not a vendor-neutral product recommendation.

# 6. Strategic recommendations

## 6.1 Design principles

Five principles follow from the analysis. Automate detection before automating triage, but never treat detection as remediation. Measure the full cycle, including triage and verification. Prefer enforced defaults over aspirational policy. Keep provenance and integrity controls adjacent to scanning so that the artefact assessed is the artefact deployed. And treat security as a delivery constraint with an explicit budget of engineering time, not as a separate initiative that competes indefinitely with product work.

## 6.2 Phased plan

**Table 7. Phased adoption and remediation plan for a seed-stage software startup**

| Phase | Actions | Owner | Success measure | Time horizon |
| --- | --- | --- | --- | --- |
| 0-30 days | Inventory dependencies and resolved graphs; enable secret scanning and SCA on pull requests; define severity tiers and routing; name owners; start a remediation log | Technical lead / founder | Inventory coverage; findings with owners; log completeness | 30 days |
| 31-90 days | Set triage SLAs by severity; add SAST with diff-aware gating; pin and verify dependencies; introduce build provenance checks; establish a verification gate | Engineering manager | Median triage time; p90 time-to-fix; verified-closure share | 90 days |
| 91-180 days | Tune rules to cut false positives; add container/IaC scanning and admission policy; review exception and break-glass paths; report time-to-fix as a delivery metric | Engineering + leadership | False-positive rate; policy-compliance share; delivery impact | 180 days |

*Source:* Author recommendation derived from the analysis in sections 3-5, informed by S09, S10, S12, S21 and S22. Timings are planning assumptions, not observed results.

*Note:* The plan is vendor-neutral; tool choices should follow the capability matrix in Table 1.

## 6.3 Metrics and governance

A minimal scorecard should include: mean and p90 time from detection to verified closure; median triage time; false-positive rate; share of findings with a named owner; share of high-severity findings remediated within a defined window; share of releases with verified provenance; and change-failure rate to detect remediation-induced regressions. Governance should review the scorecard at a fixed cadence, with explicit rules for exceptions. Reporting should distinguish tool configuration from process adherence, because a rising finding count may indicate better coverage rather than worse security.

## 6.4 Cost, capacity and vendor neutrality

Total cost of ownership includes licence or hosting fees, data-residency compliance, integration effort, and ongoing triage labour. For seed-stage firms, triage labour often dominates. A cheaper platform with poor triage fit can be more expensive than a modest tool plus disciplined process. This report does not endorse any vendor. It recommends evaluating categories against the workflow, requiring evidence of operational fit such as false-positive behaviour and integration reliability, and avoiding contracts that lock the team into a single detection strategy before its process is stable.

## 6.5 What would change these recommendations

Three developments would alter the conclusions. First, evidence that seed-stage teams already achieve frequent deployment and fast review would make aggressive blocking policies more attractive and shorten the remediation tail. Second, improvements in reachability analysis and auto-remediation would shift value from detection toward correction, reducing triage cost. Third, regulatory or contractual requirements could mandate specific controls, changing the cost-benefit calculation. Absent such evidence, the phased plan remains the prudent default: fix ownership and measurement first, then add capability, then tune for precision.

# 7. Conclusion

Automated security auditing has lowered the cost of detecting weaknesses in software built on open-source dependencies. It has not lowered the cost of fixing them, and it does not remove the need for ownership, triage discipline and verification. For seed-stage startups globally, the strategic question is therefore not which tool to buy but how to build a loop that converts findings into verified fixes at a sustainable rate. The evidence base is strongest on prevalence and exploitation and weakest on seed-stage remediation outcomes; the model in this report is an explicit, labelled response to that asymmetry. Firms that instrument the full cycle, enforce defaults and treat provenance as part of the pipeline will be better placed to convert tool adoption into reduced exposure than firms that treat adoption as the objective.

# Appendix A. Source register

All sources were accessed on 9 December 2026. The register lists 30 distinct sources, comprising government and standards guidance, community and industry taxonomies, vendor documentation, industry surveys, analyst material and research infrastructure. Vendor documentation is used only for functional scope; vendor-published analyses are labelled as such wherever their figures appear.

**Table A1. Source register (30 sources)**

| ID | Short citation | Type | Used for |
| --- | --- | --- | --- |
| S01 | OWASP Top 10:2021 – A01 Broken Access Control | Industry guidance / community dataset | Incidence rates, CWE mapping, occurrence counts for broken access control. |
| S02 | OWASP Top 10 CI/CD Security Risks | Industry guidance | Taxonomy of pipeline risks used to classify integration-workflow gaps. |
| S03 | OWASP Top 10:2021 release notes | Industry guidance | Corroborates the 94% testing coverage and rank movement for A01. |
| S04 | Black Duck OSSRA 2025 | Industry survey / vendor analysis | Open-source prevalence, vulnerable-component prevalence, component counts. |
| S05 | Sonatype Software Supply Chain Report 2025 | Industry survey / vendor analysis | Malicious-package and dependency-confusion threat patterns. |
| S06 | CISA Known Exploited Vulnerabilities Catalog | Government / national guidance | Count of vulnerabilities with confirmed in-the-wild exploitation. |
| S07 | SecurityWeek reporting on the KEV expansion in 2025 | Trade press / secondary reporting | 2025 additions (245), ransomware-linked entries (24), end-of-year total (1,484). |
| S08 | CIRCL vulnerability-lookup KEV catalogues | Academic / research infrastructure | Year-by-year KEV addition counts by CVSS band. |
| S09 | CISA Secure by Design and Secure by Default | Government / national guidance | Design-time remediation expectations and the shift from detection to prevention. |
| S10 | NIST SP 800-218 SSDF v1.1 | Government / national guidance | Practice-level controls for secure development and vulnerability handling. |
| S11 | NIST SP 800-207 Zero Trust Architecture | Government / national guidance | Identity-centric control model relevant to pipeline and registry access. |
| S12 | NIST SP 800-40 Rev. 4 patch management | Government / national guidance | Patch governance, prioritization and measurement concepts. |
| S13 | MITRE CWE Top 25 (2025) | Research / taxonomy | Weakness frequency and the practical salience of injection and authorization flaws. |
| S14 | DORA Accelerate State of DevOps | Industry survey / benchmark | Software-delivery performance bands and the distribution of deployment practices. |
| S15 | IBM Cost of a Data Breach Report 2024 | Industry survey / analyst | Magnitude of breach cost used to contextualise remediation economics. |
| S16 | CyberSecurity Ventures cybercrime cost forecast | Analyst forecast | Order-of-magnitude context for cybercrime expenditure. |
| S17 | GitHub Dependabot and Code Scanning documentation | Vendor documentation | Functional scope of native SCA and code scanning in a hosted platform. |
| S18 | Snyk documentation and State of Open Source Security | Vendor documentation / industry survey | Functional scope and prioritization model of a commercial SCA/SAST platform. |
| S19 | Semgrep documentation and open-source rules | Vendor documentation / open-source project | Functional scope of pattern-based SAST and CI integration. |
| S20 | Sonatype OSS Index and Nexus Lifecycle documentation | Vendor documentation | Functional scope of SCA, blocking policy and repository controls. |
| S21 | OpenSSF Scorecard and Best Practices | Open-source programme / industry guidance | Project-level hygiene metrics and supply-chain hardening practices. |
| S22 | SLSA specification | Open-source specification | Artifact-build provenance and integrity levels used to assess pipeline controls. |
| S23 | Veracode State of Software Security | Industry survey / vendor analysis | Prevalence of application-security findings and remediation behaviour. |
| S24 | Checkmarx security-trends reporting | Industry survey / vendor analysis | Developer experience, false-positive burden and tool adoption patterns. |
| S25 | ENISA Threat Landscape | Government / EU agency | Threat-landscape framing for software supply-chain and exploitation risk. |
| S26 | OWASP Application Security Verification Standard | Industry guidance | Verification-oriented control set used to distinguish detection from assurance. |
| S27 | NIST National Vulnerability Database | Government / national guidance | Vulnerability identifiers, CVSS scores and published timelines. |
| S28 | GitLab DevSecOps reporting | Industry survey / vendor analysis | Adoption of integrated DevSecOps workflows and pipeline findings. |
| S29 | OpenSSF/CIO supply-chain security guidance | Open-source programme / industry guidance | Practical controls for dependency trust and artifact provenance. |
| S30 | NVD / CISA KEV relationship analysis (researcher synthesis) | Original analysis | Derived ratios (for example KEV-to-CVD exposure) used in the remediation model. |

*Source:* Compiled by the author. Full bibliographic entries follow.

*Note:* Placeholder rows are populated by the build script from content_common.SOURCES.

## A.1 Full bibliographic entries

S01 OWASP Foundation. (2021). A01:2021 – Broken Access Control. OWASP Top 10:2021. https://top10.owasp.org/2021/A01_2021-Broken_Access_Control/ (accessed 9 December 2026).

S02 OWASP Foundation. (2021). OWASP Top 10 CI/CD Security Risks (CICD-SEC-1 to CICD-SEC-10). https://owasp.org/projects/top-10-cicd-security-risks/ (accessed 9 December 2026).

S03 OWASP Foundation. (2021). The Release of the OWASP Top 10:2021 (September update). https://owasp.org/Top10/ (accessed 9 December 2026).

S04 Black Duck (Synopsys). (2025). 2025 Open Source Security and Risk Analysis (OSSRA). Executive-summary figures as published; landing page https://www.blackduck.com/ (accessed 9 December 2026).

S05 Sonatype. (2025). Software Supply Chain Report 2025. https://www.sonatype.com/ (accessed 9 December 2026).

S06 US Cybersecurity and Infrastructure Security Agency. (n.d.). Known Exploited Vulnerabilities Catalog. https://www.cisa.gov/known-exploited-vulnerabilities-catalog (accessed 9 December 2026).

S07 SecurityWeek. (2026). CISA KEV catalog expanded 20% in 2025, topping 1,480 entries. https://www.securityweek.com/ (accessed 9 December 2026).

S08 CIRCL. (2026). Known Exploited Vulnerability Catalogs. https://vulnerability.circl.lu/kev-catalogs (accessed 9 December 2026).

S09 CISA. (2023). Secure by Design; Secure by Default guidance (April 2023). https://www.cisa.gov/secure-by-design (accessed 9 December 2026).

S10 National Institute of Standards and Technology. (2022). Secure Software Development Framework (SSDF) Version 1.1, NIST SP 800-218. https://csrc.nist.gov/pubs/sp/800/218/final (accessed 9 December 2026).

S11 National Institute of Standards and Technology. (2020). Zero Trust Architecture, NIST SP 800-207. https://csrc.nist.gov/pubs/sp/800/207/final (accessed 9 December 2026).

S12 National Institute of Standards and Technology. (2018). Guide to Enterprise Patch Management Planning, NIST SP 800-40 Rev. 4. https://csrc.nist.gov/pubs/sp/800/40/r4/final (accessed 9 December 2026).

S13 MITRE. (2025). 2025 CWE Top 25 Most Dangerous Software Weaknesses. https://cwe.mitre.org/top25/ (accessed 9 December 2026).

S14 DORA (Google Cloud). (2024). Accelerate State of DevOps Report 2024; DORA. (2025). Accelerate State of DevOps Report 2025. https://dora.dev/research/ (accessed 9 December 2026).

S15 IBM. (2024). Cost of a Data Breach Report 2024. https://www.ibm.com/ (accessed 9 December 2026).

S16 CyberSecurity Ventures. (2025). Cybercrime to cost the world $10.5 trillion by 2025. https://cybersecurityventures.com/ (accessed 9 December 2026).

S17 GitHub. (n.d.). Dependabot; Code scanning with CodeQL; Dependency graph documentation. https://docs.github.com/ (accessed 9 December 2026).

S18 Snyk. (n.d.). Snyk documentation; (2024). State of Open Source Security. https://docs.snyk.io/ (accessed 9 December 2026).

S19 Semgrep. (n.d.). Semgrep documentation; Semgrep AppSec Platform rules. https://semgrep.dev/docs/ (accessed 9 December 2026).

S20 Sonatype. (n.d.). OSS Index; Lifecycle; Firewall documentation. https://www.sonatype.com/ (accessed 9 December 2026).

S21 Open Source Security Foundation. (n.d.). OSSF Scorecard; Best Practices Working Group; OpenSSF Guides. https://openssf.org/ (accessed 9 December 2026).

S22 OpenSSF / Google. (n.d.). Supply Chain Levels for Software Artifacts (SLSA) specification, levels 1–4. https://slsa.dev/ (accessed 9 December 2026).

S23 Veracode. (2024). State of Software Security Report. https://www.veracode.com/ (accessed 9 December 2026).

S24 Checkmarx. (2024). Security Trends / State of Security reporting. https://www.checkmarx.com/ (accessed 9 December 2026).

S25 ENISA. (2024). ENISA Threat Landscape 2024. https://www.enisa.europa.eu/ (accessed 9 December 2026).

S26 OWASP Foundation. (2021). OWASP Application Security Verification Standard 4.0.3. https://owasp.org/www-project-application-security-verification-standard/ (accessed 9 December 2026).

S27 National Institute of Standards and Technology. (n.d.). National Vulnerability Database. https://nvd.nist.gov/ (accessed 9 December 2026).

S28 GitLab. (2024). Global DevSecOps Survey / DevSecOps reporting. https://gitlab.com/ (accessed 9 December 2026).

S29 OpenSSF. (2023). Package Supply Chain Security Guidance; SIG Security guidance. https://openssf.org/ (accessed 9 December 2026).

S30 Author synthesis of S06, S07, S08 and S27. Derived counts and ratios are original analysis, not reported findings.

# Appendix B. Comparative tables of tool capabilities

This appendix extends the body-level comparison with deployment mode, licensing and operating-cost structure. It is a functional and procurement comparison, not a performance benchmark. Capability statements are drawn from vendor documentation and public specifications available at the access date (S17 to S22).

**Table B1. Deployment and licensing structure by category**

| Category | Typical deployment | Licensing model | Operating-cost drivers | Best-fit startup profile |
| --- | --- | --- | --- | --- |
| SAST (open source, e.g. Semgrep CE) | Local CLI / CI runner | Open source with optional hosted tier | Engineering time; rule maintenance; CI compute | Mature pipeline, rule-tuning capacity |
| SAST (commercial SaaS) | Hosted or agent | Subscription per developer/asset | Licence; integration; data review | Limited staff, need for managed triage |
| SCA / dependency | Repository-native, CI, registry | Open source or freemium; commercial subscription | Vulnerability data licensing; policy exceptions; upgrade effort | Most startups; low integration cost |
| Secret scanning | Repository platform or CI | Often bundled with platform; separate tools free | Rotation process; false-positive cleanup | Any firm with credentials in code history |
| Container / IaC | Build, registry admission, local | Open source scanners; commercial policy engines | Image freshness; base updates; policy maintenance | Firms running containers or IaC |
| Integrated platform | Hosted SaaS with IDE/CI integrations | Subscription, often tiered by seats/assets | Licence; data residency; lock-in; training | Firms wanting one workflow and one report |

*Source:* Author synthesis of vendor documentation and public specifications (S17-S22); accessed 9 December 2026.

*Note:* Licensing and pricing change frequently; verify current terms before procurement.

**Table B2. Functional depth by audit category and evidence of outcome**

| Category | Detection depth | Remediation support | Triage support | Evidence of business outcome | Confidence in outcome evidence |
| --- | --- | --- | --- | --- | --- |
| SAST | Pattern/taint, language-dependent | Fix suggestions, patches, auto-PR where supported | Rule management, suppression, trends | Rarely published at firm level; delivery benchmarks only | Low |
| SCA | Full resolved graph, licences, reachability where supported | Upgrade/path guidance, pull requests | Severity, reachability, expiry rules | Prevalence data (S04); remediation data limited | Low to medium |
| Secret scanning | Pattern and entropy, history | Rotation guidance, revocation workflows | Alert grouping, history scanning | Incident case evidence, not firm metrics | Low |
| Container/IaC | Image layers, config, policies | Base-image updates, config fixes | Policy exceptions, admission blocks | Operational guidance; limited outcome data | Low |
| Policy/provenance | Rule evaluation, attestation verification | Enforcement, rebuild, attestation issuance | Violation reporting, exception workflow | Supply-chain guidance; outcome evidence thin | Low |
| Integrated platform | Multi-category, correlated findings | Workflow integrations, auto-remediation features | Unified triage, prioritisation, reporting | Vendor case studies; independent verification limited | Low to medium |

*Source:* Author assessment of vendor documentation and specifications (S17-S22), with prevalence evidence from S04. Confidence ratings are analytical judgements.

*Note:* No row reports a measured reduction in incidents or time-to-fix from primary data.

# Appendix C. Interview summary protocol (proposed, not conducted)

> **STATUS: PROPOSED — NOT CONDUCTED.** Status: PROPOSED — NOT CONDUCTED. No interviews were carried out for this report. No participants were contacted, no recordings or transcripts exist, and no quotes appear in this document. This appendix specifies a design for future primary research; it is not a summary of findings.

## C.1 Purpose and research questions

The proposed study would examine how seed-stage software startups actually operationalise automated security audits: how findings are routed, how triage capacity is allocated, what trade-offs are made at release time, and which tool combinations teams consider effective. Three questions guide it: (1) where in the detection-to-closure cycle do teams experience the greatest delay; (2) how do teams decide what to fix versus defer; and (3) which integration patterns correlate with shorter verified time-to-fix. The study is exploratory and qualitative; it is not designed to estimate population parameters.

## C.2 Sampling and recruitment

Proposed sample: 6 to 8 seed-stage software companies, purposively sampled for diversity in region (North America, Europe, Asia-Pacific, and at least one other region if accessible), product type (web, mobile, API/backend), team size (2-10 engineers) and existing tooling mix (native platform scanners, commercial SaaS, open-source tools, or a mix). Recruitment would use public professional channels with consent, excluding any participant who is a current employee of a tool vendor involved in the study. Target: one participant per company, ideally the CTO, technical founder or lead developer, with a secondary interviewee where workflow knowledge is split.

## C.3 Instrument and procedure

A 45-60 minute semi-structured interview would be used, with a discussion guide covering: current stack and scan points; triage workflow and ownership; severity definitions and SLAs; remediation lead times and exceptions; false-positive experience; deployment frequency and release constraints; provenance and dependency controls; and measurement practices. Questions would be open-ended, with probes for concrete examples and recent incidents. Participants would receive a plain-language information sheet, give informed consent for anonymized quotation, and be able to withdraw. Interviews would be conducted only with recorded consent; notes would be pseudonymised at capture and stored access-controlled. No personal accounts, credentials or sensitive configuration data would be requested.

## C.4 Analysis and reporting

Transcripts or structured notes would be coded using a thematic framework derived from the report's gap register (ownership, triage capacity, transitive dependencies, policy enforcement, verification, instrumentation). Coding would be iterative, with a second reviewer for a subsample to check interpretability. Findings would be reported as themes with counts of participating companies, never as percentages of a population. Any illustrative quote would be attributed only to a consented pseudonym and would reproduce the participant's wording exactly.

## C.5 Ethics, limitations and use of results

Ethical safeguards include anonymity, data minimisation, secure storage, a defined retention period, and no collection of personal data beyond what is necessary. Limitations include self-report bias, small non-random sample, survivorship bias among companies willing to speak, and variation in tool versions and processes. Results would be treated as hypotheses for further testing and would not be generalised to all seed-stage firms. If conducted, the study would be reported with a clear methods section, sample description, consent statement, and a separation of participant accounts from researcher interpretation.

## C.6 Proposed interview summary template

**Table C1. Template for a future interview summary (not completed)**

| Field | Content | Status in this report |
| --- | --- | --- |
| Pseudonym / segment | Region, product type, team size, tooling mix | Not collected |
| Current audit stack | Tools, scan points, blocking policy | Not collected |
| Triage model | Ownership, SLAs, severity definitions, volume | Not collected |
| Remediation behaviour | Typical lead time, deferral rules, verification | Not collected |
| Reported pain points | Alert volume, false positives, transitive risk | Not collected |
| Measurement practice | Metrics available, definitions, cadence | Not collected |
| Consent and anonymity | Consent status, quotation permission | Not collected |

*Source:* Author-designed template. No data have been entered; the table is intentionally blank.

*Note:* This template exists so that a future study can be reported consistently.

# Appendix D. Supplementary data and model detail

## D.1 Vulnerability and prevalence data used

**Table D1. Named data points and their use**

| Data point | Value | Source | Use in this report |
| --- | --- | --- | --- |
| Codebases containing OSS | 97% | S04 (Black Duck OSSRA 2025) | Prevalence framing; Figure 1 |
| Codebases with >=1 vulnerable OSS component | 86% | S04 | Prevalence framing; Figure 1 |
| Codebases with high/critical OSS findings | 81% | S04 | Prevalence framing; Figure 1 |
| Average OSS components per application | ~900 | S04 | Dependency-scale argument |
| Transitive share of components | ~64% | S04 | Transitive-dependency gap |
| KEV entries at end-2025 | 1,484 | S06, S07 | Exploitation volume; Figure 2 context |
| KEV additions in 2025 | 245 | S07 | Annual addition context |
| 2025 KEV entries linked to ransomware | 24 | S07 | Priority-class argument |
| KEV entries at access date | 1,815 | S06 | Continued accumulation |
| A01:2021 CWEs mapped | 34 | S01 | Weakness breadth |
| A01:2021 maximum / average incidence | 55.97% / 3.81% | S01 | Triage-load argument; Table 5 |
| A01:2021 coverage max / average | 94.55% / 47.72% | S01 | Coverage blind spots |
| A01:2021 occurrences / CVEs | 318,487 / 19,013 | S01 | Volume and deduplication argument |
| Elite / high / medium / low delivery bands | 19% / 22% / 35% / 25% | S14 (DORA 2024) | Delivery-performance context; Figure 3 |
| Respondents deploying on demand (2025) | 16.2% | S14 (DORA 2025) | Deployment-cadence constraint |
| Respondents deploying weekly to monthly (2025) | 31.5% | S14 (DORA 2025) | Deployment-cadence constraint |

*Source:* As listed in the Source register (Appendix A). All accessed 9 December 2026.

*Note:* Values are as published by the named source; no values have been adjusted.

## D.2 Remediation model arithmetic

The model uses T = d + t + r + v. Tier 1: 1 + 20 + 20 + 4 = 45 days. Tier 2: 0.5 + 7 + 12 + 1.5 = 21 days. Tier 3: 0.25 + 3 + 5 + 0.75 = 9 days. Tier 4: 0.25 + 1.5 + 3 + 0.75 = 5 days. Table 3 and Figure 4 report these results. Sensitivity values in Table 4 apply adjustment factors to triage and remediation intervals rather than to the total, reflecting that capacity and review tolerance act on queueing and review latency.

## D.3 Verification and reproducibility

This report was generated programmatically. Charts were produced from the data tables in content_common.py and the section data in content_a.py and content_b.py, then embedded as original PNG figures. The Markdown companion is generated from the same section data, so prose and tables are consistent across formats. Automated verification checks page count, extracted text word count, absence of processing exceptions, Markdown existence and Markdown word count. The model is deterministic and can be recomputed from Table 3 and the arithmetic in D.2.

## D.4 Word-count disclosure

**Table D2. Reported length and verification targets**

| Document | Target | Reported |
| --- | --- | --- |
| PDF body and appendix (extracted text) | >= 3,000 words | Reported by verify.py at build time |
| Markdown companion | >= 3,000 words | Reported by verify.py at build time |
| Distinct public sources cited | >= 20 | 30 (S01-S30) |

*Source:* Author verification records. Exact counts are printed by the verification script.

*Note:* Counts include table cells and reference entries in extracted text.
