import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.2
anim_base.REEMPLAZOS = [('Caso diecinueve', 'Caso 19'), ('mil novecientos treinta y seis', '1936'), ('dos mil catorce', '2014'), ('años veinte', 'años 20')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/019-nobel'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180; SUELO = 1300

def medalla_dib(c, x, y, r):
    rg = cairo.RadialGradient(x-r*0.3, y-r*0.3, r*0.1, x, y, r)
    rg.add_color_stop_rgb(0, 1, 0.92, 0.55); rg.add_color_stop_rgb(1, 0.78, 0.56, 0.12)
    c.new_path(); c.arc(x, y, r, 0, 2*math.pi); c.set_source(rg); c.fill_preserve(); c.set_source_rgb(0.5, 0.34, 0.06); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(x, y, r*0.82, 0, 2*math.pi); c.set_source_rgb(0.6, 0.42, 0.08); c.set_line_width(3); c.stroke()
    E.elipse(c, x, y-r*0.05, r*0.32, r*0.4, (230, 180, 70), borde=False)       # perfil genérico
    E.elipse(c, x-r*0.05, y-r*0.38, r*0.22, r*0.16, (230, 180, 70), borde=False)
def fondo_empenio():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.20, 0.18, 0.16); g.add_color_stop_rgb(1, 0.34, 0.28, 0.22)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    rnd = random.Random(4)
    for k, y in enumerate((300, 560, 820)):                                     # estantes con cachivaches
        E.rrect(c, 20, y, BW-40, 24, 4, (110, 76, 46), lw=3)
        x = 50
        while x < BW-80:
            tipo_o = rnd.choice(['reloj', 'radio', 'jarron', 'libros', 'caja'])
            if tipo_o == 'reloj': E.elipse(c, x+40, y-50, 40, 40, (200, 180, 140), lw=3); E.linea(c, [(x+40, y-50), (x+40, y-78)], (40, 30, 20), 4); x += 100
            elif tipo_o == 'radio': E.rrect(c, x, y-110, 140, 110, 18, (150, 96, 56), lw=3); E.elipse(c, x+45, y-55, 28, 28, (90, 60, 40), lw=2); x += 160
            elif tipo_o == 'jarron': E.forma(c, [(x+20, y), (x+60, y), ('c', x+90, y-60, x+60, y-90, x+54, y-130), (x+26, y-130), ('c', x+20, y-90, x-10, y-60, x+20, y)], (60, 110, 140), lw=3); x += 100
            elif tipo_o == 'libros':
                for j in range(5): E.rrect(c, x+j*24, y-100-j*4 % 12, 22, 100+j*4 % 12, 3, rnd.choice([(150, 40, 40), (40, 80, 120), (60, 100, 60)]), lw=2)
                x += 140
            else: E.rrect(c, x, y-80, 120, 80, 6, (180, 150, 100), lw=3); x += 140
    c.rectangle(0, 1080, BW, H-1080); c.set_source_rgb(0.30, 0.20, 0.13); c.fill()
    E.rrect(c, 140, 1000, 900, 300, 14, (120, 80, 48), lw=5)                    # mostrador vitrina
    E.rrect(c, 180, 1020, 820, 150, 10, (200, 226, 236), lw=3)
    lg = cairo.LinearGradient(180, 1020, 1000, 1170); lg.add_color_stop_rgba(0, 1, 1, 1, 0.4); lg.add_color_stop_rgba(0.5, 1, 1, 1, 0); lg.add_color_stop_rgba(1, 1, 1, 1, 0.2)
    c.rectangle(180, 1020, 820, 150); c.set_source(lg); c.fill()
    c.select_font_face('Anton'); c.set_font_size(80); txt = 'COMPRO ORO'; xb, yb, tw, th, _, _ = c.text_extents(txt)
    E.rrect(c, BW/2-tw/2-40, 110, tw+80, 120, 12, (180, 40, 40), lw=5); c.move_to(BW/2-tw/2-xb, 200); c.set_source_rgb(1, 0.95, 0.85); c.show_text(txt)
    return E.a_pil(s).convert('RGB')
def fondo_subasta():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.14, 0.18, 0.28); g.add_color_stop_rgb(1, 0.24, 0.30, 0.44)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    for xx in range(-40, BW, 240): E.rrect(c, xx, 300, 30, 900, 6, (180, 160, 120), lw=3)
    rg = cairo.RadialGradient(BW/2, 700, 0, BW/2, 700, 600); rg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35); rg.add_color_stop_rgba(1, 1, 0.9, 0.7, 0)
    c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
    c.rectangle(0, 1250, BW, H-1250); c.set_source_rgb(0.40, 0.12, 0.14); c.fill()
    for k in range(4):
        for xx in range(30, BW, 150): E.rrect(c, xx, 1380+k*110, 110, 70, 10, (90, 30, 34), lw=3)
    E.rrect(c, 700, 980, 260, 290, 12, (110, 74, 44), lw=5)                     # atril
    return E.a_pil(s).convert('RGB')
