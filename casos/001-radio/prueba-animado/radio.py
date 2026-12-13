import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.1
anim_base.REEMPLAZOS=[('El veintisiete de agosto de mil novecientos veinte','El 27 de agosto de 1920'),('mil novecientos diecinueve','1919'),('mil novecientos veinte','1920'),('ka de ka a','KDKA'),('Caso uno','Caso 1')]
from anim_base import *
from titeres import personaje, dibuja
from PIL import Image, ImageDraw, ImageOps
CASO='/home/claude/sqc-contenido/casos/001-radio'
S,D,FR=tiempos(CASO); TOTAL=S[-1]+D[-1]+1.4
def pt(i,pre): return S[i]+next(a for a,b,x in FR[i] if x.startswith(pre))
BASE=papel()
JOV=[personaje(piel=(236,206,176),pelo=c,saco=s_,corbata=k,patillas=False,sonrisa=True,pantalon=p) for c,s_,k,p in [((40,30,24),(40,44,60),(150,40,40),(50,50,60)),((90,60,40),(80,70,60),(40,60,120),(70,64,56)),((30,26,22),(30,30,34),(200,170,60),(40,40,44)),((120,80,50),(60,70,90),(140,40,60),(60,64,80))]]
def sepia(path,w):
    im=ImageOps.autocontrast(Image.open(path).convert('L'),1)
    s=Image.merge('RGB',[im.point(lambda v:int(v*0.95+20)),im.point(lambda v:int(v*0.85+14)),im.point(lambda v:int(v*0.68+8))])
    s=s.resize((w,int(w*s.height/s.width)),Image.LANCZOS); return ImageOps.expand(s,border=16,fill=(248,244,234)).convert('RGBA')
FOTO_LOCOS=sepia(CASO+'/imagenes/locos.jpg',560); FOTO_MELBA=sepia(CASO+'/imagenes/melba.jpg',300)
def antena(d,x,y,h=360):
    d.line((x,y,x,y-h),fill=TINTA,width=10); d.line((x-60,y-h+40,x+60,y-h+40),fill=TINTA,width=6)
    for k in (-1,1): d.line((x,y-h,x+k*80,y),fill=(110,100,90),width=3)
def ondas(d,x,y,t,n=4,col=ROJO,r0=40,paso=70):
    for k in range(n):
        r=r0+((t*90+k*paso)%(n*paso))
        a=max(0,1-r/(r0+n*paso)); w=max(2,int(8*a))
        if w>2: d.arc((x-r,y-r,x+r,y+r),200,340,fill=col,width=w)
def coliseo(d,x,y):
    d.rectangle((x,y,x+620,y+620),fill=(226,206,170),outline=TINTA,width=6)
    d.rectangle((x-20,y-30,x+640,y),fill=(200,180,140),outline=TINTA,width=5)
    for c in range(4):
        cx=x+70+c*150; d.rectangle((cx,y+120,cx+60,y+560),fill=(240,228,200),outline=TINTA,width=4)
    for c in range(3):
        cx=x+145+c*150; d.rounded_rectangle((cx,y+380,cx+70,y+560),30,fill=(110,70,40),outline=TINTA,width=4)
    d.text((x+170,y+40),'TEATRO COLISEO',font=anton(54),fill=TINTA)
def radio_casa(d,x,y,t):
    d.rectangle((x,y,x+150,y+130),fill=(160,110,70),outline=TINTA,width=5); d.ellipse((x+20,y+20,x+90,y+90),fill=(220,200,160),outline=TINTA,width=3)
    d.rectangle((x+100,y+30,x+130,y+60),fill=(60,50,40)); d.line((x+75,y,x+75,y-60),fill=TINTA,width=4)
    ondas(d,x+75,y-60,t,3,(60,100,160),20,40)
def bandera(w,colores,vertical=False):
    h=int(w*0.66); b=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(b); n=len(colores)
    for i,c in enumerate(colores):
        if vertical: d.rectangle((i*w/n,0,(i+1)*w/n,h),fill=c)
        else: d.rectangle((0,i*h/n,w,(i+1)*h/n),fill=c)
    d.rectangle((0,0,w-1,h-1),outline=TINTA,width=4); return b
