import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30; DUR=13
F='/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
anton=lambda s:ImageFont.truetype(F+'Anton-Regular.ttf',s)
mono=lambda s:ImageFont.truetype(F+'IBMPlexMono-Bold.ttf',s)
tipo=lambda s:ImageFont.truetype(F+'SpecialElite-Regular.ttf',s)
PAPEL=(236,226,204); TINTA=(30,26,22); ROJO=(190,30,35); CEL=(117,170,219); BL=(250,250,246)
logo=Image.open('/home/claude/sqc-contenido/marca/sqc_logo_estencil.png').convert('RGBA')
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t)); c=1.7; return 1+(c+1)*(t-1)**3+c*(t-1)**2
import random; random.seed(3)
base=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(base)
for _ in range(9000):
    x,y=random.randrange(W),random.randrange(H); g=random.randint(-14,8)
    d.point((x,y),(PAPEL[0]+g,PAPEL[1]+g,PAPEL[2]+g))
base=base.filter(ImageFilter.GaussianBlur(0.6))
def centro(d,y,txt,f,col):
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=col)
def sello(img,txt,t,y,ang=-8):
    if t<=0: return
    s=2.2-1.2*ease(t*3) if t<1/3 else 1.0
    f=anton(110); tmp=Image.new('RGBA',(1000,260),(0,0,0,0)); dd=ImageDraw.Draw(tmp)
    dd.rounded_rectangle((20,20,980,240),18,outline=ROJO+(230,),width=12)
    w=dd.textlength(txt,font=f); dd.text(((1000-w)/2,52),txt,font=f,fill=ROJO+(230,))
    tmp=tmp.rotate(ang,expand=True,resample=Image.BICUBIC)
    tmp=tmp.resize((int(tmp.width*s),int(tmp.height*s)),Image.BICUBIC)
    a=min(1,t*4); tmp.putalpha(tmp.getchannel('A').point(lambda v:int(v*a)))
    img.paste(tmp,((W-tmp.width)//2,y-tmp.height//2),tmp)
def frame(t):
    img=base.copy(); d=ImageDraw.Draw(img)
    # escena 1: pregunta (0-3.2)
    if t<3.4:
        k=ease((t-0.1)/0.5); d.text((80,330),'CASO N.º 012',font=mono(44),fill=ROJO)
        linea='¿BELGRANO'; y0=620
        for i,(txt,col) in enumerate([('¿BELGRANO',TINTA),('ELIGIÓ LOS',TINTA),('COLORES?',CEL)]):
            kk=back((t-0.3-i*0.35)/0.45)
            if kk<=0: continue
            f=anton(max(8,int(190*(0.6+0.4*kk)))); w=d.textlength(txt,font=f)
            d.text(((W-w)/2,y0+i*230+(1-kk)*60),txt,font=f,fill=col)
        if t>1.9:
            n=int((t-1.9)*28); centro(d,1420,'la escuela dice: "miró el cielo"'[:n],tipo(50),TINTA)
        if t>2.7: 
            x=ease((t-2.7)/0.4); d.line((170,1460,170+740*x,1460),fill=ROJO,width=9)
    # escena 2: línea de tiempo (3.4-8.2)
    elif t<8.4:
        tt=t-3.4; centro(d,240,'ANTES DE LA BANDERA',anton(96),TINTA)
        x0,x1,yl=140,940,1000; L=ease(tt/1.2)
        d.line((x0,yl,x0+(x1-x0)*L,yl),fill=TINTA,width=8)
        hitos=[(0,'1806','Invasiones\ninglesas',0.4),(0.5,'1810','Patricios y\nHúsares',1.5),(1,'1812','Belgrano\nla iza',3.0)]
        for p,an,txt,t0 in hitos:
            k=back((tt-t0)/0.4)
            if k<=0: continue
            cx=x0+(x1-x0)*p; r=26*k
            d.ellipse((cx-r,yl-r,cx+r,yl+r),fill=ROJO)
            f=anton(max(8,int(80*min(1,k)))); w=d.textlength(an,font=f); d.text((cx-w/2,yl-150),an,font=f,fill=TINTA)
            for j,l in enumerate(txt.split('\n')):
                w=d.textlength(l,font=tipo(42)); d.text((cx-w/2,yl+60+j*52),l,font=tipo(42),fill=TINTA)
        # muestras de color cayendo sobre 1810
        k=ease((tt-2.1)/0.6)
        if k>0:
            cx=x0+(x1-x0)*0.5
            for i,c in enumerate([CEL,BL,CEL]):
                y=1300+(1-k)*-500+i*70
                d.rectangle((cx-210,y,cx+210,y+64),fill=c,outline=TINTA,width=3)
            if tt>2.8:
                n=int((tt-2.8)*30); centro(d,1560,'celeste y blanco: ya se usaban'[:n],tipo(52),TINTA)
    # escena 3: bandera + sello (8.4-11.4)
    elif t<11.4:
        tt=t-8.4
        for i,c in enumerate([CEL,BL,CEL]):
            k=ease((tt-i*0.18)/0.5); y=520+i*230
            d.rectangle((90,y,90+900*k,y+230),fill=c)
        if tt>0.5: d.rectangle((90,520,990,1210),outline=TINTA,width=6)
        sello(img,'YA SE USABAN',(tt-0.9)/0.9,1430)
        if tt>1.8:
            n=int((tt-1.8)*40); centro(d,1640,'— según Daniel Balmaceda'[:n],tipo(48),TINTA)
    # escena 4: cierre
    else:
        tt=t-11.4; k=back(tt/0.5)
        if k>0:
            s=int(520*k); lg=logo.resize((s,int(s*logo.height/logo.width)))
            img.paste(lg,((W-lg.width)//2,700),lg)
        if tt>0.6: centro(d,1350,'¿Y vos qué sabías?',anton(90),TINTA)
    return img
os.makedirs('fr',exist_ok=True)
for i in range(DUR*FPS): frame(i/FPS).save(f'fr/{i:04d}.jpg',quality=90)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i','fr/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','prueba_motion.mp4'],check=True)
for s in (2.5,6.5,10.5,12.5): frame(s).resize((360,640)).save(f'p{s}.jpg')
