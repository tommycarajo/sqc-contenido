import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.15
anim_base.REEMPLAZOS=[('mil ochocientos ochenta y seis','1886'),('mil novecientos veintinueve','1929'),('mil novecientos','1900'),('Caso siete','Caso 7')]
from anim_base import *
from titeres import MARINERO, INMIGRANTE, BELGA1, BELGA2, SOLDADO, dibuja, paloma
from PIL import Image, ImageDraw
CASO='/home/claude/sqc-contenido/casos/007-palomas'
S,D,FR=tiempos(CASO)
BIP=0.55   # hueco para el bip entre l1 y l2
for i in range(1,len(S)): S[i]+=BIP
TOTAL=S[-1]+D[-1]+1.6
BIP_T=S[0]+D[0]+0.12
def pt(i,pre): return S[i]+next(a for a,b,x in FR[i] if x.startswith(pre))
BASE=papel()
PAL={(a,m):paloma(150,a,m) for a in (0,0.5,1) for m in (1,-1)}
def pal(img,x,y,t,vuela=False,mira=1,esc=1.0,fase=0):
    if vuela: a=(0,0.5,1,0.5)[int((t*10+fase)%4)]
    else: a=0
    p=PAL[(a,mira)]
    if not vuela: y+=6*abs(math.sin(t*4+fase))  # picotea
    pega(img,p,x,y,esc)
MAR=(62,86,112); MAR2=(84,112,140); MADERA=(110,72,44); MADERA2=(80,52,32)
def olas(d,y,t,col=MAR,amp=18):
    pts=[(x, y+amp*math.sin(x/70+t*2.2)+6*math.sin(x/23-t*3)) for x in range(-10,W+20,12)]
    d.polygon(pts+[(W+20,H),(-10,H)],fill=col); d.line(pts,fill=TINTA,width=4)
def _galeon():
    b=Image.new('RGBA',(700,620),(0,0,0,0)); d=ImageDraw.Draw(b)
    d.polygon([(40,440),(660,440),(590,560),(110,560)],fill=MADERA,outline=TINTA,width=6)
    d.polygon([(40,440),(40,380),(160,380),(160,440)],fill=MADERA2,outline=TINTA,width=4)
    for x in (230,450):
        d.rectangle((x-8,60,x+8,445),fill=MADERA2,outline=TINTA,width=3)
        d.polygon([(x-130,100),(x+130,100),(x+150,250),(x-150,250)],fill=(246,240,224),outline=TINTA,width=4)
        d.polygon([(x-110,270),(x+110,270),(x+130,410),(x-130,410)],fill=(246,240,224),outline=TINTA,width=4)
    d.line((300,180,380,320),fill=(200,40,40),width=14); d.line((380,180,300,320),fill=(200,40,40),width=14)
    return b
def _vapor():
    b=Image.new('RGBA',(760,520),(0,0,0,0)); d=ImageDraw.Draw(b)
    d.polygon([(20,330),(740,330),(680,470),(80,470)],fill=(40,40,48),outline=TINTA,width=6)
    d.rectangle((80,330,680,360),fill=(170,40,40))
    d.rectangle((160,220,600,330),fill=(240,236,226),outline=TINTA,width=5)
    for x in range(190,590,60): d.ellipse((x,250,x+28,278),fill=(60,80,110),outline=TINTA,width=3)
    for x in (300,450): d.rectangle((x,90,x+60,220),fill=(200,60,40),outline=TINTA,width=5); d.rectangle((x,90,x+60,115),fill=(30,30,30))
    return b
GALEON=_galeon(); VAPOR=_vapor()
def jaula(w=180):
    j=Image.new('RGBA',(w,int(w*1.1)),(0,0,0,0)); d=ImageDraw.Draw(j); h=j.height
    p=paloma(int(w*0.5),0,1); j.paste(p,(int(w*0.2),int(h*0.45)),p)
    d.arc((0,0,w-1,h*0.6),180,360,fill=(120,90,40),width=6)
    for k in range(7): x=w*0.06+k*w*0.145; d.line((x,h*0.25 if 0<k<6 else h*0.3,x,h*0.95),fill=(120,90,40),width=4)
    d.rectangle((0,h*0.92,w-1,h-1),fill=(120,90,40),outline=TINTA,width=3); return j
JAULA=jaula()
def olla(w=170):
    o=Image.new('RGBA',(w,int(w*0.8)),(0,0,0,0)); d=ImageDraw.Draw(o); h=o.height
    d.rounded_rectangle((w*0.1,h*0.3,w*0.9,h*0.95),24,fill=(70,70,76),outline=TINTA,width=5)
    d.rectangle((w*0.02,h*0.28,w*0.98,h*0.38),fill=(90,90,96),outline=TINTA,width=4)
    for k in range(3): d.arc((w*(0.25+k*0.18),0,w*(0.35+k*0.18),h*0.28),90,270,fill=(150,150,150),width=4)
    return o
