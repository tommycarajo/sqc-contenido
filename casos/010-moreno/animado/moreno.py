import sys, math
sys.path.insert(0,'/home/claude/sqc-contenido/motor')
import anim_base; anim_base.TEMPO=1.13
from anim_base import *
from titeres import MORENO, MANUEL, CAPITAN, SAAVEDRA, dibuja
from PIL import Image, ImageDraw, ImageOps
CASO='/home/claude/sqc-contenido/casos/010-moreno'
S,D,FR=tiempos(CASO); TOTAL=S[-1]+D[-1]+1.5
def ph(i,j): return S[i]+FR[i][j][0]
BASE=papel()
MAR=(62,86,112); MAR2=(84,112,140); MADERA=(110,72,44); MADERA2=(80,52,32)
def olas(d,y,t,col=MAR,amp=18,top=None):
    pts=[(x, y+amp*math.sin(x/70+t*2.2)+6*math.sin(x/23-t*3)) for x in range(-10,W+20,12)]
    d.polygon(pts+[(W+20,H),(-10,H)],fill=col)
    d.line(pts,fill=TINTA,width=4)
def _barco():
    b=Image.new('RGBA',(700,620),(0,0,0,0)); d=ImageDraw.Draw(b)
    d.polygon([(40,440),(660,440),(590,560),(110,560)],fill=MADERA,outline=TINTA,width=6)
    d.line((70,470,630,470),fill=MADERA2,width=6)
    for x in (230,450):
        d.rectangle((x-8,60,x+8,445),fill=MADERA2,outline=TINTA,width=3)
        d.polygon([(x-130,100),(x+130,100),(x+150,250),(x-150,250)],fill=(246,240,224),outline=TINTA,width=4)
        d.polygon([(x-110,270),(x+110,270),(x+130,410),(x-130,410)],fill=(246,240,224),outline=TINTA,width=4)
    d.polygon([(458,40),(540,58),(458,76)],fill=(200,40,40),outline=TINTA,width=3)
    return b
BARCO=_barco()
def barco(img,cx,cy,esc,t,fase=0):
    pega(img,BARCO,cx,cy,esc,3*math.sin(t*1.6+fase))
