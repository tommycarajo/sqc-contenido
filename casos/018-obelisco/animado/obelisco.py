import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.3
anim_base.REEMPLAZOS = [('Caso dieciocho', 'Caso 18'), ('treinta y un días', '31 días'), ('dice sesenta', 'dice 60'), ('veinte de marzo', '20 de marzo'),
                        ('mil novecientos treinta y seis', '1936'), ('veintitrés de mayo', '23 de mayo'), ('Sesenta y cuatro días', '64 días'),
                        ('veintitrés votos a tres', '23 votos a 3'), ('veintitrés a uno', '23 a 1')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/018-obelisco'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; SUELO = 1300

def obelisco(c, x, base, h, prog=1.0, andamio=False):
    """Obelisco: fuste que se angosta + punta piramidal + ventanita. prog = fracción construida."""
    wb, wt = 150, 96; hp = h*0.12; hf = h-hp
    alto = h*prog
    top_f = base-min(alto, hf); w_at = lambda y: wb+(wt-wb)*((base-y)/hf)
    E.forma(c, [(x-wb/2, base), (x+wb/2, base), (x+w_at(top_f)/2, top_f), (x-w_at(top_f)/2, top_f)], (238, 234, 222), lw=4)
    g = cairo.LinearGradient(x-wb/2, 0, x+wb/2, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.22)
    c.new_path(); c.move_to(x, base); c.line_to(x+wb/2, base); c.line_to(x+w_at(top_f)/2, top_f); c.line_to(x, top_f); c.close_path(); c.set_source(g); c.fill()
    if alto > hf:
        k = (alto-hf)/hp; tip = base-hf-hp*k
        E.forma(c, [(x-wt/2, base-hf), (x+wt/2, base-hf), (x+wt/2*(1-k), tip), (x-wt/2*(1-k), tip)], (232, 228, 214), lw=4)
        if k > 0.9: E.rrect(c, x-10, base-hf+18, 20, 30, 4, (60, 70, 90), lw=2)
    E.rrect(c, x-22, base-70, 44, 70, 6, (90, 80, 70), lw=3)
    if andamio:
        for yy in range(int(base), int(top_f)-40, -90):
            E.linea(c, [(x-wb/2-40, yy), (x+wb/2+40, yy)], (150, 110, 60), 6)
        for dx in (-wb/2-40, wb/2+40):
            E.linea(c, [(x+dx, base), (x+dx, max(top_f-40, base-h))], (150, 110, 60), 8)
def fondo_ciudad(tarde=False, con_obelisco=True, h=1000):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (100, 160, 220) if not tarde else (60, 80, 140), (236, 226, 210) if not tarde else (250, 180, 120), sol=(920, 560, 46) if tarde else None)
    E.nubes(c, BW, 340, 5, (255, 255, 255), 0.6, seed=3)
    E.skyline(c, BW, 980, (170, 180, 196), (120, 360), seed=11, ventanas=(255, 230, 170) if tarde else None)
    if con_obelisco: obelisco(c, BW/2, SUELO+10, h)
    x = -40
    for i, (w, hh, col) in enumerate([(300, 520, (210, 190, 160)), (250, 440, (180, 160, 140))]):
        E.fachada_colonial(c, x, SUELO, w, hh, col, pisos=2); x += w
    x = BW-560
    for i, (w, hh, col) in enumerate([(260, 460, (196, 170, 150)), (320, 540, (220, 200, 170))]):
        E.fachada_colonial(c, x, SUELO, w, hh, col, pisos=2); x += w
    E.calle(c, BW, SUELO, 700)
    return E.a_pil(s).convert('RGB')
def fondo_obra():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (110, 170, 226), (240, 232, 214)); E.nubes(c, BW, 300, 4, (255, 255, 255), 0.6, seed=9)
    E.skyline(c, BW, 1000, (176, 184, 198), (120, 340), seed=12)
    c.rectangle(0, SUELO, BW, H-SUELO); c.set_source_rgb(0.55, 0.45, 0.33); c.fill()
    return E.a_pil(s).convert('RGB')
