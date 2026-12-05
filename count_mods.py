import ast

def words_in(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    vals = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            vals.append(node.value)
    import re, html
    txt = " ".join(vals)
    txt = re.sub(r"<[^>]+>", " ", txt)
    return len(txt.split())

for f in ["c1.py", "c2.py", "c3.py"]:
    print(f, words_in(f))