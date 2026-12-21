import sys, math, random
sys.path.insert(0, '/home/claude/sqc-contenido/motor'); sys.path.insert(0, '/home/claude/reel/radio')
import anim_base; anim_base.TEMPO = 1.35
anim_base.REEMPLAZOS = [('Caso veintidós', 'Caso 22'), ('siglo diecinueve', 'siglo XIX')]
from anim_base import *
import escenarios as E, titeres2 as T
import bb_base as B; B.F = '/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
CASO = '/home/claude/sqc-contenido/casos/022-vitel-tone'
S, D, FR = tiempos(CASO); CTA, CTD = cta(CASO); T_CTA = S[-1]+D[-1]+0.25; TOTAL = T_CTA+CTD+1.3
def pt(i, pre):
    for a, b, x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
CREMA = (255, 240, 206); ORO = (250, 210, 80); BW = 1180

def fuente_vitel(c, x, y, k=1.0, atun=True):
    E.elipse(c, x, y, 260*k, 90*k, (250, 250, 250), lw=4); E.elipse(c, x, y, 220*k, 70*k, (236, 236, 240), lw=2)
    for i in range(6):
        sx = x-170*k+i*68*k; E.elipse(c, sx, y-4*k, 44*k, 30*k, (190, 120, 110), lw=2)
    sal = (236, 220, 180) if atun else (240, 232, 214)
    c.new_path(); c.move_to(x-200*k, y-10*k)
    for i in range(11): c.line_to(x-200*k+i*40*k, y-16*k+10*k*math.sin(i*1.7))
    c.line_to(x+200*k, y+20*k); c.line_to(x-200*k, y+20*k); c.close_path(); c.set_source_rgb(*E._rgb(sal)); c.fill()
    for i in range(8): E.elipse(c, x-150*k+i*42*k, y-6*k+6*k*math.sin(i), 7*k, 7*k, (90, 120, 60), borde=False)   # alcaparras
def lata(c, x, y, k=1.0):
    E.elipse(c, x, y+60*k, 90*k, 26*k, (160, 160, 170), lw=3); E.rrect(c, x-90*k, y-60*k, 180*k, 120*k, 4, (60, 110, 170), lw=3)
    E.elipse(c, x, y-60*k, 90*k, 26*k, (200, 200, 210), lw=3)
    c.select_font_face('Anton'); c.set_font_size(48*k); xb, yb, tw, th, _, _ = c.text_extents('ATÚN')
    c.move_to(x-tw/2-xb, y+18*k); c.set_source_rgb(1, 1, 1); c.show_text('ATÚN')
