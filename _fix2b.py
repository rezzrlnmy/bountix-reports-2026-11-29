p = "/root/.hermes/cache/scratch/bountix-reports/_patch2.py"
lines = open(p).read().splitlines()
if lines[0] == "''')":
    lines.pop(0)
for i, l in enumerate(lines):
    if l.startswith("ins('rows = [[\"Term\""):
        if i > 0 and lines[i-1] == "''')":
            lines.pop(i-1)
        break
for i, l in enumerate(lines):
    if l == 'H1_("11. Cross-cutting\'\'\')':
        lines[i] = "''')"
# collapse consecutive terminators at the very end
while len(lines) >= 2 and lines[-1] == "''')" and lines[-2] == "''')":
    lines.pop()
open(p, "w").write("\n".join(lines) + "\n")
print("cleaned", [ (i+1, repr(l[:45])) for i,l in enumerate(lines) if "'''" in l ])
