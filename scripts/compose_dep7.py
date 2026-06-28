from PIL import Image
from pathlib import Path

DEP   = Path(r"C:\Users\User\AppData\Local\Temp\e3ee0de5-7989-4925-86f4-618d0098d194_dep-7.zip.194\dep-7_final.jpg")
MAPA  = Path(r"C:\Users\User\Desktop\coreano-area-membros-es\modulos-content\A1\A1_10_Cortesia.png")
OUT   = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing-es\assets\dep-7.jpg")

base = Image.open(DEP).convert("RGB")
mapa = Image.open(MAPA).convert("RGB")

# Coordenadas estimadas da tela do celular no dep-7 (1080x1920)
# x range, y range (inclusive)
SCREEN_X = (240, 745)   # 505 wide
SCREEN_Y = (1080, 1770) # 690 tall — cobre toda area abaixo do notch

sw = SCREEN_X[1] - SCREEN_X[0]
sh = SCREEN_Y[1] - SCREEN_Y[0]

# Fit mapa dentro do screen rect preservando aspecto (contain), letterbox em branco
ratio_mapa   = mapa.width / mapa.height
ratio_screen = sw / sh

if ratio_mapa > ratio_screen:
    # mapa mais largo — limita pela largura
    new_w = sw
    new_h = int(sw / ratio_mapa)
else:
    new_h = sh
    new_w = int(sh * ratio_mapa)

mapa_resized = mapa.resize((new_w, new_h), Image.LANCZOS)

# canvas branco do tamanho exato da tela
canvas = Image.new("RGB", (sw, sh), (255, 255, 255))
ox = (sw - new_w) // 2
oy = (sh - new_h) // 2
canvas.paste(mapa_resized, (ox, oy))

# cola no base
base.paste(canvas, (SCREEN_X[0], SCREEN_Y[0]))
base.save(OUT, "JPEG", quality=88, optimize=True, progressive=True)
print(f"saved {OUT} ({OUT.stat().st_size/1024:.0f} KB)")
