"""Builds assets/hero.svg and assets/hero-mobile.svg. Run: python source/hero.py PATH_TO_PHOTOS"""
import base64, io, math, os, sys
from PIL import Image
from glyphs import text, path, width, wrap

INK, PAPER, WHITE = '#111111', '#F1F0EC', '#FFFFFF'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
ROLES = [
    ('swe', 'Engineering', 'Software Engineer', '#E8392B', 'Built PERFORMA ITPLN, a KPI platform for 22 university work units with 71 automated tests.'),
    ('data', 'Data & AI', 'Data & AI Enthusiast', '#1F9D55', 'Built GridForecast: two scikit-learn models that project electricity demand from simulated data.'),
    ('qa', 'Quality', 'Software QA', '#F0459A', 'Tested 77 accounts and 375 test documents in SIPETRI, a campus reporting system.'),
    ('pba', 'Product', 'Product & Business Analyst', '#2F5BEA', 'Turned KPI files into one workflow: 29 indicators, 4 Balanced Scorecard perspectives.'),
]
FACTS = ['1st Place, National Engineering Olympiad 2024', 'Official PLN Award 2026', 'Google Student Ambassador, Class of 2025',
         '2nd Place, National Mathematics Olympiad 2024', 'Software Quality Lab Assistant since 2024']
STEP = 4.5
T = STEP * len(ROLES)


def photo(name, h):
    im = Image.open(f'{sys.argv[1]}/{name}.webp').convert('RGBA')
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=80, method=6)
    return im.width / im.height, 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def star(x, y, r, fill, cls='', style=''):
    return f'<g transform="translate({x} {y})"><path class="{cls}" style="{style}" d="M0 {-r}Q{r*.14:.1f} {-r*.14:.1f} {r} 0Q{r*.14:.1f} {r*.14:.1f} 0 {r}Q{-r*.14:.1f} {r*.14:.1f} {-r} 0Q{-r*.14:.1f} {-r*.14:.1f} 0 {-r}Z" fill="{fill}"/></g>'


def scallop(r, n=26, d=.045):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n
        q = r * (1 + (d if i % 2 else -d))
        pts.append(f'{q*math.cos(a):.1f} {q*math.sin(a):.1f}')
    return 'M' + 'L'.join(pts) + 'Z'


STYLE = f'''
.r{{opacity:0;animation:show {T}s linear infinite both}}
@keyframes show{{0%{{opacity:0}}2%,24.6%{{opacity:1}}26.6%,100%{{opacity:0}}}}
.f{{animation:fig {T}s cubic-bezier(.2,.8,.2,1) infinite both;transform-box:fill-box;transform-origin:50% 100%}}
@keyframes fig{{0%{{transform:translateX(150px) rotate(9deg) scale(.94);animation-timing-function:cubic-bezier(.16,1,.3,1)}}4.5%,23.6%{{transform:none;animation-timing-function:cubic-bezier(.6,0,.9,.4)}}26.6%,100%{{transform:translateX(-170px) rotate(-9deg) scale(.94)}}}}
.d{{animation:disc {T}s infinite both}}
@keyframes disc{{0%{{transform:scale(.55);animation-timing-function:cubic-bezier(.16,1.3,.4,1)}}5%,23.8%{{transform:scale(1);animation-timing-function:ease-in}}26.6%,100%{{transform:scale(.7)}}}}
.c{{animation:card {T}s infinite both}}
@keyframes card{{0%{{transform:translateY(26px);animation-timing-function:cubic-bezier(.16,1,.3,1)}}4%,24.4%{{transform:none;animation-timing-function:ease-in}}26.6%,100%{{transform:translateY(-14px)}}}}
.sway{{animation:sway 3.2s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}}
@keyframes sway{{from{{transform:rotate(-.8deg)}}to{{transform:rotate(.8deg) translateY(-3px)}}}}
.spin{{animation:spin 36s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}
.l{{animation:rise .9s cubic-bezier(.16,1.2,.3,1) both,wave 9s ease-in-out 3s infinite}}
@keyframes rise{{from{{transform:translateY(120px) rotate(7deg);opacity:0}}}}
@keyframes wave{{0%,9%,100%{{transform:none}}4.5%{{transform:translateY(-13px)}}}}
.bar{{animation:bar {STEP}s linear infinite}}@keyframes bar{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.tw{{animation:tw 3.4s ease-in-out infinite}}@keyframes tw{{0%,100%{{transform:scale(1) rotate(0)}}50%{{transform:scale(.45) rotate(90deg)}}}}
.tick{{animation:tick 34s linear infinite}}
.pen{{animation:pen 2.2s cubic-bezier(.5,0,.3,1) .7s both}}@keyframes pen{{from{{transform:scaleX(0)}}}}
.pulse{{animation:pulse 2s ease-out infinite}}@keyframes pulse{{from{{transform:scale(1);opacity:.55}}to{{transform:scale(3);opacity:0}}}}
.r0{{animation-delay:-.45s}}.r1{{animation-delay:{STEP-.45}s}}.r2{{animation-delay:{2*STEP-.45}s}}.r3{{animation-delay:{3*STEP-.45}s}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.r0{{opacity:1}}}}'''


