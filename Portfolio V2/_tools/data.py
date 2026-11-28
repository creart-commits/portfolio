"""Project data for AP1 (Ahad Uddin's portfolio).

All copy, coordinates, elevations, and project narratives are authored for Ahad Uddin
(from Lamka, Manipur; based in Pune, India).
"""

DUMMY = False
DUMMY_FIELDS = ()


# ---- altitude config (ONE place) --------------------------------------------------------------
# Real-world elevation anchors:
#   Mount Iso (Tenipu), Manipur's highest peak: 9,823 ft (2,994 m)
#   Thangjing Range, overlooking Lamka: 6,918 ft (2,109 m)
#   Lamka (Churachandpur), Manipur: 2,950 ft (~900 m) — 24.33° N, 93.70° E
#   Pune, Maharashtra: 1,840 ft (~560 m) — 18.52° N, 73.86° E
SUMMIT = dict(name='Mount Iso', ft=9823)
VILLAGE = dict(name='Lamka, Manipur', ft=2950)
PUNE = dict(name='Pune', ft=1840)
HOME_WEATHER = 'Lamka 24.33\u00b0 N · Pune 18.52\u00b0 N'
S = SUMMIT['ft']

CATS = {
    'product': dict(title='Product Design', short='Product', path='product-design', elev=9400,
                    line='AI-assisted plugins, rule engines, and human-in-the-loop copilots built to solve enterprise bottlenecks.',
                    camp='High Crest'),
    'web': dict(title='Websites', short='Websites', path='web-design', elev=5400,
                line='Independent brand worlds and fast-shipping client sites from first mark to live DOM.',
                camp='Treeline'),
    'ecom': dict(title='Amazon/Ecom', short='Ecom', path='amazon-ecom', elev=800,
                 line='A+ modules and brand storefronts tuned for the three-second thumb scroll.',
                 camp='Sea Level'),
}

M = 'shots/'   # assets/shots
I = 'images/'  # assets/images

# ---- projects ---------------------------------------------------------------------------------
# gallery item: (src, caption, layout)  layout: wide | half | crop:<x%>:<y%>:<zoom>
P = []


def add(**k):
    P.append(k)


# Product Design ------------------------------------------------------------------------------
add(slug='content-localizer', title='Content Localizer', cat='product', group='Tools', kind='Figma plugin',
    status='Built', status_key='built', time=None, elev=9200,
    cover=M + 'localizer-plugin.jpg',
    tagline='Six markets, one master file, zero manual rebuilding.',
    role='Architecture, build, interface',
    stats=[('6', '', 'languages in one pass'), ('24', '', 'text layers per run'), ('1', '-click', 'overflow refit')],
    gallery=[(M + 'localizer-plugin.jpg', 'Plugin panel running over a live A+ layout', 'wide'),
             (M + 'localizer-grid.jpg', 'One master frame fanned out into six locales with Arabic mirrored', 'wide'),
             (M + 'localizer-plugin.jpg', 'Per-language fit checks and status indicators', 'crop:92:40:2.3'),
             (M + 'localizer-grid.jpg', 'Automatic RTL mirroring for Arabic modules', 'crop:50:78:2.1')],
    stages=dict(
        problem=('Ten modules times six languages equals sixty headaches.',
                 'Every European and Middle-Eastern marketplace launch meant duplicating A+ files by hand, pasting translations line by line, and hunting down clipped headlines.'),
        constraint=('Zero context switching.',
                    'The team lives in Figma. Exporting CSVs or learning a separate localization suite would never stick—it had to run directly inside the active canvas.'),
        architecture=('Walk, batch, mirror, flag.',
                      'The plugin traverses selected frames, batches every text node to a translation proxy, writes localized strings back in place, flips Arabic layouts to RTL, and flags bounding-box overflow.'),
        build=('TypeScript, Figma API, and a thin proxy.',
               'The pipeline came first: node traversal, character-count heuristics, and reliable write-backs. Only after sixty test modules held their grid did the panel get its polish.'),
        design=('Reads like a pre-flight checklist.',
                'Each target locale is a single row with a clear pass/overflow state. Designers click straight to a broken text box instead of scanning artboards.'),
        outcome=('Localization became a two-minute review.',
                 'Instead of spending days rebuilding identical frames, designers verify tone and spacing and ship the whole set together.')),
    )
