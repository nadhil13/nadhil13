"""Builds the link buttons in assets/. Run: python source/buttons.py"""
import os
from glyphs import text, width

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
ITEMS = [('portfolio', 'Portfolio', '#E8392B', 1), ('portfolio-3d', '3D Portfolio', '#2F5BEA', 0), ('cv', 'Download CV', '#1F9D55', 0),
         ('linkedin', 'LinkedIn', '#F0459A', 0), ('email', 'Email me', '#FFD54A', 0)]
for i, (file, label, color, solid) in enumerate(ITEMS):
    w = width(label, 'mid', 16) + 44
    fg, bg = ('#fff', '#111') if solid else ('#111', '#fff')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w+12:.0f}" height="60" viewBox="0 0 {w+12:.1f} 60" role="img" aria-label="{label}">'
           f'<style>.b{{animation:b 7s cubic-bezier(.3,1.5,.5,1) {i*.18+1:.2f}s infinite}}@keyframes b{{0%,12%,100%{{transform:none}}4%{{transform:translate(4px,4px)}}8%{{transform:translate(-1px,-3px)}}}}@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}</style>'
           f'<rect x="7" y="13" width="{w:.1f}" height="42" fill="{color}"/><g class="b"><rect x="2" y="7" width="{w:.1f}" height="42" fill="{bg}" stroke="#111" stroke-width="2"/>'
           + text(label, 'mid', 16, 2 + w / 2, 34, fg, 'middle') + '</g></svg>')
    open(f'{OUT}/btn-{file}.svg', 'w').write(svg)
