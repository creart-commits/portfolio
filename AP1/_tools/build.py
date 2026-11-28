"""Build AP1: python3 _tools/build.py (run from AP1). Generates every page from data.py + art.py.
Pages: home, work index, 3 category pages, photography, 20 case studies, me, SOS (contact), 404."""
import os, html, math, random
from art import ridge_points, ridge_path, ridge_line, contour_svg, contours, _fmt
import data
from data import P, CATS, STAGE_KEYS, STAGE_COPY, PROCESS, CAREER, STACK, APPROACH, SUMMIT, VILLAGE, PUNE, HOME_WEATHER, S, CLIMB, GRADE_TEXT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
YEAR = 2026
PAGES = []

PEAK = '<svg class="peak" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M2 20 L9.5 7 L13 12.5 L15.5 9 L22 20 Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M7.6 10.3 L9.5 12 L11.2 10.4" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/></svg>'
SUN = '<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M18.7 5.3l-1.6 1.6M6.9 17.1l-1.6 1.6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M19.5 14.6A7.8 7.8 0 0 1 9.4 4.5a7.8 7.8 0 1 0 10.1 10.1Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>'
ARROW = '<svg class="i-arrow" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3 8h9.5M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DOWN = '<svg class="i-down" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M8 3v9.5M4 8.5l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
UP = '<svg class="i-up" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M8 13V3.5M4 7.5l4-4 4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

NAV = [('work', 'work', 'work/', S - 100, 'All work'), ('product', 'product', 'product-design/', CATS['product']['elev'], 'Product Design'),
       ('web', 'websites', 'web-design/', CATS['web']['elev'], 'Websites'), ('ecom', 'ecom', 'amazon-ecom/', CATS['ecom']['elev'], 'Amazon/Ecom'),
       ('me', 'me', 'me/', 0, 'Me')]
GRID = '<svg class="i-grid" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M2.5 2.5h4.5v4.5H2.5zM9 2.5h4.5v4.5H9zM2.5 9h4.5v4.5H2.5zM9 9h4.5v4.5H9z" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>'



def m(n):
    return f'{n:,} ft'


def by_slug(s):
    return next(p for p in P if p['slug'] == s)


def to(name, elev):
    return f' data-to-name="{E(name)}" data-to-elev="{elev}"'


# ------------------------------------------------------------------------------------- art
def pine_clusters(pts, seed, count=28, min_h=8, max_h=22):
    rnd = random.Random(seed)
    trees = []
    n_pts = len(pts)
    step = max(1, n_pts // count)
    for i in range(step // 2, n_pts - step // 2, step):
        x, y = pts[i]
        h = rnd.uniform(min_h, max_h)
        w = h * 0.44
        trees.append(f'M{x - w/2:.1f},{y:.1f} L{x:.1f},{y - h:.1f} L{x + w/2:.1f},{y:.1f} Z')
    return ''.join(trees)


def mountain_trail():
    d = ("M1140,160 C1090,190 1010,215 970,235 "
         "C920,260 900,270 935,290 "
         "C970,310 1060,330 1015,360 "
         "C970,390 820,405 750,440 "
         "C680,475 620,490 480,535")
    return (f'<g class="expedition-trail" aria-hidden="true">'
            f'<path class="trail-glow" d="{d}"/>'
            f'<path class="trail-line" d="{d}"/>'
            f'<circle class="trail-pt" cx="1140" cy="160" r="3.5"/>'
            f'<circle class="trail-pt" cx="935" cy="290" r="2.5"/>'
            f'<circle class="trail-pt" cx="1015" cy="360" r="2.5"/>'
            f'<circle class="trail-pt" cx="750" cy="440" r="2.5"/>'
            f'<text class="trail-label mono" x="1152" y="164">summit trail &middot; 10,000 ft</text>'
            f'</g>')


def ridges(seeds, W=1600, H=560, sun=None, mist=(1, 3), cls='range', rim=True):
    """Layered ridgelines far->near. Each layer is wider than the viewBox so it can drift sideways."""
    out = []
    n_layers = len(seeds)
    for n, (seed, base, amp, rough) in enumerate(seeds):
        pts = [(x - 120, y) for x, y in ridge_points(seed, W + 240, base, amp, rough)]
        trees = ''
        if n == 2:  # Ridge 3: sub-alpine pine ridge
            trees = f'<path class="ridge-trees ridge-trees--pine" d="{pine_clusters(pts, seed + 101, count=24, min_h=8, max_h=16)}"/>'
        elif n == 3:  # Ridge 4: mountain jungle forest canopy
            trees = f'<path class="ridge-trees ridge-trees--jungle" d="{pine_clusters(pts, seed + 202, count=36, min_h=10, max_h=22)}"/>'
        rimp = f'<path class="rim rim--ice" d="{ridge_line(pts)}"/>' if (rim and n == 0) else ''
        d = 'M-120,%d ' % (H + 300) + ' '.join('L%s,%s' % (_fmt(x), _fmt(y)) for x, y in pts) + ' L%s,%d Z' % (_fmt(pts[-1][0]), H + 300)
        out.append(f'<g class="ridge ridge-{n + 1}" data-ridge="{n + 1}" data-depth="{(n + 1) / n_layers:.2f}"><path d="{d}"/>{trees}{rimp}</g>')
        if n in mist:
            y = base - amp * 0.35
            out.append(f'<g class="ridge-mist" data-mist="{n}"><rect x="-300" y="{y:.0f}" width="2200" height="{amp * 0.9 + 40:.0f}" fill="url(#mistg)"/></g>')
    sun_svg = ''
    if sun:
        sx, sy, sr = sun
        sun_svg = (f'<g class="sun" data-sun><circle class="sun-glow" cx="{sx}" cy="{sy}" r="{sr * 4}" fill="url(#sung)"/>'
                   f'<circle class="sun-disc" cx="{sx}" cy="{sy}" r="{sr}"/></g>')
    trail_svg = ''
    defs = ('<defs><linearGradient id="mistg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--mist)" stop-opacity="0"/>'
            '<stop offset=".55" style="stop-color:var(--mist)" stop-opacity="1"/><stop offset="1" style="stop-color:var(--mist)" stop-opacity="0"/></linearGradient>'
            '<radialGradient id="sung"><stop offset="0" style="stop-color:var(--sun)" stop-opacity=".45"/><stop offset="1" style="stop-color:var(--sun)" stop-opacity="0"/></radialGradient></defs>')
    return (f'<svg class="{cls}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">'
            + defs + sun_svg + trail_svg + ''.join(out) + '</svg>')


def stars(seed=5, n=110, W=1600, H=700):
    rnd = random.Random(seed)
    c = []
    for i in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H) ** 1.18 / H ** 0.18
        r = rnd.choice([0.6, 0.8, 0.9, 1.1, 1.3, 1.7])
        tw = ' class="tw" style="animation-delay:%.1fs"' % rnd.uniform(0, 6) if i % 3 == 0 else ''
        c.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}"{tw}/>')
    return f'<svg class="stars" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMin slice" aria-hidden="true" focusable="false">{"".join(c)}</svg>'


HERO_SEEDS = [(7, 300, 230, 0.58), (19, 350, 190, 0.55), (31, 405, 150, 0.52), (47, 460, 105, 0.5), (59, 515, 60, 0.48)]


def cat_seeds(k):
    s = {'product': 101, 'web': 211, 'ecom': 307, 'photo': 401, 'about': 503, 'contact': 601, 'work': 701, '404': 809}[k]
    return [(s, 200, 170, 0.6), (s + 3, 250, 130, 0.55), (s + 7, 300, 90, 0.5), (s + 11, 345, 50, 0.48)]


def foot_ridge():
    pts = [(x - 120, y) for x, y in ridge_points(913, 1840, 120, 90, 0.55)]
    d = 'M-120,200 ' + ' '.join('L%s,%s' % (_fmt(x), _fmt(y)) for x, y in pts) + ' L1720,200 Z'
    return f'<svg class="foot-ridge" viewBox="0 0 1600 160" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="{d}"/></svg>'


VEIL_EDGE = ''


def veil():
    """Fog-wipe page transition: soft banks of fog roll up, the destination is named, then they clear."""
    return (f'<div class="veil" aria-hidden="true" data-veil><div class="veil-fog veil-fog--a"></div><div class="veil-fog veil-fog--b"></div>'
            f'<div class="veil-body"><div class="veil-topo">{contour_svg(77, 1600, 900, 1050, 420, rings=22, cls="topo")}</div>'
            f'<p class="veil-label mono"><span data-veil-verb></span> <b data-veil-to></b> <span data-veil-elev></span></p></div></div>')


def cairn(n=3, label=None, seed=1):
    """Stacked stones as a section divider / progress mark. n stones, widest at the bottom."""
    rnd = random.Random(seed * 7 + n)
    stones, y = '', 58
    for i in range(n):
        w = 30 - i * (18 / max(n, 1)) + rnd.uniform(-2, 2)
        h = 9 - i * 0.8 + rnd.uniform(-0.6, 0.6)
        cx = 32 + rnd.uniform(-2.5, 2.5)
        y -= h
        stones += f'<ellipse cx="{cx:.1f}" cy="{y + h / 2:.1f}" rx="{w / 2:.1f}" ry="{h / 2:.1f}"/>'
        y -= 0.6
    lab = f'<span class="cairn-l mono">{label}</span>' if label else ''
    return (f'<div class="cairn" aria-hidden="true"><span class="cairn-rule"></span><svg class="cairn-s" viewBox="0 0 64 60" focusable="false">{stones}</svg>'
            f'{lab}<span class="cairn-rule"></span></div>')


def spot(ft, extra=''):
    """Map-style spot height, kept quiet."""
    return f'<span class="spot mono" aria-hidden="true"><i></i>{ft:,}{extra}</span>'


def topo_field():
    """Site-wide contour field (Full climb only). Two seeds with identical path structure so GSAP can morph
    between them; labels on index contours read like map contour numbers."""
    W, H, cx, cy, rings = 1600, 1000, 1000, 380, 18
    a = contours(901, W, H, cx, cy, rings=rings, samples=72)
    b = contours(947, W, H, cx + 60, cy + 140, rings=rings, samples=72)
    paths = ''.join(f'<path class="{"c-index" if ix else "c-line"}" d="{da}" data-morph="{db}"/>' for (da, ix), (db, _) in zip(a, b))
    nums = ''.join(f'<text x="{cx + 40 + i * 52}" y="{cy - 30 - i * 26}">{S - i * 1000:,}</text>' for i in range(1, 6))
    return (f'<div class="topo-field" aria-hidden="true" data-topo><svg class="topo" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" focusable="false">'
            f'<g fill="none">{paths}</g><g class="topo-num">{nums}</g></svg></div>')


def seeds_for(cls):
    if cls == 'home':
        return HERO_SEEDS
    for k in ['product', 'web', 'ecom', 'photo', 'about', 'contact', 'work', '404']:
        if k in cls:
            return cat_seeds(k)
    return HERO_SEEDS


def mountain_world(seeds=HERO_SEEDS, sun=True):
    """Global, persistent mountain backdrop that stays fixed across the entire scroll descent.
    Never scrolls off-screen; stays visible in the background for all sections and all pages."""
    sun_data = (1130, 250, 46) if sun else None
    return (
        '<div class="mountain-world" aria-hidden="true" data-mountain-world>'
        '<div class="mw-sky"></div>'
        f'{stars(seed=5, n=120, H=700)}'
        '<div class="mw-atmos">'
        '<div class="atmos-hi"></div>'
        '<div class="atmos-jungle"></div>'
        '<div class="atmos-lo" data-atmos-lo></div>'
        '<div class="atmos-fog" data-atmos-fog></div>'
        '</div>'
        f'<div class="mw-range-wrap" data-mw-range>{ridges(seeds, sun=sun_data, cls="range range--world")}</div>'
        f'{topo_field()}'
        '</div>'
    )