add(slug='aplus-compliance-checker', title='A+ Compliance Checker', cat='product', group='Tools', kind='Web tool',
    status='Planned', status_key='planned', time=None, elev=8900,
    cover=M + 'compliance-report.jpg',
    tagline='Spot the Amazon rejection before the review queue does.',
    role='Architecture, build, interface',
    stats=[('12', '', 'policy checks per module'), ('10', 's', 'target scan time'), ('0', '', 'assets sent off-device')],
    gallery=[(M + 'compliance-report.jpg', 'Pre-submission compliance report concept', 'wide'),
             (M + 'compliance-upload.jpg', 'Rule-set selector and local dropzone', 'wide'),
             (M + 'compliance-report.jpg', 'Flagged claim with compliant rewrite suggestion', 'crop:82:48:2.2'),
             (M + 'compliance-report.jpg', 'Automated dimension and legibility checks', 'crop:30:52:2')],
    stages=dict(
        problem=('A single banned word burns three days.',
                 'Amazon A+ rejections rarely come from bad design—they come from a tiny unverified claim, a crispness check, or mobile text dipping below readable threshold.'),
        constraint=('Private brand files, shifting rules.',
                    'Unreleased product renders cannot leave the browser for heavy cloud storage, and marketplace policy rules change faster than app releases.'),
        architecture=('Client-side inspection, decoupled rules.',
                      'Dimension, contrast, and text-size checks run locally in the browser; copy rules live in a lightweight JSON schema that updates without touching the core app.'),
        build=('Next.js and a modular TypeScript rule engine.',
               'Scoped for immediate build: drag-and-drop module strips, instant pass/warn/fail grading, and inline copy rewrites.'),
        design=('Three states, zero ambiguity.',
                'Pass, review, or fix—each flag pins directly onto the offending module area with the exact reason and a clean alternative.'),
        outcome=('Built to cut review loops in half.',
                 'Currently in active scoping; the goal is catching 90% of preventable rejections before a brand manager ever hits submit.')),
    )
add(slug='r1', title='R1', cat='product', group='Tools', kind='Amazon Ads assistant',
    status='In development, private', status_key='dev', time=None, elev=8600,
    cover=M + 'r1-dashboard.jpg',
    tagline='An ads co-pilot that shows its math and waits for your yes.',
    role='Architecture, build, interface',
    stats=[('4', '', 'signal categories'), ('100', '%', 'human-approved changes'), ('1', '', 'brand in private beta')],
    gallery=[(M + 'r1-dashboard.jpg', 'Daily bid drift and waste overview', 'wide'),
             (M + 'r1-chat.jpg', 'Natural-language query with one-click approval queue', 'wide'),
             (M + 'r1-dashboard.jpg', 'Pending bid adjustments with reasoning', 'crop:86:58:2.2'),
             (M + 'r1-chat.jpg', 'Proposed keyword negations and budget shifts', 'crop:40:38:2')],
    stages=dict(
        problem=('Ad accounts bleed slowly between weekly audits.',
                 'Search terms drift, bids creep, and wasted spend hides in long-tail campaigns—catching it every morning takes hours of spreadsheet squinting.'),
        constraint=('Autonomous analysis, manual trigger.',
                    'No brand wants an algorithm quietly burning budget overnight. R1 can read and reason freely, but it never mutates a live campaign without explicit sign-off.'),
        architecture=('Ingest, surface anomalies, queue actions.',
                      'Daily campaign metrics flow into pattern detectors that package every bid or negative-keyword recommendation as an auditable card.'),
        build=('Private beta for one live catalog.',
               'Running behind closed doors on real SKU structures while tuning signal-to-noise before opening wider access.'),
        design=('Calm over cockpit clutter.',
                'One morning briefing, a tight queue of reasoned cards, and a plain-English thread to interrogate any number.'),
        outcome=('In active field testing.',
                 'Refining recommendation accuracy with real operator feedback before public release.')),
    )

