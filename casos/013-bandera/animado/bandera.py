import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.12
anim_base.REEMPLAZOS=[('Caso trece','Caso 13'),('Carlos Tercero','Carlos III')]
from anim_base import *
from titeres import BELGRANO, RIVADAVIA, PATRICIO, dibuja
from PIL import Image, ImageDraw
CASO='/home/claude/sqc-contenido/casos/013-bandera'
S,D,FR=tiempos(CASO); TOTAL=S[-1]+D[-1]+1.6
def pt(i,pre): return S[i]+next(a for a,b,x in FR[i] if x.startswith(pre))
BASE=papel(); BL=(250,250,246)
def bandera(img,d,x,y,w,t,k=1.0,colores=True,onda=True,asta=500):
    """bandera flameando: franjas horizontales que se pintan con k (0..1)."""
    h=int(w*0.62); fr=h/3
    for i in range(3):
        col=CEL if (i!=1 and colores) else BL
        pts_top=[]; pts_bot=[]
        for xx in range(0,int(w*k)+1,10):
            dy=(10*math.sin(xx/60-t*4)*(xx/w)) if onda else 0
            pts_top.append((x+xx,y+i*fr+dy)); pts_bot.append((x+xx,y+(i+1)*fr+dy))
        if len(pts_top)>1: d.polygon(pts_top+pts_bot[::-1],fill=col)
    d.line((x,y-10,x,y+h+asta),fill=(90,60,40),width=12)
def cielo(d,y0=300):
    d.rectangle((140,y0,940,y0+420),fill=(150,195,230),outline=TINTA,width=5)
    for cx,cy in ((300,y0+120),(620,y0+200),(820,y0+100)):
        for dx,r in ((-40,40),(0,55),(45,42)): d.ellipse((cx+dx-r,cy-r,cx+dx+r,cy+r),fill=BL)
def carta(lines,w=640):
    c=Image.new('RGBA',(w,int(w*0.9)),(0,0,0,0)); d=ImageDraw.Draw(c); h=c.height
    d.rectangle((0,0,w-1,h-1),fill=(244,236,214),outline=TINTA,width=4)
    for j,l in enumerate(lines): d.text((40,40+j*62),l,font=tipo(38),fill=TINTA)
    return c
CARTA=carta(['Belgrano a Rivadavia:','','«esos colores','que usaban otros','regimientos»','(cita según Balmaceda)'])
def cinta(w=230):
    c=Image.new('RGBA',(w,int(w*1.6)),(0,0,0,0)); d=ImageDraw.Draw(c); h=c.height
    for i,col in enumerate([CEL,BL,CEL]): d.rectangle((i*w/3,0,(i+1)*w/3,h*0.62),fill=col)
    d.rectangle((0,0,w-1,h*0.62),outline=TINTA,width=3)
    d.polygon([(w/2,h*0.6),(w*0.15,h*0.8),(w/2,h*0.98),(w*0.85,h*0.8)],fill=(220,190,90),outline=TINTA)
    d.ellipse((w*0.37,h*0.7,w*0.63,h*0.88),fill=(250,250,246),outline=TINTA,width=3); return c
CINTA=cinta()
def escarapela(d,x,y,r=40):
    d.ellipse((x-r,y-r,x+r,y+r),fill=CEL,outline=TINTA,width=3); d.ellipse((x-r*0.62,y-r*0.62,x+r*0.62,y+r*0.62),fill=BL); d.ellipse((x-r*0.3,y-r*0.3,x+r*0.3,y+r*0.3),fill=CEL)
