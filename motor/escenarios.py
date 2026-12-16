"""Escenarios ilustrados (cairo) para los Reels animados: cielo, ciudad, fachadas, calle, autos, palmeras.
Todo vectorial, a 1080x1920, con luz y sombras suaves. Las capas se dibujan una vez y se mueven con paralaje."""
import math, random
import cairocffi as cairo
from titeres2 import a_pil, forma, rrect, elipse, linea, osc, cla, _rgb

W, H = 1080, 1920

def lienzo(w=W, h=H):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)

def cielo(c, w, h, arriba=(40, 60, 110), abajo=(250, 170, 110), sol=None):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *_rgb(arriba)); g.add_color_stop_rgb(1, *_rgb(abajo))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    if sol:
        x, y, r = sol; rg = cairo.RadialGradient(x, y, 0, x, y, r*4)
        rg.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.9); rg.add_color_stop_rgba(0.25, 1, 0.8, 0.5, 0.35); rg.add_color_stop_rgba(1, 1, 0.7, 0.4, 0)
        c.rectangle(0, 0, w, h); c.set_source(rg); c.fill()
        elipse(c, x, y, r, r, (255, 236, 190), borde=False)

def nubes(c, w, y0, n=5, col=(255, 220, 200), alpha=0.55, seed=3):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(-100, w); y = y0+rnd.uniform(-80, 80); k = rnd.uniform(0.7, 1.4)
        for dx, dy, r in ((0, 0, 60), (60, -20, 70), (130, 0, 55), (60, 15, 60)):
            elipse(c, x+dx*k, y+dy*k, r*k*1.4, r*k*0.7, col, borde=False, alpha=alpha)

def skyline(c, w, base, col, alto=(120, 320), seed=1, ventanas=None):
    rnd = random.Random(seed); x = -20
    while x < w+20:
        bw = rnd.randint(70, 160); bh = rnd.randint(*alto)
        c.rectangle(x, base-bh, bw, bh+400); c.set_source_rgb(*_rgb(col)); c.fill()
        if rnd.random() < 0.3:  # cúpula o torre
            elipse(c, x+bw/2, base-bh, bw*0.3, bw*0.3, col, borde=False)
        if ventanas:
            for vy in range(int(base-bh+20), int(base), 34):
                for vx in range(int(x+12), int(x+bw-14), 26):
                    if rnd.random() < 0.35: c.rectangle(vx, vy, 10, 14); c.set_source_rgba(*_rgb(ventanas), 0.8); c.fill()
        x += bw+rnd.randint(-10, 10)

