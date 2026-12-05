import io, os
os.chdir('/root/.hermes/cache/scratch/bountix-reports/_build')


def find_stmt(s, prefix):
    key = 'out.append(P("' + prefix
    i = s.find(key)
    if i < 0:
        return None
    j = s.find('\n\n', i)
    if j < 0:
        return None
    return i, j + 2


def drop(path, prefix):
    s = open(path).read()
    r = find_stmt(s, prefix)
    if not r:
        print('DROP MISS', path, prefix[:40])
        return
    open(path, 'w').write(s[:r[0]] + s[r[1]:])
    print('dropped', path, prefix[:40])


def replace(path, prefix, newcode):
    s = open(path).read()
    r = find_stmt(s, prefix)
    if not r:
        print('REPL MISS', path, prefix[:40])
        return
    open(path, 'w').write(s[:r[0]] + newcode + s[r[1]:])
    print('replaced', path, prefix[:40])


# removals
drop('sec1.py', 'Sensory performance is the binding constraint')
drop('sec1.py', 'Per-capita reasoning is more useful')
drop('sec2.py', 'Blending is also where the sensory problem is solved')
drop('sec7.py', 'The financial reality is that scale does not')

# replacements
replace('sec5.py', 'The evidence supports a specific hierarchy',
'''    out.append(P("The evidence supports a specific hierarchy. Sustainability is a secondary motive for most "
                 "consumers and a 34% premium attribute, below welfare, organic and origin [18]; health is "
                 "a stated motive for 30.7% but commands only 25%, and the nutritional basis for health "
                 "claims depends on fortification rather than plant source [12][17][18]. Quality and safety "
                 "carry a 45% premium and brand 40%, so shoppers buy certainty as much as benefit. The "
                 "defensible strategy is a specific, verifiable claim tied to an occasion, backed by a "
                 "taste guarantee, rather than a broad sustainability narrative."))
''')

replace('sec5.py', 'Experimental work on substitution is instructive',
'''    out.append(P("Experimental work on substitution is instructive but easy to over-read. A study of 902 "
                 "Canadian consumers estimated counterfactual substitution of dairy by plant-based "
                 "alternatives at 57% to 83%, but found treatment effects generally insignificant once "
                 "baseline preferences and household characteristics were controlled [13]. The potential "
                 "for substitution is large in modelling terms, while the observed behavioural response "
                 "to a price or availability change is not reliably detectable. US beverage-milk data "
                 "show the same pattern: dairy remains the majority category even among households that "
                 "buy plant-based alternatives [28]. For a brand, incremental share is won on "
                 "occasion-level usability and price, not on a single claim."))
''')

replace('sec6.py', 'Sensory science explains more',
'''    out.append(P("Sensory science explains more of the category's stalls than any single ingredient claim. "
                 "The profile of a plant-based milk is set by the base's volatile aroma, the mouthfeel "
                 "contributed by fat and protein, and the way the product is heated in coffee. Oat is the "
                 "most coffee-compatible large base: its flavour is cereal and slightly sweet rather than "
                 "beany, and its fat and fibre system produces a creamy mouthfeel when protein is balanced "
                 "[21][23]. Soy is creamy but carries beany notes, which makes unsweetened soy more "
                 "polarising than flavoured soy [22]. Almond is thin and nutty; its weakness is body, not "
                 "taste, which is why almond milks often need added fat or gums to behave in a latte."))
''')

replace('sec6.py', 'Off-flavours are the technical ceiling',
'''    out.append(P("Off-flavours are the technical ceiling. Hexanal, a lipid-oxidation product formed from "
                 "unsaturated fatty acids and lipoxygenase activity, is the compound most associated with "
                 "cardboard and green notes, and it was the most abundant aldehyde in every commercial "
                 "oat sample tested, varying by more than an order of magnitude across brands [21][23]. "
                 "Fortification is a second lever: adding protein and beta-glucan to oat drinks improves "
                 "liking, while sweetness and flavourings mask residual off-notes [22]. Consumers often "
                 "cannot identify the source of a liking difference, which means the brand that controls "
                 "the formulation controls the experience."))
''')

replace('sec6.py', 'Texture is judged in the first seconds',
'''    out.append(P("Texture is judged in the first seconds. Gaider and Majchrzak used temporal dominance of "
                 "sensations and emotions with 43 consumers evaluating nine plant drinks (three brands each "
                 "of oat, almond and soy) against three cow's-milk references. Oaty flavour exceeded the "
                 "significance threshold before swallowing for all oat samples, almond flavour in one "
                 "product was associated with dissatisfaction, and one soy drink was preferred to dairy on "
                 "sweetness and creaminess; oat drinks were more similar to each other than almond or soy "
                 "were to each other [21]. The comparison is therefore won or lost early, before sweetness "
                 "or temperature changes the impression."))
''')

replace('sec2.py', "Soy's weakness in Western retail is sensory",
'''    out.append(P("Soy's weakness in Western retail is sensory. Beany notes from volatile compounds formed "
                 "during processing make unsweetened soy more polarising than flavoured soy, and the "
                 "\\u201csoy boy\\u201d framing has become standard shorthand in US brand debate; the "
                 "underlying evidence is that environmental concerns, food safety, health and sustainability "
                 "predict both preference and commitment, with animal welfare relevant only to commitment "
                 "[14]. In Asia, soy is an established beverage category and the question is premiumisation "
                 "rather than adoption [3]. The strategic lesson is that soy is a strong ingredient with a "
                 "weak retail narrative in Western markets and a strong one where soy is familiar."))
''')

replace('sec3.py', 'Share shifts at two levels',
'''    out.append(P("Share shifts at two levels. Between bases, almond's dollar share fell from 58% to 54% "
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
s = s.replace('about 628 litres per litre of milk [10].', 'about 628 litres per litre of milk [10][11].')
open('sec6.py', 'w').write(s)
print('done')