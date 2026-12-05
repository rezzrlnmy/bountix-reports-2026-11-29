"""Remove two final paragraphs to bring the report inside the brief's word range."""
import pathlib

base = pathlib.Path('/root/.hermes/cache/scratch/bountix-reports')


def remove_para(text, phrase):
    i = text.index(phrase)
    j = text.rindex('    P(\n        "', 0, i)
    k = text.index('",\n    ),', i) + len('",\n    ),\n')
    return text[:j] + text[k:]


for fn, phrases in {
    'sec_mid.py': ["The evidence separates into two families."],
    'sec_late.py': ["Three patterns are visible."],
}.items():
    p = base / fn
    t = p.read_text()
    for ph in phrases:
        if ph in t:
            t = remove_para(t, ph)
        else:
            print('MISSING', fn, ph[:40])
    p.write_text(t)
print('done')
