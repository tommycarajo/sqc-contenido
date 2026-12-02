import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
F="../fonts/"; S=1200; C=S/2
def f(n,s): return ImageFont.truetype(F+n,s)
def bridges(m, ys, w=18):
    d=ImageDraw.Draw(m)
    for y in ys: d.rectangle([0,y-w/2,S,y+w/2],fill=0)
    return m
def ring_text(m, text, r, size):
    fo=f("Anton-Regular.ttf",size); gap=8
    total=sum(fo.getlength(c)+gap for c in text); ang=-90-math.degrees(total/2/r)
    for c in text:
        w=fo.getlength(c)+gap; a=ang+math.degrees(w/2/r)
        g=Image.new("L",(size*2,size*2),0); ImageDraw.Draw(g).text((size,size),c,font=fo,fill=255,anchor="mm")
        g=g.rotate(-(a+90),resample=Image.BICUBIC)
        m.paste(255,(int(C+r*math.cos(math.radians(a))-size),int(C+r*math.sin(math.radians(a))-size)),g); ang+=math.degrees(w/r)
def spray(mask, color, seed, drips=True):
    rng=np.random.default_rng(seed)
    a=np.asarray(mask,np.float32)/255
    soft=np.asarray(mask.filter(ImageFilter.GaussianBlur(7)),np.float32)/255
    halo=np.asarray(mask.filter(ImageFilter.GaussianBlur(28)),np.float32)/255
    speck=(rng.random(a.shape)<halo*0.35).astype(np.float32)
    cov=np.clip(np.maximum(soft*0.96, speck*0.8)*(0.85+0.15*rng.random(a.shape)),0,1)
    # uneven pressure
    lo=np.asarray(Image.fromarray((rng.random((12,12))*255).astype(np.uint8)).resize((S,S),Image.BICUBIC),np.float32)/255
    cov*=0.78+0.22*lo
    if drips:
        dm=Image.new("L",(S,S),0); dd=ImageDraw.Draw(dm)
        ys,xs=np.where(a>0.5)
        for _ in range(5):
            i=rng.integers(len(xs)); x,y=xs[i],ys[i]
            # go to bottom edge of that column
            col=np.where(a[:,x]>0.5)[0]; y=col.max()
            L=rng.integers(60,220); wd=rng.integers(5,10)
            dd.rectangle([x-wd/2,y,x+wd/2,y+L],fill=230); dd.ellipse([x-wd,y+L-wd,x+wd,y+L+wd],fill=230)
        cov=np.maximum(cov,np.asarray(dm.filter(ImageFilter.GaussianBlur(2)),np.float32)/255)
    out=np.zeros((S,S,4),np.uint8); out[...,:3]=color; out[...,3]=(cov*255).astype(np.uint8)
    return Image.fromarray(out)
def wall(seed):
    rng=np.random.default_rng(seed)
    n=np.asarray(Image.fromarray((rng.random((S//3,S//3))*255).astype(np.uint8)).resize((S,S),Image.BICUBIC),np.float32)
    base=np.array([226,219,203],np.float32)+((n-128)*0.12)[...,None]+rng.normal(0,6,(S,S,1))
    return Image.fromarray(np.clip(base,0,255).astype(np.uint8)).convert("RGBA")
RED=(186,24,26)
# A: stencil seal
m=Image.new("L",(S,S),0); d=ImageDraw.Draw(m)
d.ellipse([C-470,C-470,C+470,C+470],fill=255); d.ellipse([C-440,C-440,C+440,C+440],fill=0)
d.ellipse([C-330,C-330,C+330,C+330],fill=255); d.ellipse([C-305,C-305,C+305,C+305],fill=0)
ring_text(m,"SEGÚN QUIÉN CUENTE · DESDE 2026 ·",385,70)
t=Image.new("L",(S,S),0); ImageDraw.Draw(t).text((C,C+10),"SQC",font=f("Anton-Regular.ttf",330),fill=255,anchor="mm")
bridges(t,[C-40,C+60]); m.paste(255,(0,0),t)
bridges(m,[C],14)  # cut rings like a real stencil
A=wall(1); A.alpha_composite(spray(m,RED,1)); 
# B: letters only, big, with small tagline
m=Image.new("L",(S,S),0); d=ImageDraw.Draw(m)
d.text((C,C-60),"SQC",font=f("Anton-Regular.ttf",520),fill=255,anchor="mm"); bridges(m,[C-120,C+10],20)
t=Image.new("L",(S,S),0); ImageDraw.Draw(t).text((C,C+290),"SEGÚN QUIÉN CUENTE",font=f("Anton-Regular.ttf",110),fill=255,anchor="mm")
bridges(t,[C+290],10); m.paste(255,(0,0),t)
B=wall(2); B.alpha_composite(spray(m,(25,22,20),2))
# C: stencil seal black base + red center (two-colour)
m1=Image.new("L",(S,S),0); d=ImageDraw.Draw(m1); d.ellipse([C-430,C-430,C+430,C+430],fill=255)
m2=Image.new("L",(S,S),0); ImageDraw.Draw(m2).text((C,C+10),"SQC",font=f("Anton-Regular.ttf",360),fill=255,anchor="mm"); bridges(m2,[C-40,C+70])
ring_text(m2,"SEGÚN QUIÉN CUENTE ·",360,64)
Cc=wall(3); Cc.alpha_composite(spray(m1,RED,3,False))
w=spray(m2,(240,232,214),4,False); Cc.alpha_composite(w)
paper=Image.new("RGB",(S*3+200,S+300),(30,28,26)); dd=ImageDraw.Draw(paper)
for i,o in enumerate([A,B,Cc]):
    paper.paste(o.convert("RGB"),(50+i*(S+50),50)); o.convert("RGB").save(f"estencil_{i+1}.png")
    dd.text((50+i*(S+50)+S/2,S+150),f"Opción {i+1}",font=f("Anton-Regular.ttf",90),fill=(235,228,212),anchor="mm")
paper.resize((paper.width//2,paper.height//2)).save("estencil_opciones.jpg",quality=90)
