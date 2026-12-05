import re, sys
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports/build')
import content_a as c

def wc(blocks):
    n = 0
    for kind, txt in blocks:
        n += len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'%-]*", txt))
    return n

print('exec', wc(c.EXEC))
print('method', wc(c.METHOD))
print('intro', wc(c.INTRO))
print('total', wc(c.EXEC) + wc(c.METHOD) + wc(c.INTRO))
