"""Turns text into SVG paths, so every viewer sees the same fonts. Needs: fonttools, brotli."""
import os
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {'wide': ('unbounded', 900), 'mid': ('unbounded', 700), 'hand': ('caveat', 700),
         'mono': ('jetbrains-mono', 700), 'sans': ('plus-jakarta-sans', 600), 'bold': ('plus-jakarta-sans', 700)}


@lru_cache(None)
def font(name):
    file, weight = FILES[name]
    f = instantiateVariableFont(TTFont(f'{HERE}/fonts/{file}.woff2'), {'wght': weight})
    return f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm


def width(s, name, size, track=0):
    _, gs, cmap, upm = font(name)
    return sum(gs[cmap[ord(c)]].width for c in s) * size / upm + track * max(len(s) - 1, 0)


def path(s, name, size, x=0, y=0, anchor='start', track=0):
    _, gs, cmap, upm = font(name)
    k = size / upm
    w = width(s, name, size, track)
    x -= {'start': 0, 'middle': w / 2, 'end': w}[anchor]
    pen = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    for c in s:
        g = gs[cmap[ord(c)]]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k + track
    return pen.getCommands()


def text(s, name, size, x, y, fill='#111', anchor='start', track=0, extra=''):
    return f'<path d="{path(s, name, size, x, y, anchor, track)}" fill="{fill}" {extra}/>'


def wrap(s, name, size, limit):
    lines, cur = [], ''
    for word in s.split():
        t = (cur + ' ' + word).strip()
        if cur and width(t, name, size) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]
