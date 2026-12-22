import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.3
anim_base.REEMPLAZOS = [('Caso veinticuatro', 'Caso 24'), ('veinticinco de diciembre', '25 de diciembre'), ('mil novecientos siete', '1907'),
                        ('mil novecientos veinticinco', '1925'), ('dos a dos', '2 a 2'), ('once años', '11 años'), ('un veinticinco', 'un 25')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/024-25-diciembre'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180

def globo(c, x, y, k=1.0, col=(220, 200, 150)):
    g = cairo.RadialGradient(x-60*k, y-260*k, 20*k, x, y-200*k, 200*k)
    g.add_color_stop_rgb(0, *E._rgb(E.cla(col, 0.4))); g.add_color_stop_rgb(1, *E._rgb(E.osc(col, 0.75)))
    c.new_path(); c.move_to(x-60*k, y-40*k); c.curve_to(x-220*k, y-140*k, x-200*k, y-400*k, x, y-400*k); c.curve_to(x+200*k, y-400*k, x+220*k, y-140*k, x+60*k, y-40*k); c.close_path()
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(0.4, 0.3, 0.2); c.set_line_width(4*k); c.stroke()
    for dx in (-120, -60, 0, 60, 120): E.linea(c, [(x+dx*0.4*k, y-40*k), ('c', x+dx*1.4*k, y-150*k, x+dx*1.3*k, y-330*k, x, y-400*k)], (120, 100, 80), 2)
    for dx in (-60, 60): E.linea(c, [(x+dx*k, y-40*k), (x+dx*0.6*k, y+40*k)], (80, 60, 40), 3)
    E.rrect(c, x-50*k, y+40*k, 100*k, 60*k, 8*k, (150, 110, 60), lw=3)
    for k2 in range(4): E.linea(c, [(x-50*k, y+(52+k2*12)*k), (x+50*k, y+(52+k2*12)*k)], (110, 80, 40), 2)
    c.select_font_face('Anton'); c.set_font_size(54*k); xb, yb, tw, th, _, _ = c.text_extents('PAMPERO')
    c.move_to(x-tw/2-xb, y-180*k); c.set_source_rgb(0.4, 0.2, 0.1); c.show_text('PAMPERO')
def fondo_rio():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1100, (90, 160, 225), (240, 236, 220)); E.nubes(c, BW, 420, 6, (255, 255, 255), 0.75, seed=7)
    g = cairo.LinearGradient(0, 1100, 0, H); g.add_color_stop_rgb(0, 0.66, 0.56, 0.40); g.add_color_stop_rgb(1, 0.50, 0.42, 0.30)
    c.rectangle(0, 1100, BW, H); c.set_source(g); c.fill()                          # río marrón
    for k in range(12): E.linea(c, [(0, 1140+k*60), ('c', 400, 1130+k*60, 800, 1150+k*60, BW, 1140+k*60)], (180, 160, 120), 3)
    E.skyline(c, 260, 1110, (150, 140, 150), (60, 180), seed=3)                   # Buenos Aires
    E.forma(c, [(BW-260, 1110), (BW, 1060), (BW, 1110)], (90, 130, 80), lw=2)   # costa uruguaya
    return E.a_pil(s).convert('RGB')
