"""Timelapse de Buenos Aires: planos históricos alineados por Plaza de Mayo, con el río abajo."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
Image.MAX_IMAGE_PIXELS = None
W, H, FPS = 1080, 1920, 30
BASE = "/home/claude/sqc-contenido/casos/ideas/timelapse-ba"
F = "/home/claude/reel/fonts"
def font(n, s): return ImageFont.truetype(os.path.join(F, n), s)
ROJO, CREMA = (200, 30, 30), (244, 236, 220)
C = (540, 1180)  # dónde queda Plaza de Mayo en pantalla

# archivo, plaza (px), metros por px, rotación (grados, PIL: + antihorario), etiqueta, sepia?
MAPAS = {
 "1580": (BASE + "/garay/Parcelamiento_de_Buenos_Aires_Garay_1580_.jpg", (640, 691), 1.48, 0, "PLANO DE GARAY", True),
 "1713": (BASE + "/candidatas/Plano_de_la_ciudad_de_Buenos_Aires_en_esa_poca_Buenos_Ayres_en_1713.jpg", (662, 448), 2.77, 0, "PLANO DE 1713", True),
 "1782": (BASE + "/hd/Ciudad_de_la_Trinidad_en_el_Puerto_de_Santa_Mar_a_de_los_Buenos_Aires.jpg", (935, 640), 5.2, 0, "PLANO DE 1782", True),
 "1867": (BASE + "/hd/Plano_topografico_de_la_Ciudad_de_Buenos_Aires_y_de_todo_su_Municipio_incluyendo.jpg", (2105, 1945), 3.25, 0, "PLANO DE 1867", True),
 "1888": (BASE + "/hd/Plano_de_la_ciudad_de_Buenos-Aires_y_de_los_partidos_federalizados_de_San_Jose_d.jpg", (3030, 1390), 6.1, 90, "PLANO DE 1888", True),
 "1895": (BASE + "/hd/Plano_topografico_ciudad_buenos_aires_1895.jpg", (2147, 3005), 5.2, 0, "PLANO DE 1895", True),
 "HOY": (BASE + "/hd/Satellite_image_of_Buenos_Aires_Argentina_-_December_19_2014.jpg", (2222, 1915), 23.0, 127.7, "SATÉLITE, 2014", False),
}
cache = {}; masks = {}
def mapa(k):
    if k not in cache:
        f, pz, mpp, rot, lab, sep = MAPAS[k]
        im = Image.open(f).convert("RGB")
        if sep:
            g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.1)
            im = ImageOps.colorize(g, (45, 32, 20), (238, 226, 200))
        cache[k] = im
    return cache[k]

def render_mapa(k, ancho_m):
    """Devuelve el mapa k encuadrado: Plaza de Mayo en C, ancho de pantalla = ancho_m metros, río abajo."""
    f, (px, py), mpp, rot, lab, sep = MAPAS[k]
    im = mapa(k)
    s = (ancho_m / W) / mpp          # px de mapa por px de pantalla
    a = math.radians(rot)            # pantalla -> mapa: rotar -rot y escalar
    ca, sa = math.cos(a), math.sin(a)
    # punto de pantalla (x,y) -> mapa: p = P + s*R(a)*(x-C)
    A = s * ca; B = s * -sa; D = s * sa; E = s * ca
    # PIL usa y hacia abajo: la rotación antihoraria visible es (x', y') = (x cos + y sin, -x sin + y cos)
    A, B, D, E = s * ca, s * sa, -s * sa, s * ca
    c0 = px - A * C[0] - B * C[1]; f0 = py - D * C[0] - E * C[1]
    out = im.transform((W, H), Image.AFFINE, (A, B, c0, D, E, f0), resample=Image.BILINEAR, fillcolor=(0, 0, 0))
    if k not in masks: masks[k] = Image.new("L", im.size, 255)
    m = masks[k].transform((W, H), Image.AFFINE, (A, B, c0, D, E, f0), resample=Image.BILINEAR, fillcolor=0)
    if m.getextrema()[0] < 255:  # fondo: el mismo mapa más grande, desenfocado y oscuro
        k2 = 0.35; A2, B2, D2, E2 = A * k2, B * k2, D * k2, E * k2
        c2 = px - A2 * C[0] - B2 * C[1]; f2 = py - D2 * C[0] - E2 * C[1]
        bg = im.resize((im.width // 4, im.height // 4)).transform((W // 4, H // 4), Image.AFFINE, (A2, B2, c2 / 4, D2, E2, f2 / 4), fillcolor=(30, 24, 18))
        bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(6))).enhance(0.45).resize((W, H))
        out = Image.composite(out, bg, m.filter(ImageFilter.GaussianBlur(3)))
    return out

def ease(t): return t * t * (3 - 2 * t)

def main():
    import wave
    SR = 22050
    FR = json.load(open("frases.json"))
    mostrar = json.load(open("caso.json")).get("mostrar", [])
    voz, frases, lineas, t = [], [], {}, 0.4
    for i in range(len(FR)):
        with wave.open(f"audio/l{i+1}.wav") as w:
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        voz.append((t, a)); lineas[i + 1] = [t, t + len(a) / SR]
        for f0, f1, txt in FR[i]:
            m = txt
            for x, y in mostrar: m = m.replace(x, y)
            frases.append({"inicio": t + f0, "fin": t + f1, "texto": m, "linea": i + 1})
        t += len(a) / SR + (0.9 if i == 0 else 0.45)
    globals()["VOZ_SEGS"] = voz
    T = [lineas[i][0] for i in sorted(lineas)] + [lineas[max(lineas)][1] + 1.2]
    dur = T[-1] + 2.5
    # Segmentos: (t0, t1, mapa, ancho0, ancho1)
    L = lambda i: T[i - 1]
    mid7 = (L(7) + L(8)) / 2
    seg = [
        (0, L(3), "1580", 1300, 1800),
        (L(3), L(4), "1713", 2000, 2800),
        (L(4), L(5), "1782", 3200, 4600),
        (L(5), L(6), "1867", 4800, 6500),
        (L(6), L(7), "1888", 9000, 17000),
        (L(7), mid7, "1895", 9000, 5500),
        (mid7, L(8), "HOY", 5500, 7000),
        (L(8), dur, "HOY", 7000, 70000),
    ]
    def estado(t):
        for i, (a, b, k, w0, w1) in enumerate(seg):
            if a <= t < b or i == len(seg) - 1:
                u = min(1, max(0, (t - a) / max(0.01, b - a)))
                w = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * ease(u))
                return i, k, w, u
    sello_f = font("Anton-Regular.ttf", 120); lab_f = font("SpecialElite-Regular.ttf", 40)
    sub_f = font("Anton-Regular.ttf", 64); gancho_f = font("Anton-Regular.ttf", 112)
    os.makedirs("frames", exist_ok=True)
    n = int(dur * FPS)
    TRANS = 0.8
    for fi in range(n):
        t = fi / FPS
        i, k, w, u = estado(t)
        img = render_mapa(k, w)
        a0 = seg[i][0]
        if i > 0 and t - a0 < TRANS and seg[i - 1][2] != k:   # fundido con el mapa anterior al mismo ancho
            prev = render_mapa(seg[i - 1][2], w)
            img = Image.blend(prev, img, ease((t - a0) / TRANS))
        img = img.convert("RGBA")
        # viñeta
        d = ImageDraw.Draw(img)
        # Plaza de Mayo
        r = 14
        d.ellipse([C[0] - r, C[1] - r, C[0] + r, C[1] + r], outline=ROJO, width=6)
        d.text((C[0] + 26, C[1] - 22), "Plaza de Mayo", font=lab_f, fill=CREMA, stroke_width=3, stroke_fill=(0, 0, 0))
        # Año en sello
        anio = {"HOY": "HOY"}.get(k, k)
        tw = sello_f.getlength(anio); sw = int(tw + 80)
        s = Image.new("RGBA", (sw, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.rectangle([5, 5, sw - 5, 165], outline=ROJO, width=9); sd.text((40, 4), anio, font=sello_f, fill=ROJO)
        s = s.rotate(-3, expand=True, resample=Image.BICUBIC)
        fondo = Image.new("RGBA", s.size, (240, 232, 214, 200)); fondo.putalpha(s.getchannel("A").point(lambda v: 0))
        img.alpha_composite(s, ((W - s.width) // 2, 230))
        d.text((W // 2, 430), MAPAS[k][4], font=lab_f, fill=CREMA, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        # Gancho al principio
        if t < T[1]:
            al = 255 if t < T[1] - 0.4 else int(255 * (T[1] - t) / 0.4)
            g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
            gd.rectangle([0, 520, W, 1000], fill=(10, 8, 6, int(al * 0.8)))
            for j, (txt, col) in enumerate([("¿EL RÍO LLEGABA", CREMA), ("HASTA LA", CREMA), ("CASA ROSADA?", ROJO)]):
                gd.text((W // 2, 600 + j * 130), txt, font=gancho_f, fill=col + (al,), anchor="mm")
            img.alpha_composite(g)
        # Subtítulo
        for fr in frases:
            if fr["inicio"] <= t < fr["fin"] + 0.15:
                txt = fr.get("mostrar") or fr["texto"]
                palabras = txt.split(); lin, cur = [], ""
                for p in palabras:
                    if len(cur + " " + p) > 20 and cur: lin.append(cur); cur = p
                    else: cur = (cur + " " + p).strip()
                lin.append(cur)
                for j, l in enumerate(lin[-2:]):
                    d.text((W // 2, 1480 + j * 80), l.upper(), font=sub_f, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
                break
        if t > dur - 2.2:   # cierre con logo
            al = min(1, (t - (dur - 2.2)) / 0.6)
            ov = Image.new("RGBA", (W, H), (12, 10, 8, int(220 * al)))
            img.alpha_composite(ov)
            lg = Image.open("/home/claude/sqc-contenido/marca/sqc_logo_estencil.png").convert("RGBA").resize((520, 520))
            lg.putalpha(lg.getchannel("A").point(lambda v: int(v * al)))
            img.alpha_composite(lg, ((W - 520) // 2, 700))
        img.convert("RGB").save(f"frames/{fi:05d}.jpg", quality=88)
        if fi % 150 == 0: print(fi, "/", n, k, int(w), flush=True)
    # audio: voz + música con colchón bajo
    SR = 22050; N = int(dur * SR); v = np.zeros(N, np.float32)
    for st, a in VOZ_SEGS: s0 = int(st * SR); v[s0:s0 + len(a)] += a[:max(0, N - s0)]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", "/home/claude/sqc-contenido/musica/opera-of-masks-and-oaths_djovan.mp3", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
    m = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; m = np.resize(m, N)
    m = m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * 0.07
    e = np.convolve(np.abs(v), np.ones(4410) / 4410, mode="same"); duck = 1 - 0.7 * np.clip(e / (np.percentile(e[e > 0], 60) + 1e-9), 0, 1)
    fade = np.minimum(1, np.minimum(np.arange(N) / SR / 1.0, (N - np.arange(N)) / SR / 1.5))
    mix = np.clip(v + m * duck * fade, -1, 1)
    import wave
    with wave.open("mix.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    os.makedirs("salida", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", "frames/%05d.jpg", "-i", "mix.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "salida/timelapse.mp4"], check=True)
    return dur

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        for k in MAPAS:
            render_mapa(k, {"1580": 1500, "1713": 2400, "1782": 4000, "1867": 6000, "1888": 14000, "1895": 7000, "HOY": 7000}[k]).resize((360, 640)).save(f"/tmp/tl_{k}.jpg")
    else:
        main()
