#!/usr/bin/env python3
"""Reproduce satellite_deployment_heatmap.png from the report's data appendix.

Inputs:
  satellite_heatmap_dataset.csv  (columns: region,latitude,longitude,provider,
                                  subscriber_count,coverage_metric,source_id,
                                  retrieval_date,map_plot,note)
  natural_earth_110m_land.geojson (Natural Earth 1:110m land, public domain:
   https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson)
Output: satellite_deployment_heatmap.png
Run: /usr/bin/python3 reproduce_heatmap.py
"""
import csv, json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, 'satellite_heatmap_dataset.csv')
GEO = os.path.join(HERE, 'natural_earth_110m_land.geojson')
OUT = os.path.join(HERE, 'satellite_deployment_heatmap.png')
W, H = 1200, 620

def xy(lon, lat):
    return ((lon + 180) / 360 * W, (90 - lat) / 180 * H)

rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
land = json.load(open(GEO, encoding='utf-8'))
counts = [int(r['subscriber_count']) for r in rows if r['subscriber_count']]
MAX = max(counts)
img = Image.new('RGB', (W, H), '#eaf3fb')
draw = ImageDraw.Draw(img)
for lon in range(-180, 181, 30):
    x, _ = xy(lon, 0); draw.line([(x, 0), (x, H)], fill='#d8e6f2', width=1)
for lat in range(-60, 61, 30):
    _, y = xy(0, lat); draw.line([(0, y), (W, y)], fill='#d8e6f2', width=1)
for feat in land['features']:
    g = feat['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        for ring in poly:
            draw.polygon([xy(p[0], p[1]) for p in ring], fill='#d3ddd2', outline='#aebcad')

def index(n):
    return 100 * math.log10(1 + n) / math.log10(1 + MAX)

# performance-only observations (no subscriber count published)
for r in rows:
    if r['map_plot'] == 'no' and r['provider'] and not r['subscriber_count'] and r['latitude']:
        x, y = xy(float(r['longitude']), float(r['latitude']))
        draw.ellipse([x-4, y-4, x+4, y+4], outline='#3d4a5c', width=2)
        draw.line([(x-6, y), (x+6, y)], fill='#3d4a5c', width=1)

plotted = [r for r in rows if r['map_plot'] == 'yes' and r['subscriber_count']]
jitter = {}
for r in plotted:
    key = r['region']
    d = jitter.get(key, 0); jitter[key] = d + 1
    lon = float(r['longitude']) + (d - 1) * 2.2
    x, y = xy(lon, float(r['latitude']))
    v = index(int(r['subscriber_count']))
    rad = 7 + 17 * v / 100
    t = v / 100
    col = (int(43 + (197-43)*t), int(108 + (48-108)*t), int(176 + (48-176)*t))
    overlay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse([x-rad-5, y-rad-5, x+rad+5, y+rad+5], fill=col+(70,))
    img = Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB')
    draw = ImageDraw.Draw(img)
    draw.ellipse([x-rad, y-rad, x+rad, y+rad], fill=col, outline='white', width=2)
    label = f"{r['provider'][:14]} {int(r['subscriber_count'])/1000:.0f}k"
    draw.text((x+rad+4, y-6), label, fill='#14293d')

draw.text((16, 12), 'Satellite broadband deployment density - public subscriber observations', fill='#102f4b')
draw.text((16, 32), 'Bubble area = log10(1+subscribers) index; hollow dots = quality-only observations', fill='#34506a')
draw.text((16, H-22), 'Source IDs and retrieval dates: satellite_heatmap_dataset.csv (report Appendix A)', fill='#34506a')
img.save(OUT)
print('WROTE', OUT, 'rows', len(rows), 'plotted', len(plotted), 'max', MAX)
