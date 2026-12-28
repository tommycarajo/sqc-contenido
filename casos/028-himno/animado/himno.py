import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.3
anim_base.REEMPLAZOS = [('Caso veintiocho', 'Caso 28'), ('mil novecientos', '1900')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw
CASO = '/home/claude/sqc-contenido/casos/028-himno'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre, off=0):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a+off
    return S[i]+off
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180
CELESTE = (116, 172, 223)

def bandera(c, x, y, t=0):
    E.linea(c, [(x, y), (x, y-700)], (200, 200, 205), 10)
    for i, col in enumerate([CELESTE, (255, 255, 255), CELESTE]):
        pts = [(x, y-700+i*50)]
        for k in range(1, 11): pts.append((x+k*24, y-700+i*50+10*math.sin(t*4+k*0.6)))
        for k in range(10, -1, -1): pts.append((x+k*24, y-650+i*50+10*math.sin(t*4+k*0.6)))
        E.forma(c, pts, col, lw=2)
    E.elipse(c, x+120, y-625, 18, 18, (245, 200, 60), lw=2)
def fondo_escuela(t=0):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (100, 160, 220), (240, 230, 205)); E.nubes(c, BW, 360, 5, (255, 255, 255), 0.7, seed=21)
    E.fachada_colonial(c, 60, 1170, 1060, 560, (238, 232, 216), pisos=2, balcon=False, cartel=('ESCUELA N.º 1', (40, 60, 110)))
    E.calle(c, BW, 1160, vereda=(200, 190, 175), asfalto=(190, 180, 165))
    return s, c
def esc_bg(t):
    s, c = fondo_escuela(); bandera(c, 940, 1180, t); return E.a_pil(s).convert('RGB')
ESC0 = esc_bg(0)
def fondo_salon():
    s, c = E.lienzo(BW, H)
    c.rectangle(0, 0, BW, H); c.set_source_rgb(*E._rgb((120, 50, 60))); c.fill()
    for x in range(0, BW, 90):
        E.linea(c, [(x, 0), (x, 1200)], (140, 66, 74), 20)
    E.rrect(c, -10, 1180, BW+20, H-1170, 0, (110, 70, 45), lw=3)
    for x in range(0, BW, 120): E.linea(c, [(x, 1180), (x-200, H)], (95, 60, 38), 3)
    for x in (180, 900):
        E.rrect(c, x, 260, 200, 380, 6, (230, 200, 120), lw=6); E.rrect(c, x+20, 280, 160, 340, 4, (90, 110, 140), lw=2)
    E.rrect(c, 470, 220, 240, 60, 4, (230, 200, 120), lw=3)
    for k in range(7): E.elipse(c, 490+k*34, 300, 10, 22, (255, 240, 170), lw=1)
    # piano
    E.rrect(c, 640, 980, 440, 260, 8, (40, 26, 20), lw=4); E.rrect(c, 640, 1150, 440, 40, 2, (245, 240, 230), lw=2)
    for k in range(22): E.linea(c, [(650+k*20, 1150), (650+k*20, 1190)], (40, 40, 40), 2)
    for xx in (660, 1060): E.rrect(c, xx-8, 1240, 16, 150, 2, (40, 26, 20), lw=2)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'sal': fondo_salon(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, t=None):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1))
    src = esc_bg(t) if k == 'esc' else BG[k]
    return src.crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
CHICOS = [T.personaje(saco=(250, 250, 250), pantalon=(60, 70, 110), pelo=p, piel=s, **kw) for p, s, kw in (
    ((40, 30, 24), (230, 190, 160), dict()), ((70, 50, 30), (205, 160, 125), dict(vestido=True, peinado='largo')), ((30, 24, 20), (190, 140, 105), dict()),
    ((90, 60, 35), (225, 185, 150), dict(vestido=True, rodete=True)), ((40, 30, 24), (215, 170, 135), dict()))]
MARIQ = T.personaje(saco=(60, 90, 140), vestido=True, rodete=True, pelo=(40, 30, 24), piel=(235, 200, 170))
INVIT = [T.personaje(saco=(40, 40, 50), pantalon=(40, 40, 50), pelo=(60, 44, 30), patillas=False) if False else T.personaje(saco=(40, 40, 50), pantalon=(40, 40, 50), pelo=(60, 44, 30)),
         T.personaje(saco=(150, 60, 70), vestido=True, peinado='largo', pelo=(30, 24, 20), piel=(225, 185, 150))]
ESTROFAS = ['Oíd, mortales, el grito sagrado…', 'Se conmueven del Inca las tumbas…', 'Pero sierras y muros se sienten…', '¿No los veis sobre México y Quito…?', '¿No los veis sobre la triste Caracas…?',
            'A vosotros se atreve, argentinos…', 'El valiente argentino a las armas…', 'La victoria al guerrero argentino…', 'Desde un polo hasta el otro resuena…', 'Sean eternos los laureles…']
