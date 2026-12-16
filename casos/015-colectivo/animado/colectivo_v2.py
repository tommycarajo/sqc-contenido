import sys, math
sys.path.insert(0, '/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO = 1.08
anim_base.REEMPLAZOS = [('Caso quince', 'Caso 15'), ('mil novecientos veintiocho', '1928'), ('veinticuatro de septiembre', '24 de septiembre'), ('catorce años', '14 años')]
from anim_base import *
import escenarios as E, titeres2 as T
from PIL import Image, ImageDraw
CASO = '/home/claude/sqc-contenido/casos/015-colectivo'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); BW = 1180; SUELO = 1300

def fondo_ba(seed=1, tarde=False):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (120, 170, 220) if not tarde else (70, 90, 150), (236, 226, 210) if not tarde else (250, 190, 130), sol=(900, 520, 50) if tarde else None)
    E.nubes(c, BW, 360, 5, (255, 255, 255) if not tarde else (255, 214, 190), 0.6, seed=seed)
    E.skyline(c, BW, 760, (176, 186, 200) if not tarde else (150, 120, 140), (60, 200), seed=seed+3)
    cols = [(226, 206, 170), (200, 150, 110), (180, 186, 176), (232, 190, 150)]
    x = -30
    for i, (w, h) in enumerate([(330, 620), (300, 560), (340, 640), (300, 590)]):
        E.fachada_colonial(c, x, SUELO, w, h, cols[(i+seed) % 4], pisos=2); x += w
    E.calle(c, BW, SUELO, 700)
    return E.a_pil(s).convert('RGB')
def fondo_la():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (90, 160, 230), (250, 230, 190))
    E.skyline(c, BW, 820, (210, 190, 170), (40, 140), seed=9)
    x = -30
    for i, (w, h, col) in enumerate([(360, 520, (190, 140, 100)), (320, 600, (220, 210, 190)), (380, 500, (160, 120, 90))]):
        E.fachada_colonial(c, x, SUELO, w, h, col, pisos=2, balcon=False); x += w
    E.palmera(c, 300, SUELO+20, 700, seed=2); E.palmera(c, 900, SUELO+20, 620, seed=5)
    E.calle(c, BW, SUELO, 700, vereda=(214, 200, 170), asfalto=(150, 130, 105))
    return E.a_pil(s).convert('RGB')
def fondo_cafe():
    s, c = E.lienzo(BW, H); E.interior_cafe(c, BW, H)
    c.select_font_face('Anton'); c.set_font_size(70); txt = 'CAFÉ LA MONTAÑA'
    xb, yb, tw, th, _, _ = c.text_extents(txt)
    E.rrect(c, BW/2-tw/2-40, 290, tw+80, 110, 10, (40, 30, 24), lw=4)
    c.move_to(BW/2-tw/2-xb, 370); c.set_source_rgb(0.95, 0.82, 0.5); c.show_text(txt)
    return E.a_pil(s).convert('RGB')
def sprite(fn, w=820, h=460, **kw):
    s, c = E.lienzo(w, h); fn(c, w/2, h-30, **kw); return E.a_pil(s)
BG = {k: f() for k, f in (('ba', lambda: fondo_ba(1)), ('ba2', lambda: fondo_ba(2, tarde=True)), ('cafe', fondo_cafe), ('la', fondo_la))}
BONDI = sprite(E.colectivo, 820, 420, esc=1.1)
TAXI = sprite(E.auto20, 620, 420, taxi=True)
TAXI_T = sprite(E.auto20, 620, 420, tiza='LACARRA - 1RA. JUNTA')
JITNEY = sprite(E.auto20, 620, 420, col=(70, 56, 40), cartel=('JITNEY 5¢', (40, 30, 24), (250, 230, 170)))
TAX = [T.personaje(piel=p, pelo=h, saco=s, sombrero='gorra', gorra_col=g, pantalon=(60, 56, 52), campera=cam, bigote=b, sonrisa=so)
       for p, h, s, g, cam, b, so in [((232, 196, 160), (40, 30, 24), (80, 64, 50), (60, 60, 64), False, True, True),
                                     ((214, 176, 140), (90, 60, 40), (50, 60, 80), (80, 70, 50), True, False, False),
                                     ((240, 208, 178), (30, 26, 22), (100, 76, 52), (50, 56, 70), False, False, True)]]
def base(k, tt, dur, dir=1):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1))
    return BG[k].crop((off, 0, off+W, H))
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*k)), col, borde=max(2, int(9*k)))

