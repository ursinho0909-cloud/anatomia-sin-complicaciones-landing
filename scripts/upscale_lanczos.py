"""Upscale dep-4.png (256x447 -> 1024x1788) using Lanczos + unsharp mask.
Browser doesn't do quality upscaling, so we hand it a bigger sharper source.
"""
from PIL import Image, ImageFilter

SRC = r"C:\Users\User\Desktop\coreano-descomplicado-landing\assets\dep-4.png"

im = Image.open(SRC).convert("RGB")
print(f"original: {im.size}")

# 4x upscale via Lanczos
new_w = im.width * 4
new_h = im.height * 4
big = im.resize((new_w, new_h), Image.LANCZOS)

# Unsharp mask: radius=2, percent=120, threshold=3 — moderate crispening
big = big.filter(ImageFilter.UnsharpMask(radius=2, percent=120, threshold=3))

big.save(SRC, "PNG", optimize=True)
print(f"upscaled to: {big.size}")
