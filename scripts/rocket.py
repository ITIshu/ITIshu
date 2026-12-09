from pathlib import Path
import re
import sys

# Reuse the daily calendar and its animated head path.
folder = Path(sys.argv[1])
rocket = """<g class="s s0"><g shape-rendering="crispEdges">
<path fill="#273451" d="M2 5h4V3h6v2h4v2h3v3h-3v2h-4v2H6v-2H2z"/>
<path fill="#df5959" d="M4 5V1h4v2h3v2zm0 7v4h4v-2h3v-2z"/>
<path fill="#d9eef4" d="M4 6h9v1h3v2h-3v2H4z"/><path fill="#379ab7" d="M9 6h3v3H9z"/>
<path fill="#fa883e" d="M2 6h-4v1h-4v2h4v2h4z"/><path fill="#fff09b" d="M2 7h-5v2h5z"/>
<g transform="translate(26 3)"><path fill="#56445d" d="M2 0h5v2h3v5H8v3H3V8H0V3h2z"/><path fill="#b89698" d="M2 2h5v2H4v2H1V3h1z"/><path fill="#806876" d="M6 5h2v2H6z"/>
<path fill="none" stroke="#ea674e" d="M-3 2v-5h5m6 0h5v5m0 6v5H8m-6 0h-5V8"><animate attributeName="opacity" values="1;.4;1" dur="1.6s" repeatCount="indefinite"/></path></g></g></g>"""
for source in folder.glob("github-contribution-grid-snake*.svg"):
    svg, count = re.subn(r'<rect class="s s0"[^>]*/>', rocket, source.read_text())
    if count != 1:
        raise ValueError("Missing snake head")
    svg = re.sub(r'<rect class="s s\d+"[^>]*/>', "", svg)
    source.with_name(source.name.replace("snake", "rocket")).write_text(svg)