def fondo_concejo():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1200); g.add_color_stop_rgb(0, 0.30, 0.16, 0.14); g.add_color_stop_rgb(1, 0.46, 0.24, 0.20)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    for xx in range(40, BW, 230):                                               # columnas y cortinados
        E.rrect(c, xx, 200, 70, 900, 10, (220, 200, 160), lw=4)
        E.forma(c, [(xx+80, 200), (xx+220, 200), ('c', xx+200, 500, xx+190, 700, xx+215, 900), (xx+85, 900), ('c', xx+110, 700, xx+100, 500, xx+80, 200)], (150, 40, 44), lw=3)
    E.rrect(c, 0, 160, BW, 60, 4, (200, 170, 110), lw=4)
    for xx in (270, 810):                                                       # arañas
        E.linea(c, [(xx, 0), (xx, 120)], (60, 40, 30), 4)
        rg = cairo.RadialGradient(xx, 150, 0, xx, 150, 300); rg.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.5); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
        for k in range(-2, 3): E.elipse(c, xx+k*30, 150, 10, 16, (255, 240, 190), lw=2)
    c.rectangle(0, 1100, BW, H-1100); c.set_source_rgb(0.36, 0.22, 0.14); c.fill()
    for k in range(3):                                                         # bancas
        y = 1180+k*150; E.rrect(c, -20, y, BW+40, 70, 8, (110, 66, 38), lw=4); E.rrect(c, -20, y+70, BW+40, 50, 4, (80, 46, 26), lw=3)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'ciu': fondo_ciudad(), 'ciu2': fondo_ciudad(tarde=True), 'obra': fondo_obra(), 'con': fondo_concejo(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def calendario(fecha, mes):
    w, h = 300, 330; im = Image.new('RGBA', (w+20, h+20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 16, w+14, h+16), 16, fill=(0, 0, 0, 80))
    d.rounded_rectangle((4, 4, w+4, h+4), 16, fill=(252, 250, 244), outline=(40, 40, 40), width=5)
    d.rounded_rectangle((4, 4, w+4, 100), 16, fill=(200, 40, 40)); d.rectangle((4, 60, w+4, 100), fill=(200, 40, 40))
    f = anton(54); d.text(((w-d.textlength(mes, font=f))/2+4, 18), mes, font=f, fill='white')
    f2 = anton(170); d.text(((w-d.textlength(fecha, font=f2))/2+4, 110), fecha, font=f2, fill=(30, 30, 30))
    return im
CAL_A = calendario('20', 'MARZO 1936'); CAL_B = calendario('23', 'MAYO 1936')
FICHA_A = B.index_card(['La Ciudad (turismo):', '31 días'], w=860, title='VERSIÓN 1')
FICHA_B = B.index_card(['La Ciudad (2020):', '60 días'], w=860, title='VERSIÓN 2')
OBRERO = T.personaje(saco=(70, 90, 120), campera=True, sombrero='gorra', gorra_col=(200, 170, 60), pantalon=(60, 60, 70), bigote=True)
CONC = [T.personaje(saco=s, pelo=p, entradas=e, bigote=b, canas=cn, corbata=k) for s, p, e, b, cn, k in
        [((40, 40, 50), (40, 30, 24), True, True, False, (120, 30, 30)), ((60, 56, 50), (90, 70, 50), False, False, False, (40, 60, 110)),
         ((30, 34, 44), (30, 24, 20), False, True, True, (90, 30, 60)), ((70, 60, 54), (60, 44, 30), True, False, False, (30, 80, 60))]]
INTEND = T.personaje(saco=(30, 32, 40), pelo=(50, 40, 30), entradas=True, bigote=True, corbata=(150, 30, 30), lentes=True)
def tablero_votos(d, t, ta, tb):
    d.rounded_rectangle((140, 380, 940, 830), 24, fill=(24, 26, 30), outline=(200, 170, 110), width=8)
    centro(d, 410, 'DEMOLERLO', anton(64), (250, 210, 80))
    if t > ta: centro(d, 480, '23 a 3', anton(140), CREMA, x=540); centro(d, 740, 'según unos', tipo(42), (200, 200, 200))
    if t > tb:
        d.rounded_rectangle((140, 850, 940, 1120), 24, fill=(24, 26, 30), outline=(200, 170, 110), width=8)
        centro(d, 860, '23 a 1', anton(120), CREMA); centro(d, 1050, 'según la Ciudad', tipo(42), (200, 200, 200))

def frame(t):
    if t < S[1]-0.15:                       # gancho
        img = base('ciu', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 018', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('NI LA CIUDAD SABE', ORO, 110), ('CUÁNTO TARDARON', CREMA, 96), ('EN HACERLO?', CREMA, 96)]):
            kk = back((t-pt(0, '¿y si')-i*0.45)/0.45)
            if kk > 0: titulo(d, [230, 330, 470, 580][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:                     # dos versiones oficiales
        tt = t-S[1]; img = base('cor', tt, S[2]-S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'LA PROPIA CIUDAD', 110, CREMA, back(tt/0.4))
        ta, tb = S[1]+0.2, pt(1, 'en otra')
        if t > ta: pega(img, FICHA_A, 540, 560+(1-min(1, back((t-ta)/0.5)))*-60, 0.95, -3); B.pin(img, 905, 398)
        if t > tb: pega(img, FICHA_B, 540, 980+(1-min(1, back((t-tb)/0.5)))*-60, 0.95, 2); B.pin(img, 905, 790)
        if t > tb+0.4: B.string(img, (905, 398), (905, 790))
        img = img.convert('RGB')
    elif t < S[3]-0.15:                     # la obra: 20/3 → 23/5
        tt = t-S[2]; img = base('obra', tt, S[3]-S[2]).convert('RGBA')
        s, c = E.lienzo(W, H); prog = min(1, ease(tt/(S[3]-S[2]-1.2)))
        obelisco(c, W/2, SUELO+10, 1000, max(0.05, prog), andamio=prog < 0.98)
        ob = E.a_pil(s); img.alpha_composite(ob); d = ImageDraw.Draw(img)
        for i, x in enumerate((230, 850)):
            T.dibuja(img, OBRERO, x, 1430, 0.55, {'bd': 90+60*math.sin(t*6+i*2), 'cabeza': 4*math.sin(t*3)}, flip=(i == 1))
        pega(img, CAL_A if tt < (S[3]-S[2])*0.5 else CAL_B, 860, 420, 0.9, 4)
        titulo(d, 150, 'LO SEGURO', 110, CREMA, back(tt/0.4))
        tf = pt(2, 'sesenta')
        if t > tf: titulo(d, 300, '64 DÍAS', 150, ORO, back((t-tf)/0.4))
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # 1939: votaron demolerlo
        tt = t-S[3]; img = base('con', tt, S[3+1]-S[3]); d = ImageDraw.Draw(img)
        titulo(d, 150, 'CONCEJO DELIBERANTE · 1939', 76, CREMA, back(tt/0.4))
        for i, P in enumerate(CONC):
            arriba = t > pt(3, 'el concejo')+0.6+i*0.15
            T.dibuja(img, P, 150+i*260, 1600, 0.5, {'bd': 165 if arriba else 10, 'cabeza': 3*math.sin(t*2+i)}, flip=(i % 2 == 1))
        tablero_votos(d, t, pt(3, 'según unos'), pt(3, 'según la'))
    elif t < S[5]-0.15:                     # el veto
        tt = t-S[4]; img = base('ciu2', tt, S[5]-S[4], -1); d = ImageDraw.Draw(img)
        titulo(d, 150, 'LO SALVÓ EL INTENDENTE', 92, CREMA, back(tt/0.4))
        T.dibuja(img, INTEND, 300, 1460, 0.66, {'bd': 70+10*math.sin(t*8), 'cabeza': -4})
        sello(img, 'VETADO', (tt-0.6)/0.6, 700, 800, -10, 140)
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2: sello(img, 'DEPENDE DE QUIÉN CUENTE', (tt-0.1)/0.8, 540, 600, -6, 80)
        else: cierre(img, d, t-fin-0.2, '¿LO SABÍAS?', 'Fuentes en la descripción')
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
    golpes = [S[4]+0.6+0.27, S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'obelisco_animado.mp4', golpes, extra=[(CTA, T_CTA)])