# Web Design: own brands --------------------------------------------------------------------
add(slug='khodoi', title='khodoi', cat='web', group='Own brands', kind='Brand identity and collateral',
    time=None, elev=5200, cover=M + 'khodoi-cover.jpg',
    tagline='A quiet label built from geometry, two scripts, and paper.',
    role='Brand, design, build',
    stats=[('7', '', 'core colour tokens'), ('2', '', 'scripts, Latin & Arabic'), ('5', '', 'bespoke pattern grids')],
    gallery=[(M + 'khodoi-cover.jpg', 'Monogram mark, hang tags, and tactile print stock', 'wide'),
             (M + 'khodoi-system.jpg', 'Dual-script wordmark, palette, and email header', 'wide'),
             ('brand/khodoi-template-business-card-front.jpg', 'Business card, front', 'half'),
             ('brand/khodoi-template-hang-tag-front.jpg', 'Woven & printed hang tag', 'half'),
             ('brand/khodoi-template-email-header.jpg', 'Transactional email header', 'wide')],
    stages=None)
add(slug='antawh', title='antawh', cat='web', group='Own brands', kind='Brand identity and storefront',
    time=None, elev=5000, cover=M + 'antawh-home.jpg',
    tagline='Heat from the Manipur hills, bottled without checkout friction.',
    role='Brand, design, build',
    stats=[('1', '', 'tap to order on WhatsApp'), ('0', '', 'gateway fees'), ('3', '', 'lean page templates')],
    gallery=[(M + 'antawh-home.jpg', 'Hero jar presentation and heat scale', 'wide'),
             (M + 'antawh-product.jpg', 'Single-origin chili product breakdown', 'half'),
             (M + 'antawh-mobile.jpg', 'Mobile WhatsApp order flow', 'phone'),
             (M + 'antawh-about.jpg', 'Hill-grown origin story', 'wide')],
    stages=None)
add(slug='moocnu', title='moocnu', cat='web', group='Own brands', kind='Brand identity and preview store',
    time=None, elev=4800, cover=M + 'moocnu-home.jpg',
    tagline='Warm gold finish, tested under day and night light before you DM.',
    role='Brand, design, build',
    stats=[('1', '', 'tap to order on Instagram'), ('4', '', 'editorial templates'), ('2', '', 'live lighting modes')],
    gallery=[(M + 'moocnu-home.jpg', 'Editorial storefront opening', 'wide'),
             (M + 'moocnu-shop.jpg', 'Curated piece grid', 'half'),
             (M + 'moocnu-mobile.jpg', 'Mobile lookbook and DM handoff', 'phone'),
             (M + 'moocnu-product.jpg', 'Detail view with finish notes', 'wide')],
    stages=None)

# Web Design: client sites -------------------------------------------------------------------
_web = [('themescart', 'themescart', '2 weeks', 'themescart.jpg', 'A digital theme marketplace structured so the work sells itself.'),
        ('eat-anytime', 'Eat Anytime', '2 weeks', 'eatanytime.jpg', 'High-energy snack storefront built for fast mobile browsing.'),
        ('turet', 'Turet', '3 weeks', 'turet.jpg', 'Hardware-forward layout where product geometry leads every scroll.'),
        ('addmatrix', 'addMatrix', '2 weeks', 'addmatrix.jpg', 'B2B services architecture with zero fluff and one clear next step.'),
        ('ofsign', 'Ofsign', '2 weeks', 'ofsign.jpg', 'Expressive colour locked inside a disciplined Swiss grid.'),
        ('electronify', 'Electronify', '3 weeks', 'electronify.jpg', 'Dense technical specs translated into calm, scannable blocks.')]