OLLA=olla()
def palomar(d,x,y,fuego=0,t=0):
    d.rectangle((x,y,x+460,y+560),fill=(214,190,150),outline=TINTA,width=6)
    d.polygon([(x-30,y),(x+230,y-170),(x+490,y)],fill=(150,60,50),outline=TINTA)
    for r in range(2):
        for c in range(4):
            bx,by=x+40+c*100,y+60+r*130; d.rectangle((bx,by,bx+70,by+80),fill=(50,40,30),outline=TINTA,width=4)
    d.rectangle((x+180,y+380,x+280,y+560),fill=(110,70,40),outline=TINTA,width=5)
    d.text((x+70,y+300),'PALOMAR MILITAR',font=mono(30),fill=TINTA)
    if fuego>0:
        for k in range(9):
            fx=x+20+k*52; fh=(120+60*math.sin(t*9+k*1.7))*fuego
            d.polygon([(fx-30,y+40),(fx,y+40-fh),(fx+30,y+40)],fill=(240,120,30),outline=(200,40,20))
            d.polygon([(fx-15,y+40),(fx,y+40-fh*0.6),(fx+15,y+40)],fill=(250,210,60))
def suelo(d,y=1340):
    d.rectangle((0,y,W,y+260),fill=(200,186,160)); d.line((0,y,W,y),fill=TINTA,width=5)
    for x in range(0,W,90): d.line((x,y,x+40,y+260),fill=(185,170,140),width=3)
