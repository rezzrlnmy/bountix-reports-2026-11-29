path = '/root/.hermes/cache/scratch/bountix-reports/content_c.py'
with open(path, encoding='utf-8') as f:
    content = f.read()

old = "statutory definition.'],"
new = "statutory definition.'),"
count = content.count(old)
content = content.replace(old, new)
with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('replaced', count, 'occurrences')
