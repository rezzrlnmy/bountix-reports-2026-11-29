import ast, re, sys
import importlib.util
from pypdf import PdfReader

BASE = "/root/.hermes/cache/scratch/bountix-reports"
PDF = f"{BASE}/bountix_cmx8gr7ib04fukc2pi24flhfy.pdf"
BUILD = f"{BASE}/cmx8g7ib04fukc2pi24flhfy_build.py"


def load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def wc(s):
    return len(re.findall(r"\S+", s))


src = open(BUILD, encoding="utf-8").read()
tree = ast.parse(src)
vals = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
        try:
            vals[node.targets[0].id] = ast.literal_eval(node.value)
        except Exception:
            pass

refs = vals.get("REFS", [])
rows = vals.get("ROWS", [])

r = PdfReader(PDF)
pages = [p.extract_text() or "" for p in r.pages]
full = "\n".join(pages)

print("PAGES:", len(r.pages))
print("PDF TOTAL WORDS:", wc(full))

es = full.find("Executive summary")
s1 = full.find("1. Introduction, scope and method", es)
print("EXEC WORDS:", wc(full[es:s1]) if es >= 0 and s1 > es else "n/a")

c1 = load("c1", f"{BASE}/cmx8g7ib04fukc2pi24flhfy_content1.py")
c2 = load("c2", f"{BASE}/cmx8g7ib04fukc2pi24flhfy_content2.py")
c3 = load("c3", f"{BASE}/cmx8g7ib04fukc2pi24flhfy_content3.py")

DROP = [
    "DAMA's data-management", "The gap is persistent.", "Capacity is not only headcount.",
    "These criteria are deliberately not weighted.", "A market-leaning model is visible",
    "The choice of access model should follow", "For procurement, this implies a simple rule",
    "The United States takes a different approach.", "E-procurement platforms",
    "These questions map onto", "There is no single best drafting", "The lock-in literature suggests",
    "This finding is directly relevant", "Lock-in is not automatically bad.",
    "The weakest practice is", "Data altruism and data intermediaries",
    "Standards and guidance make law operable.", "Controlled access is not simply",
]
def keep(b):
    return [x for x in b if not (x[0] == "p" and any(x[1].startswith(p) for p in DROP))]

def sections(blocks):
    cur = "preamble"; d = {}
    for b in blocks:
        if b[0] == "h1": cur = b[1]
        if b[0] == "p": d[cur] = d.get(cur, 0) + wc(b[1])
    return d

b1 = keep(c1.BLOCKS)
start = next(i for i, b in enumerate(b1) if b[0] == "h1" and b[1].startswith("1."))
s13 = sections(b1[start:])
s456 = sections(keep(c2.BLOCKS))
s789 = sections(keep(c3.BLOCKS))

allsec = {}
for d in (s13, s456, s789):
    allsec.update(d)

body = sum(wc(b[1]) for b in keep(c1.BLOCKS[start:]) + keep(c2.BLOCKS) + keep(c3.BLOCKS) if b[0] == "p")
table_words = sum(wc(" ".join(row)) for row in rows) + 18
print("BODY PROSE (sec 1-9):", body)
print("BODY + TABLE:", body + table_words)
print("PER-SECTION:")
ok = True
for name, n in allsec.items():
    flag = "ok" if n >= 800 else "LOW"
    if n < 800: ok = False
    print(f"  {n:5d} {flag:3s} {name[:70]}")
print("ALL SECTIONS >= 800:", ok)
print("SECTIONS:", len(allsec))

print("REFS:", len(refs))
print("TABLE ROWS:", len(rows))
print("TABLE COLUMNS:", len(rows[0]) if rows else 0)
print("TABLE CITIES:", [row[0].split(" /")[0] for row in rows])

# PDF-level sanity: every section heading present
missing = [n for n in allsec if n[:40] not in full]
print("HEADINGS MISSING IN PDF:", missing)
