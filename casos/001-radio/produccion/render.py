"""Renders the SQC case Reel: camera over the board, stamps, typewriter captions, audio mix."""
import json, math, wave, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 30
OW, OH = 1080, 1920
F = "fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)

board = Image.open("board.jpg").convert("RGB")
lay = json.load(open("layout.json"))
I = {k: v for k, v in lay["items"].items()}
BW, BH = lay["size"]

# ---------- audio ----------
SR = 22050
lines = [l.strip() for l in open("script.txt", encoding="utf-8") if l.strip()]
def read_wav(p):
    with wave.open(p) as w:
        assert w.getframerate() == SR
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
segs, t = [], 0.45
for i, txt in enumerate(lines):
    a = read_wav(f"audio/l{i+1}.wav")
    segs.append((t, len(a) / SR, a, txt))
    t += len(a) / SR + (0.55 if i in (0, 2, 4, 5) else 0.3)
END_CARD = segs[-1][0] - 0.1
TOTAL = segs[-1][0] + segs[-1][1] + 1.2
N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
for st, du, a, _ in segs:
    s = int(st * SR); voice[s:s + len(a)] += a

def env(n, attack, decay):
    x = np.arange(n) / SR
    return np.minimum(1, x / attack) * np.exp(-x / decay)
rng = np.random.default_rng(3)
def thud():
    n = int(0.35 * SR); x = np.arange(n) / SR
    s = 0.9 * np.sin(2 * np.pi * 70 * x) * env(n, 0.002, 0.07) + 0.5 * rng.standard_normal(n) * env(n, 0.001, 0.02)
    return s
def tick():
    n = int(0.08 * SR); return 0.35 * rng.standard_normal(n) * env(n, 0.0005, 0.008)
def whoosh():
    n = int(0.6 * SR); noise = rng.standard_normal(n)
    noise = np.convolve(noise, np.ones(30) / 30, mode="same")
    shape = np.sin(np.pi * np.arange(n) / n) ** 2
    return 0.25 * noise * shape
sfx = np.zeros(N, np.float32)
def add(at, s):
    i = int(at * SR); sfx[i:i + len(s)] += s[:max(0, N - i)]

# music bed: low suspense drone with slow pulse
x = np.arange(N) / SR
drone = (0.05 * np.sin(2 * np.pi * 55 * x) + 0.035 * np.sin(2 * np.pi * 82.4 * x + 0.3) + 0.025 * np.sin(2 * np.pi * 110.3 * x)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.25 * x))
pulse_t = np.arange(0, TOTAL, 1.0)
for pt in pulse_t:
    add(pt, 0.12 * np.sin(2 * np.pi * 48 * np.arange(int(0.25 * SR)) / SR) * env(int(0.25 * SR), 0.01, 0.08))
fade = np.minimum(1, x / 1.0) * np.minimum(1, (TOTAL - x) / 1.5)
music = drone * fade

# ---------- camera ----------
def C(k, dx=0, dy=0): return (I[k][0] + dx, I[k][1] + dy)
s1, s2, s3, s4, s5, s6, s7 = [s[0] for s in segs]
d2, d4 = segs[1][1], segs[3][1]
keys = [
    (0.0, C("folder", 0, 450), 2950),
    (s1 + 2.6, C("folder", 0, 380), 2500),
    (s2 + 0.3, C("painting", 0, 0), 2150),
    (s2 + d2 * 0.55, C("note1", 0, 30), 1900),
    (s3 + 0.2, C("painting", 0, 40), 1750),
    (s3 + 2.2, C("sticky", -250, 0), 2300),
    (s4 + 0.3, C("mules", 0, -150), 2550),
    (s4 + d4 * 0.6, C("chron", -150, 120), 1900),
    (s5 + 0.4, C("kdka", -150, 0), 1700),
    (s5 + 4.0, C("kdka", -300, -300), 2600),
    (s6 + 0.2, (BW / 2, BH / 2 + 80), 4350),
    (TOTAL, (BW / 2, BH / 2 + 80), 4100),
]
def ease(u): return u * u * (3 - 2 * u)
def cam(tm):
    for (t0, p0, h0), (t1, p1, h1) in zip(keys, keys[1:]):
        if t0 <= tm <= t1:
            u = ease((tm - t0) / max(1e-6, t1 - t0))
            return (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u, h0 + (h1 - h0) * u)
    return keys[-1][1] + (keys[-1][2],)
for k in keys[2:11]: add(max(0, k[0] - 0.35), whoosh())

# ---------- stamps ----------
def make_stamp(text, color, size=110):
    f = font("Anton-Regular.ttf", size)
    tw = int(f.getlength(text)); w, h = tw + 80, size + 70
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([6, 6, w - 6, h - 6], outline=color, width=10)
    d.text((40, 22), text, fill=color, font=f)
    a = np.array(im); m = np.random.default_rng(len(text)).random(a.shape[:2]) < 0.22
    a[m, 3] = (a[m, 3] * 0.35).astype(np.uint8)
    return Image.fromarray(a)
RED = (196, 28, 28, 235)
stamps = [  # (start, end, image, anchor, board(True)/screen(False), angle)
    (0.25, s2 - 0.1, make_stamp("CASO N.º 001", RED, 120), (700, 330), False, -6),
    (s2 + 3.6, TOTAL, make_stamp("27/8/1920", RED, 150), C("painting", 430, 560), True, -8),
    (s4 + d4 * 0.6 + 0.8, TOTAL, make_stamp("HUBO OTROS ANTES", RED, 110), C("chron", 0, 330), True, 4),
    (s5 + 2.4, TOTAL, make_stamp("ANTES QUE KDKA", RED, 110), C("kdka", 0, 250), True, -4),
    (s6 + 0.2, END_CARD, make_stamp("VERSIÓN DISCUTIDA", (20, 20, 20, 235), 120), (540, 980), False, -4),
]
for st in stamps: add(st[0], thud())

