#!/usr/bin/env python3
"""Build the Bountix report PDF from report.html + report.css using WeasyPrint."""
import logging
import sys
from pathlib import Path

HERE = Path("/root/.hermes/cache/scratch/bountix-reports")
OUT = HERE / "bountix_cmx50grua02i1kc2p56exbj59.pdf"
HTML = HERE / "report.html"
CSS = HERE / "report.css"

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger("bountix-report")

def main():
    try:
        from weasyprint import HTML as WHTML, CSS as WCSS
    except Exception as e:
        logger.error("WeasyPrint import failed: %s", e)
        sys.exit(1)

    logger.info("Rendering PDF -> %s", OUT)
    doc = WHTML(filename=str(HTML), base_url=str(HERE))
    doc.write_pdf(str(OUT), stylesheets=[WCSS(filename=str(CSS))])

    try:
        from pypdf import PdfReader
        r = PdfReader(str(OUT))
        n = len(r.pages)
        size = OUT.stat().st_size
        logger.info("PDF verified: %d pages, %d bytes", n, size)
        print(f"PDF_OK pages={n} size={size}")
    except Exception as e:
        logger.error("Verification failed: %s", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
