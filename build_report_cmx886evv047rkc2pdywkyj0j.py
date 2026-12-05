"""Build driver: assembles the report and prints page/word diagnostics."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pypdf
from build_cmx886evv047rkc2pdywkyj0j import E, build
import front_cmx886evv047rkc2pdywkyj0j as front
import part1_cmx886evv047rkc2pdywkyj0j as p1
import part2_cmx886evv047rkc2pdywkyj0j as p2
import part3_cmx886evv047rkc2pdywkyj0j as p3

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(OUT_DIR, "bountix_cmx886evv047rkc2pdywkyj0j.pdf")


def main():
    e = E()
    front.front(e)
    p1.ch1(e)
    p1.ch2(e)
    p2.ch3(e)
    p3.ch4(e)
    if len(sys.argv) > 1 and sys.argv[1] == "full":
        import part4_cmx886evv047rkc2pdywkyj0j as part4
        import part5_cmx886evv047rkc2pdywkyj0j as part5
        part4.ch5(e)
        part4.ch6(e)
        part5.ch7(e)
        part5.ch8(e)
        part5.annex(e)
        part5.bibliography(e)
    build(e, OUT)
    r = pypdf.PdfReader(OUT)
    text = "\n".join((p.extract_text() or "") for p in r.pages)
    words = len(text.split())
    print("pages:", len(r.pages))
    print("words:", words)
    print("path:", OUT)
    return len(r.pages), words


if __name__ == "__main__":
    main()