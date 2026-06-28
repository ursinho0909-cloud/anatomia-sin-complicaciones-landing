"""
Gera PDF de 1 pagina com o link da area de miembros
Visual: marca Coreano Sin Complicaciones, paleta taegukgi (azul + vermelho coreanos),
elementos sutis de cerejeira/coreano
"""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path

OUT = Path(r"C:\Users\User\Desktop\Coreano-Sin-Complicaciones-ACCESO.pdf")
HERO = Path(r"C:\Users\User\Desktop\coreano-descomplicado-landing-es\assets\hero-kit.png")

# cores
KOREA_BLUE = HexColor("#0047A0")
KOREA_BLUE_DARK = HexColor("#003575")
KOREA_RED = HexColor("#CD2E3A")
CREAM = HexColor("#fbf8f1")
TEXT_DARK = HexColor("#2c2c2c")
GRAY = HexColor("#6b6b6b")
GOLD = HexColor("#c9a96e")

LINK = "https://coreano-area-miembros.pages.dev"

W, H = A4  # 595 x 842 points

c = canvas.Canvas(str(OUT), pagesize=A4)

# Fundo creme
c.setFillColor(CREAM)
c.rect(0, 0, W, H, fill=1, stroke=0)

# Banda superior azul-coreano
c.setFillColor(KOREA_BLUE)
c.rect(0, H - 110, W, 110, fill=1, stroke=0)

# Marca no topo (branca)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 22)
c.drawCentredString(W / 2, H - 50, "Coreano Sin Complicaciones")
c.setFont("Helvetica", 11)
c.drawCentredString(W / 2, H - 75, "+100 Mapas Mentales Visuales · Acceso de por vida")
# bandeira coreana mini (so a representacao circular)
c.setFillColor(white)
c.circle(W / 2 - 165, H - 60, 14, fill=1)
c.setFillColor(KOREA_RED)
# emoji-like simplificacao: arco vermelho
c.wedge(W/2-165-14, H-60-14, W/2-165+14, H-60+14, 0, 180, fill=1, stroke=0)
c.setFillColor(KOREA_BLUE)
c.wedge(W/2-165-14, H-60-14, W/2-165+14, H-60+14, 180, 180, fill=1, stroke=0)

# Linha decorativa dourada
c.setStrokeColor(GOLD)
c.setLineWidth(1.5)
c.line(W / 2 - 100, H - 130, W / 2 + 100, H - 130)

# Título de boas-vindas
c.setFillColor(TEXT_DARK)
c.setFont("Helvetica-Bold", 28)
c.drawCentredString(W / 2, H - 175, "¡Bienvenido/a!")

c.setFont("Helvetica", 12)
c.setFillColor(GRAY)
c.drawCentredString(W / 2, H - 200, "Tu acceso está listo. Empieza a estudiar coreano hoy.")

# Mockup do produto (imagem do hero-kit)
if HERO.exists():
    img = ImageReader(str(HERO))
    iw, ih = 180, 225
    c.drawImage(img, (W - iw) / 2, H - 460, iw, ih,
                preserveAspectRatio=True, mask='auto')

# Box do CTA (azul-coreano gradient simulado)
box_y = H - 600
c.setFillColor(KOREA_BLUE)
c.roundRect(60, box_y, W - 120, 130, 18, fill=1, stroke=0)

c.setFillColor(white)
c.setFont("Helvetica-Bold", 14)
c.drawCentredString(W / 2, box_y + 95, "Tu enlace de acceso oficial:")

# URL grande
c.setFillColor(white)
c.setFont("Helvetica-Bold", 16)
url_text = "coreano-area-miembros.pages.dev"
c.drawCentredString(W / 2, box_y + 60, url_text)
# Link clicavel cobre toda a area do box
c.linkURL(LINK, (60, box_y, W - 60, box_y + 130), relative=0)

# botao falso
c.setFillColor(KOREA_RED)
c.roundRect(W / 2 - 90, box_y + 15, 180, 30, 15, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 12)
c.drawCentredString(W / 2, box_y + 25, "ACCEDER AHORA →")

# Instrucoes
c.setFillColor(TEXT_DARK)
c.setFont("Helvetica-Bold", 13)
c.drawCentredString(W / 2, H - 640, "Cómo empezar:")

c.setFont("Helvetica", 11)
c.setFillColor(GRAY)
steps = [
    "1.  Haz clic en el enlace arriba (o cópialo en tu navegador).",
    "2.  Explora los 6 módulos: A1 · A2 · B1 · B2 · C1 · C2.",
    "3.  Descarga tus 4 bonos exclusivos en la sección Bonos.",
    "4.  Guarda este PDF — tu acceso es de por vida.",
]
y = H - 665
for s in steps:
    c.drawString(80, y, s)
    y -= 18

# Suporte
c.setFillColor(TEXT_DARK)
c.setFont("Helvetica-Bold", 11)
c.drawCentredString(W / 2, 110, "¿Tienes dudas?")
c.setFillColor(GRAY)
c.setFont("Helvetica", 10)
c.drawCentredString(W / 2, 95, "Escríbenos por el correo registrado en tu compra de Hotmart.")
c.drawCentredString(W / 2, 80, "Tu acceso es permanente y funciona en celular, tablet o computadora.")

# Footer
c.setStrokeColor(GOLD)
c.setLineWidth(0.8)
c.line(60, 55, W - 60, 55)

c.setFillColor(GRAY)
c.setFont("Helvetica-Oblique", 9)
c.drawCentredString(W / 2, 40, "Coreano Sin Complicaciones · Aprende coreano de forma visual y definitiva")
c.setFillColor(KOREA_RED)
c.setFont("Helvetica-Bold", 9)
c.drawCentredString(W / 2, 25, "🇰🇷  ¡Buen estudio!")

c.showPage()
c.save()

print(f"PDF gerado: {OUT}")
print(f"Tamanho: {OUT.stat().st_size / 1024:.1f} KB")