# ---------------------------------------------------------------------------------- chrome
def head(title, desc, root, cls, elev, floor=0):
    PAGES.append(None)
    has_sun = (cls == 'home' or 'photo' in cls or 'about' in cls)
    return f'''<!doctype html>
<html lang="en" data-theme="dark" data-view="full">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="dark light">
<script>(function(){{var d=document.documentElement,h=new Date().getHours(),rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
d.dataset.hour=h>=5&&h<8?'dawn':h>=8&&h<17?'day':h>=17&&h<20?'dusk':'night';
try{{var t=localStorage.getItem('pine-theme');
d.dataset.theme=(t==='light')?'light':'dark';
var v=localStorage.getItem('pine-view'),c=navigator.connection||{{}};
if(v!=='full'&&v!=='quick'){{v=(rm||c.saveData||/(^|-)2g$/.test(c.effectiveType||''))?'quick':'full';d.dataset.viewAuto='1'}}
d.dataset.view=v;
if(v==='full'&&!rm){{if(sessionStorage.getItem('pine-veil')==='1')d.classList.add('is-arriving');
if({"1" if cls == "home" else "0"}&&!sessionStorage.getItem('pine-pre'))d.classList.add('is-preloading')}}
if(sessionStorage.getItem('pine-wipe')&&!rm)d.classList.add('is-wiped');
sessionStorage.removeItem('pine-veil');sessionStorage.removeItem('pine-wipe')}}catch(e){{}}}})()</script>
<link rel="preload" href="{root}assets/fonts/BigShouldersDisplay-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/SchibstedGrotesk-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}css/site.css?v=22">
</head>
<body class="{cls}" data-page-elev="{elev if elev is not None else ''}" data-summit="{S}">
{mountain_world(seeds_for(cls), sun=has_sun)}
'''


def view_switch():
    return ('<div class="vsw" role="group" aria-label="View">'
            f'<button type="button" class="vsw-b" data-view-set="full" aria-pressed="true">{PEAK}<span>Full climb</span></button>'
            f'<button type="button" class="vsw-b" data-view-set="quick" aria-pressed="false">{GRID}<span>Quick view</span></button></div>')


def header(root, active, elev, label):
    links = ''.join(f'<li><a href="{root}{h}"{to(n, e)}{" aria-current=page" if k == active else ""}>{E(t)}</a></li>' for k, t, h, e, n in NAV)
    mlinks = ''.join(f'<li><a href="{root}{h}"{to(n, e)}{" aria-current=page" if k == active else ""} data-menu-link><span class="ml-t">{E(n)}</span><span class="ml-e mono">{m(e)}</span></a></li>'
                     for k, t, h, e, n in NAV + [('photo', 'Photo', 'photography-video/', 2000, 'Photography & Video'), ('contact', 'SOS', 'contact/', 0, 'SOS, say hello')])
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head" data-head>
  <div class="head-in">
    <a class="brand" href="{root}"{to(SUMMIT["name"], S)} aria-label="Ahad Uddin, home">{PEAK}<span class="brand-n">ahad uddin</span></a>
    <nav class="nav" aria-label="Main"><ul>{links}</ul></nav>
    <div class="head-tools">
      {view_switch()}
      <button class="icon-btn theme-btn" type="button" data-theme-toggle aria-label="Switch to Dawn">{SUN}{MOON}<span class="theme-l mono" data-theme-label>Night</span></button>
      <a class="btn btn--sm btn--solid head-cta" href="{root}contact/"{to("SOS", 0)}{" aria-current=page" if active == "contact" else ""} data-magnetic><span class="sos-dot" aria-hidden="true"></span>SOS</a>
      <button class="menu-btn" type="button" data-menu-open aria-expanded="false" aria-controls="menu">Menu</button>
    </div>
  </div>
</header>
<div class="menu-sheet" id="menu" hidden role="dialog" aria-modal="true" aria-label="Menu">
  <div class="menu-in">
    <div class="menu-top"><span class="mono menu-alt">Trail index</span><button class="menu-close" type="button" data-menu-close>Close</button></div>
    <nav aria-label="Mobile"><ul>{mlinks}</ul></nav>
    <div class="menu-tools"><button class="btn btn--ghost btn--sm" type="button" data-theme-toggle>Dawn / Night</button></div>
    <p class="menu-foot mono">24.33&deg; N, 93.70&deg; E &middot; Lamka &rarr; Pune</p>
  </div>
</div>
'''


def footer(root, floor=0, camp='Sea level'):
    camps = ''.join(f'<li><a href="{root}{c["path"]}/"{to(c["title"], c["elev"])}>{E(c["title"])}</a></li>' for c in CATS.values())
    return f'''<footer class="site-foot" data-elev="{floor}" data-camp="{E(camp)}">
  {foot_ridge()}
  <div class="foot-body">
    <div class="wrap">
      <div class="foot-sea">
        <p class="foot-k mono"><span data-alti-foot>{floor:,}</span> ft &middot; {E(camp)} &middot; end of the descent</p>
        <a class="foot-sos" href="{root}contact/"{to("SOS", 0)}><span class="sos-dot" aria-hidden="true"></span><span class="foot-sos-t">Send an SOS &middot; start a thread</span>{ARROW}</a>
        <a class="foot-photo" href="{root}photography-video/"{to("Photography & Video", 2000)}>Photography &amp; Video <span class="mono">field archive</span></a>
      </div>
      <div class="foot-cols">
        <div><p class="foot-h mono">Camps</p><ul>{camps}</ul></div>
        <div><p class="foot-h mono">Trail</p><ul><li><a href="{root}work/"{to("All work", S - 100)}>All work</a></li><li><a href="{root}me/"{to("Me", 0)}>Me</a></li><li><a href="{root}"{to(SUMMIT["name"], S)}>Back to {E(SUMMIT["name"])}</a></li></ul></div>
        <div><p class="foot-h mono">Elsewhere</p><ul><li><button type="button" class="link-btn" data-noop="LinkedIn">LinkedIn</button></li><li><button type="button" class="link-btn" data-noop="GitHub">GitHub</button></li><li><button type="button" class="link-btn" data-noop="Instagram">Instagram</button></li></ul></div>
      </div>
      <div class="foot-meta mono"><span>&copy; {YEAR} Ahad Uddin</span><span>24.33&deg; N, 93.70&deg; E &middot; Lamka, Manipur</span><span>{E(HOME_WEATHER)}</span><span data-clock>IST</span></div>
    </div>
  </div>
