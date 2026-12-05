import re
BS = chr(92)  # backslash
path = '/root/.hermes/cache/scratch/bountix-reports/content_c.py'
with open(path, encoding='utf-8') as f:
    lines = f.read().splitlines()

out = []
fixed_count = 0
for line in lines:
    idxs = [m.start() for m in re.finditer(r"'", line)]
    if len(idxs) < 3:
        out.append(line)
        continue
    bs = idxs[2]
    # 1. remove backslash immediately before body-start quote
    if bs > 0 and line[bs-1] == BS:
        line = line[:bs-1] + line[bs:]
        idxs = [m.start() for m in re.finditer(r"'", line)]
        bs = idxs[2]
    be = idxs[-1]
    body = line[bs+1:be]
    before = body
    # 2a. replace double-backslash-quote \\'  ->  single-backslash-quote \'
    body = body.replace(BS+BS+'\'', BS+chr(39))
    # 2b. escape any remaining unescaped apostrophes
    body = re.sub(r"(?<!\{0})(')".format(BS), r"{0}\1".format(BS), body)
    if body != before:
        fixed_count += 1
    new_line = line[:bs+1] + body + line[be:]
    out.append(new_line)

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('body strings fixed:', fixed_count)
