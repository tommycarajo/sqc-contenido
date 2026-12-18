"""Títeres v2: ilustración vectorial suave (cairo), con volumen, sombras y detalle.
Misma lógica que titeres.py: personaje(...) devuelve partes con pivote; dibuja(...) las compone con rotaciones."""
import math
import numpy as np
import cairocffi as cairo
from PIL import Image

CW, CH = 600, 1000          # lienzo de cada parte (px)
def _rgb(c): return tuple(v/255 for v in c)
def osc(c, k=0.78): return tuple(int(v*k) for v in c)
def cla(c, k=0.25): return tuple(int(v+(255-v)*k) for v in c)

def _surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH); return s, cairo.Context(s)
def a_pil(s):
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()
    al = a[..., 3:4].astype(np.float32); rgb = a[..., :3].astype(np.float32)
    rgb = np.where(al > 0, rgb*255/np.maximum(al, 1), 0)
    out = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], al[..., 0]]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')

def forma(cx, pts, col, borde=True, lw=4):
    """pts: lista de (x,y) o ('c',x1,y1,x2,y2,x,y) para curvas."""
    cx.new_path(); cx.move_to(*pts[0])
    for p in pts[1:]:
        if p[0] == 'c': cx.curve_to(*p[1:])
        else: cx.line_to(*p)
    cx.close_path(); cx.set_source_rgb(*_rgb(col)); cx.fill_preserve() if borde else cx.fill()
    if borde: cx.set_source_rgb(*_rgb(osc(col, 0.55))); cx.set_line_width(lw); cx.set_line_join(cairo.LINE_JOIN_ROUND); cx.stroke()
def rrect(cx, x, y, w, h, r, col, borde=True, lw=4):
    cx.new_path(); cx.arc(x+w-r, y+r, r, -math.pi/2, 0); cx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    cx.arc(x+r, y+h-r, r, math.pi/2, math.pi); cx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); cx.close_path()
    cx.set_source_rgb(*_rgb(col)); cx.fill_preserve() if borde else cx.fill()
    if borde: cx.set_source_rgb(*_rgb(osc(col, 0.55))); cx.set_line_width(lw); cx.stroke()
def elipse(cx, x, y, rx, ry, col, borde=True, lw=4, alpha=1):
    cx.save(); cx.translate(x, y); cx.scale(rx, ry); cx.new_path(); cx.arc(0, 0, 1, 0, 2*math.pi); cx.restore()
    cx.set_source_rgba(*_rgb(col), alpha); cx.fill_preserve() if borde else cx.fill()
    if borde: cx.set_source_rgb(*_rgb(osc(col, 0.55))); cx.set_line_width(lw); cx.stroke()
def sombra_lado(cx, clip_fn, x0, col, k=0.82):
    """Sombra de volumen: rellena la mitad derecha (desde x0) de la forma con un tono más oscuro."""
    cx.save(); clip_fn(); cx.clip(); cx.rectangle(x0, 0, CW, CH); cx.set_source_rgba(*_rgb(osc(col, k)), 1); cx.fill(); cx.restore()
def sombra_grad(cx, clip_fn, x0, x1, col, k=0.8, a=0.9):
    cx.save(); clip_fn(); cx.clip(); g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgba(0, *_rgb(osc(col, k)), 0); g.add_color_stop_rgba(1, *_rgb(osc(col, k)), a)
    cx.rectangle(0, 0, CW, CH); cx.set_source(g); cx.fill(); cx.restore()
def linea(cx, pts, col, lw=4):
    cx.new_path(); cx.move_to(*pts[0])
    for p in pts[1:]:
        if p[0] == 'c': cx.curve_to(*p[1:])
        else: cx.line_to(*p)
    cx.set_source_rgb(*_rgb(col)); cx.set_line_width(lw); cx.set_line_cap(cairo.LINE_CAP_ROUND); cx.stroke()

