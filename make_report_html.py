import markdown, sys

md = markdown.Markdown(extensions=['tables', 'nl2br'])
html_body = md.convert(open('/root/.hermes/cache/scratch/bountix-reports/bountix_cmx52lxci02jbkc2piruztds3.md').read())

css = """
@page { size: A4; margin: 2cm 2.2cm; @bottom-center { content: counter(page); font-size: 9pt; color: #666; } }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.55; color: #1a1a1a; }
h1 { font-size: 19pt; color: #0b3d66; border-bottom: 3px solid #0b3d66; padding-bottom: 6px; }
h2 { font-size: 14.5pt; color: #0b3d66; margin-top: 22px; border-bottom: 1px solid #ccc; padding-bottom: 3px; }
h3 { font-size: 12pt; color: #14507f; margin-top: 16px; }
table { border-collapse: collapse; width: 100%; margin: 12px 0; font-size: 9.3pt; }
th, td { border: 1px solid #bbb; padding: 6px 8px; text-align: left; vertical-align: top; }
th { background: #0b3d66; color: #fff; }
tr:nth-child(even) td { background: #f2f6fa; }
.cover { text-align: center; padding-top: 120px; }
.cover h1 { font-size: 23pt; border: none; }
.cover .sub { font-size: 13pt; color: #444; margin-top: 8px; }
ul { margin-top: 4px; }
p { margin: 7px 0; }
"""

html = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s</style></head><body>
<div class="cover">
<h1>Consumer Response to Plastic Waste and Single-Use Packaging, 2021–2025</h1>
<div class="sub">Research Report &middot; Bountix Order cmx52lxci02jbkc2piruztds3 &middot; Bounty cmx52l4o602ivkc2pdobosjsl &middot; Budget $65.80</div>
<div class="sub">Prepared 1 December 2026</div>
</div>
<hr>
<h2>Financial-planning note</h2>
<p>Report prepared for a junior-level research bounty with a $65.80 budget. All figures are sourced from public named sources; estimates and self-reported corporate disclosures are labelled as such.</p>
%s
</body></html>""" % (css, html_body)

open('/root/.hermes/cache/scratch/bountix-reports/report.html', 'w').write(html)
print('HTML written, length', len(html))
