import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.12
anim_base.REEMPLAZOS = [('Caso diecisiete', 'Caso 17'), ('mil ochocientos veintinueve', '1829'), ('mil ochocientos catorce', '1814'), ('quince años', '15 años')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/017-dulce-de-leche'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); DDL = (176, 104, 48); BW = 1180
FMK = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'

# ---------- fondos ----------
def fondo_escritorio():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgb(0, 0.16, 0.12, 0.10); g.add_color_stop_rgb(1, 0.30, 0.22, 0.16)
    c.rectangle(0, 0, BW, 900); c.set_source(g); c.fill()
    E.rrect(c, 120, 160, 360, 460, 10, (120, 84, 50), lw=5); E.rrect(c, 140, 180, 320, 420, 6, (60, 80, 110), lw=2)   # ventana nocturna
    E.elipse(c, 380, 260, 34, 34, (250, 240, 200), borde=False)
    c.rectangle(0, 880, BW, H-880); g2 = cairo.LinearGradient(0, 880, 0, H); g2.add_color_stop_rgb(0, 0.42, 0.26, 0.14); g2.add_color_stop_rgb(1, 0.26, 0.15, 0.08); c.set_source(g2); c.fill()
    rnd = random.Random(2)
    for k in range(40):
        y = 900+k*26; E.linea(c, [(0, y), ('c', 300, y+rnd.uniform(-8, 8), 800, y+rnd.uniform(-8, 8), BW, y)], (90, 56, 30), 2)
    # vela
    rg = cairo.RadialGradient(900, 700, 0, 900, 700, 700); rg.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.45); rg.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
    c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
    E.rrect(c, 870, 700, 60, 200, 8, (240, 230, 200), lw=3); E.elipse(c, 900, 900, 90, 22, (150, 120, 60), lw=3)
    E.forma(c, [(900, 610), ('c', 930, 660, 920, 690, 900, 700), ('c', 880, 690, 870, 660, 900, 610)], (255, 200, 80), lw=2)
    E.forma(c, [(1000, 960), (1040, 820), (1060, 824), (1024, 964)], (40, 30, 20), lw=2)   # pluma/tintero
    E.rrect(c, 970, 950, 110, 90, 14, (30, 30, 40), lw=3)
    return E.a_pil(s).convert('RGB')
def fondo_cocina():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.62, 0.46, 0.32); g.add_color_stop_rgb(1, 0.78, 0.60, 0.42)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()                         # pared de adobe
    rnd = random.Random(5)
    for _ in range(60):
        E.elipse(c, rnd.uniform(0, BW), rnd.uniform(0, 1250), rnd.uniform(20, 60), rnd.uniform(8, 20), (140, 100, 70), borde=False, alpha=0.18)
    for xx in range(-40, BW, 260): E.rrect(c, xx, 0, 40, 260, 4, (90, 62, 40), lw=3)    # vigas
    c.rectangle(0, 240, BW, 30); c.set_source_rgb(0.35, 0.24, 0.15); c.fill()
    E.rrect(c, 760, 420, 300, 260, 10, (110, 76, 48), lw=5); E.rrect(c, 776, 436, 268, 228, 6, (150, 196, 230), lw=2)  # ventana
    E.linea(c, [(910, 436), (910, 664)], (110, 76, 48), 8)
    for (x, col) in ((110, (180, 120, 60)), (180, (200, 150, 80)), (250, (150, 90, 50))):   # cacharros colgados
        E.linea(c, [(x, 300), (x, 360)], (60, 40, 30), 3); E.elipse(c, x, 400, 34, 40, col, lw=3)
    c.rectangle(0, 1300, BW, H-1300); c.set_source_rgb(0.48, 0.34, 0.22); c.fill()    # piso de tierra
    # fogón de ladrillo
    E.rrect(c, 440, 1000, 420, 320, 10, (170, 80, 60), lw=4)
    for yy in range(1020, 1310, 40):
        for xx in range(440+(20 if (yy//40) % 2 else 0), 860, 80): E.rrect(c, xx, yy, 76, 36, 3, (190, 94, 70), lw=2)
    E.rrect(c, 520, 1180, 260, 120, 20, (40, 26, 20), lw=3)
    rg = cairo.RadialGradient(650, 1250, 0, 650, 1250, 260); rg.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.8); rg.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
    c.rectangle(0, 0, BW, H); c.set_source(rg); c.fill()
    for k in range(5): E.forma(c, [(560+k*45, 1290), ('c', 570+k*45, 1240, 600+k*45, 1230, 585+k*45, 1200), ('c', 610+k*45, 1240, 610+k*45, 1270, 600+k*45, 1290)], (255, 170 if k % 2 else 120, 40), lw=2)
    return E.a_pil(s).convert('RGB')
def fondo_andes():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1300, (90, 150, 220), (230, 236, 240))
    E.nubes(c, BW, 300, 5, (255, 255, 255), 0.7, seed=8)
    for (base, col, nieve, seed, alto) in ((1000, (120, 120, 150), True, 1, 620), (1150, (110, 96, 90), False, 2, 420), (1300, (130, 110, 80), False, 3, 260)):
        rnd = random.Random(seed); x = -100; pts = [(-100, base)]
        while x < BW+100:
            x += rnd.randint(120, 260); pts.append((x, base-rnd.randint(int(alto*0.5), alto))); x += rnd.randint(80, 200); pts.append((x, base-rnd.randint(40, int(alto*0.4))))
        pts += [(BW+100, base+400), (-100, base+400)]
        E.forma(c, pts, col, lw=3)
        if nieve:
            for i in range(1, len(pts)-3, 2):
                px, py = pts[i]; E.forma(c, [(px, py), (px+50, py+70), (px+20, py+60), (px, py+90), (px-25, py+60), (px-50, py+70)], (250, 250, 255), lw=2)
    c.rectangle(0, 1300, BW, H-1300); c.set_source_rgb(0.56, 0.48, 0.32); c.fill()
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'esc': fondo_escritorio(), 'coc': fondo_cocina(), 'and': fondo_andes(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))

