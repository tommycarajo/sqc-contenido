import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.28
anim_base.REEMPLAZOS = [('Caso veintisiete', 'Caso 27'), ('veintiocho', '28')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw
CASO = '/home/claude/sqc-contenido/casos/027-inocentes'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre, off=0):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a+off
    return S[i]+off
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180

def fondo_desierto():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (20, 30, 70), (120, 80, 110))
    rnd = random.Random(3)
    for k in range(90):
        x, y = rnd.uniform(0, BW), rnd.uniform(0, 900); E.elipse(c, x, y, 2.5, 2.5, (255, 250, 220), borde=False)
    st = [(820, 300)]; x0, y0 = st[0]
    E.forma(c, [(x0, y0-60), (x0+16, y0-16), (x0+60, y0), (x0+16, y0+16), (x0, y0+60), (x0-16, y0+16), (x0-60, y0), (x0-16, y0-16)], (255, 235, 150), lw=2)
    for k, (cx, h, a) in enumerate([(200, 220, 420), (700, 180, 500), (1100, 240, 380)]):
        E.forma(c, [(cx-a, 1150), ('c', cx-a/2, 1150-h, cx+a/2, 1150-h, cx+a, 1150)], (200, 160, 110), lw=2)
    E.rrect(c, 120, 820, 560, 330, 4, (215, 195, 160), lw=4)               # palacio
    for k in range(5): E.rrect(c, 150+k*105, 780, 60, 50, 2, (215, 195, 160), lw=3)
    for k in range(4): E.rrect(c, 180+k*120, 930, 50, 110, 20, (80, 60, 50), lw=3)
    g = cairo.LinearGradient(0, 1150, 0, H); g.add_color_stop_rgb(0, 0.80, 0.66, 0.45); g.add_color_stop_rgb(1, 0.66, 0.52, 0.34)
    c.rectangle(0, 1140, BW, H); c.set_source(g); c.fill()
    E.forma(c, [(560, H), (700, 1150), (760, 1150), (1180, H)], (190, 150, 100), lw=0)
    return E.a_pil(s).convert('RGB')
