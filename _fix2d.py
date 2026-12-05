p = "/root/.hermes/cache/scratch/bountix-reports/_patch2.py"
lines = open(p).read().splitlines()
for i, l in enumerate(lines):
    if l.startswith("ins('rows = [[\"Term\""):
        assert lines[i-1] != "''')"
        lines.insert(i, "''')")
        break
# remove the stray terminator that sits between the glossary block and block 6
for i, l in enumerate(lines):
    if l.startswith("ins('H1_(\"11. Cross-cutting"):
        assert lines[i-1] == "" and lines[i-2] == "''')"
        del lines[i-2]
        break
open(p, "w").write("\n".join(lines) + "\n")
print("final fix")