</footer>
<div class="toast" role="status" aria-live="polite" data-toast></div>
<canvas class="cursor-canvas" data-cursor-canvas aria-hidden="true"></canvas>
<div class="cursor" aria-hidden="true" data-cursor-el><div class="cursor-dot" data-cursor-dot></div><div class="cursor-ring" data-cursor-ring></div><span class="cursor-view mono" data-cursor-view>view</span></div>
<div class="headlamp" aria-hidden="true" data-headlamp></div>
<div class="peek" aria-hidden="true" data-peek><img alt="" data-peek-img></div>
{veil()}
<div class="wipe" aria-hidden="true" data-wipe><span class="wipe-l mono" data-wipe-l></span></div>
<div class="grain" aria-hidden="true"></div>
<script src="{root}js/vendor/gsap.min.js"></script>
<script src="{root}js/vendor/ScrollTrigger.min.js"></script>
<script src="{root}js/vendor/lenis.min.js"></script>
<script src="{root}js/site.js?v=22"></script>
</body>
</html>
'''


def alti():
    """The altimeter is the in-page nav: live height, unified floating capsule, camp notches.
    Full climb only; Quick view hides it."""
    marks = f'{PUNE["ft"]}|{PUNE["name"]};{VILLAGE["ft"]}|{VILLAGE["name"]};{S}|{SUMMIT["name"]}'
    return (f'<nav class="alti" aria-label="Altimeter, jump to a section" data-alti data-marks="{E(marks)}">'
            '<div class="alti-track" data-alti-bar>'
            '<div class="alti-rail"></div>'
            '<div class="alti-fill" data-alti-fill></div>'
            '<div class="alti-thumb" data-alti-thumb>'
            '<span class="alti-dot"></span>'
            f'<div class="alti-pill mono"><b data-alti-num>{S:,}</b><i>FT</i><span class="alti-pill-camp" data-alti-camp>{E(SUMMIT["name"])}</span></div>'
            '</div>'
            '<ol class="alti-ticks" data-alti-ticks></ol>'
            '</div>'
            '</nav>')


# Root-relative URLs everywhere, so any page (and 404.html served at a nested bad path) resolves
# its CSS, JS, fonts, images and links from the site root. Needs an HTTP server (Netlify, or _scratch/tools/serve404.py locally), not file://.
BASE = '/'


def write(rel, s):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s)


# ------------------------------------------------------------------------------- components
def img(root, src, alt, cls='', eager=False, pos=None):
    lazy = '' if eager else ' loading="lazy" decoding="async"'
    style = f' style="object-position:{pos}"' if pos else ''
    c = f' class="{cls}"' if cls else ''
    return f'<img src="{root}assets/{src}" alt="{E(alt)}"{c}{lazy}{style}>'


def cat_of(p):
    return CATS[p['cat']]


def status_chip(p):
    if not p.get('status'):
        return ''
    return f'<span class="status status--{p["status_key"]}"><span class="status-dot" aria-hidden="true"></span>{E(p["status"])}</span>'


def stat_html(stats, cls='stats'):
    out = ''
    for num, unit, label in stats:
        try:
            float(num)
            n = f'<span data-count="{num}">{num}</span>'
        except ValueError:
            n = E(num)
        out += f'<div class="stat"><p class="stat-n">{n}<span class="stat-u">{E(unit)}</span></p><p class="stat-l">{E(label)}</p></div>'
    return f'<div class="{cls}">{out}</div>'


def grade_line(p, long=False):
    g = p['grade']
    t = f' &middot; {GRADE_TEXT[g]}' if long else ''
    return f'Grade {g}{t} &middot; {E(p["grade_time"])}'


def shot_card(root, p, size='m', idx=None):
    """Large image-led project card on a calm surface."""
    num = f'<span class="pc-num mono">{idx:02d}</span>' if idx else ''
    shot = p['cover'].startswith('shots/')
    framecls = ' pc-media--shot' if shot else ''
    return (f'<a class="pc pc--{size}" href="{root}work/{p["slug"]}/"{to(p["title"], p["elev"])} data-cursor="view">'
            f'<div class="pc-media{framecls}" data-reveal><div class="pc-img">{img(root, p["cover"], p["title"] + ", " + p["kind"])}</div></div>'
            f'<div class="pc-meta">{num}<h3 class="pc-title">{E(p["title"])}</h3><p class="pc-kind">{E(p["kind"])}</p>'
            f'<p class="pc-elev mono">{m(p["elev"])}</p><p class="pc-grade mono">{grade_line(p)}</p></div></a>')


# ------------------------------------------------------------------------------------- home
def trail_map(root):
    """A contour map with a trail that descends through every project."""
    W, H = 1000, 1100
    n = len(P)
    pts = []
    for i in range(n):
        t = i / (n - 1)
        x = 500 + 330 * math.sin(t * math.pi * 3.1 + 0.3) * (0.75 + 0.25 * t)
        y = 90 + t * (H - 180)
        pts.append((x, y))
    d = 'M%s,%s' % (_fmt(pts[0][0]), _fmt(pts[0][1]))
    for i in range(n - 1):
        p0 = pts[i - 1] if i else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%s,%s %s,%s %s,%s' % tuple(_fmt(v) for v in (c1[0], c1[1], c2[0], c2[1], p2[0], p2[1]))
    wps = ''
    for i, ((x, y), p) in enumerate(zip(pts, P)):
        wps += (f'<g class="wp wp--{p["cat"]}" data-wp="{p["slug"]}" transform="translate({x:.0f} {y:.0f})">'
                f'<circle class="wp-ring" r="15"/><circle class="wp-dot" r="5"/>'
                f'<text class="wp-n" x="{24 if x < 500 else -24}" y="5" text-anchor="{"start" if x < 500 else "end"}">{i + 1:02d}</text></g>')
    topo = contour_svg(1201, W, H, 520, 120, rings=34, cls='topo topo--map')
    topo_inner = topo.split('>', 1)[1].rsplit('</svg>', 1)[0]
    return (f'<svg class="tmap" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">{topo_inner}'
            f'<path class="trail-under" d="{d}"/><path class="trail" d="{d}" data-trail/>{wps}'
            f'<text class="tmap-label" x="40" y="60">{E(SUMMIT["name"].upper())} {S:,} FT</text><text class="tmap-label" x="960" y="{H - 30}" text-anchor="end">SEA LEVEL 0 FT</text>'
            f'<text class="tmap-label tmap-brg" x="960" y="60" text-anchor="end">BRG 047&#176; &#183; N &#8593;</text></svg>')


def zone_head(root, n, key, extra=''):
    c = CATS[key]
    return (f'<div class="wrap zone-head"><p class="zone-k mono">Zone {n:02d} &middot; {c["camp"]} &middot; {m(c["elev"])}</p>'
            f'<div class="zone-row"><h2 class="sec-title display" id="z-{key}">{E(c["title"])}</h2>{spot(c["elev"] + 37)}</div>'
            f'<div class="zone-sub"><p class="zone-line">{E(c["line"])}</p>'
            f'<a class="btn btn--ghost btn--sm" href="{root}{c["path"]}/"{to(c["title"], c["elev"])} data-magnetic>Enter camp {ARROW}</a></div>{extra}</div>')


def quick_view_home(r):
    featured_slugs = ('content-localizer', 'r1', 'aplus-compliance-checker', 'khodoi')
    featured = [by_slug(s_) for s_ in featured_slugs]

    feat_cards = ''
    for p in featured:
        feat_cards += (
            f'<a class="qv2-proj" href="{r}work/{p["slug"]}/">'
            f'<div class="qv2-proj-img"><img src="{r}assets/{p["cover"]}" alt="{E(p["title"])}" loading="lazy" decoding="async">'
            f'<span class="qv2-proj-over" aria-hidden="true">View Case Study &#8599;</span></div>'
            f'<div class="qv2-proj-meta"><h3 class="qv2-proj-t">{E(p["title"])}</h3>'
            f'<p class="qv2-proj-d">{E(p["tagline"])}</p></div></a>'
        )

    def echo_line(text):
        t = E(text)
        return (
            f'<span class="qv2-echo-line">'
            f'<span class="qv2-echo-main">{t}</span>'
            f'<span class="qv2-echo-out _1" aria-hidden="true">{t}</span>'
            f'<span class="qv2-echo-out _2" aria-hidden="true">{t}</span>'
            f'<span class="qv2-echo-out _3" aria-hidden="true">{t}</span>'
            f'<span class="qv2-echo-out _4" aria-hidden="true">{t}</span>'
            f'</span>'
        )

    pill_arrow = '<span class="qv2-pill-ico" aria-hidden="true"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 11.5L11.5 4.5M6 4.5h5.5V10"/></svg></span>'

    return f'''<div class="qv-shell qv2" aria-label="Quick view portfolio">
  <!-- 1. Centered 3D-Echo Hero + Cutout Portrait -->
  <section class="qv2-hero">
    <div class="wrap qv2-hero-in">
      <h1 class="qv2-hero-title" aria-label="Designing AI tools for real work">
        {echo_line("DESIGNING")}
        {echo_line("AI TOOLS")}
        {echo_line("FOR REAL WORK")}
      </h1>
      <p class="qv2-hero-sub">Ahad Uddin &mdash; Design Engineer from Lamka, Manipur. Building AI workflows, Figma plugins, and internal tools that solve enterprise bottlenecks.</p>
      <div class="qv2-portrait-wrap">
        <svg class="qv2-cutout-bg" viewBox="0 0 420 420" aria-hidden="true" focusable="false">
          <polygon points="150,24 275,46 346,138 320,255 376,342 292,396 118,396 68,290 124,202 84,108" fill="#9b72f5"/>
          <polygon points="164,38 264,58 328,144 304,252 356,332 282,384 128,384 84,288 136,204 102,116" fill="none" stroke="#d9f94e" stroke-width="6" stroke-linejoin="round"/>
          <path d="M54 114 L18 82 M46 154 L8 150 M62 192 L24 214" stroke="#d9f94e" stroke-width="2.5" stroke-linecap="round"/>
          <path d="M352 104 L388 76 M366 144 L404 140" stroke="#d9f94e" stroke-width="2.5" stroke-linecap="round"/>
        </svg>
        <div class="qv2-portrait">
          <img src="{r}assets/images/ahad.jpg" alt="Ahad Uddin, Design Engineer" width="800" height="800" decoding="async">
        </div>
      </div>
    </div>
  </section>

  <!-- 2. Split Identity Intro -->
  <section class="qv2-about">
    <div class="wrap qv2-about-grid">
      <h2 class="qv2-about-h">I am a Design<br>Engineer</h2>
      <div class="qv2-about-copy">
        <p>Raised in Lamka, Manipur, I design and build the internal tools, AI copilots, and product interfaces that enterprise teams rely on when off-the-shelf software falls short.</p>
        <p>Across six years of graphic systems, brand worlds, and production React &amp; TypeScript, every build starts with the workflow bottleneck and ends in a calm, fast interface.</p>
      </div>
    </div>
  </section>

  <!-- 3. Featured Portfolio Collection (2x2 + Acid-Lime Pill) -->
  <section class="qv2-featured">
    <div class="wrap">
      <div class="qv2-sec-head">
        <span class="qv2-eyebrow">Featured Project Showcase</span>
        <h2 class="qv2-sec-t">Explore My Featured<br>Tools &amp; Systems</h2>
        <p class="qv2-sec-s">Selected AI workflows, Figma plugins, and brand systems shipped from architecture to live DOM.</p>
      </div>
      <div class="qv2-proj-grid">{feat_cards}</div>
      <div class="qv2-center-cta">
        <a class="qv2-pill" href="{r}work/">See All 20 {pill_arrow}</a>
      </div>
    </div>
  </section>

  <!-- 4. Checkerboard 3x2 Capabilities Bento Grid -->
  <section class="qv2-bento-sec">
    <div class="wrap">
      <div class="qv2-sec-head">
        <span class="qv2-eyebrow">Explore Further</span>
        <h2 class="qv2-sec-t">Unleash Team Velocity<br>With Custom Tooling</h2>
        <p class="qv2-sec-s">Six interlocking capabilities spanning AI automation, internal plugins, and high-converting commerce.</p>
      </div>
      <div class="qv2-bento-frame">
        <div class="qv2-bento">
          <div class="qv2-bcard qv2-bcard--text">
            <span class="qv2-bico qv2-bico--pink" aria-hidden="true">&#9670;</span>
            <h3>AI &amp; Figma Tooling</h3>
            <p>TypeScript plugins and translation pipelines that collapse days of manual artboard rebuilding into one pass.</p>
          </div>
          <a class="qv2-bcard qv2-bcard--media" href="{r}work/content-localizer/">
            <img src="{r}assets/shots/localizer-plugin.jpg" alt="Content Localizer Figma Plugin" loading="lazy" decoding="async">
          </a>
          <div class="qv2-bcard qv2-bcard--text">
            <span class="qv2-bico qv2-bico--lime" aria-hidden="true">&#9889;</span>
            <h3>Human-in-the-Loop AI</h3>
            <p>Copilots like R1 that audit campaign drift daily and wait for explicit operator approval before execution.</p>
          </div>
          <a class="qv2-bcard qv2-bcard--media" href="{r}work/khodoi/">
            <img src="{r}assets/shots/khodoi-cover.jpg" alt="Khodoi Brand Identity" loading="lazy" decoding="async">
          </a>
          <div class="qv2-bcard qv2-bcard--text">
            <span class="qv2-bico qv2-bico--violet" aria-hidden="true">&#9635;</span>
            <h3>Production Interfaces</h3>
            <p>Accessible React, Next.js, and GSAP front-ends engineered with 1:1 design-to-DOM parity.</p>
          </div>
          <a class="qv2-bcard qv2-bcard--media" href="{r}work/antawh/">
            <img src="{r}assets/shots/antawh-home.jpg" alt="Antawh Storefront" loading="lazy" decoding="async">
          </a>
        </div>
      </div>
    </div>
  </section>

  <!-- 5. Clean Accordion Disciplines -->
  <section class="qv2-acc-sec">
    <div class="wrap">
      <div class="qv2-acc-list">
        <details class="qv2-acc" open>
          <summary><span>AI &amp; Enterprise Tooling</span><i aria-hidden="true"></i></summary>
          <div class="qv2-acc-body">
            <p>Custom Figma plugins, browser-side compliance rule engines, and Claude-assisted copilots built to eliminate repetitive team bottlenecks.</p>
            <a href="{r}product-design/">Explore Product &amp; Tools &rarr;</a>
          </div>
        </details>
        <details class="qv2-acc">
          <summary><span>Brand Systems &amp; Web</span><i aria-hidden="true"></i></summary>
          <div class="qv2-acc-body">
            <p>Independent brand worlds (khodoi, antawh, moocnu) and six client web launches engineered for speed and clarity.</p>
            <a href="{r}web-design/">Explore Websites &rarr;</a>
          </div>
        </details>
        <details class="qv2-acc">
          <summary><span>Design Systems &amp; UI/UX</span><i aria-hidden="true"></i></summary>
          <div class="qv2-acc-body">
            <p>Tokenized Figma component libraries, responsive grids, and interactive prototypes built for zero handoff debt.</p>
            <a href="{r}me/">See Career &amp; Stack &rarr;</a>
          </div>
        </details>
        <details class="qv2-acc">
          <summary><span>Amazon A+ &amp; Storefronts</span><i aria-hidden="true"></i></summary>
          <div class="qv2-acc-body">
            <p>High-velocity marketplace storytelling and brand stores for Alpino, Foxtale, Lumos Learning, and DryGoods.</p>
            <a href="{r}amazon-ecom/">Explore eCommerce &rarr;</a>
          </div>
        </details>
      </div>
    </div>
  </section>

  <!-- 6. Closing CTA -->
  <section class="qv2-cta">
    <div class="wrap">
      <span class="qv2-eyebrow">2018 &rarr; 2026 &middot; Lamka / Pune</span>
      <h2 class="qv2-sec-t">Have a Bottleneck<br>Worth Solving?</h2>
      <p class="qv2-sec-s">Open to Design Engineer roles and custom AI tooling builds.</p>
      <div class="qv2-center-cta">
        <a class="qv2-pill" href="{r}contact/">Get in Touch {pill_arrow}</a>
      </div>
    </div>
  </section>
