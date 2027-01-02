# eclaircit le dessus de la tete de Marco sur la fiche (retouche locale, gratuite)
import numpy as np,random,sys
from PIL import Image,ImageDraw,ImageFilter
random.seed(4)
im=Image.open(sys.argv[1]).convert('RGB');W,H=im.size;s=W/1024;a=np.asarray(im).astype(float)
F=lambda p:[((70+x/5)*s,(30+y/5)*s) for x,y in p]
T=lambda p:[((400+(x-1050)/5)*s,(40+y/5)*s) for x,y in p]
bl=lambda z,r:np.asarray(Image.fromarray(np.clip(z,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)
def zone(b,poly,peau,strands,op=.9):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(poly,fill=255);m=bl(np.asarray(m),3.5)/255*op
    lum=a.mean(2);d=lum-bl(lum,3);
    ys=[y for _,y in poly];y=np.arange(H)[:,None];g=np.clip((y-min(ys))/(max(ys)-min(ys)),0,1)
    p=peau*(.80+.22*g)[...,None]*np.ones((H,W,1))*(1+d/420)[...,None]
    b=b*(1-m[...,None])+p*m[...,None]
    L=Image.new('L',(W*4,H*4),0);D=ImageDraw.Draw(L)
    for x0,y0,x1,y1,h in strands:
        pts=[]
        for i in range(13):
            t=i/12;pts.append(((x0*(1-t)+x1*t)*4,((y0*(1-t)+y1*t)-h*4*t*(1-t))*4))
        D.line(pts,fill=random.randint(120,210),width=random.choice([2,2,3]))
    l=np.asarray(L.resize((W,H),Image.LANCZOS)).astype(float)[...,None]/255
    return b*(1-l)+np.array([112,104,98.])*l
def sk(cx,cy):  # peau modele
    x,y=int(cx),int(cy);return a[y-6:y+6,x-14:x+14].mean((0,1))
def meches(f,n,xa,xb,ya,yb):
    r=[]
    for _ in range(n):
        x=random.uniform(xa,xb);y=random.uniform(ya,yb);q=f([(x,y),(x+random.uniform(90,230),y+random.uniform(-20,70))]);r.append((*q[0],*q[1],random.uniform(1,5)))
    return r
pf=F([(232,330),(262,262),(320,196),(400,150),(500,128),(590,140),(665,185),(715,245),(765,325),(700,290),(600,262),(450,262),(330,285)])
pt=T([(1290,300),(1300,235),(1370,165),(1480,112),(1580,108),(1680,150),(1750,215),(1790,300),(1760,350),(1700,300),(1600,290),(1450,290),(1350,310)])
k1=sk(*F([(480,330)])[0]);k2=sk(*T([(1480,340)])[0])
b=zone(a,pf,k1,meches(F,26,290,560,150,235));b=zone(b,pt,k2,meches(T,34,1320,1600,140,270))
Image.fromarray(np.clip(b,0,255).astype('uint8')).save(sys.argv[2],quality=95)