def banco(d,x,y):
    d.rectangle((x,y,x+380,y+26),fill=(130,90,50),outline=TINTA,width=4); d.rectangle((x,y-90,x+380,y-60),fill=(130,90,50),outline=TINTA,width=4)
    for k in (20,340): d.rectangle((x+k,y+26,x+k+20,y+110),fill=(40,40,40))
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[2]-0.15:
        suelo(d); banco(d,620,1240)
        for i,(x,f) in enumerate([(200,0),(380,1.3),(520,2.1),(820,0.7)]): pal(img,x,1300,t,mira=1 if i%2 else -1,fase=f)
        d.text((80,170),'CASO N.º 007',font=mono(44),fill=ROJO)
        k=back((t-pt(0,'¿cómo'))/0.4)
        if k>0: centro(d,250,'¿CÓMO',anton(150*k),TINTA)
        if t>BIP_T-0.05:
            centro(d,480,'CA#%&@',anton(170),TINTA)
            sello(img,'CENSURADO',(t-BIP_T+0.05)/0.6,540,575,-9,80)
        for i,tx in enumerate(['LLEGARON LAS PALOMAS','HASTA ACÁ?']):
            kk=back((t-S[1]-i*0.35)/0.45)
            if kk>0: centro(d,740+i*130+(1-kk)*40,tx,anton(110),ROJO if i else TINTA)
    elif t<S[3]-0.15:
        tt=t-S[2]
        escribe(d,170,'SEGÚN AVES ARGENTINAS',anton(70),TINTA,S[2],t,cps=40)
        if t<pt(2,'y la trajeron')+0.6:
            centro(d,300,'EURASIA → AMÉRICA',mono(50),ROJO)
            olas(d,1150,t,MAR2,14); pega(img,GALEON,lerp(-300,540,ease(tt/2.2)),870,0.95,3*math.sin(t*1.6)); olas(d,1240,t+1,MAR,20)
            escribe(d,380,'época colonial',tipo(50),TINTA,S[2]+1.0,t)
        else:
            tt2=t-pt(2,'y la trajeron')-0.6
            suelo(d,1300)
            dibuja(img,MARINERO,lerp(-200,330,ease(tt2/0.6)),1400,0.95,{'bd':40})
            pega(img,JAULA,lerp(-200,330,ease(tt2/0.6))+170,1010,0.9)
            pega(img,OLLA,800,1200,back((tt2-0.6)/0.4))
            escribe(d,420,'como comida',anton(80),ROJO,pt(2,'y la trajeron')+0.8,t)
    elif t<S[4]-0.15:
        tt=t-S[3]
        escribe(d,170,'SEGÚN LA FUNDACIÓN CASSARÁ',anton(62),TINTA,S[3],t,cps=40)
        centro(d,300,'1900',anton(150*back((t-pt(3,'llegaron'))/0.4)),ROJO)
        olas(d,1150,t,MAR2,14); pega(img,VAPOR,lerp(1400,560,ease(tt/2.0)),930,0.95,2*math.sin(t*1.4)); olas(d,1240,t+1,MAR,20)
        kk=ease((t-pt(3,'llegaron')-0.4)/0.6)
        if kk>0:
            d.rectangle((0,1430,560,1530),fill=MADERA,outline=TINTA,width=5)
            for x_ in range(40,560,110): d.rectangle((x_,1530,x_+24,1700),fill=MADERA2)
            dibuja(img,INMIGRANTE,lerp(-200,240,kk),1440,0.8,{'bd':40}); pega(img,JAULA,lerp(-200,240,kk)+140,1110,0.75)
        escribe(d,500,'con los inmigrantes',tipo(52),TINTA,pt(3,'llegaron'),t)
    elif t<S[5]-0.15:
        tt=t-S[4]
        centro(d,170,'LA PALOMA MENSAJERA',anton(80*back(tt/0.4)),TINTA)
        if t<pt(4,'en mil')-0.2:
            pal(img,lerp(-100,1180,cl(tt/3.2)),800+60*math.sin(t*2),t,vuela=True,esc=1.4)
            escribe(d,320,'la que lleva mensajes',tipo(48),TINTA,S[4]+0.6,t)
        else:
            centro(d,290,'1886 · ZÁRATE',anton(100*back((t-pt(4,'en mil')+0.2)/0.4)),ROJO)
            suelo(d,1300)
            dibuja(img,BELGA1,230,1400,0.85,{'bd':110 if t>pt(4,'dos belgas')+0.6 else 0})
            dibuja(img,BELGA2,850,1400,0.85,{'bi':-30})
            pega(img,JAULA,340,1180,0.7)
            p=cl((t-pt(4,'dos belgas')-0.7)/2.2)
            if p>0: pal(img,lerp(340,820,p),1050-math.sin(p*math.pi)*450,t,vuela=p<1,esc=0.8)
            d.line((420,1330,760,1330),fill=TINTA,width=4); centro(d,1340,'10 km',mono(34),TINTA)
            escribe(d,440,'dos inmigrantes belgas',tipo(46),TINTA,pt(4,'dos belgas'),t)
            escribe(d,500,'(según la Federación Colombófila)',tipo(32),TINTA,pt(4,'dos belgas')+0.6,t,cps=45)
    elif t<S[6]-0.15:
        tt=t-S[5]
        centro(d,170,'NEUQUÉN',anton(110*back(tt/0.4)),TINTA)
        fuego=ease((t-pt(5,'que funcionó'))/0.8) if t>pt(5,'que funcionó') else 0
        palomar(d,320,640,fuego,t)
        if fuego<0.3:
            for k in range(4): pal(img,380+k*110,620,t,vuela=False,mira=1,esc=0.55,fase=k)
        else:
            for k in range(4): pal(img,380+k*110+fuego*k*60,620-fuego*(300+k*60),t,vuela=True,esc=0.55,fase=k)
        dibuja(img,SOLDADO,lerp(-200,170,ease(tt/0.6)),1350,0.8,{'bd':60})
        if fuego>0: sello(img,'1929',(t-pt(5,'que funcionó')-0.6)/0.8,820,1330,-8,120)
    else:
        tt=t-S[6]
        if t<S[6]+D[6]+0.2:
            sello(img,'VERSIÓN DISCUTIDA',(tt-0.1)/0.8,540,330,-6,105)
            if t>pt(6,'Y ojo'):
                k=back((t-pt(6,'Y ojo'))/0.4)
                pega(img,PAL[(0,1)],300,900,1.6*k); pega(img,PAL[(0,-1)],780,900,1.6*k)
                if k>0.9:
                    d.ellipse((310,935,340,960),outline=ROJO,width=6)
                    centro(d,540,'≠',anton(200),ROJO,x=540) if False else centro(d,820,'≠',anton(180),ROJO)
                    centro(d,1060,'MENSAJERA',anton(60),TINTA,x=300); centro(d,1060,'DE PLAZA',anton(60),TINTA,x=780)
        else:
            cierre(img,d,t-S[6]-D[6]-0.2,'¿LO SABÍAS?','Fuentes en la descripción')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); print([round(s,2) for s in S], round(TOTAL,1)); sys.exit()
    golpes=[BIP_T+0.27,pt(5,'que funcionó')+0.6+0.27,S[6]-0.1+0.27]
    render(frame,TOTAL,CASO,S,'palomas_animado.mp4',golpes,bips=[(BIP_T-0.05,0.45)])
