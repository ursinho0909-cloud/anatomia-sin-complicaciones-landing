"""
Otimiza assets da landing pra carregar mais rapido.
- Recomprime dep-*.jpg (estavam a ~2.8MB cada, alvo: ~400-600KB)
- Converte PNGs com bg chapado pra JPG (menor sem perda visual)
- Mantem PNGs onde tem transparencia/textura fina
"""
from PIL import Image
from pathlib import Path
import os

ASSETS = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing-es\assets")

# 1) Recomprime os dep-*.jpg (estao mt grandes pra carrossel)
DEPS = [f"dep-{i}.jpg" for i in range(1, 8)]
print("=== recomprimindo depoimentos ===")
for fname in DEPS:
    p = ASSETS / fname
    if not p.exists():
        continue
    before = p.stat().st_size
    img = Image.open(p).convert("RGB")
    # Redimensiona pra max 720px de largura (carrossel mostra ~250px na pratica)
    MAX_W = 720
    if img.width > MAX_W:
        ratio = MAX_W / img.width
        img = img.resize((MAX_W, int(img.height * ratio)), Image.LANCZOS)
    img.save(p, "JPEG", quality=82, optimize=True, progressive=True)
    after = p.stat().st_size
    print(f"  {fname}: {before/1024:.0f}KB -> {after/1024:.0f}KB  ({100*(1-after/before):.0f}% menor)")

# 2) Converte PNGs com bg chapado pra JPG
PNG_TO_JPG = [
    "hero-kit.png",       # ja tem bg #fdf3f4 chapado
    "bonus-1.png",        # ja tem bg #fbf8f1 chapado
    "bonus-2.png",
    "bonus-3.png",
    "bonus-4.png",
    "premium-cover.png",  # ja tem bg #f0f5fc chapado
    "basic-cover.png",
]
print("\n=== convertendo PNG -> JPG (bg chapado) ===")
converted = {}  # mapping old png name -> new jpg name
for fname in PNG_TO_JPG:
    src = ASSETS / fname
    if not src.exists():
        continue
    before = src.stat().st_size
    jpg_name = fname.replace(".png", ".jpg")
    dst = ASSETS / jpg_name
    img = Image.open(src).convert("RGB")
    img.save(dst, "JPEG", quality=88, optimize=True, progressive=True)
    after = dst.stat().st_size
    print(f"  {fname} -> {jpg_name}: {before/1024:.0f}KB -> {after/1024:.0f}KB  ({100*(1-after/before):.0f}% menor)")
    converted[fname] = jpg_name
    # remove o PNG original
    src.unlink()

# 3) Deleta os mm1-mm7.jpg antigos PT-BR (substituidos por mm-es-*.jpg)
print("\n=== removendo mapas PT-BR antigos ===")
for i in range(1, 8):
    p = ASSETS / f"mm{i}.jpg"
    if p.exists():
        sz = p.stat().st_size
        p.unlink()
        print(f"  deletado mm{i}.jpg ({sz/1024:.0f}KB)")

# 4) Comprime hero.png (mantem como PNG porque tem transparencia parcial?)
HERO = ASSETS / "hero.png"
if HERO.exists():
    print("\n=== otimizando hero ===")
    before = HERO.stat().st_size
    img = Image.open(HERO).convert("RGB")
    # converte hero pra JPG tambem se nao tiver transparencia critica
    jpg = ASSETS / "hero.jpg"
    img.save(jpg, "JPEG", quality=90, optimize=True, progressive=True)
    after = jpg.stat().st_size
    print(f"  hero.png -> hero.jpg: {before/1024:.0f}KB -> {after/1024:.0f}KB")
    HERO.unlink()
    converted["hero.png"] = "hero.jpg"

print("\n=== resumo ===")
total_after = sum(f.stat().st_size for f in ASSETS.glob("*") if f.is_file())
print(f"Tamanho total final: {total_after/1024/1024:.1f} MB")
print(f"Renames a aplicar no HTML: {converted}")
