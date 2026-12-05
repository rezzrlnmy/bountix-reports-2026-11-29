import os, sys
BASE = os.path.dirname(os.path.abspath(__file__))
TABLES = {"size", "matrix", "brands", "price"}
FIGS = {"fig1", "fig2"}


def parse(path):
    sec, out = None, []
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if not line.strip():
            continue
        if line.startswith("@ "):
            b = line[2:].strip()
            if b.isdigit():
                sec = {"id": b, "title": "", "blocks": []}
                out.append(sec)
            else:
                sec["title"] = b
        elif line.startswith("- "):
            sec["blocks"].append(("b", line[2:]))
        elif line.startswith("!fig1"):
            sec["blocks"].append(("fig1", ""))
        elif line.startswith("!fig2"):
            sec["blocks"].append(("fig2", ""))
        elif line.startswith("!size"):
            sec["blocks"].append(("size", ""))
        elif line.startswith("!matrix"):
            sec["blocks"].append(("matrix", ""))
        elif line.startswith("!brands"):
            sec["blocks"].append(("brands", ""))
        elif line.startswith("!price"):
            sec["blocks"].append(("price", ""))
        elif line.startswith("> "):
            sec["blocks"].append(("n", line[2:]))
        else:
            sec["blocks"].append(("p", line))
    return out


if __name__ == "__main__":
    secs = []
    for f in ("fg_c1.md", "fg_c2.md", "fg_c3.md"):
        p = os.path.join(BASE, f)
        if os.path.exists(p):
            secs.extend(parse(p))
    prose = 0
    for s in secs:
        w = sum(len(t.split()) for k, t in s["blocks"] if k in ("p", "b", "n"))
        prose += w
        print(f"{s['id']:>2} {w:>5}  {s['title'][:60]}")
    print("-" * 70)
    print(f"prose body total: {prose}")
    print(f"sections: {len(secs)}")
    bad = [s["id"] for s in secs
           if sum(len(t.split()) for k, t in s["blocks"] if k in ("p", "b", "n")) < 800]
    print("sections under 800:", bad or "none")