for i, (slug, title, time, img, tag) in enumerate(_web):
    add(slug=slug, title=title, cat='web', group='Client sites', kind='Web design', time=time,
        elev=4500 - i * 200, cover=I + img, tagline=tag, role='Design lead',
        stats=[(time.split()[0], ' wks', 'start to handoff'), ('8', '', 'page templates'), ('3', '', 'responsive breakpoints')],
        gallery=[(I + img, 'Published desktop view', 'wide'),
                 (I + img, 'Component spacing and type hierarchy', 'crop:50:42:1.9'),
                 (I + img, 'Interactive card & CTA detail', 'crop:62:62:2.2')],
        stages=None)

# Amazon/Ecom --------------------------------------------------------------------------------
_ecom = [('drygoods', 'DryGoods', 'Amazon catalog and A+ content', '1 week', 'drygoods.jpg', 'A+ content', 'Everyday pantry staples given shelf authority.'),
         ('foxtale', 'Foxtale', 'Amazon A+ content', '1 week', 'foxtale.jpg', 'A+ content', 'Active ingredients up front, skincare claims crystal clear.'),
         ('aravi-organics', 'Aravi Organics', 'Amazon A+ content', '1 week', 'aravi.jpg', 'A+ content', 'Botanical restraint paired with sharp benefit callouts.'),
         ('alpino', 'Alpino', 'Amazon storefront', '3 weeks', 'alpino.jpg', 'Storefronts', 'A deep nutrition line organized into one effortless browse.'),
         ('lumos-learning', 'Lumos Learning', 'Amazon storefront', '3 weeks', 'lumos.jpg', 'Storefronts', 'Dozens of workbooks sorted the way parents actually shop.'),
         ('shishu', 'Shishu', 'Amazon storefront', '1 week', 'shishu.jpg', 'Storefronts', 'Warm, gentle baby-care aisles built for tired parents.'),
         ('ethora', 'Ethora', 'Amazon storefront', '1 week', 'ethora.jpg', 'Storefronts', 'Quiet visual breathing room in a loud marketplace.'),
         ('blamblack', 'Blamblack', 'Amazon storefront', '1 week', 'blamblack.jpg', 'Storefronts', 'High-contrast typography with the product dead center.')]
for i, (slug, title, kind, time, img, group, tag) in enumerate(_ecom):
    aplus = group == 'A+ content'
    add(slug=slug, title=title, cat='ecom', group=group, kind=kind, time=time, elev=700 - i * 70,
        cover=I + img, tagline=tag, role='Design lead',
        stats=([('7', '', 'A+ modules'), ('970', ' px', 'module canvas'), (time.split()[0], ' wk', 'start to delivery')] if aplus else
               [('5', '', 'storefront pages'), ('24', '', 'custom brand tiles'), (time.split()[0], ' wks' if time[0] != '1' else ' wk', 'start to delivery')]),
        gallery=[(I + img, 'Live marketplace layout', 'wide'),
                 (I + img, 'Hero benefit callout', 'crop:48:40:1.9'),
                 (I + img, 'Comparison and navigation grid', 'crop:58:66:2.2')],
        stages=None)

# ---- stage copy by group ---------------------------------------------------------------------
STAGE_KEYS = [('problem', 'Problem'), ('constraint', 'Constraint'), ('architecture', 'Architecture'),
              ('build', 'Build'), ('design', 'Design'), ('outcome', 'Outcome')]

