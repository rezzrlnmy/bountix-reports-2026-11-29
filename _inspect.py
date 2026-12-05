p = "/root/.hermes/cache/scratch/bountix-reports/build_cmx2mobzp01j7kc2p8ob5tglb.py"
s = open(p).read()
keys = ['H2_("7.4', 'H2_("8.3', 'H1_("9. Glossary', 'H1_("10. References',
        'H1_("10A.', 'H1_("11.', 'limitation("Write-up B', 'H1_("8. Policy']
for k in keys:
    print(k, s.find(k))
