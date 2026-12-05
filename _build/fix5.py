import os
os.chdir('/root/.hermes/cache/scratch/bountix-reports/_build')

p = 'sec1.py'
s = open(p).read()
old = '    out.append(_fig_market_regions())'
new = ('    out.append(tcap("Figure 1. Plant-based dairy revenue by region, 2025 (US$ billion, estimate)"))\n'
       '    out.append(_fig_market_regions())\n'
       '    out.append(P("Source: GFI [1]; Statista [4]. Regional splits are the sources own and are "\n'
       '                 "estimates where the underlying series is a forecast. Chart: author.", "note"))\n')
assert old in s
open(p, 'w').write(s.replace(old, new))
print('sec1 figure caption added')

p = 'sec7.py'
s = open(p).read()
old = '    return out\n'
new = ('    out.append(H2("12.1 Recommendations"))\n'
       '    out.append(P("For brands, protect the occasions: barista and cereal performance should be "\n'
       '                 "demonstrated in trials, not claimed. For private label and retailers, price the "\n'
       '                 "value tier below the branded premium and use the shelf to set the expectation. "\n'
       '                 "For marketers, replace broad sustainability claims with a specific, verified "\n'
       '                 "claim tied to one occasion, paired with a taste guarantee and a fortification "\n'
       '                 "statement. For observers, the next data worth collecting are occasion-level trials "\n'
       '                 "and cost per serving, not more category aggregates."))\n'
       '    return out\n')
assert old in s
open(p, 'w').write(s.replace(old, new))
print('sec7 recommendations added')