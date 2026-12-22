import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.25
anim_base.REEMPLAZOS = [('Caso veintitrés', 'Caso 23'), ('mil ochocientos veintiocho', '1828'), ('mil ochocientos siete', '1807'), ('Jorge Cuarto', 'Jorge IV')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/023-navidades'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; SUELO = 1300

def arbol(c, x, y, h=700, t=0.0, velas=True):
    E.rrect(c, x-24, y-80, 48, 80, 6, (110, 70, 40), lw=3)
    for k in range(4):
        w = 340-k*70; yb = y-80-k*h*0.2; yt = yb-h*0.32
        E.forma(c, [(x-w/2, yb), (x+w/2, yb), (x, yt)], (40+k*6, 110+k*10, 60), lw=4)
    if velas:
        rnd = random.Random(2)
        for k in range(18):
            fy = rnd.uniform(0.1, 0.85); yy = y-80-fy*h; ww = (340-fy*280)/2*rnd.uniform(-0.8, 0.8)
            E.rrect(c, x+ww-5, yy-24, 10, 24, 2, (250, 246, 230), lw=1)
            fl = 1+0.2*math.sin(t*9+k)
            rg = cairo.RadialGradient(x+ww, yy-34, 0, x+ww, yy-34, 40*fl); rg.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.8); rg.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
            c.rectangle(x+ww-50, yy-90, 100, 110); c.set_source(rg); c.fill()
            E.elipse(c, x+ww, yy-32, 6, 10*fl, (255, 220, 90), borde=False)
        for k in range(10):
            fy = rnd.uniform(0.1, 0.8); yy = y-80-fy*h; ww = (340-fy*280)/2*rnd.uniform(-0.7, 0.7)
            E.elipse(c, x+ww, yy, 16, 16, rnd.choice([(200, 40, 40), (230, 190, 60), (60, 90, 180)]), lw=2)
    E.forma(c, [(x, y-80-h*0.6-h*0.32-60), (x+18, y-80-h*0.92-24), (x+58, y-80-h*0.92-20), (x+26, y-80-h*0.92), (x+36, y-80-h*0.92+40), (x, y-80-h*0.92+16), (x-36, y-80-h*0.92+40), (x-26, y-80-h*0.92), (x-58, y-80-h*0.92-20), (x-18, y-80-h*0.92-24)], (250, 210, 70), lw=3)
def corona(c, x, y, k=1.0):
    E.forma(c, [(x-100*k, y), (x+100*k, y), (x+120*k, y-110*k), (x+60*k, y-50*k), (x, y-130*k), (x-60*k, y-50*k), (x-120*k, y-110*k)], (240, 196, 60), lw=4)
    for dx in (-60, 0, 60): E.elipse(c, x+dx*k, y-20*k, 12*k, 12*k, (200, 40, 40), lw=2)
