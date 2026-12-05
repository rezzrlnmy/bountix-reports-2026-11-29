from pypdf import PdfReader
from pathlib import Path
p=Path('/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2orsm401lhkc2pjhdpnsm6.pdf')
r=PdfReader(str(p))
text='\n'.join((pg.extract_text() or '') for pg in r.pages)
print('pages',len(r.pages))
print('chars',len(text))
for h in ['Executive summary','Corridor 1. Airport hub-to-hub','Corridor 12. Ultra-cold','Table 1. Corridor-specific excursion evidence','Table 2. Cost impact by source','Table 3. Technology maturity matrix','Appendix A. References','Cryogenic dry-vapour shippers','China-origin supply-chain case studies excluded']:
    print(repr(h), h in text)
print('citation_ids', sorted(set(int(x) for x in __import__('re').findall(r'\[(\d+)\]',text)))[:10], 'max', max(int(x) for x in __import__('re').findall(r'\[(\d+)\]',text)))
print('first_page',repr((r.pages[0].extract_text() or '')[:300]))
