"""Static generator for Portfolio V2 (modeled 1:1 on az-warsaw.webflow.io)."""
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import data  # noqa: E402

E = html.escape
VER = '6'

BRAND_SVG = (
    '<span class="v2-brand-mark" aria-hidden="true">'
    '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 13L8 3l5 10M5.2 9.5h5.6"/></svg></span>'
)

ICO_LAYERS = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 12 12 17 22 12"/><polyline points="2 17 12 22 22 17"/></svg>'
)
ICO_CPU = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/>'
    '<path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/></svg>'
)
ICO_CODE = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>'
)

ARROW_SVG = (
    '<span class="mod-btn-ico" aria-hidden="true">'
    '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 11.5L11.5 4.5M6 4.5h5.5V10"/></svg>'
    '</span>'
)

CUTOUT_SVG = (
    '<svg class="v2-cutout-bg" viewBox="0 0 420 420" aria-hidden="true" focusable="false">'
    '<polygon points="150,24 275,46 346,138 320,255 376,342 292,396 118,396 68,290 124,202 84,108" fill="#bd00ff"/>'
    '<polygon points="164,38 264,58 328,144 304,252 356,332 282,384 128,384 84,288 136,204 102,116" fill="none" stroke="#f4ff54" stroke-width="6" stroke-linejoin="round"/>'
    '<path d="M54 114 L18 82 M46 154 L8 150 M62 192 L24 214" stroke="#f4ff54" stroke-width="2.5" stroke-linecap="round"/>'
    '<path d="M352 104 L388 76 M366 144 L404 140" stroke="#f4ff54" stroke-width="2.5" stroke-linecap="round"/>'
    '</svg>'
)


def by_slug(slug):
    for p in data.P:
        if p['slug'] == slug:
            return p
    raise KeyError(slug)


def write_page(rel_path, content):
    out = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(content)


def echo_line(text):
    t = E(text)
    return (
        f'<span class="v2-echo-line">'
        f'<span class="v2-echo-main">{t}</span>'
        f'<span class="v2-echo-out _1" aria-hidden="true">{t}</span>'
        f'<span class="v2-echo-out _2" aria-hidden="true">{t}</span>'
        f'<span class="v2-echo-out _3" aria-hidden="true">{t}</span>'
        f'<span class="v2-echo-out _4" aria-hidden="true">{t}</span>'
        f'</span>'
    )


def proj_card(p, r, include_cat=False):
    cat_attr = f' data-cat="{E(p["cat"])}"' if include_cat else ''
    badge = p.get('status') or p.get('time') or p['group']
    return (
        f'<a class="v2-proj" href="{r}work/{p["slug"]}/"{cat_attr}>'
        f'<div class="v2-proj-img">'
        f'<img src="{r}assets/{p["cover"]}" alt="{E(p["title"])}" loading="lazy" decoding="async">'
        f'<span class="v2-proj-over" aria-hidden="true">View Case Study &#8599;</span>'
        f'</div>'
        f'<div class="v2-proj-meta">'
        f'<div class="v2-proj-meta-top"><span>{E(p["kind"])}</span><span class="mono">{E(badge)}</span></div>'
        f'<h3 class="v2-proj-t">{E(p["title"])}</h3>'
        f'<p class="v2-proj-d">{E(p["tagline"])}</p>'
        f'</div></a>'
    )


def cta06(r):
    return f'''<section class="v2-cta06">
  <div class="wrap">
    <div class="v2-cta06-card">
      <div class="v2-cta06-copy">
        <span class="v2-eyebrow">2018 &rarr; 2026 &middot; Lamka / Pune</span>
        <h2 class="v2-sec-t">Take Action Today!</h2>
        <p class="v2-sec-s">Open to Design Engineer roles and custom AI tooling builds that turn team bottlenecks into fast, calm interfaces.</p>
        <div class="v2-cta06-btns">
          <a class="mod-btn" href="{r}contact/">Get in Touch {ARROW_SVG}</a>
          <a class="mod-btn-sec" href="{r}work/">Explore All 20</a>
        </div>
      </div>
      <div class="v2-cta06-visual" aria-hidden="true">
        <div class="v2-cta06-main"><img src="{r}assets/shots/r1-dashboard.jpg" alt="" loading="lazy" decoding="async"></div>
        <div class="v2-cta06-float"><img src="{r}assets/shots/localizer-plugin.jpg" alt="" loading="lazy" decoding="async"></div>
      </div>
    </div>
  </div>
</section>'''


