"""Builds the detective-board background (static layer) for an SQC case Reel."""
import json, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance
import numpy as np

W, H = 3000, 5000
random.seed(7); np.random.seed(7)
F = "fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)

def cork():
    base = np.zeros((H, W, 3), np.float32)
    base[:] = (176, 128, 82)
    n1 = np.random.rand(H // 4, W // 4)
    n1 = np.array(Image.fromarray((n1 * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
    n2 = np.random.rand(H, W)
    tex = (n1 - 0.5) * 36 + (n2 - 0.5) * 50
    img = base + tex[..., None] * np.array([1.0, 0.85, 0.65])
    # dark cork granules
    for _ in range(26000):
        x, y = random.randrange(W), random.randrange(H)
        r = random.choice([1, 1, 2, 2, 3])
        img[max(0, y - r):y + r, max(0, x - r):x + r] *= random.uniform(0.6, 0.85)
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(img).filter(ImageFilter.GaussianBlur(0.6))
    # wooden frame shadow / vignette
    v = Image.new("L", (W, H), 0); d = ImageDraw.Draw(v)
    d.rectangle([0, 0, W, H], fill=255)
    mask = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(mask)
    dm.rectangle([60, 60, W - 60, H - 60], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(120))
    dark = ImageEnhance.Brightness(im).enhance(0.55)
    return Image.composite(im, dark, mask)

def shadowed_paste(board, item, x, y, angle):
    item = item.convert("RGBA").rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", item.size, (0, 0, 0, 0))
    a = item.split()[3].point(lambda p: 110 if p > 0 else 0)
    sh.putalpha(a)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    board.alpha_composite(sh, (x + 18, y + 26))
    board.alpha_composite(item, (x, y))
    return (x + item.width // 2, y + item.height // 2, item.width, item.height)

def aged(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.8)
    warm = Image.new("RGB", img.size, (238, 214, 170))
    return Image.blend(img, warm, 0.12)

def polaroid(path, w, caption, placeholder_ratio=0.75):
    try:
        ph = aged(Image.open(path))
    except Exception:
        ph = Image.new("RGB", (1000, int(1000 * placeholder_ratio)), (90, 90, 90))
        ImageDraw.Draw(ph).text((40, 40), "[imagen de archivo]", fill=(200, 200, 200), font=font("SpecialElite-Regular.ttf", 60))
    ph = ph.resize((w, int(w * ph.height / ph.width)), Image.LANCZOS)
    pad, bottom = 40, 190
    card = Image.new("RGBA", (w + pad * 2, ph.height + pad + bottom), (246, 242, 232, 255))
    card.paste(ph, (pad, pad))
    d = ImageDraw.Draw(card)
    d.text((pad + 10, ph.height + pad + 45), caption, fill=(30, 30, 30), font=font("PermanentMarker-Regular.ttf", 64))
    return card

def index_card(lines, w=1150, title=None, ruled=True):
    fs = font("SpecialElite-Regular.ttf", 66)
    lh = 92
    h = 120 + lh * len(lines) + (90 if title else 0)
    card = Image.new("RGBA", (w, h), (250, 248, 240, 255))
    d = ImageDraw.Draw(card)
    if ruled:
        d.line([(0, 95), (w, 95)], fill=(214, 82, 82), width=4)
        for i in range(1, 30):
            yy = 95 + i * lh
            if yy < h: d.line([(0, yy), (w, yy)], fill=(160, 190, 215), width=2)
    y = 30
    if title:
        d.text((50, 10), title, fill=(160, 40, 35), font=font("Anton-Regular.ttf", 64)); y = 105
    for i, ln in enumerate(lines):
        d.text((50, y + 8 + i * lh + (0 if title else 85)), ln, fill=(25, 25, 25), font=fs)
    return card

def folder_label():
    w, h = 1500, 520
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 60, w, h], 18, fill=(214, 186, 128, 255))
    d.rounded_rectangle([0, 0, 520, 120], 18, fill=(214, 186, 128, 255))
    d.text((60, 150), "EXPEDIENTE", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 70))
    d.text((60, 235), "¿CABALLO BLANCO?", fill=(25, 20, 15), font=font("Anton-Regular.ttf", 150))
    d.text((60, 430), "San Martín · Cruce de los Andes · 1817", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 52))
    return c

def pin(board, x, y):
    d = ImageDraw.Draw(board)
    d.ellipse([x - 26 + 8, y - 26 + 10, x + 26 + 8, y + 26 + 10], fill=(0, 0, 0, 90))
    d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=(196, 30, 30, 255))
    d.ellipse([x - 12, y - 16, x + 2, y - 2], fill=(255, 140, 140, 255))

def string(board, a, b):
    d = ImageDraw.Draw(board)
    # slight sag
    pts = []
    for i in range(41):
        t = i / 40
        x = a[0] + (b[0] - a[0]) * t
        y = a[1] + (b[1] - a[1]) * t + math.sin(math.pi * t) * 60
        pts.append((x, y))
    d.line([(p[0] + 6, p[1] + 10) for p in pts], fill=(0, 0, 0, 70), width=9)
    d.line(pts, fill=(185, 22, 22, 255), width=8)

def main():
    board = cork().convert("RGBA")
    L = {}
    L["folder"] = shadowed_paste(board, folder_label(), 760, 260, 2)
    L["painting"] = shadowed_paste(board, polaroid("img/vila.jpg", 1500, "J. Vila y Prades, 1909"), 260, 1000, -3)
    L["note1"] = shadowed_paste(board, index_card(["Pintado en 1909.", "El cruce fue en 1817:", "casi 100 años antes."], title="NOTA"), 1700, 2350, 4)
    L["mules"] = shadowed_paste(board, polaroid("img/ballerini.jpg", 1400, "A. Ballerini, 1890 · la tropa"), 300, 2800, 2)
    L["chron"] = shadowed_paste(board, index_card(["Gran parte del cruce", "se hizo a lomo de mula.", "Aguanta frío, altura", "y falta de agua."], title="LAS CRÓNICAS"), 1650, 3500, -3)
    pins = {
        "folder": (L["folder"][0] - L["folder"][2] // 2 + 170, L["folder"][1] - L["folder"][3] // 2 + 70),
        "painting": (L["painting"][0] + L["painting"][2] // 2 - 140, L["painting"][1] - L["painting"][3] // 2 + 40),
        "note1": (L["note1"][0], L["note1"][1] - L["note1"][3] // 2 + 30),
        "mules": (L["mules"][0] - 60, L["mules"][1] - L["mules"][3] // 2 + 40),
        "chron": (L["chron"][0], L["chron"][1] - L["chron"][3] // 2 + 30),
    }
    sticky = Image.new("RGBA", (620, 520), (247, 222, 92, 255))
    ImageDraw.Draw(sticky).text((50, 120), "¿y la mula?", fill=(30, 30, 30), font=font("PermanentMarker-Regular.ttf", 110))
    L["sticky"] = shadowed_paste(board, sticky, 2050, 1150, 6)
    for a, b in [("folder", "painting"), ("painting", "note1"), ("note1", "mules"), ("mules", "chron")]:
        string(board, pins[a], pins[b])
    for p in pins.values(): pin(board, *p)
    board.convert("RGB").save("board.jpg", quality=92)
    json.dump({"items": L, "pins": pins, "size": [W, H]}, open("layout.json", "w"))
    print("board ok", W, H)

if __name__ == "__main__":
    main()
