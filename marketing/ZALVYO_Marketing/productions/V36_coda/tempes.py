# eclaircit une tempe (retouche locale, gratuite) ; coordonnees pour une image de 576 px de large
# usage : python3 tempes.py entree sortie "x0,y0,x1,y1 (zone de peau modele)" "x,y x,y ..." force [autre polygone force ...]
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open(sys.argv[1]).convert('RGB');W,H=im.size;k=W/576;a=np.asarray(im).astype(float)
B=lambda z,s:np.asarray(Image.fromarray(np.clip(z,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(s*k))).astype(float)
def tempe(b,poly,op,fl=8):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in poly],fill=255)
    m=B(np.asarray(m),fl)/255*op
    lum=a.mean(2);d=lum-B(lum,3.5);strand=np.clip((-d-3)/22,0,1)   # creux sombres = meches conservees
    peau=p*np.clip(1+d/500,.9,1.06)[...,None]
    al=(m*(1-.75*strand))[...,None]
    return b*(1-al)+peau*al
x0,y0,x1,y1=[int(float(v)*k) for v in sys.argv[3].split(',')]
p=a[y0:y1,x0:x1].mean((0,1))*.98;b=a
for poly,op in zip(sys.argv[4::2],sys.argv[5::2]): b=tempe(b,[tuple(map(float,q.split(','))) for q in poly.split()],float(op))
Image.fromarray(np.clip(b,0,255).astype('uint8')).save(sys.argv[2],quality=95)
