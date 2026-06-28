from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pathlib import Path

OUT     = Path(r"C:\Users\User\Desktop\Coreano-Sin-Complicaciones-Bienvenida.pdf")
BANNER  = Path(r"C:\Users\User\Desktop\coreano-area-membros-es\assets\banner.png")
MAPAS_DIR = Path(r"C:\Users\User\Desktop\coreano-area-membros-es\modulos-content")

# 4 mapas pra showcase no rodape (mix cartoon-ish, visualmente fortes)
SHOWCASE = [
    MAPAS_DIR / "A1" / "A1_01_Hangul.png",
    MAPAS_DIR / "A1" / "A1_10_Cortesia.png",
    MAPAS_DIR / "A2" / "A2_09_ClimaViagem.png",
    MAPAS_DIR / "B1" / "B1_10_CulturaCoreana.png",
]

BLUE   = HexColor("#0047A0")
RED    = HexColor("#CD2E3A")
CREAM  = HexColor("#fbf8f1")
DARK   = HexColor("#2c2c2c")
GREY   = HexColor("#6b6b6b")
GOLD   = HexColor("#c9a96e")

W, H = A4   # 595 x 842 pt

c = canvas.Canvas(str(OUT), pagesize=A4)

# ───── BANNER NO TOPO (full width, mesmo da area de miembros) ─────
banner_aspect = 1718 / 916  # 1.875
banner_w = W
banner_h = banner_w / banner_aspect
banner_y = H - banner_h

if BANNER.exists():
    c.drawImage(ImageReader(str(BANNER)), 0, banner_y,
                banner_w, banner_h, preserveAspectRatio=True, mask='auto')

# linha dourada de fechamento
c.setStrokeColor(GOLD)
c.setLineWidth(1.2)
c.line(0, banner_y, W, banner_y)

# ───── CARD DO LINK (LOGO ABAIXO DO BANNER — DESTACADO) ─────
card_x     = 18 * mm
card_w     = W - 36 * mm
card_top   = banner_y - 8 * mm  # logo abaixo do banner
card_h     = 60 * mm

c.setFillColor(CREAM)
c.setStrokeColor(GOLD)
c.setLineWidth(1.6)
c.roundRect(card_x, card_top - card_h, card_w, card_h, 10, stroke=1, fill=1)

# Titulo do card
c.setFillColor(BLUE)
c.setFont("Helvetica-Bold", 15)
c.drawCentredString(W/2, card_top - 9 * mm, "ACCEDE AL ÁREA DE MIEMBROS")

# Instrucao com seta (BEM CHAMATIVA)
c.setFillColor(RED)
c.setFont("Helvetica-Bold", 14)
c.drawCentredString(W/2, card_top - 18 * mm, "👇  HAZ CLIC EN EL BOTÓN AZUL  👇")

# Caixa do link (BOTAO destacado + CLICAVEL)
LINK_URL = "https://coreano-area-miembros.pages.dev"
link_pad_x = 14 * mm
link_box_h = 16 * mm
link_box_y = card_top - 36 * mm

# sombra do botao
c.setFillColor(HexColor("#00000033"))
c.roundRect(card_x + link_pad_x + 1.5, link_box_y - 1.5,
            card_w - 2*link_pad_x, link_box_h, 6, stroke=0, fill=1)
# botao em si
c.setFillColor(BLUE)
c.setStrokeColor(HexColor("#003575"))
c.setLineWidth(2)
c.roundRect(card_x + link_pad_x, link_box_y,
            card_w - 2*link_pad_x, link_box_h, 6, stroke=1, fill=1)
# texto do botao em 2 linhas pra deixar mais claro
c.setFillColor(white)
c.setFont("Helvetica-Bold", 14)
c.drawCentredString(W/2, link_box_y + link_box_h - 6.5 * mm,
                    "👉 ENTRAR AHORA")
c.setFont("Helvetica", 10)
c.drawCentredString(W/2, link_box_y + 3.5 * mm,
                    "coreano-area-miembros.pages.dev")
# Area inteira do card e' clicavel pra abrir o link
c.linkURL(LINK_URL,
          (card_x, card_top - card_h, card_x + card_w, card_top),
          relative=0)

