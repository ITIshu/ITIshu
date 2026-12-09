from pathlib import Path
import re
import sys

# Reuse the daily calendar and its animated head path.
folder = Path(sys.argv[1])
rocket = """<g class="s s0"><g transform="rotate(40 8 8)">
<path fill="#ff982e" d="M6 13h4l-2 7z"/>
<path fill="#ee5461" d="M5 7l-4 7 5-2h4l5 2-4-7z"/>
<path fill="#e6eef6" stroke="#334b64" stroke-width=".8" d="M8-3Q14 4 10 13H6Q2 4 8-3Z"/>
<circle cx="8" cy="5" r="2" fill="#279dc3"/></g></g>"""
for source in folder.glob("github-contribution-grid-snake*.svg"):
    svg, count = re.subn(r'<rect class="s s0"[^>]*/>', rocket, source.read_text())
    if count != 1:
        raise ValueError("Missing snake head")
    svg = re.sub(r'<rect class="s s\d+"[^>]*/>', "", svg)
    source.with_name(source.name.replace("snake", "rocket")).write_text(svg)