def shell(r, title, desc, nav_key, body):
    def nav_link(href, label, key):
        cur = ' aria-current="page"' if nav_key == key else ''
        return f'<a href="{r}{href}"{cur}>{label}</a>'

    return f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}">
  <meta name="color-scheme" content="dark light">
  <script>(function(){{try{{var t=localStorage.getItem('v2-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t;}}catch(e){{}}}})();</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600;700;800&display=swap">
  <link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{r}css/style.css?v={VER}">
</head>
<body>
  <div class="v2-grain" aria-hidden="true"></div>
  <header class="v2-head" data-head>
    <div class="wrap v2-head-in">
      <a class="v2-brand" href="{r}">{BRAND_SVG}Ahad Uddin</a>
      <nav class="v2-nav" aria-label="Primary">
        {nav_link('', 'Home', 'home')}
        {nav_link('work/', 'Work', 'work')}
        {nav_link('about/', 'About', 'about')}
        {nav_link('contact/', 'Contact', 'contact')}
      </nav>
      <div class="v2-head-actions">
        <button class="v2-theme-btn" type="button" data-theme-toggle aria-pressed="false">Dark</button>
        <a class="mod-btn mod-btn--sm v2-head-cta" href="{r}contact/">Get in Touch {ARROW_SVG}</a>
        <button class="v2-burger" type="button" data-burger aria-label="Toggle menu" aria-expanded="false">
          <span class="v2-burger-box" aria-hidden="true">
            <span class="v2-mline _t"></span>
            <span class="v2-mline _m"></span>
            <span class="v2-mline _b"></span>
          </span>
        </button>
      </div>
    </div>
  </header>

  <div class="v2-drawer" data-drawer hidden>
    <a href="{r}">Home</a>
    <a href="{r}work/">Work (20)</a>
    <a href="{r}about/">About</a>
    <a href="{r}contact/">Contact</a>
  </div>

  <main>
{body}
  </main>

  <footer class="v2-foot">
    <div class="wrap">
      <div class="v2-foot-top">
        <span class="v2-eyebrow">Available for Design Engineering &amp; AI Tooling</span>
        <div class="v2-email-holder" data-underline-link>
          <a class="v2-email-link" href="{r}contact/">hello@ahaduddin.com</a>
          <div class="v2-underline" aria-hidden="true"></div>
        </div>
      </div>
      <div class="v2-foot-grid">
        <div class="v2-foot-col">
          <h4>Ahad Uddin</h4>
          <p style="color:var(--muted);font-size:14px;max-width:34ch;">Design Engineer from Lamka, Manipur (24.33&deg; N), based in Pune, India (18.52&deg; N). Building AI workflows, Figma plugins, and brand systems.</p>
        </div>
        <div class="v2-foot-col">
          <h4>Pages</h4>
          <ul>
            <li><a href="{r}">Home</a></li>
            <li><a href="{r}work/">Work (20)</a></li>
            <li><a href="{r}about/">About</a></li>
            <li><a href="{r}contact/">Contact</a></li>
          </ul>
        </div>
        <div class="v2-foot-col">
          <h4>Featured Work</h4>
          <ul>
            <li><a href="{r}work/content-localizer/">Content Localizer</a></li>
            <li><a href="{r}work/r1/">R1 AI Copilot</a></li>
            <li><a href="{r}work/aplus-compliance-checker/">A+ Compliance Checker</a></li>
            <li><a href="{r}work/khodoi/">khodoi</a></li>
          </ul>
        </div>
        <div class="v2-foot-col">
          <h4>Coordinates</h4>
          <ul>
            <li><span class="mono">Lamka &middot; 2,950 ft</span></li>
            <li><span class="mono">Pune &middot; 1,840 ft</span></li>
            <li><span class="mono" data-ist-clock>Lamka / Pune &middot; IST</span></li>
          </ul>
        </div>
      </div>
      <div class="v2-foot-bot">
        <span>&copy; 2026 Ahad Uddin &middot; Design Engineer</span>
        <span class="mono">Portfolio V2</span>
      </div>
    </div>
  </footer>

  <script src="{r}js/vendor/gsap.min.js"></script>
  <script src="{r}js/vendor/ScrollTrigger.min.js"></script>
  <script src="{r}js/vendor/lenis.min.js"></script>
  <script src="{r}js/main.js?v={VER}"></script>
</body>
</html>
'''


def build_home():
    r = ''
    featured = [by_slug(s) for s in ('content-localizer', 'r1', 'aplus-compliance-checker', 'khodoi')]
    cards = ''.join(proj_card(p, r) for p in featured)
    body = f'''    <section class="v2-hero">
      <div class="wrap v2-hero-in">
        <h1 class="v2-hero-title" aria-label="Designing AI tools for real work">
          {echo_line('DESIGNING')}
          {echo_line('AI TOOLS')}
          {echo_line('FOR REAL WORK')}
        </h1>
        <p class="v2-hero-sub">Ahad Uddin &mdash; Design Engineer from Lamka, Manipur. Building AI workflows, Figma plugins, and internal tools that solve enterprise bottlenecks.</p>
        <div class="v2-hero-actions">
          <a class="mod-btn" href="{r}work/">Explore Work {ARROW_SVG}</a>
          <a class="mod-btn-sec" href="{r}about/">Who I Am</a>
        </div>
        <div class="v2-portrait-wrap">
          {CUTOUT_SVG}
          <div class="v2-portrait">
            <img src="{r}assets/images/ahad.jpg" alt="Ahad Uddin, Design Engineer" width="800" height="800" decoding="async">
          </div>
        </div>
      </div>
    </section>

    <section class="v2-about">
      <div class="wrap v2-about-grid">
        <h2 class="v2-about-h">I am a Design<br>Engineer</h2>
        <div class="v2-about-copy">
          <p>Raised in Lamka, Manipur, I design and build the internal tools, AI copilots, and product interfaces that enterprise teams rely on when off-the-shelf software falls short.</p>
          <p>Across six years of graphic systems, brand worlds, and production React &amp; TypeScript, every build starts with the workflow bottleneck and ends in a calm, fast interface.</p>
        </div>
      </div>
    </section>

    <section class="v2-featured">
      <div class="wrap">
        <div class="v2-sec-head">
          <span class="v2-eyebrow">Featured Portfolio Collection</span>
          <h2 class="v2-sec-t">Explore My Featured<br>Tools &amp; Systems</h2>
          <p class="v2-sec-s">Selected AI workflows, Figma plugins, and brand systems shipped from architecture to live DOM.</p>
        </div>
        <div class="v2-proj-grid">{cards}</div>
        <div class="v2-center-cta">
          <a class="mod-btn" href="{r}work/">See All {len(data.P)} {ARROW_SVG}</a>
        </div>
      </div>
    </section>

    <section class="v2-bento-sec">
      <div class="wrap">
        <div class="v2-sec-head">
          <span class="v2-eyebrow">Capabilities</span>
          <h2 class="v2-sec-t">Ship Faster With<br>Custom Tooling</h2>
          <p class="v2-sec-s">Six interlocking capabilities spanning AI automation, internal plugins, and high-converting commerce.</p>
        </div>
        <div class="v2-bento-frame">
          <div class="v2-bento">
            <div class="v2-bcard v2-bcard--text">
              <span class="v2-bico v2-bico--pink">{ICO_LAYERS}</span>
              <h3>AI &amp; Figma Tooling</h3>
              <p>TypeScript plugins and translation pipelines that collapse days of manual artboard rebuilding into one pass.</p>
            </div>
            <a class="v2-bcard v2-bcard--media" href="{r}work/content-localizer/">
              <img src="{r}assets/shots/localizer-plugin.jpg" alt="Content Localizer Figma Plugin" loading="lazy" decoding="async">
            </a>
            <div class="v2-bcard v2-bcard--text">
              <span class="v2-bico v2-bico--lime">{ICO_CPU}</span>
              <h3>Human-in-the-Loop AI</h3>
              <p>Copilots like R1 that audit campaign drift daily and wait for explicit operator approval before execution.</p>
            </div>
            <a class="v2-bcard v2-bcard--media" href="{r}work/khodoi/">
              <img src="{r}assets/shots/khodoi-cover.jpg" alt="Khodoi Brand Identity" loading="lazy" decoding="async">
            </a>
            <div class="v2-bcard v2-bcard--text">
              <span class="v2-bico v2-bico--violet">{ICO_CODE}</span>
              <h3>Production Interfaces</h3>
              <p>Accessible React, Next.js, and GSAP front-ends engineered with 1:1 design-to-DOM parity.</p>
            </div>
            <a class="v2-bcard v2-bcard--media" href="{r}work/antawh/">
              <img src="{r}assets/shots/antawh-home.jpg" alt="Antawh Storefront" loading="lazy" decoding="async">
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="v2-vib-sec">
      <div class="wrap">
        <div class="v2-vib-grid">
          <a class="v2-vib v2-vib--tall" href="{r}work/content-localizer/">
            <div class="v2-vib-copy">
              <h3>Built Inside Figma</h3>
              <p>Custom TypeScript plugins, variable systems, and live canvas tools—including Content Localizer and A+ Compliance Checker.</p>
            </div>
            <svg class="v2-vib-art--figma" viewBox="0 0 280 220" fill="none" stroke="#0f0f0f" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M55 28h46a26 26 0 0 1 0 52H55V28Z"/>
              <path d="M55 80h46a26 26 0 0 1 0 52H55V80Z"/>
              <path d="M55 132h46a26 26 0 0 1 0 52H55a26 26 0 0 1 0-52Z"/>
              <path d="M101 28h46a26 26 0 0 1 0 52h-46V28Z"/>
              <circle cx="127" cy="106" r="26"/>
              <rect x="148" y="101" width="10" height="10" fill="#f4bd3b"/>
              <path d="M158 106L236 146M212 118l46 26-28 46-46-26 28-46Z"/>
              <circle cx="204" cy="146" r="9"/>
            </svg>
          </a>
          <a class="v2-vib v2-vib--blue" href="{r}work/r1/">
            <div class="v2-vib-copy">
              <h3>Human-in-the-Loop AI</h3>
              <p>R1 audits daily campaign drift across accounts and waits for explicit operator sign-off before execution.</p>
            </div>
            <svg class="v2-vib-art--geo" viewBox="0 0 220 200" fill="none" stroke="rgba(255,255,255,.72)" stroke-width="2" aria-hidden="true">
              <circle cx="64" cy="64" r="46"/>
              <line x1="156" y1="12" x2="48" y2="194"/>
              <circle cx="164" cy="54" r="38"/>
              <circle cx="164" cy="140" r="46"/>
              <line x1="164" y1="10" x2="164" y2="194"/>
            </svg>
          </a>
          <a class="v2-vib v2-vib--violet" href="{r}work/">
            <div class="v2-vib-copy">
              <h3>20+ Shipped Systems</h3>
              <p>Six years across khodoi, antawh, moocnu, internal tools, and high-converting storefronts.</p>
            </div>
            <div class="v2-vib-art--shot" aria-hidden="true">
              <img src="{r}assets/shots/localizer-plugin.jpg" alt="" loading="lazy" decoding="async">
            </div>
          </a>
        </div>
      </div>
    </section>

    <section class="v2-acc-sec">
      <div class="wrap">
        <div class="v2-acc-list">
          <details class="v2-acc" open>
            <summary><span>AI &amp; Enterprise Tooling</span><i aria-hidden="true"></i></summary>
            <div class="v2-acc-body">
              <p>Custom Figma plugins, browser-side compliance rule engines, and Claude-assisted copilots built to eliminate repetitive team bottlenecks.</p>
              <a href="{r}work/">Filter Product &amp; Tools &rarr;</a>
            </div>
          </details>
          <details class="v2-acc">
            <summary><span>Brand Systems &amp; Web</span><i aria-hidden="true"></i></summary>
            <div class="v2-acc-body">
              <p>Independent brand worlds (khodoi, antawh, moocnu) and six client web launches engineered for speed and clarity.</p>
              <a href="{r}work/">Explore Web Launches &rarr;</a>
            </div>
          </details>
          <details class="v2-acc">
            <summary><span>Design Systems &amp; UI/UX</span><i aria-hidden="true"></i></summary>
            <div class="v2-acc-body">
              <p>Tokenized Figma component libraries, responsive grids, and interactive prototypes built for zero handoff debt.</p>
              <a href="{r}about/">See Career &amp; Stack &rarr;</a>
            </div>
          </details>
          <details class="v2-acc">
            <summary><span>Amazon A+ &amp; Storefronts</span><i aria-hidden="true"></i></summary>
            <div class="v2-acc-body">
              <p>High-velocity marketplace storytelling and brand stores for Alpino, Foxtale, Lumos Learning, and DryGoods.</p>
              <a href="{r}work/">Explore eCommerce &rarr;</a>
            </div>
          </details>
        </div>
      </div>
    </section>

    <section class="v2-rib-sec">
      <div class="wrap">
        <div class="v2-rib-card">
          <div class="v2-rib-copy">
            <h2>Custom AI tooling built around your team&rsquo;s real bottlenecks</h2>
            <p>Have a repetitive Figma, localization, QA, or operations workflow slowing everyone down? Let&rsquo;s scope a focused tool and ship it fast &mdash; <a href="{r}contact/">hello@ahaduddin.com</a></p>
          </div>
          <div class="v2-rib-art" aria-hidden="true">
            <svg class="v2-rib-svg" viewBox="0 0 340 240" fill="none">
              <defs>
                <linearGradient id="v2rib" x1="20" y1="40" x2="320" y2="180" gradientUnits="userSpaceOnUse">
                  <stop offset="0%" stop-color="#ffb800"/>
                  <stop offset="48%" stop-color="#ff2e00"/>
                  <stop offset="100%" stop-color="#ff007a"/>
                </linearGradient>
              </defs>
              <path d="M56 36C28 118 32 178 72 184C112 190 144 96 176 74C208 52 146 186 196 196C246 206 306 116 286 78C268 44 218 112 246 138C270 160 302 146 312 128" stroke="url(#v2rib)" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M56 36C28 118 32 178 72 184C112 190 144 96 176 74C208 52 146 186 196 196C246 206 306 116 286 78" stroke="rgba(255,255,255,.28)" stroke-width="6" stroke-linecap="round"/>
            </svg>
          </div>
        </div>
      </div>
    </section>

    {cta06(r)}'''
    write_page('index.html', shell(r, 'Ahad Uddin · Design Engineer · Portfolio V2', 'Ahad Uddin — Design Engineer building AI workflows, Figma plugins, and enterprise tools.', 'home', body))


def build_work():
    r = '../'
    cards = ''.join(proj_card(p, r, include_cat=True) for p in data.P)
    n_prod = sum(1 for p in data.P if p['cat'] == 'product')
    n_web = sum(1 for p in data.P if p['cat'] == 'web')
    n_ecom = sum(1 for p in data.P if p['cat'] == 'ecom')
    body = f'''    <section class="v2-phero">
      <div class="wrap">
        <span class="v2-eyebrow" data-load>Portfolio Archive &middot; {len(data.P)} Projects</span>
        <h1 class="v2-h1" data-load>Explore My Creative Work</h1>
        <p class="v2-sec-s" data-load>AI-assisted internal tools, independent brand worlds, client web launches, and marketplace storefronts.</p>
      </div>
    </section>

    <section class="v2-featured" style="padding-top:0">
      <div class="wrap">
        <div class="v2-filters" role="group" aria-label="Filter projects by discipline">
          <button class="v2-filter-btn" type="button" data-filter="all" aria-pressed="true">All ({len(data.P)})</button>
          <button class="v2-filter-btn" type="button" data-filter="product" aria-pressed="false">Product &amp; AI Tools ({n_prod})</button>
          <button class="v2-filter-btn" type="button" data-filter="web" aria-pressed="false">Websites &amp; Brands ({n_web})</button>
          <button class="v2-filter-btn" type="button" data-filter="ecom" aria-pressed="false">Amazon &amp; eCom ({n_ecom})</button>
        </div>
        <div class="v2-proj-grid">{cards}</div>
      </div>
    </section>

    <section class="v2-rib-sec">
      <div class="wrap">
        <div class="v2-rib-card">
          <div class="v2-rib-copy">
            <h2>Custom AI tooling built around your team&rsquo;s real bottlenecks</h2>
            <p>Have a repetitive Figma, localization, QA, or operations workflow slowing everyone down? Let&rsquo;s scope a focused tool and ship it fast &mdash; <a href="{r}contact/">hello@ahaduddin.com</a></p>
          </div>
          <div class="v2-rib-art" aria-hidden="true">
            <svg class="v2-rib-svg" viewBox="0 0 340 240" fill="none">
              <defs>
                <linearGradient id="v2rib" x1="20" y1="40" x2="320" y2="180" gradientUnits="userSpaceOnUse">
                  <stop offset="0%" stop-color="#ffb800"/>
                  <stop offset="48%" stop-color="#ff2e00"/>
                  <stop offset="100%" stop-color="#ff007a"/>
                </linearGradient>
              </defs>
              <path d="M56 36C28 118 32 178 72 184C112 190 144 96 176 74C208 52 146 186 196 196C246 206 306 116 286 78C268 44 218 112 246 138C270 160 302 146 312 128" stroke="url(#v2rib)" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M56 36C28 118 32 178 72 184C112 190 144 96 176 74C208 52 146 186 196 196C246 206 306 116 286 78" stroke="rgba(255,255,255,.28)" stroke-width="6" stroke-linecap="round"/>
            </svg>
          </div>
        </div>
      </div>
    </section>

    {cta06(r)}'''
    write_page('work/index.html', shell(r, 'Work · Ahad Uddin · Portfolio V2', 'All 20 projects by Ahad Uddin: AI tools, Figma plugins, brand systems, and storefronts.', 'work', body))


def build_cases():
    r = '../../'
    for idx, p in enumerate(data.P):
        stats_html = ''
        if p.get('stats'):
            items = ''.join(
                f'<div><div class="v2-stat-n">{E(n)}{E(u)}</div><div class="v2-stat-l">{E(l)}</div></div>'
                for n, u, l in p['stats']
            )
            stats_html = f'<div class="v2-case-stats" data-load>{items}</div>'

        stages_html = ''
        for k, (st_t, st_d) in (p.get('stages') or {}).items():
            stages_html += (
                f'<article class="v2-stage">'
                f'<span class="v2-stage-k mono">{E(k)}</span>'
                f'<h3>{E(st_t)}</h3>'
                f'<p>{E(st_d)}</p>'
                f'</article>'
            )
        if not stages_html:
            stages_html = (
                f'<article class="v2-stage">'
                f'<span class="v2-stage-k mono">overview</span>'
                f'<h3>{E(p["title"])}</h3>'
                f'<p>{E(p["tagline"])}</p>'
                f'</article>'
            )

        gallery_html = ''
        for src, cap, lay in (p.get('gallery') or []):
            cls = 'v2-gshot v2-gshot--wide' if lay == 'wide' else 'v2-gshot'
            gallery_html += (
                f'<figure class="{cls}">'
                f'<img src="{r}assets/{src}" alt="{E(cap)}" loading="lazy" decoding="async">'
                f'<figcaption>{E(cap)}</figcaption>'
                f'</figure>'
            )

        others = [data.P[(idx + 1) % len(data.P)], data.P[(idx + 2) % len(data.P)]]
        other_cards = ''.join(proj_card(o, r) for o in others)
        gear = ', '.join(p.get('gear', []))

        body = f'''    <section class="v2-phero">
      <div class="wrap">
        <span class="v2-eyebrow" data-load>{E(p["group"])} &middot; {E(p["kind"])}</span>
        <h1 class="v2-h1" data-load>{E(p["title"])}</h1>
        <p class="v2-sec-s" data-load>{E(p["tagline"])}</p>
        <div class="v2-case-meta" data-load>
          <span class="v2-chip">Role: {E(p["role"])}</span>
          <span class="v2-chip">Status: {E(p.get("status") or p.get("time") or "Shipped")}</span>
          <span class="v2-chip">Stack: {E(gear)}</span>
        </div>
        {stats_html}
      </div>
    </section>

    <section style="padding-bottom:clamp(40px,6vw,72px)">
      <div class="wrap">
        <div class="v2-case-hero-img" data-load>
          <img src="{r}assets/{p["cover"]}" alt="{E(p["title"])}" decoding="async">
        </div>
        <div class="v2-case-story">
          <aside class="v2-case-sticky">
            <span class="v2-eyebrow" style="margin-bottom:2px">Project Overview</span>
            <h2 style="font-size:22px;font-weight:500;letter-spacing:-.02em">{E(p["title"])}</h2>
            <p style="font-size:14px;color:var(--muted)">{E(p["tagline"])}</p>
            <div style="border-top:1px solid var(--border);padding-top:12px;font-size:13px;color:var(--muted)">
              <div><strong style="color:var(--text)">Category:</strong> {E(data.CATS[p["cat"]]["title"])}</div>
              <div><strong style="color:var(--text)">Role:</strong> {E(p["role"])}</div>
              <div><strong style="color:var(--text)">Tools:</strong> {E(gear)}</div>
            </div>
            <a class="mod-btn mod-btn--sm" href="{r}work/" style="margin-top:6px;align-self:flex-start">All Projects {ARROW_SVG}</a>
          </aside>
          <div class="v2-case-stages">{stages_html}</div>
        </div>
        <div class="v2-case-gallery">{gallery_html}</div>
      </div>
    </section>

    <section class="v2-featured" style="border-top:1px solid var(--border)">
      <div class="wrap">
        <div class="v2-sec-head">
          <span class="v2-eyebrow">Keep Exploring</span>
          <h2 class="v2-sec-t">Other Projects</h2>
        </div>
        <div class="v2-proj-grid">{other_cards}</div>
      </div>
    </section>'''
        write_page(f'work/{p["slug"]}/index.html', shell(r, f'{p["title"]} · Ahad Uddin · Portfolio V2', p['tagline'], 'work', body))


def build_about():
    r = '../'
    pillars = ''.join(
        f'<div class="v2-pillar"><span class="v2-pillar-n mono">0{i+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for i, (t, d) in enumerate(data.APPROACH)
    )
    career = ''.join(
        f'<div class="v2-career-row"><span class="v2-career-yr mono">{E(yr)}</span><span class="v2-career-role">{E(role)}</span><span class="mono" style="font-size:12px;color:var(--faint)">{int(pct*100)}%</span></div>'
        for yr, role, pct in data.CAREER
    )
    clients = ''.join(
        f'<span class="v2-client-chip">{E(c)}</span>'
        for c in ('Alpino', 'Foxtale', 'Lumos Learning', 'DryGoods', 'khodoi', 'antawh', 'moocnu', 'Klin', 'Sova', 'Velmora')
    )
    body = f'''    <section class="v2-abhero">
      <div class="wrap">
        <div class="v2-who-top">
          <div class="v2-who-meta">
            <p data-load style="font-size:13px;color:var(--muted);max-width:28ch">From Lamka, Manipur to Pune &mdash; six years building systems and tools.</p>
            <div class="v2-who-cols" data-load>
              <div>
                <h4>My Profile</h4>
                <p>Design Engineer shipping AI workflows, Figma plugins, and React interfaces.</p>
              </div>
              <div>
                <h4>Tools &amp; Craft</h4>
                <p>Turning repetitive enterprise friction into calm, fast internal software.</p>
              </div>
            </div>
            <h1 class="v2-who-h1" data-load>WHO I AM</h1>
          </div>
          <div class="v2-who-photo-box" data-load>
            <div class="v2-who-photo">
              <img src="{r}assets/images/ahad.jpg" alt="Ahad Uddin, Design Engineer" width="800" height="800" decoding="async">
              <svg class="v2-who-overlay" viewBox="0 0 400 300" preserveAspectRatio="none" aria-hidden="true">
                <polygon points="74,24 102,42 128,16 122,52 152,64 114,76 118,108 92,84 62,98 78,66 48,50 82,46" fill="#f4ff54"/>
                <polygon points="104,54 148,46 178,72 162,114 114,116 92,88" fill="#e86bff" opacity=".92"/>
                <polygon points="84,126 116,136 92,196 106,214 68,268 58,256 76,204 62,188" fill="#52ff59" opacity=".9"/>
              </svg>
            </div>
            <div class="v2-who-links">
              <a href="{r}work/">View Projects</a>
              <a href="{r}contact/">Contact Me</a>
            </div>
          </div>
        </div>
        <div class="v2-who-lead">
          <p>I&rsquo;m a Design Engineer who turns workflow bottlenecks into fast, reliable tools. Raised in Lamka, Manipur, I build AI copilots, Figma plugins, and interfaces teams actually enjoy using.</p>
          <p>I combine six years of graphic systems, brand worlds, and production React &amp; TypeScript so every idea ships with clarity and zero handoff debt.</p>
        </div>
        <div style="text-align:center;margin-top:44px">
          <span style="font-size:18px;font-weight:500;color:var(--muted)">A Journey into Design Engineering</span>
        </div>
      </div>
    </section>

    <section class="v2-about">
      <div class="wrap v2-about-grid">
        <h2 class="v2-about-h">Turning friction<br>into fast tools</h2>
        <div class="v2-about-copy">
          <p>Over six years of leading graphic teams, building independent brand worlds, and shipping production React &amp; TypeScript, I noticed the biggest leverage wasn't another slide deck—it was building the tool itself.</p>
          <p>Whether it's a Figma plugin that localizes six markets in one pass, a browser-side compliance engine, or an AI copilot that flags drift before launch, every build keeps humans firmly in control.</p>
        </div>
      </div>
    </section>

    <section class="v2-featured" style="padding-top:16px">
      <div class="wrap">
        <div class="v2-sec-head">
          <span class="v2-eyebrow">Principles</span>
          <h2 class="v2-sec-t">How I Build</h2>
        </div>
        <div class="v2-pillars">{pillars}</div>
      </div>
    </section>

    <section class="v2-featured" style="padding-top:16px">
      <div class="wrap">
        <div class="v2-sec-head">
          <span class="v2-eyebrow">2018 &rarr; 2026</span>
          <h2 class="v2-sec-t">Career Trajectory</h2>
        </div>
        <div class="v2-career-list">{career}</div>
      </div>
    </section>

    <section class="v2-featured" style="padding-top:16px">
      <div class="wrap">
        <div class="v2-sec-head">
          <span class="v2-eyebrow">Selected Brands &amp; Launches</span>
          <h2 class="v2-sec-t">Teams &amp; Worlds Shipped</h2>
        </div>
        <div class="v2-clients">{clients}</div>
      </div>
    </section>

    <section class="v2-rib-sec">
      <div class="wrap">
        <div class="v2-rib-card">
          <div class="v2-rib-copy">
            <h2>Custom AI tooling built around your team&rsquo;s real bottlenecks</h2>
            <p>Have a repetitive Figma, localization, QA, or operations workflow slowing everyone down? Let&rsquo;s scope a focused tool and ship it fast &mdash; <a href="{r}contact/">hello@ahaduddin.com</a></p>
          </div>
          <div class="v2-rib-art" aria-hidden="true">
            <svg class="v2-rib-svg" viewBox="0 0 340 240" fill="none">
              <defs>
                <linearGradient id="v2rib" x1="20" y1="40" x2="320" y2="180" gradientUnits="userSpaceOnUse">
                  <stop offset="0%" stop-color="#ffb800"/>
                  <stop offset="48%" stop-color="#ff2e00"/>
                  <stop offset="100%" stop-color="#ff007a"/>
                </linearGradient>
              </defs>
              <path d="M56 36C28 118 32 178 72 184C112 190 144 96 176 74C208 52 146 186 196 196C246 206 306 116 286 78C268 44 218 112 246 138C270 160 302 146 312 128" stroke="url(#v2rib)" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M56 36C28 118 32 178 72 184C112 190 144 96 176 74C208 52 146 186 196 196C246 206 306 116 286 78" stroke="rgba(255,255,255,.28)" stroke-width="6" stroke-linecap="round"/>
            </svg>
          </div>
        </div>
      </div>
    </section>

    {cta06(r)}'''
    write_page('about/index.html', shell(r, 'About · Ahad Uddin · Portfolio V2', 'About Ahad Uddin — Design Engineer from Lamka, Manipur, based in Pune.', 'about', body))


def build_contact():
    r = '../'
    body = f'''    <section class="v2-contact-sec">
      <div class="wrap v2-contact-grid">
        <div class="v2-contact-sticky">
          <span class="v2-eyebrow" data-load>Get in Touch</span>
          <h1 class="v2-h1" data-load>We Would Love to Hear From You</h1>
          <p class="v2-sec-s" data-load style="text-align:left;margin-top:8px">Available for Design Engineer roles, custom AI workflow tooling, and Figma plugin systems.</p>
          <div class="v2-email-holder" data-underline-link data-load style="margin-top:14px">
            <a class="v2-email-link" style="font-size:clamp(1.25rem,2.4vw,1.9rem)" href="mailto:hello@ahaduddin.com">hello@ahaduddin.com</a>
            <div class="v2-underline" aria-hidden="true"></div>
          </div>
          <div class="mono" data-load style="font-size:12.5px;color:var(--faint);display:flex;flex-direction:column;gap:4px;margin-top:8px">
            <span>Lamka, Manipur &middot; 24.33&deg; N, 93.70&deg; E</span>
            <span>Pune, India &middot; 18.52&deg; N, 73.86&deg; E</span>
            <span data-ist-clock>Lamka / Pune &middot; IST</span>
          </div>
        </div>

        <div class="v2-form-card" data-load>
          <form data-contact-form style="display:flex;flex-direction:column;gap:18px">
            <div class="v2-field">
              <label for="c-name">Name</label>
              <input id="c-name" name="name" type="text" placeholder="Your name" required>
            </div>
            <div class="v2-field">
              <label for="c-email">Email</label>
              <input id="c-email" name="email" type="email" placeholder="you@company.com" required>
            </div>
            <div class="v2-field">
              <label for="c-scope">What are we building?</label>
              <select id="c-scope" name="scope">
                <option value="Design Engineer Role">Design Engineer Role</option>
                <option value="AI & Internal Tooling">AI &amp; Internal Tooling</option>
                <option value="Figma Plugin">Figma Plugin</option>
                <option value="Brand & Web Launch">Brand &amp; Web Launch</option>
              </select>
            </div>
            <div class="v2-field">
              <label for="c-msg">Message</label>
              <textarea id="c-msg" name="message" rows="5" placeholder="Tell me about the bottleneck or project..." required></textarea>
            </div>
            <div>
              <button class="mod-btn" type="submit">Send Message {ARROW_SVG}</button>
            </div>
          </form>
          <div class="v2-form-ok" data-form-ok hidden>
            <span class="v2-eyebrow" style="margin-bottom:0">Message Received</span>
            <h3 style="font-size:22px;font-weight:500">Thanks for reaching out.</h3>
            <p style="font-size:14px;color:var(--muted)">Your note is logged. You can also reach me directly at <a href="mailto:hello@ahaduddin.com" style="color:var(--primary)">hello@ahaduddin.com</a>.</p>
            <div><button class="mod-btn-sec" type="button" data-form-reset>Send Another</button></div>
          </div>
        </div>
      </div>
    </section>'''
    write_page('contact/index.html', shell(r, 'Contact · Ahad Uddin · Portfolio V2', 'Contact Ahad Uddin for Design Engineering and AI tooling builds.', 'contact', body))


def build_404():
    r = ''
    body = f'''    <section class="v2-404">
      <div class="wrap" style="display:flex;flex-direction:column;align-items:center">
        <div class="v2-404-hero" aria-label="404 Not Found">
          <span class="v2-404-num">4</span>
          <svg class="v2-404-badge" viewBox="0 0 220 200" fill="none" aria-hidden="true">
            <polygon points="110,16 122,42 146,24 138,56 82,56 74,24 98,42" fill="#f4ff54"/>
            <polygon points="58,64 14,34 26,70 10,80 34,94 22,110 64,102" fill="#ff6ec7"/>
            <polygon points="162,64 206,34 194,70 210,80 186,94 198,110 156,102" fill="#ff6ec7"/>
            <polygon points="110,184 52,126 56,78 90,64 110,84 130,64 164,78 168,126" fill="#9b72f5"/>
          </svg>
          <span class="v2-404-num">4</span>
        </div>
        <p class="v2-sec-s" style="margin-top:20px">It looks like this route is off the map &mdash; head back to the main portfolio.</p>
        <div class="v2-center-cta" style="margin-top:24px">
          <a class="mod-btn" href="{r}">Back home {ARROW_SVG}</a>
        </div>
        <div class="v2-404-brands" aria-hidden="true">
          <span>Alpino</span><span>Foxtale</span><span>Lumos</span><span>DryGoods</span><span>khodoi</span><span>antawh</span>
        </div>
      </div>
    </section>'''
    write_page('404.html', shell(r, '404 · Ahad Uddin · Portfolio V2', 'Page not found.', '', body))


if __name__ == '__main__':
    build_home()
    build_work()
    build_cases()
    build_about()
    build_contact()
    build_404()
    print(f'built {len(data.P) + 5} pages in Portfolio V2')
