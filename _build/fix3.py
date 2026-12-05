import os, re
os.chdir('/root/.hermes/cache/scratch/bountix-reports/_build')

KEY = 'out.append(P("'


def replace(path, prefix, newcode):
    s = open(path).read()
    i = s.find(KEY + prefix)
    if i < 0:
        print('MISS', path, prefix[:40])
        return
    # include leading indentation of this statement
    line_start = s.rfind('\n', 0, i) + 1
    indent = s[line_start:i]
    # end of statement: next blank line, else next top-level statement
    j = s.find('\n\n', i)
    k = s.find('\n    out.append(', i)
    if k != -1 and (j == -1 or k < j):
        j = k
    if j == -1:
        j = len(s)
    new = indent + newcode
    open(path, 'w').write(s[:line_start] + new + s[j:])
    print('replaced', path, prefix[:40])


def drop(path, prefix):
    s = open(path).read()
    i = s.find(KEY + prefix)
    if i < 0:
        print('DMISS', path, prefix[:40])
        return
    line_start = s.rfind('\n', 0, i) + 1
    indent = s[line_start:i]
    j = s.find('\n\n', i)
    k = s.find('\n    out.append(', i)
    if k != -1 and (j == -1 or k < j):
        j = k
    if j == -1:
        j = len(s)
    open(path, 'w').write(s[:line_start] + s[j:])
    print('dropped', path, prefix[:40])


IND = 'out.append(P("'

replace('sec5.py', 'The evidence supports a specific hierarchy', IND +
'''"The evidence supports a specific hierarchy. Sustainability is a secondary motive for most "
                 "consumers and a 34% premium attribute, below welfare, organic and origin [18]; health is "
                 "a stated motive for 30.7% but commands only 25%, and the nutritional basis for health "
                 "claims depends on fortification rather than plant source [12][17][18]. Quality and safety "
                 "carry a 45% premium and brand 40%, so shoppers buy certainty as much as benefit. The "
                 "defensible strategy is a specific, verifiable claim tied to an occasion, backed by a "
                 "taste guarantee, rather than a broad sustainability narrative."))
''')

replace('sec5.py', 'Experimental work on substitution is instructive', IND +
'''"Experimental work on substitution is instructive but easy to over-read. A study of 902 "
                 "Canadian consumers estimated counterfactual substitution of dairy by plant-based "
                 "alternatives at 57% to 83%, but found treatment effects generally insignificant once "
                 "baseline preferences and household characteristics were controlled [13]. The potential "
                 "for substitution is large in modelling terms, while the observed behavioural response "
                 "to a price or availability change is not reliably detectable. US beverage-milk data "
                 "show the same pattern: dairy remains the majority category even among households that "
                 "buy plant-based alternatives [28]. For a brand, incremental share is won on "
                 "occasion-level usability and price, not on a single claim."))
''')

replace('sec6.py', 'Sensory science explains more', IND +
'''"Sensory science explains more of the category's stalls than any single ingredient claim. "
                 "The profile of a plant-based milk is set by the base's volatile aroma, the mouthfeel "
                 "contributed by fat and protein, and the way the product is heated in coffee. Oat is the "
                 "most coffee-compatible large base: its flavour is cereal and slightly sweet rather than "
                 "beany, and its fat and fibre system produces a creamy mouthfeel when protein is balanced "
                 "[21][23]. Soy is creamy but carries beany notes, which makes unsweetened soy more "
                 "polarising than flavoured soy [22]. Almond is thin and nutty; its weakness is body, not "
                 "taste, which is why almond milks often need added fat or gums to behave in a latte."))
''')

replace('sec6.py', 'Off-flavours are the technical ceiling', IND +
'''"Off-flavours are the technical ceiling. Hexanal, a lipid-oxidation product formed from "
                 "unsaturated fatty acids and lipoxygenase activity, is the compound most associated with "
                 "cardboard and green notes, and it was the most abundant aldehyde in every commercial "
                 "oat sample tested, varying by more than an order of magnitude across brands [21][23]. "
                 "Fortification is a second lever: adding protein and beta-glucan to oat drinks improves "
                 "liking, while sweetness and flavourings mask residual off-notes [22]. Consumers often "
                 "cannot identify the source of a liking difference, which means the brand that controls "
                 "the formulation controls the experience."))
''')

replace('sec6.py', 'Texture is judged in the first seconds', IND +
'''"Texture is judged in the first seconds. Gaider and Majchrzak used temporal dominance of "
                 "sensations and emotions with 43 consumers evaluating nine plant drinks (three brands each "
                 "of oat, almond and soy) against three cow's-milk references. Oaty flavour exceeded the "
                 "significance threshold before swallowing for all oat samples, almond flavour in one "
                 "product was associated with dissatisfaction, and one soy drink was preferred to dairy on "
                 "sweetness and creaminess; oat drinks were more similar to each other than almond or soy "
                 "were to each other [21]. The comparison is therefore won or lost early, before sweetness "
                 "or temperature changes the impression."))
''')

replace('sec3.py', 'Share shifts at two levels', IND +
'''"Share shifts at two levels. Between bases, almond's dollar share fell from 58% to 54% "
                 "while oat's rose from 22% to 25% in the United States [6]. That is substitution "
                 "between plant bases driven by taste-in-use and price, not a shift from dairy to plants. "
                 "Between ownership models, German private-label volume rose 41.4% across six plant-based "
                 "categories between 2022 and 2024 while branded volume fell 8.3%, with the six-category "
                 "market growing 6.8% to \\u20ac1.68 billion [27]. Together those facts describe a category "
                 "in which total value grows slowly, private label takes most incremental volume, and "
                 "branded brands must defend position through performance rather than novelty. Industry "
                 "commentary reaches the same conclusion from a different angle: the US category remains "
                 "large in dollars but is value-led rather than volume-led [5][7]."))
''')

s = open('sec6.py').read()
if '628 litres per litre of milk [10][11].' not in s:
    s = s.replace('628 litres per litre of milk [10].', '628 litres per litre of milk [10][11].')
    open('sec6.py', 'w').write(s)
print('done')