def personaje(piel=(236,196,160), pelo=(52,38,30), saco=(48,58,88), pantalon=(70,70,78), camisa=(246,242,232),
              corbata=(150,40,40), zapatos=(40,32,28), peinado='atras', bigote=False, canas=False, entradas=False,
              sombrero=None, gorra_col=(60,70,60), barba=False, lentes=False, campera=False, sonrisa=False, ojos='normal', vestido=False, delantal=None, rodete=False):
    P = {}
    cxo = 300  # eje
    # PIERNAS (pivote cadera)
    s, c = _surf()
    for dx in (-48, 48):
        x = cxo+dx
        forma(c, [(x-34, 600), (x+34, 600), (x+30, 880), (x-30, 880)], pantalon)
        c.save(); c.rectangle(x+6, 600, 40, 290); c.clip(); forma(c, [(x-34, 600), (x+34, 600), (x+30, 880), (x-30, 880)], osc(pantalon, 0.85), borde=False); c.restore()
        forma(c, [(x-38, 872), (x+30, 872), ('c', x+70, 872, x+76, 918, x+60, 922), (x-38, 922)], zapatos)
        elipse(c, x+22, 884, 12, 5, cla(zapatos, 0.35), borde=False)
    if vestido:
        s, c = _surf()
        for dx in (-40, 40):
            rrect(c, cxo+dx-16, 800, 32, 80, 10, piel, lw=3)
            forma(c, [(cxo+dx-30, 872), (cxo+dx+30, 872), ('c', cxo+dx+60, 872, cxo+dx+64, 914, cxo+dx+50, 918), (cxo+dx-30, 918)], zapatos)
        forma(c, [(cxo-96, 600), (cxo+96, 600), ('c', cxo+130, 700, cxo+150, 780, cxo+160, 830), ('c', cxo+60, 850, cxo-60, 850, cxo-160, 830), ('c', cxo-150, 780, cxo-130, 700, cxo-96, 600)], pantalon)
        def fal():
            c.new_path(); c.move_to(cxo-96, 600); c.line_to(cxo+96, 600); c.curve_to(cxo+130, 700, cxo+150, 780, cxo+160, 830)
            c.curve_to(cxo+60, 850, cxo-60, 850, cxo-160, 830); c.curve_to(cxo-150, 780, cxo-130, 700, cxo-96, 600); c.close_path()
        sombra_grad(c, fal, cxo+20, cxo+160, pantalon, 0.8, 0.6)
        if delantal:
            forma(c, [(cxo-70, 600), (cxo+70, 600), (cxo+90, 810), (cxo-90, 810)], delantal, lw=3)
    P['piernas'] = (a_pil(s), (cxo, 600))
    # TORSO (pivote cintura)
    s, c = _surf()
    def tor():
        c.new_path(); c.move_to(cxo-110, 370); c.curve_to(cxo-60, 345, cxo+60, 345, cxo+110, 370)
        c.line_to(cxo+96, 620); c.curve_to(cxo+40, 636, cxo-40, 636, cxo-96, 620); c.close_path()
    tor(); c.set_source_rgb(*_rgb(saco)); c.fill()
    sombra_grad(c, tor, cxo+10, cxo+100, saco, 0.8)
    tor(); c.set_source_rgb(*_rgb(osc(saco, 0.55))); c.set_line_width(4); c.stroke()
    if campera:
        linea(c, [(cxo, 372), (cxo, 620)], osc(saco, 0.6), 4)
        for y in (430, 500, 570): linea(c, [(cxo-6, y), (cxo+6, y)], (200, 200, 200), 3)
        forma(c, [(cxo-70, 355), (cxo, 380), (cxo+70, 355), (cxo+60, 395), (cxo, 400), (cxo-60, 395)], osc(saco, 0.9))
    elif vestido:
        forma(c, [(cxo-40, 356), ('c', cxo-20, 390, cxo+20, 390, cxo+40, 356)], piel, lw=3)
        if delantal: forma(c, [(cxo-60, 470), (cxo+60, 470), (cxo+70, 620), (cxo-70, 620)], delantal, lw=3)
    else:
        forma(c, [(cxo-52, 352), (cxo+52, 352), (cxo, 520)], camisa)
        forma(c, [(cxo-12, 362), (cxo+12, 362), (cxo+16, 480), (cxo, 505), (cxo-16, 480)], corbata, lw=3)
        forma(c, [(cxo-58, 352), (cxo-8, 362), (cxo-30, 470)], osc(saco, 0.9), lw=3)   # solapas
        forma(c, [(cxo+58, 352), (cxo+8, 362), (cxo+30, 470)], osc(saco, 0.75), lw=3)
        for y in (540, 585): elipse(c, cxo+22, y, 7, 7, osc(saco, 0.5), borde=False)
        linea(c, [(cxo-70, 560), (cxo-30, 560)], osc(saco, 0.6), 3)      # bolsillo
    P['torso'] = (a_pil(s), (cxo, 600))
    # BRAZOS (pivote hombro)
    for lado, x in (('bi', cxo-112), ('bd', cxo+112)):
        s, c = _surf()
        col = saco if lado == 'bi' else osc(saco, 0.86)
        forma(c, [(x-30, 372), (x+30, 372), ('c', x+34, 470, x+30, 540, x+26, 600), (x-26, 600), ('c', x-30, 540, x-34, 470, x-30, 372)], col)
        if vestido: pass
        elif not campera: rrect(c, x-27, 585, 54, 22, 8, camisa, lw=3)
        else: rrect(c, x-28, 580, 56, 26, 8, osc(saco, 0.7), lw=3)
        elipse(c, x, 630, 27, 30, piel, lw=3)
        elipse(c, x-12, 620, 8, 10, cla(piel, 0.3), borde=False, alpha=0.6)
        P[lado] = (a_pil(s), (x, 385))
    # CABEZA (pivote cuello)
    s, c = _surf()
    pel = (190, 188, 184) if canas else pelo
    rrect(c, cxo-26, 300, 52, 70, 14, osc(piel, 0.9), lw=3)                   # cuello
    if peinado == 'largo':
        s2, c2 = _surf()
        forma(c2, [(cxo-118, 200), ('c', cxo-130, 120, cxo+130, 120, cxo+118, 200), ('c', cxo+128, 300, cxo+140, 400, cxo+120, 470), (cxo-120, 470), ('c', cxo-140, 400, cxo-128, 300, cxo-118, 200)], pel)
        P['pelo'] = (a_pil(s2), (cxo, 360))
    elipse(c, cxo-108, 222, 18, 26, piel, lw=3); elipse(c, cxo+108, 222, 18, 26, piel, lw=3)   # orejas
    def cara():
        c.new_path(); c.move_to(cxo, 92); c.curve_to(cxo+80, 92, cxo+112, 150, cxo+110, 215)
        c.curve_to(cxo+106, 290, cxo+60, 330, cxo, 332); c.curve_to(cxo-60, 330, cxo-106, 290, cxo-110, 215)
        c.curve_to(cxo-112, 150, cxo-80, 92, cxo, 92); c.close_path()
    cara(); c.set_source_rgb(*_rgb(piel)); c.fill()
    sombra_grad(c, cara, cxo+20, cxo+110, piel, 0.86)
    cara(); c.set_source_rgb(*_rgb(osc(piel, 0.6))); c.set_line_width(4); c.stroke()
    # pelo
    if peinado in ('atras', 'largo', 'raya'):
        top = 108 if entradas else 96
        forma(c, [(cxo-112, 205), ('c', cxo-120, 120, cxo-70, top-26, cxo, top-30), ('c', cxo+76, top-26, cxo+122, 120, cxo+112, 205),
                  ('c', cxo+100, 160, cxo+80, 140, cxo+40, 136), ('c', cxo+10, 130, cxo-40, 128, cxo-80, 150), ('c', cxo-96, 165, cxo-104, 185, cxo-112, 205)], pel)
        linea(c, [(cxo-60, top+2), ('c', cxo-30, top-14, cxo+10, top-14, cxo+40, top-4)], cla(pel, 0.3), 5)
    if rodete: elipse(c, cxo, 82, 46, 40, pel, lw=3)
    if peinado == 'pelado':
        for x in (cxo-112, cxo+96): forma(c, [(x, 160), (x+16, 160), (x+16, 230), (x, 230)], pel, borde=False)
    # ojos
    for dx in (-40, 40):
        elipse(c, cxo+dx, 215, 15, 17 if ojos != 'serio' else 11, (255, 255, 255), lw=3)
        elipse(c, cxo+dx+3, 218, 8, 9 if ojos != 'serio' else 7, (44, 34, 30), borde=False)
        elipse(c, cxo+dx+6, 213, 3, 3, (255, 255, 255), borde=False)
        cej = osc(pel, 0.8) if not canas else (140, 138, 134)
        linea(c, [(cxo+dx-18, 186 - (4 if ojos == 'serio' and dx < 0 else 0)), ('c', cxo+dx-6, 178, cxo+dx+8, 178, cxo+dx+18, 186)], cej, 6)
    if lentes:
        for dx in (-40, 40): elipse(c, cxo+dx, 215, 26, 22, (255, 255, 255), lw=3, alpha=0.15)
        linea(c, [(cxo-14, 213), (cxo+14, 213)], (40, 40, 40), 3)
    linea(c, [(cxo+4, 230), ('c', cxo+16, 255, cxo+14, 262, cxo-2, 264)], osc(piel, 0.62), 4)   # nariz
    elipse(c, cxo-62, 258, 16, 9, (236, 140, 130), borde=False, alpha=0.35); elipse(c, cxo+62, 258, 16, 9, (236, 140, 130), borde=False, alpha=0.35)
    if bigote: forma(c, [(cxo-34, 280), ('c', cxo-10, 266, cxo+10, 266, cxo+34, 280), ('c', cxo+10, 286, cxo-10, 286, cxo-34, 280)], pel if not canas else (150, 148, 144), lw=2)
    if sonrisa: forma(c, [(cxo-26, 290), ('c', cxo-10, 312, cxo+10, 312, cxo+26, 290), ('c', cxo+8, 298, cxo-8, 298, cxo-26, 290)], (160, 60, 60), lw=3)
    else: linea(c, [(cxo-16, 296), ('c', cxo-4, 300, cxo+6, 300, cxo+16, 296)], osc(piel, 0.5), 4)
    if barba: forma(c, [(cxo-104, 240), ('c', cxo-96, 330, cxo-40, 362, cxo, 362), ('c', cxo+40, 362, cxo+96, 330, cxo+104, 240), ('c', cxo+70, 300, cxo+30, 318, cxo, 318), ('c', cxo-30, 318, cxo-70, 300, cxo-104, 240)], pel)
    if sombrero == 'gorra':
        forma(c, [(cxo-108, 160), ('c', cxo-104, 70, cxo+104, 70, cxo+108, 160)], gorra_col); forma(c, [(cxo+60, 150), (cxo+170, 160), (cxo+150, 176), (cxo+60, 168)], osc(gorra_col, 0.8))
    if sombrero == 'fedora':
        forma(c, [(cxo-160, 150), ('c', cxo-80, 130, cxo+80, 130, cxo+160, 150), ('c', cxo+80, 172, cxo-80, 172, cxo-160, 150)], (68, 62, 60))
        forma(c, [(cxo-92, 146), ('c', cxo-90, 50, cxo-40, 36, cxo, 50), ('c', cxo+40, 36, cxo+90, 50, cxo+92, 146)], (68, 62, 60))
        forma(c, [(cxo-92, 124), (cxo+92, 124), (cxo+92, 146), (cxo-92, 146)], (30, 26, 24), lw=2)
    P['cabeza'] = (a_pil(s), (cxo, 360))
    return P

