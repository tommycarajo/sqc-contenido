import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.2
anim_base.REEMPLAZOS = [('Caso veinticinco', 'Caso 25'), ('mil novecientos dos', '1902'), ('mil novecientos cuarenta y siete', '1947')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter
CASO = '/home/claude/sqc-contenido/casos/025-ushuaia'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180

def montanas(c, w, base, col, picos, nieve=True):
    for (x, h, a) in picos:
        pts = [(x-a, base), (x, base-h), (x+a, base)]
        E.forma(c, pts, col, lw=3)
        if nieve: E.forma(c, [(x-a*0.28, base-h*0.72), (x, base-h), (x+a*0.28, base-h*0.72), (x+a*0.1, base-h*0.66), (x-a*0.05, base-h*0.75)], (245, 248, 252), lw=2)
def presidio(c, x, y, w=760, h=330):
    col = (150, 140, 128)
    E.rrect(c, x, y-h, w, h, 6, col, lw=4)
    E.forma(c, [(x-20, y-h), (x+w/2, y-h-120), (x+w+20, y-h)], (110, 70, 60), lw=4)
    for r in range(2):
        for k in range(9):
            wx = x+40+k*80; wy = y-h+50+r*130
            E.rrect(c, wx, wy, 40, 70, 4, (40, 40, 48), lw=2)
            for b in range(3): E.linea(c, [(wx+10+b*10, wy), (wx+10+b*10, wy+70)], (150, 150, 160), 3)
    E.rrect(c, x+w/2-60, y-130, 120, 130, 6, (60, 50, 44), lw=4)
    c.select_font_face('Anton'); c.set_font_size(42); t = 'PRESIDIO NACIONAL'; xb, yb, tw, th, _, _ = c.text_extents(t)
    c.move_to(x+w/2-tw/2-xb, y-h-30); c.set_source_rgb(0.95, 0.92, 0.85); c.show_text(t)
def fondo_sur(nieve_suelo=True):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (70, 100, 150), (210, 220, 235)); E.nubes(c, BW, 360, 5, (255, 255, 255), 0.7, seed=4)
    montanas(c, BW, 1080, (90, 100, 120), [(150, 560, 320), (520, 700, 380), (900, 600, 340), (1150, 480, 260)])
    montanas(c, BW, 1120, (60, 80, 70), [(300, 300, 300), (800, 260, 320)], nieve=False)
    g = cairo.LinearGradient(0, 1100, 0, H); g.add_color_stop_rgb(0, 0.93, 0.95, 0.98); g.add_color_stop_rgb(1, 0.82, 0.86, 0.92)
    c.rectangle(0, 1100, BW, H); c.set_source(g); c.fill()
    rnd = random.Random(5)
    for k in range(14):                                         # lengas
        x = rnd.uniform(0, BW); y = 1140+rnd.uniform(0, 60); hh = rnd.uniform(120, 200)
        E.forma(c, [(x-hh*0.28, y), (x, y-hh), (x+hh*0.28, y)], (40, 80, 60), lw=2)
    return s, c
def fondo_presidio():
    s, c = fondo_sur(); presidio(c, 210, 1200); return E.a_pil(s).convert('RGB')
def fondo_bosque():
    s, c = fondo_sur()
    E.linea(c, [(0, 1330), (BW, 1330)], (90, 70, 50), 10); E.linea(c, [(0, 1380), (BW, 1380)], (90, 70, 50), 10)
    for x in range(0, BW, 50): E.rrect(c, x, 1320, 14, 70, 2, (110, 80, 50), lw=1)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'pre': fondo_presidio(), 'bos': fondo_bosque(), 'sur': E.a_pil(fondo_sur()[0]).convert('RGB'), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def capa(fn):
    s, c = E.lienzo(W, H); fn(c); return E.a_pil(s)
def tren(c, x, y):
    E.rrect(c, x, y-150, 200, 110, 10, (40, 40, 44), lw=4)
    E.rrect(c, x+140, y-220, 50, 80, 6, (40, 40, 44), lw=4)
    for k in (40, 150): E.elipse(c, x+k, y-30, 32, 32, (30, 30, 30), lw=3)
    for v in range(2):
        vx = x-240-v*240; E.rrect(c, vx, y-110, 210, 70, 6, (120, 80, 50), lw=4)
        for k in range(6): E.elipse(c, vx+25+k*32, y-120, 16, 16, (150, 100, 60), lw=2)
        for k in (40, 170): E.elipse(c, vx+k, y-30, 24, 24, (30, 30, 30), lw=3)
PRESO = [T.personaje(saco=(215, 215, 205), campera=True, pantalon=(205, 205, 195), pelo=p, piel=s, gorra_col=(200, 200, 190), sombrero='gorra')
         for p, s in (((40, 30, 24), (230, 190, 160)), ((70, 50, 30), (200, 150, 110)), ((30, 24, 20), (220, 175, 140)))]
