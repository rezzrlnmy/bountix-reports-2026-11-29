import re
from pypdf import PdfReader

path = "bountix_cmx7km00403pzkc2plqx4vjxf.pdf"
r = PdfReader(path)
full = "\n".join((p.extract_text() or "") for p in r.pages)
nums = sorted(set(int(x) for x in re.findall(r"\[(\d+)\]", full)))
print("pages", len(r.pages))
print("ref numbers present", nums)
print("missing refs", [i for i in range(1, 16) if i not in nums])
print("matrix rows", all(k in full for k in ["Written content", "Visual design", "Software development"]))
print("word count", len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-/%+\.]*", full)))
print("TODO present", "TODO" in full.upper())
print("tail p7:")
print((r.pages[6].extract_text() or "")[-600:])