def fondo_patio():
    s, c = E.lienzo(BW, H)
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, 0.06, 0.08, 0.20); g.add_color_stop_rgb(1, 0.22, 0.20, 0.36)
    c.rectangle(0, 0, BW, H); c.set_source(g); c.fill()
    rnd = random.Random(4)
    for _ in range(60): E.elipse(c, rnd.uniform(0, BW), rnd.uniform(0, 700), 2, 2, (255, 255, 230), borde=False)
    E.rrect(c, -20, 700, BW+40, 500, 0, (190, 120, 90), lw=0)                   # pared de ladrillo
    for y in range(700, 1200, 40):
        for x in range(-20+(30 if (y//40) % 2 else 0), BW, 80): E.rrect(c, x, y, 76, 36, 3, (176, 104, 76), lw=1)
    for k in range(12):                                                         # guirnalda de luces
        x = 40+k*100; y = 640+40*math.sin(k*0.8)
        rg = cairo.RadialGradient(x, y, 0, x, y, 60); rg.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.7); rg.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.rectangle(x-60, y-60, 120, 120); c.set_source(rg); c.fill(); E.elipse(c, x, y, 12, 16, (255, 236, 160), lw=2)
    c.rectangle(0, 1200, BW, H-1200); c.set_source_rgb(0.30, 0.24, 0.22); c.fill()
    E.rrect(c, 60, 1180, BW-120, 80, 10, (240, 236, 226), lw=4)                 # mesa con mantel
    E.forma(c, [(60, 1250), (BW-60, 1250), (BW-40, 1500), (40, 1500)], (190, 40, 40), lw=3)
    fuente_vitel(c, 420, 1190, 0.8)
    E.rrect(c, 800, 1060, 70, 150, 10, (60, 120, 60), lw=3); E.rrect(c, 820, 1010, 30, 60, 6, (220, 190, 70), lw=2)   # sidra
    E.forma(c, [(940, 1200), ('c', 920, 1080, 1080, 1080, 1060, 1200)], (210, 160, 90), lw=3)   # pan dulce
    return E.a_pil(s).convert('RGB')
def fondo_alpes():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1200, (110, 170, 230), (240, 236, 226)); E.nubes(c, BW, 300, 4, (255, 255, 255), 0.7, seed=8)
    rnd = random.Random(1); x = -100; pts = [(-100, 900)]
    while x < BW+100: x += rnd.randint(120, 220); pts.append((x, 900-rnd.randint(180, 420))); x += rnd.randint(80, 160); pts.append((x, 900-rnd.randint(40, 160)))
    pts += [(BW+100, 1300), (-100, 1300)]; E.forma(c, pts, (140, 150, 180), lw=3)
    for i in range(1, len(pts)-3, 2):
        px, py = pts[i]; E.forma(c, [(px, py), (px+50, py+70), (px+20, py+60), (px, py+90), (px-25, py+60), (px-50, py+70)], (250, 250, 255), lw=2)
    c.rectangle(0, 1000, BW, 300); c.set_source_rgb(0.46, 0.60, 0.36); c.fill()
    for k in range(8): E.linea(c, [(0, 1010+k*36), ('c', 400, 990+k*36, 800, 1030+k*36, BW, 1010+k*36)], (80, 120, 60), 3)   # viñedos
    E.skyline(c, BW, 1060, (200, 170, 140), (40, 140), seed=5)
    c.rectangle(0, 1300, BW, H-1300); c.set_source_rgb(0.40, 0.30, 0.22); c.fill()
    E.rrect(c, 120, 1280, 940, 60, 10, (130, 90, 60), lw=4)
    return E.a_pil(s).convert('RGB')
def fondo_puerto():
    s, c = E.lienzo(BW, H)
    E.cielo(c, BW, 1000, (150, 180, 210), (240, 230, 210)); E.nubes(c, BW, 300, 5, (255, 255, 255), 0.6, seed=2)
    g = cairo.LinearGradient(0, 900, 0, 1200); g.add_color_stop_rgb(0, 0.40, 0.46, 0.50); g.add_color_stop_rgb(1, 0.30, 0.36, 0.40)
    c.rectangle(0, 900, BW, 300); c.set_source(g); c.fill()
    E.forma(c, [(150, 980), (1050, 980), (980, 1120), (220, 1120)], (40, 40, 50), lw=4)   # barco
    E.rrect(c, 300, 880, 560, 100, 6, (240, 240, 236), lw=4)
    for x in (420, 600, 780):
        E.rrect(c, x-30, 700, 60, 180, 6, (200, 60, 50), lw=4); E.rrect(c, x-30, 700, 60, 30, 4, (40, 40, 40), lw=2)
        for k in range(3): E.elipse(c, x+20+k*30, 660-k*50, 30+k*10, 22+k*8, (200, 200, 200), borde=False, alpha=0.6)
    for x in range(340, 840, 50): E.elipse(c, x, 930, 12, 12, (150, 200, 230), lw=2)
    c.rectangle(0, 1200, BW, H-1200); c.set_source_rgb(0.56, 0.50, 0.44); c.fill()   # muelle
    for x in range(0, BW, 120): E.linea(c, [(x, 1200), (x, H)], (120, 100, 80), 3)
    return E.a_pil(s).convert('RGB')
def fondo_corcho(): return B.cork().convert('RGB').crop((300, 600, 300+BW*2, 600+H*2)).resize((BW, H))
BG = {'pat': fondo_patio(), 'alp': fondo_alpes(), 'pue': fondo_puerto(), 'cor': fondo_corcho()}
def base(k, tt, dur, dir=1, blur=0):
    p = ease(tt/max(dur, 0.1)) if dur else 0
    off = int(50+dir*50*(2*p-1)); im = BG[k].crop((off, 0, off+W, H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def titulo(d, y, txt, size, col=CREMA, k=1.0):
    if k > 0.02: centro(d, y, txt, anton(int(size*min(k, 1.25))), col, borde=max(2, int(9*min(k, 1))))
def capa(fn):
    s, c = E.lienzo(W, H); fn(c); return E.a_pil(s)
FICHAS = [B.index_card(['"tonné" = atunado'], w=860, title='OTRA VERSIÓN'), B.index_card(['¿Piamonte, Milán', 'o Francia?'], w=860, title='EL LUGAR')]
INMIG = [T.personaje(saco=(90, 70, 60), sombrero='gorra', gorra_col=(60, 60, 70), pantalon=(60, 56, 50), bigote=True),
         T.personaje(saco=(120, 60, 70), pantalon=(60, 50, 60), vestido=True, delantal=(230, 220, 200), rodete=True, sonrisa=True),
         T.personaje(saco=(50, 60, 80), sombrero='fedora', pantalon=(50, 50, 60), sonrisa=True)]
def valija(d, x, y): d.rounded_rectangle((x-50, y-70, x+50, y), 8, fill=(140, 90, 50), outline=(60, 40, 20), width=4); d.rectangle((x-14, y-84, x+14, y-70), outline=(60, 40, 20), width=4)

def frame(t):
    if t < S[1]-0.15:                       # gancho: mesa navideña
        img = base('pat', t, S[1]); d = ImageDraw.Draw(img)
        d.text((80, 140), 'CASO N.º 022', font=mono(46), fill=CREMA, stroke_width=4, stroke_fill=TINTA)
        for i, (tx, col, sz) in enumerate([('¿Y SI TE DIJERA QUE', CREMA, 84), ('EL VITEL TONÉ', ORO, 140), ('NO LLEVABA', CREMA, 110), ('ATÚN?', CREMA, 150)]):
            kk = back((t-pt(0, '¿y si')-i*0.4)/0.45)
            if kk > 0: titulo(d, [230, 330, 500, 620][i]+(1-min(kk, 1))*30, tx, sz, col, kk)
    elif t < S[2]-0.15:                     # Turín: tanné
        tt = t-S[2-1]; img = base('alp', tt, S[2]-S[1]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'SEGÚN TURISMO DE TURÍN', 92, CREMA, back(tt/0.4))
        img.alpha_composite(capa(lambda c: fuente_vitel(c, 540, 1300, 1.0, atun=False)))
        if t > pt(2-1, 'tonné') or tt > 1.5:
            k = back((tt-1.2)/0.5)
            if k > 0: centro(d, 300, 'TONNÉ = TANNÉ', anton(int(110*min(k, 1.2))), ORO, borde=8); centro(d, 460, '(curtido, en francés)', tipo(50), CREMA, borde=5)
        ta = pt(1, 'el atún')
        if t > ta:
            yy = lerp(-200, 900, ease((t-ta)/0.8))
            img.alpha_composite(capa(lambda c: lata(c, 760, yy, 1.1)))
            if t > ta+0.8: centro(d, 1080, 'fines del siglo XIX', tipo(48), CREMA, borde=5)
        img = img.convert('RGB')
    elif t < S[3]-0.15:                     # otras versiones
        tt = t-S[2]; img = base('cor', tt, S[3]-S[2]).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'PERO OTROS DICEN...', 104, CREMA, back(tt/0.4))
        tps = [S[2]+0.3, pt(2, 'y hasta')]
        for i, f in enumerate(FICHAS):
            if t > tps[i]: pega(img, f, 540, 560+i*460+(1-min(1, back((t-tps[i])/0.5)))*-60, 0.95, (-3, 2)[i]); B.pin(img, 905, 410+i*460)
        img = img.convert('RGB')
    elif t < S[4]-0.15:                     # inmigrantes y calor
        tt = t-S[3]; tc = pt(3, 'porque') if any(x.lower().startswith('porque') for _, _, x in FR[3]) else S[3]+(S[4]-S[3])*0.55
        if t < tc:
            img = base('pue', tt, tc-S[3]); d = ImageDraw.Draw(img)
            titulo(d, 140, 'LLEGÓ CON LOS INMIGRANTES', 84, CREMA, back(tt/0.4))
            for i, P in enumerate(INMIG):
                x = lerp(-200, 220+i*300, ease((tt-i*0.3)/1.2))
                T.dibuja(img, P, x, 1520, 0.56, {'bd': 10, 'bi': -10+8*math.sin(t*6+i), 'cabeza': 4*math.sin(t*3+i)}, flip=(i == 2))
                valija(d, x+70, 1520)
        else:
            img = base('pat', t-tc, S[4]-tc, -1); d = ImageDraw.Draw(img)
            titulo(d, 140, 'DICIEMBRE = CALOR', 120, ORO, back((t-tc)/0.4))
            centro(d, 315, 'se come frío', tipo(56), CREMA, borde=5)
            sol = 1+0.05*math.sin(t*4); d.ellipse((540-110*sol, 520-110*sol, 540+110*sol, 520+110*sol), fill=(255, 210, 80), outline=(230, 150, 40), width=8)
    elif t < S[5]-0.15:                     # en Italia, cada vez menos
        tt = t-S[4]; img = base('alp', tt, S[5]-S[4], -1).convert('RGBA'); d = ImageDraw.Draw(img)
        titulo(d, 140, 'MIENTRAS TANTO, EN ITALIA', 86, CREMA, back(tt/0.4))
        k = min(1, ease(tt/1.4))
        pts = [(220, 560), (380, 620), (540, 720), (700, 800), (860, 920)]
        n = 1+int(k*4)
        for i in range(n-1): d.line(pts[i]+pts[i+1], fill=(220, 40, 40), width=18)
        if n == 5: d.polygon([(860, 980), (800, 900), (920, 880)], fill=(220, 40, 40))
        centro(d, 1000, 'cada vez se come menos', tipo(50), CREMA, borde=5)
        img.alpha_composite(capa(lambda c: fuente_vitel(c, 540, 1300, 0.9)))
        img = img.convert('RGB')
    else:
        img = papel(); d = ImageDraw.Draw(img)
        tt = t-S[5]; fin = pt(5, '¿en tu')
        if t < fin+0.2:
            s, c = E.lienzo(W, H); fuente_vitel(c, 540, 1150, 1.4); cp = E.a_pil(s); img.paste(cp, (0, 0), cp)
            sello(img, 'MÁS VERSIONES QUE RECETAS', (tt-0.1)/0.8, 540, 560, -6, 78)
        else: cierre(img, d, t-fin-0.2, '¿CON MAYONESA?', 'Fuentes en la descripción')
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
    render(frame, TOTAL, CASO, S, 'vitel_animado.mp4', golpes, extra=[(CTA, T_CTA)])
