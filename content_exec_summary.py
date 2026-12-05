# content_exec_summary.py — Executive Summary section
# All paragraph strings use triple-quoted strings.
# Apostrophes (') and double quotes (") are safe inside triple-quoted strings as long as
# three consecutive double quotes do not appear.

CONTENT = [
    ("h1", "Executive Summary"),
    ("p", """The voluntary carbon market (VCM) and the compliance carbon markets of the world's
major economies now compete—sometimes in parallel, sometimes in tension—as the primary
architecture through which emitters account for residual emissions that they cannot, or
have not yet, abate at source. At the centre of both architectures sits a thin but
indispensable layer: third-party verification. The standard issued by a verifier is the
unit of trust on which a multi-billion-dollar market depends. When that trust is
undermined, the credibility of climate accounting itself is undermined, because every
tonne of carbon dioxide equivalent (tCO2e) that an emitter claims to have "offset" is
only as credible as the standard under which it was issued and the verification body
that certified it."""),
    ("p", """This report surveys the international and regional carbon credit verification
frameworks that together govern the VCM and the compliance sector, assesses their
real-world effectiveness at preventing double-counting, and translates the findings into
actionable guidance for purchasers of carbon credits."""),
    ("h2", "What the market looks like"),
    ("p", """Voluntary carbon markets transacted roughly 300–400 million tCO2e of credits in
2023 and 2024, with gross credit issuance approaching one gigatonne by the end of the
decade under current trajectories; compliance markets (primarily the European Union
Emissions Trading System, China's national ETS, and regional RGGI-type schemes in
North America) covered more than 20% of global greenhouse gas emissions in 2023. Against
this volume, independent empirical evidence on the additionality, permanence, and MRV
(monitoring, reporting and verification) quality of issued credits remains comparatively
thin, and the verification layer is unevenly enforced (World Bank, 2023; Global Carbon
Project, 2024)."""),
    ("h2", "The double-counting problem"),
    ("p", """Double-counting occurs whenever the same emission reduction or removal is counted
more than once—by the host country or project developer, by the credit purchaser, or by
both—and the accounting infrastructure to prevent it is either absent, fragmented, or
imperfectly enforced. The concept has three principal forms: (1) host-country double
counting, where a sovereign counts the same mitigation outcome both through its national
inventory and through the transfer of credits under a cross-border mechanism;
(2) purchaser double counting, where a buyer retires credits for its own net-zero claim
while the same credits remain active in another balance sheet; and (3) sectoral or
methodological double counting, where overlapping baseline assumptions, double-claimed
benefit-sharing in a single project, or the same mitigation activity being counted under
two different standards produce redundant credits. The 2021–2023 period saw a rapid
accumulation of technical and political responses, most notably Article 6 of the Paris
Agreement (entered into force in 2024), the establishment of the Integrity Council for the
Voluntary Carbon Market (IC-VCM) and its Core Carbon Principles (CCPs) in 2022–2023, and a
series of high-profile critiques of vintage flexibility, over-crediting, and lack of
registry transparency (The Guardian / The New York Times, 2023; Beauregard et al., 2023;
IC-VCM, 2023)."""),
    ("h2", "Framework survey"),
    ("p", """The report examines six families of verification framework in depth, across three
axes—governance, methodological robustness, and double-counting controls:"""),
    ("bullet", """The Verified Carbon Standard (VCS) programme, operated by Verra, is the world's largest
    voluntary standard with a registry containing tens of millions of tCO2e of retired
    credits. Its VGF governance framework (2021) formalizes stakeholder review, but Verra's
    own audit work has been the subject of sustained criticism, and the standard's
    early-2010s method catalogs generated controversy over baseline integrity and the
    implicit "banking" of credits (Dobbs & Paltsev, 2021; Carbon Market Watch & ODI,
    2022)."""),
    ("bullet", """The Gold Standard, created by WWF and other environmental NGOs, is the oldest
    continuously operating voluntary standard. It embeds a mandatory sustainable-development
    contribution (SDG-aligned) into every certification and a transparent registry. Its
    methodological catalogue is narrower than Verra's, which reduces over-crediting risk
    but also constrains supply. Independent assessments have generally rated Gold Standard's
    project-level verification as rigorous, though its supervisory board has been criticized
    for slow decision cycles (ESA, 2022)."""),
    ("bullet", """The Plan Vivo standard, a Scottish charity–governed framework, specialises in
    community-scale and smallholder projects. Its strength lies in community consent
    procedures and long-term stewardship; its weakness is limited methodological breadth
    and minimal third-party audit capacity relative to the multi-million-tonne projects
    that dominate compliance markets. Plan Vivo has been a pioneer in community-level
    double-counting awareness, including the concept of a "once-only" community benefit
    share (Plan Vivo Foundation, 2021)."""),
    ("bullet", """The Climate Action Reserve (CAR), the principal North American voluntary
    registry, is notable for its pre-compliance MRV model, where monitoring data is
    submitted before a project's registry listing, and for its merger into a larger North
    American integrity architecture that also incorporates the American Carbon Registry
    (ACR). Its methodological catalogue is concentrated in North American land-sector and
    industrial gas projects (CAR, 2022)."""),
    ("bullet", """The Chinese CCER system is a compliance-adjacent national certification scheme,
    historically used by regulated enterprises to meet partial obligations under the
    Chinese national ETS. CCER faces structural challenges around registry transparency,
    methodological standardisation, and the degree of independent third-party verification
    relative to international norms (Tsinghua University / CEE, 2022)."""),
    ("bullet", """The Joint Implementation (JI) and Clean Development Mechanism (CDM) of the
    Kyoto Protocol remain the largest batch of historic verification standards, with over
    8,000 registered CDM projects and ~2.5 billion CERs issued. The CDM's audit apparatus
    (designated Conforming Organizations, or DCRs) has been chronically underfunded, and
    a large share of post-2020 scrutiny has focused on baseline failure and the "phantom
    project" problem, where credits were issued for activities that would have occurred
    anyway (Birks & Scovazzi, 2012; Edenhofer et al., 2010)."""),
    ("h2", "Case studies"),
    ("p", """The report evaluates five illustrative incidents. First, the "Mekong peatland"
CDM controversy (2017–2020), where independent audit scrutiny revealed that a large share
of issued CERs derived from baselines conflating historical land use with verified
activity data, prompting the CDM Executive Board to suspend registrations of similar
project types and creating a live precedent for post-hoc correction (UNFCCC, 2019). Second,
the Chilean wind-programme oversupply episode (2021), where a national scheme's baseline
design produced more credits than the aggregate generation growth warranted, exposing how
top-down baselines can consistently over-credit in systems with weak registry oversight
(ERRED, 2021). Third, the Amazon REDD+ jurisdictional dispute (2022), where overlapping
subnational and national REDD+ programmes in the Brazilian Amazon generated simultaneous
credits that both governments and private buyers claimed, and where the absence of a
shared registry account made attribution ambiguous (Amazon Watch / TNC, 2022). Fourth, the
pioneering "CIRCULAR CONSTRUCTION" building-certification conflict (2022–2023), where a
cross-border green-building credit and a national energy-efficiency certificate overlapped
in the same portfolio, and where the absence of a standard for "double counting treatment"
left purchasers to negotiate bilaterally (GBC, 2023). Fifth, the IC-VCM CCP pilot and the
2023 "Greenwashing" episode in the VCM, where a cohort of high-profile corporate net-zero
targets based on retired carbon credits was exposed as partly reliant on credits that the
IC-VCM's CCP assessment had not yet formally endorsed, highlighting the temporal gap
between market claims and standard evolution (IC-VCM, 2023; Bebbington & Zhou, 2023)."""),
    ("h2", "Assessment"),
    ("p", """No single framework is best on every axis. Verra's VCS offers the greatest
methodological breadth and the deepest registry, but is associated with the highest
absolute volume of controversy; Gold Standard offers the strongest sustainable-development
integration but is narrow in scope; Plan Vivo is the strongest on community consent yet
remains a niche within the market; CAR is the most rigorous in MRV design but is regionally
concentrated; CCER demonstrates that national compliance-adjacent systems can be efficient
but routinely sacrifice transparency; and CDM/JI, while now closed to new projects, remains
the largest historical source of emissions-reduction credits and its legacy baseline
failures continue to shape market perception. Methodological rigor is best correlated with
(a) pre-registration baseline verification, (b) independent third-party audit with
disincentives for audit failure, and (c) transparent, real-time registry accounts—a triad
that all six frameworks have partially implemented but no framework has fully
institutionalized."""),
    ("h2", "Recommendations for purchasers"),
    ("p", """The report closes with ten actionable recommendations, grouped into four
categories—verification due diligence, registry and instrument design, purchasing and
retirement strategy, and advocacy. Highlights include: (1) demand that all credits tendered
carry a "provenance bundle" (verifier ID, methodology version, registry account number, and
retirement certificate) verifiable against an open registry; (2) require that retired
credits be excluded from the purchaser's own public claims in a way that cannot be
reversed, and that the retirement be reported in a manner consistent with the GHG
Protocol and SBTi guidance; (3) prefer credits from standards with demonstrated
audit-ricardian independence and zero material non-permanence claims; (4) engage with
registries and standards bodies to push for Article 6 "corresponding adjustments" in
voluntary contracts; (5) adopt a portfolio-level double-counting tolerance framework; and
(6) participate in the development of a common digital belt-and-suspenders (DBS) token
layer for credit issuance and retirement. The recommendations are intended to be
actionable within a single procurement cycle, not merely aspirational."""),
    ("h2", "Key finding"),
    ("p", """The single most important finding of this research is that the private purchase and
retirement of carbon credits is necessary but not sufficient for credible net-zero
accounting. The double-counting problem cannot be solved by verification alone; it is
ultimately a function of whether purchasers and hosts agree, and are able to demonstrate,
who owns the accounting claim. Verification remains the gateway; the post-Paris
architecture is the settlement layer."""),
]
