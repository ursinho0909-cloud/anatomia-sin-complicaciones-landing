from PIL import Image
from pathlib import Path

SRC = Path(r"C:\Users\User\Desktop\coreano-area-membros-es\modulos-content\KPOP-KDRAMA")
DST = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing-es\assets")

# 2 mapas escolhidos (vou pegar o kdrama 1 e o kpop 1 — os 2 mais chamativos visualmente)
PICK = [
    ("v3_kdrama_1.jpg", "mm-es-kdrama.jpg"),  # AMOR DE K-DRAMA
    ("v3_kpop_1.jpg",   "mm-es-kpop.jpg"),    # MODO FAN ACTIVADO
]

MAX_W = 1400

for src_rel, dst_name in PICK:
    src = SRC / src_rel
    dst = DST / dst_name
    img = Image.open(src).convert("RGB")
    if img.width > MAX_W:
        ratio = MAX_W / img.width
        img = img.resize((MAX_W, int(img.height * ratio)), Image.LANCZOS)
    img.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
    print(f"{src_rel} -> {dst_name} ({img.width}x{img.height}, {dst.stat().st_size/1024:.0f} KB)")