</div>'''


def build_home():
    r = BASE
    localizer = by_slug('content-localizer')
    compliance = by_slug('aplus-compliance-checker')
    r1_tool = by_slug('r1')

    khodoi = by_slug('khodoi')
    antawh = by_slug('antawh')
    moocnu = by_slug('moocnu')

    clients = [p for p in P if p['group'] == 'Client sites']
    client_cards = ''
    for c in clients:
        client_cards += (f'<a class="cdb-card" href="{BASE}work/{c["slug"]}/"{to(c["title"], c["elev"])} data-cursor="view">'
                         f'<div class="cdb-media"><img src="{BASE}assets/{c["cover"]}" alt="{E(c["title"])}" loading="lazy"></div>'
                         f'<div class="cdb-meta"><div class="cdb-top mono"><span>{m(c["elev"])}</span><span>{E(c["kind"])}</span></div>'
                         f'<h4 class="cdb-name display">{E(c["title"])}</h4>'
                         f'<p class="cdb-tag">{E(c["tagline"])}</p></div></a>')

    ec = [by_slug(s_) for s_ in ('alpino', 'lumos-learning', 'drygoods', 'foxtale', 'shishu')]
    ecards = ''.join(shot_card(r, p, 'l' if j < 2 else 'm') for j, p in enumerate(ec))

    tl, cur = '', None
    for i, p in enumerate(P):
        if p['cat'] != cur:
            cur = p['cat']
            tl += f'<li class="tl-camp mono">{E(CATS[cur]["title"])} &middot; {E(CATS[cur]["camp"])} &middot; {m(CATS[cur]["elev"])}</li>'
        tl += (f'<li><a class="tl-row" href="{BASE}work/{p["slug"]}/"{to(p["title"], p["elev"])} data-wp-link="{p["slug"]}" data-peek-src="{BASE}assets/{p["cover"]}">'
               f'<span class="tl-n mono">{i + 1:02d}</span><span class="tl-t">{E(p["title"])}</span><span class="tl-e mono">{m(p["elev"])}</span></a></li>')

    stack = ['React', 'Next.js', 'TypeScript', 'GSAP', 'Figma Plugin API', 'Claude', 'Tailwind', 'Amazon A+', 'Design Systems']
    mq = ''.join(f'<span class="mq-item">{E(s_)}</span>{PEAK}' for s_ in stack)
    pre = (f'<div class="preload" data-preload><div class="pre-in" aria-hidden="true">'
           f'<div class="pre-topo">{contour_svg(311, 600, 600, 300, 300, rings=12, cls="topo")}</div>'
           f'<p class="pre-k mono">Ascending</p><p class="pre-name display">{E(SUMMIT["name"])}</p>'
           f'<p class="pre-num mono"><b data-pre-num>0</b> ft</p><p class="pre-air mono" data-pre-air>31&deg;C &middot; air 100%</p></div>'
           f'<button type="button" class="pre-skip" data-view-set="quick">{GRID}Skip to quick view</button></div>')

    body = head('Ahad Uddin &middot; Design Engineer &middot; AI &amp; Enterprise Tooling', 'Ahad Uddin — Design Engineer from Lamka, Manipur. Building AI-assisted internal tools and interfaces that solve enterprise bottlenecks.', r, 'home', S)
    body += header(r, 'home', S, SUMMIT['name'])
    body += f'''{pre}
<main id="main">
{quick_view_home(r)}
<div class="qv-full-only">

<!-- 00. The Summit Hero ({S:,} FT) -->
<section class="hero" data-elev="{S}" data-camp="{E(SUMMIT["name"])}" aria-labelledby="hero-h">
  <div class="wrap hero-top">
    <div class="hero-meta mono" aria-hidden="true"><span>24.33&deg; N &nbsp; 93.70&deg; E &nbsp;&middot;&nbsp; LAMKA &rarr; PUNE</span><span class="hero-sky">Local sky &middot; <span data-local-sky>now</span></span><span class="hero-alt">ALT <b data-hero-alt>{S:,}</b> FT &middot; {E(SUMMIT["name"].upper())}</span></div>
    <h1 class="hero-title display" id="hero-h"><span class="line"><span>ENTERPRISE FRICTION,</span></span><span class="line line--b"><span>SOLVED WITH AI &amp; TOOLS.</span></span></h1>
  </div>
  <div class="hero-art" data-hero-art><span class="hero-spot">{spot(S, " &middot; summit")}</span></div>
  <div class="hero-base">
    <div class="wrap hero-foot">
      <p class="hero-lede">Ahad Uddin &mdash; Design Engineer from Lamka, Manipur. Designing and shipping AI-powered workflows, Figma plugins, and internal tools that clear enterprise bottlenecks.</p>
      <div class="hero-actions">
        <a class="btn btn--solid" href="#manifesto-sec" data-scroll="#manifesto-sec" data-magnetic>Explore the Descent {DOWN}</a>
        <a class="btn btn--ghost" href="{BASE}me/"{to("Me", 0)} data-magnetic>My Route</a>
      </div>
      <button type="button" class="descend mono" data-scroll="#manifesto-sec">{DOWN}Descend {S:,} ft to 0 ft sea level</button>
    </div>
  </div>
</section>

<!-- 01. Manifesto & Telemetry HUD ({S - 200:,} FT) -->
<section class="manifesto-sec" id="manifesto-sec" data-elev="{S - 200}" data-camp="Manifesto" aria-label="Operating philosophy">
  <div class="wrap">
    <div class="manifesto-hud-bar mono">
      <span class="hud-pill"><span class="hud-pulse"></span>RIDGE 00 &middot; {S - 200:,} FT</span>
      <span class="hud-title">DESIGN ENGINEERING &times; AI TOOLING</span>
      <span class="hud-coords">24.33&deg;N 93.70&deg;E // THANGJING RANGE</span>
    </div>
    
    <div class="manifesto-hero-block">
      <h2 class="manifesto-quote display">
        Enterprise teams drown in manual repetition.<br>
        Off-the-shelf software rarely fits the real workflow.<br>
        <em>I design and ship the AI tools that clear the bottleneck.</em>
      </h2>
    </div>

    <!-- 3 Engineering Pillars -->
    <div class="pillars-grid">
      <div class="pillar-card">
        <div class="pillar-top mono">
          <span class="pillar-n">01</span>
          <span class="pillar-tag">AI &amp; AUTOMATION</span>
        </div>
        <h3 class="pillar-title">Cut the Manual Loops</h3>
        <p class="pillar-desc">From six-market Figma localization to automated policy checks, I build AI-assisted plugins and utilities that collapse days of repetitive enterprise chores into one clean pass.</p>
      </div>

      <div class="pillar-card">
        <div class="pillar-top mono">
          <span class="pillar-n">02</span>
          <span class="pillar-tag">HUMAN-IN-THE-LOOP</span>
        </div>
        <h3 class="pillar-title">AI That Asks First</h3>
        <p class="pillar-desc">Enterprise teams need leverage, not black-box surprises. Every copilot I build surfaces plain-English reasoning and waits for human sign-off before anything touches live work.</p>
      </div>

      <div class="pillar-card">
        <div class="pillar-top mono">
          <span class="pillar-n">03</span>
          <span class="pillar-tag">PRODUCTION CRAFT</span>
        </div>
        <h3 class="pillar-title">Design to Live DOM</h3>
        <p class="pillar-desc">Working across Figma, TypeScript, React, and Claude, I own both the software architecture under the hood and the calm, high-velocity interface your team ships with.</p>
      </div>
    </div>

    <!-- Telemetry HUD Counters -->
    <div class="telemetry-hud">
      <div class="hud-stat">
        <p class="hud-n"><span data-count="6">6</span><span class="hud-u">+</span></p>
        <p class="hud-l">Years Shipping Work</p>
      </div>
      <div class="hud-stat">
        <p class="hud-n"><span data-count="20">20</span></p>
        <p class="hud-l">Documented Case Routes</p>
      </div>
      <div class="hud-stat">
        <p class="hud-n"><span data-count="3">3</span></p>
        <p class="hud-l">Custom Tools &amp; Copilots</p>
      </div>
      <div class="hud-stat">
        <p class="hud-n"><span data-count="{VILLAGE['ft']}">{VILLAGE['ft']:,}</span><span class="hud-u"> FT</span></p>
        <p class="hud-l">Home Elevation &middot; Lamka</p>
      </div>
    </div>
  </div>
</section>

<!-- Technical Stack Marquee -->
<div class="marquee" aria-hidden="true"><div class="mq-track" data-marquee><div class="mq-set">{mq}</div><div class="mq-set">{mq}</div></div></div>
<div class="wrap">{cairn(4, f"Cairn 01 &middot; {m(S - 400)}", 1)}</div>

<!-- 02. Zone 01: Product Design & Internal Tools (9,400 FT) -->
<section class="zone zone--product" id="z-product-sec" data-elev="{CATS['product']['elev']}" data-camp="{E(CATS['product']['title'])}" aria-labelledby="z-product">
  <div class="wrap">
    <div class="zone-head">
      <p class="zone-k mono">Zone 01 &middot; {E(CATS['product']['camp'])} &middot; {m(CATS['product']['elev'])} &middot; Internal Software</p>
      <div class="zone-row">
        <h2 class="sec-title display" id="z-product">{E(CATS['product']['title'])}</h2>
        {spot(CATS['product']['elev'] + 37)}
      </div>
      <div class="zone-sub">
        <p class="zone-line">{E(CATS['product']['line'])}</p>
        <a class="btn btn--ghost btn--sm" href="{BASE}product-design/"{to("Product Design", CATS["product"]["elev"])} data-magnetic>All tools {ARROW}</a>
      </div>
    </div>

    <!-- Flagship Spotlight: Content Localizer -->
    <article class="flagship-spotlight">
      <div class="fs-badge-row mono">
        <span class="status status--built"><span class="status-dot" aria-hidden="true"></span>Built &amp; Running</span>
        <span class="fs-chip">Figma Plugin API &middot; TypeScript &middot; Translation Proxy</span>
        <span class="fs-elev">ALT {localizer["elev"]:,} FT</span>
      </div>
      
      <div class="fs-grid">
        <div class="fs-content">
          <h3 class="fs-title display">{E(localizer["title"])}</h3>
          <p class="fs-tagline">{E(localizer["tagline"])}</p>
          
          <div class="fs-breakdown">
            <div class="fs-point">
              <span class="fs-point-k mono">The Bottleneck</span>
              <p>Translating 10 Amazon A+ modules across six European and Middle-Eastern markets meant maintaining 60 separate frames and catching overflowing Arabic or German copy by eye.</p>
            </div>
            <div class="fs-point">
              <span class="fs-point-k mono">How It Runs</span>
              <p>Walks selected Figma layers in one sweep, batches strings through a lightweight translation proxy, flips Arabic groups to RTL automatically, and flags clipped boxes in place.</p>
            </div>
          </div>

          <div class="fs-stats-row">
            <div class="fs-stat"><span class="fs-sn">6</span><span class="fs-sl">Markets per sweep</span></div>
            <div class="fs-stat"><span class="fs-sn">24</span><span class="fs-sl">Text layers per run</span></div>
            <div class="fs-stat"><span class="fs-sn">1-click</span><span class="fs-sl">Overflow check</span></div>
          </div>

          <div class="fs-actions">
            <a class="btn btn--solid" href="{BASE}work/{localizer['slug']}/"{to(localizer["title"], localizer["elev"])} data-magnetic>Read Case Route {ARROW}</a>
          </div>
        </div>

        <div class="fs-showcase">
          <div class="fs-frame fs-frame--main" data-reveal>
            <img src="{BASE}assets/{localizer['cover']}" alt="Content Localizer Figma Plugin UI" loading="lazy" decoding="async">
            <span class="fs-frame-tag mono">Figma Plugin UI</span>
          </div>
          <div class="fs-frame fs-frame--sub" data-reveal>
            <img src="{BASE}assets/shots/localizer-grid.jpg" alt="Content Localizer Multi-language Grid" loading="lazy" decoding="async">
            <span class="fs-frame-tag mono">RTL Arabic &amp; European Grid</span>
          </div>
        </div>
      </div>
    </article>

    <!-- Companion Tools Grid -->
    <div class="companion-tools-grid">
      <!-- Compliance Checker -->
      <article class="companion-card" data-reveal>
        <div class="cc-media">
          <img src="{BASE}assets/{compliance['cover']}" alt="A+ Compliance Checker" loading="lazy">
        </div>
        <div class="cc-body">
          <div class="cc-meta mono">
            {status_chip(compliance)}
            <span>{m(compliance['elev'])}</span>
          </div>
          <h3 class="cc-title display">{E(compliance['title'])}</h3>
          <p class="cc-line">{E(compliance['tagline'])} Pre-flight policy engine that catches banned copy claims and tiny mobile typography locally in your browser.</p>
          <div class="cc-foot">
            <span class="mono">12 Rule Checks &middot; 0 Cloud Uploads</span>
            <a class="btn btn--ghost btn--sm" href="{BASE}work/{compliance['slug']}/"{to(compliance['title'], compliance['elev'])}>Inspect {ARROW}</a>
          </div>
        </div>
      </article>

      <!-- R1 Ads Copilot -->
      <article class="companion-card" data-reveal>
        <div class="cc-media">
          <img src="{BASE}assets/{r1_tool['cover']}" alt="R1 Ads Copilot" loading="lazy">
        </div>
        <div class="cc-body">
          <div class="cc-meta mono">
            {status_chip(r1_tool)}
            <span>{m(r1_tool['elev'])}</span>
          </div>
          <h3 class="cc-title display">{E(r1_tool['title'])}</h3>
          <p class="cc-line">{E(r1_tool['tagline'])} Spots wasted search-term spend and bid drift daily, surfacing plain-English recommendations for human sign-off.</p>
          <div class="cc-foot">
            <span class="mono">Human-in-the-Loop &middot; 100% Sign-Off</span>
            <a class="btn btn--ghost btn--sm" href="{BASE}work/{r1_tool['slug']}/"{to(r1_tool['title'], r1_tool['elev'])}>Inspect {ARROW}</a>
          </div>
        </div>
      </article>
    </div>
  </div>