def show(i, inner, more=''):
    return f'<g class="r r{i}"><g class="{more} r{i}" style="opacity:1">{inner}</g></g>' if more else f'<g class="r r{i}">{inner}</g>'


def build(W, H, mobile):
    strip = 58 if mobile else 50
    base = H - strip - (250 if mobile else 0)
    figh = 520 if mobile else 492
    cx = W / 2
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Muhammad Nadhil Arsy Al-Wafi: Software Engineer, Data and AI, Software QA, Product and Business Analyst">',
         f'<style>{STYLE}</style><defs>',
         f'<clipPath id="all"><rect width="{W}" height="{H}" rx="14"/></clipPath><clipPath id="stage"><rect width="{W}" height="{base}"/></clipPath>',
         f'<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{INK}" stroke-opacity=".07"/></pattern></defs>',
         f'<g clip-path="url(#all)"><rect width="{W}" height="{H}" fill="{PAPER}"/>']
    for i, r in enumerate(ROLES):
        o.append(show(i, f'<rect width="{W}" height="{H}" fill="{r[3]}" fill-opacity=".09"/>'))
    o.append(f'<rect width="{W}" height="{H}" fill="url(#grid)"/>')

    # top line
    pad = 32 if mobile else 44
    top = 46
    if mobile:
        o.append(text('INFORMATICS · GPA 3.81/4.00', 'mono', 19, pad, top, INK))
        label = 'AVAILABLE JAN 2027'
        size = 19
    else:
        o.append(text('FINAL-YEAR INFORMATICS ENGINEERING · GPA 3.81/4.00', 'mono', 16, pad, top, INK))
        label = 'AVAILABLE JAN 2027 · READY FOR JAKARTA'
        size = 16
    o.append(text(label, 'mono', size, W - pad, top, INK, 'end'))
    dx = W - pad - width(label, 'mono', size) - 18
    o.append(f'<g transform="translate({dx:.1f} {top - size*.34:.1f})"><circle r="6" fill="#1F9D55" class="pulse"/><circle r="6" fill="#1F9D55"/></g>')

    # big name
    word, span = 'NADHIL', W - 2 * pad
    size = 100 * span / width(word, 'wide', 100, -3)
    track = -3 * size / 100
    cap = size * .7
    y = top + 26 + cap
    x = pad
    disc_y = base - figh * .47
    o.append('<g>')
    for i, ch in enumerate(word):
        o.append(f'<g class="l" style="animation-delay:{i*.07:.2f}s,{3+i*.11:.2f}s"><path d="{path(ch, "wide", size, x, y)}" fill="{INK}"/></g>')
        x += width(ch, 'wide', size) + track
    o.append('</g>')

    # disc, figure
    o.append('<g clip-path="url(#stage)">')
    R = 225 if mobile else 205
    for i, r in enumerate(ROLES):
        spokes = ''.join(f'<path d="M0 0L{R*.93*math.cos(a):.0f} {R*.93*math.sin(a):.0f}"/>' for a in [math.pi * k / 6 for k in range(12)])
        o.append(f'<g transform="translate({cx} {disc_y})">' + show(i, f'<g class="spin"><path d="{scallop(R)}" fill="{r[3]}"/><g stroke="#fff" stroke-opacity=".5" stroke-width="2" fill="none">{spokes}<circle r="{R*.62:.0f}"/></g></g>', 'd') + '</g>')
    for i, r in enumerate(ROLES):
        ratio, src = photo(r[0], 860 if not mobile else 820)
        w = figh * ratio
        px = cx - w * {'swe': .5, 'data': .56, 'qa': .5, 'pba': .47}[r[0]]
        o.append(show(i, f'<g class="sway"><image href="{src}" x="{px:.1f}" y="{base - figh + 8}" width="{w:.1f}" height="{figh}"/></g>', 'f'))
    o.append('</g>')

    # stars
    spots = [(70, 330, 15), (660, 300, 20), (640, 560, 12), (58, 520, 11)] if mobile else [(420, 300, 16), (850, 262, 22), (1130, 300, 12), (806, 470, 11), (392, 470, 10)]
    for k, (sx, sy, sr) in enumerate(spots):
        o.append(star(sx, sy, sr, INK if k % 2 else '#E8392B', 'tw', f'animation-delay:-{k*.8:.1f}s'))

    # handwriting
    full = 'Muhammad Nadhil Arsy Al-Wafi'
    if not mobile:
        hs, hx, hy = 34, pad + 4, 326
        hw = width(full, 'hand', hs)
        o.append(f'<clipPath id="ink"><rect class="pen" style="transform-origin:{hx}px 0" x="{hx-4}" y="{hy-40}" width="{hw+10:.0f}" height="60"/></clipPath>')
        o.append(f'<g transform="rotate(-3 {hx} {hy})"><g clip-path="url(#ink)">{text(full, "hand", hs, hx, hy, INK, extra=f'stroke="{PAPER}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')}</g></g>')

    # role card
    kx, ky, kw, kh = (pad, base + 14, W - 2 * pad - 8, 212) if mobile else (pad, 350, 340, 180)
    tsize, bsize = (32, 25) if mobile else (21, 17)
    for i, r in enumerate(ROLES):
        g = f'<rect x="{kx+8}" y="{ky+8}" width="{kw}" height="{kh}" fill="{r[3]}"/><rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/>'
        ix = kx + (24 if mobile else 20)
        iy = ky + (36 if mobile else 30)
        ms = 18 if mobile else 13
        g += text(r[1].upper(), 'mono', ms, ix, iy, '#555', track=1) + text(f'0{i+1}/04', 'mono', ms, kx + kw - 22, iy, '#555', 'end')
        ts = min(tsize, tsize * (kw - 44) / width(r[2], 'wide', tsize))
        iy += tsize * 1.36
        g += text(r[2], 'wide', ts, ix, iy, INK)
        iy += 5
        for line in wrap(r[4], 'sans', bsize, kw - 44):
            iy += bsize * 1.42
            g += text(line, 'sans', bsize, ix, iy, '#333')
        g += f'<rect class="bar" style="transform-origin:{kx+1}px 0" x="{kx+1}" y="{ky+kh-7}" width="{kw-2}" height="6" fill="{r[3]}"/>'
        o.append(show(i, g, 'c'))

    # role stickers
    if not mobile:
        for i, r in enumerate(ROLES):
            s = 14.5
            label = r[2]
            w = width(label, 'mid', s) + 66
            sx, sy = W - pad - w, 356 + i * 45
            tilt = [-1.6, 1.2, -1, 1.4][i]
            off = f'<rect x="{sx:.1f}" y="{sy}" width="{w:.1f}" height="35" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>' + text(f'0{i+1}', 'mono', 13, sx + 14, sy + 22.5, '#777') + text(label, 'mid', s, sx + 44, sy + 23, INK)
            on = f'<rect x="{sx+5:.1f}" y="{sy+5}" width="{w:.1f}" height="35" fill="{r[3]}"/><rect x="{sx:.1f}" y="{sy}" width="{w:.1f}" height="35" fill="{INK}"/>' + text(f'0{i+1}', 'mono', 13, sx + 14, sy + 22.5, '#ddd') + text(label, 'mid', s, sx + 44, sy + 23, WHITE)
            o.append(f'<g transform="rotate({tilt} {sx+w/2:.0f} {sy+17})">{off}{show(i, on)}</g>')

    # moving strip
    fs = 21 if mobile else 16
    sy = H - strip
    one, tx = '', 0
    for k, f in enumerate(FACTS):
        one += star(tx + 12, sy + strip / 2, 9, [r[3] for r in ROLES][k % 4])
        one += text(f.upper(), 'mono', fs, tx + 34, sy + strip / 2 + fs * .35, PAPER, track=.6)
        tx += 34 + width(f.upper(), 'mono', fs, .6) + 26
    o.append(f'<rect y="{sy}" width="{W}" height="{strip}" fill="{INK}"/><style>@keyframes tick{{to{{transform:translateX(-{tx:.1f}px)}}}}</style><defs><g id="t">{one}</g></defs><g class="tick"><use href="#t"/><use href="#t" x="{tx:.1f}"/></g>')
    o.append(f'</g><rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="13" fill="none" stroke="{INK}" stroke-width="3"/></svg>')
    name = 'hero-mobile.svg' if mobile else 'hero.svg'
    open(f'{OUT}/{name}', 'w').write(''.join(o))
    print(name, os.path.getsize(f'{OUT}/{name}') // 1024, 'KB')


os.makedirs(OUT, exist_ok=True)
build(1200, 600, False)
build(720, 960, True)
