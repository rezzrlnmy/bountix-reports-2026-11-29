import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
lines = src.splitlines()

# Walk tokens; replace STRING contents with spaces so they are ignored.
import tokenize
from io import StringIO
buf = []
depth = 0
last_line = 0
for t in tokenize.generate_tokens(StringIO(src).readline):
    if t.type == tokenize.STRING:
        buf.append(' ' * len(t.string))
    else:
        buf.append(t.string)
code = ''.join(buf)
depth = 0
for i, ch in enumerate(code, 1):
    if ch in '([{': depth += 1
    elif ch in ')]}': depth -= 1
    if depth < 0:
        print('extra closer at line', i, 'depth', depth)
        sys.exit()
print('final depth:', depth)
# Show lines with non-zero running depth per file line
depths = [0]*(len(lines)+1)
cur = 0
for i, ch in enumerate(code, 1):
    if ch in '([{': cur += 1
    elif ch in ')]}': cur -= 1
    if i > len(lines): 
        depths[-1] = cur; break
    depths[i] = cur
for i in range(1, len(lines)+1):
    if depths[i] != depths[i-1]:
        print('line', i, 'depth', depths[i], '::', lines[i-1][:110])
