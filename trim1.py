"""Trim selected paragraphs from the report modules to hit the brief's word range."""
import pathlib

base = pathlib.Path('/root/.hermes/cache/scratch/bountix-reports')


def remove_para(text, phrase):
    i = text.index(phrase)
    j = text.rindex('    P(\n        "', 0, i)
    k = text.index('",\n    ),', i) + len('",\n    ),\n')
    return text[:j] + text[k:]


plan = {
    'sec_front.py': [
        "The report has six deliverables.",
        "Two framing decisions shape the analysis.",
        "Two conventions apply throughout.",
        "Four limitations are intrinsic",
        "The report is organised around five questions.",
        "The recommendations section sets out ten actions",
    ],
    'sec_mid.py': [
        "Two contextual studies frame the outcomes.",
        "Three patterns emerge.",
        "For researchers, the governance shift",
    ],
    'sec_late.py': [
        "Binary labels have a different profile.",
        "A final category issue is aggregation.",
        "Label proliferation is a distinct risk.",
        "The matrix also exposes a governance gap.",
    ],
    'sec_end.py': [
        "The third is measurement.",
        "The highest-value gaps are specific.",
    ],
}

for fn, phrases in plan.items():
    p = base / fn
    t = p.read_text()
    for ph in phrases:
        if ph not in t:
            print('MISSING', fn, ph[:50])
            continue
        t = remove_para(t, ph)
    p.write_text(t)
    print('updated', fn, len(t))
