import ast, re

TARGETS = {"c1.py": ["At 12 months, hours remained below baseline"]}

def drop(path, markers):
    src = open(path, encoding="utf-8").read()
    lines = src.splitlines(keepends=True)
    drop_lines = set()
    for node in ast.walk(ast.parse(src)):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if not (isinstance(f, ast.Attribute) and f.attr == "append"
                and isinstance(f.value, ast.Name) and f.value.id == "story"):
            continue
        if len(node.args) != 1:
            continue
        pnode = node.args[0]
        if not (isinstance(pnode, ast.Call) and isinstance(pnode.func, ast.Name) and pnode.func.id == "Paragraph"):
            continue
        if not pnode.args or not isinstance(pnode.args[0], ast.Constant):
            continue
        if any(m in pnode.args[0].value for m in markers):
            for i in range(node.lineno - 1, node.end_lineno):
                drop_lines.add(i)
    open(path, "w", encoding="utf-8").write("".join(l for i, l in enumerate(lines) if i not in drop_lines))
    print(path, "dropped", len(drop_lines))

drop("c1.py", TARGETS["c1.py"])

print("---- counts ----")
for f in ["c1.py", "c2.py", "c3.py"]:
    t = ast.parse(open(f, encoding="utf-8").read())
    vals = [n.value for n in ast.walk(t) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    print(f, len(re.sub(r"<[^>]+>", " ", " ".join(vals)).split()))