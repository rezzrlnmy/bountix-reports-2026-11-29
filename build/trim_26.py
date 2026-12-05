p = "/root/.hermes/cache/scratch/bountix-reports/build/content_b.py"
lines = open(p, encoding="utf-8").read().split("\n")
out = []
skip_next = False
removed = 0
for ln in lines:
    if '2.6 What the literature does not settle' in ln:
        skip_next = True
        continue
    if skip_next and ln.strip().startswith('("p"'):
        skip_next = False
        removed += 1
        continue
    skip_next = False
    out.append(ln)
open(p, "w", encoding="utf-8").write("\n".join(out))
print("removed p blocks:", removed)
print("has 2.6:", any("2.6 What" in l for l in out))
