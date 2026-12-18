import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.3
anim_base.REEMPLAZOS = [('Caso dieciséis', 'Caso 16'), ('mil novecientos cincuenta y ocho', '1958'), ('veintiséis horas', '26 horas'),
                        ('cuarenta y ocho', '48'), ('ochenta años', '80 años')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
from PIL import Image, ImageDraw, ImageFilter
CASO = '/home/claude/sqc-contenido/casos/016-fangio'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; SUELO = 1300
FMK = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'

# ---------- fondos ----------
def fondo_habana():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, SUELO, (14, 18, 48), (70, 56, 108), sol=(880, 380, 46))
    E.nubes(c, BW, 300, 4, (120, 110, 160), 0.35, seed=4)
    E.skyline(c, BW, 820, (40, 40, 70), (80, 260), seed=7, ventanas=(255, 214, 140))
    E.fachada_colonial(c, -40, SUELO, 640, 620, (214, 168, 120), pisos=2, cartel=('HOTEL LINCOLN', ORO))
    E.fachada_colonial(c, 600, SUELO, 620, 520, (110, 150, 170), pisos=2)
    E.palmera(c, 640, SUELO+30, 700, seed=1)
    for xx in (140, 1000):   # faroles
        E.linea(c, [(xx, SUELO+40), (xx, SUELO-380)], (30, 30, 34), 10)
        rg = __import__('cairocffi').RadialGradient(xx, SUELO-400, 0, xx, SUELO-400, 260)
        rg.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.55); rg.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
        E.elipse(c, xx, SUELO-400, 26, 30, (255, 236, 180), lw=3)
    E.calle(c, BW, SUELO, 700, asfalto=(52, 50, 58))
    return E.a_pil(s).convert('RGB')
def fondo_sala():
    import cairocffi as cairo
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.26, 0.34, 0.30); g.add_color_stop_rgb(1, 0.36, 0.46, 0.40)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    E.rrect(c, 700, 360, 380, 520, 10, (240, 230, 200), lw=6)                    # ventana
    E.cielo(c, 0, 0) if False else None
    g2 = cairo.LinearGradient(0, 380, 0, 860); g2.add_color_stop_rgb(0, 0.5, 0.72, 0.92); g2.add_color_stop_rgb(1, 0.92, 0.9, 0.82)
    c.rectangle(720, 380, 340, 480); c.set_source(g2); c.fill()
    E.linea(c, [(890, 380), (890, 860)], (240, 230, 200), 10); E.linea(c, [(720, 620), (1060, 620)], (240, 230, 200), 10)
    for (x, y, w, h) in ((90, 380, 260, 190), (380, 430, 200, 150)):              # cuadros con autos
        E.rrect(c, x, y, w, h, 6, (150, 110, 60), lw=4); E.rrect(c, x+16, y+16, w-32, h-32, 4, (236, 228, 210), lw=2)
        E.auto50(c, x+w/2, y+h-34, (200, 50, 50) if x < 300 else (50, 90, 160), esc=w/900)
    c.rectangle(0, 1000, BW, 300); c.set_source_rgb(0.22, 0.28, 0.25); c.fill()   # zócalo
    for xx in range(20, BW, 200): E.rrect(c, xx, 1030, 170, 230, 8, (64, 80, 70), lw=3)
    c.rectangle(0, 1290, BW, H-1290); c.set_source_rgb(0.45, 0.30, 0.20); c.fill()  # piso de madera
    for yy in range(1290, H, 70): E.linea(c, [(0, yy), (BW, yy)], (90, 60, 40), 3)
    E.rrect(c, 120, 1180, 460, 60, 20, (150, 60, 50), lw=4)                     # sillón
    E.rrect(c, 100, 1060, 500, 150, 30, (170, 70, 60), lw=4)
    return E.a_pil(s).convert('RGB')
def fondo_corcho():
    a = B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
    return a
BG = {'hab': fondo_habana(), 'sala': fondo_sala(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))

