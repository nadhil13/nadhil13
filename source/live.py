"""Draws the live GitHub card from the GitHub API. Run by .github/workflows/live.yml on a schedule that GitHub may delay.
If any request fails the script stops, so the last correct card stays online."""
import datetime as dt, json, os, sys, urllib.request
from glyphs import text, width

INK, PAPER, MUTE = '#111111', '#F1F0EC', '#A9A79F'
LEVEL = {'NONE': '#2A2A28', 'FIRST_QUARTILE': '#6B211B', 'SECOND_QUARTILE': '#A32C22', 'THIRD_QUARTILE': '#E8392B', 'FOURTH_QUARTILE': '#FFB3A8'}
COLORS = ['#E8392B', '#2F5BEA', '#1F9D55', '#F0459A', '#FFD54A', '#7A786F']
USER = os.environ.get('GITHUB_REPOSITORY_OWNER', 'nadhil13')
WIB = dt.timezone(dt.timedelta(hours=7))
QUERY = '''query($u:String!){user(login:$u){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}
 repositories(privacy:PUBLIC,ownerAffiliations:OWNER,first:100,orderBy:{field:PUSHED_AT,direction:DESC}){totalCount
  nodes{name isFork pushedAt languages(first:12,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}'''


def fetch():
    req = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': QUERY, 'variables': {'u': USER}}).encode(),
                                 {'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN'], 'User-Agent': USER})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    if d.get('errors'):
        sys.exit(d['errors'])
    return d['data']['user']


def day(s):
    return dt.date.fromisoformat(s[:10])


def nice(d):
    return f'{d.day} {d:%b %Y}'


