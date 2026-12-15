import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.08
anim_base.REEMPLAZOS=[('Caso quince','Caso 15'),('mil novecientos veintiocho','1928'),('veinticuatro de septiembre','24 de septiembre'),('catorce años','14 años')]
from anim_base import *
from titeres import personaje, dibuja
from PIL import Image, ImageDraw
CASO='/home/claude/sqc-contenido/casos/015-colectivo'
S,D,FR=tiempos(CASO); CTA,CTD=cta(CASO); T_CTA=S[-1]+D[-1]+0.25; TOTAL=T_CTA+CTD+1.3
def pt(i,pre):
    for a,b,x in FR[i]:
        if x.lower().startswith(pre.lower()): return S[i]+a
    return S[i]
BASE=papel(); BL=(250,250,246)
TAX=[personaje(piel=p,pelo=h,saco=s,sombrero='gorra',patillas=False,pantalon=(60,56,52),corbata=(240,236,226)) for p,h,s in [((230,196,160),(40,30,24),(70,60,50)),((220,184,150),(90,60,40),(50,56,70)),((236,206,176),(30,26,22),(90,70,50))]]
def auto(color=(30,30,34),w=520,texto=None,taxi=False):
    a=Image.new('RGBA',(w,int(w*0.6)),(0,0,0,0)); d=ImageDraw.Draw(a); h=a.height
    d.rounded_rectangle((w*0.05,h*0.35,w*0.95,h*0.78),20,fill=color,outline=TINTA,width=5)
    d.polygon([(w*0.2,h*0.36),(w*0.3,h*0.05),(w*0.72,h*0.05),(w*0.82,h*0.36)],fill=color,outline=TINTA)
    for x0,x1 in ((0.32,0.5),(0.53,0.72)): d.rectangle((w*x0,h*0.12,w*x1,h*0.33),fill=(190,215,230),outline=TINTA,width=3)
    for cx in (0.25,0.75): d.ellipse((w*cx-w*0.1,h*0.62,w*cx+w*0.1,h*0.98),fill=(25,25,25),outline=TINTA,width=4); d.ellipse((w*cx-w*0.04,h*0.73,w*cx+w*0.04,h*0.87),fill=(180,180,180))
    if taxi: d.rectangle((w*0.44,0,w*0.56,h*0.06),fill=(240,200,40),outline=TINTA,width=3)
    if texto: d.text((w*0.12,h*0.44),texto,font=tipo(int(w*0.045)),fill=BL)
    return a
TAXI=auto((30,30,34),taxi=True); TAXI_T=auto((30,30,34),texto='LACARRA - 1RA. JUNTA',taxi=False)
JITNEY=auto((60,50,40),texto='JITNEY 5¢')
def bondi(w=760):
    b=Image.new('RGBA',(w,int(w*0.55)),(0,0,0,0)); d=ImageDraw.Draw(b); h=b.height
    d.rounded_rectangle((w*0.03,h*0.08,w*0.97,h*0.8),30,fill=(200,40,40),outline=TINTA,width=6)
    d.rectangle((w*0.03,h*0.55,w*0.97,h*0.62),fill=(240,200,60))
    for k in range(6): d.rectangle((w*(0.1+k*0.13),h*0.16,w*(0.2+k*0.13),h*0.45),fill=(190,215,230),outline=TINTA,width=3)
    for cx in (0.2,0.8): d.ellipse((w*cx-w*0.08,h*0.66,w*cx+w*0.08,h*0.98),fill=(25,25,25),outline=TINTA,width=4)
    # fileteado
    for k in range(5):
        x=w*(0.12+k*0.18); d.arc((x-40,h*0.62,x+40,h*0.8),180,360,fill=(240,200,60),width=5); d.ellipse((x-8,h*0.68,x+8,h*0.74),fill=(60,140,80))
    d.text((w*0.08,h*0.66),'',font=tipo(20),fill=BL); return b
BONDI=bondi()
def cafe(d):
    d.rectangle((140,620,940,680),fill=(110,72,44),outline=TINTA,width=5); d.rectangle((500,680,580,1000),fill=(80,52,32))
    for x in (330,540,750): d.ellipse((x-40,570,x+40,620),fill=BL,outline=TINTA,width=4); d.rectangle((x-30,550,x+30,600),fill=BL,outline=TINTA,width=4)
    d.rectangle((300,300,780,390),fill=(250,247,238),outline=TINTA,width=5); centro(d,310,'CAFÉ LA MONTAÑA',anton(56),TINTA)