</section>

<div class="wrap">{cairn(3, f"Cairn 02 &middot; {m(7200)}", 2)}</div>

<!-- 03. Zone 02: Brand Systems & Digital Flagships (5,400 FT) -->
<section class="zone zone--web" data-elev="{CATS['web']['elev']}" data-camp="Websites" aria-labelledby="z-web">
  <div class="wrap">
    <div class="zone-head">
      <p class="zone-k mono">Zone 02 &middot; {E(CATS['web']['camp'])} &middot; {m(CATS['web']['elev'])} &middot; Independent Labels &amp; Client Sites</p>
      <div class="zone-row">
        <h2 class="sec-title display" id="z-web">Brands &amp; Websites</h2>
        {spot(CATS['web']['elev'] + 37)}
      </div>
      <div class="zone-sub">
        <p class="zone-line">{E(CATS['web']['line'])}</p>
        <a class="btn btn--ghost btn--sm" href="{BASE}web-design/"{to("Websites", CATS["web"]["elev"])} data-magnetic>All websites {ARROW}</a>
      </div>
    </div>

    <!-- Flagship Brands Showcase -->
    <div class="brands-showcase-grid">
      <!-- Khodoi -->
      <article class="brand-feature brand-feature--khodoi" data-reveal>
        <div class="bf-visual">
          <img src="{BASE}assets/{khodoi['cover']}" alt="Khodoi Identity System" loading="lazy">
        </div>
        <div class="bf-content">
          <div class="bf-meta mono">
            <span>{m(khodoi['elev'])}</span>
            <span>Own Label &middot; Identity &amp; Collateral</span>
          </div>
          <h3 class="bf-title display">{E(khodoi['title'])}</h3>
          <p class="bf-lede">A quiet label anchored by geometric marks, bilingual Latin &amp; Arabic wordmarks, and tactile uncoated print collateral.</p>
          <ul class="bf-tags mono">
            <li>Dual-Script Type</li>
            <li>Monogram System</li>
            <li>Print Collateral</li>
          </ul>
          <a class="btn btn--solid btn--sm" href="{BASE}work/{khodoi['slug']}/"{to(khodoi['title'], khodoi['elev'])} data-magnetic>View Brand System {ARROW}</a>
        </div>
      </article>

      <!-- Antawh & Moocnu Dual Cards -->
      <div class="brands-dual-grid">
        <article class="brand-dual-card" data-reveal>
          <div class="bdc-visual">
            <img src="{BASE}assets/{antawh['cover']}" alt="Antawh Hill Chili" loading="lazy">
          </div>
          <div class="bdc-body">
            <div class="bdc-meta mono"><span>{m(antawh['elev'])}</span><span>Own Label &middot; Manipur Chili</span></div>
            <h3 class="bdc-title display">{E(antawh['title'])}</h3>
            <p class="bdc-line">Small-batch Manipur hill-chili condiment. Unapologetic heat scale and a one-tap WhatsApp order loop with zero gateway drag.</p>
            <div class="bdc-foot">
              <span class="mono">1-Tap WhatsApp Order</span>
              <a class="btn btn--ghost btn--sm" href="{BASE}work/{antawh['slug']}/"{to(antawh['title'], antawh['elev'])}>Open Route {ARROW}</a>
            </div>
          </div>
        </article>

        <article class="brand-dual-card" data-reveal>
          <div class="bdc-visual">
            <img src="{BASE}assets/{moocnu['cover']}" alt="Moocnu Gold Jewellery" loading="lazy">
          </div>
          <div class="bdc-body">
            <div class="bdc-meta mono"><span>{m(moocnu['elev'])}</span><span>Own Label &middot; Jewellery</span></div>
            <h3 class="bdc-title display">{E(moocnu['title'])}</h3>
            <p class="bdc-line">Gold-finished pieces previewed in real-time Day and Night ambiance before handing buyers straight into an Instagram order thread.</p>
            <div class="bdc-foot">
              <span class="mono">Day / Night Lookbook</span>
              <a class="btn btn--ghost btn--sm" href="{BASE}work/{moocnu['slug']}/"{to(moocnu['title'], moocnu['elev'])}>Open Route {ARROW}</a>
            </div>
          </div>
        </article>
      </div>
    </div>

    <!-- Client Deployments Matrix -->
    <div class="client-deployments-box">
      <div class="cdb-head">
        <h3 class="cdb-title mono">Client Web Launches</h3>
        <p class="cdb-count mono">{len(clients)} Production Sites</p>
      </div>
      <div class="cdb-grid">
        {client_cards}
      </div>
    </div>
  </div>
</section>

<div class="wrap">{cairn(2, f"Cairn 03 &middot; {m(2600)}", 3)}</div>

<!-- 04. Zone 03: Amazon & eCom (800 FT) -->
<section class="zone zone--ecom grid-sec" data-elev="{CATS['ecom']['elev']}" data-camp="Amazon/Ecom" aria-labelledby="z-ecom">
  <div class="wrap">
    <div class="zone-head">
      <p class="zone-k mono">Zone 03 &middot; {E(CATS['ecom']['camp'])} &middot; {m(CATS['ecom']['elev'])} &middot; Marketplace Systems</p>
      <div class="zone-row">
        <h2 class="sec-title display" id="z-ecom">{E(CATS['ecom']['title'])}</h2>
        {spot(CATS['ecom']['elev'] + 37)}
      </div>
      <div class="zone-sub">
        <p class="zone-line">{E(CATS['ecom']['line'])}</p>
        <a class="btn btn--ghost btn--sm" href="{BASE}amazon-ecom/"{to("Amazon/Ecom", CATS["ecom"]["elev"])} data-magnetic>All eCommerce {ARROW}</a>
      </div>
    </div>

    <!-- High-Conversion Storefront Grid -->
    <div class="pgrid pgrid--store">{ecards}</div>
  </div>
</section>

<!-- 05. Route Matrix Map (400 FT) -->
<section class="trailmap" data-elev="400" data-camp="Trail map" aria-labelledby="map-h">
  <div class="wrap">
    <div class="tm-head">
      <h2 class="sec-title display" id="map-h">The Full Descent</h2>
      <p class="sec-k mono">20 Waypoints &middot; {m(S)} {E(SUMMIT["name"])} to Sea Level</p>
    </div>
    <div class="tm">
      <div class="tm-map" data-tmap>{trail_map(r)}<div class="tm-peek" aria-hidden="true" data-tm-peek><img alt="" data-tm-img><span class="mono" data-tm-cap></span></div></div>
      <ol class="tm-list">{tl}</ol>
    </div>
  </div>
</section>

<!-- 06. The Climber / Career Evolution (150 FT) -->
<section class="climb-teaser" data-elev="150" data-camp="Me" aria-labelledby="ct-h">
  <div class="wrap ct">
    <figure class="ct-photo" data-reveal><div class="pc-img"><img src="{BASE}assets/images/ahad.jpg" alt="Ahad Uddin" loading="lazy" decoding="async" width="800" height="800"></div></figure>
    <div class="ct-text">
      <p class="sec-k mono">Lamka &rarr; Pune &middot; 2018 &rarr; 2026</p>
      <h2 class="sec-title display" id="ct-h">From raster layouts to AI enterprise tools.</h2>
      <p class="ct-desc">Raised in Lamka, Manipur. Started in graphic design in 2018, led creative &amp; UI/UX teams at scale, and now work as a Design Engineer building AI workflows, custom Figma tools, and commerce systems.</p>
      {profile_svg(small=True)}
      <div class="ct-actions">
        <a class="btn btn--solid" href="{BASE}me/"{to("Me", 0)} data-magnetic>Read My Climb {ARROW}</a>
        <a class="btn btn--ghost" href="{BASE}contact/"{to("SOS", 0)} data-magnetic>Send an SOS</a>
      </div>
    </div>
  </div>
</section>

</div>
</main>
{alti()}
'''
    body += footer(r, 0, 'Sea level')
    write('index.html', body)


def profile_svg(small=False):
    W, H = 1000, 260
    pts = [(0, 240), (60, 232), (110, 214), (180, 206), (240, 176), (300, 170), (380, 140), (450, 128), (520, 96), (600, 90), (680, 62), (760, 52), (840, 36), (920, 26), (1000, 18)]
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    fill = d + f' L{W},{H} L0,{H} Z'
    marks = ''
    for date, role, t in CAREER:
        x = t * W
        # interpolate y
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= x <= x1:
                y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
                break
        marks += f'<circle class="pf-pt" cx="{x:.0f}" cy="{y:.0f}" r="5"/>'
    labels = ''.join(f'<li style="--x:{t * 100:.0f}%"><span class="mono">{E(date)}</span><b>{E(role)}</b></li>' for date, role, t in CAREER)
    cls = ' profile--small' if small else ''
    return (f'<div class="profile{cls}"><svg class="pf" viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            f'<path class="pf-fill" d="{fill}"/><path class="pf-line" d="{d}" data-draw-path/></svg>'
            f'<svg class="pf-dots" viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true" focusable="false">{marks}</svg>'
            f'<ol class="pf-labels">{labels}</ol></div>')


def switchback(H=2000):
    """Switchback trail for the Me climb: wide, gentle traverses early (bottom), tight steep zigzags late (top).
    Drawn top-to-bottom in scroll order. viewBox is 400 x H; stretched with non-scaling strokes."""
    segs = [(330, 1), (280, 2), (200, 3), (130, 4), (80, 5)]  # (width, legs) per camp, early -> late
    seg_h = H / len(segs)
    pts = [(200, 0)]
    y = 0
    for w, legs in segs:
        dy = seg_h / legs
        for k in range(legs):
            y += dy
            x = 200 + (w / 2) * (1 if (len(pts) % 2) else -1)
            pts.append((x, y))
    pts.append((200, H))
    d = 'M%s,%s' % (_fmt(pts[0][0]), _fmt(pts[0][1]))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        my = (y0 + y1) / 2
        d += ' C%s,%s %s,%s %s,%s' % tuple(_fmt(v) for v in (x0, my, x1, my, x1, y1))
    return d


def basecamp_cta(root):
    """Small closing call to action (SOS), used on the Me summit."""
    return (f'<a class="btn btn--solid btn--lg" href="{root}contact/"{to("SOS", 0)} data-magnetic>'
            f'<span class="sos-dot" aria-hidden="true"></span>Send an SOS &middot; say hello {ARROW}</a>')


# ------------------------------------------------------------------------------- inner hero
def page_hero(root, key, kicker, title, line, elev, extra=''):
    return f'''<section class="phero phero--{key}" data-elev="{elev}" data-camp="{E(title)}" aria-labelledby="ph-h">
  <div class="wrap phero-top">
    <p class="phero-k mono">{kicker}</p>
    <h1 class="phero-title display" id="ph-h"><span class="line"><span>{title}</span></span></h1>
    <div class="phero-sub"><p class="phero-line">{line}</p>{extra}</div>
  </div>
  <div class="phero-art"><span class="hero-spot">{spot(elev + 23)}</span></div>
