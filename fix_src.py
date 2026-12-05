import re

path = '/root/.hermes/cache/scratch/bountix-reports/content_c.py'
with open(path, encoding='utf-8') as f:
    content = f.read()

# Find the SRC item
start = content.find("('SRC',")
if start == -1:
    print("SRC item not found")
else:
    bracket_start = content.find('[', start)
    depth = 0
    i = bracket_start
    while i < len(content):
        if content[i] == '[':
            depth += 1
        elif content[i] == ']':
            depth -= 1
            if depth == 0:
                break
        i += 1
    src_item = content[start:i+1]
    print("SRC item found, length:", len(src_item))
    # Replace \\' with ' in the SRC item
    fixed = src_item.replace("\\\\'", "'")
    print("Fixed preview:", fixed[:300])
    print("Fixed end:", fixed[-300:])
