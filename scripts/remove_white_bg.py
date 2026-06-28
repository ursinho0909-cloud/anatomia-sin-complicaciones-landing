"""Remove white/near-white background from mockup images.
Corner-color tolerance floodfill — robust because corners are pure white.
"""
from PIL import Image, ImageFilter
import os
from collections import deque

ASSETS = r"C:\Users\User\Desktop\coreano-descomplicado-landing\assets"
FILES = ["hero.png", "hero-kit.png", "bonus-1.png", "bonus-2.png", "bonus-3.png", "bonus-4.png"]
TOL = 28  # euclidean RGB distance from corner avg


def color_dist(c1, c2):
    return ((c1[0]-c2[0])**2 + (c1[1]-c2[1])**2 + (c1[2]-c2[2])**2) ** 0.5


def floodfill_bg(img, tolerance=TOL):
    w, h = img.size
    px = img.load()
    corners = [px[0,0], px[w-1,0], px[0,h-1], px[w-1,h-1]]
    avg = (
        sum(c[0] for c in corners)//4,
        sum(c[1] for c in corners)//4,
        sum(c[2] for c in corners)//4,
    )

    visited = bytearray(w * h)
    q = deque()

    def is_bg(c):
        return color_dist(c, avg) <= tolerance

    for x in range(w):
        for y in (0, h-1):
            if is_bg(px[x,y]):
                q.append((x,y)); visited[y*w+x]=1
    for y in range(h):
        for x in (0, w-1):
            if not visited[y*w+x] and is_bg(px[x,y]):
                q.append((x,y)); visited[y*w+x]=1

    while q:
        x, y = q.popleft()
        px[x, y] = (0, 0, 0, 0)
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny*w+nx
                if not visited[idx] and is_bg(px[nx, ny]):
                    visited[idx] = 1
                    q.append((nx, ny))

    return img, avg


def clean_alpha(img):
    alpha = img.split()[3].filter(ImageFilter.MedianFilter(size=3))
    alpha = alpha.filter(ImageFilter.GaussianBlur(radius=0.7))
    img.putalpha(alpha)
    return img


for name in FILES:
    p = os.path.join(ASSETS, name)
    if not os.path.exists(p):
        print(f"SKIP {name}")
        continue
    img = Image.open(p).convert("RGBA")
    img, avg = floodfill_bg(img)
    img = clean_alpha(img)
    img.save(p, "PNG")
    a = img.split()[3].histogram()
    print(f"OK  {name} (corner avg {avg}, transparent={a[0]:,}, opaque={a[255]:,})")
