"""SQC carousel (4:5) built from the same detective board as the Reel."""
from PIL import Image, ImageDraw
import render as R  # reuses board, layout, fonts, stamps

OW, OH = 1080, 1350
B, I, font = R.board, R.I, R.font

def crop(cx, cy, vh):
    vw = vh * OW / OH
    x0 = min(max(0, cx - vw / 2), R.BW - vw); y0 = min(max(0, cy - vh / 2), R.BH - vh)
    return B.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + vw, y0 + vh)).convert("RGBA"), (x0, y0, OW / vw)

def stamp(im, text, color, size, pos, ang):
    s = R.make_stamp(text, color, size).rotate(ang, expand=True)
    im.alpha_composite(s, (int(pos[0] - s.width / 2), int(pos[1] - s.height / 2)))

def strip(im, text, y, size=58, fnt="SpecialElite-Regular.ttf", bg=(245, 240, 228, 245), fg=(20, 20, 20)):
    d = ImageDraw.Draw(im); f = font(fnt, size)
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) > OW - 160: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    lh = int(size * 1.35); h = lh * len(lines) + 50
    d.rectangle([50, y, OW - 50, y + h], fill=bg)
    for i, ln in enumerate(lines):
        d.text((80, y + 25 + i * lh), ln, fill=fg, font=f)
    return y + h

def counter(im, n, total):
    d = ImageDraw.Draw(im)
    d.rectangle([OW - 190, 40, OW - 40, 110], fill=(196, 28, 28))
    d.text((OW - 115, 75), f"{n}/{total}", fill=(255, 255, 255), font=font("Anton-Regular.ttf", 44), anchor="mm")

def finish(im, n, total, swipe=True):
    counter(im, n, total)
    d = ImageDraw.Draw(im)
    if swipe:
        d.text((OW - 60, OH - 60), "deslizá →", fill=(255, 255, 255), font=font("PermanentMarker-Regular.ttf", 46), anchor="rs", stroke_width=3, stroke_fill=(30, 20, 10))
    return im.convert("RGB")

T = 6
RED = (196, 28, 28, 235)
slides = []

# 1 portada
im, _ = crop(I["folder"][0], I["folder"][1] + 520, 2200)
stamp(im, "CASO N.º 001", RED, 110, (740, 600), -6)
strip(im, "¿San Martín cruzó los Andes en caballo blanco?", 960, 70, "Anton-Regular.ttf")
slides.append(finish(im, 1, T))

# 2 la imagen de siempre
im, (x0, y0, sc) = crop(I["painting"][0], I["painting"][1] + 150, 1900)
stamp(im, "PINTADO EN 1909", RED, 130, ((I["painting"][0] - x0) * sc, (I["painting"][1] - 120 - y0) * sc), -10)
strip(im, "La imagen que todos tenemos viene de este cuadro de Julio Vila y Prades.", 1000)
slides.append(finish(im, 2, T))

# 3 la nota
im, _ = crop(I["note1"][0] - 200, I["note1"][1] + 120, 1700)
strip(im, "Casi cien años después del cruce. No es un registro: es una interpretación.", 1000)
slides.append(finish(im, 3, T))

# 4 las crónicas
im, (x0, y0, sc) = crop(I["chron"][0] - 250, I["chron"][1] - 80, 2300)
stamp(im, "DOCUMENTADO", RED, 110, ((I["chron"][0] + 20 - x0) * sc, (I["chron"][1] + 330 - y0) * sc), 8)
strip(im, "Gran parte del cruce se hizo a lomo de mula, el animal que mejor aguanta la cordillera.", 140)
slides.append(finish(im, 4, T))

# 5 veredicto
im, _ = crop(R.BW / 2, R.BH / 2 - 250, 3740)
strip(im, "El caballo blanco es una imagen. La mula, un dato.", 140, 64, "Anton-Regular.ttf")
stamp(im, "VEREDICTO", (20, 20, 20, 240), 150, (540, 1120), -4)
slides.append(finish(im, 5, T))

# 6 fuentes
im = Image.new("RGBA", (OW, OH), (239, 233, 220, 255)); d = ImageDraw.Draw(im)
d.text((80, 110), "FUENTES DEL CASO", fill=(196, 28, 28), font=font("Anton-Regular.ttf", 84))
src = [
    "• MDZ Online, «Las mulas del general",
    "  San Martín» (2023).",
    "• Diario Uno, «La osadía de San Martín» (2017).",
    "• J. Vila y Prades, El cruce de los Andes (1909).",
    "  Dominio público, Wikimedia Commons.",
    "• A. Ballerini, El cruce de la Cordillera",
    "  de los Andes (1890). Dominio público,",
    "  Wikimedia Commons.",
]
for i, s in enumerate(src):
    d.text((80, 270 + i * 82), s, fill=(25, 25, 25), font=font("SpecialElite-Regular.ttf", 42))
d.text((80, 930), "¿Vos lo sabías?", fill=(196, 28, 28), font=font("PermanentMarker-Regular.ttf", 80))
d.rectangle([80, 1110, 300, 1230], fill=(196, 28, 28))
d.text((190, 1170), "SQC", fill=(255, 255, 255), font=font("Anton-Regular.ttf", 80), anchor="mm")
d.text((330, 1150), "Según Quién Cuente", fill=(25, 25, 25), font=font("SpecialElite-Regular.ttf", 50))
slides.append(finish(im, 6, T, swipe=False))

for i, s in enumerate(slides, 1):
    s.save(f"carrusel_{i}.jpg", quality=92)
sheet = Image.new("RGB", (360 * 3 + 40, 450 * 2 + 30), (30, 30, 30))
for i, s in enumerate(slides):
    sheet.paste(s.resize((360, 450)), (10 + (i % 3) * 370, 10 + (i // 3) * 460))
sheet.save("carrusel_vista.jpg", quality=90)
print("ok")
