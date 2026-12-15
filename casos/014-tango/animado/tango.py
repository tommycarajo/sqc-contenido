import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.28
anim_base.REEMPLAZOS=[('Caso catorce','Caso 14'),('dos mil nueve','2009'),('siglo diecinueve','siglo XIX')]
from anim_base import *
from titeres import TAMBORERO, BANDONEONISTA, MATOS, dibuja, bandoneon, tambor
from PIL import Image, ImageDraw
CASO='/home/claude/sqc-contenido/casos/014-tango'
S,D,FR=tiempos(CASO); TOTAL=S[-1]+D[-1]+1.6
def pt(i,pre):
    for a,b,x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
BASE=papel(); BL=(250,250,246)
BANDO=bandoneon(220); TAMB=tambor(170)
def bandera(w,colores):
    h=int(w*0.66); b=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(b)
    for i,c in enumerate(colores): d.rectangle((0,i*h/len(colores),w,(i+1)*h/len(colores)),fill=c)
    d.rectangle((0,0,w-1,h-1),outline=TINTA,width=4); return b
AR=bandera(170,[CEL,BL,CEL])
UY=Image.new('RGBA',(170,112),(250,250,250,255)); dd=ImageDraw.Draw(UY)
for i in range(9):
    if i%2: dd.rectangle((0,i*112/9,170,(i+1)*112/9),fill=(0,56,168))
dd.rectangle((0,0,62,62),fill=(250,250,250)); dd.ellipse((14,14,48,48),fill=(252,209,22),outline=(140,90,20)); dd.rectangle((0,0,169,111),outline=TINTA,width=4)
def partitura(w=420):
    p=Image.new('RGBA',(w,int(w*1.3)),(0,0,0,0)); d=ImageDraw.Draw(p); h=p.height
    d.rectangle((0,0,w-1,h-1),fill=(248,242,226),outline=TINTA,width=4)
    d.text((30,30),'LA CUMPARSITA',font=anton(54),fill=TINTA); d.text((30,100),'tango · 1917',font=tipo(32),fill=ROJO)
    for s in range(5):
        y0=190+s*95
        for k in range(5): d.line((30,y0+k*12,w-30,y0+k*12),fill=(90,80,70),width=2)
        for n in range(6): x=60+n*55; y=y0+((n*37+s*11)%5)*12; d.ellipse((x,y-8,x+20,y+8),fill=TINTA); d.line((x+19,y,x+19,y-45),fill=TINTA,width=3)
    return p
