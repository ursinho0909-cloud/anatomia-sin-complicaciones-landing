"""Aggressive image compression — get total page weight WAY down.

Strategy:
- Mockup PNGs (need transparency): resize to max 720px, palette-quantize alpha, PNG.
- Dep PNG screenshots: convert to JPEG (no transparency needed), resize to max 800w, q=78.
- MM JPGs: resize to max 1000w, q=78.
"""
from PIL import Image
import os

ASSETS = r"C:\Users\User\Desktop\coreano-descomplicado-landing\assets"

# Files with transparency — keep PNG
MOCKUPS = ["hero.png", "hero-kit.png", "bonus-1.png", "bonus-2.png", "bonus-3.png", "bonus-4.png",
           "basic-cover.png", "premium-cover.png"]
# Screenshot PNGs that have no transparency — convert to JPG
DEPS_PNG = ["dep-1.png", "dep-2.png", "dep-3.png", "dep-4.png"]
# Already JPGs
JPGS = ["mm1.jpg", "mm2.jpg", "mm3.jpg", "mm4.jpg", "mm5.jpg", "mm6.jpg", "mm7.jpg", "dep-5.jpg"]

total_before = 0
total_after = 0


def report(name, before, after):
    pct = (1 - after/before) * 100 if before else 0
    print(f"  {name:24}  {before:>10,} -> {after:>10,}  (-{pct:.0f}%)")


# Mockup PNGs: resize + optimize
for n in MOCKUPS:
    p = os.path.join(ASSETS, n)
    if not os.path.exists(p):
        continue
    before = os.path.getsize(p)
    total_before += before
    im = Image.open(p).convert("RGBA")
    if im.width > 720 or im.height > 720:
        ratio = 720 / max(im.width, im.height)
        nw, nh = int(im.width * ratio), int(im.height * ratio)
        im = im.resize((nw, nh), Image.LANCZOS)
    im.save(p, "PNG", optimize=True)
    after = os.path.getsize(p)
    total_after += after
    report(n, before, after)


# Dep PNGs -> JPG (no transparency needed; they're screenshots displayed in solid-bg cards)
# We need to update the HTML to reference .jpg
for n in DEPS_PNG:
    p = os.path.join(ASSETS, n)
    if not os.path.exists(p):
        continue
    before = os.path.getsize(p)
    total_before += before
    im = Image.open(p).convert("RGB")
    if im.width > 800:
        ratio = 800 / im.width
        im = im.resize((800, int(im.height * ratio)), Image.LANCZOS)
    new_path = p.replace(".png", ".jpg")
    im.save(new_path, "JPEG", quality=78, optimize=True, progressive=True)
    after = os.path.getsize(new_path)
    total_after += after
    os.remove(p)
    report(n + " -> .jpg", before, after)


# JPGs: re-encode
for n in JPGS:
    p = os.path.join(ASSETS, n)
    if not os.path.exists(p):
        continue
    before = os.path.getsize(p)
    total_before += before
    im = Image.open(p).convert("RGB")
    if im.width > 1000:
        ratio = 1000 / im.width
        im = im.resize((1000, int(im.height * ratio)), Image.LANCZOS)
    im.save(p, "JPEG", quality=78, optimize=True, progressive=True)
    after = os.path.getsize(p)
    total_after += after
    report(n, before, after)


print()
print(f"TOTAL: {total_before:,} -> {total_after:,}  (-{(1-total_after/total_before)*100:.0f}%)")