STAGE_COPY = {
    'Own brands': dict(
        problem=('A brand needs a home before it needs a warehouse.',
                 '{t} needed a distinct identity and a real way to take orders—without burning cash on bloated SaaS subscriptions.'),
        constraint=('Lean stack, direct conversation.',
                    'No heavy cart infrastructure or payment-gateway drag. Orders had to land straight in the messaging app customers already open twenty times a day.'),
        architecture=('Three stops, one decision.',
                      'Story, product proof, and a single persistent order action. Every scroll leads naturally to the chat button.'),
        build=('Static HTML, fast CSS, zero bloat.',
               'Compiled with a lightweight build script so copy tweaks, price updates, and seasonal drops ship in under a minute.'),
        design=('Identity first, template never.',
                'Typography, colour temperature, and custom marks flow straight from packaging into the browser.'),
        outcome=('Live, lean, and ordering cleanly.',
                 'A fast-loading direct-to-customer storefront that proves demand without overhead.')),
    'Client sites': dict(
        problem=('Pretty screens do not pay the rent.',
                 '{t} needed a web presence that explains the value proposition in five seconds and guides visitors to one unmistakable action.'),
        constraint=('{time}, kickoff to handoff.',
                    'Fixed launch window, existing brand guidelines, and an engineering team waiting on clean specs.'),
        architecture=('Structure before surface.',
                      'Page hierarchy, conversion paths, and responsive states were locked in wireframe before opening a single colour swatch.'),
        build=('Systems, not one-off artboards.',
               'Built as reusable Figma section components so the dev team can assemble new landing pages without calling back for redlines.'),
        design=('Clear hierarchy on a 375px screen.',
                'Generous contrast, purposeful whitespace, and product photography given room to breathe.'),
        outcome=('Shipped on schedule in {time}.',
                 'Delivered complete responsive layouts, interactive states, and a component library ready for production.')),
    'A+ content': dict(
        problem=('Amazon shoppers do not read—they scan.',
                 '{t} needed A+ strips that answer hesitation, prove ingredients or specs, and earn trust before a thumb flicks to a competitor.'),
        constraint=('Strict pixel boxes, stricter policy.',
                    'Fixed 970px desktop widths, mobile crop shifts, and zero tolerance for unverified claims.'),
        architecture=('Seven modules, seven jobs.',
                      'Brand hook, core benefits, deep proof, comparison table, and lifestyle reinforcement—no filler banners.'),
        build=('Modular master templates.',
               'Structured in Figma so future SKUs drop into the same visual rhythm in hours instead of weeks.'),
        design=('Legible at arm\'s length on a phone.',
                'Oversized headlines, tight micro-copy, and clean packshots that carry the argument visually.'),
        outcome=('Delivered in {time}.',
                 'Upload-ready A+ assets across desktop and mobile crops, backed by reusable source templates.')),
    'Storefronts': dict(
        problem=('A deep catalog turns into a maze on mobile.',
                 '{t} needed an Amazon Brand Store where first-time shoppers find their exact SKU in two taps.'),
        constraint=('Store Builder grids and a {time} sprint.',
                    'Working within Amazon\'s tile aspect ratios while making the store feel like a standalone flagship.'),
        architecture=('Home, aisle, product.',
                      'Grouped the catalog by shopper intent—not internal SKU codes—so every category tile earns its click.'),
        build=('A scalable tile kit.',
               'Reusable hero banners, split-feature tiles, and category cards exported cleanly for every viewport.'),
        design=('Wayfinding over wallpaper.',
                'Consistent navigation cues, disciplined colour coding, and crisp product cutouts.'),
        outcome=('Storefront delivered in {time}.',
                 'Full multi-page store ready for publish, plus a modular kit for seasonal campaign swaps.')),
}

PROCESS = {
    'Tools': [('Scope', 'Pin down the single bottleneck worth automating.'),
              ('Prototype', 'Get the data pipeline working end to end—even if the UI is ugly.'),
              ('Harden', 'Handle weird layers, RTL text, rate limits, and edge cases.'),
              ('Design', 'Wrap the working engine in a calm, obvious interface.')],
    'Own brands': [('Identity', 'Name, mark, colour system, and tactile print voice.'),
                   ('Map', 'Strip the site down to the pages that actually close an order.'),
                   ('Build', 'Hand-coded static pages with instant load times.'),
                   ('Ship', 'Test the real order loop on mobile and go live.')],
    'Client sites': [('Audit', 'Goals, audience objections, and existing assets.'),
                     ('Wireframe', 'Information flow and mobile-first section rhythm.'),
                     ('Design', 'Visual language, typography, and interactive states.'),
                     ('Handoff', 'Annotated specs and tokenized components.')],
    'A+ content': [('Audit', 'Read reviews to find what shoppers actually hesitate on.'),
                   ('Sequence', 'Assign one clear job to each of the seven modules.'),
                   ('Design', 'Typography, callout graphics, and packshot compositing.'),
                   ('Check', 'Verify mobile legibility and Amazon policy compliance.')],
    'Storefronts': [('Sort', 'Group the catalog around how buyers search and compare.'),
                    ('Map', 'Architect the home hub and category sub-pages.'),
                    ('Tiles', 'Design modular banners and split-grid assets.'),
                    ('Export', 'Deliver crisp assets for every Store Builder slot.')],
}

