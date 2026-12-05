path = '/root/.hermes/cache/scratch/bountix-reports/content_c.py'
with open(path, encoding='utf-8') as f:
    content = f.read()

# Find SRC item
start = content.find("('SRC',")
if start == -1:
    print("NOT FOUND")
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
    print("SRC item length:", len(src_item))
    # Fix: replace \\' with ' and remove backslash before closing quotes in strings
    # First, replace \\' with ' within the SRC item
    fixed = src_item.replace("\\'", "'")
    # But we also need to handle cases like '1\\' -> '1'
    # Let's check the result
    print("Fixed preview (first 200):", fixed[:200])
    print("Fixed preview (last 200):", fixed[-200:])
    # Check for remaining syntax issues
    # Replace the SRC item in the content
    new_content = content[:start] + fixed + content[i+1:]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("WRITTEN")