</section>'''


def next_camp(root, key):
    order = ['product', 'web', 'ecom', 'photo']
    nk = order[(order.index(key) + 1) % len(order)]
    if nk == 'photo':
        t, h, e = 'Photography & Video', 'photography-video/', 2000
    else:
        t, h, e = CATS[nk]['title'], CATS[nk]['path'] + '/', CATS[nk]['elev']
    verb = 'Continue the descent' if e < (CATS.get(key, {}).get('elev', 0)) else 'Climb back up'
    return (f'<nav class="nextcamp" aria-label="Next camp"><div class="wrap">{cairn(3, None, 9)}<a class="nc" href="{root}{h}"{to(t, e)} data-cursor="view">'
            f'<span class="nc-k mono">{verb} &middot; {m(e)}</span><span class="nc-t display">{E(t)} {ARROW}</span></a></div></nav>')


# --------------------------------------------------------------------------------- category
def feature_row(root, p, i):
    shot = p['cover'].startswith('shots/')
    media = (f'<div class="fr-media{" fr-media--shot" if shot else ""}" data-reveal><div class="pc-img" data-parallax>{img(root, p["cover"], p["title"] + ", " + p["kind"])}</div></div>')
    gear = ''.join(f'<li>{E(g)}</li>' for g in p['gear'])
    return (f'<article class="fr{" fr--flip" if i % 2 else ""}">'
            f'<a class="fr-link" href="{root}work/{p["slug"]}/"{to(p["title"], p["elev"])} data-cursor="view" aria-label="{E(p["title"])} case study">{media}</a>'
            f'<div class="fr-body"><p class="fr-k mono">{i + 1:02d} &middot; {m(p["elev"])} &middot; {grade_line(p, True)}</p>{status_chip(p)}'
            f'<h2 class="fr-title display">{E(p["title"])}</h2><p class="fr-tag">{E(p["tagline"])}</p>'
            f'{stat_html(p["stats"], "stats stats--row")}<ul class="gear" aria-label="Gear">{gear}</ul>'
            f'<a class="btn btn--ghost" href="{root}work/{p["slug"]}/"{to(p["title"], p["elev"])} data-magnetic>Open case study {ARROW}</a></div></article>')


def build_category(key):
    c = CATS[key]
    r = BASE
    items = [p for p in P if p['cat'] == key]
    hero = page_hero(r, key, f'{c["camp"]} &middot; {m(c["elev"])}', E(c['title']), E(c['line']), c['elev'],
                     f'<p class="phero-count mono">{len(items)} routes</p>')
    e = c['elev']
    if key == 'product':
        content = f'<section class="fr-list" data-elev="{e - 200}" data-camp="Tools"><div class="wrap">' + ''.join(feature_row(r, p, i) for i, p in enumerate(items)) + '</div></section>'
        floor, fcamp = e - 1200, 'High camp'
    elif key == 'web':
        own = [p for p in items if p['group'] == 'Own brands']
        cl = [p for p in items if p['group'] == 'Client sites']
        content = (f'<section class="fr-list" data-elev="{e - 200}" data-camp="Own brands" aria-labelledby="own-h"><div class="wrap"><h2 class="grp display" id="own-h">Own brands</h2>'
                   + ''.join(feature_row(r, p, i) for i, p in enumerate(own)) + '</div></section>'
                   + f'<section class="grid-sec" id="clients" data-elev="{cl[0]["elev"]}" data-camp="Client sites" aria-labelledby="cl-h"><div class="wrap"><h2 class="grp display" id="cl-h">Client sites</h2><div class="pgrid">'
                   + ''.join(shot_card(r, p, 'm', i + 4) for i, p in enumerate(cl)) + '</div></div></section>')
        floor, fcamp = 3200, 'Below treeline'
    else:
        ap = [p for p in items if p['group'] == 'A+ content']
        st = [p for p in items if p['group'] == 'Storefronts']
        hs = ''.join(f'<a class="hs-card hs-card--sq" href="{r}work/{p["slug"]}/"{to(p["title"], p["elev"])} data-cursor="view">'
                     f'<div class="hs-media" data-reveal><div class="pc-img">{img(r, p["cover"], p["title"] + ", " + p["kind"])}</div></div>'
                     f'<div class="hs-meta"><span class="mono hs-k">{i + 1:02d} &middot; {m(p["elev"])} &middot; {grade_line(p)}</span><h3 class="hs-title">{E(p["title"])}</h3><p class="hs-tag">{E(p["tagline"])}</p></div></a>' for i, p in enumerate(ap))
        content = (f'<section class="selected" data-elev="{ap[0]["elev"]}" data-camp="A+ content" aria-labelledby="ap-h"><div class="hs" data-hs>'
                   f'<div class="wrap hs-head"><h2 class="grp display" id="ap-h">A+ content</h2><p class="sec-k mono">Scroll &rarr;</p></div>'
                   f'<div class="hs-viewport" data-hs-viewport tabindex="0" aria-label="A+ content projects, scrollable"><div class="hs-track" data-hs-track>{hs}</div></div></div></section>'
                   + f'<section class="grid-sec" data-elev="{st[0]["elev"]}" data-camp="Storefronts" aria-labelledby="st-h"><div class="wrap"><h2 class="grp display" id="st-h">Storefronts</h2><div class="pgrid pgrid--store">'
                   + ''.join(shot_card(r, p, 'l' if i < 2 else 'm', i + 4) for i, p in enumerate(st)) + '</div></div></section>')
        floor, fcamp = 0, 'Sea level'
    body = head(f'{c["title"]} | Ahad Uddin', c['line'], r, f'cat cat--{key}', c['elev'])
    body += header(r, key, c['elev'], c['title'])
    body += f'<main id="main">\n{hero}\n{content}\n{next_camp(r, key)}\n</main>\n{alti()}\n'
    body += footer(r, floor, fcamp)
    write(f'{c["path"]}/index.html', body)


def build_photo():
    r = BASE
    logs = [
        ('Mount Iso, Manipur', 9823, 'First light above the cloud deck'),
        ('Koubru Ridge', 8407, 'Prayer flags in morning crosswind'),
        ('Thangjing Peak', 6918, 'Pine mist over the western wall'),
        ('Mao Gate', 5760, 'High pass between hills'),
        (VILLAGE['name'], VILLAGE['ft'], 'Home hills at golden hour'),
        ('Khuga Valley', 2650, 'Spillway & quiet water'),
        ('Pune, Deccan', PUNE['ft'], 'Late-night studio desk'),
        ('Western Ghats Pass', 920, 'Monsoon fog along the descent'),
        ('Konkan Coast', 0, 'Sea level, tide at dusk')
    ]
    cells = ''
    for i, (pl, ft, note) in enumerate(logs):
        cells += (f'<li class="log"><div class="log-frame" aria-hidden="true">{contour_svg(500 + i * 17, 400, 300, 200 + (i % 3) * 40, 150, rings=9, cls="topo")}'
                  f'<span class="log-c"></span><span class="log-n mono">{i + 1:02d}</span></div>'
                  f'<div class="log-meta"><p class="log-place">{E(pl)}</p><p class="log-elev mono">{m(ft)}</p><p class="log-note mono">{E(note)}</p></div></li>')
    body = head('Photography & Video | Ahad Uddin', 'Visual field notes descending from Mount Iso and Lamka down to sea level.', r, 'photo', 2000)
    body += header(r, 'photo', 2000, 'Field archive')
    body += f'''<main id="main">
<section class="darkroom" data-elev="2000" data-camp="Field archive" aria-labelledby="dr-h">
  <div class="dr-art" aria-hidden="true"></div>
  <div class="vf vf--big" aria-hidden="true"><i></i><i></i><i></i><i></i><span class="vf-c"></span>
    <span class="vf-tl mono"><b class="rec"></b>REC &nbsp;<span data-timecode>00:00:00:00</span></span>
    <span class="vf-tr mono">ISO 200 &middot; f/8 &middot; 1/250</span>
    <span class="vf-bl mono">{m(2950)} &middot; 24.33&deg; N</span>
    <span class="vf-br mono">Roll 01 &middot; Lamka &rarr; Coast</span>
    <span class="vf-meter"><i style="--v:.2"></i><i style="--v:.5"></i><i style="--v:.9"></i><i style="--v:.6"></i><i style="--v:.35"></i><i style="--v:.7"></i><i style="--v:.45"></i></span>
  </div>
  <div class="wrap dr-in">
    <p class="phero-k mono">Photography &amp; Video &middot; Field archive</p>
    <h1 class="dr-title display" id="dr-h"><span class="line"><span>In the</span></span><span class="line line--b"><span>darkroom.</span></span></h1>
    <p class="dr-text">Nine elevation stops between Manipur&rsquo;s high ridges and the Arabian Sea. High-resolution scans and short reels are being graded before publishing here.</p>
    <div class="hero-actions"><a class="btn btn--solid" href="#log" data-magnetic>View Route Stops {DOWN}</a><a class="btn btn--ghost" href="{r}contact/"{to("SOS", 0)} data-magnetic>Request Early Access</a></div>
  </div>
</section>
<section class="slog" id="log" data-elev="1200" data-camp="Route stops" aria-labelledby="log-h">
  <div class="wrap">
    <div class="tm-head"><h2 class="sec-title display" id="log-h">Field route index</h2><p class="sec-k mono">9 stations &middot; coordinates &middot; altitude markers</p></div>
    <ol class="logs">{cells}</ol>
  </div>