CAREER = [
    ('Jul 2018', 'Graphic Designer', 0.06),
    ('Nov 2019', 'Senior Graphic Designer', 0.28),
    ('Sep 2021', 'Team Lead, Graphic Design', 0.52),
    ('Sep 2023', 'Creative Lead & UI/UX Lead', 0.76),
    ('Now', 'Design Engineer', 0.96),
]

STACK = [
    ('Build', ['React', 'Next.js', 'TypeScript', 'GSAP']),
    ('Design', ['Figma', 'Figma Plugin API', 'Design Systems']),
    ('AI', ['Claude', 'Lovable']),
    ('Commerce', ['Amazon A+', 'Storefronts', 'Amazon Ads']),
]

APPROACH = [
    ('Solve the bottleneck first', 'Start where the team loses hours, not where a slide deck looks pretty.'),
    ('Keep humans in the loop', 'AI should do the heavy lifting and show its math—never mutate live work without sign-off.'),
    ('Design with real friction', 'Real catalogs, RTL scripts, and messy edge cases belong in the build from day one.'),
    ('Ship tight loops', 'Prototype fast, put it in the team\'s hands, and harden every edge case.'),
]

# ---- route grades + gear ---------------------------------------------------------------------
GRADE_TEXT = {'F': 'Easy', 'PD': 'Moderate', 'AD': 'Fairly hard', 'D': 'Hard', 'TD': 'Very hard'}
GEAR = {
    'Tools': ['Figma API', 'TypeScript', 'React', 'Claude'],
    'Own brands': ['Figma', 'HTML/CSS', 'GSAP', 'Illustrator'],
    'Client sites': ['Figma', 'Design systems', 'Prototyping'],
    'A+ content': ['Figma', 'Photoshop', 'A+ architecture'],
    'Storefronts': ['Figma', 'Photoshop', 'Store Builder'],
}
_GR = {'content-localizer': 'TD', 'aplus-compliance-checker': 'D', 'r1': 'TD', 'khodoi': 'AD', 'antawh': 'D', 'moocnu': 'AD'}
for _p in P:
    _p['grade'] = _GR.get(_p['slug'], 'AD' if _p['group'] in ('Client sites', 'Storefronts') and (_p.get('time') or '')[:1] in '23' else 'PD')
    _p['gear'] = GEAR[_p['group']]
    _p['grade_time'] = _p.get('time') or ('Ongoing' if _p['cat'] == 'product' else 'Self-paced')

# ---- the climb (Me page) ----------------------------------------------------------------------
CLIMB = [
    dict(year='Jul 2018', role='Graphic Designer', ft=1500, grade='Foothills', weather='Warm valley haze',
         carried=['Photoshop', 'Illustrator', 'Product listings', 'Visual basics']),
    dict(year='Nov 2019', role='Senior Graphic Designer', ft=3600, grade='Steady ridge', weather='Clear morning air',
         carried=['Amazon A+ systems', 'Brand guidelines', 'Junior mentoring']),
    dict(year='Sep 2021', role='Team Lead, Graphic Design', ft=5800, grade='Steep treeline', weather='Crosswinds picking up',
         carried=['Design QA', 'Modular templates', 'Team workflows', 'Storefronts']),
    dict(year='Sep 2023', role='Creative Lead & UI/UX Lead', ft=7900, grade='Exposed granite', weather='Thin air, sharp focus',
         carried=['Figma systems', 'UX architecture', 'Client web launches', 'Research']),
    dict(year='Now', role='Design Engineer', ft=9400, grade='Summit push', weather='Crisp, high altitude',
         carried=['React', 'Next.js', 'TypeScript', 'GSAP', 'Figma API', 'Claude'], now=True),
]
