"""Personajes de recorte (títeres planos) por partes, con pivotes para animar."""
import math
from PIL import Image, ImageDraw
TINTA=(30,26,22)
CW,CH=420,720
MX,MY=160,60
def _canvas(): return Image.new('RGBA',(CW,CH),(0,0,0,0))
def personaje(piel=(232,196,160),pelo=(40,30,24),saco=(40,48,72),ribete=None,pantalon=(220,214,196),
              sombrero=None,barba=None,canas=False,patillas=True,pelo_largo=False,charreteras=False,corbata=(250,248,240),sonrisa=False,mono=False,camisa=None,peinado=False):
    o=dict(outline=TINTA,width=5)
    P={}
    # piernas
    pi=_canvas(); d=ImageDraw.Draw(pi)
    for x in (150,215):
        d.rectangle((x,470,x+55,640),fill=pantalon,**o); d.rounded_rectangle((x-6,630,x+66,690),12,fill=(25,22,20),**o)
    P['piernas']=(pi,(210,470))
    # torso
    to=_canvas(); d=ImageDraw.Draw(to)
    d.polygon([(130,255),(290,255),(305,520),(255,540),(210,500),(165,540),(115,520)],fill=saco,outline=TINTA,width=5)
    if ribete: d.line([(210,262),(210,500)],fill=ribete,width=6)
    for y in range(300,480,45): d.ellipse((222,y,236,y+14),fill=(210,170,60) if ribete else (20,20,20))
    if camisa: d.polygon([(165,255),(255,255),(210,420)],fill=camisa,outline=TINTA,width=4)
    if mono:
        d.polygon([(180,262),(210,276),(180,290)],fill=corbata,outline=TINTA,width=3); d.polygon([(240,262),(210,276),(240,290)],fill=corbata,outline=TINTA,width=3)
        d.ellipse((202,268,218,284),fill=corbata)
    else: d.polygon([(178,250),(242,250),(210,320)],fill=corbata,outline=TINTA,width=4)
    if charreteras:
        for x in (118,262): d.rounded_rectangle((x,245,x+40,268),8,fill=(214,176,64),outline=TINTA,width=3)
    P['torso']=(to,(210,260))
    # brazos (pivote en hombro)
    for lado,x in (('bi',140),('bd',280)):
        b=_canvas(); d=ImageDraw.Draw(b)
        d.rounded_rectangle((x-24,262,x+24,450),20,fill=saco,outline=TINTA,width=5)
        if ribete: d.rectangle((x-24,420,x+24,440),fill=ribete)
        d.ellipse((x-22,440,x+22,484),fill=piel,outline=TINTA,width=4)
        P[lado]=(b,(x,272))
    # cabeza (pivote en cuello)
    c=_canvas(); d=ImageDraw.Draw(c)
    d.rectangle((192,200,228,262),fill=piel,outline=TINTA,width=4)
    pel=(170,170,165) if canas else pelo
    if pelo_largo: d.rounded_rectangle((140,90,280,250),40,fill=pel)
    d.ellipse((148,84,272,232),fill=piel,outline=TINTA,width=5)
    d.chord((144,72,276,180),180,360,fill=pel,outline=TINTA,width=4)
    d.polygon([(150,128),(195,100),(270,124),(272,140),(150,142)],fill=pel)
    if patillas:
        for x in (150,256): d.rectangle((x,135,x+14,190),fill=pel)
    if barba: d.chord((156,150,264,236),0,180,fill=barba if barba!=True else pel,outline=TINTA,width=4)
    d.ellipse((182,150,196,166),fill=TINTA); d.ellipse((224,150,238,166),fill=TINTA)
    d.line((185,140,200,137),fill=TINTA,width=4); d.line((220,137,235,140),fill=TINTA,width=4)
    if sonrisa: d.arc((190,180,230,212),15,165,fill=TINTA,width=5)
    else: d.line((198,200,222,200),fill=TINTA,width=4)
    if peinado:
        for k in range(3): d.arc((160+k*12,86,280-k*4,170),200,330,fill=(90,90,100),width=2)
    d.polygon([(210,160),(204,188),(216,188)],fill=tuple(max(0,v-30) for v in piel))
    if sombrero=='fedora':
        d.polygon([(118,112),(302,112),(290,98),(130,98)],fill=(60,56,58),outline=TINTA)
        d.rounded_rectangle((150,40,270,104),22,fill=(60,56,58),outline=TINTA,width=5)
        d.rectangle((150,84,270,98),fill=(25,22,20))
    if sombrero=='gorra':
        d.chord((146,62,274,150),180,360,fill=(70,70,90),outline=TINTA,width=5)
        d.polygon([(250,106),(300,112),(250,118)],fill=(50,50,60),outline=TINTA)
    if sombrero=='kepi':
        d.rounded_rectangle((158,46,262,110),10,fill=(60,80,60),outline=TINTA,width=5); d.polygon([(150,104),(222,104),(200,122),(150,118)],fill=(25,22,20))
        d.rectangle((158,96,262,104),fill=(190,40,40))
    if sombrero=='bombin':
        d.chord((150,40,270,130),180,360,fill=(30,30,30),outline=TINTA,width=5); d.rounded_rectangle((132,98,288,112),6,fill=(30,30,30),outline=TINTA,width=4)
    if sombrero=='bicornio':
        d.chord((110,58,310,158),180,360,fill=(28,28,34),outline=TINTA,width=5)
        d.rectangle((110,106,310,116),fill=(214,176,64))
        d.ellipse((240,70,262,92),fill=(190,40,40),outline=TINTA,width=3)
    P['cabeza']=(c,(210,240))
    Q={}
    for k,(im,(px,py)) in P.items():
        n=Image.new('RGBA',(CW+2*MX,CH+MY),(0,0,0,0)); n.paste(im,(MX,MY),im); Q[k]=(n,(px+MX,py+MY))
    return Q
