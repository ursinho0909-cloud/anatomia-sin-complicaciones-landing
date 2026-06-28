from PIL import Image, ImageDraw

DEP = r"C:\Users\User\AppData\Local\Temp\e3ee0de5-7989-4925-86f4-618d0098d194_dep-7.zip.194\dep-7_final.jpg"
OUT = r"C:\Users\User\Desktop\dep7_debug.jpg"

im = Image.open(DEP).convert("RGB").copy()
draw = ImageDraw.Draw(im)

# tentativa final: dentro do bezel, depois do notch
# coords baseadas em observacao visual cuidadosa
draw.rectangle([265, 1150, 660, 1600], outline=(255, 0, 255), width=8)  # magenta
im.save(OUT, "JPEG", quality=85)
print(f"saved {OUT}")