STYLE = '''.k{animation:k 11s ease-in-out infinite both}@keyframes k{0%{opacity:0;transform:scale(.2)}4%,100%{opacity:1;transform:none}50%{opacity:1;transform:none}54%{opacity:.55;transform:scale(.72)}58%{opacity:1;transform:none}}
.k path,.k rect{transform-box:fill-box}
.pulse{animation:pulse 2s ease-out infinite}@keyframes pulse{from{transform:scale(1);opacity:.6}to{transform:scale(3.2);opacity:0}}
.up{animation:up .8s cubic-bezier(.16,1,.3,1) both}@keyframes up{from{opacity:0;transform:translateY(24px)}}
.g{animation:g 1.4s cubic-bezier(.16,1,.3,1) .5s both}@keyframes g{from{transform:scaleX(0)}}
.scan{animation:scan 7s cubic-bezier(.5,0,.5,1) infinite}@keyframes scan{0%{transform:translateX(-160px)}60%,100%{transform:translateX(1400px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''


def draw(u, now, mobile):
    cal = u['contributionsCollection']['contributionCalendar']
    weeks = cal['weeks']
    days = [d for w in weeks for d in w['contributionDays']]
    last30 = sum(d['contributionCount'] for d in days[-30:])
    best = max(days, key=lambda d: d['contributionCount'])
    active = sum(d['contributionCount'] > 0 for d in days)
    W, H, pad = (720, 975, 32) if mobile else (1200, 590, 44)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub activity of {USER}: {cal["totalContributions"]} contributions in the last year, {u["repositories"]["totalCount"]} public repositories">',
         f'<style>{STYLE}</style><clipPath id="a"><rect width="{W}" height="{H}" rx="14"/></clipPath><linearGradient id="s"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>',
         f'<g clip-path="url(#a)"><rect width="{W}" height="{H}" fill="{INK}"/>']
    ms = 18 if mobile else 15
    o.append(f'<g transform="translate({pad+7} 45)"><circle r="6.5" fill="#E8392B" class="pulse"/><circle r="6.5" fill="#E8392B"/></g>')
    o.append(text('LIVE FROM GITHUB', 'mono', ms, pad + 26, 50, PAPER, track=1))
    stamp = f'UPDATED {now.day} {now:%b %H:%M} WIB'.upper()
    o.append(text(stamp, 'mono', ms, W - pad, 50, MUTE, 'end'))

    # numbers
    nums = [(cal['totalContributions'], 'contributions, last 12 months'), (last30, 'in the last 30 days'),
            (active, 'active days, last 12 months'), (u['repositories']['totalCount'], 'public repositories')]
    cols = 2 if mobile else 4
    cw = (W - 2 * pad) / cols
    ns, ls = (64, 20) if mobile else (62, 15.5)
    for i, (n, label) in enumerate(nums):
        x, y = pad + (i % cols) * cw, (136 if mobile else 132) + (i // cols) * 124
        if mobile:
            label = label.replace(', last 12 months', ', 12 months')
        o.append(f'<g class="up" style="animation-delay:{i*.1:.1f}s">' + text(f'{n:,}', 'wide', ns, x - 3, y, PAPER, track=-1.5) + text(label, 'sans', ls, x, y + (34 if mobile else 30), MUTE) + '</g>')

    # calendar
    show = weeks[-27:] if mobile else weeks[-53:]
    top = 366 if mobile else 226
    cell = (W - 2 * pad + 4) / len(show)
    size = cell - 4
    seen = None
    for wi, w in enumerate(show):
        x = pad + wi * cell
        first = day(w['contributionDays'][0]['date'])
        if first.month != seen and wi < len(show) - 2 and first.day <= 7:
            o.append(text(f'{first:%b}'.upper(), 'mono', 16 if mobile else 12.5, x, top - 10, MUTE))
            seen = first.month
        cells = ''
        for d in w['contributionDays']:
            row = (day(d['date']).weekday() + 1) % 7
            cells += f'<rect x="{x:.1f}" y="{top + row*cell:.1f}" width="{size:.1f}" height="{size:.1f}" rx="2.5" fill="{LEVEL[d["contributionLevel"]]}"/>'
        o.append(f'<g class="k" style="animation-delay:{wi*.045:.2f}s;transform-origin:{x+size/2:.0f}px {top+3.5*cell:.0f}px">{cells}</g>')
    end = top + 7 * cell
    o.append(f'<rect class="scan" y="{top-4}" width="150" height="{7*cell+4:.0f}" fill="url(#s)"/>')
    note = f'Best day: {best["contributionCount"]} contributions on {nice(day(best["date"]))}'
    o.append(text(note, 'sans', 20 if mobile else 15.5, pad, end + (30 if mobile else 24), MUTE))

    # languages, measured by code size in own public repositories
    size_by = {}
    for r in u['repositories']['nodes']:
        if r['isFork']:
            continue
        for e in r['languages']['edges']:
            if e['node']['name'] != 'Jupyter Notebook':
                size_by[e['node']['name']] = size_by.get(e['node']['name'], 0) + e['size']
    total = sum(size_by.values()) or 1
    rank = sorted(size_by.items(), key=lambda kv: -kv[1])
    langs = rank[:5] + ([('Other', sum(v for _, v in rank[5:]))] if len(rank) > 5 else [])
    ly = end + (84 if mobile else 78)
    lw = W - 2 * pad if mobile else 640
    ts = 20 if mobile else 15.5
    o.append(text('LANGUAGES BY CODE SIZE', 'mono', 17 if mobile else 13.5, pad, ly, PAPER, track=1))
    x = pad
    bar = ''
    for (name, v), c in zip(langs, COLORS):
        w = lw * v / total
        bar += f'<rect x="{x:.1f}" y="{ly+16}" width="{max(w-3,1):.1f}" height="16" fill="{c}"/>'
        x += w
    o.append(f'<g class="g" style="transform-origin:{pad}px 0">{bar}</g>')
    x, y = pad, ly + 62
    for (name, v), c in zip(langs, COLORS):
        label = f'{name} {100*v/total:.1f}%'
        w = width(label, 'sans', ts) + 42
        if x + w > pad + lw + 20:
            x, y = pad, y + (34 if mobile else 27)
        o.append(f'<rect x="{x:.1f}" y="{y-11:.1f}" width="11" height="11" fill="{c}"/>' + text(label, 'sans', ts, x + 18, y, PAPER))
        x += w

    # newest pushes
    fresh = [r for r in u['repositories']['nodes'] if r['name'] != USER][:3]
    px, py = (pad, y + 62) if mobile else (W - pad - 390, ly)
    o.append(text('LATEST PUSHES', 'mono', 17 if mobile else 13.5, px, py, PAPER, track=1))
    for i, r in enumerate(fresh):
        when = dt.datetime.fromisoformat(r['pushedAt'].replace('Z', '+00:00')).astimezone(WIB)
        yy = py + (40 if mobile else 33) + i * (38 if mobile else 29)
        name = r['name'] if len(r['name']) < 27 else r['name'][:25] + '..'
        o.append(f'<g class="up" style="animation-delay:{.5+i*.12:.2f}s">' + text(name, 'bold', ts + 1, px, yy, PAPER) + text(nice(when), 'sans', ts, W - pad, yy, MUTE, 'end') + '</g>')
    o.append(f'</g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="#3A3A37" stroke-width="2"/></svg>')
    return ''.join(o)


if __name__ == '__main__':
    out = sys.argv[1]
    user = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else fetch()
    os.makedirs(out, exist_ok=True)
    now = dt.datetime.now(WIB)
    for name, mobile in (('live.svg', False), ('live-mobile.svg', True)):
        open(f'{out}/{name}', 'w').write(draw(user, now, mobile))
    print(user['contributionsCollection']['contributionCalendar']['totalContributions'], 'contributions,', user['repositories']['totalCount'], 'repositories')
