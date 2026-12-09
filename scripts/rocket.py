"""Turn a contribution snake export into an arcade flight over the same calendar."""
from pathlib import Path
import math
import re
import sys
import xml.etree.ElementTree as ET

def render(source):
    svg = source.read_text()
    duration = re.search(r'animation:none (\d+)ms', svg)[1]
    motion = svg.split('@keyframes s0{', 1)[1].split('}.s0', 1)[0]
    stops = []
    for times, x, y in re.findall(r'([\d.,%]+)\{transform:translate\((-?\d+)px,(-?\d+)px\)', motion):
        stops.extend((float(t[:-1]), int(x), int(y)) for t in times.split(',') if t.endswith('%'))
    stops.sort()
    turns = []
    for (t,x,y), (_,nx,ny) in zip(stops, stops[1:]):
        if (x,y) != (nx,ny):
            turns.append(f'{t}%{{transform:rotate({math.degrees(math.atan2(ny-y,nx-x)):.0f}deg)}}')
    cells = re.findall(r'<rect class="c (c\w+)" x="(\d+)" y="(\d+)"', svg)
    targets = []
    css = []
    for name,x,y in cells[::9]:
        hit = float(re.search(r'@keyframes '+name+r'\{([\d.]+)%', svg)[1])
        css.append(f'@keyframes hit{name}{{0%,{hit}%{{opacity:1}}{hit+.02}%,100%{{opacity:0}}}}')
        targets.append(f'<g transform="translate({x} {y})" style="animation:hit{name} {duration}ms linear infinite"><use href="#rock"/></g>')
    palette = '#0b1425' if 'dark' in source.name else '#152138'
    scene = f'<rect x="-20" y="-46" width="888" height="212" rx="13" fill="{palette}"/>'
    scene += '<g fill="#96aec6" opacity=".6">' + ''.join(f'<circle cx="{(i*173)%854}" cy="{(i*43)%136-22}" r=".8"/>' for i in range(57)) + '</g>'
    scene += '<defs><g id="rock" shape-rendering="crispEdges"><path fill="#29243b" stroke="#ffe1a7" d="M2 1h5v1h3v3h1v4H8v2H3V9H1V4h1z"/><path fill="#bb866a" d="M3 3h4v2H5v2H2V5h1z"/><path fill="#805965" d="M7 6h2v2H7z"/></g></defs>'
    css += ['.c{stroke:#53728c;stroke-width:.35;--ce:#27394c}', '@keyframes turn{'+''.join(turns)+'}',f'.ship{{animation:turn {duration}ms step-end infinite}}','@media(prefers-reduced-motion:reduce){svg *{animation-play-state:paused!important}}']
    ship = """<g class="s s0"><g transform="translate(8 8)"><g class="ship" stroke-linejoin="round">
<path fill="#58dff6" d="M-8-2l-13 2 13 3z"><animate attributeName="opacity" values=".4;1;.4" dur=".24s" repeatCount="indefinite"/></path>
<path fill="#fff7c0" d="M-7-1l-9 1 9 2z"/>
<path fill="#f27053" stroke="#19283a" d="M-7-3l-4-7 7 2 5 6zm0 6l-4 7 7-2 5-6z"/>
<path fill="#e6f0e8" stroke="#142a40" d="M-9-3l10-2 7 2 6 3-6 3-7 2-10-2z"/>
<path fill="#2486a4" d="M0-3h4l4 3H0z"/><path fill="#ef7958" d="M8-2l6 2-6 2z"/>
</g></g></g>"""
    svg = svg.replace('-16 -32 880 192','-20 -46 888 212').replace('</style>', ''.join(css)+'</style>'+scene,1)
    svg = re.sub(r'<rect class="s s0"[^>]*/>', ''.join(targets)+ship, svg)
    svg = re.sub(r'<rect class="s s\d+"[^>]*/>', '', svg)
    ET.fromstring(svg)
    source.with_name(source.name.replace('snake','rocket')).write_text(svg)

for file in Path(sys.argv[1]).glob('github-contribution-grid-snake*.svg'):
    render(file)

