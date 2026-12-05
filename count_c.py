import importlib.util, re, sys

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def wc(blocks):
    return sum(len(re.findall(r"\S+", b[1])) for b in blocks if b[0] == "p")

def per(blocks):
    d = {}
    cur = "preamble"
    for b in blocks:
        if b[0] == "h1":
            cur = b[1]
        if b[0] == "p":
            d[cur] = d.get(cur, 0) + len(re.findall(r"\S+", b[1]))
    return d

c1 = load("c1", sys.argv[1])
c2 = load("c2", sys.argv[2])
print("c1 prose:", wc(c1.BLOCKS), "c2 prose:", wc(c2.BLOCKS))
print("total prose:", wc(c1.BLOCKS) + wc(c2.BLOCKS))
for label, m in (("c1", c1), ("c2", c2)):
    print("---", label)
    for k, v in per(m.BLOCKS).items():
        print(f"{v:5d}  {k[:70]}")
