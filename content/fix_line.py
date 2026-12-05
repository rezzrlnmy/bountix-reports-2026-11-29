with open('content_clusters.py', 'r') as f:
    content = f.read()
# The file has \\(S16, S27\\) - replace with (S16, S27)
old = chr(92)*2 + '(' + 'S16, S27' + chr(92)*2 + ')'
new = '(' + 'S16, S27' + ')'
count = content.count(old)
print('occurrences:', count)
content = content.replace(old, new)
with open('content_clusters.py', 'w') as f:
    f.write(content)
print('done')
