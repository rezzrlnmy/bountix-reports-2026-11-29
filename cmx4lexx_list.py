import sys, re
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports')
import cmx4lexx_common as C
rec = []
def P(t, s='body'): rec.append(t)
def B(t): rec.append(t)
def H1(t): rec.append(t)
def H2(t): rec.append(t)
def H3(t): rec.append(t)
C.P, C.B, C.H1, C.H2, C.H3 = P, B, H1, H2, H3
import cmx4lexx_part1 as p1, cmx4lexx_part2 as p2, cmx4lexx_part3 as p3
import cmx4lexx_part4 as p4, cmx4lexx_part5 as p5, cmx4lexx_part6 as p6
mods = (p1, p2, p3, p4, p5, p6)
for m in mods:
    m.P, m.B, m.H1, m.H2, m.H3 = P, B, H1, H2, H3
p1.front_matter(); p1.exec_summary(); p1.methodology()
p2.market_context(); p2.anatomy(); p3.accreditation()
p4.pricing(); p4.trust(); p5.evidence(); p5.framework(); p5.recommendations()
p6.limitations()
for i, t in enumerate(rec):
    if len(t.split()) > 40:
        print(i, len(t.split()), t[:90].replace('\n', ' '))