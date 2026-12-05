import re
from pypdf import PdfReader

path = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lexx50235kc2pf0jhain9.pdf'
r = PdfReader(path)
pages = [p.extract_text() or '' for p in r.pages]
text = '\n'.join(pages)
words = len(re.findall(r'\S+', text))
print('pages', len(pages))
print('words', words)
print('chars', len(text))
for i, p in enumerate(pages, 1):
    for h in ['Executive summary', 'Methodology note', '1. Market and policy context',
              '2. How European e-commerce', '3. Accreditation', '4. Pricing, disclosure',
              '5. Consumer trust', '6. What the evidence', '7. Original synthesis',
              '8. Recommendations', '9. Limitations', 'Source list and evidence register']:
        if h in p:
            print(i, h)