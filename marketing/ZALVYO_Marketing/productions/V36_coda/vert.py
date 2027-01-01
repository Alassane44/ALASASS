# Donne a la barre la couleur mesuree sur la vraie photo du produit (gratuit).
# usage : vert.py image_entree image_sortie "x,y x,y ..." (contour de la barre, en largeur 600)
import sys,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
ici=os.path.dirname(os.path.abspath(__file__))
v=np.asarray(Image.open(ici+'/../V28_scheletro/produit/photo_reelle.webp').convert('RGB')).astype(float)
def vert(a): return (a[...,1]>a[...,0]*1.3)&(a[...,1]>a[...,2]*1.15)
ref=v[vert(v)];q=np.linspace(2,98,49)
src,out,poly=sys.argv[1:4]
im=Image.open(src).convert('RGB');W,H=im.size;k=W/600;a=np.asarray(im).astype(float)
z=Image.new('L',(W,H),0);ImageDraw.Draw(z).polygon([tuple(float(c)*k for c in p.split(',')) for p in poly.split()],fill=255)
m=(np.asarray(z)>0)&(a[...,0]<a[...,1]+4)&(a[...,0]<110)
# la luminance suit la repartition de la vraie barre, puis chaque niveau prend la teinte reelle
L=lambda x:x@np.array([.3,.59,.11])
lr=L(ref);l=L(a);mf=m.astype(float)
def fl(x,s):
    n=int(3*s);g=np.exp(-np.arange(-n,n+1)**2/(2*s*s));g/=g.sum()
    return np.apply_along_axis(np.convolve,1,np.apply_along_axis(np.convolve,0,x,g,'same'),g,'same')
bas=fl(l*mf,9*k)/np.maximum(fl(mf,9*k),.02);det=l-bas             # relief fin : gravure, gouttes
b0=np.median(bas[m]);t=np.median(lr)+(bas-b0)*.55+np.where(det<0,det*1.25,det*.7)
t=np.clip(t,4,None)
o=np.argsort(lr);g=np.array_split(o,24);lx=[lr[i].mean() for i in g]
c=np.stack([np.interp(t,lx,[ref[i][:,j].mean() for i in g]) for j in range(3)],-1)
c+=(t-L(c))[...,None]
M=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.5));M=(np.asarray(M)/255.)[...,None]
r=np.clip(a*(1-M)+c*M,0,255);Image.fromarray(r.astype('uint8')).save(out,quality=95)
print('vraie barre',ref.mean(0).round(),'| avant',a[m].mean(0).round(),'| apres',r[m].mean(0).round())
