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
    d.text((40, 105), "EXPEDIENTE N.º 005", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 40))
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
im = base(0); put(im, folder("¿EL TRUCO ES ARGENTINO?", "Según quién cuente: España, Arabia o la pampa"), 540, 280, -1, maxw=960)
put(im, polaroid("img/soldados.jpg", 760, "Naipes, 1852"), 540, 860, 3, maxw=820); chrome(im, 1); S.append(im)
# 2 lo que se dice
im = base(1); put(im, card(["Una guía de La Nación", "lo presenta como un", "juego «de origen", "argentino y bonaerense»."], "LO QUE SE DICE"), 540, 420, -2)
im.alpha_composite(stamp("¿SEGURO?", 110), (300, 800)); chrome(im, 2); S.append(im)
# 3 antepasado europeo
im = base(2); put(im, polaroid("img/Spanish_deck_printed_in_Valencia_in_1778.jpg", 620, "Valencia, 1778"), 400, 400, -4, maxw=640)
put(im, card(["Existe un juego llamado", "«truc», con baraja", "española, que se juega", "en Valencia, Cataluña", "y el sur de Francia."], "EL ANTEPASADO", w=860), 560, 1010, 2); chrome(im, 3); S.append(im)
# 4 el nombre
im = base(3); put(im, card(["Para unos, viene del", "árabe «truk»: engaño.", "Para el lingüista Joan", "Coromines, tiene raíz", "latina."], "¿Y EL NOMBRE?"), 540, 430, 2)
im.alpha_composite(stamp("VERSIONES CRUZADAS", 80, ang=-4), (130, 860)); chrome(im, 4); S.append(im)
# 5 cómo llegó
im = base(4); put(im, polaroid("img/soldados.jpg", 700, "Soldados de Rosas"), 540, 440, -3, maxw=820)
put(im, card(["Llegó con los españoles", "y se juega desde la", "época colonial."], "CÓMO LLEGÓ", w=820), 540, 1050, 2); chrome(im, 5); S.append(im)
# 6 lo que es de acá
im = base(5); put(im, card(["Según el investigador", "Nicolás Martínez Sáez", "(UNMdP), en el Río de", "la Plata se cruzaron", "el «truque» y la «flor»:", "así nació el truquiflor."], "LO QUE SÍ ES DE ACÁ", w=920), 540, 470, -1)
put(im, polaroid("img/Benet_Barber.jpg", 420, "Naipes, 1815"), 820, 1010, 5, maxw=330); chrome(im, 6); S.append(im)
# 7 veredicto
im = base(6); put(im, card(["El antepasado es europeo.", "La versión que jugamos,", "el «truquiflor», se armó", "en el Río de la Plata,", "según Martínez Sáez."], "VEREDICTO", w=920), 540, 470, 1)
im.alpha_composite(stamp("VERSIÓN DISCUTIDA", 110, color=(20, 20, 20)), (90, 860)); chrome(im, 7); S.append(im)
# 8 fuentes + cierre
im = base(7); put(im, card(["La Nación (campo).", "El Cronista.", "N. Martínez Sáez,", "UN de Mar del Plata.", "Wikipedia: Truc.", "Imágenes: Commons,", "dominio público."], "FUENTES", w=960), 540, 520, 0)
lg = Image.open("sqc_logo_estencil.png").resize((300, 300)); im.alpha_composite(lg, (390, 970))
ImageDraw.Draw(im).text((540, 1290), "¿Vos lo sabías? Guardalo 👇".replace(" 👇", ""), fill=(250, 240, 220), font=font("PermanentMarker-Regular.ttf", 44), anchor="mm")
chrome(im, 8, last=True); S.append(im)
import os; os.makedirs("salida", exist_ok=True)
for i, s in enumerate(S, 1): s.convert("RGB").save(f"salida/carrusel_{i}.jpg", quality=92)
sheet = Image.new("RGB", (4 * 270, 2 * 338), "white")
for i, s in enumerate(S): sheet.paste(s.convert("RGB").resize((270, 338)), ((i % 4) * 270, (i // 4) * 338))
sheet.save("/tmp/truco.jpg")
