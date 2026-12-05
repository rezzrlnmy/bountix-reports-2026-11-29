p = "/root/.hermes/cache/scratch/bountix-reports/build_cmx2mobzp01j7kc2p8ob5tglb.py"
s = open(p).read()
a = s.index('H2_("7.4 Cross-case synthesis")')
b = s.index('H1_("10A. Sensitivity analysis')
block = s[a:b]
s = s[:a] + s[b:]
target = 'PB()\nH1_("8. Policy landscape'
assert target in s
s = s.replace(target, block + target, 1)
open(p, "w").write(s)
print("moved 7.4 into section 7")