def dibuja(dst, P, x, y, esc=1.0, ang=None, flip=False, sombra=True):
    """x,y = pies (punto entre los zapatos) en dst. ang: {'bd','bi','cabeza','torso'} en grados."""
    ang = ang or {}
    lienzo = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    orden = ['bd', 'pelo', 'piernas', 'torso', 'cabeza', 'bi'] if not flip else ['bi', 'pelo', 'piernas', 'torso', 'cabeza', 'bd']
    orden = [k for k in orden if k in P]
    torso_ang = ang.get('torso', 0)
    for k in orden:
        im, piv = P[k]; a = ang.get('cabeza' if k == 'pelo' else k, 0)
        if k in ('cabeza', 'bd', 'bi') and torso_ang:
            a += torso_ang
        if a: im = im.rotate(a, center=piv, resample=Image.BICUBIC)
        if k in ('cabeza', 'bd', 'bi', 'torso') and torso_ang:
            # rotar alrededor de la cintura (300,600)
            im = im if k == 'torso' else im
        lienzo.alpha_composite(im)
    if flip: lienzo = lienzo.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = int(CW*esc), int(CH*esc)
    li = lienzo.resize((w, h), Image.LANCZOS)
    if sombra:
        sm = Image.new('RGBA', (int(260*esc), int(40*esc)), (0, 0, 0, 0))
        from PIL import ImageDraw, ImageFilter
        ImageDraw.Draw(sm).ellipse((0, 0, sm.width-1, sm.height-1), fill=(0, 0, 0, 70))
        sm = sm.filter(ImageFilter.GaussianBlur(6*esc)); dst.alpha_composite(sm, (int(x-sm.width/2), int(y-sm.height/2))) if dst.mode == 'RGBA' else dst.paste(sm, (int(x-sm.width/2), int(y-sm.height/2)), sm)
    pos = (int(x-300*esc), int(y-922*esc))
    if dst.mode == 'RGBA': dst.alpha_composite(li, pos)
    else: dst.paste(li, pos, li)