# ---------- personajes y objetos ----------
FANGIO = T.personaje(saco=(60, 64, 70), pelo=(40, 32, 28), entradas=True, corbata=(120, 30, 34))
FANGIO_S = T.personaje(saco=(60, 64, 70), pelo=(40, 32, 28), entradas=True, corbata=(120, 30, 34), ojos='serio')
FANGIO_V = T.personaje(saco=(110, 84, 64), canas=True, entradas=True, corbata=(60, 80, 120), sonrisa=True, lentes=True)
REBELDE = T.personaje(saco=(92, 60, 40), campera=True, pelo=(30, 24, 20), pantalon=(50, 54, 70), ojos='serio', piel=(214, 170, 130))
MOSS = T.personaje(saco=(150, 160, 175), pelo=(196, 160, 110), entradas=True, sonrisa=True, piel=(244, 210, 186), corbata=(40, 60, 110))
AUTO = Image.new('RGBA', (1), ) if False else None
def sprite(fn, w, h, **kw):
    s, c = E.lienzo(w, h); fn(c, w/2, h-30, **kw); return E.a_pil(s)
AUTO = sprite(E.auto50, 760, 300, col=(30, 30, 34))
def pistola(img, x, y, k=1.0):
    d = ImageDraw.Draw(img); s = 1.0*k
    d.rounded_rectangle((x, y-14*s, x+70*s, y+4*s), 4, fill=(36, 36, 40), outline=(10, 10, 10), width=2)
    d.rounded_rectangle((x+4*s, y, x+24*s, y+36*s), 4, fill=(50, 40, 34), outline=(10, 10, 10), width=2)
def mano(x, y, esc, ang, lado='bd', flip=False):
    """Posición de la mano en el destino (para colgar objetos)."""
    px = 412 if lado == 'bd' else 188; a = math.radians(ang)
    hx, hy = px+245*math.sin(a), 385+245*math.cos(a)
    if flip: hx = 600-hx
    return x-300*esc+hx*esc, y-922*esc+hy*esc
