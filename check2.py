import sys
path = '/root/.hermes/cache/scratch/bountix-reports/content_a.py'
lines = open(path, encoding='utf-8').read().splitlines()

def strip_quotes(line):
    buf = []
    esc = False
    for ch in line:
        if esc:
            buf.append(ch); esc = False; continue
        if ch == '\\':
            esc = True; buf.append(ch); continue
        if ch in ('"', "'"):
            buf.append(ch); continue
        buf.append(ch)
    return ''.join(buf)

depth = 0
for i, line in enumerate(lines, 1):
    s = strip_quotes(line)
    for ch in s:
        if ch in '([{': depth += 1
        elif ch in ')]}': depth -= 1
    if depth != 0:
        print('line', i, 'depth now', depth, '::', s[:120])
print('final depth', depth)
