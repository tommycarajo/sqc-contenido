import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.2
anim_base.REEMPLAZOS = [('Caso veintiuno', 'Caso 21'), ('mil ochocientos cuarenta', '1840')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/021-difunta-correa'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; SUELO = 1300

def botella(c, x, y, k=1.0, col=(170, 210, 230)):
    E.rrect(c, x-16*k, y-70*k, 32*k, 70*k, 10*k, col, lw=2); E.rrect(c, x-8*k, y-86*k, 16*k, 18*k, 3*k, (60, 120, 200), lw=2)
def capilla(c, x, y):
    E.rrect(c, x-110, y-260, 220, 260, 6, (240, 236, 228), lw=4)
    E.forma(c, [(x-140, y-250), (x, y-360), (x+140, y-250)], (190, 50, 50), lw=4)
    E.linea(c, [(x, y-360), (x, y-420)], (60, 50, 40), 6); E.linea(c, [(x-24, y-396), (x+24, y-396)], (60, 50, 40), 6)
    c.new_path(); c.move_to(x-50, y); c.line_to(x-50, y-120); c.arc(x, y-120, 50, math.pi, 0); c.line_to(x+50, y); c.close_path()
    c.set_source_rgb(0.25, 0.18, 0.14); c.fill()
    rg = cairo.RadialGradient(x, y-80, 0, x, y-80, 70); rg.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.9); rg.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
    c.rectangle(x-60, y-200, 120, 200); c.set_source(rg); c.fill()
def fondo_ruta():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1150, (60, 70, 130), (250, 170, 110), sol=(880, 900, 60))
    E.nubes(c, BW, 340, 4, (255, 190, 170), 0.4, seed=5)
    for (base, col, seed, alto) in ((1060, (140, 100, 110), 2, 240), (1120, (170, 120, 100), 3, 140)):
        rnd = random.Random(seed); x = -80; pts = [(-80, base)]
        while x < BW+80: x += rnd.randint(120, 240); pts.append((x, base-rnd.randint(int(alto*0.4), alto)))
        pts += [(BW+80, base+400), (-80, base+400)]; E.forma(c, pts, col, lw=3)
    c.rectangle(0, 1150, BW, H-1150); c.set_source_rgb(0.78, 0.62, 0.44); c.fill()
    E.forma(c, [(BW/2-60, 1150), (BW/2+60, 1150), (BW+300, H), (-300, H)], (70, 66, 72), lw=0)     # ruta
    for k in range(6):
        y0 = 1170+k*(k+1)*22; E.forma(c, [(BW/2-4-k*2, y0), (BW/2+4+k*2, y0), (BW/2+6+k*3, y0+20+k*10), (BW/2-6-k*3, y0+20+k*10)], (240, 220, 120), lw=0)
    capilla(c, 260, 1420)
    rnd = random.Random(1)
    for i in range(46):                                                          # botellas de agua
        bx = 70+rnd.uniform(0, 380); by = 1440+rnd.uniform(0, 160); botella(c, bx, by, rnd.uniform(0.8, 1.2))
    return E.a_pil(s).convert('RGB')
def fondo_desierto(noche=False):
    s, c = E.lienzo(BW, H)
    if noche: E.cielo(c, BW, 1200, (14, 18, 46), (60, 50, 90), sol=(860, 420, 40))
    else: E.cielo(c, BW, 1200, (120, 170, 220), (250, 236, 200), sol=(820, 380, 80))
    rnd = random.Random(3)
    if noche:
        for _ in range(80): E.elipse(c, rnd.uniform(0, BW), rnd.uniform(0, 900), 2, 2, (255, 255, 240), borde=False)
    c.rectangle(0, 1100, BW, H-1100); c.set_source_rgb(*( (0.34, 0.28, 0.30) if noche else (0.86, 0.72, 0.50))); c.fill()
    for k in range(7):
        y = 1140+k*k*16; E.linea(c, [(0, y), ('c', 300, y-20, 800, y+20, BW, y)], (150, 120, 90) if not noche else (80, 66, 70), 3)
    for x in (120, 980):                                                           # cardones
        col = (90, 120, 80) if not noche else (40, 54, 44)
        E.rrect(c, x-24, 820, 48, 300, 24, col, lw=3); E.rrect(c, x-90, 900, 36, 120, 18, col, lw=3); E.rrect(c, x-90, 1000, 90, 36, 18, col, lw=3)
        E.rrect(c, x+54, 860, 36, 140, 18, col, lw=3); E.rrect(c, x+10, 980, 80, 36, 18, col, lw=3)
    return E.a_pil(s).convert('RGB')
