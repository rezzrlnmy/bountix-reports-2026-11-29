import ast, io, sys

def drop("c2.py", ["Manufacturing.</b> Manufacturing appears", "Public sector.</b> The Reykjav", "North America and Oceania.</b> The multinational"])
drop("c3.py", ["Compliance note.</b> Twelve sources"])
print("---- counts ----")
import re
def words_in(path):
    t = ast.parse(open(path, encoding="utf-8").read())
    vals = [n.value for n in ast.walk(t) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    txt = re.sub(r"<[^>]+>", " ", " ".join(vals))
    return len(txt.split())
for f in ["c1.py", "c2.py", "c3.py"]:
    print(f, words_in(f))