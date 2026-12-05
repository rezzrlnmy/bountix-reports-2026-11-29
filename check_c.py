import sys
path = sys.argv[1]
lines = open(path, encoding='utf-8').read().splitlines()

def strip_quotes(line):
    out = []
    esc = False
    for ch in line:
        if esc:
            out.append(' '); esc = False; continue
        if ch == '\\':
            esc = True; out.append(ch); continue
        if ch in ('"', "'"):
            out.append(' '); continue
        out.append(ch)
    return ''.join(out)

depth = 0
for i, line in enumerate(lines, 1):
    s = strip_quotes(line)
    for ch in s:
        if ch in '([{': depth += 1
        elif ch in ')]}': depth -= 1
    if depth < 0:
        print('extra closer at line', i, 'depth', depth)
        sys.exit()
print('final depth:', depth)