def frame(t):
    if t < S[1]-0.15:
        img = base('ba', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 015', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        pega(img, BONDI, lerp(1600, 540, ease((t-0.2)/1.6)), 1230, 1.15, 0.8*math.sin(t*9))
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('EL COLECTIVO', (250, 210, 80), 150), ('NO ES UN', CREMA, 100), ('INVENTO ARGENTINO?', CREMA, 100)]):
            kk = back((t-pt(0, '¿y si')-i*0.4)/0.45)
            if kk > 0: titulo(d, [250, 360, 540, 660][i]+(1-kk)*30, tx, sz, col, min(kk, 1.2))
    elif t < S[2]-0.15:
        tt = t-S[1]; img = base('cafe', tt, S[2]-S[1]); d = ImageDraw.Draw(img)
        titulo(d, 110, '1928 · FLORESTA', 90, CREMA, back(tt/0.4))
        for i, P in enumerate(TAX):
            T.dibuja(img, P, lerp(-200, 260+i*280, ease((tt-0.3-i*0.2)/0.7)), 1480, 0.6,
                     {'bd': 18*math.sin(t*3+i), 'cabeza': 4*math.sin(t*2+i*2), 'bi': -6*math.sin(t*2.4+i)}, flip=(i == 2))
        if t > pt(1, 'llevar'): escribe(d, 1080, 'varios pasajeros, precio más bajo', tipo(44), (250, 210, 80), pt(1, 'llevar'), t, cps=35, borde=5)
    elif t < S[3]-0.15:
        tt = t-S[2]; img = base('ba2', tt, S[3]-S[2]); d = ImageDraw.Draw(img)
        titulo(d, 150, '24/9/1928', 130, CREMA, back(tt/0.4))
        if t < pt(2, 'con el'):
            pega(img, TAXI, 540, 1190, 1.45)
            sello(img, 'SIN PERMISO', (t-pt(2, 'sin permiso'))/0.7, 540, 560, -7, 110)
        else:
            x = lerp(540, 1600, ease((t-pt(2, 'de lacarra'))/2.4)) if t > pt(2, 'de lacarra') else 540
            pega(img, TAXI_T, x, 1190, 1.45, 0.6*math.sin(t*9) if t > pt(2, 'de lacarra') else 0)
            escribe(d, 420, 'recorrido escrito con tiza', tipo(54), CREMA, pt(2, 'con el'), t, borde=5)
            if t > pt(2, 'de lacarra'): titulo(d, 540, 'LACARRA → PRIMERA JUNTA', 74, (250, 210, 80))
    elif t < S[4]-0.15:
        tt = t-S[3]
        if t < pt(3, 'catorce')-0.2:
            img = base('ba2', 6, 6).filter(ImageFilter.GaussianBlur(6)); d = ImageDraw.Draw(img)
            titulo(d, 600, 'PERO...', 180, (240, 80, 70), back(tt/0.4))
            escribe(d, 860, 'según la revista Todo es Historia', tipo(44), CREMA, S[3]+0.3, t, cps=40, borde=5)
        else:
            t0 = pt(3, 'catorce')-0.2; img = base('la', t-t0, S[4]-t0, -1); d = ImageDraw.Draw(img)
            titulo(d, 150, '1914 · LOS ÁNGELES', 96, CREMA, back((t-t0)/0.4))
            pega(img, JITNEY, lerp(-400, 540, ease((t-pt(3, 'en los'))/1.3)), 1190, 1.45, 0.8*math.sin(t*9))
            if t > pt(3, 'ya circulaban'): escribe(d, 290, 'los "jitneys"', anton(96), (250, 210, 80), pt(3, 'ya circulaban'), t, borde=8)
            escribe(d, 430, 'según Todo es Historia', tipo(40), CREMA, t0+0.3, t, cps=40, borde=5)
    elif t < S[5]-0.15:
        tt = t-S[4]; img = base('ba', tt, S[5]-S[4], -1); d = ImageDraw.Draw(img)
        titulo(d, 150, 'LO ARGENTINO', 130, CREMA, back(tt/0.4))
        pega(img, BONDI, 540, 1200, 1.3*back((t-pt(4, 'el colectivo'))/0.5), 0.8*math.sin(t*8))
        escribe(d, 380, 'chasis de camión', anton(84), CREMA, pt(4, 'el colectivo')+0.4, t, borde=8)
        escribe(d, 490, '+ fileteado', anton(84), (250, 210, 80), pt(4, 'con su'), t, borde=8)
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2: sello(img, 'VERSIÓN DISCUTIDA', (tt-0.1)/0.8, 540, 600, -6, 105)
        else: cierre(img, d, t-fin-0.2, '¿VOS LO SABÍAS?', 'Fuentes en la descripción')
    img = E.vineta(img, 0.3) if t < S[5]-0.15 else img
    d = ImageDraw.Draw(img); subtitulos(d, t, S, FR)
    return img
from PIL import ImageFilter
if __name__ == '__main__':
    if len(sys.argv) > 1:
        ims = [frame(float(s)).resize((360, 640)) for s in sys.argv[1:]]
        c = Image.new('RGB', (365*min(5, len(ims)), 645*((len(ims)+4)//5)), 'white')
        for i, im in enumerate(ims): c.paste(im, ((i % 5)*365, (i//5)*645))
        c.save('hoja.jpg'); print([round(s, 2) for s in S], round(TOTAL, 1)); sys.exit()
    golpes = [pt(2, 'sin permiso')+0.27, S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'colectivo_animado.mp4', golpes, extra=[(CTA, T_CTA)])
