import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.2
anim_base.REEMPLAZOS=[('Trece de diciembre de mil ochocientos veintiocho','13 de diciembre de 1828'),('Caso doce','Caso 12')]
from anim_base import *
from titeres import DORREGO, LAVALLE, DELCARRIL, PATRICIO, dibuja
from PIL import Image, ImageDraw, ImageOps
CASO='/home/claude/sqc-contenido/casos/012-dorrego'
C=CASO+'/imagenes/candidatas/'
S,D,FR=tiempos(CASO); CTA,CTD=cta(CASO); T_CTA=S[-1]+D[-1]+0.25; TOTAL=T_CTA+CTD+1.3
def pt(i,pre):
    for a,b,x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
BASE=papel()
def sepia(path,w,box=None):
    im=Image.open(path).convert('L')
    if box: im=im.crop(box)
    im=ImageOps.autocontrast(im,1)
    s=Image.merge('RGB',[im.point(lambda v:int(v*0.95+20)),im.point(lambda v:int(v*0.85+14)),im.point(lambda v:int(v*0.68+8))])
    s=s.resize((w,int(w*s.height/s.width)),Image.LANCZOS); return ImageOps.expand(s,border=16,fill=(248,244,234)).convert('RGBA')
PINTURA=sepia(C+'Fusilamiento_de_Dorrego.jpg',820)
BOL=Image.open(C+'Documento_por_la_muerte_de_Dorrego.jpg').convert('RGB')
BOLW=ImageOps.expand(BOL.resize((640,int(640*BOL.height/BOL.width)),Image.LANCZOS),border=14,fill=(248,244,234)).convert('RGBA')
def reloj(d,cx,cy,r,frac):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(250,247,238),outline=TINTA,width=8)
    for k in range(12):
        a=k*math.pi/6; d.line((cx+math.sin(a)*r*0.82,cy-math.cos(a)*r*0.82,cx+math.sin(a)*r*0.93,cy-math.cos(a)*r*0.93),fill=TINTA,width=5)
    if frac>0: d.pieslice((cx-r*0.78,cy-r*0.78,cx+r*0.78,cy+r*0.78),-90,-90+360*frac,fill=(230,180,170))
    a=frac*2*math.pi; d.line((cx,cy,cx+math.sin(a)*r*0.75,cy-math.cos(a)*r*0.75),fill=ROJO,width=10)
    d.line((cx,cy,cx,cy-r*0.45),fill=TINTA,width=12); d.ellipse((cx-14,cy-14,cx+14,cy+14),fill=TINTA)
def carta(lines,w=660,nota='(recreación)'):
    c=Image.new('RGBA',(w,int(w*0.85)),(0,0,0,0)); d=ImageDraw.Draw(c); h=c.height
    d.rectangle((0,0,w-1,h-1),fill=(244,236,214),outline=TINTA,width=4)
    for j,l in enumerate(lines): d.text((40,40+j*62),l,font=tipo(38),fill=TINTA)
    d.text((w-300,h-60),nota,font=tipo(26),fill=(120,100,80)); return c
