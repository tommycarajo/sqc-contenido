"""Base para Reels animados SQC: papel, tipografías, sellos, subtítulos, tiempos de voz y mezcla de audio."""
import json, os, random, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F=os.path.join(RAIZ,'motor/fuentes-tipograficas/')
_fc={}
def fnt(n,s):
    s=max(8,int(s)); k=(n,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(F+n,s)
    return _fc[k]
anton=lambda s:fnt('Anton-Regular.ttf',s); mono=lambda s:fnt('IBMPlexMono-Bold.ttf',s); tipo=lambda s:fnt('SpecialElite-Regular.ttf',s)
PAPEL=(236,226,204); TINTA=(30,26,22); ROJO=(176,28,32); CEL=(117,170,219)
def cl(t): return max(0.0,min(1.0,t))
def ease(t): t=cl(t); return 1-(1-t)**3
def inout(t): t=cl(t); return t*t*(3-2*t)
def back(t):
    t=cl(t); c=1.7; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def lerp(a,b,t): return a+(b-a)*t
LOGO=Image.open(os.path.join(RAIZ,'marca/sqc_logo_estencil.png')).convert('RGBA')
def papel():
    random.seed(3); b=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(b)
    for _ in range(9000):
        x,y=random.randrange(W),random.randrange(H); g=random.randint(-14,8); d.point((x,y),(PAPEL[0]+g,PAPEL[1]+g,PAPEL[2]+g))
    return b.filter(ImageFilter.GaussianBlur(0.6))
NUMS={'trece','catorce','quince','dieciséis','diecisiete','dieciocho','diecinueve','veintiuno','veintidós','veintitrés','veinticuatro','veinticinco','veintiséis','veintisiete','veintiocho','veintinueve','mil','novecientos','ochocientos','setecientos','seiscientos','quinientos','cuatrocientos','trescientos','doscientos','cien','ciento','uno','dos','tres','cuatro','cinco','seis','siete','ocho','nueve','diez','once','doce','veinte','treinta','cuarenta','cincuenta','sesenta','setenta','ochenta','noventa','y'}
REEMPLAZOS=[]  # [(texto, reemplazo)] solo para subtítulos, p.ej. ('mil ochocientos noventa','1890')
TEMPO=1.0  # >1 acelera la voz (atempo) sin cambiar el tono
def tiempos(caso_dir,gap=0.35,inicio=0.4):
    """Devuelve S (inicios), D (duraciones), FR (frases con tiempos relativos por línea)."""
    S=[];D=[];FR=[];t=inicio;i=1
    while os.path.exists(f'{caso_dir}/voz/l{i}.mp3'):
        al=json.load(open(f'{caso_dir}/voz/l{i}.json',encoding='utf-8'))
        ch,st,en=al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']
        txt=''.join(ch); fr=[]
        for m in re.finditer(r"[^,.:?¿]*[¿]?[^,.:?]*[,.:?]*",txt):
            a,b=m.start(),m.end(); seg=txt[a:b].strip()
            if not seg: continue
            a2=a+(len(txt[a:b])-len(txt[a:b].lstrip()))
            if len(seg)<=46: fr.append((st[a2]/TEMPO,en[b-1]/TEMPO,seg)); continue
            # frase larga: partir en tramos de ~38 caracteres por palabras, con sus tiempos
            pos=a2; chunk_start=a2; words=[(m2.start()+a2,m2.end()+a2) for m2 in re.finditer(r'\S+',txt[a2:b])]
            cur=[]
            for (ws,we) in words:
                cur.append((ws,we))
                idx=words.index((ws,we)); nxt=txt[words[idx+1][0]:words[idx+1][1]].lower().strip(',.') if idx+1<len(words) else ''
                cur_w=txt[ws:we].lower().strip(',.')
                if (len(txt[cur[0][0]:we])>=34 and nxt not in NUMS and cur_w not in ('mil','y','de','a','la','el','en','un','once') and not (txt[ws:we][:1].isupper() and idx+1<len(words) and txt[words[idx+1][0]:words[idx+1][0]+1].isupper())) or (ws,we)==words[-1]:
                    cs,ce=cur[0][0],cur[-1][1]; fr.append((st[cs]/TEMPO,en[ce-1]/TEMPO,txt[cs:ce])); cur=[]
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{caso_dir}/voz/l{i}.mp3'],capture_output=True,text=True).stdout)
        d=d/TEMPO; S.append(t);D.append(d);FR.append(fr);t+=d+gap;i+=1
    return S,D,FR
def centro(d,y,txt,f,col,x=W/2,borde=0,col_borde=(30,26,22)):
    w=d.textlength(txt,font=f); d.text((x-w/2,y),txt,font=f,fill=col,stroke_width=borde,stroke_fill=col_borde)
def escribe(d,y,txt,f,col,t0,t,cps=32,x=W/2,borde=0,col_borde=(30,26,22)):
    if t<t0: return
    centro(d,y,txt[:int((t-t0)*cps)+1],f,col,x,borde,col_borde)
def pega(img,el,cx,cy,k=1.0,rot=0,alpha=1.0):
    if k<=0.01 or alpha<=0: return
    e=el
    if rot: e=e.rotate(rot,expand=True,resample=Image.BICUBIC)
    if k!=1: e=e.resize((max(1,int(e.width*k)),max(1,int(e.height*k))),Image.BICUBIC)
    if alpha<1: e=e.copy(); e.putalpha(e.getchannel('A').point(lambda v:int(v*alpha)))
    img.paste(e,(int(cx-e.width/2),int(cy-e.height/2)),e)
_sc={}
def sello_img(txt,size=110):
    if (txt,size) in _sc: return _sc[(txt,size)]
    f=anton(size); tw=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+120
    tmp=Image.new('RGBA',(tw,size+150),(0,0,0,0)); dd=ImageDraw.Draw(tmp)
    dd.rounded_rectangle((10,10,tw-10,size+140),18,outline=ROJO+(235,),width=12); dd.text((60,42),txt,font=f,fill=ROJO+(235,))
    a=np.array(tmp); n=np.random.default_rng(len(txt)).random(a.shape[:2])<0.10; a[n,3]=(a[n,3]*0.25).astype(np.uint8)
    _sc[(txt,size)]=Image.fromarray(a); return _sc[(txt,size)]
def sello(img,txt,t,cx,cy,ang=-8,size=110):
    if t<=0: return
    pega(img,sello_img(txt,size),cx,cy,2.3-1.3*ease(t*3),ang,min(1,t*4))
def subtitulos(d,t,S,FR,y0=1560):
    for i in range(len(S)):
        for (a,b,txt) in FR[i]:
            if S[i]+a<=t<S[i]+b+0.15:
                for x_,y_ in REEMPLAZOS: txt=txt.replace(x_,y_)
                f=mono(40); lines=[]; cur=''
                for w_ in txt.split():
                    if d.textlength(cur+' '+w_,font=f)>900: lines.append(cur); cur=w_
                    else: cur=(cur+' '+w_).strip()
                lines.append(cur); y=y0-len(lines)*26
                for j,l in enumerate(lines):
                    w=d.textlength(l,font=f); x=(W-w)/2
                    d.rectangle((x-14,y+j*56-6,x+w+14,y+j*56+50),fill=(20,18,16)); d.text((x,y+j*56),l,font=f,fill=(250,246,236))
                return
def cierre(img,d,tt,pregunta='¿LO SABÍAS?',linea='Fuentes en la descripción',seguir=True):
    k=back(tt/0.5)
    if k>0: s=int(440*k); lg=LOGO.resize((s,int(s*LOGO.height/LOGO.width))); img.paste(lg,((W-lg.width)//2,380),lg)
    if tt>0.3: centro(d,900,pregunta,anton(105*back((tt-0.3)/0.4)),TINTA)
    if seguir and tt>0.7:
        e=back((tt-0.7)/0.4); bw,bh=int(760*e),int(150*e)
        if bw>10:
            d.rounded_rectangle((W//2-bw//2,1075,W//2+bw//2,1075+bh),18,fill=ROJO)
            if e>0.8: centro(d,1087,'SEGUINOS',anton(84),'white')
        if tt>1.1: centro(d,1258,'@segunquiencuente',tipo(52),TINTA)
        if tt>1.3: centro(d,1328,'para más casos como este',tipo(42),TINTA)
    if tt>1.6 or (not seguir and tt>0.8):
        t0=1.6 if seguir else 0.8; centro(d,1430 if seguir else 1290,linea[:int((tt-t0)*32)+1],tipo(38 if seguir else 46),TINTA)
POP_DUR=3.2
def pop_seguir(img,tt):
    """Cartelito tipo YouTube abajo a la izquierda: entra, el botón pasa a SIGUIENDO y se va. tt = segundos desde que aparece."""
    if tt<0 or tt>POP_DUR: return
    ent=back(min(1,tt/0.35)); sal=max(0,(tt-(POP_DUR-0.35))/0.35)
    x0=int(-700+(700+40)*ent-(740)*sal*sal); y0=1355; w,h=660,112
    card=Image.new('RGBA',(w+30,h+30),(0,0,0,0)); cd=ImageDraw.Draw(card)
    cd.rounded_rectangle((12,16,w+12,h+16),24,fill=(0,0,0,70))
    cd.rounded_rectangle((4,4,w+4,h+4),24,fill=(250,246,236),outline=TINTA,width=3)
    lg=LOGO.resize((86,int(86*LOGO.height/LOGO.width))); card.paste(lg,(18,4+(h-lg.height)//2),lg)
    cd.text((116,22),'Según Quién Cuente',font=anton(34),fill=TINTA)
    cd.text((116,66),'@segunquiencuente',font=tipo(26),fill=TINTA)
    hecho=tt>1.25; pr=1-0.08*max(0,1-abs(tt-1.2)/0.12)  # pulsado
    bw,bh=int(220*pr),int(64*pr); bx,by=w-110-14,4+h//2
    cd.rounded_rectangle((bx-bw//2+4,by-bh//2,bx+bw//2+4,by+bh//2),14,fill=(120,114,104) if hecho else ROJO)
    if hecho:
        cd.line((bx-88,by+2,bx-78,by+12,bx-60,by-10),fill='white',width=6)
        f=anton(30); tw=cd.textlength('SIGUIENDO',font=f); cd.text((bx-50,by-21),'SIGUIENDO',font=f,fill='white')
    else:
        f=anton(34); tw=cd.textlength('SEGUINOS',font=f); cd.text((bx-tw/2+4,by-24),'SEGUINOS',font=f,fill='white')
    img.paste(card,(x0,y0),card)
def render(frame,total,caso_dir,S,salida,golpes=(),musica=None,nivel=0.16,tmp='fr',bips=(),extra=(),seguir_cada=20):
    import shutil; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    pops=[k*seguir_cada for k in range(1,99) if seguir_cada and k*seguir_cada+POP_DUR<S[-1]-0.3]
    for i in range(int(total*FPS)):
        t=i/FPS; im=frame(t)
        for p0 in pops: pop_seguir(im,t-p0)
        im.save(f'{tmp}/{i:05d}.jpg',quality=88)
    SR=44100; NS=int(total*SR); voice=np.zeros(NS,np.float32)
    for i in range(len(S)):
        raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{caso_dir}/voz/l{i+1}.mp3','-filter:a',f'atempo={TEMPO}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
        v=np.frombuffer(raw,np.float32); a=int(S[i]*SR); voice[a:a+len(v)]+=v[:NS-a]
    for (mp3,at) in extra:  # audios sueltos (p. ej. el pedido de seguir)
        raw=subprocess.run(['ffmpeg','-loglevel','error','-i',mp3,'-filter:a',f'atempo={TEMPO}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
        v=np.frombuffer(raw,np.float32); a=int(at*SR); voice[a:a+len(v)]+=v[:max(0,NS-a)]
    musica=musica or os.path.join(RAIZ,'musica/opera-of-masks-and-oaths_djovan.mp3')
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',musica,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    m=np.frombuffer(raw,np.float32); m=np.tile(m,int(np.ceil(NS/len(m))))[:NS]; vr=voice[np.abs(voice)>0.01]; vref=float(np.sqrt(np.mean(vr**2))) if len(vr) else 0.05
    m=m/(np.sqrt(np.mean(m**2))+1e-9)*vref*nivel  # música ~16 dB por debajo de la voz
    x=np.arange(NS)/SR; m=m*np.minimum(1,x)*np.minimum(1,(total-x)/2)
    env=np.convolve(np.abs(voice),np.ones(SR//10)/(SR//10),mode='same'); duck=1-0.75*np.clip(env/(np.percentile(env[env>0],60)+1e-9),0,1)
    sfx=np.zeros(NS,np.float32); rng=np.random.default_rng(1)
    for at in golpes:
        n=int(0.35*SR); xx=np.arange(n)/SR; s=(0.9*np.sin(2*np.pi*70*xx)*np.exp(-xx/0.07)+0.5*rng.standard_normal(n)*np.exp(-xx/0.02)).astype(np.float32)
        a=int(at*SR); sfx[a:a+n]+=s[:max(0,NS-a)]
    for p0 in pops:  # 'pop' al entrar y 'clic' al seguir
        n=int(0.14*SR); xx=np.arange(n)/SR; fr_=500+900*xx/0.14
        s_=(0.45*np.sin(2*np.pi*np.cumsum(fr_)/SR)*np.exp(-xx/0.05)).astype(np.float32); a=int(p0*SR); sfx[a:a+n]+=s_[:max(0,NS-a)]
        n=int(0.03*SR); s_=(0.5*rng.standard_normal(n)*np.exp(-np.arange(n)/SR/0.006)).astype(np.float32); a=int((p0+1.2)*SR); sfx[a:a+n]+=s_[:max(0,NS-a)]
    for (at,dur) in bips:  # censura: tono de 1 kHz
        n=int(dur*SR); a=int(at*SR); xx=np.arange(n)/SR; env_=np.minimum(1,np.minimum(xx,dur-xx)/0.01)
        sfx[a:a+n]+=(0.5*np.sin(2*np.pi*1000*xx)*env_).astype(np.float32)[:max(0,NS-a)]
        m[a:a+n]*=0.2
    mix=voice+0.5*sfx+m*duck; mix=mix*(0.11/vref)  # voz siempre al mismo nivel (~-19 dB)
    mix=np.tanh(mix*1.2)/1.2 if np.abs(mix).max()>0.95 else mix  # limitador suave
    (mix*32767).astype(np.int16).tofile(f'{tmp}/mix.raw')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/%05d.jpg','-f','s16le','-ar',str(SR),'-ac','1','-i',f'{tmp}/mix.raw',
                    '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',salida],check=True)

def cta(caso_dir):
    """Ruta y duración del 'Seguinos para más casos como este' con la misma voz del caso."""
    import json
    voz=json.load(open(os.path.join(caso_dir,'voz','voz.json')))['voz'].lower()
    mp3=os.path.join(RAIZ,'casos',f'_cta-{voz}','voz','l1.mp3')
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)/TEMPO
    return mp3,dur
