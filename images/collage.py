"""Diagonal-strip collage.

Usage:  python collage.py out.webp planck.jpg illustris.jpg roman.jpg diemer.jpg
Options: --size 2400x1000  --angle 20  --gap 10  --bg white
"""
import argparse, math
from PIL import Image, ImageDraw, ImageOps

p = argparse.ArgumentParser()
p.add_argument("out")
p.add_argument("images", nargs="+")
p.add_argument("--size", default="2400x1000")
p.add_argument("--angle", type=float, default=20, help="slant from vertical, degrees")
p.add_argument("--gap", type=float, default=10, help="white gap between strips, px")
p.add_argument("--bg", default="white", help="divider color: name or hex, e.g. '#d0d0d0'")
p.add_argument("--quality", type=int, default=85, help="WebP/JPEG quality, 1-100")
a = p.parse_args()

W, H = map(int, a.size.split("x"))
n = len(a.images)
slope = math.tan(math.radians(a.angle))
S = 4  # supersampling for smooth edges
canvas = Image.new("RGB", (W, H), a.bg)

def edge(i, y):
    """x position of boundary i at height y (lines lean right going up)."""
    return W * i / n + slope * (H / 2 - y)

for i, path in enumerate(a.images):
    left = -1e6 if i == 0 else None
    right = 1e6 if i == n - 1 else None
    g = a.gap / 2 / math.cos(math.radians(a.angle))
    def x_l(y): return -1e6 if i == 0 else edge(i, y) + g
    def x_r(y): return 1e6 if i == n - 1 else edge(i + 1, y) - g
    mask = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(mask).polygon(
        [(x_l(0) * S, 0), (x_r(0) * S, 0), (x_r(H) * S, H * S), (x_l(H) * S, H * S)], fill=255)
    mask = mask.resize((W, H), Image.LANCZOS)
    # fill the strip's bounding box with the image (centre-cropped to cover)
    x0 = max(0, int(min(x_l(0), x_l(H))))
    x1 = min(W, int(max(x_r(0), x_r(H))) + 1)
    img = Image.open(path).convert("RGB")
    fitted = ImageOps.fit(img, (x1 - x0, H), Image.LANCZOS)
    layer = Image.new("RGB", (W, H), a.bg)
    layer.paste(fitted, (x0, 0))
    canvas.paste(layer, (0, 0), mask)

canvas.save(a.out, quality=a.quality)
print("saved", a.out)
