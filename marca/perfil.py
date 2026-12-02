import stencil as T, numpy as np
from PIL import Image, ImageDraw
S,C,f=T.S,T.C,T.f
def masks(ring_text=True, big=False):
    r=Image.new("L",(S,S),0); d=ImageDraw.Draw(r)
    d.ellipse([C-470,C-470,C+470,C+470],fill=255); d.ellipse([C-440,C-440,C+440,C+440],fill=0)
    if ring_text:
        d.ellipse([C-330,C-330,C+330,C+330],fill=255); d.ellipse([C-305,C-305,C+305,C+305],fill=0)
        T.ring_text(r,"·  SEGÚN QUIÉN CUENTE  ·",385,78)
    T.bridges(r,[C],14)
    t=Image.new("L",(S,S),0); ImageDraw.Draw(t).text((C,C+10),"SQC",font=f("Anton-Regular.ttf",420 if big else 330),fill=255,anchor="mm")
    T.bridges(t,[C-50,C+75] if big else [C-40,C+60])
    return r,t
def dark():
    rng=np.random.default_rng(5); n=rng.normal(0,5,(S,S,1))
    return Image.fromarray(np.clip(np.array([24,22,21],np.float32)+n,0,255).astype(np.uint8)).convert("RGBA")
WHITE=(238,232,218)
out=[]
for i,(rt,big,ringcol) in enumerate([(True,False,T.RED),(False,True,T.RED),(False,True,WHITE)]):
    r,t=masks(rt,big); bg=dark()
    bg.alpha_composite(T.spray(r,ringcol,10+i,False)); bg.alpha_composite(T.spray(t,WHITE,20+i,False))
    bg.convert("RGB").resize((1080,1080)).save(f"perfil_negro_{i+1}.jpg",quality=95); out.append(bg.convert("RGB"))
beige=Image.open("sqc_logo_fondo.jpg"); out=[beige]+out
W=4*460+50; c=Image.new("RGB",(W,700),(255,255,255)); d=ImageDraw.Draw(c)
mk=Image.new("L",(400,400),0); ImageDraw.Draw(mk).ellipse([0,0,399,399],fill=255)
mk2=Image.new("L",(110,110),0); ImageDraw.Draw(mk2).ellipse([0,0,109,109],fill=255)
for i,o in enumerate(out):
    x=30+i*460; c.paste(o.resize((400,400)),(x,30),mk); c.paste(o.resize((110,110)),(x+145,470),mk2)
    d.text((x+200,630),["Actual","A","B","C"][i],font=f("Anton-Regular.ttf",50),fill=(30,30,30),anchor="mm")
c.save("perfil_comparacion.jpg",quality=92)
