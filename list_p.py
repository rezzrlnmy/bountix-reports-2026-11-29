import importlib.util, re, sys

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def paras(blocks):
    for b in blocks:
        if b[0] == "p":
            yield len(re.findall(r"\S+", b[1])), b[1][:90]

for label, path in (("c1", sys.argv[1]), ("c2", sys.argv[2])):
    m = load(label, path)
    print("=====", label)
    for i, (n, t) in enumerate(paras(m.BLOCKS)):
        print(f"{i:3d} {n:4d}  {t}")
