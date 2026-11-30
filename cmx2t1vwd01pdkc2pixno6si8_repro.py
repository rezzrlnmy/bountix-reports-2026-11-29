#!/usr/bin/env python3
"""Regenerate the desk-audit gap-frequency dataset/table for bounty cmx2t1vwd01pdkc2pixno6si8.

Stdlib only. Run: /usr/bin/python3 <this file> [--csv OUT]
Data are evidence classifications from public portal statements, NOT live test results.
"""
import argparse
import csv
from collections import Counter

CRITERIA = [
    ("1.1.1", "Non-text Content", "A"),
    ("1.3.1", "Info and Relationships", "A"),
    ("1.4.3", "Contrast (Minimum)", "AA"),
    ("1.4.4", "Resize Text", "AA"),
    ("1.4.10", "Reflow", "AA"),
    ("1.4.11", "Non-text Contrast", "AA"),
    ("2.1.1", "Keyboard", "A"),
    ("2.4.1", "Bypass Blocks", "A"),
    ("2.4.6", "Headings and Labels", "AA"),
    ("2.4.7", "Focus Visible", "AA"),
    ("3.1.1", "Language of Page", "A"),
    ("3.3.1", "Error Identification", "A"),
    ("4.1.1", "Parsing (WCAG 2.1 only)", "A"),
    ("4.1.2", "Name, Role, Value", "A"),
    ("AA-CONFORMANCE", "Overall Level AA conformance claim", "AA"),
]

# portal_id: (country, bloc, portal name, URL, evidence URL, reference number,
#             overall declared position, {criterion: (status, evidence excerpt)})
P = {
 "US": ("United States", "G7", "USA.gov", "https://www.usa.gov/", "https://www.usa.gov/accessibility-policy", 8,
        "Aims for A and AA; no conformance claim on reviewed page", {}),
 "UK": ("United Kingdom", "G7", "GOV.UK", "https://www.gov.uk/", "https://www.gov.uk/help/accessibility-statement", 11,
        "Partially compliant with WCAG 2.2 AA", {
        "1.1.1": ("FAIL", "Statement: some images do not have image descriptions"),
        "1.3.1": ("FAIL", "Statement: some tables do not have row or column headers"),
        "1.4.3": ("FAIL", "Statement: some documents have poor colour contrast"),
        "1.4.11": ("FAIL", "Statement: some images used to convey information have poor colour contrast"),
        "2.1.1": ("FAIL", "Statement: some information in tables cannot be reached with a keyboard"),
        "2.4.6": ("FAIL", "Statement: some heading elements are not consistent"),
        "1.4.4": ("PASS", "Statement: zoom up to 400% without text spilling off screen"),
        "AA-CONFORMANCE": ("FAIL", "Statement: partially compliant with WCAG 2.2 AA")}),
 "CA": ("Canada", "G7", "Accessibility Standards Canada", "https://accessible.canada.ca/", "https://accessible.canada.ca/accessibility-statement", 14,
        "All pages meet WCAG 2.0 or higher; works toward 2.1 AA", {
        "1.1.1": ("PASS", "Statement: all images have alternative text descriptions"),
        "1.3.1": ("PASS", "Statement: structured semantic mark-up, H1/H2/H3"),
        "1.4.4": ("PASS", "Statement: relative font sizes; browser text-size compatible"),
        "2.4.1": ("PASS", "Statement: first link is 'Skip to main content'"),
        "2.4.6": ("PASS", "Statement: H1 content area, H2 main titles, H3 subtitles"),
        "4.1.2": ("PASS", "Statement: ARIA landmarks search/navigation/main/contentinfo")}),
 "FR": ("France", "G7", "Service Public Conseillers entreprises", "https://conseillers-entreprises.service-public.fr/", "https://conseillers-entreprises.service-public.fr/accessibilite", 16,
        "Partially conformant RGAA 4.1; audit found 94.28% of criteria respected", {
        "1.3.1": ("FAIL", "Declaration: table cells used as headers; structure insufficient for screen-reader navigation"),
        "1.4.3": ("FAIL", "Declaration: textes avec contraste insuffisant"),
        "4.1.1": ("FAIL", "Declaration: erreurs de validation de code"),
        "AA-CONFORMANCE": ("FAIL", "Declaration: partiellement conforme au RGAA 4.1")}),
 "DE": ("Germany", "G7", "Bundesnachrichtendienst (BND) public portal", "https://www.bnd.bund.de/", "https://www.bnd.bund.de/DE/Service/Barrierefreiheit/barrierefreiheit_node.html", 18,
        "April 2021 EN 301 549 / WCAG 2.1 user test: not fully accessible", {
        "1.1.1": ("FAIL", "Declaration: videos have no meaningful text alternative"),
        "1.4.3": ("FAIL", "Declaration: required text/background contrast not always met"),
        "1.4.11": ("FAIL", "Declaration: non-text contrast insufficient (search icon, slider links)"),
        "2.1.1": ("FAIL", "Declaration: keyboard operation not always given; focus order not logical"),
        "2.4.6": ("FAIL", "Declaration: heading hierarchy not fully logical on some pages"),
        "2.4.7": ("FAIL", "Declaration: keyboard focus not always visible"),
        "3.3.1": ("FAIL", "Declaration: form error marking not displayed correctly"),
        "4.1.1": ("FAIL", "Declaration: several pages contain syntax errors"),
        "AA-CONFORMANCE": ("FAIL", "Declaration: website does not offer full accessibility")}),
 "JP": ("Japan", "G7", "JapanGov", "https://www.japan.go.jp/", "https://www.japan.go.jp/accessibility.html", 21,
        "Partially conformant with JIS X 8341-3:2016 Level AA as of 6 July 2026", {
        "AA-CONFORMANCE": ("FAIL", "Assessment result: partially conformant with Level AA")}),
 "AU": ("Australia", "G7", "Attorney-General's Department", "https://www.ag.gov.au/", "https://www.ag.gov.au/accessibility-statement", 24,
        "Intopia October 2025 audit: partially conformant WCAG 2.2 AA", {
        "1.4.4": ("PASS", "Statement: zoom to 400% without text spilling off screen"),
        "AA-CONFORMANCE": ("FAIL", "Statement: partially conformant with WCAG 2.2 AA")}),
 "SG": ("Singapore", "ASEAN", "GovTech Digital Service Standards portal", "https://info.standards.tech.gov.sg/", "https://info.standards.tech.gov.sg/control-catalog/dss/", 25,
        "Mandatory DSS incorporates WCAG A/AA; no portal conformance claim", {}),
 "TH": ("Thailand", "ASEAN", "DGA Standards portal", "https://standard.dga.or.th/", "https://standard.dga.or.th/wcag/", 28,
        "Self-published widget: 100% WCAG 2.1 AA, 11/11 checks, 0 issues", {
        "AA-CONFORMANCE": ("PASS", "Widget: Accessibility Score 100.0%, WCAG 2.1 Level AA, 11/11 passed")}),
 "ID": ("Indonesia", "ASEAN", "Kementerian Sosial (Kemensos)", "https://kemensos.go.id/", "https://kemensos.go.id/tambahkan-fitur-baru-di-situs-resmi-kemensos-permudah-disabilitas-akses-informasi", 30,
        "Accessibility widget added; no WCAG conformance claim located", {
        "1.4.4": ("PASS", "News release: widget allows font size, spacing and brightness adjustment")}),
 "PH": ("Philippines", "ASEAN", "GPPB-TSO government portal", "https://www.gppb.gov.ph/", "https://www.gppb.gov.ph/dict/", 32,
        "Site includes skip link; adopts WCAG 2.0 policy, no conformance claim", {
        "2.4.1": ("PASS", "Public page exposes a 'Skip to Main Content' link")}),
 "MY": ("Malaysia", "ASEAN", "MARA official portal", "https://www.mara.gov.my/", "https://www.mara.gov.my/en/", 33,
        "Aims to adhere to WCAG 2.1 AA; no conformance claim", {}),
 "VN": ("Viet Nam", "ASEAN", "Vietnam.travel (VNAT)", "https://vietnam.travel/", "https://vietnam.travel/accessibility/", 34,
        "Strives to conform to WCAG 2.1 AA; no conformance claim", {
        "1.1.1": ("PASS", "Statement: meaningful alt text; decorative images hidden"),
        "1.3.1": ("PASS", "Statement: semantic HTML5, ARIA landmarks, H1-H4 hierarchy"),
        "1.4.3": ("PASS", "Statement: text contrast meets 4.5:1 / 3:1 AA ratios"),
        "1.4.4": ("PASS", "Statement: font resizing without breaking layout"),
        "2.1.1": ("PASS", "Statement: primary navigation, maps, filters, forms keyboard navigable"),
        "2.4.1": ("PASS", "Statement: skip-to-content links"),
        "2.4.6": ("PASS", "Statement: clear heading hierarchies H1 to H4"),
        "3.3.1": ("PASS", "Statement: explicit labels and error notifications"),
        "4.1.2": ("PASS", "Statement: ARIA landmarks and descriptive element labels")}),
}