def fondo_plaza():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (90, 140, 200), (240, 220, 190)); E.nubes(c, BW, 360, 5, (255, 255, 255), 0.7, seed=2)
    cols = [(200, 150, 110), (220, 200, 160), (170, 120, 100), (230, 210, 170)]
    for i in range(4): E.fachada_colonial(c, 20+i*290, 1170, 280, 560+(i % 2)*80, cols[i], pisos=2, balcon=i % 2 == 0)
    E.forma(c, [(500, 420), (590, 280), (680, 420)], (120, 90, 80), lw=3)   # campanario
    E.rrect(c, 520, 420, 140, 200, 4, (200, 180, 150), lw=3)
    E.calle(c, BW, 1160)
    rnd = random.Random(8)
    for k in range(30):                                                    # banderines
        x = k*40; y = 640+18*math.sin(k*0.6); E.forma(c, [(x, y), (x+36, y), (x+18, y+40)], rnd.choice([(200, 60, 60), (250, 200, 60), (60, 120, 200), (80, 160, 90)]), lw=1)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'des': fondo_desierto(), 'pla': fondo_plaza(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def corona(d, x, y, w):
    p = [(x-w/2, y), (x-w/2, y-w*0.5), (x-w/4, y-w*0.25), (x, y-w*0.6), (x+w/4, y-w*0.25), (x+w/2, y-w*0.5), (x+w/2, y)]
    d.polygon(p, fill=(245, 200, 60), outline=TINTA); d.line(p+[p[0]], fill=TINTA, width=4)
def mitra(d, x, y, w, col=(240, 236, 225)):
    p = [(x-w/2, y), (x-w/2, y-w*0.7), (x, y-w*1.25), (x+w/2, y-w*0.7), (x+w/2, y)]
    d.polygon(p, fill=col, outline=TINTA); d.line(p+[p[0]], fill=TINTA, width=4); d.line((x, y, x, y-w*1.2), fill=(200, 60, 60), width=6)
HER = T.personaje(saco=(110, 40, 60), pantalon=(80, 30, 40), pelo=(40, 30, 24), barba=True, ojos='serio')
MAGOS = [T.personaje(saco=c, pantalon=c2, pelo=p, piel=pi, barba=b) for c, c2, p, pi, b in (
    ((60, 70, 140), (50, 56, 110), (200, 200, 200), (230, 195, 165), True), ((140, 60, 40), (110, 50, 30), (30, 24, 20), (160, 110, 75), False), ((50, 120, 90), (40, 100, 70), (40, 30, 24), (210, 165, 130), True))]
PUEBLO = [T.personaje(saco=c, pantalon=(60, 50, 44), pelo=p, piel=pi, **kw) for c, p, pi, kw in (
    ((150, 60, 60), (60, 40, 28), (230, 190, 160), dict(vestido=True, rodete=True)), ((90, 110, 60), (40, 30, 24), (215, 170, 135), dict(sombrero='gorra')),
    ((200, 160, 60), (70, 50, 30), (225, 185, 150), dict()), ((80, 90, 150), (30, 24, 20), (200, 150, 115), dict(vestido=True, peinado='largo')))]
NINO = T.personaje(saco=(240, 236, 225), pantalon=(240, 236, 225), pelo=(70, 50, 30), piel=(230, 190, 160), sonrisa=True)
FICHAS = [B.index_card(['El engaño de los', 'Reyes Magos'], w=820, title='VERSIÓN 1'), B.index_card(['La Fiesta de los', 'Locos medieval'], w=820, title='VERSIÓN 2'), B.index_card(['La leyenda del nieto', 'de Herodes'], w=820, title='VERSIÓN 3')]

def frame(t):
    if t < S[1]-0.15:
        img = base('pla', t, S[1])
        for i, P in enumerate(PUEBLO): T.dibuja(img, P, 180+i*240, 1560, 0.42, {'bd': 30*math.sin(t*5+i), 'bi': -30*math.sin(t*5+i), 'cabeza': 6*math.sin(t*3+i)})
        d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 027', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 80), ('NADIE SABE', ORO, 130), ('POR QUÉ HACEMOS', CREMA, 92), ('BROMAS EL 28?', ORO, 110)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [240, 340, 490, 600][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:
        tt = t-S[1]; img = base('des', tt, S[2]-S[1])
        e = 0.5; T.dibuja(img, HER, 760, 1560, e, {'bd': -20, 'bi': 20, 'cabeza': -4})
        d = ImageDraw.Draw(img); corona(d, 760, 1560-835*e, 120)
        titulo(d, 150, 'EVANGELIO DE MATEO', 96, CREMA, back(tt/0.4))
        td = pt(1, 'algunos')
        if t > td: sello(img, 'HISTORICIDAD EN DUDA', (t-td)/0.6, 540, 420, -5, 74)
    elif t < S[3]-0.15:
        tt = t-S[2]; dur = S[3]-S[2]; img = base('des', tt, dur, -1)
        T.dibuja(img, HER, 300, 1560, 0.42, {'bd': 0, 'bi': 0, 'cabeza': 10*math.sin(t*2)}); d = ImageDraw.Draw(img); corona(d, 300, 1560-835*0.42, 100)
        tm = pt(2, 'una dice')
        for i, P in enumerate(MAGOS):
            x = 620+i*130+cl((t-tm)/4)*260; T.dibuja(img, P, x, 1500-i*20, 0.34-i*0.02, {'bd': 15*math.sin(t*6+i), 'bi': -15*math.sin(t*6+i)}, flip=True)
        d = ImageDraw.Draw(img)
        titulo(d, 150, '¿Y LAS BROMAS?', 110, CREMA, back(tt/0.4))
        if t > tm: escribe(d, 300, 'Versión 1: el engaño de los Magos', tipo(46), ORO, tm, t, borde=5)
        if t > pt(2, 'por otro'): centro(d, 380, '¡OTRO CAMINO!', anton(76), CREMA, borde=7)
    elif t < S[4]-0.15:
        tt = t-S[3]; img = base('pla', tt, S[4]-S[3])
        for i, P in enumerate(PUEBLO): T.dibuja(img, P, 140+i*270+(0 if i < 2 else 80), 1560, 0.42, {'bd': 120+40*math.sin(t*7+i), 'bi': -120-40*math.sin(t*7+i)})
        tb = pt(3, 'donde se')
        if t > tb:
            e = 0.32; x = 540; y = 1560-10*abs(math.sin(t*6)); T.dibuja(img, NINO, x, y, e, {'bd': 150, 'bi': -150}); d = ImageDraw.Draw(img); mitra(d, x, y-830*e, 90)
        d = ImageDraw.Draw(img)
        titulo(d, 150, 'FIESTA DE LOS LOCOS', 100, CREMA, back(tt/0.4))
        escribe(d, 300, 'Versión 2: Edad Media (desde las saturnales)', tipo(40), ORO, S[3]+0.3, t, borde=5)
        if t > tb: centro(d, 380, 'UN OBISPO DE MENTIRA', anton(70), CREMA, borde=7)
    elif t < S[5]-0.15:
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4]); d = ImageDraw.Draw(img)
        titulo(d, 150, 'TRES VERSIONES', 110, CREMA, back(tt/0.4))
        for i in range(3):
            ti = S[4]+0.2+i*0.6
            if t > ti: pega(img, FICHAS[i], 540, 560+i*380+(1-min(1, back((t-ti)/0.5)))*-60, 0.85, (-3, 2, -2)[i]); B.pin(img, 870, 430+i*380)
        tl = pt(4, 'que según')
        if t > tl: sello(img, 'LEYENDA', (t-tl)/0.6, 760, 1380, 8, 70)
    else:
        tt = t-S[5]; fin = pt(5, 'que la')
        if t < fin+0.2:
            img = base('pla', tt, 3)
            for i, P in enumerate(PUEBLO): T.dibuja(img, P, 180+i*240, 1560, 0.42, {'bd': 160, 'bi': -160})
            sello(img, 'SIN UN SOLO PADRE', (tt-0.1)/0.8, 540, 440, -6, 90)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¡QUE LA INOCENCIA TE VALGA!', 'Fuentes en la descripción')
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
    render(frame, TOTAL, CASO, S, 'inocentes_animado.mp4', [], extra=[(CTA, T_CTA)])
