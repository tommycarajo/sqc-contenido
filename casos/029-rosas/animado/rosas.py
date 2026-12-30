import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.33
anim_base.REEMPLAZOS = [('Caso veintinueve', 'Caso 29'), ('mil ochocientos cuarenta y cuatro', '1844'), ('mil ochocientos cuarenta y cinco', '1845')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw
CASO = '/home/claude/sqc-contenido/casos/029-rosas'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre, off=0):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a+off
    return S[i]+off
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; ROJO = (190, 30, 40)

def velero(c, x, y, k=1.0, col=(70, 50, 40), bandera=None):
    E.forma(c, [(x-160*k, y-50*k), (x+170*k, y-50*k), (x+130*k, y), (x-130*k, y)], col, lw=3)
    E.linea(c, [(x, y-50*k), (x, y-330*k)], (60, 40, 30), 6)
    E.forma(c, [(x+6*k, y-320*k), (x+140*k, y-110*k), (x+6*k, y-90*k)], (240, 236, 220), lw=3)
    E.forma(c, [(x-6*k, y-300*k), (x-120*k, y-110*k), (x-6*k, y-100*k)], (230, 226, 210), lw=3)
    if bandera == 'uk':
        bx, by, bw, bh = x, y-370*k, 66*k, 36*k
        E.rrect(c, bx, by, bw, bh, 0, (0, 36, 125), lw=1)
        E.linea(c, [(bx, by), (bx+bw, by+bh)], (255, 255, 255), 6*k); E.linea(c, [(bx+bw, by), (bx, by+bh)], (255, 255, 255), 6*k)
        E.rrect(c, bx+bw/2-6*k, by, 12*k, bh, 0, (255, 255, 255), lw=0); E.rrect(c, bx, by+bh/2-6*k, bw, 12*k, 0, (255, 255, 255), lw=0)
        E.rrect(c, bx+bw/2-3.5*k, by, 7*k, bh, 0, (200, 16, 46), lw=0); E.rrect(c, bx, by+bh/2-3.5*k, bw, 7*k, 0, (200, 16, 46), lw=0)
    elif bandera:
        for i, cc in enumerate(bandera): E.rrect(c, x+i*22*k, y-370*k, 22*k, 36*k, 0, cc, lw=1)
def fondo_rio():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1000, (120, 150, 190), (235, 210, 175)); E.nubes(c, BW, 360, 6, (255, 255, 255), 0.6, seed=31)
    g = cairo.LinearGradient(0, 1000, 0, H); g.add_color_stop_rgb(0, 0.55, 0.48, 0.36); g.add_color_stop_rgb(1, 0.42, 0.36, 0.26)
    c.rectangle(0, 990, BW, H); c.set_source(g); c.fill()
    for k in range(12): E.linea(c, [(0, 1030+k*60), ('c', 400, 1020+k*60, 800, 1040+k*60, BW, 1030+k*60)], (150, 130, 100), 3)
    E.forma(c, [(0, 1000), (0, 880), (220, 900), (360, 960), (460, 1000)], (90, 120, 70), lw=2)   # barranca
    for k in range(3): E.rrect(c, 60+k*110, 900, 70, 40, 4, (70, 60, 50), lw=2)                # baterías
    for k in range(3):
        y = 1180+k*14; E.linea(c, [(0, y), ('c', 400, y+60, 800, y+60, BW, y)], (60, 55, 50), 6)  # cadenas
    for k in range(6): E.rrect(c, 120+k*170, 1210, 80, 30, 6, (90, 70, 50), lw=2)               # lanchones
    velero(c, 760, 1080, 0.9, bandera='uk')
    velero(c, 1020, 1030, 0.7, bandera=[(0, 36, 125), (255, 255, 255), (200, 16, 46)])
    return E.a_pil(s).convert('RGB')
