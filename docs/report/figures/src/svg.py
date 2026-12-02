# Tiny SVG helpers for the report figures.
from xml.sax.saxutils import escape
FONT = "DejaVu Sans, Arial, Helvetica, sans-serif"
class Svg:
    def __init__(s, w, h):
        s.w, s.h, s.items = w, h, []
    def rect(s, x, y, w, h, fill="#fff", stroke="#333", rx=8, dash=None, sw=1.5):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def text(s, x, y, t, size=13, weight="normal", anchor="middle", color="#1a1a1a", italic=False):
        st = ' font-style="italic"' if italic else ""
        s.items.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}"{st}>{escape(t)}</text>')
    def lines(s, x, y, ts, size=12, gap=None, **k):
        gap = gap or size * 1.3
        for i, t in enumerate(ts):
            s.text(x, y + i * gap, t, size=size, **k)
    def box(s, x, y, w, h, title, body=(), fill="#fff", stroke="#333", tsize=13, bsize=11.5, **k):
        s.rect(x, y, w, h, fill=fill, stroke=stroke, **k)
        n = 1 + len(body)
        top = y + h / 2 - (n - 1) * bsize * 0.65 + tsize * 0.35
        s.text(x + w / 2, top, title, size=tsize, weight="bold")
        s.lines(x + w / 2, top + tsize * 1.25, list(body), size=bsize, color="#333")
    def arrow(s, pts, label=None, lx=None, ly=None, dash=None, color="#333", lsize=11, both=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{a},{b}" for a, b in pts)
        ms = ' marker-start="url(#ah)"' if both else ""
        s.items.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="1.6"{d}/>')
        s.head(pts[-2], pts[-1], color)
        if both:
            s.head(pts[1], pts[0], color)
        if label:
            if lx is None:
                (x1, y1), (x2, y2) = pts[0], pts[1]
                lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - 6
            s.text(lx, ly, label, size=lsize, color="#444", italic=True)
    def head(s, a, b, color="#333", L=10, W=5):
        import math
        (x1, y1), (x2, y2) = a, b
        ang = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - L * math.cos(ang), y2 - L * math.sin(ang)
        px, py = -math.sin(ang) * W, math.cos(ang) * W
        s.items.append(f'<polygon points="{x2},{y2} {bx+px},{by+py} {bx-px},{by-py}" fill="{color}"/>')
    def svg(s):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">'
                '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                '<path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>'
                f'<rect width="{s.w}" height="{s.h}" fill="#ffffff"/>')
        return head + "".join(s.items) + "</svg>"
