import json, math, os, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
CASO='/home/claude/sqc-contenido/casos/009-vucetich/'
W,H,FPS=1080,1920,30
F='/home/claude/sqc-contenido/motor/fuentes-tipograficas/'
_fc={}
def fnt(n,s):
    s=max(8,int(s)); k=(n,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(F+n,s)
    return _fc[k]
anton=lambda s:fnt('Anton-Regular.ttf',s); mono=lambda s:fnt('IBMPlexMono-Bold.ttf',s); tipo=lambda s:fnt('SpecialElite-Regular.ttf',s)
PAPEL=(236,226,204); TINTA=(30,26,22); ROJO=(176,28,32); CEL=(117,170,219)
def cl(t): return max(0.0,min(1.0,t))
def ease(t): t=cl(t); return 1-(1-t)**3
def back(t):
    t=cl(t); c=1.7; return 1+(c+1)*(t-1)**3+c*(t-1)**2
# ---- audio / tiempos ----
GAP=0.35; S=[]; D=[]; t=0.4
for i in range(1,8):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',CASO+f'voz/l{i}.mp3'],capture_output=True,text=True).stdout)
    S.append(t); D.append(d); t+=d+GAP
TOTAL=S[-1]+D[-1]+1.2
FR=json.load(open(CASO+'produccion/frases.json'))
def ph(i,j): return S[i]+FR[i][j][0]   # inicio de la frase j de la línea i
# ---- imágenes ----
logo=Image.open('/home/claude/sqc-contenido/marca/sqc_logo_estencil.png').convert('RGBA')
def cameo(path,box,w):
    im=Image.open(path).convert('L').crop(box); im=ImageOps.autocontrast(im,1)
    sep=Image.merge('RGB',[im.point(lambda v:int(v*0.95+20)),im.point(lambda v:int(v*0.85+14)),im.point(lambda v:int(v*0.68+8))])
    h=int(w*sep.height/sep.width); sep=sep.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).ellipse((0,0,w-1,h-1),fill=255)
    pad=22; out=Image.new('RGBA',(w+2*pad+30,h+2*pad+30),(0,0,0,0))
    sh=Image.new('L',out.size,0); ImageDraw.Draw(sh).ellipse((pad+14,pad+18,pad+w+14+pad,pad+h+18+pad),fill=110)
    out.paste((0,0,0,255),(0,0),sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(out).ellipse((4,4,w+2*pad-4,h+2*pad-4),fill=(248,244,234,255))
    out.paste(sep,(pad,pad),m); return out
VUC=cameo(CASO+'imagenes/candidatas/Photo_of_Juan_Vucetich.jpg',(60,30,420,430),430)
GAL=cameo(CASO+'animado/candidatas/Sir_Francis_Galton_circa_1890.jpg',(170,170,820,900),430)
hu=Image.open(CASO+'imagenes/huella1892.jpg').convert('L')
def huella(w,col):
    h=hu.resize((w,int(w*hu.height/hu.width)),Image.LANCZOS)
    a=h.point(lambda v:255 if v<110 else (0 if v>200 else int((200-v)*2.8)))
    out=Image.new('RGBA',h.size,col+(255,)); out.putalpha(a); return out
HU_T=huella(560,TINTA); HU_R=huella(230,ROJO); HU_F=huella(150,TINTA)
random.seed(3)
base=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(base)
for _ in range(9000):
    x,y=random.randrange(W),random.randrange(H); g=random.randint(-14,8); d.point((x,y),(PAPEL[0]+g,PAPEL[1]+g,PAPEL[2]+g))
base=base.filter(ImageFilter.GaussianBlur(0.6))
# ---- helpers ----
def centro(d,y,txt,f,col,x=W/2):
    w=d.textlength(txt,font=f); d.text((x-w/2,y),txt,font=f,fill=col)
def escribe(d,y,txt,f,col,t0,t,cps=32,x=W/2):
    if t<t0: return
    centro(d,y,txt[:int((t-t0)*cps)+1],f,col,x)
def pega(img,el,cx,cy,k=1.0,rot=0,alpha=1.0):
    if k<=0.01 or alpha<=0: return
    e=el
    if rot: e=e.rotate(rot,expand=True,resample=Image.BICUBIC)
    if k!=1: e=e.resize((max(1,int(e.width*k)),max(1,int(e.height*k))),Image.BICUBIC)
    if alpha<1: e=e.copy(); e.putalpha(e.getchannel('A').point(lambda v:int(v*alpha)))
    img.paste(e,(int(cx-e.width/2),int(cy-e.height/2)),e)
_sc={}
def sello_img(txt,size=110):
    if txt in _sc: return _sc[txt]
    f=anton(size); tw=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+120
    tmp=Image.new('RGBA',(tw,size+150),(0,0,0,0)); dd=ImageDraw.Draw(tmp)
    dd.rounded_rectangle((10,10,tw-10,size+140),18,outline=ROJO+(235,),width=12)
    dd.text((60,42),txt,font=f,fill=ROJO+(235,))
    # desgaste
    a=np.array(tmp); n=np.random.default_rng(len(txt)).random(a.shape[:2])<0.10; a[n,3]=(a[n,3]*0.25).astype(np.uint8)
    _sc[txt]=Image.fromarray(a); return _sc[txt]
def sello(img,txt,t,cx,cy,ang=-8,size=110):
    if t<=0: return
    k=2.3-1.3*ease(t*3)
    pega(img,sello_img(txt,size),cx,cy,k,ang,min(1,t*4))
def entra_x(t,desde,hasta): return desde+(hasta-desde)*ease(t)
STAMPS=[]  # tiempos de golpe para sfx
def sub(img,d,t):
    for i in range(7):
        for (a,b,txt) in FR[i]:
            if S[i]+a<=t<S[i]+b+0.15:
                f=fnt('IBMPlexMono-Bold.ttf',40); lines=[]; cur=''
                for w_ in txt.split():
                    if d.textlength(cur+' '+w_,font=f)>900: lines.append(cur); cur=w_
                    else: cur=(cur+' '+w_).strip()
                lines.append(cur); y=1560-len(lines)*26
                for j,l in enumerate(lines):
                    w=d.textlength(l,font=f); x=(W-w)/2
                    d.rectangle((x-14,y+j*56-6,x+w+14,y+j*56+50),fill=(20,18,16))
                    d.text((x,y+j*56),l,font=f,fill=(250,246,236))
                return
def ficha(n):
    c=Image.new('RGBA',(250,160),(0,0,0,0)); dd=ImageDraw.Draw(c)
    dd.rectangle((4,4,246,156),fill=(250,246,232),outline=TINTA,width=3)
    dd.text((16,14),f'FICHA N.º {n}',font=mono(24),fill=TINTA); dd.line((16,48,234,48),fill=ROJO,width=3)
    for k in range(4): dd.rectangle((16+k*56,62,62+k*56,140),outline=(120,110,95),width=2)
    c.paste(HU_F.resize((40,46)),(19,80),HU_F.resize((40,46))); return c
FICHAS=[ficha(i) for i in range(1,24)]
def puerta(img,d,x,y,k):
    w,h=380,820; y=y+(1-k)*80
    d.rectangle((x,y,x+w,y+h),fill=(120,78,48),outline=TINTA,width=6)
    for (a,b,c_,e) in [(40,50,340,360),(40,420,340,780)]: d.rectangle((x+a,y+b,x+c_,y+e),outline=(80,50,30),width=6)
    d.ellipse((x+w-70,y+430,x+w-40,y+460),fill=(200,170,80))
def lupa(img,d,cx,cy):
    d.line((cx+80,cy+80,cx+170,cy+170),fill=TINTA,width=26)
    d.ellipse((cx-100,cy-100,cx+100,cy+100),outline=TINTA,width=16)
def frame(t):
    img=base.copy(); d=ImageDraw.Draw(img)
    # ----- L1: gancho -----
    if t<S[1]-0.15:
        d.text((80,250),'CASO N.º 009',font=mono(44),fill=ROJO)
        rev=ease((t-0.1)/1.8); hh=int(HU_T.height*rev)
        if hh>0:
            cut=HU_T.crop((0,0,HU_T.width,hh)); img.paste(cut,((W-HU_T.width)//2,330),cut)
            if rev<1: d.line((240,330+hh,840,330+hh),fill=ROJO,width=5)
        for i,(tx,col) in enumerate([('¿LAS HUELLAS DIGITALES',TINTA),('SON UN INVENTO',TINTA),('ARGENTINO?',ROJO)]):
            kk=back((t-ph(0,1)-i*0.3)/0.45)
            if kk>0: centro(d,1020+i*165+(1-kk)*50,tx,anton(112 if i<2 else 165),col)
    # ----- L2: 1891 La Plata -----
    elif t<S[2]-0.15:
        tt=t-S[1]
        k=back(tt/0.4); centro(d,200,'1891',anton(220*k),TINTA)
        escribe(d,480,'LA PLATA',mono(56),ROJO,S[1]+0.6,t)
        pega(img,VUC,entra_x((t-ph(1,1)-0.2)/0.6,1400,760),900,1.0,-4+math.sin(t*1.5)*1.2)
        escribe(d,1180,'Juan Vucetich, policía',tipo(44),TINTA,ph(1,1)+0.8,t,x=760)
        nF=int(cl((t-ph(1,2)-0.8)/2.6)*14)
        for i in range(nF):
            ki=ease((t-ph(1,2)-0.8-i*0.18)/0.3)
            pega(img,FICHAS[i],250+(i%2)*14,1300-i*26-(1-ki)*400,1.0,(i*37%11)-5)
    # ----- L3: Necochea 1892 -----
    elif t<S[3]-0.15:
        tt=t-S[2]
        centro(d,190,'1892 · NECOCHEA',anton(120*back(tt/0.4)),TINTA)
        puerta(img,d,110,480,ease(tt/0.5))
        kb=ease((t-ph(2,2)-0.6)/0.4)
        if kb>0: pega(img,HU_R,300,900,1.0,12,kb)
        kf=ease((t-ph(2,2)-1.0)/0.5)
        if kf>0: pega(img,FICHAS[0],790+(1-kf)*400,900,1.6,3)
        if t>ph(2,2)+1.4:
            p=ease((t-ph(2,2)-1.4)/1.2); lupa(img,d,300+(780-300)*p,900+math.sin(p*math.pi)*-120)
        sello(img,'CASO RESUELTO',(t-ph(2,3)+0.2)/0.8,560,1280,-7)
        if t>ph(2,3)+0.1: escribe(d,1400,'el primero del mundo, según la Policía bonaerense',tipo(36),TINTA,ph(2,3)+0.1,t,cps=40)
    # ----- L4: Galton -----
    elif t<S[4]-0.15:
        tt=t-S[3]
        centro(d,200,'PERO...',anton(150*back(tt/0.4)),TINTA)
        pega(img,VUC,entra_x(tt/0.5,760,800),900,entra_x(tt/0.5,1.0,0.72),-4)
        pega(img,GAL,entra_x((t-ph(3,1))/0.6,-400,290),880,0.85,4+math.sin(t*1.4)*1.2)
        if t>ph(3,1)+0.5:
            escribe(d,1160,'FRANCIS GALTON',anton(60),TINTA,ph(3,1)+0.5,t,x=290)
            escribe(d,1240,'británico',tipo(42),TINTA,ph(3,1)+0.9,t,x=290)
            p=ease((t-ph(3,1)-0.9)/0.7)
            if p>0:
                x0,x1=470,470+(150*p); d.line((x0,880,x1,880),fill=ROJO,width=12)
                if p>0.95: d.polygon([(x1+10,880),(x1-25,855),(x1-25,905)],fill=ROJO)
            escribe(d,1340,'Vucetich partió de sus trabajos',tipo(44),ROJO,ph(3,1)+1.4,t)
    # ----- L5: el sistema -----
    elif t<S[5]-0.15:
        tt=t-S[4]
        centro(d,190,'LO ARGENTINO:',anton(110*back(tt/0.4)),TINTA)
        centro(d,320,'EL SISTEMA',anton(150*back((tt-0.3)/0.4)),ROJO)
        # fichero con cajones
        x0,y0=190,560; d.rectangle((x0,y0,x0+700,y0+700),fill=(98,70,46),outline=TINTA,width=6)
        for r in range(2):
            for c in range(2):
                bx,by=x0+30+c*340,y0+30+r*340; d.rectangle((bx,by,bx+300,by+300),fill=(140,100,66),outline=TINTA,width=4)
                d.rectangle((bx+110,by+130,bx+190,by+160),fill=(210,190,140),outline=TINTA,width=3)
        for i in range(10):
            p=ease((tt-0.8-i*0.32)/0.55)
            if 0<p<1:
                c,r=i%2,(i//2)%2; tx,ty=x0+30+c*340+150,y0+30+r*340+150
                pega(img,FICHAS[i],540+(tx-540)*p,1450+(ty-1500)*p,1.0-0.5*p,(1-p)*20)
        if t>ph(4,1): escribe(d,1360,'"el primero que funcionó"',tipo(46),TINTA,ph(4,1),t)
        if t>ph(4,1)+0.4: escribe(d,1425,'según la Biblioteca de Medicina de EE.UU.',tipo(34),TINTA,ph(4,1)+0.6,t,cps=45)
    # ----- L6: veredicto -----
    elif t<S[6]-0.15:
        tt=t-S[5]
        d.line((540,260,540,1250),fill=TINTA,width=4)
        k1=back((t-ph(5,2))/0.5) if len(FR[5])>2 else back((tt-1.6)/0.5)
        centro(d,250,'LA IDEA',anton(90),TINTA,x=270); centro(d,250,'EL MÉTODO',anton(90),TINTA,x=810)
        pega(img,GAL,270,680,0.6*max(k1,0.001) if k1>0 else 0,3)
        pega(img,VUC,810,680,0.6*max(k1,0.001) if k1>0 else 0,-3)
        if k1>0:
            centro(d,960,'EUROPEA',anton(96*k1),TINTA,x=270); centro(d,960,'ARGENTINO',anton(96*k1),ROJO,x=810)
        sello(img,'VERSIÓN DISCUTIDA',(tt-0.25)/0.8,540,1300,-6,105)
    # ----- L7: cierre -----
    else:
        tt=t-S[6]; k=back(tt/0.5)
        if k>0: s=int(520*k); lg=logo.resize((s,int(s*logo.height/logo.width))); img.paste(lg,((W-lg.width)//2,520),lg)
        if tt>0.3: centro(d,1120,'¿LO SABÍAS?',anton(120*back((tt-0.3)/0.4)),TINTA)
        if tt>0.8: escribe(d,1300,'Fuentes en la descripción',tipo(46),TINTA,S[6]+0.8,t)
    sub(img,d,t)
    return img
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        for s in sys.argv[1:]: frame(float(s)).resize((360,640)).save(f'p_{s}.jpg')
        print([round(x,2) for x in S]); sys.exit()
    os.makedirs('fr',exist_ok=True)
    N=int(TOTAL*FPS)
    for i in range(N): frame(i/FPS).save(f'fr/{i:05d}.jpg',quality=88)
    # audio
    SR=44100; NS=int(TOTAL*SR); voice=np.zeros(NS,np.float32)
    for i in range(7):
        raw=subprocess.run(['ffmpeg','-loglevel','error','-i',CASO+f'voz/l{i+1}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
        v=np.frombuffer(raw,np.float32); a=int(S[i]*SR); voice[a:a+len(v)]+=v[:NS-a]
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i','/home/claude/sqc-contenido/musica/opera-of-masks-and-oaths_djovan.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    m=np.frombuffer(raw,np.float32); m=np.tile(m,int(np.ceil(NS/len(m))))[:NS]; m=m/(np.sqrt(np.mean(m**2))+1e-9)*0.075
    x=np.arange(NS)/SR; m=m*np.minimum(1,x)*np.minimum(1,(TOTAL-x)/2)
    env=np.convolve(np.abs(voice),np.ones(SR//10)/(SR//10),mode='same'); duck=1-0.7*np.clip(env/(np.percentile(env[env>0],60)+1e-9),0,1)
    sfx=np.zeros(NS,np.float32); rng=np.random.default_rng(1)
    def thud(at):
        n=int(0.35*SR); xx=np.arange(n)/SR; s=(0.9*np.sin(2*np.pi*70*xx)*np.exp(-xx/0.07)+0.5*rng.standard_normal(n)*np.exp(-xx/0.02)).astype(np.float32)
        a=int(at*SR); sfx[a:a+n]+=s[:max(0,NS-a)]
    for at in [S[1]+0.05,S[2]+0.05,ph(2,3)-0.2+0.27,S[5]+0.25+0.27]: thud(at)
    mix=voice+0.5*sfx+m*duck; mix=mix/max(1,np.abs(mix).max()*1.05)
    (mix*32767).astype(np.int16).tofile('mix.raw')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i','fr/%05d.jpg','-f','s16le','-ar',str(SR),'-ac','1','-i','mix.raw','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','vucetich_animado.mp4'],check=True)
