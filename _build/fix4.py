import os
os.chdir('/root/.hermes/cache/scratch/bountix-reports/_build')
for p in ['sec3.py', 'sec5.py', 'sec6.py']:
    s = open(p).read()
    n = s.count('P(""')
    s = s.replace('P(""', 'P("')
    open(p, 'w').write(s)
    print(p, 'fixed', n)