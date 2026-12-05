import pypdf, os

orders = {
    'cmx8aclbo04a5kc2plnbx2x15': 'cmx8abph7049dkc2pga1b7v50',
    'cmx8aclay04a3kc2pjny6uyf0': 'cmx8abs07049hkc2pocvj71z7',
    'cmx8acla004a1kc2p85wfiil3': 'cmx8abufj049lkc2pb345hthp',
    'cmx8acl96049zkc2pkmozgvn2': 'cmx8abwwb049pkc2pil2brte2',
    'cmx8acl86049xkc2pb7oqe3b8': 'cmx8abzd7049tkc2pwdpv7wwv',
    'cmx887fi50487kc2pirpg7652': 'cmx8867gj047fkc2p7xcoei2r',
    'cmx887fhc0485kc2p0kvdtn58': 'cmx8869ze047jkc2plumses4n',
    'cmx887fgl0483kc2piwxi1kmx': 'cmx886cf8047nkc2pp92t80gz',
    'cmx887ffu0481kc2prfzr0dwb': 'cmx886evv047rkc2pdywkyj0j',
    'cmx887ff0047zkc2psa0blyv7': 'cmx886h9d047vkc2po73bu2yc',
}

rows = []
for oid, bid in orders.items():
    f = f'bountix_{bid}.pdf'
    r = pypdf.PdfReader(f)
    w = len(' '.join((p.extract_text() or '') for p in r.pages).split())
    rows.append(f"| {oid} | {w:,} | [{bid}](https://raw.githubusercontent.com/rezzrlnmy/bountix-reports-2026-11-29/main/{f}) |")

sec = (
    "## 2026-12-04 batch 28 (10 orders)\n\n"
    "| Order ID | Report (words) | Link |\n"
    "| --- | --- | --- |\n"
    + "\n".join(rows) + "\n"
)
with open('README.md', 'a') as fh:
    fh.write(sec)
print(sec)