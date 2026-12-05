import pypdf, os

pairs = [
    ('cmx862a2c047ckc2pdql1lb0x', 'cmx8612ci046kkc2pcu6e1acc'),
    ('cmx862a1m047akc2pkuypqsi6', 'cmx8614zg046okc2pyalcjq5v'),
    ('cmx862a0w0478kc2pd66biwf0', 'cmx8617f2046skc2pzds8ixj8'),
    ('cmx862a060476kc2pl7uv08s9', 'cmx8619w2046wkc2pucymbbhr'),
    ('cmx8629za0474kc2p4azb44nd', 'cmx861cdi0470kc2pjtk4f8s7'),
    ('cmx83x3xk045qkc2p77lgdyx8', 'cmx83vxgg044ykc2pj1wz4ed8'),
    ('cmx83x3wv045okc2pd4k472nn', 'cmx83vzyv0452kc2pxqsz0l5p'),
    ('cmx83x3w4045mkc2p7aejunzr', 'cmx83w2aq0456kc2pmcxbo4to'),
    ('cmx83x3vc045kkc2p8ba2evdd', 'cmx83w4qz045akc2pp13ff3qa'),
    ('cmx83x3ul045ikc2pic7nnxth', 'cmx83w74o045ekc2pw9681pig'),
]

rows = []
for oid, bid in pairs:
    f = f'bountix_{bid}.pdf'
    r = pypdf.PdfReader(f)
    w = len(' '.join((p.extract_text() or '') for p in r.pages).split())
    rows.append(f"| {oid} | {w:,} | [{bid}](https://raw.githubusercontent.com/rezzrlnmy/bountix-reports-2026-11-29/main/{f}) |")

sec = (
    "## 2026-12-04 batch 29 (10 orders)\n\n"
    "| Order ID | Report (words) | Link |\n"
    "| --- | --- | --- |\n"
    + "\n".join(rows) + "\n"
)
with open('README.md', 'a') as fh:
    fh.write(sec)
print(sec)