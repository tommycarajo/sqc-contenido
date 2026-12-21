import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.25
anim_base.REEMPLAZOS = [('Caso veinte', 'Caso 20'), ('dos mil diecisiete', '2017'), ('diez por ciento', '10%'), ('setenta y cinco toneladas', '75 toneladas'), ('cincuenta y cinco', '55')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/020-dinosaurio'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; SUELO = 1300

def sauropodo(c, x, y, esc=1.0, col=(120, 140, 110), paso=0.0, cuello=0.0):
    """Saurópodo de perfil mirando a la derecha. (x,y)=pies. paso: fase de caminata."""
    c.save(); c.translate(x, y); c.scale(esc, esc)
    osc_ = E.osc(col, 0.75)
    for k, (lx, fase) in enumerate(((-150, 0), (110, math.pi), (-110, math.pi), (150, 0))):
        dx = 18*math.sin(paso+fase); cc = osc_ if k < 2 else col
        E.rrect(c, lx-28+dx, -230, 56, 230, 22, cc, lw=4)
    E.forma(c, [(-330, -320), ('c', -480, -300, -600, -230, -700, -200), ('c', -600, -260, -460, -380, -260, -400)], col, lw=4)   # cola
    E.elipse(c, 0, -330, 270, 150, col, lw=4)                                     # cuerpo
    g = cairo.LinearGradient(0, -480, 0, -180); g.add_color_stop_rgba(0, 1, 1, 1, 0.15); g.add_color_stop_rgba(1, 0, 0, 0, 0.25)
    c.save(); c.translate(0, -330); c.scale(270, 150); c.new_path(); c.arc(0, 0, 1, 0, 2*math.pi); c.restore(); c.set_source(g); c.fill()
    a = cuello
    nx, ny = 380+60*math.sin(a), -760+30*math.cos(a)
    E.forma(c, [(170, -420), ('c', 280, -520, nx-60, ny+80, nx-30, ny+20), (nx+40, ny+40), ('c', nx, ny+140, 320, -380, 220, -260)], col, lw=4)   # cuello
    E.elipse(c, nx+20, ny+20, 70, 42, col, lw=4)                                   # cabeza
    E.elipse(c, nx+40, ny+6, 10, 10, (30, 30, 30), borde=False); E.elipse(c, nx+43, ny+3, 3, 3, (255, 255, 255), borde=False)
    E.linea(c, [(nx+50, ny+40), (nx+80, ny+36)], (40, 40, 40), 3)
    for k in range(6): E.elipse(c, -120+k*50, -420+abs(k-2.5)*6, 16, 10, E.osc(col, 0.85), borde=False)   # manchas
    c.restore()
def fondo_patagonia(tarde=False):
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1200, (90, 150, 220) if not tarde else (80, 70, 130), (240, 220, 180) if not tarde else (250, 170, 110), sol=(900, 520, 50) if tarde else None)
    E.nubes(c, BW, 300, 4, (255, 255, 255), 0.6, seed=2)
    for (base, col, seed, alto) in ((1000, (190, 130, 90), 3, 260), (1100, (170, 110, 70), 4, 180)):   # mesetas
        rnd = random.Random(seed); x = -60; pts = [(-60, base)]
        while x < BW+60:
            w = rnd.randint(180, 360); h = rnd.randint(int(alto*0.5), alto)
            pts += [(x+30, base-h), (x+w-30, base-h), (x+w, base)]; x += w+rnd.randint(40, 120); pts.append((x, base))
        pts += [(BW+60, base+400), (-60, base+400)]; E.forma(c, pts, col, lw=3)
        for k in range(4):
            yy = base-alto*0.3*k/3-20; E.linea(c, [(0, yy), (BW, yy)], E.osc(col, 0.85), 2)
    c.rectangle(0, 1200, BW, H-1200); c.set_source_rgb(0.78, 0.66, 0.44); c.fill()
    rnd = random.Random(9)
    for _ in range(40):   # matas de coirón
        xx, yy = rnd.uniform(0, BW), rnd.uniform(1220, H)
        for k in range(6): E.linea(c, [(xx, yy), (xx-20+k*8, yy-30-rnd.uniform(0, 20))], (150, 140, 70), 3)
    return E.a_pil(s).convert('RGB')