FICHAS1 = [B.index_card(['Para encerrar a los', 'más peligrosos'], w=860, title='VERSIÓN 1'), B.index_card(['Para poblar el sur', '(colonia penal)'], w=860, title='VERSIÓN 2')]
FICHAS2 = [B.index_card(['Razones', 'humanitarias'], w=860, title='SEGÚN UNOS'), B.index_card(['Reforma de cárceles', 'rurales de trabajo'], w=860, title='SEGÚN OTROS')]
def fichas(img, F, tps, t):
    for i, f in enumerate(F):
        if t > tps[i]: pega(img, f, 540, 640+i*460+(1-min(1, back((t-tps[i])/0.5)))*-60, 0.95, (-3, 2)[i]); B.pin(img, 905, 490+i*460)

def frame(t):
    if t < S[1]-0.15:                       # gancho
        img = base('pre', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 025', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('UNA CÁRCEL', ORO, 130), ('FUNDÓ UNA CIUDAD?', CREMA, 110)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [240, 350, 500][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:                     # construcción
        tt = t-S[1]; dur = S[2]-S[1]; img = base('pre', tt, dur)
        tr = pt(1, 'además')
        if t > tr:
            img = img.convert('RGBA'); x = lerp(-300, 1300, cl((t-tr)/4.5)); img.alpha_composite(capa(lambda c: tren(c, x, 1215))); img = img.convert('RGB')
        for i, P in enumerate(PRESO):
            x = 200+i*260+(tt*60 % 60); T.dibuja(img, P, x, 1520, 0.5, {'bd': -28, 'bi': 28, 'cabeza': 4*math.sin(t*3+i)})
        d = ImageDraw.Draw(img)
        titulo(d, 140, 'USHUAIA · 1902', 120, CREMA, back(tt/0.4))
        if t > pt(1, 'levantado'): escribe(d, 320, 'lo construyeron los propios presos', tipo(46), ORO, pt(1, 'levantado'), t, borde=5)
        if t > tr: centro(d, 420, 'EL TREN DE LOS PRESOS', anton(70), CREMA, borde=7)
    elif t < S[3]-0.15:                     # para qué
        tt = t-S[2]; img = base('cor', tt, S[3]-S[2]); d = ImageDraw.Draw(img)
        titulo(d, 140, '¿PARA QUÉ SE HIZO?', 100, CREMA, back(tt/0.4))
        fichas(img, FICHAS1, [S[2]+0.2, pt(2, 'delincuentes')], t)
    elif t < S[4]-0.15:                     # fugas
        tt = t-S[3]; dur = S[4]-S[3]; img = base('sur', tt, dur)
        tc = pt(3, 'algunas')
        x = lerp(150, 900, cl((t-tc)/(dur-2))) if t > tc else 150
        T.dibuja(img, PRESO[0], x, 1500, 0.55, {'bd': 60*math.sin(t*10), 'bi': -60*math.sin(t*10), 'cabeza': 8}, flip=False)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((820, 1080, 1040, 1160), 10, fill=(120, 80, 50), outline=TINTA, width=4); centro(d, 1090, 'CHILE →', anton(52), CREMA, x=930)
        titulo(d, 140, '¿ALGUIEN SE ESCAPÓ?', 100, CREMA, back(tt/0.4))
        to = pt(3, 'otras')
        if t > tc: escribe(d, 320, 'Versión 1: solo Radowitzky llegó a Chile', tipo(40), ORO, tc, t, borde=5)
        if t > to: escribe(d, 390, 'Versión 2: varias fugas, vencidas por el frío', tipo(40), CREMA, to, t, borde=5)
        if t > pt(3, 'casi'):
            img = img.convert('RGBA'); sn = Image.new('RGBA', (W, H)); ds = ImageDraw.Draw(sn); rnd = random.Random(1)
            for k in range(160):
                sx = (rnd.uniform(0, W)+t*30) % W; sy = (rnd.uniform(0, H)+t*rnd.uniform(80, 200)) % H; r = rnd.uniform(3, 7)
                ds.ellipse((sx-r, sy-r, sx+r, sy+r), fill=(255, 255, 255, 220))
            img.alpha_composite(sn); img = img.convert('RGB')
    elif t < S[5]-0.15:                     # cierre 1947
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4], -1); d = ImageDraw.Draw(img)
        titulo(d, 140, '1947: CIERRA', 120, CREMA, back(tt/0.4))
        fichas(img, FICHAS2, [pt(4, 'según unos'), pt(4, 'por razones')+1.7], t)
    else:
        tt = t-S[5]; fin = pt(5, '¿la')
        if t < fin+0.2:
            img = base('pre', tt, 3); sello(img, 'NACIÓ TRAS LAS REJAS', (tt-0.1)/0.8, 540, 460, -6, 96)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿LA VISITARÍAS?', 'Fuentes en la descripción')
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
    render(frame, TOTAL, CASO, S, 'ushuaia_animado.mp4', [S[4]-0.1+0.27], extra=[(CTA, T_CTA)])