def union_jack(w,h):
    u=Image.new('RGBA',(w,h),(1,33,105,255)); d=ImageDraw.Draw(u)
    d.line((0,0,w,h),fill='white',width=h//5); d.line((0,h,w,0),fill='white',width=h//5)
    d.line((0,0,w,h),fill=(200,16,46),width=h//14); d.line((0,h,w,0),fill=(200,16,46),width=h//14)
    d.rectangle((w/2-h/6,0,w/2+h/6,h),fill='white'); d.rectangle((0,h/2-h/6,w,h/2+h/6),fill='white')
    d.rectangle((w/2-h/10,0,w/2+h/10,h),fill=(200,16,46)); d.rectangle((0,h/2-h/10,w,h/2+h/10),fill=(200,16,46))
    d.rectangle((0,0,w-1,h-1),outline=TINTA,width=4); return u
FARDO=union_jack(300,110)
def camarote(d):
    d.rectangle((0,0,W,H),fill=(120,84,56))
    for y in range(0,H,90): d.line((0,y,W,y),fill=MADERA2,width=4)
    d.ellipse((800,560,960,720),fill=(40,60,90),outline=TINTA,width=10)   # ojo de buey
    d.ellipse((818,578,942,702),outline=(150,120,80),width=6)
def litera(d,x,y): 
    d.rectangle((x,y,x+620,y+60),fill=MADERA2,outline=TINTA,width=5)
    d.rectangle((x+10,y-24,x+610,y+4),fill=(230,224,206),outline=TINTA,width=3)
def frasco(lbl,w=170):
    f=Image.new('RGBA',(w,int(w*1.7)),(0,0,0,0)); d=ImageDraw.Draw(f); h=f.height
    d.rectangle((w*0.36,0,w*0.64,h*0.16),fill=(120,90,60),outline=TINTA,width=4)
    d.rounded_rectangle((w*0.08,h*0.15,w*0.92,h*0.98),30,fill=(70,110,90),outline=TINTA,width=5)
    d.rectangle((w*0.14,h*0.45,w*0.86,h*0.78),fill=(246,238,214),outline=TINTA,width=3)
    for j,l in enumerate(lbl.split('\n')):
        ff=anton(w*0.15); tw=d.textlength(l,font=ff); d.text(((w-tw)/2,h*0.48+j*w*0.17),l,font=ff,fill=TINTA)
    return f
FRASCO=frasco('TÁRTARO\nEMÉTICO')
def cara(p):
    im=Image.open(p).convert('RGB'); return im
LIBRO=Image.open(CASO+'/imagenes/candidatas/Car_tula_Vida_y_Memorias_Mariano_Moreno.jpg').convert('RGBA')
LIBRO=ImageOps.expand(LIBRO.convert('RGB'),border=10,fill=(250,246,236)).convert('RGBA').resize((480,int(480*608/419)))
def mano_escribe(t): return {'bd':25+12*math.sin(t*9)}
def frame(t):
    img=BASE.copy(); d=ImageDraw.Draw(img)
    # 0 gancho
    if t<S[1]-0.15:
        olas(d,1250,t,MAR2,14); barco(img,540,1000,1.05,t); olas(d,1330,t+1,MAR,20)
        d.text((80,170),'CASO N.º 010',font=mono(44),fill=ROJO)
        for i,(tx,col,s) in enumerate([('¿ENVENENARON A',TINTA,118),('MORENO',ROJO,190),('EN ALTA MAR?',TINTA,118)]):
            kk=back((t-ph(0,1)-i*0.3)/0.45)
            if kk>0: centro(d,250+[0,140,350][i]+(1-kk)*40,tx,anton(s),col)
    # 1 1811 viaje
    elif t<S[2]-0.15:
        tt=t-S[1]
        k=back(tt/0.4); centro(d,170,'1811',anton(200*k),TINTA)
        if t<ph(1,3)+0.2:
            ang={'bd':110+25*math.sin(t*6) if t>ph(1,1) else 0}
            dibuja(img,MORENO,lerp(-300,330,ease((t-S[1]-0.3)/0.7)),1400,1.15,ang)
            escribe(d,560,'MARIANO MORENO',anton(70),TINTA,ph(1,1),t,x=760)
            escribe(d,660,'secretario de la',tipo(42),TINTA,ph(1,2),t,x=760)
            escribe(d,715,'Primera Junta',tipo(42),TINTA,ph(1,2)+0.4,t,x=760)
        else:
            p=inout((t-ph(1,3)-0.2)/(S[2]-ph(1,3)-0.6))
            centro(d,440,'BUENOS AIRES',mono(40),TINTA,x=200); centro(d,440,'LONDRES',mono(40),TINTA,x=880)
            for x in range(200,881,40): 
                if x<200+680*p: d.line((x,510,x+20,510),fill=ROJO,width=6)
            d.ellipse((185,495,215,525),fill=TINTA); d.ellipse((865,495,895,525),fill=TINTA)
            olas(d,1250,t,MAR2,14); barco(img,lerp(240,840,p),1000,0.75,t); olas(d,1330,t+1,MAR,20)
            escribe(d,620,'misión diplomática',tipo(46),TINTA,ph(1,3)+0.4,t)
    # 2 nunca llegó
    elif t<S[3]-0.15:
        tt=t-S[2]
        if t<ph(2,2)+0.1:
            camarote(d); litera(d,200,1180)
            dibuja(img,MORENO,505,1170,1.0,{},rot=90)
            centro(d,170,'NUNCA LLEGÓ',anton(140*back(tt/0.4)),(246,240,224))
            escribe(d,410,'murió a bordo',tipo(54),(246,240,224),ph(2,1),t)
        else:
            tt=t-ph(2,2); centro(d,170,'AL MAR',anton(140*back(tt/0.4)),TINTA)
            p=ease((tt-0.6)/1.6)
            olas(d,1150,t,MAR2,14)
            barco(img,760,880,1.0,t)
            if p<1:
                pega(img,FARDO,lerp(470,300,p),lerp(1000,1230,p*p),0.8,lerp(0,-35,p))
            else:
                r=(tt-2.2)*220
                if r<260: d.ellipse((300-r,1230-r*0.25,300+r,1230+r*0.25),outline=(240,240,236),width=6)
            olas(d,1260,t+1,MAR,20)
            escribe(d,400,'envuelto en una bandera británica',tipo(44),TINTA,ph(2,2)+1.0,t,cps=40)
    # 3 hermano y capitán
    elif t<S[4]-0.15:
        tt=t-S[3]; camarote(d); litera(d,230,1260)
        dibuja(img,MORENO,535,1250,0.9,{},rot=90)
        d.rectangle((40,1060,300,1120),fill=MADERA2,outline=TINTA,width=5)
        dibuja(img,MANUEL,lerp(-200,170,ease(tt/0.6)),1350,0.85,mano_escribe(t) if t>ph(3,2) else {})
        if t>ph(3,0)+0.2: escribe(d,200,'SU HERMANO MANUEL',anton(80),(246,240,224),ph(3,0)+0.2,t)
        if t>ph(3,1): escribe(d,310,'viajaba con él',tipo(46),(246,240,224),ph(3,1),t)
        if t>ph(3,2)-0.4:
            kc=ease((t-ph(3,2)+0.4)/0.7)
            reach=ease((t-ph(3,2)-1.0)/0.8)
            cx=lerp(1300,880,kc)
            dibuja(img,CAPITAN,cx,1350,0.95,{'bi':-75*reach})
            if reach>0 and t<ph(3,3)-0.1: pega(img,FRASCO,cx-150-170*reach,1035,0.5)
            escribe(d,420,'"dosis excesiva"',tipo(56),(246,240,224),ph(3,2)+0.6,t)
        if t>ph(3,3)-0.1:
            pega(img,FRASCO,540,820,1.3*back((t-ph(3,3)+0.1)/0.45),-6)
        if t>ph(3,2)+1.5: escribe(d,500,'según su hermano Manuel',tipo(40),(246,240,224),ph(3,2)+1.5,t)
    # 4 versiones
    elif t<S[5]-0.15:
        tt=t-S[4]; d.line((540,420,540,1360),fill=TINTA,width=4)
        centro(d,170,'DOS VERSIONES',anton(110*back(tt/0.4)),TINTA)
        if t>ph(4,1)-0.3:
            dibuja(img,SAAVEDRA,lerp(-200,270,ease((t-ph(4,1)+0.3)/0.6)),1300,0.85,{'bd':30*math.sin(t*2)})
            centro(d,400,'¿VENENO?',anton(96*back((t-ph(4,1))/0.4)),ROJO,x=270)
            escribe(d,1320,'Cornelio Saavedra,',tipo(38),TINTA,ph(4,2),t,x=270)
            escribe(d,1370,'su rival',tipo(38),TINTA,ph(4,2)+0.6,t,x=270)
            escribe(d,1430,'(algunos historiadores)',tipo(30),TINTA,ph(4,2)+1.0,t,x=270)
        if t>ph(4,3)-0.2:
            centro(d,400,'¿ERROR?',anton(96*back((t-ph(4,3))/0.4)),TINTA,x=810)
            pega(img,FRASCO,810,860,1.1*back((t-ph(4,4)+0.2)/0.45),5+3*math.sin(t*3))
            escribe(d,1320,'remedio mal dado',tipo(38),TINTA,ph(4,4),t,x=810)
            escribe(d,1430,'(otros historiadores)',tipo(30),TINTA,ph(4,4)+0.5,t,x=810)
    # 5 pero ojo
    elif t<S[6]-0.15:
        tt=t-S[5]
        centro(d,170,'PERO OJO',anton(130*back(tt/0.4)),ROJO)
        pega(img,LIBRO,640,720,0.85*back((tt-0.4)/0.5),3)
        dibuja(img,MANUEL,lerp(-200,170,ease((tt-0.5)/0.6)),1130,0.62,mano_escribe(t))
        escribe(d,1180,'según la investigadora Daniela Paolini',tipo(34),TINTA,ph(5,1),t,cps=45)
        escribe(d,1230,'(Universidad de Cádiz)',tipo(34),TINTA,ph(5,1)+0.8,t,cps=45)
        if t>ph(5,2): escribe(d,1310,'un libro para reivindicarlo',anton(66),ROJO,ph(5,2)+0.6,t)
    # 6 veredicto + cierre
    else:
        tt=t-S[6]
        if t<ph(6,3)-0.1:
            centro(d,250,'VEREDICTO',anton(110),TINTA)
            sello(img,'SIN CONFIRMAR',(t-ph(6,1)+0.15)/0.8,540,700,-7,120)
            if t>ph(6,2): centro(d,1020,'¿CRIMEN O ERROR?',anton(110*back((t-ph(6,2))/0.4)),TINTA)
        else:
            cierre(img,d,t-ph(6,3)+0.6,'¿CRIMEN O ERROR?','Comentá abajo')
    subtitulos(d,t,S,FR)
    return img
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[frame(float(s)).resize((360,640)) for s in sys.argv[1:]]
        c=Image.new('RGB',(365*min(5,len(ims)),645*((len(ims)+4)//5)),'white')
        for i,im in enumerate(ims): c.paste(im,((i%5)*365,(i//5)*645))
        c.save('hoja.jpg'); sys.exit()
    golpes=[S[1]+0.05,ph(6,1)-0.15+0.27]
    render(frame,TOTAL,CASO,S,'moreno_animado.mp4',golpes)
