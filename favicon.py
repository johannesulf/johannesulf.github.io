import math

COLOR = "#00adb5"

def point(angle0, t):
    """Centerline point at t in [0, 1]: a spiral that turns 1.5*pi and runs from r=6 to r=46."""
    a = angle0 + t * 1.5 * math.pi
    r = 6 + 40 * t ** 0.85
    return 50 + r * math.cos(a), 50 + r * math.sin(a)

def arm(angle0, base_width, tip_width, length=1.0, n=80):
    """Tapered arm as a closed polygon, plus a round cap at its tip."""
    pts = []
    for i in range(n + 1):
        u = i / n
        x, y = point(angle0, u * length)
        pts.append((x, y, base_width * (1 - u) ** 0.8 + tip_width))
    left, right = [], []
    for i, (x, y, w) in enumerate(pts):
        (x0, y0, _), (x1, y1, _) = pts[max(i - 1, 0)], pts[min(i + 1, n)]
        d = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / d, (x1 - x0) / d          # unit normal
        left.append((x + nx * w / 2, y + ny * w / 2))
        right.append((x - nx * w / 2, y - ny * w / 2))
    poly = " ".join(f"{x:.2f},{y:.2f}" for x, y in left + right[::-1])
    cx, cy = point(angle0, length)
    return f'<polygon points="{poly}"/><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{tip_width / 2}"/>'

main = "".join(arm(a, 11, 3.0) for a in (0, math.pi))
light = "".join(arm(a, 6, 2.4, length=0.8) for a in (math.pi / 2, 3 * math.pi / 2))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<g fill="{COLOR}" stroke="{COLOR}" stroke-width="1.2" stroke-linejoin="round">
{main}
<g opacity="0.65">{light}</g>
<circle cx="50" cy="50" r="12"/>
</g></svg>'''
open("favicon.svg", "w").write(svg)
