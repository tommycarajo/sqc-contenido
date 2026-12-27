import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.4
anim_base.REEMPLAZOS = [('Caso veintiséis', 'Caso 26'), ('setenta y ocho por ciento', '78%'), ('sesenta y cinco por ciento', '65%'), ('sesenta y dos', '62')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw
CASO = '/home/claude/sqc-contenido/casos/026-barcos'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre, off=0):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a+off
    return S[i]+off
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180
AZUL = (70, 130, 200); ROJO = (200, 60, 60); VERDE = (80, 160, 100)

def barco(c, x, y, k=1.0):
    E.forma(c, [(x-380*k, y-120*k), (x+420*k, y-120*k), (x+340*k, y), (x-320*k, y)], (40, 40, 52), lw=4)
    E.rrect(c, x-300*k, y-122*k, 640*k, 26*k, 2, (180, 40, 40), lw=2)
    E.rrect(c, x-240*k, y-230*k, 480*k, 110*k, 6, (235, 230, 220), lw=4)
    for i in range(10): E.elipse(c, x-210*k+i*46*k, y-175*k, 10*k, 10*k, (60, 80, 110), lw=1)
    for j, cx in enumerate((-90, 70)):
        E.rrect(c, x+cx*k, y-380*k, 70*k, 150*k, 6, (190, 70, 50), lw=4); E.rrect(c, x+cx*k, y-380*k, 70*k, 30*k, 4, (30, 30, 30), lw=2)