# Seta vermelha apontando pro botao (lado esquerdo)
arrow_x = card_x + link_pad_x - 8 * mm
arrow_y = link_box_y + link_box_h/2
c.setFillColor(RED)
# triangulo da ponta
p = c.beginPath()
p.moveTo(arrow_x + 4 * mm, arrow_y)
p.lineTo(arrow_x - 1 * mm, arrow_y + 3 * mm)
p.lineTo(arrow_x - 1 * mm, arrow_y - 3 * mm)
p.close()
c.drawPath(p, fill=1, stroke=0)

# Seta vermelha apontando pro botao (lado direito, espelhada)
arrow_x_r = card_x + card_w - link_pad_x + 8 * mm
p2 = c.beginPath()
p2.moveTo(arrow_x_r - 4 * mm, arrow_y)
p2.lineTo(arrow_x_r + 1 * mm, arrow_y + 3 * mm)
p2.lineTo(arrow_x_r + 1 * mm, arrow_y - 3 * mm)
p2.close()
c.drawPath(p2, fill=1, stroke=0)

# Subtitulo do card (abaixo do botao)
c.setFillColor(DARK)
c.setFont("Helvetica", 9)
c.drawCentredString(W/2, card_top - 56 * mm,
                    "Guarda este PDF · Funciona desde celular, tablet o computadora")

# ───── SHOWCASE DE MAPAS MENTAIS ─────
showcase_title_y = card_top - card_h - 8 * mm
c.setFillColor(BLUE)
c.setFont("Helvetica-Bold", 12)
c.drawCentredString(W/2, showcase_title_y, "VISTA PREVIA DEL MATERIAL")

c.setFillColor(GREY)
c.setFont("Helvetica", 9)
c.drawCentredString(W/2, showcase_title_y - 5 * mm,
                    "Una pequeña muestra de los +100 mapas mentales que vas a recibir")

# 4 thumbnails em linha
thumb_w = 35 * mm
thumb_h = thumb_w * (1448/1086)  # aspecto dos mapas originais
gap = 5 * mm
total_w = 4 * thumb_w + 3 * gap
start_x = (W - total_w) / 2
thumb_y = showcase_title_y - 12 * mm - thumb_h

for i, mapa in enumerate(SHOWCASE):
    if mapa.exists():
        x = start_x + i * (thumb_w + gap)
        # sombra sutil
        c.setFillColor(HexColor("#00000022"))
        c.roundRect(x + 1, thumb_y - 1, thumb_w, thumb_h, 3, stroke=0, fill=1)
        # borda
        c.setStrokeColor(GOLD)
        c.setLineWidth(0.5)
        c.drawImage(ImageReader(str(mapa)), x, thumb_y, thumb_w, thumb_h,
                    preserveAspectRatio=True, mask='auto')
        c.rect(x, thumb_y, thumb_w, thumb_h, stroke=1, fill=0)

# ───── BONUS REMINDER ─────
bonus_y = thumb_y - 12 * mm
c.setFillColor(RED)
c.setFont("Helvetica-Bold", 11)
c.drawCentredString(W/2, bonus_y, "🎁 + 4 BONOS EXCLUSIVOS INCLUIDOS")
c.setFillColor(DARK)
c.setFont("Helvetica", 8.5)
c.drawCentredString(W/2, bonus_y - 5 * mm,
                    "Hangul Completo · 100 Expresiones · 200 Frases · Cultura Coreana")

# ───── FOOTER ─────
c.setStrokeColor(GOLD)
c.setLineWidth(0.5)
c.line(30 * mm, 14 * mm, W - 30 * mm, 14 * mm)
c.setFillColor(GREY)
c.setFont("Helvetica", 7.5)
c.drawCentredString(W/2, 9 * mm,
                    "© 2026 Coreano Sin Complicaciones · Garantía de 7 días · Acceso de por vida")
c.drawCentredString(W/2, 5 * mm,
                    "Soporte por correo al email registrado en tu compra")

c.showPage()
c.save()

print(f"saved {OUT} ({OUT.stat().st_size/1024:.0f} KB)")