def burbuja(d,x,y,txt,f):
    w=d.textlength(txt,font=f)+60; d.rounded_rectangle((x-w/2,y,x+w/2,y+110),40,fill=(255,255,255),outline=TINTA,width=5)
    d.polygon([(x+30,y+105),(x+80,y+170),(x+70,y+105)],fill=(255,255,255),outline=TINTA); d.line((x+32,y+107,x+68,y+107),fill=(255,255,255),width=8)
    d.text((x-w/2+30,y+20),txt,font=f,fill=TINTA)
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[1]-0.15:
        d.text((80,170),'CASO N.º 013',font=mono(44),fill=ROJO)
        bandera(img,d,250,640,560,t,ease((t-0.2)/1.4))
        dibuja(img,BELGRANO,lerp(-200,180,ease(t/0.8)),1420,0.75,{'bd':100})
        for i,(tx,col,sz) in enumerate([('¿BELGRANO ELIGIÓ',TINTA,104),('LOS COLORES?',CEL,150)]):
            kk=back((t-pt(0,'¿Belgrano')-i*0.3)/0.45)
            if kk>0: centro(d,250+i*140+(1-kk)*40,tx,anton(sz),col)
    elif t<S[2]-0.15:
        tt=t-S[1]
        if t<pt(1,'Pero'):
            d.rectangle((90,250,990,1000),fill=(46,70,58),outline=(110,80,50),width=20)
            cielo(d,330)
            escribe(d,800,'"miró el cielo"',tipo(64),BL,S[1]+0.4,t)
        else:
            d.rectangle((90,250,990,1000),fill=(46,70,58),outline=(110,80,50),width=20); cielo(d,330)
            centro(d,800,'"miró el cielo"',tipo(64),BL)
            p=ease((t-pt(1,'Pero'))/0.5); d.line((180,840,180+720*p,840),fill=ROJO,width=14)
            if t>pt(1,'el celeste'):
                centro(d,1080,'YA SE USABAN',anton(110*back((t-pt(1,'el celeste'))/0.4)),TINTA)
                escribe(d,1220,'desde las invasiones inglesas (1806)',tipo(40),TINTA,pt(1,'las invasiones'),t,cps=45)
                escribe(d,1290,'según Daniel Balmaceda',tipo(36),ROJO,pt(1,'Pero')+0.4,t,cps=40)
    elif t<S[3]-0.15:
        tt=t-S[2]
        centro(d,170,'LA CARTA',anton(110*back(tt/0.4)),TINTA)
        pega(img,CARTA,560,620,back((tt-0.3)/0.5),-3)
        dibuja(img,BELGRANO,lerp(-200,200,ease(tt/0.6)),1330,0.7,{'bd':25+12*math.sin(t*9)})
        if t>pt(2,'como los')-0.6:
            kk=ease((t-pt(2,'como los')+0.6)/0.6)
            for i in range(3):
                x=lerp(1300,560+i*170,kk); dibuja(img,PATRICIO,x,1420,0.6,{}); escarapela(d,x+28,1012,14)
            escribe(d,1460,'Regimiento de Patricios',tipo(40),TINTA,pt(2,'como los'),t) if False else None
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,170,'DESOBEDIENCIA',anton(110*back((t-pt(3,'izarla'))/0.4)) if t>pt(3,'izarla') else anton(8),ROJO)
        kr=ease((t-pt(3,'Rivadavia'))/0.6)
        if kr>0:
            d.rectangle((600,1050,1040,1120),fill=(110,72,44),outline=TINTA,width=6)
            dibuja(img,RIVADAVIA,lerp(1300,820,kr),1150,0.9,{'bd':120+15*math.sin(t*8)})
            escribe(d,1180,'Rivadavia, Triunvirato',tipo(36),TINTA,pt(3,'Rivadavia')+0.3,t,x=820)
            if t>pt(3,'no quería'): burbuja(d,800,420,'¡Nada de banderas!',tipo(42))
        if t>pt(3,'Belgrano dijo')-0.6:
            bandera(img,d,120,560,360,t,ease((t-pt(3,'Belgrano dijo')+0.6)/0.8))
            dibuja(img,BELGRANO,230,1420,0.7,{'bi':-60})
            if t>pt(3,'Belgrano dijo')+0.3: burbuja(d,300,300,'Me enteré tarde...',tipo(38))
        sello(img,'DESOBEDIENCIA',0,0,0)
    elif t<S[5]-0.15:
        tt=t-S[4]
        centro(d,170,'¿POR QUÉ ESOS COLORES?',anton(84*back(tt/0.4)),TINTA)
        pega(img,CINTA,540,780,back((t-pt(4,'coinciden'))/0.5)*1.3,0)
        escribe(d,1110,'Orden de Carlos III',anton(70),TINTA,pt(4,'de la corona'),t)
        escribe(d,1200,'(corona española, 1771)',tipo(40),TINTA,pt(4,'de la corona')+0.5,t)
        escribe(d,1290,'según Gabriel Di Meglio',tipo(36),ROJO,pt(4,'Según'),t,cps=40)
    else:
        tt=t-S[5]
        if t<S[5]+D[5]+0.3:
            sello(img,'VERSIÓN DISCUTIDA',(tt-0.1)/0.8,540,330,-6,105)
            if t>pt(5,'La bandera'):
                bandera(img,d,300,540,480,t,1.0,asta=40)
                centro(d,920,'LA BANDERA: BELGRANO',anton(76),TINTA)
            if t>pt(5,'Los colores'): centro(d,1040,'LOS COLORES:',anton(76),TINTA)
            if t>pt(5,'no.'): centro(d,1140,'NO',anton(140*back((t-pt(5,'no.'))/0.4)),ROJO)
        else:
            cierre(img,d,t-S[5]-D[5]-0.3,'¿LO SABÍAS?','Fuentes en la descripción')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); print([round(s,2) for s in S],round(TOTAL,1)); sys.exit()
    golpes=[pt(3,'izarla')+0.1,S[5]-0.1+0.27]
    render(frame,TOTAL,CASO,S,'bandera_animado.mp4',golpes)