# ---------- captions ----------
CAPF = font("SpecialElite-Regular.ttf", 62)
def chunks(txt):
    words = txt.split(); out, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) > 22 or w.endswith((".", "?", ":", ",")) and len(cur) >= 2:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out
cap_events = []  # (t_word, chunk_idx_global, words_shown)
CH = []
for st, du, _, txt in segs:
    ch = chunks(txt); total_chars = sum(len(w) + 1 for c in ch for w in c); acc = 0
    for c in ch:
        start = st + du * acc / total_chars
        times = []
        for w in c:
            times.append(st + du * acc / total_chars); acc += len(w) + 1
        CH.append((start, st + du * acc / total_chars + 0.25, c, times))
def caption_at(tm):
    for i, (a, b, words, times) in enumerate(CH):
        nxt = CH[i + 1][0] if i + 1 < len(CH) else b
        if a <= tm < max(b, min(nxt, b + 0.4)):
            return [w for w, wt in zip(words, times) if wt <= tm]
    return None

# ---------- frame fx ----------
yy, xx = np.mgrid[0:OH, 0:OW]
vig = 1 - 0.55 * (((xx - OW / 2) / (OW * 0.75)) ** 2 + ((yy - OH / 2) / (OH * 0.7)) ** 2)
vig = np.clip(vig, 0.35, 1)[..., None].astype(np.float32)
grains = [np.random.default_rng(i).normal(0, 4.5, (OH // 2, OW // 2)).astype(np.float32) for i in range(6)]

def end_card(alpha):
    im = Image.new("RGB", (OW, OH), (239, 233, 220)); d = ImageDraw.Draw(im)
    d.rectangle([400, 640, 680, 800], fill=(196, 28, 28))
    d.text((540, 720), "SQC", fill=(255, 255, 255), font=font("Anton-Regular.ttf", 110), anchor="mm")
    d.text((540, 900), "Según Quién Cuente", fill=(25, 25, 25), font=font("SpecialElite-Regular.ttf", 64), anchor="mm")
    d.text((540, 1040), "Fuentes en la descripción.", fill=(25, 25, 25), font=font("SpecialElite-Regular.ttf", 50), anchor="mm")
    d.text((540, 1160), "¿Vos lo sabías?", fill=(196, 28, 28), font=font("PermanentMarker-Regular.ttf", 76), anchor="mm")
    return im, alpha

def frame(fi):
    tm = fi / FPS
    cx, cy, vh = cam(tm)
    vw = vh * OW / OH
    x0, y0 = cx - vw / 2, cy - vh / 2
    x0 = min(max(0, x0), BW - vw); y0 = min(max(0, y0), BH - vh)
    im = board.resize((OW, OH), Image.BILINEAR, box=(x0, y0, x0 + vw, y0 + vh)).convert("RGBA")
    sc = OW / vw
    for (a, b, st_img, anc, onboard, ang) in stamps:
        if not (a <= tm < b): continue
        p = min(1, (tm - a) / 0.18)
        k = (2.2 - 1.2 * ease(p))
        size_scale = (sc if onboard else 0.75) * k
        s = st_img.resize((max(1, int(st_img.width * size_scale)), max(1, int(st_img.height * size_scale))), Image.BILINEAR).rotate(ang, expand=True)
        if onboard: px, py = (anc[0] - x0) * sc, (anc[1] - y0) * sc
        else: px, py = anc
        if p < 1:
            al = s.split()[3].point(lambda v: int(v * p)); s.putalpha(al)
        im.alpha_composite(s, (int(px - s.width / 2), int(py - s.height / 2)))
    words = caption_at(tm)
    if words and tm < END_CARD:
        full = None
        for (a, b, ws, _) in CH:
            if ws[:len(words)] == words and a <= tm: full = ws
        txt = " ".join(words)
        d = ImageDraw.Draw(im)
        fulltxt = " ".join(full or words)
        tw = CAPF.getlength(fulltxt)
        bx0, by = (OW - tw) / 2 - 30, 1420
        d.rectangle([bx0, by, bx0 + tw + 60, by + 100], fill=(245, 240, 228, 240))
        d.text((bx0 + 30, by + 18), txt, fill=(20, 20, 20), font=CAPF)
    arr = np.asarray(im.convert("RGB"), np.float32)
    g = grains[(fi // 2) % 6]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    arr = arr * vig + g[..., None]
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    if tm >= END_CARD:
        ec, _ = end_card(1)
        a = min(1, (tm - END_CARD) / 0.4)
        out = Image.blend(out, ec, a)
    return out

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for tsec in [0.5, s2+1, s2+4.5, s3+1.8, s4+2, s4+5.5, s5+3, s6+1.5, TOTAL - 0.5]:
            frame(int(tsec * FPS)).resize((360, 640)).save(f"still_{tsec:05.1f}.jpg")
        print("TOTAL", TOTAL, [round(s[0], 2) for s in segs]); sys.exit()
    mix = voice * 1.0 + 0.6 * sfx + music * 0.8
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.9
    with wave.open("mix.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    nf = int(TOTAL * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                          "-i", "mix.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart", "sqc_001_radio.mp4"], stdin=subprocess.PIPE)
    for fi in range(nf):
        p.stdin.write(frame(fi).tobytes())
    p.stdin.close(); p.wait()
    print("done", nf, "frames", TOTAL, "s")
