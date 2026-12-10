import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.08
anim_base.REEMPLAZOS=[('mil ochocientos ochenta y siete','1887'),('mil ochocientos noventa','1890'),('mil novecientos veinte','1920'),('once de diciembre','11 de diciembre'),('Caso once','Caso 11')]
from anim_base import *
from titeres import GARDEL, DECARO, MOLAR, CONSUL, dibuja, violin
from PIL import Image, ImageDraw, ImageOps
CASO='/home/claude/sqc-contenido/casos/011-gardel'
S,D,FR=tiempos(CASO); TOTAL=S[-1]+D[-1]+1.6
def pt(i,pre): return S[i]+next(a for a,b,x in FR[i] if x.startswith(pre))
BASE=papel()
def sepia(path,w,box=None):
    im=Image.open(path).convert('L')
    if box: im=im.crop(box)
    im=ImageOps.autocontrast(im,1)
    s=Image.merge('RGB',[im.point(lambda v:int(v*0.95+20)),im.point(lambda v:int(v*0.85+14)),im.point(lambda v:int(v*0.68+8))])
    s=s.resize((w,int(w*s.height/s.width)),Image.LANCZOS)
    return ImageOps.expand(s,border=18,fill=(248,244,234)).convert('RGBA')
C='/home/claude/sqc-contenido/casos/011-gardel/imagenes/candidatas/'
FOTO_G=sepia(C+'Archivo_General_de_la_Naci_n_Argentina_Carlos_Gardel_y_guitarra.jpg',620)
FOTO_77=sepia(C+'Sabato_ben_molar_de_caro.jpg',330)
VIO=violin(150).resize((90,234))
def hoja_cal(dia,mes,anio=None,w=330):
    h=int(w*1.15); c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),18,fill=(250,247,238),outline=TINTA,width=6)
    d.rounded_rectangle((0,0,w-1,h*0.27),18,fill=ROJO,outline=TINTA,width=6); d.rectangle((3,h*0.2,w-4,h*0.27),fill=ROJO)
    f=anton(h*0.17); tw=d.textlength(mes,font=f); d.text(((w-tw)/2,h*0.03),mes,font=f,fill=(250,247,238))
    f=anton(h*0.5); tw=d.textlength(dia,font=f); d.text(((w-tw)/2,h*0.25),dia,font=f,fill=TINTA)
    if anio: f=mono(h*0.11); tw=d.textlength(anio,font=f); d.text(((w-tw)/2,h*0.83),anio,font=f,fill=ROJO)
    for x in (w*0.25,w*0.75): d.ellipse((x-12,-12,x+12,12),fill=(120,110,100),outline=TINTA,width=3)
    return c
CAL=hoja_cal('11','DICIEMBRE',None,330); CAL90=hoja_cal('11','DICIEMBRE','1890',330); CAL87=hoja_cal('11','DICIEMBRE','1887',330)
def partida():
    w,h=560,700; p=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(p)
    d.rectangle((0,0,w-1,h-1),fill=(244,236,214),outline=TINTA,width=4)
    d.text((40,40),'PARTIDA DE NACIMIENTO',font=anton(44),fill=TINTA); d.line((40,105,w-40,105),fill=ROJO,width=4)
    y=135
    for k,v in [('Lugar','Toulouse, Francia'),('Fecha','11 de diciembre de 1890'),('Nombre','Charles Romuald Gardes'),('Madre','Berthe Gardes')]:
        d.text((40,y),k.upper(),font=mono(26),fill=(120,100,80)); d.text((40,y+34),v,font=tipo(38),fill=TINTA); y+=110
    d.text((40,h-70),'(recreación)',font=tipo(26),fill=(120,100,80)); return p
