# Build the Bountix plant-based dairy research report.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import doc, NumberedCanvas
import sec1, sec2, sec3, sec4, sec5, sec6, sec7, refs

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx83w74o045ekc2pw9681pig.pdf"

d = doc(OUT)
story = []
story += sec1.story()
story += sec2.story()
story += sec3.story()
story += sec4.story()
story += sec5.story()
story += sec6.story()
story += sec7.story()
story += refs.story()
d.build(story, canvasmaker=NumberedCanvas)
print("built", OUT, os.path.getsize(OUT))