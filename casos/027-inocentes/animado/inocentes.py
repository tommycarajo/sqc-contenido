import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.3
anim_base.REEMPLAZOS = [('Caso veintisiete', 'Caso 27'), ('veintiocho de diciembre', '28 de diciembre'), ('mil novecientos veintinueve', '1929'), ('dos mil seis', '2006')]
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
ROSA = (226, 160, 150)

def casa_rosada(c, x, y, w=860, h=420):
    E.rrect(c, x, y-h, w, h, 4, ROSA, lw=4)
    E.rrect(c, x-10, y-h-24, w+20, 30, 4, E.osc(ROSA, 0.85), lw=3)
    cx = x+w/2
    E.rrect(c, cx-110, y-h-90, 220, 80, 4, ROSA, lw=3)
    c.new_path(); c.arc(cx, y-150, 70, math.pi, 0); c.line_to(cx+70, y); c.line_to(cx-70, y); c.close_path()
    c.set_source_rgb(*E._rgb((90, 60, 60))); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(3); c.stroke()
    for r in range(2):
        for k in range(8):
            if 3 <= k <= 4: continue
            wx = x+40+k*104; wy = y-h+50+r*170
            c.new_path(); c.arc(wx+26, wy+30, 26, math.pi, 0); c.line_to(wx+52, wy+110); c.line_to(wx, wy+110); c.close_path()
            c.set_source_rgb(*E._rgb((70, 80, 100))); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(3); c.stroke()
    E.linea(c, [(cx, y-h-90), (cx, y-h-200)], (60, 60, 60), 4)
    for i, col in enumerate([(116, 172, 223), (255, 255, 255), (116, 172, 223)]): E.rrect(c, cx, y-h-200+i*18, 70, 18, 0, col, lw=1)
