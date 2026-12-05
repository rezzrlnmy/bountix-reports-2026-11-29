"""Chapter 4: segmentation across four verticals and three scale tiers."""
from build_cmx886evv047rkc2pdywkyj0j import E


def ch4(e):
    e.h1("4. Segmentation: four verticals, three scale tiers")
    e.h2("4.1 Why the 12-cell matrix is the working instrument")
    e.p("A pathway rating tells a producer what a mechanism is like in general. It does not tell a "
        "producer what is available to them. The missing variable is the combination of what the "
        "producer knows how to make and what scale they can currently serve. This report therefore "
        "crosses four verticals with three scale tiers, producing 12 cells. Each cell is a "
        "description of a plausible operating position: the pathways that dominate, the revenue "
        "characteristics, the capacity required and the main constraint. The cells are archetypes, "
        "not predictions. A real producer will combine features from several cells, and that is the "
        "point: the matrix is a diagnostic, not a box to fit into.")
    e.p("The segmentation is deliberately narrow. Four verticals were chosen because they differ in "
        "the nature of the asset and the intent of the audience. Three tiers were chosen because they "
        "differ in capacity and risk tolerance. Cross-tabulating them exposes the combinations that "
        "are commonly assumed to be equivalent but are not: a micro-education creator and a "
        "macro-entertainment creator may both sell 'content', but one sells time and credibility and "
        "the other sells spectacle and reach. A matrix that treated them as the same would be useless.")

    e.h2("4.2 The three scale tiers")
    e.p("The tiers are defined by operating capacity, not by income alone. Income is an outcome that "
        "can be inflated by a single windfall or suppressed by a bad quarter; capacity is more "
        "stable and more predictive of what a producer can do next. Micro means the producer is the "
        "primary production, sales and support function, with a small or concentrated audience and "
        "no dedicated fulfilment or legal capability. Mid means a repeatable offer, some contractor "
        "or part-time capacity, evidence of demand and the ability to absorb fixed costs. Macro "
        "means an organisational or producer-led entity with multiple revenue lines, owned or "
        "licensed assets, production capacity and administrative systems across jurisdictions.")
    e.p("These are working definitions. The report uses them to describe envelopes, not to impose "
        "categories. A producer can move between tiers in a year, and many do. The important "
        "implication is that the fixed-cost structure changes with the tier: what is a marginal "
        "cost at one scale becomes a fixed cost at the next. That is why a pathway that is "
        "accessible at micro scale can be unattractive at mid scale and vice versa.")

    e.table(
        "Table 4. The three scale tiers: operating envelope and risk profile",
        "Source: author's working definitions, applied to the evidence in this report. The boundaries are "
        "conventional and are stated so that readers can re-cut the segments; they are not survey categories.",
        [
            ["Dimension", "Micro", "Mid", "Macro"],
            ["Typical role", "Producer is the primary creator, seller and support function", "Producer plus a small team or regular contractors", "Organised entity with multiple lines and dedicated functions"],
            ["Offer", "One or two offers, tightly scoped to the audience", "Repeatable offer with variants and a clear upgrade path", "Portfolio of offers, products and rights, with cross-sell"],
            ["Audience", "Small and close; high trust; limited discovery", "Larger and more segmented; some paid and some free", "Broad and international; multiple acquisition channels"],
            ["Revenue mix", "Services and membership dominate; platform income is supplementary", "Mixed: services, membership, pre-sold goods and occasional brand work", "Multiple lines, including rights, live and contracted work; platform income is one input"],
            ["Fixed cost", "Low; mostly time and a small set of tools", "Moderate; equipment, contractors, billing, content pipeline", "High; production, legal, finance, distribution and staff"],
            ["Key risk", "Concentration in one fan or one sponsor; no buffer", "Under-absorption of fixed costs if a line underperforms", "Coordination costs and the risk of diversification without focus"],
            ["Cash cycle", "Fast, small, frequent", "Mixed; recurring plus project payments", "Longer; contracts, milestones, inventory and receivables"],
        ],
        [2.9, 4.6, 4.6, 4.9], font=7.2)

    e.h2("4.3 The four verticals")
    e.h3("4.3.1 Education")
    e.p("Education creators teach a skill, a body of knowledge or a professional practice. The asset is "
        "usually curriculum, instruction and assessment; the audience is a learner with an intended "
        "outcome. The strongest pathways are courses, cohort programmes, coaching and professional "
        "services, with licensing of curriculum or content as a secondary line. The demand side is "
        "supported by the World Economic Forum's emphasis on reskilling and on skills that are hard "
        "to automate, although that report addresses labour markets rather than creator markets. The "
        "economics are favourable where the producer can productise: a course built once can be sold "
        "many times, while a cohort model captures more revenue per learner but requires delivery "
        "capacity. Churn is a real issue: education subscriptions showed the highest median annual "
        "churn in Recurly's July 2026 data at 4.99%, so learning products must show sustained value "
        "rather than a one-off interest spike.")
    e.p("At micro scale, education is often a service: tutoring, feedback, a short workshop. That is "
        "accessible and high-margin per hour, but the revenue ceiling is the producer's calendar. At "
        "mid scale, the producer can build a course, run cohorts and add a membership for ongoing "
        "support. At macro scale, the entity can sell to institutions, license curricula and build "
        "an assessment or credential. The constraint that changes is not demand but liability and "
        "credentialing: advice in regulated fields requires qualification, insurance and sometimes "
        "accreditation, which raises fixed cost and limits who can enter.")

    e.h3("4.3.2 Entertainment")
    e.p("Entertainment creators produce performative, episodic or streamable content: comedy, music, "
        "gaming-adjacent content, video, live performance and, in a distinct category, adult "
        "entertainment. The asset is attention and experience; the audience is broad or fandom-based. "
        "The dominant pathways are platform advertising and brand deals, supplemented by membership, "
        "merchandise and live events. The scale evidence is extreme at the top: the top 100 tours "
        "grossed $9.5 billion in 2024, and Live Nation reported $23.16 billion of consolidated "
        "revenue and 151 million fans in the same year. Those figures describe the commercial "
        "peak of the entertainment value chain, not the median creator, and they are dominated by "
        "established acts and corporate promoters.")
    e.p("For a micro-entertainment creator, the realistic sequence is platform distribution plus one "
        "direct line: membership for the core fans or a small merch range for the most motivated. "
        "Brand work is episodic and should not be the base. At mid scale, pre-sold goods and a "
        "ticketed event can both test demand and generate cash; the producer should treat the event "
        "as a product with its own cost and risk, not as a content pipeline. At macro scale, the "
        "entity can own the rights, produce live shows and license formats. The binding constraint "
        "is usually production and rights, not audience size: a large audience does not help if the "
        "producer cannot deliver a second season or a second show at the same quality.")

    e.h3("4.3.3 Niche hobby")
    e.p("Niche hobby creators serve a specific interest: tabletop games, craft, music, photography, "
        "technical hobbies, collecting and similar. The audience is smaller but often more engaged "
        "and more willing to pay for specialist knowledge or community. The characteristic pathways "
        "are membership, merchandise tied to the hobby, crowdfunding for projects, workshops and "
        "licensing (for example, images, sheet music or patterns). The hobby vertical is where "
        "pre-selling is most natural because the product can be a project or a drop rather than a "
        "standard catalogue. Kickstarter's 2023 figures, with 19,392 funded projects and a 54.9% "
        "success rate, illustrate the demand and the base rate: pre-selling can validate a project, "
        "but failure is common.")
    e.p("At micro scale, a hobby creator often earns from a membership or a small pattern/asset shop, "
        "with platform income as a discovery channel. At mid scale, a project-based model can work: "
        "a kit, a book, a course or a limited collection, funded or pre-sold before production. At "
        "macro scale, the entity can build a permanent product line, a community and a licensing "
        "offence. The risk is over-extension: hobby markets can support a passionate core but not a "
        "large casual audience, so growth often comes from adjacent products rather than more of the "
        "same one. The margin is often better than merchandise generally because the audience is "
        "motivated and the product can be niche and higher-value, but the logistics cost can be "
        "higher because the products are often small, fragile or bespoke.")

    e.h3("4.3.4 Professional knowledge")
    e.p("Professional-knowledge creators sell expertise to a professional market: consulting, "
        "instruction, research synthesis, editorial work, certification and advisory retainers. The "
        "audience is intent-rich and often organisationally funded. The dominant pathways are "
        "services and retainers, followed by courses, subscriptions and licensing. The economics "
        "are the best of the four on the rubric because the marginal cost of a second client is "
        "low once the expertise exists, and because buyers are accustomed to paying for outcomes. "
        "The constraint is the producer's time and the credibility of the credential. A producer "
        "with a demonstrable track record can command premium rates; one without must build proof "
        "through projects, publications or client work.")
    e.p("At micro scale, the model is a service business: a few clients, a rate card, a clear scope. "
        "At mid scale, the producer can productise the most repeatable part of the service into a "
        "course or a diagnostic tool, and use the service to feed it. At macro scale, the entity can "
        "employ or contract specialists, sell to organisations and license methods. The risks are "
        "different from entertainment: liability, confidentiality, conflicts of interest and the "
        "concentration that comes from a few large clients. A professional-knowledge producer with "
        "three enterprise clients is highly paid and highly exposed; the same producer with a "
        "portfolio of smaller clients and a subscription product is less concentrated. The "
        "recommendation is therefore to use services for cash and credibility while building at "
        "least one productised or recurring line.")

    e.h2("4.4 The 12-cell matrix")
    e.p("Table 5 is the core segmentation artefact. Each cell names the dominant pathways, the "
        "character of revenue, the capacity required and the binding constraint. The cells are "
        "designed to be read across a row (vertical, changing scale) and down a column (scale, "
        "changing vertical). The row comparisons show how the asset changes the offer; the column "
        "comparisons show how capacity changes the risk. Where a cell says 'services and membership', "
        "it means those are the likely primary lines, not the only permitted ones.")
    e.table(
        "Table 5. The 12-cell segmentation matrix: four verticals by three scale tiers",
        "Source: author's synthesis of the pathway mechanics in Table 2 and the evidence in Sections 2-3. "
        "Revenue characteristics are qualitative; no cell is a forecast or a guarantee. Boundaries "
        "follow the working definitions in Table 4.",
        [
            ["Vertical", "Micro", "Mid", "Macro"],
            ["Education",
             "Tutoring, feedback and short workshops; high hourly margin; calendar-limited; liability in regulated fields",
             "Cohort courses, community and assessment; productised core; delivery team; churn and completion risk",
             "Institutional licences, credentials and international delivery; compliance and accreditation dominate"],
            ["Entertainment",
             "Platform distribution plus one direct line (membership or small merch); episodic brand work as supplement",
             "Pre-sold merch, ticketed event and membership; fan community; production and rights load rises",
             "Owned rights, touring or recorded output, live production and format licensing; capital and coordination dominate"],
            ["Niche hobby",
             "Membership or a small pattern/asset shop; platform discovery; pre-order for a project",
             "Project-based kit, book or course funded or pre-sold; community and workshops; logistics complexity",
             "Permanent product line, community and licensing; inventory, fulfilment and brand risk"],
            ["Professional knowledge",
             "Services and retainers; high rate, low scalability; concentration risk from few clients",
             "Productised service, course or diagnostic; advisory plus recurring support; proof and positioning",
             "Team or specialist network, organisational sales and method licensing; liability and governance"],
        ],
        [2.7, 4.8, 4.8, 4.7], font=7.1)

    e.p("The matrix supports four observations. First, the vertical with the highest gross value "
        "potential (entertainment) is not the vertical with the best risk-adjusted fit for a small "
        "producer, because production and rights costs are high and the top of the market is "
        "occupied. Second, professional knowledge is the most accessible high-margin pathway for a "
        "producer who already has the expertise, but the least scalable without productisation or "
        "delegation. Third, niche hobby sits between the two: lower ceiling than mass entertainment, "
        "but more engaged audiences and more room for owned products. Fourth, education is the "
        "vertical where productisation has the clearest payoff, because the asset can be built once "
        "and delivered repeatedly, subject to the liability and credentialing constraints described above.")
    e.p("The matrix also shows where diversification is most valuable. For micro producers in every "
        "vertical, the highest-value addition is usually an owned, recurring relationship with the "
        "existing audience, because it converts a one-off platform or project income into a base. "
        "For mid producers, the highest-value addition is usually a pre-sold or productised offer "
        "that uses existing demand without proportional labour. For macro producers, the highest-value "
        "addition is usually rights or multi-territory contracting, because the marginal cost of "
        "licensing an owned asset is low and the distribution infrastructure already exists. These "
        "are sequencing rules, not formulas; a producer with a strong brand may justify a different "
        "order, and a producer with no cash buffer may need to stay in services longer.")

    e.h2("4.5 What changes at each tier")
    e.p("Three things change with scale. The first is the cost of trust. At micro scale, trust is "
        "personal and can be carried by one relationship. At mid scale, trust must be institutional: "
        "refund policy, content quality, community rules and timely delivery. At macro scale, trust "
        "is a system: contracts, audit, insurance and dispute handling. The second is the cost of "
        "demand. At micro scale, the producer can sell to the audience they already have. At mid "
        "scale, they must acquire selectively and measure. At macro scale, they must build "
        "repeatable acquisition and retention, which is a marketing and data capability, not a "
        "creative one. The third is the cost of risk. At micro scale, a failed launch is a setback. "
        "At mid scale, it can threaten fixed costs. At macro scale, it can be a balance-sheet event. "
        "The same revenue line can therefore be prudent at one tier and reckless at another.")
    e.p("A practical sequence follows from that. Stage one: sell the expertise directly and build an "
        "owned contact list. Stage two: productise the most repeatable part of the work and test a "
        "pre-sold or recurring offer. Stage three: invest in the asset that produces the next stage, "
        "whether that is rights, a product line, a live operation or a team. The sequence is not "
        "mandatory and some producers will move faster, but it reflects the order in which fixed "
        "costs and risk can be absorbed. It also implies that diversification before productisation "
        "often adds complexity without adding resilience: five weak revenue lines are not a "
        "portfolio, they are five ways to be short of cash.")

    e.h2("4.6 Implications for producers, mentors and researchers")
    e.p("Producers should use the matrix to answer three questions: which vertical am I actually in, "
        "what scale can I currently serve without proportional hours, and which pathway sits in the "
        "cell that has both demand and a credible delivery cost? The answer is often narrower than "
        "the producer's ambitions. Mentors should teach the sequence and the fixed-cost logic, not "
        "a list of platforms. Researchers should treat the cells as strata for sampling and should "
        "report scale and vertical separately, because a national average across micro and macro "
        "producers will be uninformative. The next section turns to the comparative method itself, "
        "including the rubric anchors, the weighting and the sensitivity tests that support Table 3.")