# ---------- objetos ----------
def carta(lineas, chars=None):
    w, h = 760, 820; im = Image.new('RGBA', (w+30, h+30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((22, 26, w+22, h+26), fill=(0, 0, 0, 70))
    d.rectangle((6, 6, w+6, h+6), fill=(238, 222, 184), outline=(180, 150, 100), width=4)
    f = ImageFont.truetype(FMK+'OldStandard-Italic.ttf', 52); n = 0
    for i, ln in enumerate(lineas):
        if chars is not None:
            ln = ln[:max(0, chars-n)]; n += len(lineas[i])
        d.text((60, 70+i*92), ln, font=f, fill=(50, 34, 24))
    return im
CARTA_TXT = ['Buenos Aires, 1814', '', 'Querido amigo:', 'le ruego me envíe', 'unos tarros de', 'dulce de leche.', '', '          T. de Anchorena']
def frasco(etiqueta, col_tapa=(190, 40, 40)):
    s, c = E.lienzo(420, 560)
    E.rrect(c, 90, 130, 240, 380, 40, (190, 120, 60), lw=5)
    g = cairo.LinearGradient(90, 0, 330, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0.35); g.add_color_stop_rgba(0.3, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.2)
    c.rectangle(95, 135, 230, 370); c.set_source(g); c.fill()
    E.rrect(c, 80, 80, 260, 70, 14, col_tapa, lw=4)
    for k in range(8): E.linea(c, [(80+k*36, 86), (80+k*36, 146)], E.osc(col_tapa, 0.7), 3)
    E.rrect(c, 100, 250, 220, 140, 10, (250, 244, 228), lw=3)
    c.select_font_face('Anton'); c.set_font_size(56); xb, yb, tw, th, _, _ = c.text_extents(etiqueta)
    c.move_to(210-tw/2-xb, 340); c.set_source_rgb(0.4, 0.2, 0.1); c.show_text(etiqueta)
    return E.a_pil(s)
FRASCO = frasco('MANJAR'); FRASCO_DDL = frasco('DULCE', (60, 100, 170))
def olla(img, x, y, t, cocido):
    d = ImageDraw.Draw(img)
    col = tuple(int(a+(b-a)*cocido) for a, b in zip((246, 242, 232), DDL))
    d.ellipse((x-150, y-40, x+150, y+40), fill=col, outline=(30, 30, 30), width=6)
    d.rounded_rectangle((x-160, y, x+160, y+150), 20, fill=(70, 70, 76), outline=(20, 20, 20), width=6)
    d.ellipse((x-150, y-40, x+150, y+40), outline=(20, 20, 20), width=8)
    for k in range(5):  # burbujas
        a = t*3+k*1.3; bx = x-100+k*50; by = y-10+8*math.sin(a)
        if math.sin(a) > 0.2: d.ellipse((bx-10, by-10, bx+10, by+10), outline=E.osc(col, 0.7) if isinstance(col, tuple) else col, width=3)
    for k in range(3):  # vapor
        yy = y-80-((t*120+k*90) % 260); a = 1-((t*120+k*90) % 260)/260
        d.ellipse((x-60+k*50-30, yy-30, x-60+k*50+30, yy+30), outline=(255, 255, 255), width=int(2+4*a))
CRIADA = T.personaje(piel=(150, 100, 70), pelo=(30, 22, 18), saco=(200, 90, 70), pantalon=(120, 60, 90), vestido=True, delantal=(240, 236, 226), rodete=True, sonrisa=True)
FICHA_A = B.index_card(['Francia, con el', 'cocinero de Napoleón'], w=860, title='OTRA CUNA')
FICHA_B = B.index_card(['Asia,', 'según Balmaceda'], w=860, title='Y OTRA MÁS')

# ---------- cuadros ----------
def frame(t):
    if t < S[1]-0.15:                       # gancho: la carta
        img = base('esc', t, S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 017', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        pega(img, carta(CARTA_TXT, int(max(0, t-0.6)*22)), 520, 1180, 0.9, -4)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('15 AÑOS ANTES', ORO, 130), ('YA LO PEDÍAN', CREMA, 100), ('POR CARTA?', CREMA, 100)]):
            kk = back((t-pt(0, '¿y si')-i*0.45)/0.45)
            if kk > 0: titulo(d, [240, 340, 490, 600][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
        img = img.convert('RGB')
    elif t < S[2]-0.15:                     # la leyenda
        tt = t-S[1]; img = base('coc', tt, S[2]-S[1]); d = ImageDraw.Draw(img)
        titulo(d, 140, 'CAÑUELAS · 1829', 104, CREMA, back(tt/0.4))
        escribe(d, 270, 'la leyenda', anton(70), ORO, S[1]+0.2, t, borde=7)
        tf = pt(1, 'a la criada')+1.6
        cocido = min(1, max(0, (t-tf)/2.5))
        olla(img, 650, 960, t, cocido)
        if t < tf: T.dibuja(img, CRIADA, 330, 1420, 0.7, {'bd': 50+20*math.sin(t*5), 'cabeza': 4})
        else: T.dibuja(img, CRIADA, lerp(330, -300, ease((t-tf)/1.0)), 1420, 0.7, {'bd': -40, 'bi': 40, 'cabeza': -6}, flip=True)
        if cocido > 0.8: sello(img, 'LEYENDA', (t-tf-2.0)/0.6, 540, 560, -8, 110)
    elif t < S[3]-0.15:                     # Balmaceda: 1814
        tt = t-S[2]; img = base('esc', tt, S[3]-S[2], -1).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'SEGÚN DANIEL BALMACEDA', 84, CREMA, back(tt/0.4))
        pega(img, carta(CARTA_TXT), 540, 1080, 1.0+0.03*ease(tt/3), -2)
        tf = pt(2, 'en 1814') if any(x.lower().startswith('en 1814') for _, _, x in FR[2]) else pt(2, 'en mil')
        if t > tf: titulo(d, 300, '1814', 170, ORO, back((t-tf)/0.4))
        tm = pt(2, 'en mil')+1.8
        if t > tm: escribe(d, 500, 'Tomás de Anchorena, por carta', tipo(46), CREMA, tm, t, borde=5)
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # Ducrot: Chile
        tt = t-S[3]; img = base('and', tt, S[4]-S[3]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'SEGÚN VÍCTOR EGO DUCROT', 82, CREMA, back(tt/0.4))
        if t > pt(3, 'nació'): titulo(d, 270, 'NACIÓ EN CHILE', 110, ORO, back((t-pt(3, 'nació'))/0.4))
        if t > pt(3, 'donde'): pega(img, FRASCO, 540, 980, 1.3*min(1.05, back((t-pt(3, 'donde'))/0.5)), 4*math.sin(t*2))
        if t > pt(3, 'y cruzó'): escribe(d, 430, 'y cruzó con el Ejército de los Andes', tipo(44), CREMA, pt(3, 'y cruzó'), t, borde=5)
        img = img.convert('RGB')
    elif t < S[5]-0.15:                     # Francia y Asia
        tt = t-S[4]; img = base('cor', tt, S[5]-S[4]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, '¿Y SI NO ES DE ACÁ?', 104, CREMA, back(tt/0.4))
        ta, tb = S[4]+0.3, pt(4, 'y según')
        if t > ta: pega(img, FICHA_A, 540, 560+(1-min(1, back((t-ta)/0.5)))*-60, 0.95, -3); B.pin(img, 905, 398)
        if t > tb: pega(img, FICHA_B, 540, 980+(1-min(1, back((t-tb)/0.5)))*-60, 0.95, 2); B.pin(img, 905, 790)
        if t > tb+0.4: B.string(img, (905, 398), (905, 790))
        img = img.convert('RGB')
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿vos')
        if t < fin+0.2:
            pega(img, FRASCO_DDL, 540, 1050, 1.1)
            sello(img, 'MUCHAS CUNAS', (tt-0.1)/0.8, 540, 560, -6, 120)
        else: cierre(img, d, t-fin-0.2, '¿DE QUÉ LADO ESTÁS?', 'Fuentes en la descripción')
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
    golpes = [pt(1, 'a la criada')+1.6+2.27, S[5]-0.1+0.27]
    render(frame, TOTAL, CASO, S, 'ddl_animado.mp4', golpes, extra=[(CTA, T_CTA)])