PART=partitura()
def ola_rio(d,t):
    pts=[(x,900+x*-0.35+18*math.sin(x/80+t*2)) for x in range(-10,W+20,12)]
    d.polygon(pts+[(W+20,pts[-1][1]+260),(-10,1160+0)],fill=(120,150,170)); d.line(pts,fill=TINTA,width=4)
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[1]-0.15:
        d.text((80,170),'CASO N.º 014',font=mono(44),fill=ROJO)
        for i,(tx,col,sz) in enumerate([('¿Y SI TE DIJERA QUE',TINTA,86),('LA PALABRA',TINTA,86),('TANGO',ROJO,220),('VIENE DE ÁFRICA?',TINTA,96)]):
            kk=back((t-pt(0,'¿y si')-i*0.45)/0.45)
            if kk>0: centro(d,[270,380,470,740][i]+(1-kk)*30,tx,anton(sz),col)
        pega(img,TAMB,540,1180,back((t-1.0)/0.5)*1.1,4*math.sin(t*10))
    elif t<S[2]-0.15:
        tt=t-S[1]
        centro(d,170,'"TANGO" =',anton(110*back(tt/0.4)),TINTA)
        escribe(d,320,'lugar de reunión',anton(90),ROJO,pt(1,'tango era')+0.3,t,cps=22)
        dibuja(img,TAMBORERO,330,1400,0.85,{'bd':40+25*abs(math.sin(t*8)),'bi':-40-25*abs(math.sin(t*8+1))})
        pega(img,TAMB,330,1220,1.0)
        if t>pt(1,'y así'):
            for k in range(4):
                r=60+((t*120+k*70)%280); d.arc((700-r,1050-r,700+r,1050+r),200,340,fill=ROJO,width=max(2,int(8*(1-r/340))))
        escribe(d,470,'según el historiador',tipo(40),TINTA,S[1]+0.2,t,cps=40)
        escribe(d,530,'Ricardo Rodríguez Molas',anton(60),TINTA,S[1]+0.8,t,cps=40)
    elif t<S[3]-0.15:
        tt=t-S[2]
        centro(d,170,'FINES DEL SIGLO XIX',anton(90*back(tt/0.4)),TINTA)
        ola_rio(d,t)
        k1=back((t-pt(2,'en los'))/0.4)
        if k1>0:
            centro(d,1240,'BUENOS AIRES',anton(60*k1),TINTA,x=300); pega(img,AR,300,1180,0.6*k1)
            centro(d,640,'MONTEVIDEO',anton(60*k1),TINTA,x=800); pega(img,UY,800,580,0.6*k1)
        if t>pt(2,'mezclando'):
            for i,tx in enumerate(['CANDOMBE','HABANERA','MILONGA']):
                kk=back((t-pt(2,'mezclando')-i*0.35)/0.4)
                if kk>0:
                    x=[200,540,880][i]; d.rounded_rectangle((x-170,360,x+170,450),40,fill=(250,247,238),outline=TINTA,width=5)
                    centro(d,370,tx,anton(54*kk),TINTA,x=x)
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,170,'Y OJO...',anton(110*back(tt/0.4)),ROJO)
        pega(img,PART,540,620,back((t-pt(3,'la cumparsita'))/0.5)*0.85,-3)
        if t>pt(3,'la compuso')-0.2:
            dibuja(img,MATOS,lerp(-200,230,ease((t-pt(3,'la compuso')+0.2)/0.6)),1420,0.7,{'bd':30})
        if t>pt(3,'y la estrenó')-0.2:
            dibuja(img,BANDONEONISTA,lerp(1300,820,ease((t-pt(3,'y la estrenó')+0.2)/0.6)),1420,0.7,{'bd':30,'bi':-30})
            pega(img,BANDO,lerp(1300,820,ease((t-pt(3,'y la estrenó')+0.2)/0.6)),1170,0.55+0.1*math.sin(t*4))
        if t>pt(3,'la compuso'): escribe(d,1440,'compositor uruguayo',tipo(36),(0,56,168),pt(3,'la compuso'),t,x=250)
        if t>pt(3,'y la estrenó'): escribe(d,1440,'orquesta argentina',tipo(36),(60,120,180),pt(3,'y la estrenó'),t,x=830)
    elif t<S[5]-0.15:
        tt=t-S[4]
        if t<pt(4,'en dos mil'):
            centro(d,170,'LA DISPUTA',anton(110*back(tt/0.4)),TINTA)
            tug=12*math.sin(t*5)
            pega(img,AR,170+tug,700,0.9); pega(img,UY,910+tug,700,0.9)
            d.line((260+tug,720,820+tug,720),fill=(150,110,60),width=12)
            centro(d,780,'TANGO',anton(120),ROJO,x=540+tug)
        else:
            centro(d,170,'2009',anton(170*back((t-pt(4,'en dos mil'))/0.4)),TINTA)
            pega(img,AR,370,560,0.8); pega(img,UY,710,560,0.8)
            kk=back((t-pt(4,'le pidieron'))/0.5)
            if kk>0:
                d.ellipse((540-200*kk,960-200*kk,540+200*kk,960+200*kk),outline=(30,80,160),width=10)
                centro(d,870,'UNESCO',anton(80*kk),(30,80,160)); centro(d,980,'patrimonio de',tipo(38*kk),TINTA); centro(d,1030,'la humanidad',tipo(38*kk),TINTA)
    else:
        tt=t-S[5]; fin=pt(5,'¿de qué')
        if t<fin:
            sello(img,'VERSIÓN DISCUTIDA',(tt-0.1)/0.8,540,330,-6,105)
            if t>pt(5,'el tango'):
                pega(img,AR,330,750,1.0); pega(img,UY,750,750,1.0)
                centro(d,900,'LAS DOS ORILLAS',anton(90),TINTA)
        else:
            cierre(img,d,t-fin+0.4,'¿DE QUÉ ORILLA SOS?','Comentá abajo')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); print([round(s,2) for s in S],round(TOTAL,1))
        for i,f in enumerate(FR): print(i,[(round(a,1),x) for a,b,x in f])
        sys.exit()
    golpes=[S[5]-0.1+0.27]
    render(frame,TOTAL,CASO,S,'tango_animado.mp4',golpes)