def fondo_excavacion():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1000, (100, 160, 225), (240, 226, 190))
    c.rectangle(0, 1000, BW, H-1000); c.set_source_rgb(0.80, 0.64, 0.44); c.fill()
    E.rrect(c, 120, 1120, 940, 420, 30, (150, 110, 74), lw=5)                     # pozo
    for k in range(5): E.linea(c, [(120, 1160+k*80), (1060, 1160+k*80)], (130, 94, 60), 2)
    for (x, y, w, h, a) in ((300, 1250, 260, 50, 0), (600, 1300, 300, 60, 0), (420, 1400, 200, 44, 0), (820, 1220, 120, 110, 0)):   # huesos
        E.rrect(c, x, y, w, h, h/2, (240, 230, 200), lw=4)
        E.elipse(c, x, y+h/2, h*0.6, h*0.7, (240, 230, 200), lw=4); E.elipse(c, x+w, y+h/2, h*0.6, h*0.7, (240, 230, 200), lw=4)
    for xx in (140, 1040):   # estacas e hilo
        E.linea(c, [(xx, 1120), (xx, 1060)], (120, 80, 40), 6)
    E.linea(c, [(140, 1064), (1040, 1064)], (220, 40, 40), 3)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'pat': fondo_patagonia(), 'pat2': fondo_patagonia(True), 'exc': fondo_excavacion(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def capa(fn):
    s, c = E.lienzo(W, H); fn(c); return E.a_pil(s)
def etiqueta(d, x, y, txt, sub=None, col=(30, 30, 30), fondo=(250, 246, 232)):
    f = anton(46); w = d.textlength(txt, font=f)+50
    d.rounded_rectangle((x-w/2, y, x+w/2, y+(116 if sub else 70)), 12, fill=fondo, outline=col, width=5)
    d.text((x-w/2+25, y+6), txt, font=f, fill=col)
    if sub: d.text((x-d.textlength(sub, font=tipo(36))/2, y+66), sub, font=tipo(36), fill=(160, 40, 40))
PALEO = [T.personaje(saco=(170, 140, 90), campera=True, sombrero='fedora', pantalon=(110, 90, 60), sonrisa=True, piel=(230, 190, 150)),
         T.personaje(saco=(90, 120, 90), campera=True, sombrero='gorra', gorra_col=(200, 80, 60), pantalon=(70, 70, 80), lentes=True, pelo=(40, 30, 24))]
COL_P, COL_A, COL_I = (120, 150, 110), (170, 120, 90), (120, 110, 150)

def frame(t):
    if t < S[1]-0.15:                       # gancho: dos gigantes
        img = base('pat', t, S[1]).convert('RGBA')
        img.alpha_composite(capa(lambda c: (sauropodo(c, 300+30*t, 1500, 0.6, COL_P, t*4, math.sin(t)*0.3),
                                            sauropodo(c, 860-25*t, 1560, 0.68, COL_A, t*4+1, math.sin(t+1)*0.3))))
        d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 020', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('EL MÁS GRANDE', ORO, 120), ('ES ARGENTINO...', CREMA, 96), ('¿PERO CUÁL?', CREMA, 110)]):
            kk = back((t-pt(0, '¿y si')-i*0.5)/0.45)
            if kk > 0: titulo(d, [230, 330, 470, 590][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        img = img.convert('RGB')
    elif t < S[2]-0.15:                     # Patagotitan, Chubut 2017
        tt = t-S[1]; img = base('exc', tt, S[2]-S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 150, 'CHUBUT · 2017', 120, CREMA, back(tt/0.4))
        tp = pt(1, 'hallado') if any(x.lower().startswith('hallado') for _, _, x in FR[1]) else S[1]+2.2
        if t > tp:
            k = min(1, back((t-tp)/0.6)); img.alpha_composite(capa(lambda c: sauropodo(c, 540, 1020, 0.62*k, COL_P, 0, math.sin(t)*0.2)))
            etiqueta(d, 540, 300, 'PATAGOTITAN')
        for i, P in enumerate(PALEO): T.dibuja(img, P, (170, 920)[i], 1180, 0.5, {'bd': 100+40*math.sin(t*5+i*2), 'cabeza': 8}, flip=(i == 1))
        tc = pt(1, 'calcularon')
        if t > tc: titulo(d, 430, '+10% QUE EL ARGENTINOSAURUS', 70, ORO, back((t-tc)/0.4))
        img = img.convert('RGB')
    elif t < S[3]-0.15:                     # Gregory Paul: balanza
        tt = t-S[2]; img = base('pat2', tt, S[3]-S[2], -1).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 150, 'SEGÚN GREGORY PAUL', 104, CREMA, back(tt/0.4))
        ti = pt(2, 'hasta')
        incl = 0.18*ease((t-ti)/1.0) if t > ti else 0
        def bal(c):
            cx, cy = 540, 820; L = 300
            E.forma(c, [(cx-90, 1450), (cx+90, 1450), (cx+20, cy), (cx-20, cy)], (90, 70, 50), lw=4)
            x1, y1 = cx-L*math.cos(incl), cy+L*math.sin(incl); x2, y2 = cx+L*math.cos(incl), cy-L*math.sin(incl)
            E.linea(c, [(x1, y1), (x2, y2)], (60, 50, 40), 18); E.elipse(c, cx, cy, 26, 26, (200, 170, 60), lw=4)
            for (px, py, col) in ((x1, y1, COL_A), (x2, y2, COL_P)):
                E.linea(c, [(px, py), (px-120, py+200)], (60, 50, 40), 4); E.linea(c, [(px, py), (px+120, py+200)], (60, 50, 40), 4)
                E.forma(c, [(px-170, py+200), (px+170, py+200), (px+130, py+240), (px-130, py+240)], (200, 170, 60), lw=4)
                sauropodo(c, px-20, py+198, 0.22, col, 0, 0)
            return x1, y1, x2, y2
        out = {}
        img.alpha_composite(capa(lambda c: out.update(p=bal(c))))
        x1, y1, x2, y2 = out['p']
        etiqueta(d, x1, y1+260, 'ARGENTINOSAURUS', '65 a 75 t' if t > ti else None)
        etiqueta(d, x2, y2+260, 'PATAGOTITAN', '50 a 55 t' if t > ti else None)
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # tercero en discordia
        tt = t-S[3]; img = base('pat', tt, S[4]-S[3]).filter(ImageFilter.GaussianBlur(4)).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 150, 'TERCERO EN DISCORDIA', 100, CREMA, back(tt/0.4))
        k = min(1, back((tt-0.3)/0.6))
        sil = capa(lambda c: sauropodo(c, 560, 1480, 0.85*k, (60, 56, 80), t*3, math.sin(t)*0.3))
        img.alpha_composite(sil)
        etiqueta(d, 540, 300, 'INDIA: BRUHATHKAYOSAURUS'[:int(max(0, tt-0.5)*30)+1] if tt > 0.5 else '', None)
        centro(d, 480, '?', anton(260), (255, 255, 255), borde=10)
        if t > pt(3, 'aunque'): sello(img, 'FÓSILES EN DUDA', (t-pt(3, 'aunque'))/0.6, 540, 1080, -8, 100)
        img = img.convert('RGB')
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[4]; fin = pt(4, '¿vos')
        if t < fin+0.2:
            for (x, h, lab) in ((540, 380, '?'), (240, 260, ''), (840, 200, '')):
                d.rectangle((x-130, 1300-h, x+130, 1300), fill=(200, 170, 60), outline=TINTA, width=6)
                if lab: centro(d, 1300-h+60, lab, anton(200), TINTA, x=x)
            centro(d, 1320, 'PODIO ARGENTINO', anton(80), TINTA)
            sello(img, 'DEPENDE DE QUIÉN MIDA', (tt-0.1)/0.8, 540, 520, -6, 86)
        else: cierre(img, d, t-fin-0.2, '¿CON CUÁL TE QUEDÁS?', 'Fuentes en la descripción')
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
    golpes = [S[4]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'dino_animado.mp4', golpes, extra=[(CTA, T_CTA)])