def fachada_colonial(c, x, y, w, h, col, pisos=2, balcon=True, cartel=None, puerta=True):
    """Fachada tipo La Habana / Buenos Aires antigua: arcos, persianas, balcones, cornisa. (x,y) = esquina inferior izquierda."""
    top = y-h
    rrect(c, x, top, w, h, 4, col, lw=3)
    g = cairo.LinearGradient(x, 0, x+w, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.16)
    c.rectangle(x, top, w, h); c.set_source(g); c.fill()
    rrect(c, x-12, top-26, w+24, 34, 4, cla(col, 0.3), lw=3)                    # cornisa
    rrect(c, x-6, top+h*0.0+40, w+12, 10, 2, osc(col, 0.85), borde=False)
    nv = max(2, int(w//150)); ph = (h-60)/pisos
    for p in range(pisos):
        fy = top+50+p*ph
        for i in range(nv):
            vx = x+(i+0.5)*w/nv
            if p == pisos-1 and puerta:                                           # arcos de planta baja
                aw, ah = min(110, w/nv*0.7), ph*0.8
                c.new_path(); c.move_to(vx-aw/2, fy+ph); c.line_to(vx-aw/2, fy+ph-ah+aw/2); c.arc(vx, fy+ph-ah+aw/2, aw/2, math.pi, 0); c.line_to(vx+aw/2, fy+ph); c.close_path()
                c.set_source_rgb(*_rgb(osc(col, 0.35))); c.fill_preserve(); c.set_source_rgb(*_rgb(cla(col, 0.4))); c.set_line_width(8); c.stroke()
                lg = cairo.LinearGradient(0, fy+ph-ah, 0, fy+ph); lg.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.0); lg.add_color_stop_rgba(1, 1, 0.8, 0.5, 0.45)
                c.rectangle(vx-aw/2+6, fy+ph-ah+aw/2, aw-12, ah-aw/2); c.set_source(lg); c.fill()
            else:
                vw, vh = min(80, w/nv*0.5), ph*0.62
                rrect(c, vx-vw/2-8, fy+10, vw+16, vh+16, 6, cla(col, 0.45), lw=2)
                rrect(c, vx-vw/2, fy+18, vw, vh, 4, (70, 110, 100), lw=2)        # persiana verde
                for k in range(1, 8): linea(c, [(vx-vw/2+4, fy+18+k*vh/8), (vx+vw/2-4, fy+18+k*vh/8)], (50, 84, 76), 2)
                if balcon:
                    by = fy+18+vh
                    rrect(c, vx-vw/2-20, by, vw+40, 10, 2, (40, 40, 44), borde=False)
                    for k in range(7): linea(c, [(vx-vw/2-16+k*(vw+32)/6, by-46), (vx-vw/2-16+k*(vw+32)/6, by)], (40, 40, 44), 3)
                    linea(c, [(vx-vw/2-20, by-46), (vx+vw/2+20, by-46)], (40, 40, 44), 5)
    if cartel:
        txt, fc = cartel
        c.select_font_face('Anton'); c.set_font_size(54); xb, yb, tw, th, _, _ = c.text_extents(txt)
        rrect(c, x+w/2-tw/2-30, top+60-58, tw+60, 78, 8, (30, 30, 34), lw=3)
        c.move_to(x+w/2-tw/2-xb, top+60); c.set_source_rgb(*_rgb(fc)); c.show_text(txt)

def palmera(c, x, y, h=520, col=(46, 110, 70), seed=0):
    rnd = random.Random(seed); tx = x+30
    c.new_path(); c.move_to(x-14, y); c.curve_to(x-10, y-h*0.5, tx-14, y-h*0.8, tx-8, y-h); c.line_to(tx+8, y-h); c.curve_to(tx, y-h*0.8, x+6, y-h*0.5, x+14, y); c.close_path()
    c.set_source_rgb(0.45, 0.33, 0.24); c.fill()
    for k in range(10): linea(c, [(x-12+k*0.5, y-k*h/10), (x+12+k*3, y-k*h/10-6)], (90, 66, 48), 3)
    for i in range(9):
        a = -math.pi/2+(i-4)*0.42+rnd.uniform(-0.08, 0.08); L = rnd.uniform(170, 240)
        ex, ey = tx+math.cos(a)*L, y-h+math.sin(a)*L*0.55+L*0.35
        mx, my = tx+math.cos(a)*L*0.5, y-h+math.sin(a)*L*0.6-30
        k = col if i % 2 else osc(col, 0.8)
        forma(c, [(tx, y-h), ('c', mx, my-18, mx, my-10, ex, ey), ('c', mx, my+14, mx, my+20, tx, y-h+6)], k, lw=2)

def calle(c, w, y, h=None, vereda=(196, 186, 170), asfalto=(74, 72, 76)):
    h = h or H-y
    c.rectangle(0, y, w, 50); c.set_source_rgb(*_rgb(vereda)); c.fill()
    for xx in range(0, w, 90): linea(c, [(xx, y), (xx-20, y+50)], osc(vereda, 0.85), 2)
    c.rectangle(0, y+50, w, 14); c.set_source_rgb(*_rgb(osc(vereda, 0.7))); c.fill()
    g = cairo.LinearGradient(0, y+64, 0, y+h); g.add_color_stop_rgb(0, *_rgb(asfalto)); g.add_color_stop_rgb(1, *_rgb(osc(asfalto, 0.7)))
    c.rectangle(0, y+64, w, h); c.set_source(g); c.fill()
    for xx in range(-40, w, 220): rrect(c, xx, y+64+(h-64)*0.45, 120, 12, 4, (230, 220, 180), borde=False)

def auto50(c, x, y, col=(200, 60, 60), esc=1.0, flip=False):
    """Auto norteamericano de los 50 (perfil). (x,y)=centro de la base."""
    c.save(); c.translate(x, y); c.scale(-esc if flip else esc, esc)
    elipse(c, 0, 6, 300, 22, (0, 0, 0), borde=False, alpha=0.3)
    forma(c, [(-290, -40), ('c', -290, -95, -250, -110, -170, -112), (-110, -180), ('c', -60, -200, 70, -200, 110, -175), (170, -115), ('c', 250, -112, 290, -95, 292, -60), (292, -30), (-290, -30)], col)
    g = cairo.LinearGradient(0, -200, 0, -30); g.add_color_stop_rgba(0, 1, 1, 1, 0.25); g.add_color_stop_rgba(0.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.25)
    c.new_path(); c.move_to(-290, -40); c.curve_to(-290, -95, -250, -110, -170, -112); c.line_to(-110, -180); c.curve_to(-60, -200, 70, -200, 110, -175); c.line_to(170, -115); c.curve_to(250, -112, 290, -95, 292, -60); c.line_to(292, -30); c.line_to(-290, -30); c.close_path(); c.set_source(g); c.fill()
    forma(c, [(-95, -118), (-70, -170), (-10, -178), (-10, -118)], (170, 210, 230), lw=3)
    forma(c, [(10, -118), (10, -178), (70, -174), (105, -118)], (170, 210, 230), lw=3)
    rrect(c, -292, -62, 584, 14, 6, (225, 225, 230), lw=2)                    # cromado
    rrect(c, 260, -80, 34, 22, 6, (255, 240, 190), lw=2)
    for wx in (-180, 180):
        elipse(c, wx, -30, 58, 58, (30, 30, 32), lw=3); elipse(c, wx, -30, 30, 30, (235, 235, 240), lw=3); elipse(c, wx, -30, 10, 10, (150, 150, 155), borde=False)
    c.restore()

def vineta(img, fuerza=0.35):
    """Oscurece suavemente los bordes (look cinematográfico)."""
    import numpy as np
    from PIL import Image
    w, h = img.size; yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)
    m = (1-fuerza*np.clip(d-0.55, 0, 1)**1.5).astype(np.float32)
    a = np.asarray(img.convert('RGB')).astype(np.float32)*m[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def auto20(c, x, y, col=(28, 28, 32), esc=1.0, flip=False, cartel=None, taxi=False, tiza=None):
    """Auto de los años 10-20 (tipo Ford T / taxi porteño), perfil. (x,y)=centro de la base."""
    c.save(); c.translate(x, y); c.scale(-esc if flip else esc, esc)
    elipse(c, 0, 4, 250, 18, (0, 0, 0), borde=False, alpha=0.3)
    forma(c, [(-230, -60), (-230, -120), (-150, -130), (-120, -130), (-110, -250), (120, -250), (130, -130), (230, -120), (240, -60)], col)
    g = cairo.LinearGradient(0, -250, 0, -60); g.add_color_stop_rgba(0, 1, 1, 1, 0.18); g.add_color_stop_rgba(1, 0, 0, 0, 0.25)
    c.new_path(); c.move_to(-230, -60)
    for p_ in [(-230, -120), (-150, -130), (-120, -130), (-110, -250), (120, -250), (130, -130), (230, -120), (240, -60)]: c.line_to(*p_)
    c.close_path(); c.set_source(g); c.fill()
    rrect(c, -130, -268, 270, 24, 8, osc(col, 0.8), lw=3)                       # techo
    forma(c, [(-95, -140), (-88, -232), (-5, -232), (-5, -140)], (176, 206, 222), lw=3)
    forma(c, [(10, -140), (10, -232), (100, -232), (110, -140)], (176, 206, 222), lw=3)
    rrect(c, 200, -150, 40, 60, 6, (200, 200, 205), lw=2)                         # radiador
    elipse(c, 236, -140, 14, 14, (255, 240, 190), lw=2)                            # farol
    rrect(c, -240, -66, 490, 14, 5, osc(col, 0.6), lw=2)                         # estribo
    if taxi: rrect(c, -30, -300, 60, 32, 6, (240, 200, 40), lw=3)
    for wx in (-150, 160):
        elipse(c, wx, -40, 56, 56, (24, 24, 26), lw=3); elipse(c, wx, -40, 40, 40, (210, 200, 170), lw=2)
        for k in range(10):
            a = k*math.pi/5; linea(c, [(wx, -40), (wx+math.cos(a)*38, -40+math.sin(a)*38)], (120, 100, 80), 3)
        elipse(c, wx, -40, 9, 9, (90, 80, 70), borde=False)
    if cartel:
        txt, fc, bc = cartel
        c.select_font_face('Anton'); c.set_font_size(40); xb, yb, tw, th, _, _ = c.text_extents(txt)
        rrect(c, -tw/2-20, -330, tw+40, 56, 6, bc, lw=3); c.move_to(-tw/2-xb, -288); c.set_source_rgb(*_rgb(fc)); c.show_text(txt)
    c.restore()
    if tiza:  # texto escrito con tiza en la carrocería (no se espeja)
        c.save(); c.select_font_face('Permanent Marker'); c.set_font_size(34*esc); xb, yb, tw, th, _, _ = c.text_extents(tiza)
        c.move_to(x-tw/2-xb, y-82*esc); c.set_source_rgba(0.96, 0.96, 0.92, 0.95); c.show_text(tiza); c.restore()

def colectivo(c, x, y, esc=1.0, col=(196, 40, 44), flip=False):
    """Colectivo porteño sobre chasis de camión, con fileteado. (x,y)=centro de la base."""
    c.save(); c.translate(x, y); c.scale(-esc if flip else esc, esc)
    elipse(c, 0, 4, 360, 22, (0, 0, 0), borde=False, alpha=0.3)
    forma(c, [(-340, -60), (-340, -300), ('c', -340, -330, -320, -340, -290, -340), (200, -340), ('c', 240, -340, 250, -320, 250, -290), (250, -200), (300, -190), ('c', 340, -185, 350, -160, 350, -130), (350, -60)], col)
    g = cairo.LinearGradient(0, -340, 0, -60); g.add_color_stop_rgba(0, 1, 1, 1, 0.2); g.add_color_stop_rgba(0.6, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.25)
    c.new_path(); c.move_to(-340, -60); c.line_to(-340, -300); c.curve_to(-340, -330, -320, -340, -290, -340); c.line_to(200, -340); c.curve_to(240, -340, 250, -320, 250, -290); c.line_to(250, -200); c.line_to(300, -190); c.curve_to(340, -185, 350, -160, 350, -130); c.line_to(350, -60); c.close_path(); c.set_source(g); c.fill()
    rrect(c, -340, -150, 690, 34, 4, (240, 200, 60), lw=2)                       # franja
    for k in range(6): rrect(c, -315+k*88, -310, 70, 110, 8, (176, 206, 222), lw=3)
    forma(c, [(258, -196), (300, -188), (330, -160), (258, -160)], (176, 206, 222), lw=2)   # parabrisas del capot
    # fileteado: volutas, hojas y flores
    for k in range(4):
        fx = -270+k*170
        linea(c, [(fx-50, -100), ('c', fx-30, -130, fx+10, -60, fx+40, -95)], (240, 200, 60), 5)
        linea(c, [(fx+40, -95), ('c', fx+60, -115, fx+70, -80, fx+52, -78)], (240, 200, 60), 4)
        elipse(c, fx-6, -88, 10, 10, (60, 150, 90), lw=2); elipse(c, fx+30, -110, 7, 7, (250, 250, 250), borde=False)
    linea(c, [(-330, -334), (240, -334)], (240, 200, 60), 4)
    rrect(c, -350, -72, 710, 16, 5, osc(col, 0.5), lw=2)
    elipse(c, 336, -150, 14, 14, (255, 240, 190), lw=2)
    for wx in (-230, 230):
        elipse(c, wx, -40, 62, 62, (24, 24, 26), lw=3); elipse(c, wx, -40, 30, 30, (200, 200, 205), lw=2); elipse(c, wx, -40, 10, 10, (90, 90, 95), borde=False)
    c.restore()

def interior_cafe(c, w=W, h=H, pared=(150, 92, 60), piso=(110, 70, 44)):
    """Café porteño de los años 20: boiserie, espejos, lámparas, mostrador, mesitas de mármol."""
    g = cairo.LinearGradient(0, 0, 0, h*0.75); g.add_color_stop_rgb(0, *_rgb(osc(pared, 0.7))); g.add_color_stop_rgb(1, *_rgb(pared))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    for xx in range(-20, w, 270):                                               # espejos con marco
        rrect(c, xx+30, 420, 210, 520, 18, (190, 150, 90), lw=4); rrect(c, xx+46, 436, 178, 488, 12, (180, 196, 200), lw=2)
        lg = cairo.LinearGradient(xx+46, 436, xx+224, 924); lg.add_color_stop_rgba(0, 1, 1, 1, 0.35); lg.add_color_stop_rgba(0.5, 1, 1, 1, 0); lg.add_color_stop_rgba(1, 1, 1, 1, 0.15)
        c.rectangle(xx+46, 436, 178, 488); c.set_source(lg); c.fill()
    c.rectangle(0, 960, w, 300); c.set_source_rgb(*_rgb(osc(pared, 0.6))); c.fill()   # boiserie
    for xx in range(20, w, 180): rrect(c, xx, 990, 150, 240, 8, osc(pared, 0.7), lw=3)
    for xx in (180, 540, 900):                                                   # lámparas
        linea(c, [(xx, 0), (xx, 220)], (40, 30, 24), 4)
        rg = cairo.RadialGradient(xx, 270, 0, xx, 270, 320); rg.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.55); rg.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        c.rectangle(0, 0, w, h); c.set_source(rg); c.fill()
        forma(c, [(xx-60, 270), ('c', xx-50, 210, xx+50, 210, xx+60, 270)], (230, 200, 120)); elipse(c, xx, 272, 22, 12, (255, 244, 200), borde=False)
    c.rectangle(0, 1250, w, h-1250); c.set_source_rgb(*_rgb(piso)); c.fill()
    for i in range(0, w, 90):
        for j in range(1250, h, 90):
            if (i//90+j//90) % 2: c.rectangle(i, j, 90, 90); c.set_source_rgba(1, 1, 1, 0.07); c.fill()
    for xx in (190, 890):                                                        # mesitas de mármol
        elipse(c, xx, 1420, 140, 34, (236, 234, 228), lw=3); rrect(c, xx-12, 1420, 24, 200, 6, (60, 50, 40), lw=2)
        rrect(c, xx-60, 1612, 120, 16, 6, (60, 50, 40), lw=2)
        rrect(c, xx-30, 1370, 40, 46, 8, (250, 250, 250), lw=2); elipse(c, xx-10, 1372, 18, 6, (110, 70, 40), borde=False)