</section>
{next_camp(r, 'photo')}
</main>
{alti()}
'''
    body += footer(r, 0, 'Sea level')
    write('photography-video/index.html', body)


# ------------------------------------------------------------------------------- work index
def build_work():
    r = BASE
    rows = ''
    for i, p in enumerate(P):
        c = cat_of(p)
        rows += (f'<li class="wl-item" data-cat="{p["cat"]}"><a class="wl-row" href="{r}work/{p["slug"]}/"{to(p["title"], p["elev"])} data-peek-src="{r}assets/{p["cover"]}">'
                 f'<span class="wl-n mono">{i + 1:02d}</span><span class="wl-thumb">{img(r, p["cover"], "")}</span>'
                 f'<span class="wl-t display">{E(p["title"])}</span><span class="wl-k">{E(p["kind"])}<span class="wl-g mono">Grade {p["grade"]}</span></span>'
                 f'<span class="wl-c">{E(c["title"])}</span><span class="wl-e mono">{m(p["elev"])}</span>{ARROW}</a></li>')
    counts = {k: len([p for p in P if p['cat'] == k]) for k in CATS}
    filt = f'<button type="button" class="chip" data-filter="all" aria-pressed="true">All <span class="mono">{len(P)}</span></button>'
    filt += ''.join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{E(c["title"])} <span class="mono">{counts[k]}</span></button>' for k, c in CATS.items())
    hero = page_hero(r, 'work', f'Lookout &middot; {m(S - 100)}', 'All work', 'Twenty routes—from custom Figma software at the crest to storefronts at sea level.', S - 100,
                     f'<p class="phero-count mono">{len(P)} routes</p>')
    body = head('All work | Ahad Uddin', 'Twenty shipped routes across internal software, independent brands, websites, and Amazon commerce.', r, 'work', S - 100)
    body += header(r, 'work', S - 100, 'Lookout')
    body += f'''<main id="main">
{hero}
<section class="wl-sec" data-elev="{S - 400}" data-camp="Index" aria-labelledby="wl-h">
  <div class="wrap">
    <h2 class="sr" id="wl-h">Project index</h2>
    <div class="filters" role="group" aria-label="Filter by category">{filt}<a class="chip chip--link" href="{r}photography-video/"{to("Photography & Video", 2000)}>Photography &amp; Video <span class="mono">archive</span></a></div>
    <p class="sr" aria-live="polite" data-filter-status></p>
    <div class="wl-head mono" aria-hidden="true"><span>No.</span><span>Project</span><span>Type</span><span>Camp</span><span>Elev.</span></div>
    <ol class="wl" data-wl>{rows}</ol>
  </div>
</section>
</main>
{alti()}
'''
    body += footer(r, 0, 'Sea level')
    write('work/index.html', body)


# ------------------------------------------------------------------------------------ cases
DIAGRAMS = {
    'content-localizer': ['Figma frames', 'Text layers', 'Translate batch', 'Write back', 'Fit check'],
    'aplus-compliance-checker': ['Upload', 'Image checks', 'Rule engine', 'Report', 'Rewrite'],
    'r1': ['Ads data', 'Patterns', 'Suggestion cards', 'Approval', 'Apply'],
    'Own brands': ['Home', 'Product', 'Story', 'Order button', 'Chat order'],
    'Client sites': ['Home', 'Listing', 'Detail', 'About', 'Contact'],
    'A+ content': ['Hook', 'Benefits', 'Details', 'Compare', 'Brand'],
    'Storefronts': ['Store home', 'Categories', 'Tiles', 'Product page', 'Cart'],
}


def diagram(p):
    nodes = DIAGRAMS.get(p['slug']) or DIAGRAMS[p['group']]
    lis = ''.join(f'<li><span class="dg-dot" aria-hidden="true"></span><span class="mono dg-n">{i + 1:02d}</span><span class="dg-t">{E(n)}</span></li>' for i, n in enumerate(nodes))
    return f'<figure class="diagram" aria-label="Structure"><ol class="dg">{lis}</ol><figcaption class="mono">Structure &middot; {len(nodes)} stations</figcaption></figure>'


def gallery_item(root, src, cap, layout, alt):
    if layout.startswith('crop:'):
        _, x, y, z = layout.split(':')
        return (f'<figure class="gi gi--crop" data-reveal><div class="gi-box"><img src="{root}assets/{src}" alt="{E(alt)}: {E(cap)}" loading="lazy" decoding="async" '
                f'style="transform-origin:{x}% {y}%;transform:scale({z})"></div><figcaption>{E(cap)}</figcaption></figure>')
    if layout == 'phone':
        return (f'<figure class="gi gi--phone" data-reveal><div class="phone"><div class="phone-in"><img src="{root}assets/{src}" alt="{E(alt)}: {E(cap)}" loading="lazy" decoding="async"></div></div>'
                f'<figcaption>{E(cap)}</figcaption></figure>')
    shot = src.startswith('shots/') and 'mobile' not in src
    if shot and 'khodoi' not in src and not any(t in src for t in ('localizer', 'compliance', 'r1-')):
        return (f'<figure class="gi gi--{layout} gi--browser" data-reveal><div class="browser"><span class="browser-bar" aria-hidden="true"><i></i><i></i><i></i><span class="browser-url mono">{E(alt.lower())}.local</span></span>'
                f'<img src="{root}assets/{src}" alt="{E(alt)}: {E(cap)}" loading="lazy" decoding="async"></div><figcaption>{E(cap)}</figcaption></figure>')
    return (f'<figure class="gi gi--{layout}" data-reveal><div class="gi-box"><img src="{root}assets/{src}" alt="{E(alt)}: {E(cap)}" loading="lazy" decoding="async"></div>'
            f'<figcaption>{E(cap)}</figcaption></figure>')


def build_case(i):
    p = P[i]
    c = cat_of(p)
    r = BASE
    nxt = P[(i + 1) % len(P)]
    prv = P[i - 1]
    stages = p['stages'] or {k: tuple(s.format(t=p['title'], time=p.get('time') or '') for s in v) for k, v in STAGE_COPY[p['group']].items()}
    proc = PROCESS['Tools' if p['cat'] == 'product' else p['group']]
    g = p['gallery']
    facts = [('Camp', c['title']), ('Type', p['kind'])]
    if p.get('time'):
        facts.append(('Timeline', p['time']))
    if p.get('status'):
        facts.append(('Status', p['status']))
    facts.append(('Role', p['role']))
    facts.append(('Elevation', m(p['elev'])))
    facts.append(('Grade', f"{p['grade']} \u00b7 {GRADE_TEXT[p['grade']]}"))
    facts.append(('Time', p['grade_time']))
    fact_html = ''.join(f'<div><dt class="mono">{k}</dt><dd>{E(v)}</dd></div>' for k, v in facts)
    fact_html += '<div class="facts-gear"><dt class="mono">Gear</dt><dd><ul class="gear">' + ''.join(f'<li>{E(g)}</li>' for g in p['gear']) + '</ul></dd></div>'
    step = max(20, min(150, p['elev'] // 8) // 10 * 10)
    floor = max(0, p['elev'] - (len(STAGE_KEYS) + 2) * step)
    route = ''.join(f'<li><a href="#{k}" data-route="{k}"><span class="mono">{m(p["elev"] - (n + 1) * step)}</span>{t}</a></li>' for n, (k, t) in enumerate(STAGE_KEYS))
    alt = p['title']
    blocks = ''
    rest = g[1:]
    for n, (k, t) in enumerate(STAGE_KEYS):
        h, txt = stages[k]
        extra = ''
        if k == 'constraint' and rest:
            extra = '<div class="gal gal--1">' + gallery_item(r, *rest[0], alt) + '</div>'
        elif k == 'architecture':
            extra = diagram(p)
        elif k == 'build':
            extra = '<ol class="proc">' + ''.join(f'<li><span class="mono proc-n">{j + 1:02d}</span><b>{E(a)}</b><span>{E(b)}</span></li>' for j, (a, b) in enumerate(proc)) + '</ol>'
        elif k == 'design' and len(rest) > 1:
            extra = '<div class="gal">' + ''.join(gallery_item(r, *x, alt) for x in rest[1:]) + '</div>'
        blocks += (f'<section class="stage" id="{k}" data-elev="{p["elev"] - (n + 1) * step}" data-camp="{t}" aria-labelledby="{k}-h">'
                   f'<p class="stage-k mono"><span>{n + 1:02d}</span> {t} &middot; {m(p["elev"] - (n + 1) * step)}</p>'
                   f'<h2 class="stage-title display" id="{k}-h">{E(h)}</h2><p class="stage-text">{E(txt)}</p>{extra}</section>')
    shot = p['cover'].startswith('shots/')
    body = head(f'{p["title"]}, {p["kind"]} | Ahad Uddin', p['tagline'], r, f'case case--{p["cat"]}', p['elev'])
    body += header(r, p['cat'], p['elev'], p['title'])
    body += f'''<main id="main">
<section class="chero" data-elev="{p["elev"]}" data-camp="{E(p["title"])}" aria-labelledby="ch-h">
  <div class="chero-topo" aria-hidden="true">{contour_svg(len(p["slug"]) * 31 + i, 1600, 900, 1180, 300, rings=26, cls="topo")}</div>
  <div class="wrap">
    <nav class="crumbs mono" aria-label="Breadcrumb"><a href="{r}work/"{to("All work", S - 100)}>Work</a><span aria-hidden="true">/</span><a href="{r}{c["path"]}/"{to(c["title"], c["elev"])}>{E(c["title"])}</a><span aria-hidden="true">/</span><span aria-current="page">{E(p["title"])}</span></nav>
    <div class="chero-grid">
      <div>
        {status_chip(p)}
        <h1 class="chero-title display" id="ch-h"><span class="line"><span>{E(p["title"])}</span></span></h1>
        <p class="chero-tag">{E(p["tagline"])}</p>
        <p class="grade-chip mono"><span>Grade {p["grade"]}</span>{E(GRADE_TEXT[p["grade"]])} &middot; {E(p["grade_time"])} &middot; {m(p["elev"])}</p>
      </div>
      <dl class="facts">{fact_html}</dl>
    </div>
  </div>
  <div class="wrap"><figure class="ccover{" ccover--shot" if shot else ""}" data-reveal><div class="pc-img" data-parallax>{img(r, p["cover"], p["title"] + ", " + p["kind"], eager=True)}</div></figure></div>
</section>
<section class="cstats" aria-label="At a glance"><div class="wrap">{stat_html(p["stats"], "stats stats--case")}</div></section>
<div class="wrap cbody">
  <nav class="route" aria-label="Case study sections"><p class="route-title mono">Route</p><ol>{route}</ol></nav>
  <div class="stages">{blocks}</div>
</div>
<nav class="cnext" aria-label="More projects">
  <div class="wrap cnext-in">
    <a class="cn-prev mono" href="{r}work/{prv["slug"]}/"{to(prv["title"], prv["elev"])}>&larr; {E(prv["title"])}</a>
    <a class="cn" href="{r}work/{nxt["slug"]}/"{to(nxt["title"], nxt["elev"])} data-cursor="view">
      <span class="cn-bg" aria-hidden="true">{img(r, nxt["cover"], "")}</span>
      <span class="cn-k mono">Next route &middot; {E(cat_of(nxt)["title"])} &middot; {m(nxt["elev"])}</span>
      <span class="cn-t display">{E(nxt["title"])} {ARROW}</span>
    </a>
    <a class="cn-all mono" href="{r}{c["path"]}/"{to(c["title"], c["elev"])}>All {E(c["title"])} &rarr;</a>
  </div>
