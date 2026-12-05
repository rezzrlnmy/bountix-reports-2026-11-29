p = "/root/.hermes/cache/scratch/bountix-reports/_patch2.py"
lines = open(p).read().splitlines()
for i, l in enumerate(lines):
    if l.startswith("ins('rows = [[\"Term\""):
        if lines[i-1] != "''')":
            lines.insert(i, "''')")
        break
open(p, "w").write("\n".join(lines) + "\n")
print("ok")
