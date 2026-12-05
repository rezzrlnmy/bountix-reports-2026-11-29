p = "/root/.hermes/cache/scratch/bountix-reports/_patch2.py"
lines = open(p).read().splitlines()
# remove the stray terminator before the first ins() call
for i, l in enumerate(lines):
    if l.startswith("ins("):
        assert lines[i-1] == "''')"
        del lines[i-1]
        break
# remove any trailing stray terminator
while lines and lines[-1] == "''')":
    lines.pop()
if 'print("patched with additional content")' not in lines[-1]:
    lines.append('print("patched with additional content")')
open(p, "w").write("\n".join(lines) + "\n")
print("clean")