def _rot(im,piv,ang):
    if not ang: return im
    return im.rotate(ang,center=piv,resample=Image.BICUBIC)
def dibuja(dst,P,x,y,esc=1.0,ang=None,rot=0,parpadeo=False,flip=False):
    """x,y = pies en el destino. ang: dict de rotaciones por parte (grados, antihorario)."""
    ang=ang or {}
    lienzo=Image.new('RGBA',(CW+2*MX,CH+MY),(0,0,0,0))
    for k in ('bi','piernas','torso','cabeza','bd'):
        im,piv=P[k]; part=_rot(im,piv,ang.get(k,0)); lienzo.alpha_composite(part)
    if parpadeo:
        # tapar ojos con una línea (aprox. según rotación de cabeza 0)
        d=ImageDraw.Draw(lienzo); 
        if not ang.get('cabeza'):
            pass
    if flip: lienzo=lienzo.transpose(Image.FLIP_LEFT_RIGHT)
    if rot:  # acostado/girado: x = centro, y = base
        lienzo=lienzo.rotate(rot,resample=Image.BICUBIC,expand=True); lienzo=lienzo.crop(lienzo.getbbox())
        if esc!=1: lienzo=lienzo.resize((int(lienzo.width*esc),int(lienzo.height*esc)),Image.BICUBIC)
        dst.paste(lienzo,(int(x-lienzo.width/2),int(y-lienzo.height)),lienzo); return
    if esc!=1: lienzo=lienzo.resize((int(lienzo.width*esc),int(lienzo.height*esc)),Image.BICUBIC)
    dst.paste(lienzo,(int(x-lienzo.width/2),int(y-lienzo.height)),lienzo)
MORENO=personaje(piel=(236,204,172),pelo=(34,26,22),saco=(30,36,58),patillas=True)
MANUEL=personaje(piel=(230,196,160),pelo=(70,46,30),saco=(86,62,40),patillas=False)
CAPITAN=personaje(piel=(214,170,130),pelo=(120,90,60),saco=(22,34,70),ribete=(214,176,64),pantalon=(235,232,220),sombrero='bicornio',barba=(110,80,55),patillas=False)
SAAVEDRA=personaje(piel=(226,188,150),saco=(36,52,96),ribete=(190,40,40),canas=True,charreteras=True,pantalon=(235,232,220))