def fondo_mdp():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 900, (100, 170, 230), (240, 236, 220)); E.nubes(c, BW, 260, 4, (255, 255, 255), 0.7, seed=6)
    g = cairo.LinearGradient(0, 760, 0, 980); g.add_color_stop_rgb(0, 0.20, 0.46, 0.62); g.add_color_stop_rgb(1, 0.36, 0.62, 0.72)
    c.rectangle(0, 760, BW, 260); c.set_source(g); c.fill()
    for k in range(6): E.linea(c, [(0, 800+k*30), ('c', 300, 790+k*30, 700, 810+k*30, BW, 800+k*30)], (230, 240, 245), 2)
    c.rectangle(0, 980, BW, 120); c.set_source_rgb(0.92, 0.84, 0.66); c.fill()
    # club house estilo Tudor
    E.rrect(c, 520, 620, 600, 480, 6, (240, 232, 214), lw=4)
    for xx in range(540, 1110, 80): E.linea(c, [(xx, 620), (xx, 1100)], (90, 60, 40), 8)
    E.linea(c, [(520, 820), (1120, 820)], (90, 60, 40), 8)
    E.forma(c, [(500, 630), (820, 420), (1140, 630)], (140, 60, 50), lw=4)
    for xx in (580, 760, 940): E.rrect(c, xx, 880, 90, 120, 6, (150, 200, 220), lw=3)
    c.rectangle(0, 1100, BW, H-1100); c.set_source_rgb(0.40, 0.66, 0.34); c.fill()   # césped
    for xx in range(0, BW, 60): E.linea(c, [(xx, 1100), (xx+30, H)], (70, 130, 60), 2)
    E.linea(c, [(300, 1200), (300, 900)], (240, 240, 240), 5); E.forma(c, [(300, 900), (380, 930), (300, 960)], (220, 50, 50), lw=2)   # banderita de golf
    E.rrect(c, 60, 1280, 520, 30, 8, (236, 230, 220), lw=3)                    # mesa
    E.rrect(c, 290, 1310, 24, 200, 4, (90, 60, 40), lw=2)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'emp': fondo_empenio(), 'sub': fondo_subasta(), 'mdp': fondo_mdp(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def sprite(fn, w, h, **kw):
    s, c = E.lienzo(w, h); fn(c, **kw); return E.a_pil(s)
MEDALLA = sprite(lambda c: medalla_dib(c, 160, 160, 140), 320, 320)
def bol(c, salsa=(240, 160, 130)):
    E.forma(c, [(20, 60), (300, 60), ('c', 290, 200, 220, 240, 160, 240), ('c', 100, 240, 30, 200, 20, 60)], (250, 250, 250), lw=4)
    E.elipse(c, 160, 62, 140, 26, salsa, lw=3)
    for k in range(5): E.forma(c, [(60+k*45, 60), ('c', 80+k*45, 20, 110+k*45, 30, 100+k*45, 64)], (250, 130, 90), lw=2)   # camarones
BOL = sprite(bol, 330, 260)
NOBELES = [('Saavedra Lamas', 'Paz 1936'), ('Houssay', 'Medicina 1947'), ('Leloir', 'Química 1970'), ('Pérez Esquivel', 'Paz 1980'), ('Milstein', 'Medicina 1984')]
def tarjetita(nombre, sub):
    w, h = 820, 170; im = Image.new('RGBA', (w+16, h+16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 12, w+10, h+12), 12, fill=(0, 0, 0, 90)); d.rounded_rectangle((2, 2, w+2, h+2), 12, fill=(250, 246, 232), outline=(170, 40, 40), width=5)
    d.ellipse((24, 30, 134, 140), fill=(236, 190, 70), outline=(140, 100, 20), width=4)
    d.text((160, 22), nombre, font=anton(70), fill=(30, 30, 30)); d.text((160, 108), sub, font=ImageFont.truetype(B.F+'SpecialElite-Regular.ttf', 40), fill=(160, 40, 40))
    return im
TARJ = [tarjetita(n, s) for n, s in NOBELES]
FICHA_A = B.index_card(['mayonesa + ketchup'], w=860, title='VERSIÓN 1')
FICHA_B = B.index_card(['+ coñac', '+ salsa picante'], w=860, title='VERSIÓN 2')
LELOIR = T.personaje(saco=(230, 226, 214), pelo=(40, 32, 26), corbata=(40, 50, 90), sonrisa=True, piel=(240, 210, 186))
REMATADOR = T.personaje(saco=(30, 30, 36), pelo=(160, 150, 140), canas=True, entradas=True, corbata=(150, 30, 40), bigote=True, lentes=True)
EMPENIERO = T.personaje(saco=(110, 90, 70), pelo=(40, 34, 30), peinado='pelado', bigote=True, lentes=True, campera=True)

def frame(t):
    if t < S[1]-0.15:                       # gancho: casa de empeño
        img = base('emp', t, S[1]).convert('RGBA'); d = ImageDraw.Draw(img)

        k = back((t-0.5)/0.6); brillo = 1+0.06*math.sin(t*6)
        if k > 0: pega(img, MEDALLA, 420, 1080, 0.75*min(k, 1.1)*brillo, 6*math.sin(t*1.5))
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('LA MEDALLA DEL', CREMA, 92), ('PRIMER NOBEL ARGENTINO', ORO, 92), ('ESTABA EN UN EMPEÑO?', CREMA, 92)]):
            kk = back((t-pt(0, '¿y si')-i*0.45)/0.45)
            if kk > 0: titulo(d, [290, 390, 500, 610][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        img = img.convert('RGB')
    elif t < S[2]-0.15:                     # los cinco
        tt = t-S[1]; img = base('cor', tt, S[2]-S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'LOS 5 NOBEL ARGENTINOS', 96, CREMA, back(tt/0.4))
        tps = [pt(1, 'saavedra'), pt(1, 'houssay'), pt(1, 'leloir'), pt(1, 'pérez'), pt(1, 'pérez')+0.9]
        for i, tj in enumerate(TARJ):
            ti = tps[i]
            if t > ti: pega(img, tj, 540+(1-min(1, back((t-ti)/0.4)))*600, 400+i*200, 1.0, (-2, 1, -1, 2, -1)[i])
        img = img.convert('RGB')
    elif t < S[3]-0.15:                     # subasta
        tt = t-S[2]; img = base('sub', tt, S[3]-S[2]).convert('RGBA'); d = ImageDraw.Draw(img)
        te = pt(2, 'y en')
        if t < te:
            titulo(d, 150, 'ENCONTRADA EN UN EMPEÑO', 86, CREMA, back(tt/0.4))
            pega(img, MEDALLA, 540, 760, 1.4, 4*math.sin(t*2))
        else:
            titulo(d, 150, 'BALTIMORE · 2014', 104, CREMA, back((t-te)/0.4))
            T.dibuja(img, REMATADOR, 830, 1290, 0.62, {'bd': 140+30*abs(math.sin(t*6)), 'cabeza': -4}, flip=True)
            pega(img, MEDALLA, 330, 900, 0.9, 0)
            monto = int(1116250*min(1, ease((t-te)/2.2)))
            centro(d, 380, f'US$ {monto:,}'.replace(',', '.'), anton(120), ORO, borde=9)
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # Leloir y la salsa golf
        tt = t-S[3]; img = base('mdp', tt, S[4]-S[3]); d = ImageDraw.Draw(img)
        titulo(d, 140, 'MAR DEL PLATA · AÑOS 20', 92, CREMA, back(tt/0.4))
        T.dibuja(img, LELOIR, 760, 1560, 0.6, {'bd': 60+25*math.sin(t*7), 'cabeza': 6*math.sin(t*2)}, flip=True)
        pega(img, BOL, 320, 1180, 1.0, 0)
        if t > pt(3, 'se lo'): escribe(d, 300, 'el inventor de la salsa golf', tipo(46), CREMA, pt(3, 'se lo'), t, borde=5)
        sello(img, 'SEGÚN LA LEYENDA', (tt-1.2)/0.6, 540, 470, -6, 70)
    elif t < S[5]-0.15:                     # versiones de la receta
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4], -1).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, '¿LA RECETA ORIGINAL?', 100, CREMA, back(tt/0.4))
        ta, tb = pt(4, 'según unas'), pt(4, 'según otras')
        if t > ta: pega(img, FICHA_A, 540, 520+(1-min(1, back((t-ta)/0.5)))*-60, 0.95, -3); B.pin(img, 905, 400)
        if t > tb: pega(img, FICHA_B, 540, 900+(1-min(1, back((t-tb)/0.5)))*-60, 0.95, 2); B.pin(img, 905, 720)
        if t > tb+0.4: B.string(img, (905, 400), (905, 720))
        pega(img, BOL, 540, 1260, 1.1, 0)
        img = img.convert('RGB')
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿cuál')
        if t < fin+0.2: sello(img, 'TAMBIÉN TIENEN CHISMES', (tt-0.1)/0.8, 540, 600, -6, 86)
        else: cierre(img, d, t-fin-0.2, '¿CUÁL NO SABÍAS?', 'Fuentes en la descripción')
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
    golpes = [S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'nobel_animado.mp4', golpes, extra=[(CTA, T_CTA)])
