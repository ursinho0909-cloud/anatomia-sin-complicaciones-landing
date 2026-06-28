"""Remove flat/near-flat bg from images using corner-color reference.
For hero-kit.png (pure black bg) and payments.png (dark teal bg).
"""
from PIL import Image, ImageFilter
import os
from collections import deque

ASSETS = r"C:\Users\User\Desktop\coreano-descomplicado-landing\assets"

TARGETS = [
    ("hero-kit.png", 50),   # tolerance in euclidean RGB distance
    ("payments.png", 45),
]


def color_dist(c1, c2):
    return ((c1[0]-c2[0])**2 + (c1[1]-c2[1])**2 + (c1[2]-c2[2])**2) ** 0.5


def floodfill_bg(img, tolerance):
    """Sample average of 4 corners to determine bg color, then BFS from all edge pixels."""
    w, h = img.size
    px = img.load()
    corners = [px[0,0], px[w-1,0], px[0,h-1], px[w-1,h-1]]
    avg = (
        sum(c[0] for c in corners)//4,
        sum(c[1] for c in corners)//4,
        sum(c[2] for c in corners)//4,
    )
    print(f"  corner avg color: {avg}, tolerance: {tolerance}")

    visited = bytearray(w * h)
    q = deque()

    def is_bg(c):
        return color_dist(c, avg) <= tolerance

    def seed(x, y):
        if not visited[y * w + x]:
            if is_bg(px[x, y]):
                q.append((x, y))
                visited[y * w + x] = 1

    for x in range(w):
        seed(x, 0); seed(x, h-1)
    for y in range(h):
        seed(0, y); seed(w-1, y)

    while q:
        x, y = q.popleft()
        px[x, y] = (0, 0, 0, 0)
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny*w + nx
                if not visited[idx] and is_bg(px[nx, ny]):
                    visited[idx] = 1
                    q.append((nx, ny))
    return img


def clean_alpha(img):
    alpha = img.split()[3].filter(ImageFilter.MedianFilter(size=3))
    alpha = alpha.filter(ImageFilter.GaussianBlur(radius=0.6))
    img.putalpha(alpha)
    return img


for name, tol in TARGETS:
    src = os.path.join(ASSETS, name)
    if not os.path.exists(src):
        print(f"SKIP {name} missing")
        continue
    print(f"Processing {name}")
    img = Image.open(src).convert("RGBA")
    img = floodfill_bg(img, tol)
    img = clean_alpha(img)
    img.save(src, "PNG")
    print(f"  OK -> {name}")