def calle(d,y=1300):
    d.rectangle((0,y,W,y+200),fill=(110,110,115)); d.line((0,y,W,y),fill=TINTA,width=5)
    for x in range(0,W,160): d.rectangle((x+40,y+95,x+120,y+105),fill=BL)
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    if t<S[1]-0.15:
        d.text((80,170),'CASO N.º 015',font=mono(44),fill=ROJO)
        calle(d,1260); pega(img,BONDI,lerp(1500,540,ease((t-0.2)/1.4)),1120,1.0,1.5*math.sin(t*8))
        for i,(tx,col,sz) in enumerate([('¿Y SI TE DIJERA QUE',TINTA,86),('EL COLECTIVO',ROJO,150),('NO ES UN',TINTA,104),('INVENTO ARGENTINO?',TINTA,104)]):
            kk=back((t-pt(0,'¿y si')-i*0.4)/0.45)
            if kk>0: centro(d,[270,380,560,690][i]+(1-kk)*30,tx,anton(sz),col)
    elif t<S[2]-0.15:
        tt=t-S[1]
        centro(d,150,'1928 · FLORESTA',anton(90*back(tt/0.4)),TINTA)
        cafe(d)
        for i,P in enumerate(TAX): dibuja(img,P,lerp(-200,260+i*280,ease((tt-0.3-i*0.2)/0.6)),1350,0.7,{'bd':20*math.sin(t*3+i)})
        if t>pt(1,'llevar'):
            escribe(d,1420,'varios pasajeros, precio más bajo',tipo(40),ROJO,pt(1,'llevar'),t,cps=35)
    elif t<S[3]-0.15:
        tt=t-S[2]
        centro(d,170,'24/9/1928',anton(120*back(tt/0.4)),TINTA)
        calle(d,1200)
        if t<pt(2,'con el'):
            pega(img,TAXI,540,1060,1.1)
            sello(img,'SIN PERMISO',(t-pt(2,'sin permiso'))/0.7,540,560,-7,110)
        else:
            x=lerp(540,1500,ease((t-pt(2,'de lacarra'))/2.2)) if t>pt(2,'de lacarra') else 540
            pega(img,TAXI_T,x,1060,1.1)
            escribe(d,560,'recorrido escrito con tiza',tipo(52),TINTA,pt(2,'con el'),t)
            if t>pt(2,'de lacarra'): centro(d,680,'LACARRA → PRIMERA JUNTA',anton(70),ROJO)
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,170,'PERO...',anton(140*back(tt/0.4)),ROJO)
        if t>pt(3,'catorce')-0.2:
            centro(d,400,'1914 · LOS ÁNGELES',anton(90*back((t-pt(3,'catorce')+0.2)/0.4)),TINTA)
            calle(d,1200); pega(img,JITNEY,lerp(-400,540,ease((t-pt(3,'en los'))/1.2)),1060,1.1,1.5*math.sin(t*8))
        if t>pt(3,'ya circulaban'): escribe(d,560,'los "jitneys"',anton(90),ROJO,pt(3,'ya circulaban'),t)
        escribe(d,320,'según la revista Todo es Historia',tipo(36),TINTA,S[3]+0.3,t,cps=40)
    elif t<S[5]-0.15:
        tt=t-S[4]
        centro(d,170,'LO ARGENTINO',anton(120*back(tt/0.4)),TINTA)
        calle(d,1250); pega(img,BONDI,540,1050,1.2*back((t-pt(4,'el colectivo'))/0.5),1.5*math.sin(t*8))
        escribe(d,380,'chasis de camión',anton(80),TINTA,pt(4,'el colectivo')+0.4,t)
        escribe(d,490,'+ fileteado',anton(80),ROJO,pt(4,'con su'),t)
    else:
        tt=t-S[5]; fin=pt(5,'¿vos')
        if t<fin+0.2:
            sello(img,'VERSIÓN DISCUTIDA',(tt-0.1)/0.8,540,600,-6,105)
        else:
            cierre(img,d,t-fin-0.2,'¿VOS LO SABÍAS?','Fuentes en la descripción')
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
    golpes=[pt(2,'sin permiso')+0.27,S[5]-0.1+0.27]
    render(frame,TOTAL,CASO,S,'colectivo_animado.mp4',golpes,extra=[(CTA,T_CTA)])