GARDEL=personaje(piel=(236,206,176),pelo=(18,16,16),saco=(24,24,28),camisa=(250,250,248),mono=True,corbata=(18,18,20),sonrisa=True,patillas=False,peinado=True,pantalon=(30,30,34))
DECARO=personaje(piel=(232,198,164),pelo=(40,32,28),saco=(46,44,56),camisa=(248,246,240),mono=True,corbata=(120,30,40),patillas=False,pantalon=(46,44,56))
MOLAR=personaje(piel=(230,194,160),pelo=(60,44,34),saco=(112,108,100),corbata=(150,40,40),sombrero='fedora',sonrisa=True,patillas=False,pantalon=(90,86,80))
CONSUL=personaje(piel=(222,186,150),pelo=(80,70,60),saco=(30,40,60),corbata=(90,120,170),barba=(80,70,60),patillas=False)
def violin(w=150):
    v=Image.new('RGBA',(w,int(w*2.6)),(0,0,0,0)); d=ImageDraw.Draw(v); h=v.height
    d.rectangle((w*0.44,0,w*0.56,h*0.42),fill=(40,26,18),outline=TINTA,width=3)
    d.ellipse((w*0.08,h*0.36,w*0.92,h*0.66),fill=(160,80,30),outline=TINTA,width=4)
    d.ellipse((w*0.0,h*0.58,w*1.0,h*0.98),fill=(160,80,30),outline=TINTA,width=4)
    d.rectangle((w*0.35,h*0.5,w*0.65,h*0.56),fill=(160,80,30))
    for x in (0.3,0.7): d.arc((w*(x-0.08),h*0.55,w*(x+0.08),h*0.7),270,90,fill=TINTA,width=3)
    d.line((w*0.5,h*0.05,w*0.5,h*0.9),fill=(230,220,190),width=2)
    return v

MARINERO=personaje(piel=(220,180,140),pelo=(60,40,30),saco=(150,40,40),corbata=(240,230,210),sombrero='gorra',barba=(60,40,30),patillas=False,pantalon=(200,190,160))
INMIGRANTE=personaje(piel=(232,198,164),pelo=(90,60,40),saco=(110,90,70),corbata=(240,235,220),sombrero='gorra',patillas=False,pantalon=(80,70,60),sonrisa=True)
BELGA1=personaje(piel=(236,206,176),pelo=(150,110,60),saco=(40,50,70),sombrero='bombin',patillas=True,sonrisa=True,pantalon=(60,60,70))
BELGA2=personaje(piel=(230,196,160),pelo=(60,40,30),saco=(90,60,50),sombrero='bombin',barba=(60,40,30),patillas=False,pantalon=(70,60,50))
SOLDADO=personaje(piel=(226,188,150),pelo=(40,30,24),saco=(70,90,66),ribete=(214,176,64),sombrero='kepi',patillas=False,pantalon=(60,76,56))
def paloma(w=160,ala=0.0,mira=1):
    """Paloma plana. ala: 0 plegada .. 1 abierta. mira: 1 derecha, -1 izquierda."""
    im=Image.new('RGBA',(w*2,w*2),(0,0,0,0)); d=ImageDraw.Draw(im); c=w
    G=(150,156,168); G2=(110,116,130)
    d.polygon([(c-w*0.55,c+w*0.05),(c-w*0.95,c-w*0.05),(c-w*0.9,c+w*0.2)],fill=G2,outline=TINTA)   # cola
    d.ellipse((c-w*0.6,c-w*0.25,c+w*0.35,c+w*0.3),fill=G,outline=TINTA,width=4)                       # cuerpo
    d.ellipse((c+w*0.05,c-w*0.55,c+w*0.5,c-w*0.1),fill=G2,outline=TINTA,width=4)                      # cabeza
    d.chord((c+w*0.0,c-w*0.3,c+w*0.35,c+w*0.05),200,360,fill=(90,150,120))                             # cuello tornasol
    d.ellipse((c+w*0.3,c-w*0.42,c+w*0.38,c-w*0.34),fill=(230,120,40),outline=TINTA,width=2)
    d.polygon([(c+w*0.48,c-w*0.36),(c+w*0.66,c-w*0.3),(c+w*0.48,c-w*0.25)],fill=(60,50,50))
    for x in (-0.1,0.1): d.line((c+w*x,c+w*0.28,c+w*x,c+w*0.48),fill=(200,90,90),width=5)
    ay=c-w*0.1-ala*w*0.7
    d.polygon([(c-w*0.4,c-w*0.02),(c+w*0.15,c-w*0.05),(c-w*0.1,ay),(c-w*0.55,ay+w*0.1)],fill=G2,outline=TINTA)
    for k in range(3): d.line((c-w*(0.45-k*0.12),ay+w*0.08,c-w*(0.3-k*0.12),c-w*0.02),fill=(80,80,95),width=2)
    if mira<0: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.crop(im.getbbox())
