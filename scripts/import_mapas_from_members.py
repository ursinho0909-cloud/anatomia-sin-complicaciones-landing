from PIL import Image
from pathlib import Path

SRC = Path(r"C:\Users\User\Desktop\coreano-area-membros-es\modulos-content")
DST = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing-es\assets")

# 7 mapas escolhidos, intercalando cartoon e formal
PICK = [
    ("A1/A1_01_Hangul.png",        "mm-es-1.jpg"),  # cartoon — alfabeto visual
    ("A2/A2_02_TemposVerbais.png", "mm-es-2.jpg"),  # formal — gramatica
    ("A1/A1_10_Cortesia.png",      "mm-es-3.jpg"),  # cartoon — saudaciones
    ("B2/B2_07_HanjaAvancado.png", "mm-es-4.jpg"),  # formal — hanja
    ("A2/A2_09_ClimaViagem.png",   "mm-es-5.jpg"),  # cartoon — clima/viaje
    ("C1/C1_05_Noticias.png",      "mm-es-6.jpg"),  # formal — noticias
    ("B1/B1_10_CulturaCoreana.png","mm-es-7.jpg"),  # cartoon — cultura
]

MAX_W = 1400  # landing carrossel item, no need for full res

for src_rel, dst_name in PICK:
    src = SRC / src_rel
    dst = DST / dst_name
    img = Image.open(src).convert("RGB")
    if img.width > MAX_W:
        ratio = MAX_W / img.width
        new_size = (MAX_W, int(img.height * ratio))
        img = img.resize(new_size, Image.LANCZOS)
    img.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
    kb = dst.stat().st_size / 1024
    print(f"{src_rel:40s} -> {dst_name}  ({img.width}x{img.height}, {kb:.0f} KB)")