PARTIDA=partida()
def acta():
    w,h=520,560; p=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(p)
    d.rectangle((0,0,w-1,h-1),fill=(240,240,232),outline=TINTA,width=4)
    d.text((36,34),'CONSULADO DEL URUGUAY',font=anton(38),fill=TINTA); d.text((36,86),'Buenos Aires · 8/10/1920',font=mono(26),fill=(110,100,90))
    d.line((36,130,w-36,130),fill=(90,120,170),width=4)
    for i in range(6): d.line((36,180+i*55,w-36-(i%3)*60,180+i*55),fill=(170,160,150),width=6)
    d.text((36,h-60),'(recreación)',font=tipo(26),fill=(120,100,80)); return p
ACTA=acta()
def nota(img,x,y,t):
    d=ImageDraw.Draw(img); r=14
    d.ellipse((x-r,y-r,x+r,y+r),fill=TINTA); d.line((x+r-3,y,x+r-3,y-70),fill=TINTA,width=6); d.line((x+r-3,y-70,x+r+25,y-55),fill=TINTA,width=6)
def casco(w=200):
    c=Image.new('RGBA',(w,int(w*0.7)),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.chord((w*0.12,w*0.1,w*0.88,w*0.9),180,360,fill=(90,100,96),outline=TINTA,width=5)
    d.rounded_rectangle((0,w*0.46,w,w*0.56),8,fill=(70,80,76),outline=TINTA,width=4)
    d.polygon([(w*0.44,w*0.1),(w*0.5,0),(w*0.56,w*0.1)],fill=(70,80,76),outline=TINTA); return c
CASCO=casco()
def bandera_uy(w=240):
    h=int(w*0.66); b=Image.new('RGBA',(w,h),(250,250,250,255)); d=ImageDraw.Draw(b)
    for i in range(9):
        if i%2: d.rectangle((0,i*h/9,w,(i+1)*h/9),fill=(0,56,168))
    d.rectangle((0,0,w*0.36,h*5/9),fill=(250,250,250))
    cx,cy=w*0.18,h*2.5/9
    for k in range(16):
        a=k*math.pi/8; d.line((cx,cy,cx+math.cos(a)*h*0.2,cy+math.sin(a)*h*0.2),fill=(252,209,22),width=5)
    d.ellipse((cx-h*0.1,cy-h*0.1,cx+h*0.1,cy+h*0.1),fill=(252,209,22),outline=(140,90,20),width=2)
    d.rectangle((0,0,w-1,h-1),outline=TINTA,width=4); return b
UY=bandera_uy()
def bandera_fr(w=240):
    h=int(w*0.66); b=Image.new('RGBA',(w,h),(250,250,250,255)); d=ImageDraw.Draw(b)
    d.rectangle((0,0,w/3,h),fill=(0,35,149)); d.rectangle((2*w/3,0,w,h),fill=(237,41,57)); d.rectangle((0,0,w-1,h-1),outline=TINTA,width=4); return b
FR_FL=bandera_fr()
def regalo(w=120):
    g=Image.new('RGBA',(w,w),(0,0,0,0)); d=ImageDraw.Draw(g)
    d.rectangle((0,w*0.25,w-1,w-1),fill=(70,110,170),outline=TINTA,width=4); d.rectangle((w*0.42,w*0.25,w*0.58,w),fill=ROJO)
    d.ellipse((w*0.2,0,w*0.5,w*0.3),outline=ROJO,width=7); d.ellipse((w*0.5,0,w*0.8,w*0.3),outline=ROJO,width=7); return g
REGALO=regalo()
def burbuja(d,x,y,txt,f):
    w=d.textlength(txt,font=f)+60; d.rounded_rectangle((x-w/2,y,x+w/2,y+110),40,fill=(255,255,255),outline=TINTA,width=5)
    d.polygon([(x-40,y+105),(x-80,y+170),(x,y+105)],fill=(255,255,255),outline=TINTA); d.line((x-38,y+107,x-2,y+107),fill=(255,255,255),width=8)
    d.text((x-w/2+30,y+20),txt,font=f,fill=TINTA)
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[1]-0.15:
        d.text((80,170),'CASO N.º 011',font=mono(44),fill=ROJO)
        pega(img,FOTO_G,540,820,back((t-0.1)/0.5)*0.95,-3+math.sin(t*1.5))
        for i,(qx,qy) in enumerate([(200,600),(890,680),(880,330)]):
            k=back((t-0.6-i*0.2)/0.4)
            if k>0: centro(d,qy,'?',anton(150*k),ROJO,x=qx)
        for i,(tx,col,sz) in enumerate([('¿DÓNDE NACIÓ',TINTA,130),('GARDEL?',ROJO,190)]):
            kk=back((t-pt(0,'¿dónde')-i*0.25)/0.45)
            if kk>0: centro(d,1080+i*150+(1-kk)*40,tx,anton(sz),col)
    elif t<S[2]-0.15:
        tt=t-S[1]
        if t<pt(1,'Se le')-0.1:
            pega(img,CAL,540,420,back(tt/0.5)*0.9,-4)
            escribe(d,660,'DÍA NACIONAL DEL TANGO',anton(64),ROJO,S[1]+0.4,t,cps=40)
            kg=ease((t-pt(1,'nacieron'))/0.6)
            if kg>0:
                dibuja(img,GARDEL,lerp(-250,300,kg),1430,0.95,{'bd':95+15*math.sin(t*3),'cabeza':4*math.sin(t*2.5)})
                dibuja(img,DECARO,lerp(1330,790,kg),1430,0.95,{'bd':-20+25*math.sin(t*7),'bi':-35})
                pega(img,VIO,lerp(1330,790,kg)-75,1020,1.0,-25)
                for k in range(3):
                    ph_=(t*0.8+k/3)%1; nota(img,545+50*math.sin(ph_*6+k),1250-ph_*280,t)
                centro(d,1470,'Carlos Gardel',tipo(40),TINTA,x=300); centro(d,1470,'Julio De Caro',tipo(40),TINTA,x=790)
        else:
            tt=t-pt(1,'Se le')
            centro(d,190,'1965',anton(170*back(tt/0.4)),TINTA)
            # casa de De Caro
            d.rectangle((700,700,1020,1330),fill=(190,150,110),outline=TINTA,width=6); d.polygon([(680,700),(860,560),(1040,700)],fill=ROJO,outline=TINTA)
            d.rectangle((800,1050,920,1330),fill=(110,70,40),outline=TINTA,width=5); d.text((730,760),'CASA DE',font=mono(34),fill=TINTA); d.text((730,800),'DE CARO',font=mono(34),fill=TINTA)
            x=lerp(-200,520,ease(tt/1.6)); bob=abs(math.sin(t*7))*10
            dibuja(img,MOLAR,x,1400-bob,0.9,{'bd':-30,'bi':12*math.sin(t*7)})
            pega(img,REGALO,x+150,1060-bob,0.9)
            if tt>1.0: burbuja(d,x+30,560,'¡Un 11 de diciembre!',tipo(40))
            centro(d,1470,'Ben Molar',tipo(40),TINTA,x=x)
            if tt>2.0:
                pega(img,FOTO_77,250,420,back((tt-2.0)/0.4)*0.8,5)
                if tt>2.3: centro(d,620,'foto real, 1977',tipo(26),TINTA,x=250)
    elif t<S[3]-0.15:
        tt=t-S[2]
        centro(d,190,'PERO...',anton(150*back(tt/0.4)),TINTA)
        if t>pt(2,'En Toulouse')-0.2:
            k=back((t-pt(2,'En Toulouse')+0.2)/0.4)
            d.ellipse((150-40*k,430-40*k,150+40*k,430+40*k),fill=ROJO,outline=TINTA,width=5)
            escribe(d,400,'TOULOUSE, FRANCIA',anton(70),TINTA,pt(2,'En Toulouse'),t,x=600)
        kp=ease((t-pt(2,'hay una')+0.2)/0.6)
        if kp>0: pega(img,PARTIDA,540,lerp(1500,950,kp),1.0,lerp(-12,-3,kp))
        sello(img,'1890',(t-pt(2,'hay una')-1.4)/0.8,800,1280,-10,120)
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,170,'1920',anton(170*back(tt/0.4)),TINTA)
        d.rounded_rectangle((220,420,860,520),16,fill=(250,250,250),outline=TINTA,width=5)
        centro(d,430,'CONSULADO DEL URUGUAY',anton(54),(0,56,168))
        dibuja(img,CONSUL,760,1150,0.85,{'bi':-15*math.sin(t*2)})
        d.rectangle((520,1030,1040,1100),fill=(110,72,44),outline=TINTA,width=6); d.rectangle((560,1100,1000,1350),fill=(96,62,38),outline=TINTA,width=6)
        kg=ease(tt/0.7); dibuja(img,GARDEL,lerp(-250,250,kg),1420,1.0,{'bd':60 if t>pt(3,'el propio') else 0})
        if t>pt(3,'el propio')+0.4: pega(img,ACTA,560,1180,0.55*back((t-pt(3,'el propio')-0.4)/0.4),4) if False else None
        if t>pt(3,'uruguayo')-0.6:
            pega(img,ACTA,620,760,0.7*back((t-pt(3,'uruguayo')+0.6)/0.4),-3)
        sello(img,'TACUAREMBÓ · 1887',(t-pt(3,'en mil')+0.2)/0.8,620,900,-6,92)
    elif t<S[5]-0.15:
        tt=t-S[4]; d.line((540,330,540,1380),fill=TINTA,width=4)
        centro(d,170,'¿POR QUÉ?',anton(130*back(tt/0.4)),TINTA)
        k1=back((tt-0.2)/0.4)
        if k1>0:
            pega(img,FR_FL,270,600,k1)
            escribe(d,800,'para no figurar',anton(52),TINTA,pt(4,'lo hizo'),t,x=270)
            escribe(d,870,'como desertor',anton(52),ROJO,pt(4,'lo hizo')+0.5,t,x=270)
            escribe(d,950,'de Francia en la Primera Guerra',tipo(30),TINTA,pt(4,'de la Primera'),t,x=270)
            escribe(d,1100,'según el investigador',tipo(30),TINTA,S[4]+0.3,t,x=270,cps=40)
            escribe(d,1145,'Juan Carlos Esteban',tipo(34),TINTA,S[4]+0.9,t,x=270,cps=40)
        k2=back((t-pt(4,'Para la Comisión')+0.1)/0.4)
        if k2>0:
            pega(img,UY,810,600,k2)
            escribe(d,800,'porque era',anton(52),TINTA,pt(4,'porque'),t,x=810)
            escribe(d,870,'uruguayo',anton(52),(0,56,168),pt(4,'porque')+0.4,t,x=810)
            escribe(d,1100,'según la Comisión',tipo(30),TINTA,pt(4,'Para la Comisión'),t,x=810,cps=40)
            escribe(d,1145,'Gardel Rioplatense',tipo(34),TINTA,pt(4,'Para la Comisión')+0.6,t,x=810,cps=40)
    else:
        tt=t-S[5]
        if t<pt(5,'¿Vos')-0.05:
            centro(d,170,'LO CURIOSO',anton(130*back(tt/0.4)),ROJO)
            p=ease((t-pt(5,'las dos'))/0.9)
            pega(img,CAL90,lerp(-200,330,p),620,0.95,-6); pega(img,CAL87,lerp(1280,750,p),620,0.95,6)
            if p>=1: centro(d,880,'las dos versiones dicen',tipo(48),TINTA); centro(d,940,'11 DE DICIEMBRE',anton(90),ROJO)
            sello(img,'VERSIÓN DISCUTIDA',(t-pt(5,'versión')+0.2)/0.8,540,1240,-6,105)
        else:
            cierre(img,d,t-pt(5,'¿Vos')+0.6,'¿VOS QUÉ CREÉS?','Comentá abajo')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); sys.exit()
    golpes=[pt(2,'hay una')+1.4+0.27,pt(3,'en mil')-0.2+0.27,pt(5,'versión')-0.2+0.27]
    render(frame,TOTAL,CASO,S,'gardel_animado.mp4',golpes)