DEFAULT_EXCERPT = "Criterion not stated at criterion level in the cited public source; desk-based non-determination"


def rows():
    out = []
    for pid, meta in P.items():
        country, bloc, name, url, ev, ref, declared, findings = meta
        for cid, cname, level in CRITERIA:
            status, excerpt = findings.get(cid, ("NOT_DETERMINED", DEFAULT_EXCERPT))
            out.append({
                "portal_id": pid, "country": country, "bloc": bloc,
                "portal_name": name, "portal_url": url,
                "criterion_id": cid, "criterion": cname, "wcag_level": level,
                "status": status, "evidence_url": ev, "reference": f"[{ref}]",
                "evidence_type": "desk review of public statement" if status == "NOT_DETERMINED" else "public statement / published audit",
                "evidence_excerpt": excerpt,
                "declared_position": declared,
            })
    return out


def gap_counts():
    return Counter(r["criterion_id"] for r in rows() if r["status"] == "FAIL")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", help="optional output path for criterion-level CSV")
    args = ap.parse_args()
    data = rows()
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(data[0]))
            w.writeheader(); w.writerows(data)
    counts = gap_counts()
    print(f"criteria={len(CRITERIA)} portals={len(P)} rows={len(data)} fails={sum(counts.values())}")
    print(f"{'criterion':16} {'name':38} published-fail portals")
    for cid, name, _ in CRITERIA:
        print(f"{cid:16} {name:38} {counts.get(cid,0)}")
    print("\ngap-frequency table regenerated from public evidence classifications (not live tests).")


if __name__ == "__main__":
    main()