def fondo_calle_noche():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (12, 16, 44), (50, 44, 90), sol=(880, 320, 40))
    rnd = random.Random(3)
    for _ in range(70): E.elipse(c, rnd.uniform(0, BW), rnd.uniform(0, 800), 2, 2, (255, 255, 236), borde=False)
    E.fachada_colonial(c, -40, SUELO, 700, 700, (214, 196, 170), pisos=2)
    E.fachada_colonial(c, 660, SUELO, 560, 560, (190, 170, 150), pisos=2)
    rg = cairo.RadialGradient(300, 900, 0, 300, 900, 420); rg.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.6); rg.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
    c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
    E.rrect(c, 180, 760, 240, 300, 8, (120, 80, 50), lw=5); E.rrect(c, 196, 776, 208, 268, 4, (255, 214, 120), lw=2)   # ventana iluminada
    arbol(c, 300, 1040, 240, 0, velas=False)
    E.calle(c, BW, SUELO, 700, vereda=(150, 140, 130), asfalto=(70, 62, 60))
    for xx in range(0, BW, 60):                                                     # empedrado
        for yy in range(SUELO+80, H, 40): E.rrect(c, xx+(20 if (yy//40) % 2 else 0), yy, 54, 34, 8, (90, 80, 76), lw=1)
    return E.a_pil(s).convert('RGB')
def fondo_sala():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.30, 0.18, 0.14); g.add_color_stop_rgb(1, 0.46, 0.28, 0.20)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    E.rrect(c, 760, 300, 300, 420, 10, (110, 76, 48), lw=5); E.rrect(c, 776, 316, 268, 388, 6, (30, 40, 80), lw=2)
    rnd = random.Random(1)
    for _ in range(20): E.elipse(c, rnd.uniform(790, 1030), rnd.uniform(330, 690), 2, 2, (255, 255, 230), borde=False)
    c.rectangle(0, 1300, BW, H-1300); c.set_source_rgb(0.36, 0.22, 0.14); c.fill()
    for yy in range(1300, H, 60): E.linea(c, [(0, yy), (BW, yy)], (70, 44, 28), 3)
    return E.a_pil(s).convert('RGB')
def fondo_plaza():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (110, 170, 230), (240, 232, 214)); E.nubes(c, BW, 300, 4, (255, 255, 255), 0.7, seed=4)
    E.fachada_colonial(c, -40, 1040, 1260, 360, (236, 226, 206), pisos=1, balcon=False)    # Cabildo estilizado
    c.rectangle(0, 1040, BW, H-1040); c.set_source_rgb(0.56, 0.66, 0.40); c.fill()
    E.rrect(c, 0, 1200, BW, 80, 0, (200, 186, 160), lw=0)
    return E.a_pil(s).convert('RGB')
def fondo_pesebre():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1300, (10, 14, 40), (40, 40, 80))
    rnd = random.Random(5)
    for _ in range(90): E.elipse(c, rnd.uniform(0, BW), rnd.uniform(0, 1100), 2, 2, (255, 255, 236), borde=False)
    E.forma(c, [(590, 250), (610, 310), (670, 320), (620, 350), (640, 420), (590, 380), (540, 420), (560, 350), (510, 320), (570, 310)], (255, 226, 120), lw=2)
    c.rectangle(0, 1300, BW, H-1300); c.set_source_rgb(0.40, 0.30, 0.22); c.fill()
    E.forma(c, [(260, 1300), (260, 900), (590, 700), (920, 900), (920, 1300)], (130, 90, 56), lw=5)   # establo
    E.forma(c, [(320, 1300), (320, 940), (860, 940), (860, 1300)], (60, 40, 30), lw=3)
    E.rrect(c, 500, 1180, 180, 90, 10, (180, 140, 80), lw=4)
    rg = cairo.RadialGradient(590, 1170, 0, 590, 1170, 220); rg.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.8); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
    E.elipse(c, 590, 1170, 50, 30, (250, 240, 220), lw=3)
    return E.a_pil(s).convert('RGB')
