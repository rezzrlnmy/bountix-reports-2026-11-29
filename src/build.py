import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from report_build import build  # noqa: E402
import content1, content2, content3  # noqa: E402

TITLE = "Satellite Internet Expansion and Its Impact on Remote Community Economic Development"
SUBTITLE = "A global assessment of low-Earth-orbit broadband across five regions, with deployment mapping through 2027, community-level evidence, affordability in purchasing-power terms and policy recommendations"

META = [
    ("Prepared for", "Bountix research report brief cmx4jbh88022skc2pcr7l1ss0"),
    ("Date", "3 December 2026"),
    ("Evidence base", "32 public named sources, including primary operator and regulator disclosures, peer-reviewed research, development-agency surveys and reputable press"),
    ("Method", "Document review with attributed figures; author-derived arithmetic labelled as an analyst estimate"),
    ("Report type", "Self-contained research report with comparative tables and a full reference list"),
]

blocks = [
    ("title", TITLE),
    ("subtitle", SUBTITLE),
    ("spacer", 18),
]
for k, v in META:
    blocks.append(("p", "<b>%s:</b> %s" % (k, v)))
blocks.append(("spacer", 12))
blocks.append(("note", "This report is an analytical synthesis of public sources. It is not a primary data collection, a legal opinion or an investment recommendation. Figures are attributed to the source that states them; estimates are labelled. Conclusions are contained in Section 10 and are separated from the reference list."))
blocks.append(("pb", None))
blocks.extend(content1.BLOCKS)
blocks.extend(content2.BLOCKS)
blocks.extend(content3.BLOCKS)

build(blocks)
print("built")