def tarjeta(k=1.0):
    w, h = 700, 460
    im = Image.new('RGBA', (w+40, h+40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((26, 30, w+26, h+30), 20, fill=(0, 0, 0, 80))
    d.rounded_rectangle((10, 10, w+10, h+10), 20, fill=(252, 246, 232), outline=(150, 40, 40), width=8)
    f1 = anton(70); f2 = ImageFont.truetype(FMK+'PermanentMarker-Regular.ttf', 52)
    t = '¡FELIZ CUMPLE 80, JUAN!'; d.text((10+(w-d.textlength(t, font=f1))/2, 50), t, font=f1, fill=(170, 40, 40))
    for i, ln in enumerate(['Tus amigos,', 'los secuestradores']):
        d.text((10+(w-d.textlength(ln, font=f2))/2, 200+i*90), ln, font=f2, fill=(30, 40, 90))
    for (cx, cy, col) in ((70, 410, (250, 200, 60)), (640, 70, (60, 150, 220)), (660, 400, (230, 90, 120))):
        d.ellipse((cx-16, cy-16, cx+16, cy+16), fill=col)
    return im
from PIL import ImageFont
TARJETA = tarjeta()
def ficha(lineas, titulo_f):
    return B.index_card(lineas, w=860, title=titulo_f)
FICHA_A = ficha(['Fidel Castro', 'según varios medios'], 'VERSIÓN 1')
FICHA_B = ficha(['Faustino Pérez', 'según uno de los', 'secuestradores'], 'VERSIÓN 2')
def diario(cab, linea, cuerpo, col_cab=(20, 20, 20)):
    w, h = 820, 470; im = Image.new('RGBA', (w, h), (240, 234, 214, 255)); d = ImageDraw.Draw(im)
    fo = ImageFont.truetype(FMK+'OldStandard-Bold.ttf', 58); fi = ImageFont.truetype(FMK+'OldStandard-Italic.ttf', 30)
    d.text(((w-d.textlength(cab, font=fo))/2, 22), cab, font=fo, fill=col_cab)
    d.line((30, 100, w-30, 100), fill=(40, 40, 40), width=3); d.line((30, 108, w-30, 108), fill=(40, 40, 40), width=1)
    d.text(((w-d.textlength(linea, font=fi))/2, 118), linea, font=fi, fill=(60, 60, 60))
    fb = anton(130); d.text(((w-d.textlength(cuerpo, font=fb))/2, 190), cuerpo, font=fb, fill=(20, 20, 20))
    for k in range(4): d.line((40, 380+k*20, w-40-(k*60 % 200), 380+k*20), fill=(150, 146, 130), width=6)
    return im
DIARIO_A = diario('The New York Times', 'La Habana, febrero de 1958', '26 HORAS')
DIARIO_B = diario('EL GRÁFICO', 'según su crónica', '48 HORAS', (190, 30, 30))
def reloj(img, cx, cy, r, t):
    d = ImageDraw.Draw(img)
    d.ellipse((cx-r+8, cy-r+12, cx+r+8, cy+r+12), fill=(0, 0, 0))
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(250, 246, 236), outline=(30, 30, 30), width=10)
    for k in range(12):
        a = k*math.pi/6; d.line((cx+math.sin(a)*r*0.8, cy-math.cos(a)*r*0.8, cx+math.sin(a)*r*0.92, cy-math.cos(a)*r*0.92), fill=(30, 30, 30), width=6)
    for (vel, L, wd, col) in ((6.0, 0.75, 8, (30, 30, 30)), (0.5, 0.5, 12, (30, 30, 30))):
        a = t*vel; d.line((cx, cy, cx+math.sin(a)*r*L, cy-math.cos(a)*r*L), fill=col, width=wd)
    d.ellipse((cx-12, cy-12, cx+12, cy+12), fill=(190, 30, 30))
def corazon(d, cx, cy, r, col=(220, 50, 70)):
    d.ellipse((cx-r, cy-r*0.6, cx, cy+r*0.4), fill=col); d.ellipse((cx, cy-r*0.6, cx+r, cy+r*0.4), fill=col)
    d.polygon([(cx-r*0.95, cy), (cx+r*0.95, cy), (cx, cy+r*1.1)], fill=col)
def burbuja(img, cx, cy, w, h):
    d = ImageDraw.Draw(img)
    d.ellipse((cx-w/2+8, cy-h/2+10, cx+w/2+8, cy+h/2+10), fill=(0, 0, 0))
    d.ellipse((cx-w/2, cy-h/2, cx+w/2, cy+h/2), fill=(252, 250, 244), outline=(30, 30, 30), width=6)
    for k, (dx, dy, r) in enumerate(((-40, h/2+40, 26), (-70, h/2+90, 16))):
        d.ellipse((cx+dx-r, cy+dy-r, cx+dx+r, cy+dy+r), fill=(252, 250, 244), outline=(30, 30, 30), width=5)
def confeti(img, t, n=60):
    d = ImageDraw.Draw(img); rnd = random.Random(7)
    for i in range(n):
        x = rnd.uniform(0, W); v = rnd.uniform(160, 320); y = (rnd.uniform(-H, 0)+t*v) % (H*0.9)
        col = rnd.choice([(250, 200, 60), (60, 150, 220), (230, 90, 120), (90, 200, 120)])
        a = t*3+i; d.rectangle((x, y, x+14+6*math.sin(a), y+8+6*math.cos(a)), fill=col)

# ---------- cuadros ----------
def frame(t):
    if t < S[1]-0.15:                       # gancho: la tarjeta
        img = base('sala', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 016', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        T.dibuja(img, FANGIO_V, 330, 1460, 0.72, {'bd': 60+8*math.sin(t*2), 'cabeza': -4+3*math.sin(t*1.5)})
        k = back((t-0.6)/0.6)
        if k > 0: pega(img, TARJETA, lerp(1300, 700, ease((t-0.6)/0.7)), 1020, 0.72*min(k, 1.1), -6)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 82), ('LOS SECUESTRADORES', ORO, 104), ('DE FANGIO LE MANDARON', CREMA, 82), ('SALUDOS POR SU CUMPLE?', CREMA, 82)]):
            kk = back((t-pt(0, '¿y si')-i*0.45)/0.45)
            if kk > 0: titulo(d, [250, 350, 480, 580][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:                     # el secuestro
        tt = t-S[1]; img = base('hab', tt, S[2]-S[1]); d = ImageDraw.Draw(img)
        titulo(d, 140, 'LA HABANA · 1958', 100, CREMA, back(tt/0.4))
        escribe(d, 270, 'la noche antes del Gran Premio', tipo(46), ORO, pt(1, 'la noche'), t, borde=5)
        te = pt(1, 'un joven')
        if t < te+1.8:
            arriba = t > te+0.4
            T.dibuja(img, FANGIO_S, 700, 1420, 0.68, {'bd': 165 if arriba else 10, 'bi': -165 if arriba else -10, 'cabeza': 6 if arriba else 0})
            xr = lerp(-250, 330, ease((t-te+0.3)/0.7)); ang = 80 if t > te+0.2 else 15
            T.dibuja(img, REBELDE, xr, 1420, 0.68, {'bd': ang, 'cabeza': -3})
            if t > te+0.2:
                hx, hy = mano(xr, 1420, 0.68, ang); pistola(img, hx+4, hy-22, 1.2)
            if arriba: sello(img, '¡QUIETO!', (t-te-0.4)/0.5, 540, 520, -8, 90)
        else:
            x = lerp(540, 1500, ease((t-te-1.8)/1.6)); pega(img, AUTO, x, 1330, 1.15, 0.6*math.sin(t*12))
            for k in range(4): d.line((x-480-k*40, 1210+k*30, x-380-k*40, 1210+k*30), fill=(240, 240, 240), width=6)
    elif t < S[3]-0.15:                     # Moss y la luna de miel
        tt = t-S[2]; img = base('hab', 6, 6, blur=3); d = ImageDraw.Draw(img)
        titulo(d, 140, 'SEGÚN STIRLING MOSS', 92, CREMA, back(tt/0.4))
        T.dibuja(img, FANGIO_S, 360, 1430, 0.7, {'bd': 30+12*math.sin(t*6), 'cabeza': 8*math.sin(t*5)})
        T.dibuja(img, REBELDE, 760, 1430, 0.7, {'bd': 5, 'cabeza': -4}, flip=True)
        tb = pt(2, 'fangio les')
        if t > tb:
            k = back((t-tb)/0.5); burbuja(img, 640, 640, int(620*min(k, 1)), int(400*min(k, 1)))
            if k > 0.8:
                T.dibuja(img, MOSS, 500, 800, 0.33, {'bd': 30, 'bi': -20}, sombra=False); dd = ImageDraw.Draw(img)
                corazon(dd, 770, 560+8*math.sin(t*6), 56); centro(dd, 650, 'LUNA DE MIEL', anton(56), (200, 40, 60), x=770)
        if t > pt(2, 'para que'): titulo(d, 262, '(era mentira)', 64, ORO)
    elif t < S[4]-0.15:                     # ¿quién lo ordenó?
        tt = t-S[3]; img = base('cor', tt, S[4]-S[3]).convert('RGBA')
        d = ImageDraw.Draw(img); titulo(d, 140, '¿QUIÉN LO ORDENÓ?', 112, CREMA, back(tt/0.4))
        ta, tb = pt(3, 'según varios'), pt(3, 'según uno')
        if t > ta: pega(img, FICHA_A, 540, 560+(1-min(1, back((t-ta)/0.5)))*-60, 0.95, -3); B.pin(img, 905, 398)
        if t > tb: pega(img, FICHA_B, 540, 1020+(1-min(1, back((t-tb)/0.5)))*-60, 0.95, 2); B.pin(img, 905, 812)
        if t > tb+0.4: B.string(img, (905, 398), (905, 812))
        img = img.convert('RGB')
    elif t < S[5]-0.15:                     # ¿cuánto duró?
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4], -1).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, '¿CUÁNTO DURÓ?', 120, CREMA, back(tt/0.4))
        reloj(img, 540, 430, 120, t)
        ta, tb = pt(4, 'según el new'), pt(4, 'según el gr')
        if t > ta: pega(img, DIARIO_A, 540, 820, 0.95*min(1.05, back((t-ta)/0.4)), -3)
        if t > tb: pega(img, DIARIO_B, 540, 1230, 0.95*min(1.05, back((t-tb)/0.4)), 3)
        img = img.convert('RGB')
    elif t < S[6]-0.15:                     # lo seguro
        tt = t-S[5]; img = base('sala', tt, S[6]-S[5], -1); d = ImageDraw.Draw(img)
        titulo(d, 140, 'LO SEGURO', 120, CREMA, back(tt/0.4))
        escribe(d, 290, 'nunca los delató', anton(80), ORO, pt(5, 'nunca'), t, borde=8)
        T.dibuja(img, FANGIO_V, 330, 1460, 0.72, {'bd': 70, 'bi': -10, 'cabeza': -6+3*math.sin(t*2)})
        tc = pt(5, 'y a los')
        if t > tc:
            pega(img, TARJETA, 720, 1000, 0.8*min(1.05, back((t-tc)/0.5)), -4); confeti(img, t-tc)
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[6]; fin = pt(6, '¿vos')
        if t < fin+0.2: sello(img, 'VERSIONES CRUZADAS', (tt-0.1)/0.8, 540, 600, -6, 100)
        else: cierre(img, d, t-fin-0.2, '¿VOS LO SABÍAS?', 'Fuentes en la descripción')
    if t < S[6]-0.15: img = E.vineta(img, 0.3)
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
    golpes = [pt(1, 'un joven')+0.6, S[6]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'fangio_animado.mp4', golpes, extra=[(CTA, T_CTA)])
