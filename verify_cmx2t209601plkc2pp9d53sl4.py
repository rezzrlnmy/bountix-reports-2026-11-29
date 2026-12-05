#!/usr/bin/python3
import os, re
from pypdf import PdfReader
OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2t209601plkc2pp9d53sl4"
main = os.path.join(OUT, "bountix_%s.pdf" % BID)
app = os.path.join(OUT, "bountix_%s_appendix.pdf" % BID)
for path in (main, app):
    r = PdfReader(path)
    txt = "\n".join(p.extract_text() or "" for p in r.pages)
    print("=" * 70)
    print(os.path.basename(path), "pages=", len(r.pages), "bytes=", os.path.getsize(path))
    print("chars=", len(txt))
    print("headings:", [h for h in ["Executive summary","Market overview","Comparative platform scorecard","Trust-mechanism taxonomy","Demand-side driver analysis","Scenario-based growth forecast","Conclusion","References","Raw data appendix"] if h.lower() in txt.lower()])
    print("tables:", sorted(set(re.findall(r"Table\s+(?:A\d|\d)\.", txt))))
    print("source tags:", sorted(set(re.findall(r"\[S\d+\]", txt))))
    print("analyst estimate mentions:", txt.lower().count("analyst estimate"))
    print("page1 first 300:", repr(txt[:300]))
    if path == app:
        for i,p in enumerate(r.pages,1):
            t = p.extract_text() or ""
            print("  appendix page", i, "chars", len(t), "contains A1/A2:", "Table A1." in t, "Table A2." in t)
    else:
        for i,p in enumerate(r.pages,1):
            t = p.extract_text() or ""
            print("  page", i, "chars", len(t), "head:", repr(t[:90].replace("\n"," ")))
