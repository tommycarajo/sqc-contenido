import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import bb_base as B
from bb_base import font, polaroid, index_card, shadowed_paste
W, H = 1080, 1350; N = 8
CORK = B.cork().convert("RGBA")
def base(i):
    x0 = 100 + (i % 3) * 300; y0 = 200 + (i % 4) * 520
    return CORK.crop((x0, y0, x0 + W * 2, y0 + H * 2)).resize((W, H))
def stamp(text, size=90, color=(196, 28, 28), ang=-6):
    f = font("Anton-Regular.ttf", size); tw = int(f.getlength(text)); th = int(size * 1.3)
    im = Image.new("L", (tw + 70, th + 50), 0); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, im.width - 8, im.height - 8], 12, outline=255, width=8)
    d.text((im.width / 2, im.height / 2), text, font=f, fill=255, anchor="mm")
    m = np.asarray(im, np.float32) * (np.random.default_rng(len(text)).random(im.size[::-1]) > 0.18)
    out = Image.new("RGBA", im.size, color + (0,)); out.putalpha(Image.fromarray((m * 0.9).astype(np.uint8)))
    return out.rotate(ang, expand=True, resample=Image.BICUBIC)
def folder(title, sub, w=980):
    c = Image.new("RGBA", (w, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 40, w, 360], 16, fill=(214, 186, 128, 255)); d.rounded_rectangle([0, 0, 340, 90], 16, fill=(214, 186, 128, 255))
    d.text((40, 105), "EXPEDIENTE N.º 010", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 40))
    s = 96
    while d.textlength(title, font=font("Anton-Regular.ttf", s)) > w - 80: s -= 4
    d.text((40, 160), title, fill=(25, 20, 15), font=font("Anton-Regular.ttf", s))
    d.text((40, 295), sub, fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 34)); return c
def chrome(im, i, last=False):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([W - 150, 40, W - 40, 100], 12, fill=(196, 28, 28)); d.text((W - 95, 70), f"{i}/{N}", fill="white", font=font("Anton-Regular.ttf", 36), anchor="mm")
    if not last: d.text((W - 60, H - 60), "deslizá →", fill=(250, 240, 220), font=font("PermanentMarker-Regular.ttf", 40), anchor="rm")
def card(lines, title, w=900):
    c = index_card(lines, title=title, w=1150)
    return c.resize((w, int(c.height * w / c.width)), Image.LANCZOS)
def put(im, item, cx, cy, ang=0, maxw=None):
    if maxw and item.width > maxw: item = item.resize((maxw, int(item.height * maxw / item.width)), Image.LANCZOS)
    it = item.convert("RGBA").rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", it.size, (0, 0, 0, 0)); sh.putalpha(it.split()[3].point(lambda v: int(v * 0.5))); sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = int(cx - it.width / 2), int(cy - it.height / 2)
    im.alpha_composite(sh, (x + 8, y + 12)); im.alpha_composite(it, (x, y))
