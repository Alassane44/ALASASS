# eclaircit les tempes : la peau apparait entre des meches fines (retouche locale, gratuite)
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('/tmp/claude-0/s/557009747189/scratchpad/v36/r/s01.jpg').convert('RGB');W,H=im.size;k=W/576;a=np.asarray(im).astype(float)
B=lambda z,s:np.asarray(Image.fromarray(np.clip(z,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(s*k))).astype(float)
def tempe(b,poly,op,fl=9):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in poly],fill=255)
    m=B(np.asarray(m),fl)/255*op
    lum=a.mean(2);d=lum-B(lum,3.5);strand=np.clip((-d-3)/22,0,1)          # creux sombres = meches conservees
    peau=p*np.clip(1+d/500,.9,1.06)[...,None]
    keep=.75*strand
    al=(m*(1-keep))[...,None]
    return b*(1-al)+peau*al
p=a[int(296*k):int(306*k),int(290*k):int(318*k)].mean((0,1))*.98
b=tempe(a,[(318,262),(330,246),(362,262),(385,305),(392,362),(380,398),(362,372),(345,330),(338,300)],.9)
b=tempe(b,[(140,272),(160,250),(182,246),(188,262),(160,278),(140,310),(130,335),(124,310)],.7,7)
Image.fromarray(np.clip(b,0,255).astype('uint8')).save('/tmp/claude-0/s/557009747189/scratchpad/v36/r/s01_t.jpg',quality=95)
