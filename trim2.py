import ast, re

TARGETS = {
    "c2.py": ["Manufacturing.</b> Manufacturing appears",
              "Public sector.</b> The Reykjav",
              "North America and Oceania.</b> The multinational"],
    "c3.py": ["Compliance note.</b> Twelve sources"],
}

def drop(path, markers):
    src = open(path, encoding="utf-8").read()
    lines = src.splitlines(keepends=True)
    tree = ast.parse(src)
    drop_lines = set()
    for node in ast.walk(tree):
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
        txt = pnode.args[0].value
        for m in markers:
            if m in txt:
                for i in range(node.lineno - 1, node.end_lineno):
                    drop_lines.add(i)
    new = "".join(l for i, l in enumerate(lines) if i not in drop_lines)
    open(path, "w", encoding="utf-8").write(new)
    print(path, "dropped", len(drop_lines), "lines")

for path, markers in TARGETS.items():
    drop(path, markers)

print("---- counts ----")
for f in ["c1.py", "c2.py", "c3.py"]:
    t = ast.parse(open(f, encoding="utf-8").read())
    vals = [n.value for n in ast.walk(t) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    txt = re.sub(r"<[^>]+>", " ", " ".join(vals))
    print(f, len(txt.split()))