S = []
# 1 portada
import os, sys
sys.path.insert(0, "/home/claude/sqc-contenido/motor")
from PIL import ImageOps, ImageEnhance
def portada_slide(img, lineas, foco=(0.5, 0.3), numero=10):
    im = Image.open(img).convert("RGB"); im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=foco)
    g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.15); im = ImageOps.colorize(g, (20, 16, 12), (236, 224, 200))
    grad = Image.new("L", (1, H))
    for y in range(H): grad.putpixel((0, y), int(245 * min(1, max(0, (y - 420) / (H - 420)) * 1.6) ** 0.9))
    im = Image.composite(Image.new("RGB", (W, H), (10, 8, 6)), im, grad.resize((W, H))).convert("RGBA")
    d = ImageDraw.Draw(im); f = font("Anton-Regular.ttf", 64); sello = f"CASO N.º {numero:03d}"
    sw = int(f.getlength(sello)) + 60; s = Image.new("RGBA", (sw, 110), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
    sd.rectangle([4, 4, sw - 4, 106], outline=(200, 30, 30, 255), width=7); sd.text((30, 14), sello, font=f, fill=(200, 30, 30, 255))
    s = s.rotate(-4, expand=True, resample=Image.BICUBIC); im.alpha_composite(s, (60, 60))
    lg = Image.open("sqc_logo_estencil.png").convert("RGBA"); lg.thumbnail((150, 150)); im.alpha_composite(lg, (W - 210, 50))
    tam = 150; f = font("Anton-Regular.ttf", tam)
    while max(f.getlength(l.replace("*", "")) for l in lineas) > W - 140: tam -= 6; f = font("Anton-Regular.ttf", tam)
    alto = int(tam * 1.08); y = H - 110 - alto * len(lineas)
    for l in lineas:
        x = (W - f.getlength(l.replace("*", ""))) / 2; rojo = False
        for t in l.split("*"):
            if t: d.text((x + 4, y + 5), t, font=f, fill=(0, 0, 0)); d.text((x, y), t, font=f, fill=(200, 30, 30) if rojo else (244, 236, 220)); x += f.getlength(t)
            rojo = not rojo
        y += alto
    d.text((W - 60, H - 50), "deslizá →", fill=(250, 240, 220), font=font("PermanentMarker-Regular.ttf", 40), anchor="rm")
    return im
S = []
S.append(portada_slide("img/Mariano_Moreno.jpg", ["¿ENVENENARON", "A *MORENO*", "EN ALTA MAR?"], (0.5, 0.25)))
im = base(1); put(im, card(["Secretario de la", "Primera Junta. En enero", "de 1811 se embarca", "hacia Londres en", "misión diplomática."], "LO QUE SE SABE", w=900), 540, 380, -2)
put(im, polaroid("img/Mariano_Moreno_en_su_mesa_de_trabajo_2.jpg", 640, "Moreno (1908)"), 540, 970, 3, maxw=660); chrome(im, 2); S.append(im)
im = base(2); put(im, card(["Murió el 4 de marzo", "de 1811, en alta mar.", "Su cuerpo fue arrojado", "al agua envuelto en", "una bandera británica."], "LA MUERTE", w=920), 540, 470, 1)
im.alpha_composite(stamp("SIN CUERPO", 120), (250, 860)); chrome(im, 3); S.append(im)
im = base(3); put(im, polaroid("img/Car_tula_Vida_y_Memorias_Mariano_Moreno.jpg", 460, "Londres, 1812"), 330, 420, -4, maxw=460)
put(im, card(["Su hermano Manuel, que", "viajaba con él, escribió", "que el capitán le dio", "4 gramos de", "tártaro emético."], "LA FUENTE", w=760), 620, 1080, 2); chrome(im, 4); S.append(im)
im = base(4); put(im, polaroid("img/Cornelio_Saavedra_-_1810.jpg", 480, "Saavedra"), 760, 430, 4, maxw=460)
put(im, card(["Para algunos", "historiadores, fue un", "envenenamiento ordenado", "por su rival en la Junta,", "Cornelio Saavedra."], "VERSIÓN 1", w=860), 500, 1000, -2); chrome(im, 5); S.append(im)
im = base(5); put(im, card(["Para otros, fue un", "remedio de la época", "mal administrado: una", "dosis excesiva.", "Y el historiador Gabriel", "Di Meglio: «eran fuertes", "adversarios, no enemigos»."], "VERSIÓN 2", w=940), 540, 560, 1); chrome(im, 6); S.append(im)
im = base(6); put(im, card(["El relato del veneno sale", "del libro de su hermano,", "que según la investigadora", "Daniela Paolini escribió", "para reivindicarlo."], "LO QUE NO CIERRA", w=940), 540, 450, -1)
im.alpha_composite(stamp("UNA SOLA FUENTE", 100), (150, 830)); chrome(im, 7); S.append(im)
im = base(7); put(im, card(["Según su hermano, hubo", "una dosis excesiva. Si", "fue un crimen o un error,", "no está probado."], "VEREDICTO", w=920), 540, 300, 1)
im.alpha_composite(stamp("SIN CONFIRMAR", 120, color=(20, 20, 20)), (190, 520))
put(im, card(["Perfil · Infobae · educ.ar", "SIIC Salud · Correo del Sur", "Noticias (Perfil) · U. Cádiz", "Imágenes: Commons, d. p."], "FUENTES", w=820), 540, 1010, 0)
lg = Image.open("sqc_logo_estencil.png").resize((170, 170)); im.alpha_composite(lg, (880, 1150)); chrome(im, 8, last=True); S.append(im)
os.makedirs("salida", exist_ok=True)
for i, s in enumerate(S, 1): s.convert("RGB").save(f"salida/carrusel_{i}.jpg", quality=92)
sheet = Image.new("RGB", (4 * 270, 2 * 338), "white")
for i, s in enumerate(S): sheet.paste(s.convert("RGB").resize((270, 338)), ((i % 4) * 270, (i // 4) * 338))
sheet.save("/tmp/moreno.jpg")
