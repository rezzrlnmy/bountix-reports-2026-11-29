import re, io, os

BASE = '/root/.hermes/cache/scratch/bountix-reports/'
# Each entry: (file, unique phrase that must appear in the paragraph line)
CUTS = [
    ('cmx4lexx_part1.py', 'Sources were ranked by proximity to evidence'),
    ('cmx4lexx_part1.py', 'Two quality tests were applied'),
    ('cmx4lexx_part1.py', 'The review did not contact retailers'),
    ('cmx4lexx_part1.py', 'That finding should not be read as saying that all e-commerce footprinting'),
    ('cmx4lexx_part1.py', 'The withdrawal intention does not erase the substantive lessons'),
    ('cmx4lexx_part1.py', 'The registry landscape is concentrated'),
    ('cmx4lexx_part1.py', 'The policy response has been to create a common label'),
    ('cmx4lexx_part1.py', 'The design choices that matter most are the unit of calculation'),
    ('cmx4lexx_part1.py', 'Biancolin, Rotaris and Pernot (2025) approach the same issue'),
    ('cmx4lexx_part1.py', 'The Verra overview reports that the VCS has issued'),
    ('cmx4lexx_part3.py', 'The findings were contested. Verra argued'),
    ('cmx4lexx_part3.py', 'These studies differ in geography, method and credit type'),
    ('cmx4lexx_part4.py', 'The more useful approach is to treat price as one input'),
    ('cmx4lexx_part4.py', 'The tier table has a legal dimension'),
    ('cmx4lexx_part4.py', "The European Parliament's 2022 study found that certification schemes were among the least"),
    ('cmx4lexx_part4.py', 'The comparison highlights a structural point'),
    ('cmx4lexx_part4.py', 'The willingness-to-pay estimates deserve particular caution'),
    ('cmx4lexx_part4.py', 'The evidence on certification supports this concern'),
    ('cmx4lexx_part4.py', 'For a retailer, the practical implication is to design the offer'),
    ('cmx4lexx_part5.py', 'Three limits are important for a senior audience'),
    ('cmx4lexx_part5.py', 'A final point is about portfolio design'),
]

for fn in sorted({c[0] for c in CUTS}):
    path = BASE + fn
    lines = open(path, encoding='utf-8').read().splitlines()
    keep = []
    removed = []
    for line in lines:
        stripped = line.strip()
        is_cut = any(fn == c[0] and c[1] in line and (stripped.startswith('f.append(P(') or stripped.startswith('f.append(B(')) for c in CUTS)
        if is_cut:
            removed.append(stripped[:80])
        else:
            keep.append(line)
    open(path, 'w', encoding='utf-8').write('\n'.join(keep) + '\n')
    print(fn, 'removed', len(removed))
    for r in removed:
        print('   -', r)