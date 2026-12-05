import sys, re
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports')
import cmx4lexx_common as C
rec = []
def P(t, s='body'):
    rec.append(t)
def B(t):
    rec.append(t)
def H1(t):
    rec.append(t)
def H2(t):
    rec.append(t)
def H3(t):
    rec.append(t)
C.P, C.B, C.H1, C.H2, C.H3 = P, B, H1, H2, H3
import cmx4lexx_part1, cmx4lexx_part2, cmx4lexx_part3
for m in (cmx4lexx_part1, cmx4lexx_part2, cmx4lexx_part3):
    m.P, m.B, m.H1, m.H2, m.H3 = P, B, H1, H2, H3
cmx4lexx_part1.front_matter()
cmx4lexx_part1.exec_summary()
cmx4lexx_part1.methodology()
cmx4lexx_part2.market_context()
cmx4lexx_part2.anatomy()
cmx4lexx_part3.accreditation()
text = ' '.join(rec)
print('paras', len(rec), 'words', len(re.findall(r"\S+", text)))