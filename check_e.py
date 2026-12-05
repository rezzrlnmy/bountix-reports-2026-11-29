import sys
path = sys.argv[1]
lines = open(path, encoding='utf-8').read().splitlines()

depth = 0
for i, line in enumerate(lines, 1):
    s = line
    # remove string contents: walk char by char
    res = []
    in_s = False
    for ch in s:
        if in_s:
            if ch == '\\':
                res.append(' ')
            elif ch in ('"', "'"):
                in_s = False
                res.append(' ')
            else:
                res.append(' ')
            continue
        if ch in ('"', "'"):
            in_s = True
            res.append(' ')
        else:
            res.append(ch)
    s = ''.join(res)
    for ch in s:
        if ch in '([{': depth += 1
        elif ch in ')]}': depth -= 1
    if depth != 0:
        print('line', i, 'depth', depth, '::', s[:130])
print('final depth:', depth)
