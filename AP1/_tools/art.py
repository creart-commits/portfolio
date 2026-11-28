"""Deterministic vector art for Pine v4: ridgelines, contour maps, ascent profile.
Python 3.9, no dependencies. Every shape is plain SVG path data (crisp at any size)."""
import math, random


def _fmt(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


def ridge_points(seed, width, base, amp, rough=0.55, depth=7):
    rnd = random.Random(seed)
    n = 2 ** depth
    ys = [0.0] * (n + 1)
    ys[0] = rnd.uniform(-0.3, 0.3)
    ys[n] = rnd.uniform(-0.3, 0.3)
    step, scale = n, 1.0
    while step > 1:
        half = step // 2
        for i in range(half, n, step):
            ys[i] = (ys[i - half] + ys[i + half]) / 2 + rnd.uniform(-1, 1) * scale
        step, scale = half, scale * rough
    # light smoothing keeps peaks but removes pixel noise
    sm = ys[:]
    for i in range(1, n):
        sm[i] = ys[i - 1] * 0.2 + ys[i] * 0.6 + ys[i + 1] * 0.2
    lo, hi = min(sm), max(sm)
    pts = []
    for i, y in enumerate(sm):
        t = (y - lo) / (hi - lo or 1)
        pts.append((width * i / n, base - t * amp))
    return pts


def ridge_path(pts, height):
    d = 'M0,%s ' % _fmt(height)
    d += ' '.join('L%s,%s' % (_fmt(x), _fmt(y)) for x, y in pts)
    d += ' L%s,%s Z' % (_fmt(pts[-1][0]), _fmt(height))
    return d


def ridge_line(pts):
    return 'M' + ' L'.join('%s,%s' % (_fmt(x), _fmt(y)) for x, y in pts)


def _smooth_closed(pts):
    """Catmull-Rom -> cubic Bezier, closed."""
    n = len(pts)
    d = 'M%s,%s' % (_fmt(pts[0][0]), _fmt(pts[0][1]))
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%s,%s %s,%s %s,%s' % tuple(_fmt(v) for v in (c1[0], c1[1], c2[0], c2[1], p2[0], p2[1]))
    return d + 'Z'


def contours(seed, w, h, cx, cy, rings=16, rmax=None, samples=120):
    """Nested, non-crossing closed contours around one summit. Returns list of (path, is_index)."""
    rnd = random.Random(seed)
    rmax = rmax or math.hypot(w, h) * 0.75
    harm = [(k, rnd.uniform(0.04, 0.16) / (k ** 0.6), rnd.uniform(0, 6.283)) for k in range(2, 7)]
    lvl = [(k, rnd.uniform(0.02, 0.05), rnd.uniform(0, 6.283)) for k in range(3, 6)]
    stretch = rnd.uniform(0.75, 1.0)
    rot = rnd.uniform(0, 3.14)
    out = []
    for i in range(1, rings + 1):
        s = (i / rings) ** 1.15 * rmax
        pts = []
        for j in range(samples):
            th = 6.283185 * j / samples
            f = 1 + sum(a * math.sin(k * th + p) for k, a, p in harm)
            g = sum(a * math.sin(k * th + p + i * 0.35) for k, a, p in lvl) * (1 - i / (rings + 2))
            r = s * (f + g * 0.6)
            x, y = r * math.cos(th), r * math.sin(th) * stretch
            xr = x * math.cos(rot) - y * math.sin(rot)
            yr = x * math.sin(rot) + y * math.cos(rot)
            pts.append((cx + xr, cy + yr))
        out.append((_smooth_closed(pts), i % 5 == 0))
    return out


def contour_svg(seed, w=800, h=600, cx=None, cy=None, rings=18, cls='topo', label=None):
    cx = w * 0.62 if cx is None else cx
    cy = h * 0.42 if cy is None else cy
    paths = contours(seed, w, h, cx, cy, rings=rings)
    body = ''.join('<path class="%s" d="%s"/>' % ('c-index' if ix else 'c-line', d) for d, ix in paths)
    mark = ('<g class="summit" transform="translate(%s %s)"><path d="M0,-7 L6,4 L-6,4 Z"/></g>' % (_fmt(cx), _fmt(cy)))
    return ('<svg class="%s" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            '<g fill="none">%s</g>%s</svg>') % (cls, w, h, body, mark)
