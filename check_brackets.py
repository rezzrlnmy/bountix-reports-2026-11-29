import sys
src = open('/root/.hermes/cache/scratch/bountix-reports/content_a.py', encoding='utf-8').read()
lines = src.splitlines()
depth = 0
for i, line in enumerate(lines, 1):
    # crude quote stripping with backslash handling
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
    line = ''.join(buf)
    for ch in line:
        if ch in '([{': depth += 1
        elif ch in ')]}': depth -= 1
    if depth < 0:
        print('extra closer at line', i, 'depth', depth)
        sys.exit()
print('final depth:', depth)
# locate the last line that has an unterminated '[' or '(' by scanning from the end
for i in range(len(lines) - 1, -1, -1):
    l = lines[i]
    buf = []
    esc = False
    for ch in l:
        if esc:
            buf.append(ch); esc = False; continue
        if ch == '\\':
            esc = True; buf.append(ch); continue
        if ch in ('"', "'"):
            buf.append(ch); continue
        buf.append(ch)
    s = ''.join(buf)
    opens = s.count('(') + s.count('[')
    closes = s.count(')') + s.count(']')
    if opens > closes:
        print('line', i, 'opens', opens, 'closes', closes, '::', l[:110])
