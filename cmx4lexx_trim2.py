BASE = '/root/.hermes/cache/scratch/bountix-reports/'
CUTS = [
    ('cmx4lexx_part2.py', 'That finding should not be read as saying that all e-commerce footprinting'),
    ('cmx4lexx_part2.py', 'The withdrawal intention does not erase the substantive lessons'),
    ('cmx4lexx_part2.py', 'The registry landscape is concentrated'),
    ('cmx4lexx_part2.py', 'The policy response has been to create a common label'),
    ('cmx4lexx_part2.py', 'The design choices that matter most are the unit of calculation'),
    ('cmx4lexx_part2.py', 'Biancolin, Rotaris and Pernot (2025) approach the same issue'),
    ('cmx4lexx_part2.py', 'The Verra overview reports that the VCS has issued'),
    ('cmx4lexx_part2.py', 'There is a second, less discussed reason mid-market matters'),
]
fn = 'cmx4lexx_part2.py'
path = BASE + fn
lines = open(path, encoding='utf-8').read().splitlines()
keep = []
for line in lines:
    stripped = line.strip()
    if any(c[1] in line and stripped.startswith('f.append(P(') for c in CUTS):
        print('-', stripped[:70])
    else:
        keep.append(line)
open(path, 'w', encoding='utf-8').write('\n'.join(keep) + '\n')
print('done')