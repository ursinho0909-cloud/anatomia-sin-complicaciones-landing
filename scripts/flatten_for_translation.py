from PIL import Image
from pathlib import Path
import shutil
import zipfile

SRC = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing\assets")
OUT = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing-es\assets")
ZIP = Path(r"C:\Users\User\Desktop\imagens-coreano-traduzir.zip")

BG = {
    "hero.png":          (0xff, 0xff, 0xff),
    "hero-kit.png":      (0xfd, 0xf3, 0xf4),
    "basic-cover.png":   (0xf0, 0xf5, 0xfc),
    "premium-cover.png": (0xf0, 0xf5, 0xfc),
    "bonus-1.png":       (0xfb, 0xf8, 0xf1),
    "bonus-2.png":       (0xfb, 0xf8, 0xf1),
    "bonus-3.png":       (0xfb, 0xf8, 0xf1),
    "bonus-4.png":       (0xfb, 0xf8, 0xf1),
    "payments.png":      (0xff, 0xff, 0xff),
}

flattened = []

for name, color in BG.items():
    src = SRC / name
    dst = OUT / name
    img = Image.open(src).convert("RGBA")
    bg = Image.new("RGB", img.size, color)
    bg.paste(img, mask=img.split()[3])
    bg.save(dst, "PNG", optimize=True)
    flattened.append(dst)
    print(f"flat {name} -> bg {color}")

passthrough = [
    "dep-1.jpg","dep-2.jpg","dep-3.jpg","dep-4.jpg","dep-5.jpg",
    "mm1.jpg","mm2.jpg","mm3.jpg","mm4.jpg","mm5.jpg","mm6.jpg","mm7.jpg",
]
for name in passthrough:
    src = SRC / name
    dst = OUT / name
    shutil.copy2(src, dst)
    flattened.append(dst)

if ZIP.exists():
    ZIP.unlink()
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for f in flattened:
        z.write(f, arcname=f.name)

print(f"\nzip: {ZIP} ({ZIP.stat().st_size/1024/1024:.2f} MB)")
print(f"total: {len(flattened)} files")
