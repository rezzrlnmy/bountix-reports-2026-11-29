p = "/root/.hermes/cache/scratch/bountix-reports/build_cmx2mobzp01j7kc2p8ob5tglb.py"
s = open(p).read()

def ins(marker, block):
    global s
    assert marker in s, marker[:70]
    s = s.replace(marker, block + "\n" + marker, 1)

ins('P("The clusters are not interchangeable.', '''H2_("3.1 Los Angeles metro — North America")