def fondo_calle():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (100, 150, 205), (240, 225, 195)); E.nubes(c, BW, 360, 4, (255, 255, 255), 0.6, seed=32)
    cols = [(230, 215, 190), (200, 160, 130), (235, 225, 205), (210, 180, 150)]
    for i in range(4): E.fachada_colonial(c, 20+i*290, 1170, 280, 520+(i % 2)*90, cols[i], pisos=1+(i % 2), balcon=i % 2 == 1)
    for k in range(26): E.forma(c, [(k*46, 560), (k*46+40, 560), (k*46+20, 600)], ROJO, lw=1)   # cintas punzó
    E.calle(c, BW, 1160)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'rio': fondo_rio(), 'cal': fondo_calle(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def sable(img, x, y, ang, esc=1.0):
    w, h = int(900*esc), int(140*esc); s, c = E.lienzo(w, h)
    c.new_path(); c.move_to(170*esc, 60*esc); c.curve_to(400*esc, 40*esc, 700*esc, 40*esc, 880*esc, 100*esc); c.curve_to(700*esc, 70*esc, 400*esc, 75*esc, 170*esc, 85*esc); c.close_path()
    g = cairo.LinearGradient(0, 40*esc, 0, 100*esc); g.add_color_stop_rgb(0, 0.95, 0.96, 0.98); g.add_color_stop_rgb(1, 0.62, 0.66, 0.72)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(3*esc); c.stroke()
    E.rrect(c, 150*esc, 30*esc, 26*esc, 80*esc, 4, (200, 160, 60), lw=3)
    E.rrect(c, 20*esc, 56*esc, 134*esc, 32*esc, 10, (40, 30, 26), lw=3)
    im = E.a_pil(s).rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(im, (int(x-im.width/2), int(y-im.height/2)), im)
ROSAS = T.personaje(saco=(30, 40, 70), camisa=(240, 236, 225), pantalon=(30, 30, 40), pelo=(150, 120, 80), piel=(240, 205, 180), patillas=True) if False else T.personaje(saco=(30, 40, 70), pantalon=(30, 30, 40), pelo=(150, 120, 80), piel=(240, 205, 180), ojos='serio', corbata=(245, 242, 235), camisa=(245, 242, 235))
def fecha(txt1, txt2, col):
    return B.index_card([txt1, txt2], w=440, title='')
def frame(t):
    if t < S[1]-0.15:
        img = base('rio', t, S[1])
        sable(img, 540, 760+8*math.sin(t*2), -8+3*math.sin(t*1.5), 1.05)
        d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 029', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 80), ('SAN MARTÍN LE DEJÓ', CREMA, 92), ('SU SABLE A ROSAS', ORO, 110), ('ANTES DE OBLIGADO?', CREMA, 96)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [230, 330, 450, 570][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:
        tt = t-S[1]; img = base('cor', tt, S[2]-S[1]); d = ImageDraw.Draw(img)
        titulo(d, 150, 'MIRÁ LAS FECHAS', 110, CREMA, back(tt/0.4))
        c1 = B.index_card(['Testamento', 'de San Martín'], w=580, title='ENERO 1844'); c2 = B.index_card(['Vuelta de', 'Obligado'], w=580, title='NOV. 1845')
        if tt > 0.3: pega(img, c1, 330, 560, 0.95, -3); B.pin(img, 560, 440)
        t2 = pt(1, 'obligado')
        if t > t2: pega(img, c2, 750, 860, 0.95, 3); B.pin(img, 980, 740)
        if t > t2+0.5:
            d = ImageDraw.Draw(img); d.line((420, 680, 680, 820), fill=(200, 30, 30), width=8)
        tp = pt(1, 'san martín premió')
        if t > tp: sable(img, 540, 1250, -4, 0.95); sello(img, 'NO FUE POR OBLIGADO', (t-tp)/0.6, 540, 1420, -5, 66)
    elif t < S[3]-0.15:
        tt = t-S[2]; img = base('cal', tt, S[3]-S[2])
        T.dibuja(img, ROSAS, 540, 1580, 0.5, {'bd': -20, 'bi': 20, 'cabeza': 3*math.sin(t*2)})
        d = ImageDraw.Draw(img)
        titulo(d, 150, '¿QUIÉN FUE ROSAS?', 104, CREMA, back(tt/0.4))
        tl = pt(2, 'para sarmiento')
        if t > tl: escribe(d, 310, 'Según Sarmiento y Mitre:', tipo(48), ORO, tl, t, borde=5); sello(img, 'TIRANO', (t-tl-0.6)/0.6, 540, 500, -6, 120)
    elif t < S[4]-0.15:
        tt = t-S[3]; img = base('rio', tt, S[4]-S[3], -1)
        T.dibuja(img, ROSAS, 260, 1560, 0.42, {'bd': 80, 'bi': 10, 'cabeza': -5})
        d = ImageDraw.Draw(img)
        titulo(d, 150, 'LA OTRA MIRADA', 110, CREMA, back(tt/0.4))
        escribe(d, 310, 'Según los revisionistas:', tipo(48), ORO, S[3]+0.3, t, borde=5)
        sello(img, 'DEFENSOR DE LA SOBERANÍA', (tt-1.2)/0.6, 540, 500, 5, 76)
    elif t < S[5]-0.15:
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4]); d = ImageDraw.Draw(img)
        titulo(d, 150, 'DATO CURIOSO', 110, ORO, back(tt/0.4))
        F = [B.index_card(['Adolfo Saldías, liberal,', 'fue el primero (1881)'], w=860, title='EL PRIMERO EN REVALORIZARLO'), B.index_card(['Pidió no creer todas', 'las acusaciones'], w=860, title='SARMIENTO, DE VIEJO')]
        for i, ti in enumerate([S[4]+0.4, pt(4, 'y el propio')]):
            if t > ti: pega(img, F[i], 540, 640+i*460+(1-min(1, back((t-ti)/0.5)))*-60, 0.95, (-3, 2)[i]); B.pin(img, 905, 490+i*460)
    else:
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2:
            img = base('cor', tt, 3); d = ImageDraw.Draw(img)
            pega(img, B.index_card(['Tirano'], w=440, title='SEGÚN UNOS'), 290, 820, 1.0, -4); pega(img, B.index_card(['Defensor'], w=440, title='SEGÚN OTROS'), 790, 820, 1.0, 4)
            sello(img, 'SEGÚN QUIÉN CUENTE', (tt-0.1)/0.8, 540, 1200, -5, 90)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿VOS QUÉ PENSÁS?', 'Fuentes en la descripción')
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
    render(frame, TOTAL, CASO, S, 'rosas_animado.mp4', [], extra=[(CTA, T_CTA)])
