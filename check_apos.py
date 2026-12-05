import re
path = '/root/.hermes/cache/scratch/bountix-reports/content_c.py'
with open(path, encoding='utf-8') as f:
    lines = f.read().splitlines()

# Examine line 10 (index 9) apostrophes
line = lines[9]
print('L10 repr:', repr(line))
print()
for m in re.finditer(r"'", line):
    s = max(0, m.start()-8)
    e = min(len(line), m.end()+8)
    print('pos', m.start(), ':', repr(line[s:e]))