def fondo_puerto():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1100, (110, 160, 210), (245, 225, 190)); E.nubes(c, BW, 380, 5, (255, 255, 255), 0.7, seed=9)
    E.skyline(c, BW, 1060, (150, 140, 150), (80, 220), seed=6)
    g = cairo.LinearGradient(0, 1050, 0, 1350); g.add_color_stop_rgb(0, 0.30, 0.45, 0.60); g.add_color_stop_rgb(1, 0.20, 0.32, 0.45)
    c.rectangle(0, 1050, BW, 300); c.set_source(g); c.fill()
    for k in range(8): E.linea(c, [(0, 1080+k*34), ('c', 400, 1070+k*34, 800, 1090+k*34, BW, 1080+k*34)], (120, 160, 190), 3)
    barco(c, 640, 1200, 1.0)
    E.rrect(c, -10, 1300, BW+20, H-1290, 0, (150, 120, 90), lw=4)
    for x in range(0, BW, 90): E.linea(c, [(x, 1300), (x, H)], (120, 95, 70), 3)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'pue': fondo_puerto(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
GENTE = [T.personaje(saco=sc, pantalon=(50, 46, 44), pelo=p, piel=pi, **kw) for sc, p, pi, kw in (
    ((90, 70, 60), (40, 30, 24), (230, 190, 160), dict(sombrero='fedora', bigote=True)),
    ((150, 60, 60), (70, 50, 30), (225, 185, 150), dict(vestido=True, rodete=True)),
    ((60, 80, 110), (30, 24, 20), (210, 165, 130), dict(sombrero='gorra')),
    ((120, 110, 80), (60, 40, 28), (190, 145, 110), dict(vestido=True, peinado='largo')))]
MUJ = [T.personaje(saco=c, vestido=True, peinado=pz, pelo=pe, piel=pi, canas=cn) for c, pz, pe, pi, cn in (
    ((120, 90, 140), 'largo', (40, 30, 24), (180, 130, 95), True), ((80, 130, 120), 'largo', (40, 30, 24), (200, 150, 115), False), ((220, 120, 80), 'largo', (60, 40, 28), (215, 170, 135), False))]
HOM = [T.personaje(saco=c, pelo=pe, piel=pi, canas=cn, bigote=b) for c, pe, pi, cn, b in (
    ((70, 70, 80), (60, 50, 40), (230, 195, 165), True, True), ((60, 90, 140), (50, 36, 26), (225, 185, 150), False, False), ((40, 110, 90), (40, 30, 24), (215, 170, 135), False, False))]
def barras(d, t, t0, datos):
    x0, y0, wmax = 120, 520, 840
    for i, (lab, v, col, ti) in enumerate(datos):
        if t < ti: continue
        k = ease((t-ti)/0.8); y = y0+i*300
        d.text((x0, y-70), lab, font=mono(40), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        d.rounded_rectangle((x0, y, x0+wmax, y+110), 14, fill=(250, 244, 230), outline=TINTA, width=5)
        d.rounded_rectangle((x0, y, x0+int(wmax*v/100*k), y+110), 14, fill=col, outline=TINTA, width=5)
        centro(d, y+12, f'{int(round(v*k))}% europeo', anton(70), (255, 255, 255), x=x0+wmax/2, borde=6)
def cadena(img, P, xs, y, esc, t, t0, flecha_col):
    for i, x in enumerate(xs):
        if t > t0+i*0.4: T.dibuja(img, P[i], x, y, esc, {'bd': 10, 'bi': -10})
    d = ImageDraw.Draw(img)
    for i in range(len(xs)-1):
        if t > t0+i*0.4+0.3: d.line((xs[i]+70, y-250, xs[i+1]-70, y-250), fill=flecha_col, width=10); d.polygon([(xs[i+1]-70, y-270), (xs[i+1]-40, y-250), (xs[i+1]-70, y-230)], fill=flecha_col)
FICHAS = [B.index_card(['Las diferencias entre', 'provincias son chicas'], w=860, title='SEGÚN CORACH'), B.index_card(['En el norte, mucho más', 'aporte indígena'], w=860, title='SEGÚN OTROS')]

def frame(t):
    if t < S[1]-0.15:
        img = base('pue', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 026', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 80), ('LA MAYORÍA TIENE', CREMA, 92), ('UNA ABUELA', ORO, 130), ('INDÍGENA?', ORO, 130)]):
            kk = back((t-pt(0, '¿y si')-i*0.55)/0.45)
            if kk > 0: titulo(d, [240, 340, 460, 600][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:
        tt = t-S[1]; img = base('pue', tt, S[2]-S[1])
        for i, P in enumerate(GENTE):
            x = 160+i*250+min(tt, 3)*25; T.dibuja(img, P, x, 1560, 0.42, {'bd': 20*math.sin(t*4+i), 'bi': -20*math.sin(t*4+i)})
        d = ImageDraw.Draw(img); titulo(d, 150, '"DESCENDEMOS', 110, CREMA, back(tt/0.4)); titulo(d, 280, 'DE LOS BARCOS"', 110, CREMA, back((tt-0.3)/0.4))
        tp = pt(1, 'la genética')
        if t > tp: escribe(d, 470, 'La genética: sí, pero no solo', tipo(50), ORO, tp, t, borde=5)
    elif t < S[3]-0.15:
        tt = t-S[2]; img = base('cor', tt, S[3]-S[2]); d = ImageDraw.Draw(img)
        titulo(d, 150, 'ADN DE LOS ARGENTINOS', 92, CREMA, back(tt/0.4))
        barras(d, t, S[2], [('Corach, UBA (2010)', 78.5, AZUL, pt(2, 'el adn')), ('Avena (2012), todo el país', 65, VERDE, pt(2, 'sesenta')), ('Parolin (2019), Patagonia', 62, ROJO, pt(2, 'o sesenta'))])
    elif t < S[4]-0.15:
        tt = t-S[3]; img = base('cor', tt, S[4]-S[3], -1); d = ImageDraw.Draw(img)
        titulo(d, 150, 'LÍNEA MATERNA', 100, ORO, back(tt/0.4))
        cadena(img, MUJ, [230, 540, 850], 900, 0.38, t, S[3]+0.3, ORO)
        d = ImageDraw.Draw(img)
        if t > pt(3, 'más de'): centro(d, 940, '53,7% indígena', anton(84), CREMA, borde=8)
        tq = pt(3, 'y la línea')
        if t > tq:
            titulo(d, 1080, 'LÍNEA PATERNA', 80, CREMA, back((t-tq)/0.4))
            cadena(img, HOM, [230, 540, 850], 1440, 0.3, t, tq+0.2, (180, 200, 230))
            d = ImageDraw.Draw(img)
            if t > tq+1.4: centro(d, 1180, '94,1% europea', anton(70), CREMA, borde=7)
    elif t < S[5]-0.15:
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4]); d = ImageDraw.Draw(img)
        titulo(d, 150, '¿CAMBIA SEGÚN LA REGIÓN?', 88, CREMA, back(tt/0.4))
        for i, ti in enumerate([pt(4, 'según corach'), pt(4, 'según otros')]):
            if t > ti: pega(img, FICHAS[i], 540, 640+i*460+(1-min(1, back((t-ti)/0.5)))*-60, 0.95, (-3, 2)[i]); B.pin(img, 905, 490+i*460)
    else:
        tt = t-S[5]; fin = pt(5, '¿te')
        if t < fin+0.2:
            img = base('pue', tt, 3)
            for i, P in enumerate([MUJ[0], GENTE[0], GENTE[1], MUJ[2]]): T.dibuja(img, P, 200+i*230, 1560, 0.42, {'bd': 10, 'bi': -10})
            sello(img, 'LOS BARCOS Y LOS QUE YA ESTABAN', (tt-0.1)/0.8, 540, 440, -5, 70)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿TE HARÍAS EL TEST?', 'Fuentes académicas en la descripción')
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
    render(frame, TOTAL, CASO, S, 'barcos_animado.mp4', [], extra=[(CTA, T_CTA)])
