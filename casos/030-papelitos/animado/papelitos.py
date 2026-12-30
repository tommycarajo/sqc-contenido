import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.3
anim_base.REEMPLAZOS = [('Caso treinta', 'Caso 30'), ('dos mil doce', '2012')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw
CASO = '/home/claude/sqc-contenido/casos/030-papelitos'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre, off=0):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a+off
    return S[i]+off
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180

def edificio(c, x, y, w, h, col, seed):
    E.rrect(c, x, y-h, w, h, 3, col, lw=4)
    rnd = random.Random(seed); nf = int(h//110); nc = int(w//90)
    for f in range(nf):
        for k in range(nc):
            wx = x+20+k*(w-30)/nc; wy = y-h+30+f*110
            lit = rnd.random() < 0.5
            E.rrect(c, wx, wy, (w-30)/nc-22, 70, 2, (250, 235, 170) if lit else (80, 100, 130), lw=2)
    E.rrect(c, x-8, y-h-18, w+16, 22, 2, E.osc(col, 0.8), lw=3)
def fondo_micro(limpio=False):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (110, 160, 215), (240, 225, 200))
    edificio(c, -20, 1180, 380, 1050, (200, 190, 175), 1)
    edificio(c, 380, 1180, 420, 820, (170, 150, 135), 2)
    edificio(c, 820, 1180, 380, 1150, (215, 205, 190), 3)
    E.calle(c, BW, 1160)
    if not limpio:
        rnd = random.Random(9)
        for k in range(500):
            x = rnd.uniform(0, BW); y = rnd.uniform(1170, H)
            c.save(); c.translate(x, y); c.rotate(rnd.uniform(0, 3)); c.rectangle(-9, -5, 18, 10); c.set_source_rgb(0.97, 0.97, 0.95); c.fill(); c.restore()
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'mic': fondo_micro(), 'lim': fondo_micro(True), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
RND = random.Random(42)
PAP = [(RND.uniform(0, W), RND.uniform(0, H), RND.uniform(60, 170), RND.uniform(0, 6.28), RND.uniform(1.5, 4), RND.choice([(250, 250, 245), (245, 245, 230), (230, 235, 245), (250, 240, 200)]), RND.random() < 0.12) for _ in range(260)]
def lluvia(img, t, dens=1.0):
    lay = Image.new('RGBA', img.size); d = ImageDraw.Draw(lay)
    n = int(len(PAP)*dens)
    for x0, y0, v, ph, f, col, cinta in PAP[:n]:
        y = (y0+t*v) % (H+80)-40; x = x0+30*math.sin(t*f+ph)
        a = math.sin(t*f*1.3+ph)
        if cinta:
            pts = [(x+k*8, y+k*14+10*math.sin(t*5+k+ph)) for k in range(8)]; d.line(pts, fill=(250, 250, 240, 255), width=6)
        else:
            w = 22*abs(a)+4; d.polygon([(x-w, y-8), (x+w, y-4), (x+w, y+8), (x-w, y+4)], fill=col+(255,), outline=(160, 160, 150, 255))
    img.paste(lay, (0, 0), lay)
GENTE = [T.personaje(saco=c, pantalon=(50, 46, 44), pelo=p, piel=pi, **kw) for c, p, pi, kw in (
    ((60, 70, 90), (40, 30, 24), (230, 190, 160), dict()), ((160, 60, 70), (70, 50, 30), (225, 185, 150), dict(vestido=True, peinado='largo')),
    ((80, 80, 80), (30, 24, 20), (205, 160, 125), dict(lentes=True)), ((120, 130, 70), (60, 40, 28), (215, 170, 135), dict(vestido=True, rodete=True)))]
BARR = T.personaje(saco=(240, 140, 40), campera=True, pantalon=(40, 60, 90), pelo=(40, 30, 24), sombrero='gorra', gorra_col=(240, 140, 40))
FICHAS = [B.index_card(['Los contadores: balances', 'cerrados, planillas afuera'], w=860, title='VERSIÓN 1'),
          B.index_card(['Sacarse de encima', 'el año viejo'], w=860, title='VERSIÓN 2'),
          B.index_card(['Nadie sabe bien', 'cómo nació'], w=860, title='VERSIÓN 3')]
def frame(t):
    if t < S[2]-0.15:
        tt = t; img = base('mic', tt, S[2])
        for i, P in enumerate(GENTE): T.dibuja(img, P, 170+i*250, 1600, 0.4, {'bd': 150+20*math.sin(t*4+i), 'bi': -150-20*math.sin(t*4+i), 'cabeza': -12})
        lluvia(img, t, 0.5 if t < S[1] else 1.0)
        d = ImageDraw.Draw(img)
        if t < S[1]-0.15:
            d.text((80, 140), 'CASO N.º 030', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
            for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 80), ('EN EL CENTRO', CREMA, 100), ('NEVABA', ORO, 150), ('PAPEL?', ORO, 150)]):
                kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
                if kk > 0: titulo(d, [230, 330, 460, 620][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        else:
            tt = t-S[1]; titulo(d, 150, 'EL ÚLTIMO DÍA HÁBIL', 100, CREMA, back(tt/0.4)); titulo(d, 270, 'DE DICIEMBRE', 100, ORO, back((tt-0.3)/0.4))
    elif t < S[4]-0.15:
        tt = t-S[2]; img = base('cor', tt, S[4]-S[2]); d = ImageDraw.Draw(img)
        titulo(d, 150, '¿DE DÓNDE SALIÓ?', 110, CREMA, back(tt/0.4))
        tps = [pt(2, 'según una'), pt(3, 'según otra'), pt(3, 'y hay')]
        for i in range(3):
            if t > tps[i]: pega(img, FICHAS[i], 540, 560+i*380+(1-min(1, back((t-tps[i])/0.5)))*-60, 0.85, (-3, 2, -2)[i]); B.pin(img, 870, 430+i*380)
    elif t < S[5]-0.15:
        tt = t-S[4]; img = base('lim', tt, S[5]-S[4])
        x = 300+tt*40; T.dibuja(img, BARR, x, 1600, 0.45, {'bd': -40+25*math.sin(t*6), 'bi': 40-25*math.sin(t*6)})
        d = ImageDraw.Draw(img); hx, hy = x+40, 1600-430*0.45
        d.line((hx, hy, hx+120, 1600), fill=(120, 80, 40), width=10); d.polygon([(hx+80, 1590), (hx+170, 1590), (hx+150, 1620), (hx+100, 1620)], fill=(200, 170, 80), outline=TINTA)
        titulo(d, 150, '2012: FIN DE LA LLUVIA', 96, CREMA, back(tt/0.4))
        tg = pt(4, 'el garrahan')
        if t > tg: escribe(d, 290, 'El Garrahan pedía donarlos para reciclar', tipo(42), ORO, tg, t, borde=5)
    else:
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2:
            img = base('mic', tt, 3); lluvia(img, t, 0.6)
            sello(img, 'EL RECUERDO NO SE APAGA', (tt-0.1)/0.8, 540, 440, -5, 80)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿LLEGASTE A VERLA?', 'Fuentes en la descripción')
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
    render(frame, TOTAL, CASO, S, 'papelitos_animado.mp4', [], extra=[(CTA, T_CTA)])
