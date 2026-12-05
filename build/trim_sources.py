p = "/root/.hermes/cache/scratch/bountix-reports/build/content_c.py"
lines = open(p, encoding="utf-8").read().split("\n")
out = []
fixed = 0
for ln in lines:
    if ln.lstrip().startswith('("src"'):
        if " Figures:" in ln:
            ln = ln.split(" Figures:", 1)[0].rstrip()
        if not ln.rstrip().endswith('"),'):
            ln = ln.rstrip() + '"),'
            fixed += 1
    out.append(ln)
open(p, "w", encoding="utf-8").write("\n".join(out))
print("closed:", fixed)
print("src lines:", sum(1 for l in out if l.lstrip().startswith('("src"')))
print("figures left:", "\n".join(out).count("Figures:"))