def fondo_archivo():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.22, 0.18, 0.14); g.add_color_stop_rgb(1, 0.34, 0.27, 0.20)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    rnd = random.Random(8)
    for y in (260, 520, 780, 1040):
        E.rrect(c, 20, y, BW-40, 22, 4, (110, 76, 46), lw=3); x = 40
        while x < BW-60:
            w = rnd.randint(30, 60); h = rnd.randint(140, 200)
            E.rrect(c, x, y-h, w, h, 4, rnd.choice([(120, 50, 40), (80, 70, 50), (60, 70, 90), (140, 110, 70)]), lw=2); x += w+4
    rg = cairo.RadialGradient(540, 1250, 0, 540, 1250, 600); rg.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.45); rg.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
    c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
    c.rectangle(0, 1250, BW, H-1250); c.set_source_rgb(0.30, 0.20, 0.13); c.fill()
    E.rrect(c, 140, 1220, 900, 60, 10, (120, 80, 48), lw=4)                     # mesa
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'ruta': fondo_ruta(), 'des': fondo_desierto(), 'noc': fondo_desierto(True), 'arc': fondo_archivo(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def bebe(d, x, y, k=1.0):
    d.ellipse((x-60*k, y-36*k, x+60*k, y+36*k), fill=(244, 236, 220), outline=(120, 100, 80), width=4)
    d.ellipse((x+20*k, y-28*k, x+56*k, y+8*k), fill=(236, 196, 160), outline=(120, 90, 70), width=3)
DEOLINDA = T.personaje(piel=(226, 184, 150), pelo=(36, 26, 20), saco=(150, 70, 60), pantalon=(90, 70, 60), vestido=True, delantal=(220, 200, 170), rodete=True)
ARRIERO = [T.personaje(saco=(120, 90, 60), campera=True, sombrero='fedora', pantalon=(70, 60, 50), bigote=True, piel=(200, 160, 120)),
           T.personaje(saco=(90, 70, 60), campera=True, sombrero='fedora', pantalon=(60, 56, 50), barba=True, pelo=(40, 30, 24), piel=(214, 170, 130))]
HIST = [T.personaje(saco=(30, 30, 34), pelo=(80, 70, 60), entradas=True, lentes=True, corbata=(30, 30, 34), camisa=(250, 250, 250)),
        T.personaje(saco=(170, 120, 90), pantalon=(60, 50, 60), vestido=True, pelo=(60, 40, 30), peinado='largo', lentes=True, sonrisa=True)]
FICHAS = [B.index_card(['1840, 1841 o 1830'], w=860, title='EL AÑO'), B.index_card(['¿Clemente o Baudilio?'], w=860, title='EL MARIDO'),
          B.index_card(['¿San Juan o La Rioja?'], w=860, title='LA PROVINCIA')]
def libro(d, x, y):
    d.rectangle((x-200, y-20, x+200, y+20), fill=(90, 50, 30))
    d.polygon([(x-200, y-20), (x, y-60), (x, y+0)], fill=(240, 230, 200), outline=(120, 100, 70))
    d.polygon([(x+200, y-20), (x, y-60), (x, y+0)], fill=(246, 236, 210), outline=(120, 100, 70))
    for k in range(5): d.line((x-170+k*4, y-26-k*6, x-20, y-50-k*2), fill=(140, 120, 90), width=2)

def frame(t):
    if t < S[1]-0.15:                       # gancho: santuario y botellas
        img = base('ruta', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 021', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('NO HAY UN SOLO PAPEL', ORO, 104), ('QUE PRUEBE QUE', CREMA, 92), ('EXISTIÓ?', CREMA, 120)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [240, 340, 470, 580][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:                     # la tradición
        tt = t-S[1]; img = base('des', tt, S[2]-S[1]); d = ImageDraw.Draw(img)
        titulo(d, 150, 'SAN JUAN · HACIA 1840', 100, CREMA, back(tt/0.4))
        escribe(d, 300, 'según la tradición', tipo(48), ORO, S[1]+0.3, t, borde=5)
        x = lerp(150, 760, tt/(S[2]-S[1]))
        T.dibuja(img, DEOLINDA, x, 1440, 0.66, {'bd': -28, 'bi': 28, 'cabeza': 6+3*math.sin(t*3)})
        bebe(d, x+20, 1440-442*0.66+20, 0.8)
        for k in range(4):   # reverberación del calor
            yy = 1060+k*16; d.line((0, yy+4*math.sin(t*4+k), W, yy-4*math.sin(t*4+k)), fill=(255, 240, 210), width=2)
    elif t < S[3]-0.15:                     # los arrieros
        tt = t-S[2]; img = base('noc', tt, S[3]-S[2], -1); d = ImageDraw.Draw(img)
        titulo(d, 150, 'UNOS ARRIEROS', 110, CREMA, back(tt/0.4))
        T.dibuja(img, ARRIERO[0], 360, 1440, 0.66, {'bd': -28, 'bi': 28, 'cabeza': 8})
        T.dibuja(img, ARRIERO[1], 760, 1440, 0.66, {'bd': 20, 'cabeza': -6}, flip=True)
        bebe(d, 380, 1440-442*0.66+20, 0.8)
        rg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(rg)
        a = int(60+30*math.sin(t*3)); dg.ellipse((230, 960, 530, 1220), fill=(255, 236, 170, a))
        img.paste(rg.filter(ImageFilter.GaussianBlur(40)), (0, 0), rg.filter(ImageFilter.GaussianBlur(40)))
        if t > pt(2, 'todavía'): escribe(d, 300, 'encontraron al niño vivo', tipo(48), ORO, S[2]+0.4, t, borde=5)
    elif t < S[4]-0.15:                     # versiones
        tt = t-S[3]; img = base('cor', tt, S[4]-S[3]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'CAMBIA SEGÚN QUIÉN CUENTE', 84, CREMA, back(tt/0.4))
        tps = [pt(3, 'el año'), pt(3, 'el nombre'), pt(3, 'el nombre')+1.4]
        for i, f in enumerate(FICHAS):
            if t > tps[i]: pega(img, f, 540, 480+i*360+(1-min(1, back((t-tps[i])/0.5)))*-60, 0.95, (-3, 2, -2)[i]); B.pin(img, 905, 345+i*360)
        img = img.convert('RGB')
    elif t < S[5]-0.15:                     # la investigación
        tt = t-S[4]; img = base('arc', tt, S[5]-S[4]); d = ImageDraw.Draw(img)
        titulo(d, 140, '2026: SE BUSCA SU PARTIDA', 92, CREMA, back(tt/0.4))
        escribe(d, 270, 'Arzobispado + Universidad Nacional de San Juan', tipo(36), ORO, S[4]+0.4, t, cps=45, borde=5)
        T.dibuja(img, HIST[0], 330, 1560, 0.6, {'bd': 60+10*math.sin(t*3), 'cabeza': 10})
        T.dibuja(img, HIST[1], 760, 1560, 0.6, {'bd': 50, 'cabeza': -8}, flip=True)
        libro(d, 540, 1200)
        if t > pt(4, 'una pista'): sello(img, 'PISTA: LA RIOJA', (t-pt(4, 'una pista'))/0.6, 540, 470, -6, 100)
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2:
            sello(img, 'SIN PAPELES (TODAVÍA)', (tt-0.1)/0.8, 540, 600, -6, 92)
            s, c = E.lienzo(W, H); botella(c, 540, 1300, 3.0); img.paste(E.a_pil(s), (0, 0), E.a_pil(s))
        else: cierre(img, d, t-fin-0.2, '¿LE DEJASTE AGUA?', 'Fuentes en la descripción')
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
    golpes = [pt(4, 'una pista')+0.27, S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'correa_animado.mp4', golpes, extra=[(CTA, T_CTA)])
