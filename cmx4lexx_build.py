import sys
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports')
import cmx4lexx_common as C
import cmx4lexx_part1 as p1
import cmx4lexx_part2 as p2
import cmx4lexx_part3 as p3
import cmx4lexx_part4 as p4
import cmx4lexx_part5 as p5
import cmx4lexx_part6 as p6

OUT = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lexx50235kc2pf0jhain9.pdf'
story = []
story += p1.front_matter()
story += p1.exec_summary()
story += p1.methodology()
story += p2.market_context()
story += p2.anatomy()
story += p3.accreditation()
story += p4.pricing()
story += p4.trust()
story += p5.evidence()
story += p5.framework()
story += p5.recommendations()
story += p6.limitations()
story += p6.sources()

doc = C.build_doc(OUT)
doc.build(story)
print('built', OUT)