BELGRANO=personaje(piel=(238,210,182),pelo=(150,100,60),saco=(30,44,90),ribete=(190,40,40),charreteras=True,pantalon=(235,232,220),patillas=True)
RIVADAVIA=personaje(piel=(206,170,140),pelo=(30,24,20),saco=(28,28,32),corbata=(245,243,236),pantalon=(40,38,40),patillas=True)
PATRICIO=personaje(piel=(220,184,150),pelo=(40,30,24),saco=(30,44,90),ribete=(190,40,40),sombrero='kepi',pantalon=(235,232,220),patillas=False)
DORREGO=personaje(piel=(232,200,168),pelo=(40,30,26),saco=(50,40,36),corbata=(245,243,236),pantalon=(70,60,50),patillas=True)
LAVALLE=personaje(piel=(236,206,176),pelo=(170,130,80),saco=(30,44,90),ribete=(214,176,64),charreteras=True,pantalon=(235,232,220),patillas=True,barba=(170,130,80))
DELCARRIL=personaje(piel=(230,200,170),pelo=(60,50,44),saco=(24,24,28),corbata=(245,243,236),pantalon=(30,30,34),patillas=False,canas=False)
TAMBORERO=personaje(piel=(110,72,48),pelo=(20,16,14),saco=(240,236,226),corbata=(190,40,40),pantalon=(60,50,44),patillas=False,sonrisa=True)
BANDONEONISTA=personaje(piel=(232,198,164),pelo=(30,26,22),saco=(28,28,32),camisa=(248,246,240),mono=True,corbata=(18,18,20),pantalon=(28,28,32),patillas=False,peinado=True)
MATOS=personaje(piel=(236,206,176),pelo=(40,32,28),saco=(70,66,90),corbata=(150,40,60),pantalon=(60,58,70),patillas=False,sonrisa=True,peinado=True)
def bandoneon(w=200,abre=0.5):
    b=Image.new('RGBA',(int(w*(1.2+abre)),int(w*0.75)),(0,0,0,0)); d=ImageDraw.Draw(b); h=b.height; W_=b.width
    d.rounded_rectangle((0,0,w*0.35,h-1),10,fill=(30,30,30),outline=TINTA,width=4); d.rounded_rectangle((W_-w*0.35,0,W_-1,h-1),10,fill=(30,30,30),outline=TINTA,width=4)
    x0,x1=w*0.35,W_-w*0.35; n=8
    for k in range(n):
        xa=x0+(x1-x0)*k/n; xb=x0+(x1-x0)*(k+1)/n
        d.polygon([(xa,h*0.1),(xb,h*0.1),(xb,h*0.9),(xa,h*0.9)],fill=(150,30,30) if k%2 else (230,220,200),outline=TINTA)
    for xx in (w*0.08,W_-w*0.27):
        for r in range(3):
            for c in range(2): d.ellipse((xx+c*w*0.1,h*0.2+r*h*0.22,xx+c*w*0.1+w*0.06,h*0.2+r*h*0.22+w*0.06),fill=(230,220,190))
    return b
def tambor(w=170):
    t=Image.new('RGBA',(w,int(w*1.5)),(0,0,0,0)); d=ImageDraw.Draw(t); h=t.height
    d.polygon([(w*0.1,h*0.1),(w*0.9,h*0.1),(w*0.75,h*0.98),(w*0.25,h*0.98)],fill=(150,90,40),outline=TINTA)
    for k in range(5): d.line((w*(0.1+k*0.2),h*0.1,w*(0.25+k*0.125),h*0.98),fill=(90,50,20),width=3)
    d.ellipse((w*0.1,h*0.04,w*0.9,h*0.16),fill=(236,220,190),outline=TINTA,width=4); return t
