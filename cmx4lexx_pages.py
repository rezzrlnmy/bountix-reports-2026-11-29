import re
from pypdf import PdfReader
path = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lexx50235kc2pf0jhain9.pdf'
r = PdfReader(path)
for i, p in enumerate(r.pages, 1):
    t = p.extract_text() or ''
    print(i, len(t.split()), repr(t[:60].replace('\n', ' ')))