def fondo_cancha(vacia=False):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 700, (110, 170, 230), (240, 230, 210))
    rnd = random.Random(2)
    E.forma(c, [(0, 380), (BW, 380), (BW, 900), (0, 900)], (120, 110, 100), lw=3)   # tribuna
    for row in range(10):
        y = 410+row*48; E.linea(c, [(0, y+40), (BW, y+40)], (90, 80, 76), 3)
        if not vacia:
            for x in range(10, BW, 30):
                col = rnd.choice([(70, 60, 50), (200, 190, 170), (90, 80, 120), (150, 60, 50), (230, 220, 200)])
                E.elipse(c, x+rnd.uniform(-4, 4), y+14, 11, 13, col, borde=False); E.elipse(c, x, y-4, 8, 8, (220, 180, 150), borde=False)
    g = cairo.LinearGradient(0, 900, 0, H); g.add_color_stop_rgb(0, 0.36, 0.58, 0.30); g.add_color_stop_rgb(1, 0.30, 0.52, 0.26)
    c.rectangle(0, 900, BW, H); c.set_source(g); c.fill()
    for k in range(6): c.rectangle(0, 900+k*170, BW, 85); c.set_source_rgba(1, 1, 1, 0.05); c.fill()
    E.linea(c, [(0, 1180), (BW, 1180)], (250, 250, 250), 6); E.elipse(c, BW/2, 1180, 200, 60, (255, 255, 255), borde=False, alpha=0)
    c.new_path(); c.save(); c.translate(BW/2, 1180); c.scale(220, 70); c.arc(0, 0, 1, 0, 2*math.pi); c.restore(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'rio': fondo_rio(), 'can': fondo_cancha(), 'vac': fondo_cancha(True), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def capa(fn):
    s, c = E.lienzo(W, H); fn(c); return E.a_pil(s)
FICHAS = [B.index_card(['Jorge Newbery:', 'el que todos recuerdan'], w=860, title='EL PILOTO'), B.index_card(['Aarón de Anchorena:', 'dueño del Pampero'], w=860, title='EL DUEÑO')]
ARG = [T.personaje(saco=(150, 200, 235), campera=True, pantalon=(30, 30, 40), pelo=p, bigote=b) for p, b in (((40, 30, 24), True), ((70, 50, 30), False))]
BRA = [T.personaje(saco=(246, 246, 240), campera=True, pantalon=(30, 30, 40), pelo=p, piel=pi) for p, pi in (((30, 24, 20), (190, 140, 100)), ((40, 30, 24), (230, 190, 160)))]
def marcador(d, txt):
    d.rounded_rectangle((240, 310, 840, 470), 18, fill=(24, 24, 28), outline=(250, 210, 80), width=6)
    centro(d, 330, txt, anton(110), (250, 210, 80))
def estallido(img, x, y, k, txt='¡PIÑAS!'):
    if k <= 0: return
    d = ImageDraw.Draw(img); r = 200*min(k, 1.1); pts = []
    for i in range(24):
        a = i*math.pi/12; rr = r if i % 2 == 0 else r*0.65; pts.append((x+math.cos(a)*rr, y+math.sin(a)*rr*0.75))
    d.polygon(pts, fill=(250, 220, 60), outline=(200, 40, 40)); d.line(pts+[pts[0]], fill=(200, 40, 40), width=8)
    if k > 0.6: centro(d, y-50, txt, anton(int(90*min(k, 1))), (200, 30, 30), x=x)

def frame(t):
    if t < S[1]-0.15:                       # gancho
        img = base('rio', t, S[1]).convert('RGBA')
        img.alpha_composite(capa(lambda c: globo(c, 820, 1000-20*math.sin(t), 0.8)))
        d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 024', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('UN 25 DE DICIEMBRE', ORO, 110), ('FESTEJAMOS', CREMA, 110), ('DOS VECES?', CREMA, 110)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [240, 340, 480, 600][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        img = img.convert('RGB')
    elif t < S[2]-0.15:                     # el Pampero cruza
        tt = t-S[1]; dur = S[2]-S[1]; img = base('rio', tt, dur).convert('RGBA')
        x = lerp(150, 900, ease(tt/dur)); img.alpha_composite(capa(lambda c: globo(c, x, 1000-60*ease(tt/dur)-15*math.sin(t*1.5), 0.85)))
        d = ImageDraw.Draw(img)
        titulo(d, 140, 'NAVIDAD · 1907', 120, CREMA, back(tt/0.4))
        if t > pt(1, 'y aterrizó'): escribe(d, 320, 'aterrizó en Conchillas, Uruguay', tipo(48), ORO, pt(1, 'y aterrizó'), t, borde=5)
        img = img.convert('RGB')
    elif t < S[3]-0.15:                     # Newbery o Anchorena
        tt = t-S[2]; img = base('cor', tt, S[3]-S[2]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, '¿DE QUIÉN FUE LA HAZAÑA?', 92, CREMA, back(tt/0.4))
        tps = [S[2]+0.3, pt(3-1, 'pero el')]
        for i, f in enumerate(FICHAS):
            if t > tps[i]: pega(img, f, 540, 560+i*460+(1-min(1, back((t-tps[i])/0.5)))*-60, 0.95, (-3, 2)[i]); B.pin(img, 905, 410+i*460)
        ta = pt(2, 'y el día')
        if t > ta: sello(img, 'DÍA DE LA AVIACIÓN CIVIL', (t-ta)/0.6, 540, 1450, -5, 64)
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # la final de 1925
        tt = t-S[3]; img = base('can', tt, S[4]-S[3]); d = ImageDraw.Draw(img)
        titulo(d, 140, 'NAVIDAD · 1925', 120, CREMA, back(tt/0.4))
        tp = pt(3, 'en una final')
        pelea = t > tp+0.6
        for i, P in enumerate(ARG):
            T.dibuja(img, P, 220+i*170+(40*math.sin(t*14+i) if pelea else 0), 1560, 0.55, {'bd': (120+60*math.sin(t*16+i)) if pelea else 20, 'cabeza': 5}, sombra=True)
        for i, P in enumerate(BRA):
            T.dibuja(img, P, 690+i*170+(40*math.sin(t*14+i+2) if pelea else 0), 1560, 0.55, {'bd': (120+60*math.sin(t*15+i)) if pelea else 20, 'cabeza': -5}, flip=True)
        d = ImageDraw.Draw(img)
        if t > pt(3, 'la selección'): marcador(d, 'ARG 2 - 2 BRA')
        if t > pt(3, 'campeona'): centro(d, 500, 'CAMPEONES SUDAMERICANOS', anton(60), ORO, borde=6)
        estallido(img, 540, 780, back((t-tp-0.6)/0.4))
    elif t < S[5]-0.15:                     # 11 años
        tt = t-S[4]; img = base('vac', tt, S[5]-S[4], -1); d = ImageDraw.Draw(img)
        titulo(d, 140, 'DESPUÉS DE ESO...', 110, CREMA, back(tt/0.4))
        n = min(11, int(tt*4)+1); centro(d, 980, f'{n} AÑOS', anton(200), ORO, borde=10)
        centro(d, 1230, 'sin partidos oficiales', tipo(52), CREMA, borde=5)
    else:
        tt = t-S[5]; fin = pt(5, '¿qué')
        if t < fin+0.2:
            img = base('rio', tt, 3).convert('RGBA'); img.alpha_composite(capa(lambda c: globo(c, 540, 1000-10*math.sin(t*1.5), 0.85)))
            img = img.convert('RGB'); sello(img, 'GLOBOS Y PIÑAS', (tt-0.1)/0.8, 540, 420, -6, 110)
        else:
            img = papel(); d = ImageDraw.Draw(img); cierre(img, d, t-fin-0.2, '¿Y EN TU CASA?', 'Fuentes en la descripción')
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
    golpes = [pt(3, 'en una final')+0.6+0.27, S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'd25_animado.mp4', golpes, extra=[(CTA, T_CTA)])
