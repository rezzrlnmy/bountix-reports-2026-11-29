import re, os
from pypdf import PdfReader

P = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx83w74o045ekc2pw9681pig.pdf'
r = PdfReader(P)
pages = len(r.pages)
text = '\n'.join((p.extract_text() or '') for p in r.pages)
words = len(text.split())

print('pages', pages)
print('words', words)
print('size', os.path.getsize(P))

terms = {
    'exec summary': r'executive summary',
    'conclusions': r'conclusion',
    'recommendations': r'recommend',
    'bibliography': r'bibliography',
    'southern europe': r'southern europe',
    'northern europe': r'northern europe',
    'canada': r'canada',
    'private label': r'private[- ]label',
    'willingness to pay': r'willingness to pay',
    'market size': r'market size',
    'oat': r'oat',
    'almond': r'almond',
    'soy': r'soy',
    'seed': r'seed[- ]based',
    'placeholders check': r'\b(TBD|TODO|XXX|Lorem ipsum|\[insert|N/A\])\b',
    'figure caption': r'Figure \d+',
    'table caption': r'Table \d+',
    'footnote style': r'Source:',
}
for name, pat in terms.items():
    print(f'{name:24s}', len(re.findall(pat, text, re.I)))

print('Table captions:', len(re.findall(r'\nTable \d+', text)))
print('Figure captions:', len(re.findall(r'\nFigure \d+', text)))
print('Bracket refs [1]-[31]:', len(set(re.findall(r'\[(\d+)\]', text)), ) if False else sorted({int(x) for x in re.findall(r'\[(\d+)\]', text)}))
print('opens:', r.metadata is not None)