BG = {'calle': fondo_calle_noche(), 'sala': fondo_sala(), 'plaza': fondo_plaza(), 'pes': fondo_pesebre()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def capa(fn):
    s, c = E.lienzo(W, H); fn(c); return E.a_pil(s)
HINES = T.personaje(saco=(150, 40, 40), pelo=(170, 90, 50), corbata=(240, 236, 226), sonrisa=True, piel=(244, 214, 190))
VEC = [T.personaje(saco=(60, 60, 90), pantalon=(50, 50, 60), vestido=True, rodete=True, pelo=(40, 30, 24), sonrisa=True),
       T.personaje(saco=(80, 66, 50), sombrero='fedora', pantalon=(60, 56, 50), bigote=True),
       T.personaje(saco=(100, 60, 80), pantalon=(80, 60, 70), vestido=True, peinado='largo', pelo=(80, 50, 30))]
IRL = T.personaje(saco=(40, 100, 60), sombrero='gorra', gorra_col=(40, 70, 40), pantalon=(60, 56, 50), barba=True, pelo=(150, 80, 40), piel=(244, 214, 190))

def frame(t):
    if t < S[1]-0.15:                       # gancho
        img = base('calle', t, S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 023', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        k = back((t-1.0)/0.5)
        if k > 0: img.alpha_composite(capa(lambda c: corona(c, 800, 820, 1.2*min(k, 1.1))))
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('EL PRIMER ARBOLITO', ORO, 106), ('LO ARMÓ EL HIJO', CREMA, 96), ('DE UN REY?', CREMA, 110)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [240, 340, 470, 580][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        img = img.convert('RGB')
    elif t < S[2]-0.15:                     # Pastor Obligado: el resplandor
        tt = t-S[1]; img = base('calle', tt, S[2]-S[1]); d = ImageDraw.Draw(img)
        titulo(d, 140, 'NOCHEBUENA · 1828', 110, CREMA, back(tt/0.4))
        escribe(d, 290, 'según Pastor Obligado', tipo(50), ORO, S[1]+0.3, t, borde=5)
        for i, P in enumerate(VEC):
            x = lerp(1300, 560+i*200, ease((tt-1.0-i*0.4)/1.4))
            T.dibuja(img, P, x, 1500, 0.56, {'bd': 150 if (i == 1 and tt > 3) else 15, 'cabeza': -8}, flip=True)
        if t > pt(1, 'un irlandés') if any(x.lower().startswith('un irlandés') for _, _, x in FR[1]) else tt > (S[2]-S[1])*0.7:
            centro(d, 440, 'Michael Hines, irlandés', tipo(46), CREMA, borde=5)
    elif t < S[3]-0.15:                     # el árbol y el rumor
        tt = t-S[2]; img = base('sala', tt, S[3]-S[2]).convert('RGBA')
        img.alpha_composite(capa(lambda c: arbol(c, 380, 1360, 760, t)))
        T.dibuja(img, HINES, 820, 1480, 0.62, {'bd': 30, 'bi': -60+10*math.sin(t*3), 'cabeza': -6}, flip=True)
        d = ImageDraw.Draw(img)
        titulo(d, 140, 'UN ÁRBOL LLENO DE VELAS', 92, CREMA, back(tt/0.4))
        tr = pt(2, 'y según')
        if t > tr:
            img.alpha_composite(capa(lambda c: corona(c, 820, 860, min(1.1, back((t-tr)/0.5)))))
            d = ImageDraw.Draw(img); centro(d, 270, '¿HIJO DE JORGE IV?', anton(88), ORO, borde=8)
            sello(img, 'VERSIÓN QUE CIRCULA', (t-tr-0.8)/0.6, 540, 520, -6, 70)
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # 1807 en una plaza
        tt = t-S[3]; img = base('plaza', tt, S[4]-S[3], -1).convert('RGBA')
        img.alpha_composite(capa(lambda c: arbol(c, 600, 1320, 680, t)))
        T.dibuja(img, IRL, 260, 1460, 0.6, {'bd': 80+20*math.sin(t*4), 'cabeza': 6})
        d = ImageDraw.Draw(img)
        titulo(d, 140, 'OTROS DICEN: 1807', 110, CREMA, back(tt/0.4))
        escribe(d, 290, 'otro irlandés, en una plaza', tipo(48), ORO, S[3]+0.6, t, borde=5)
        img = img.convert('RGB')
    elif t < S[5]-0.15:                     # antes: misa del gallo y pesebre
        tt = t-S[4]; img = base('pes', tt, S[5]-S[4]); d = ImageDraw.Draw(img)
        titulo(d, 140, 'ANTES DEL ARBOLITO', 100, CREMA, back(tt/0.4))
        escribe(d, 480, 'misa del gallo y pesebre', tipo(52), ORO, S[4]+0.6, t, borde=5)
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2:
            s, c = E.lienzo(W, H); arbol(c, 540, 1500, 700, t); a = E.a_pil(s); img.paste(a, (0, 0), a)
            sello(img, 'UN RUMOR REAL', (tt-0.1)/0.8, 540, 520, -6, 110)
        else: cierre(img, d, t-fin-0.2, '¿YA ARMASTE EL TUYO?', 'Fuentes en la descripción')
    if t < S[5]-0.15: img = E.vineta(img, 0.3)
    d = ImageDraw.Draw(img); subtitulos(d, t, S, FR)
    return img
if __name__ == '__main__':
    if len(sys.argv) > 1:
        ims = [frame(float(s)).resize((360, 640)) for s in sys.argv[1:]]
        c = Image.new('RGB', (365*min(5, len(ims)), 645*((len(ims)+4)//5)), 'white')
        for i, im in enumerate(ims): c.paste(im, ((i % 5)*365, (i//5)*645))
        c.save('hoja.jpg'); print([round(s, 2) for s in S], round(TOTAL, 1))
        for i, f in enumerate(FR): print(i, [(round(a, 1), x) for a, b, x in f])
        sys.exit()
    golpes = [S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'navidad_animado.mp4', golpes, extra=[(CTA, T_CTA)])
