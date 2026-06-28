"""Paint over the Gemini ✦ watermark on testimonial screenshots.
The watermark is bottom-right, ~80x80px. We sample the surrounding bg color
just left/above the watermark zone and paint a solid rectangle over it.
"""
from PIL import Image, ImageDraw
import os

ASSETS = r"C:\Users\User\Desktop\coreano-descomplicado-landing\assets"
FILES = ["dep-1.png", "dep-2.png", "dep-3.png", "dep-4.png", "dep-5.jpg"]


def mask_watermark(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    # Watermark bounding box — bottom-right corner.
    # Use proportional sizing so it scales with image resolution.
    box_w = max(80, int(w * 0.10))
    box_h = max(80, int(h * 0.06))
    pad = max(4, int(w * 0.01))

    box_left = w - box_w - pad
    box_top = h - box_h - pad
    box_right = w - pad
    box_bottom = h - pad

    # Sample bg color from a strip just to the LEFT of the watermark zone
    sample_x = max(0, box_left - 40)
    sample_y = (box_top + box_bottom) // 2
    samples = []
    for dx in range(-20, 0):
        for dy in range(-15, 16, 3):
            x = max(0, min(w - 1, sample_x + dx))
            y = max(0, min(h - 1, sample_y + dy))
            samples.append(im.getpixel((x, y)))
    if samples:
        avg = (
            sum(p[0] for p in samples) // len(samples),
            sum(p[1] for p in samples) // len(samples),
            sum(p[2] for p in samples) // len(samples),
        )
    else:
        avg = (0, 0, 0)

    draw = ImageDraw.Draw(im)
    draw.rectangle([box_left, box_top, box_right, box_bottom], fill=avg)
    print(f"  masked {os.path.basename(path)}: box {box_w}x{box_h} at ({box_left},{box_top}) color {avg}")

    # save back, preserving format
    if path.lower().endswith(".jpg"):
        im.save(path, "JPEG", quality=92)
    else:
        im.save(path, "PNG")


for name in FILES:
    p = os.path.join(ASSETS, name)
    if os.path.exists(p):
        print(f"Processing {name}")
        mask_watermark(p)
    else:
        print(f"SKIP {name}")