</nav>
</main>
{alti()}
'''
    body += footer(r, floor, 'Route end')
    write(f'work/{p["slug"]}/index.html', body)


# ------------------------------------------------------------------------------- about etc.
def temp_at(ft):
    return round(31 - 2 * ft / 1000)


def build_me():
    r = BASE
    pack = ''.join(f'<li class="pouch"><p class="pouch-h mono">{E(h)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in xs)}</ul>'
                   f'<p class="pouch-w mono">{len(xs)} items</p></li>' for h, xs in STACK)
    H = 2000
    d = switchback(H)
    camps = ''
    for i, c in enumerate(CLIMB):
        side = 'r' if i % 2 == 0 else 'l'
        carried = ''.join(f'<li>{E(x)}</li>' for x in c['carried'])
        now = ' camp--now' if c.get('now') else ''
        camps += (f'<li class="camp camp--{side} camp--w{i + 1}{now}" data-elev="{c["ft"]}" data-camp="Camp {i + 1}" style="--k:{i}">'
                  f'<div class="camp-card"><p class="camp-k mono">{"Summit push" if c.get("now") else f"Camp {i + 1}"} &middot; {m(c["ft"])}</p>'
                  f'<p class="camp-year display">{E(c["year"])}</p><h3 class="camp-role">{E(c["role"])}</h3>'
                  f'<p class="camp-wx mono"><span>{E(c["weather"])} &middot; {temp_at(c["ft"])}&deg;C</span><span>Terrain: {E(c["grade"])}</span></p>'
                  f'<p class="camp-c mono">Carried</p><ul class="gear">{carried}</ul></div></li>')
    appr = ''.join(f'<li class="ap"><span class="ap-n display">{i + 1:02d}</span><h3 class="ap-t">{E(a)}</h3><p>{E(b)}</p></li>' for i, (a, b) in enumerate(APPROACH))
    body = head('Me, the climb | Ahad Uddin', 'From Lamka, Manipur to Pune: six-plus years climbing from graphic design into design engineering.', r, 'me', 0)
    body += header(r, 'me', 0, 'Base camp')
    body += f'''<main id="main">
<section class="mhero" data-elev="0" data-camp="Base camp" aria-labelledby="mh-h">
  <div class="wrap mhero-in">
    <p class="phero-k mono">Me &middot; Base camp &middot; 0 ft &middot; Jul 2018 &rarr; now</p>
    <h1 class="phero-title display" id="mh-h"><span class="line"><span>The climb.</span></span></h1>
    <p class="ah-lead">Design Engineer from Lamka, Manipur &mdash; building AI-powered tools and interfaces to solve enterprise bottlenecks.</p>
    <p class="ah-sub">This page climbs upward as you scroll—five career camps from 2018 graphic design to shipping AI copilots, Figma plugins, and enterprise systems.</p>
    <button type="button" class="descend mono" data-scroll="#logbook">{UP}Start climbing</button>
  </div>
  <div class="phero-art"></div>
</section>

<section class="logbook-sec" id="logbook" data-elev="400" data-camp="Logbook" aria-labelledby="lb-h">
  <div class="wrap">
    <article class="logbook">
      <header class="lb-top mono"><span>Logbook &middot; entry 001</span><span>From Lamka {VILLAGE["ft"]:,} ft &rarr; Pune {PUNE["ft"]:,} ft</span><span>{E(HOME_WEATHER)}</span></header>
      <div class="lb-grid">
        <figure class="lb-photo"><div class="pc-img"><img src="{r}assets/images/ahad.jpg" alt="Ahad Uddin" width="800" height="800" loading="lazy" decoding="async"></div>
          <figcaption class="mono">Climber &middot; Ahad Uddin</figcaption></figure>
        <div class="lb-body">
          <h2 class="lb-title display" id="lb-h">Base camp</h2>
          <dl class="lb-dl">
            <div><dt class="mono">Name</dt><dd>Ahad Uddin</dd></div>
            <div><dt class="mono">Role</dt><dd>Design Engineer &middot; AI &amp; Enterprise Tooling</dd></div>
            <div><dt class="mono">Home</dt><dd>{E(VILLAGE["name"])} &middot; {VILLAGE["ft"]:,} ft</dd></div>
            <div><dt class="mono">Studio</dt><dd>Pune, India &middot; {PUNE["ft"]:,} ft</dd></div>
            <div><dt class="mono">On the route</dt><dd>Since Jul 2018 &middot; 6+ years</dd></div>
            <div><dt class="mono">Focus</dt><dd>AI-assisted workflows, Figma plugins, and internal tools for enterprise teams.</dd></div>
          </dl>
          <p class="lb-note">Grew up in Lamka where the Thangjing ridge holds the mist and every road switches back. Living in the hills teaches resourcefulness early: you learn to read the terrain, pack light, and build what&rsquo;s missing so the next person moves faster.</p>
        </div>
      </div>
    </article>
  </div>
</section>

<section class="pack-sec" data-elev="900" data-camp="Pack" aria-labelledby="pk-h">
  <div class="wrap"><div class="tm-head"><h2 class="sec-title display" id="pk-h">What&rsquo;s in my pack</h2><p class="sec-k mono">Packed light &middot; used daily</p></div><ul class="pack">{pack}</ul></div>
</section>

<section class="climb" data-climb aria-labelledby="cl-h">
  <div class="wrap"><h2 class="sec-title display" id="cl-h">Five camps</h2><p class="sec-k mono">Foothills early &middot; steep switchbacks late</p></div>
  <div class="climb-in">
    <svg class="sb" viewBox="0 0 400 {H}" preserveAspectRatio="none" aria-hidden="true" focusable="false" data-switchback>
      <path class="sb-under" d="{d}"/><path class="sb-line" d="{d}" data-sb-path/></svg>
    <span class="sb-marker" aria-hidden="true" data-sb-marker><i></i></span>
    <ol class="camps" data-camps>{camps}</ol>
  </div>
</section>

<section class="msummit" data-elev="{S}" data-camp="{E(SUMMIT["name"])}" aria-labelledby="ms-h">
  {stars(seed=61, n=80, H=500)}
  <div class="wrap msummit-in">
    <p class="phero-k mono">{E(SUMMIT["name"])} &middot; {m(S)} &middot; still ascending</p>
    <h2 class="cta-title display" id="ms-h">Still climbing.</h2>
    <p class="ah-sub">Field rules from the trail so far:</p>
    <ol class="aps">{appr}</ol>
    {basecamp_cta(r)}
  </div>
</section>
</main>
{alti()}
'''
    body += footer(r, S, SUMMIT['name'])
    write('me/index.html', body)


def build_contact():
    r = BASE
    kinds = ['Internal tool or plugin', 'Brand & website', 'Amazon A+ or storefront', 'Design Engineer role', 'Something else']
    chips = ''.join(f'<label class="rchip"><input type="radio" name="kind" value="{E(k)}"{" checked" if i == 0 else ""}><span>{E(k)}</span></label>' for i, k in enumerate(kinds))
    body = head('SOS, say hello | Ahad Uddin', 'Reach Ahad Uddin for design engineering roles, custom Figma tooling, and brand or commerce systems.', r, 'contact', 0)
    body += header(r, 'contact', 0, 'SOS')
    body += f'''<main id="main">
<section class="contact" data-elev="0" data-camp="SOS" aria-labelledby="ct-h2">
  <div class="contact-art" aria-hidden="true"></div>
  <div class="wrap contact-grid">
    <div class="contact-side">
      <p class="phero-k mono">SOS &middot; 0 ft &middot; sea level</p>
      <h1 class="phero-title display" id="ct-h2"><span class="line"><span>SOS.</span></span></h1>
      <p class="ct-lead">No emergency required. Send a flare if you&rsquo;re hiring a Design Engineer or scoping an AI-powered internal tool to solve an enterprise workflow bottleneck—remote, Pune, or Lamka.</p>
      <ul class="ct-links">
        <li><button type="button" class="ct-link" data-noop="Email">Email {ARROW}</button></li>
        <li><button type="button" class="ct-link" data-noop="LinkedIn">LinkedIn {ARROW}</button></li>
        <li><button type="button" class="ct-link" data-noop="GitHub">GitHub {ARROW}</button></li>
        <li><button type="button" class="ct-link" data-noop="Instagram">Instagram {ARROW}</button></li>
      </ul>
      <p class="ct-clock mono"><span class="live-dot" aria-hidden="true"></span>Lamka &harr; Pune &middot; <span data-clock-only>IST</span></p>
    </div>
    <div class="form-card" data-form-card>
      <div class="flare" aria-hidden="true" data-flare><i class="flare-trail"></i><i class="flare-head"></i><i class="flare-burst"></i></div>
      <form class="form" data-demo-form novalidate>
        <p class="form-k mono">Signal base camp</p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required placeholder="Your name"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></div>
        <fieldset class="field"><legend>What are we building?</legend><div class="rchips">{chips}</div></fieldset>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5" required placeholder="Tell me what you're shipping, the timeline, or the team"></textarea></div>
        <p class="form-err" data-form-err role="alert"></p>
        <button class="btn btn--solid btn--lg btn--sos" type="submit" data-magnetic><span class="sos-dot" aria-hidden="true"></span>Send an SOS &middot; say hello</button>
        <p class="form-note">Instant preview dispatch &mdash; direct mail webhook wiring in progress.</p>
      </form>
      <div class="form-ok" data-form-ok hidden tabindex="-1">
        <svg class="beacon" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle class="bc-r bc-r1" cx="60" cy="60" r="20"/><circle class="bc-r bc-r2" cx="60" cy="60" r="20"/><circle class="bc-r bc-r3" cx="60" cy="60" r="20"/><circle class="bc-core" cx="60" cy="60" r="7"/></svg>
        <p class="mono ok-k">Flare spotted &middot; 0 ft</p>
        <h2 class="display ok-t">Signal logged.</h2>
        <p>Thanks, <span data-ok-name>friend</span>. Your note is formatted and ready. Direct inbox routing is being connected—reach out via LinkedIn or GitHub for an immediate reply.</p>
        <button type="button" class="btn btn--ghost" data-form-reset>Send another</button>
      </div>
    </div>
  </div>
</section>
</main>
{alti()}
'''
    body += footer(r, 0, 'Sea level')
    write('contact/index.html', body)


def build_404():
    r = BASE
    body = head('Off trail | Ahad Uddin', 'This route is not on the map.', r, 'lost', 0)
    body += header(r, None, None, 'Off trail')
    body += f'''<main id="main">
<section class="lost-sec" aria-labelledby="l-h">
  <div class="lost-art" aria-hidden="true"></div>
  <div class="wrap lost-in">
    <svg class="compass" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><circle cx="50" cy="50" r="46" fill="none" stroke="currentColor" stroke-width="1"/><circle cx="50" cy="50" r="36" fill="none" stroke="currentColor" stroke-width=".6" stroke-dasharray="2 4"/><g class="needle"><path d="M50 14 L56 50 L50 56 L44 50 Z" class="n-n"/><path d="M50 86 L56 50 L50 44 L44 50 Z" class="n-s"/></g><text x="50" y="9" text-anchor="middle">N</text></svg>
    <p class="phero-k mono">Error 404 &middot; elevation unmapped &middot; BRG ???&deg;</p>
    <h1 class="lost-title display" id="l-h">Off trail.</h1>
    <p class="dr-text">You&rsquo;ve wandered past the cairns into unmarked scrub. Head back to the ridge or browse the full route index.</p>
    <div class="hero-actions"><a class="btn btn--solid" href="{r}"{to("the route", S)} data-magnetic>Back to Mount Iso {ARROW}</a><a class="btn btn--ghost" href="{r}work/"{to("All work", S - 100)} data-magnetic>All work</a></div>
  </div>
</section>
</main>
'''
    body += footer(r)
    write('404.html', body)


if __name__ == '__main__':
    build_home()
    build_work()
    for k in CATS:
        build_category(k)
    build_photo()
    for i in range(len(P)):
        build_case(i)
    build_me()
    build_contact()
    build_404()
    write('assets/favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="5" fill="#101a1c"/><path d="M3.5 18.5 L9.5 8 L12.6 12.8 L15 9.6 L20.5 18.5 Z" fill="none" stroke="#a8d5d2" stroke-width="1.7" stroke-linejoin="round"/></svg>')
    print('built', len(PAGES), 'pages')