def pergamino(t, t0, corte=None):
    w = 760; n = len(ESTROFAS); h = 140+n*104
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w-1, h-1), 20, fill=(246, 236, 210), outline=TINTA, width=5)
    centro(d, 22, 'MARCHA PATRIÓTICA · 1813', anton(52), (150, 30, 30), x=w/2)
    for i, e in enumerate(ESTROFAS):
        y = 110+i*104; keep = i in (0, n-1)
        col = TINTA if (corte is None or keep) else (170, 160, 150)
        d.text((40, y), f'{i+1 if i < n-1 else "Coro"}.' if i < n-1 else 'Coro.', font=mono(30), fill=(150, 30, 30))
        d.text((150, y), e, font=tipo(30), fill=col)
        if corte is not None and not keep and corte > 0:
            d.line((150, y+18, 150+(w-200)*min(1, corte), y+18), fill=(200, 40, 40), width=6)
    return im
def frame(t):
    if t < S[1]-0.15:
        img = base('esc', t, S[1], t=t)
        for i, P in enumerate(CHICOS): T.dibuja(img, P, 130+i*205, 1590, 0.36, {'bd': -10, 'bi': 10, 'cabeza': 4*math.sin(t*3+i)})
        d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 028', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 80), ('DEL HIMNO', ORO, 130), ('CANTAMOS SOLO', CREMA, 100), ('UNA PARTE?', ORO, 120)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [230, 330, 480, 600][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:
        tt = t-S[1]; img = base('cor', tt, S[2]-S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 150, 'LA LETRA ORIGINAL', 100, CREMA, back(tt/0.4))
        pg = pergamino(t, S[1]); hh = int(pg.height*min(1, ease(tt/2.5)))
        if hh > 10: img.alpha_composite(pg.crop((0, 0, pg.width, hh)), (160, 330))
        d = ImageDraw.Draw(img); tz = pt(1, 'y hablaba')
        if t > tz: sello(img, '9 ESTROFAS', (t-tz)/0.6, 820, 1300, 10, 70)
        img = img.convert('RGB')
    elif t < S[3]-0.15:
        tt = t-S[2]; img = base('cor', tt, S[3]-S[2]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 150, 'DECRETO DE 1900', 110, ORO, back(tt/0.4))
        img.alpha_composite(pergamino(t, S[2], corte=cl((tt-1.0)/2.5)), (160, 330))
        img = img.convert('RGB')
        if tt > 3.2: sello(img, 'SOLO 1.ª, ÚLTIMA Y CORO', (tt-3.2)/0.6, 540, 1450, -5, 62)
    elif t < S[4]-0.15:
        tt = t-S[3]; img = base('cor', tt, S[4]-S[3], -1); d = ImageDraw.Draw(img)
        titulo(d, 150, '¿POR QUÉ?', 120, CREMA, back(tt/0.4))
        F = [B.index_card(['Por respeto a España', 'y a sus inmigrantes'], w=860, title='SEGÚN EL DECRETO'), B.index_card(['Una censura para', 'complacer a España'], w=860, title='SEGÚN OTROS AUTORES')]
        for i, ti in enumerate([pt(3, 'según el'), pt(3, 'según otros')]):
            if t > ti: pega(img, F[i], 540, 640+i*460+(1-min(1, back((t-ti)/0.5)))*-60, 0.95, (-3, 2)[i]); B.pin(img, 905, 490+i*460)
    elif t < S[5]-0.15:
        tt = t-S[4]; img = base('sal', tt, S[4+1]-S[4])
        T.dibuja(img, INVIT[0], 200, 1620, 0.44, {'bd': -10, 'bi': 10}); T.dibuja(img, INVIT[1], 400, 1640, 0.42, {'bd': -10, 'bi': 10})
        T.dibuja(img, MARIQ, 760, 1560, 0.44, {'bd': -40+12*math.sin(t*8), 'bi': 40-12*math.sin(t*8), 'cabeza': 5*math.sin(t*2)}, flip=True)
        d = ImageDraw.Draw(img)
        for k in range(3):
            ph = (t*0.8+k/3) % 1; x = 760+ph*-260; y = 820-ph*260
            if ph < 0.9:
                d.ellipse((x-22, y+50, x+18, y+80), fill=(255, 240, 170), outline=TINTA, width=4); d.line((x+16, y+64, x+16, y-10), fill=TINTA, width=6); d.line((x+16, y-10, x+44, y+10), fill=TINTA, width=6)
        titulo(d, 150, '¿Y EL ESTRENO?', 110, CREMA, back(tt/0.4))
        tp = pt(4, 'pero')
        if t > tp: sello(img, 'SIN DOCUMENTO', (t-tp)/0.6, 540, 420, -6, 90)
    else:
        tt = t-S[5]; fin = pt(5, '¿sabías')
        if t < fin+0.2:
            img = base('esc', tt, 3, t=t)
            for i, P in enumerate(CHICOS): T.dibuja(img, P, 130+i*205, 1590, 0.36, {'bd': -10, 'bi': 10})
            sello(img, 'EL HIMNO ES UN RESUMEN', (tt-0.1)/0.8, 540, 420, -5, 80)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿SABÍAS QUE HABÍA MÁS?', 'Fuentes en la descripción')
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
    render(frame, TOTAL, CASO, S, 'himno_animado.mp4', [], extra=[(CTA, T_CTA)])
