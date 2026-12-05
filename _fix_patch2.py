p = "/root/.hermes/cache/scratch/bountix-reports/_patch2.py"
lines = open(p).read().splitlines()
out = []
for line in lines:
    if line.startswith("ins(") and out and out[-1] != "''')":
        out.append("''')")
    out.append(line)
# last block terminator: line currently 'H1_("11. Cross-cutting''')' -> pure terminator
out[-1] = "''')"
open(p, "w").write("\n".join(out) + "\n")
print("fixed")