CARTA_DC=carta(['Navarro, 12/12/1828','','«Prescindamos del','corazón en este caso»','','          Del Carril'],nota='(cita: El Correo)')
def anillo(d,cx,cy,r=60):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(214,176,64),width=18); d.ellipse((cx-22,cy-r-34,cx+22,cy-r+10),fill=(150,200,230),outline=TINTA,width=3)
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[1]-0.15:
        d.text((80,170),'CASO N.º 012',font=mono(44),fill=ROJO)
        k=ease((t-pt(0,'le dieron'))/0.4)
        reloj(d,540,560,230,cl((t-pt(0,'le dieron'))/max(0.5,pt(0,'¿quién')-pt(0,'le dieron'))))
        escribe(d,830,'1 HORA PARA DESPEDIRSE',anton(76),ROJO,pt(0,'le dieron'),t,cps=25)
        for i,(tx,col,sz) in enumerate([('¿QUIÉN MANDÓ',TINTA,120),('A FUSILAR A',TINTA,120),('DORREGO?',ROJO,170)]):
            kk=back((t-pt(0,'¿quién')-i*0.25)/0.4)
            if kk>0: centro(d,960+i*140+(1-kk)*30,tx,anton(sz),col)
    elif t<S[2]-0.15:
        tt=t-S[1]
        centro(d,170,'13/12/1828 · NAVARRO',anton(84*back(tt/0.4)),TINTA)
        p=ease((t-pt(1,'manuel'))/1.6)
        x=lerp(-150,470,p); bob=abs(math.sin(t*6))*8 if p<1 else 0
        dibuja(img,PATRICIO,x-230,1350-bob,0.7,{}); dibuja(img,DORREGO,x,1350-bob,0.8,{}); dibuja(img,PATRICIO,x+230,1350-bob,0.7,{})
        escribe(d,330,'Manuel Dorrego',anton(70),TINTA,pt(1,'manuel'),t)
        escribe(d,420,'gobernador de Buenos Aires derrocado',tipo(40),TINTA,pt(1,'gobernador'),t,cps=40)
        sello(img,'SIN JUICIO',(t-pt(1,'es fusilado'))/0.7,540,620,-7,120)
    elif t<S[3]-0.15:
        tt=t-S[2]
        centro(d,170,'EL PARTE',anton(110*back(tt/0.4)),TINTA)
        pega(img,BOLW,610,760,0.92*back((tt-0.2)/0.5),-2)
        dibuja(img,LAVALLE,lerp(-200,180,ease(tt/0.6)),1400,0.75,{'bd':25+12*math.sin(t*9)})
        if t>pt(2,'"acaba')-0.2: escribe(d,1180,'«acaba de ser fusilado,',tipo(46),ROJO,pt(2,'"acaba'),t,x=620); escribe(d,1240,'por mi orden»',tipo(46),ROJO,pt(2,'"acaba')+0.9,t,x=620)
        if t>pt(2,'el parte lo')+0.6: centro(d,1320,'Juan Lavalle, Boletín de 1828',tipo(32),TINTA,x=620)
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,170,'UN DÍA ANTES',anton(110*back(tt/0.4)),ROJO)
        pega(img,CARTA_DC,600,640,back((t-pt(3,'el unitario'))/0.5),-3)
        dibuja(img,DELCARRIL,lerp(-200,180,ease((t-pt(3,'el unitario')+0.3)/0.6)),1350,0.75,{'bd':25+12*math.sin(t*9)})
        if t<pt(3,'y le')+0.3: escribe(d,1130,'Salvador María del Carril',tipo(40),TINTA,pt(3,'el unitario'),t,x=600)
        if t>pt(3,'y le'):
            escribe(d,1130,'le sugirió fraguar un',tipo(42),TINTA,pt(3,'y le'),t,x=620)
            escribe(d,1190,'acta de consejo de guerra',anton(56),ROJO,pt(3,'y le')+0.6,t,x=620)
    elif t<S[5]-0.15:
        tt=t-S[4]
        reloj(d,330,520,190,cl(tt/max(1,D[4])))
        dibuja(img,DORREGO,800,1050,0.75,{'bd':25+12*math.sin(t*9)})
        d.rectangle((560,880,1050,930),fill=(110,72,44),outline=TINTA,width=5); d.rectangle((590,930,615,1060),fill=(80,52,32)); d.rectangle((995,930,1020,1060),fill=(80,52,32))
        escribe(d,820,'«dentro de una hora',tipo(44),TINTA,pt(4,'a su esposa')+0.3,t,x=330)
        escribe(d,880,'debo morir;',tipo(44),TINTA,pt(4,'a su esposa')+1.0,t,x=330)
        escribe(d,940,'ignoro por qué»',tipo(44),TINTA,pt(4,'sin saber'),t,x=330)
        if t>pt(4,'a su hija')-0.2:
            anillo(d,540,1200,int(60*back((t-pt(4,'a su hija')+0.2)/0.4)))
            escribe(d,1320,'para su hija Angelita',tipo(42),ROJO,pt(4,'a su hija'),t)
    else:
        tt=t-S[5]
        fin=pt(5,'¿quién')
        if t<fin:
            centro(d,170,'VEREDICTO',anton(110),TINTA)
            if t>pt(5,'la orden'):
                dibuja(img,LAVALLE,270,1000,0.7,{'bd':40}); centro(d,1030,'FIRMÓ',anton(80),TINTA,x=270)
            if t>pt(5,'pero')-0.1:
                dibuja(img,DELCARRIL,810,1000,0.7,{'bi':-40}); centro(d,1030,'EMPUJÓ',anton(80),ROJO,x=810)
                centro(d,1130,'(según las cartas)',tipo(34),TINTA,x=810)
        else:
            cierre(img,d,t-fin+0.4,'¿QUIÉN TUVO MÁS CULPA?','Comentá abajo')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); print([round(s,2) for s in S],round(TOTAL,1)); 
        for i,f in enumerate(FR): print(i,[(round(a,1),x) for a,b,x in f])
        sys.exit()
    golpes=[pt(1,'es fusilado')+0.27]
    render(frame,TOTAL,CASO,S,'dorrego_animado.mp4',golpes,extra=[(CTA,T_CTA)])
