import numpy as np, textwrap, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/reel/logo")
W, H = 1080, 1350
def F(n, s): return ImageFont.truetype("f/" + n, s)
rng = np.random.default_rng(7)
def paper(col, grain=7, seed=1):
    r = np.random.default_rng(seed)
    n = np.asarray(Image.fromarray((r.random((H // 4, W // 4)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)
    a = np.array(col, np.float32)[None, None] + ((n - 128) * 0.06)[..., None] + r.normal(0, grain, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > width and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines
def stamp(text, color, size=64, pad=26, angle=-6, seed=3):
    f = F("Anton-Regular.ttf", size)
    tw = int(f.getlength(text)); th = int(size * 1.25)
    im = Image.new("L", (tw + pad * 2 + 20, th + pad * 2 + 20), 0); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, im.width - 10, im.height - 10], 14, outline=255, width=9)
    d.text((im.width / 2, im.height / 2), text, font=f, fill=255, anchor="mm")
    r = np.random.default_rng(seed); m = np.asarray(im, np.float32)
    m *= (r.random(m.shape) > 0.16)
    m = np.asarray(Image.fromarray(m.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)
    out = Image.new("RGBA", im.size, color + (0,)); out.putalpha(Image.fromarray((m * 0.9).astype(np.uint8)))
    return out.rotate(angle, expand=True, resample=Image.BICUBIC)
def shadow_paste(base, item, x, y, angle=0, blur=12, off=(8, 12)):
    it = item.rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", it.size, (0, 0, 0, 0)); sh.putalpha(it.split()[3].point(lambda v: v * 0.45))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh, (x + off[0], y + off[1])); base.alpha_composite(it, (x, y))
VER = {"CONFIRMADO": (24, 120, 60), "AMBIGUO": (196, 128, 0), "NO SE SOSTIENE": (186, 24, 26)}
LOGO = Image.open("/home/claude/reel/radio/sqc_logo_estencil.png").resize((150, 150))

# ---------------- A: MESA DE REDACCIÓN ----------------
def clipping(lines_spec, w, bg=(236, 232, 220)):
    """lines_spec: list of (text, font, color, highlight)"""
    tmp = Image.new("RGBA", (w, 2000)); d = ImageDraw.Draw(tmp); y = 36
    rows = []
    for txt, fnt, col, hl in lines_spec:
        for ln in wrap(d, txt, fnt, w - 70):
            rows.append((ln, fnt, col, hl, y)); y += int(fnt.size * 1.35)
        y += 10
    h = y + 30
    c = paper(bg, 4, seed=w).crop((0, 0, w, h)); d = ImageDraw.Draw(c)
    for ln, fnt, col, hl, yy in rows:
        if hl:
            tl = d.textlength(ln, font=fnt)
            d.rectangle([30, yy + fnt.size * 0.18, 40 + tl, yy + fnt.size * 1.12], fill=(255, 226, 60, 200))
        d.text((35, yy), ln, font=fnt, fill=col)
    # torn edges
    m = Image.new("L", c.size, 255); md = ImageDraw.Draw(m)
    for x in range(0, w, 6):
        md.rectangle([x, 0, x + 6, int(rng.integers(0, 7))], fill=0); md.rectangle([x, h - int(rng.integers(0, 7)), x + 6, h], fill=0)
    c.putalpha(m); return c
def A_bg():
    b = paper((58, 52, 47), 9, seed=11)  # desk
    return b
def A1():
    b = A_bg(); d = ImageDraw.Draw(b)
    head = clipping([("CHEQUEO SQC N.º 1", F("IBMPlexMono-Bold.ttf", 30), (150, 20, 22), False),
                     ("¿Se terminan las indemnizaciones?", F("OldStandard-Bold.ttf", 96), (20, 20, 20), False),
                     ("Lo que dice la ley, sin versiones.", F("OldStandard-Italic.ttf", 44), (60, 60, 60), False)], 900)
    shadow_paste(b, head, 70, 150, -1.5)
    c1 = clipping([("MEDIO A", F("IBMPlexMono-Bold.ttf", 24), (120, 120, 120), False),
                   ("“El nuevo fondo reemplaza la indemnización”", F("OldStandard-Bold.ttf", 40), (25, 25, 25), False)], 470)
    c2 = clipping([("MEDIO B", F("IBMPlexMono-Bold.ttf", 24), (120, 120, 120), False),
                   ("“Los jubilados pagarán los despidos”", F("OldStandard-Bold.ttf", 40), (25, 25, 25), False)], 450)
    shadow_paste(b, c1, 50, 800, 3); shadow_paste(b, c2, 560, 860, -4)
    d.text((540, 1250), "deslizá →", font=F("PermanentMarker-Regular.ttf", 46), fill=(255, 226, 60), anchor="mm")
    return b
def A2():
    b = A_bg()
    doc = clipping([("BOLETÍN OFICIAL · LEY 27.802 · ART. 51", F("IBMPlexMono-Bold.ttf", 26), (90, 90, 90), False),
                    ("…para el cálculo de la base", F("LibreBaskerville-Regular.ttf" if False else "OldStandard-Regular.ttf", 40), (30, 30, 30), False),
                    ("no tendrán incidencia los conceptos de pago no mensuales", F("OldStandard-Regular.ttf", 40), (30, 30, 30), True),
                    ("…", F("OldStandard-Regular.ttf", 40), (30, 30, 30), False)], 940)
    shadow_paste(b, doc, 60, 120, -1)
    note = clipping([("LO QUE SÍ CAMBIÓ", F("Anton-Regular.ttf", 64), (150, 20, 22), False),
                     ("· El aguinaldo, las vacaciones y los premios no mensuales ya no cuentan en la base.", F("IBMPlexMono-Medium.ttf", 33), (25, 25, 25), False),
                     ("· Cobrarla cierra cualquier otro reclamo por el despido.", F("IBMPlexMono-Medium.ttf", 33), (25, 25, 25), False)], 900, bg=(246, 244, 238))
    shadow_paste(b, note, 90, 640, 1.5)
    d = ImageDraw.Draw(b); d.text((820, 600), "¡ojo acá!", font=F("PermanentMarker-Regular.ttf", 46), fill=(255, 226, 60), anchor="mm")
    return b
def A3():
    b = A_bg()
    c = clipping([("LA FRASE", F("IBMPlexMono-Bold.ttf", 26), (120, 120, 120), False),
                  ("“El fondo viene a reemplazar la indemnización tradicional”", F("OldStandard-Bold.ttf", 58), (25, 25, 25), False),
                  ("— publicado por sitios de recursos humanos", F("OldStandard-Italic.ttf", 32), (90, 90, 90), False)], 900)
    shadow_paste(b, c, 80, 110, -1.5)
    doc = clipping([("LEY 27.802 · ART. 58", F("IBMPlexMono-Bold.ttf", 26), (90, 90, 90), False),
                    ("“…no modifica, sustituye, ni altera el régimen indemnizatorio”", F("OldStandard-Regular.ttf", 44), (30, 30, 30), True)], 860)
    shadow_paste(b, doc, 110, 640, 2)
    st = stamp("NO SE SOSTIENE", VER["NO SE SOSTIENE"], 96, angle=-8); b.alpha_composite(st, (150, 990))
    b.alpha_composite(LOGO, (900, 1170))
    return b

# ---------------- B: EXPEDIENTE OFICIAL ----------------
def B_bg(n):
    b = paper((241, 238, 229), 5, seed=21 + n); d = ImageDraw.Draw(b)
    d.rectangle([0, 0, W, 120], fill=(28, 28, 30))
    d.text((60, 60), "SEGÚN QUIÉN CUENTE  ·  CHEQUEO N.º 001", font=F("IBMPlexMono-Bold.ttf", 30), fill=(240, 236, 226), anchor="lm")
    d.text((W - 60, 60), f"FOJA {n}/10", font=F("IBMPlexMono-Regular.ttf", 28), fill=(186, 24, 26), anchor="rm")
    for y in range(180, H - 80, 64): d.line([(60, y), (W - 60, y)], fill=(222, 216, 204), width=1)
    d.line([(110, 140), (110, H - 40)], fill=(210, 150, 150), width=2)
    return b, d
def B1():
    b, d = B_bg(1)
    d.text((150, 300), "ASUNTO:", font=F("IBMPlexMono-Bold.ttf", 34), fill=(186, 24, 26))
    y = 360
    for ln in wrap(d, "¿Se terminan las indemnizaciones?", F("OldStandard-Bold.ttf", 104), 860):
        d.text((150, y), ln, font=F("OldStandard-Bold.ttf", 104), fill=(20, 20, 20)); y += 120
    d.text((150, y + 30), "Lo que dice la ley, sin versiones.", font=F("IBMPlexMono-Regular.ttf", 38), fill=(60, 60, 60))
    d.text((150, 1000), "DOCUMENTO: Ley 27.802 (B.O. 6/3/2026)", font=F("IBMPlexMono-Regular.ttf", 30), fill=(80, 80, 80))
    d.text((150, 1045), "FUENTES CONSULTADAS: 9", font=F("IBMPlexMono-Regular.ttf", 30), fill=(80, 80, 80))
    b.alpha_composite(stamp("EN REVISIÓN", (40, 40, 40), 64, angle=7), (640, 1110))
    return b
def scan(text_lines, hl_idx, w=860):
    f = F("OldStandard-Regular.ttf", 38)
    h = 60 + 54 * len(text_lines); s = paper((250, 250, 246), 3, seed=5).crop((0, 0, w, h)).convert("L").convert("RGBA")
    d = ImageDraw.Draw(s)
    for i, ln in enumerate(text_lines):
        d.text((30, 30 + i * 54), ln, font=f, fill=(35, 35, 35))
        if i in hl_idx:
            tl = d.textlength(ln, font=f); d.line([(30, 30 + i * 54 + 48), (30 + tl, 30 + i * 54 + 48)], fill=(200, 20, 20), width=5)
    d.rectangle([0, 0, w - 1, h - 1], outline=(180, 180, 180), width=2)
    return s
def B2():
    b, d = B_bg(3)
    d.text((150, 190), "LO QUE SÍ CAMBIÓ", font=F("Anton-Regular.ttf", 72), fill=(186, 24, 26))
    s = scan(["ARTÍCULO 51.- … Para el cálculo de la base", "no tendrán incidencia los conceptos de", "pago no mensuales, tales como el sueldo", "anual complementario, vacaciones …"], [1, 2])
    shadow_paste(b, s, 120, 320, -0.8, blur=6, off=(4, 6))
    y = 700
    for t in ["→ Aguinaldo, vacaciones y premios no mensuales: ya no cuentan en la base.", "→ Cobrarla cierra cualquier otro reclamo por el despido."]:
        for ln in wrap(d, t, F("IBMPlexMono-Medium.ttf", 36), 820):
            d.text((150, y), ln, font=F("IBMPlexMono-Medium.ttf", 36), fill=(25, 25, 25)); y += 52
        y += 24
    d.text((150, 1230), "Ley 27.802, art. 51 — Boletín Oficial", font=F("IBMPlexMono-Regular.ttf", 26), fill=(110, 110, 110))
    return b
def B3():
    b, d = B_bg(7)
    d.text((150, 190), "AFIRMACIÓN", font=F("IBMPlexMono-Bold.ttf", 32), fill=(110, 110, 110))
    y = 240
    for ln in wrap(d, "“El fondo viene a reemplazar la indemnización tradicional”", F("OldStandard-Bold.ttf", 62), 840):
        d.text((150, y), ln, font=F("OldStandard-Bold.ttf", 62), fill=(20, 20, 20)); y += 74
    d.text((150, y + 10), "— sitios de recursos humanos", font=F("OldStandard-Italic.ttf", 34), fill=(90, 90, 90))
    s = scan(["ARTÍCULO 58.- … El presente régimen", "no modifica, sustituye, ni altera el", "régimen indemnizatorio …"], [1, 2])
    shadow_paste(b, s, 120, 640, 0.6, blur=6, off=(4, 6))
    b.alpha_composite(stamp("NO SE SOSTIENE", VER["NO SE SOSTIENE"], 100, angle=-7), (150, 950))
    b.alpha_composite(LOGO, (900, 1170))
    return b
outs = [("A", [A1(), A2(), A3()]), ("B", [B1(), B2(), B3()])]
for k, ims in outs:
    for i, im in enumerate(ims, 1): im.convert("RGB").save(f"boceto_{k}{i}.jpg", quality=92)
    sheet = Image.new("RGB", (3 * 540 + 40, 675 + 20), (255, 255, 255))
    for i, im in enumerate(ims): sheet.paste(im.convert("RGB").resize((540, 675)), (10 + i * 550, 10))
    sheet.save(f"bocetos_{k}.jpg", quality=90)
# verdict scale sample
sc = Image.new("RGBA", (1080, 300), (241, 238, 229, 255))
x = 20
for k, c in VER.items():
    st = stamp(k, c, 54, angle=-5, seed=len(k)); sc.alpha_composite(st, (x, 80)); x += st.width + 15
sc.convert("RGB").save("escala.jpg")