def fondo_plaza():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (100, 155, 215), (240, 225, 195)); E.nubes(c, BW, 340, 5, (255, 255, 255), 0.7, seed=12)
    E.skyline(c, BW, 1000, (160, 150, 160), (60, 200), seed=4)
    casa_rosada(c, 160, 1150)
    for xp in (90, 1090): E.palmera(c, xp, 1170, 560, seed=int(xp))
    E.calle(c, BW, 1160)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'pla': fondo_plaza(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def llamas(img, t, x0, x1, ybase, alto=420, a=1.0):
    if a <= 0: return
    lay = Image.new('RGBA', img.size); d = ImageDraw.Draw(lay); rnd = random.Random(4)
    for k in range(26):
        x = rnd.uniform(x0, x1); hh = alto*rnd.uniform(0.5, 1.0)*(0.85+0.15*math.sin(t*9+k)); ww = rnd.uniform(60, 120)
        for col, f in (((230, 80, 30), 1.0), ((250, 160, 40), 0.7), ((255, 230, 120), 0.4)):
            p = [(x-ww*f/2, ybase), (x-ww*f*0.3, ybase-hh*f*0.5), (x+8*math.sin(t*12+k), ybase-hh*f), (x+ww*f*0.3, ybase-hh*f*0.5), (x+ww*f/2, ybase)]
            d.polygon(p, fill=col+(int(230*a),))
    img.paste(lay, (0, 0), lay)
def diario(nombre, fecha, titular, sub, w=820, foto=True):
    h = int(w*1.18); im = Image.new('RGB', (w, h), (244, 238, 222)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w-1, h-1), outline=TINTA, width=6)
    f = anton(int(w*0.12)); tw = d.textlength(nombre, font=f); d.text(((w-tw)/2, 14), nombre, font=f, fill=TINTA)
    d.line((20, int(w*0.16), w-20, int(w*0.16)), fill=TINTA, width=4); d.text((24, int(w*0.17)), fecha, font=mono(int(w*0.035)), fill=TINTA)
    d.line((20, int(w*0.22), w-20, int(w*0.22)), fill=TINTA, width=2)
    y = int(w*0.24); fz = int(w*0.115)
    for ln in titular.split('|'):
        f2 = anton(fz); tw = d.textlength(ln, font=f2); d.text(((w-tw)/2, y), ln, font=f2, fill=(160, 20, 20)); y += int(fz*1.12)
    if sub:
        f3 = tipo(int(w*0.04)); tw = d.textlength(sub, font=f3); d.text(((w-tw)/2, y+6), sub, font=f3, fill=TINTA); y += int(w*0.07)
    if foto:
        d.rectangle((40, y+10, w-40, y+int(w*0.42)), fill=(120, 110, 100), outline=TINTA, width=4)
        for k in range(30): d.line((40+k*28, y+int(w*0.42), 40+k*28+60, y+10), fill=(140, 120, 100), width=3)
        y += int(w*0.45)
    while y < h-40:
        for col in range(2): d.line((40+col*(w//2), y, 40+col*(w//2)+w//2-70, y), fill=(150, 140, 130), width=6)
        y += 24
    return im.convert('RGBA')
D1 = diario('ÚLTIMA HORA', 'Buenos Aires, 28 de diciembre', 'ARDE LA|CASA ROSADA', '¡Imponente incendio!')
D2 = diario('CRÓNICA', '28 de diciembre de 2022', '¡SE VUELVE|A JUGAR LA FINAL!', 'Argentina - Francia', foto=False)
D3 = diario('LA RED 21', 'Montevideo, 28/12/2006', 'BOTNIA SE|RELOCALIZA', 'Acuerdo secreto con Chávez', foto=False)
def pon(img, im, x, y, esc, ang):
    esc = max(esc, 0.05); im2 = im.resize((int(im.width*esc), int(im.height*esc))).rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', im2.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 90), (0, 0), im2)
    img.paste(sh, (int(x-im2.width/2+12), int(y-im2.height/2+16)), sh); img.paste(im2, (int(x-im2.width/2), int(y-im2.height/2)), im2)
GENTE = [T.personaje(saco=c, pantalon=(50, 46, 44), pelo=p, piel=pi, **kw) for c, p, pi, kw in (
    ((70, 70, 90), (40, 30, 24), (230, 190, 160), dict(sombrero='fedora', bigote=True)), ((160, 60, 70), (70, 50, 30), (225, 185, 150), dict(vestido=True, rodete=True)),
    ((60, 110, 150), (30, 24, 20), (205, 160, 125), dict(sombrero='gorra')), ((120, 130, 70), (60, 40, 28), (215, 170, 135), dict(vestido=True, peinado='largo')))]
FICHAS = [B.index_card(['Última Hora, 1929', '(según La Gaceta)'], w=820, title='VERSIÓN 1'), B.index_card(['Clarín, 2006', '(según Kienyke)'], w=820, title='VERSIÓN 2'), B.index_card(['"Un diario argentino"', '(sin nombre ni año)'], w=820, title='VERSIÓN 3')]

def frame(t):
    if t < S[1]-0.15:
        img = base('pla', t, S[1]); fuego = cl((t-pt(0, '¿y si', 1.9))/0.6)
        llamas(img, t, 220, 900, 760, 380, fuego)
        for i, P in enumerate(GENTE): T.dibuja(img, P, 170+i*250, 1580, 0.4, {'bd': 165 if fuego > 0 else 10, 'bi': -165 if fuego > 0 else -10, 'cabeza': 6*math.sin(t*8+i)})
        d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 027', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 80), ('LA CASA ROSADA', ORO, 120), ('SE INCENDIÓ...', CREMA, 110)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [230, 330, 470][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        tp = pt(0, 'pero')
        if t > tp: titulo(d, 600, '¡EN LA TAPA DE UN DIARIO!', 76, ORO, back((t-tp)/0.4))
    elif t < S[2]-0.15:
        tt = t-S[1]; img = base('pla', tt, S[2]-S[1]); llamas(img, t, 220, 900, 760, 380, 0.8)
        k = back(tt/0.7); pon(img, D1, 540, 1050, 0.95*min(k, 1.05), -6+(1-min(k, 1))*200)
        if tt > 0.9: sello(img, 'RECREACIÓN SQC', (tt-0.9)/0.6, 760, 1420, 8, 56)
        d = ImageDraw.Draw(img); titulo(d, 150, 'LA INOCENTADA', 110, CREMA, back(tt/0.4)); titulo(d, 270, 'MÁS FAMOSA', 110, ORO, back((tt-0.3)/0.4))
    elif t < S[3]-0.15:
        tt = t-S[2]; img = base('cor', tt, S[3]-S[2]); d = ImageDraw.Draw(img)
        titulo(d, 150, '¿QUIÉN FUE?', 120, CREMA, back(tt/0.4))
        tps = [pt(2, 'según la'), pt(2, 'según otra'), pt(2, 'y otros')]
        for i in range(3):
            if t > tps[i]: pega(img, FICHAS[i], 540, 560+i*380+(1-min(1, back((t-tps[i])/0.5)))*-60, 0.85, (-3, 2, -2)[i]); B.pin(img, 870, 430+i*380)
    elif t < S[4]-0.15:
        tt = t-S[3]; img = base('cor', tt, S[4]-S[3], -1); d = ImageDraw.Draw(img)
        titulo(d, 150, 'HUBO MÁS', 120, CREMA, back(tt/0.4))
        t2 = pt(3, 'crónica'); t3 = pt(3, 'y en')
        if t > t2: k = back((t-t2)/0.6); pon(img, D2, 370, 820, 0.62*min(k, 1.05), -5)
        if t > t3: k = back((t-t3)/0.6); pon(img, D3, 710, 1180, 0.62*min(k, 1.05), 6)
        if t > t2+1: sello(img, 'RECREACIONES', (t-t2-1)/0.6, 300, 1440, -6, 52)
    else:
        tt = t-S[4]; fin = pt(4, 'que la')
        if t < fin+0.2:
            img = base('pla', tt, 3)
            for i, P in enumerate(GENTE): T.dibuja(img, P, 170+i*250, 1580, 0.4, {'bd': 30*math.sin(t*10+i), 'bi': -30*math.sin(t*10+i), 'cabeza': 8*math.sin(t*10+i)})
            sello(img, '¡QUE LA INOCENCIA TE VALGA!', (tt-0.1)/0.8, 540, 380, -5, 72)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿LA MEJOR QUE TE HICIERON?', 'Fuentes en la descripción')
    if t < S[4]-0.15: img = E.vineta(img, 0.3)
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