NL=bandera(150,[(174,28,40),(250,250,250),(33,70,139)]); AR=bandera(150,[(117,170,219),(250,250,250),(117,170,219)])
UK=Image.new('RGBA',(150,99),(1,33,105,255)); dd=ImageDraw.Draw(UK)
for a in ((0,0,150,99),(0,99,150,0)): dd.line(a,fill='white',width=18); dd.line(a,fill=(200,16,46),width=6)
dd.rectangle((60,0,90,99),fill='white'); dd.rectangle((0,35,150,64),fill='white'); dd.rectangle((66,0,84,99),fill=(200,16,46)); dd.rectangle((0,41,150,58),fill=(200,16,46)); dd.rectangle((0,0,149,98),outline=TINTA,width=4)
US=Image.new('RGBA',(150,99),(250,250,250,255)); dd=ImageDraw.Draw(US)
for i in range(7): dd.rectangle((0,i*99/6.5,150,i*99/6.5+99/13),fill=(178,34,52))
dd.rectangle((0,0,64,53),fill=(60,59,110)); dd.rectangle((0,0,149,98),outline=TINTA,width=4)
HITOS=[(0.0,'NOV 1919','La Haya',NL),(0.33,'JUN 1920','Inglaterra',UK),(0.66,'AGO 1920','Buenos Aires',AR),(1.0,'NOV 1920','EE. UU. (KDKA)',US)]
def linea(img,d,t,visibles,resalta=None):
    x0,x1,y=130,950,780
    d.line((x0,y,x1,y),fill=TINTA,width=8)
    for i,(p,fecha,lugar,fl) in enumerate(HITOS):
        t0=visibles[i]
        if t0 is None or t<t0: continue
        k=back((t-t0)/0.45); cx=x0+(x1-x0)*p
        d.ellipse((cx-22*k,y-22*k,cx+22*k,y+22*k),fill=ROJO if i==2 else TINTA)
        pega(img,fl,cx,y-150,0.9*k)
        centro(d,y+40,fecha,anton(46*min(1,k)),ROJO if i==2 else TINTA,x=cx)
        for j,l in enumerate(lugar.split(' (')): centro(d,y+110+j*44,l if j==0 else '('+l,tipo(34),TINTA,x=cx)
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[1]-0.15:
        d.text((80,170),'CASO N.º 001',font=mono(44),fill=ROJO)
        antena(d,540,1350,420); ondas(d,540,930,t,5,ROJO,60,80)
        for i,(tx,col,sz) in enumerate([('¿LA PRIMERA RADIO',TINTA,112),('DEL MUNDO FUE',TINTA,112),('ARGENTINA?',ROJO,160)]):
            kk=back((t-pt(0,'¿la primera')-i*0.3)/0.45)
            if kk>0: centro(d,300+i*140+(1-kk)*40,tx,anton(sz),col)
    elif t<S[2]-0.15:
        tt=t-S[1]
        centro(d,150,'27 DE AGOSTO DE 1920',anton(84*back(tt/0.4)),TINTA)
        coliseo(d,230,820); antena(d,760,820,300)
        kj=ease((t-pt(1,'cuatro'))/0.8)
        if kj>0:
            for i,P in enumerate(JOV): dibuja(img,P,lerp(-200,300+i*120,kj),820,0.42,{'bd':30*math.sin(t*3+i)})
        if t>pt(1,'Parsifal'):
            ondas(d,760,520,t,5,ROJO,40,70)
            for k in range(3):
                ph_=(t*0.7+k/3)%1; x=760+lerp(0,260,ph_); y=520-ph_*200
                d.ellipse((x-12,y-12,x+12,y+12),fill=TINTA); d.line((x+10,y,x+10,y-55),fill=TINTA,width=5)
            escribe(d,260,'la ópera Parsifal',tipo(56),ROJO,pt(1,'Parsifal'),t)
        radio_casa(d,60,1300,t) if t>pt(1,'desde') else None
    elif t<S[3]-0.15:
        tt=t-S[2]
        if t<pt(2,'Pero'):
            pega(img,FOTO_LOCOS,540,640,back(tt/0.5),-3)
            for i,tx in enumerate(['LOS LOCOS','DE LA AZOTEA']):
                kk=back((tt-0.3-i*0.3)/0.45)
                if kk>0: centro(d,1040+i*130,tx,anton(120*kk),TINTA)
            centro(d,960,'(foto de la época)',tipo(30),TINTA)
        else:
            pega(img,FOTO_LOCOS,540,700,0.8,-3)
            sello(img,'NO ERAN LOS PRIMEROS',(t-pt(2,'Pero'))/0.7,540,1150,-6,90)
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,170,'ANTES QUE BUENOS AIRES',anton(80*back(tt/0.4)),TINTA)
        linea(img,d,t,[pt(3,'En Holanda')+0.3,pt(3,'y en junio'),None,None])
        if t>pt(3,'la soprano')-0.2:
            pega(img,FOTO_MELBA,540,1190,1.0*back((t-pt(3,'la soprano')+0.2)/0.4),3)
            centro(d,1520,'Nellie Melba',tipo(40),TINTA) if False else None
    elif t<S[5]-0.15:
        tt=t-S[4]
        centro(d,170,'PERO ANTES QUE EE. UU.',anton(80*back(tt/0.4)),TINTA)
        linea(img,d,t,[S[4]-5,S[4]-5,S[4]+0.3,pt(4,'fue anterior')+0.4])
        if t>pt(4,'fue anterior')+0.9:
            escribe(d,1100,'según el investigador',tipo(40),TINTA,S[4]+0.2,t)
            escribe(d,1160,'Oscar Bosetti',anton(64),TINTA,S[4]+0.7,t)
        if t>pt(4,'Y siguieron'): escribe(d,1300,'y siguieron transmitiendo',tipo(44),ROJO,pt(4,'Y siguieron'),t)
    elif t<S[6]-0.15:
        tt=t-S[5]
        sello(img,'VERSIÓN DISCUTIDA',(tt-0.1)/0.8,540,380,-6,105)
        if t>pt(5,'La primera'): centro(d,700,'¿LA PRIMERA DEL MUNDO?',anton(78),TINTA)
        if t>pt(5,'no.'): centro(d,800,'NO',anton(130*back((t-pt(5,'no.'))/0.4)),ROJO)
        if t>pt(5,'Una de'): centro(d,1000,'¿UNA DE LAS PIONERAS?',anton(78),TINTA)
        if t>pt(5,'sí.'): centro(d,1100,'SÍ',anton(130*back((t-pt(5,'sí.'))/0.4)),(40,120,60))
    else:
        cierre(img,d,t-S[6],'¿VOS LO SABÍAS?','Fuentes en la descripción')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); print([round(s,2) for s in S],round(TOTAL,1)); sys.exit()
    golpes=[pt(2,'Pero')+0.27,S[5]-0.1+0.27]
    render(frame,TOTAL,CASO,S,'radio_animado.mp4',golpes)
