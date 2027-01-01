import numpy as np
from PIL import Image,ImageFilter,ImageDraw
R='/tmp/claude-0/s/557009747189/scratchpad/v36/r/'
im=Image.open(R+'s18.jpg').convert('RGB');W,H=im.size;a=np.asarray(im).astype(float)
k=W/600;z=Image.new('L',(W,H),0);ImageDraw.Draw(z).polygon([(x*k,y*k) for x,y in[(165,245),(180,130),(215,92),(250,92),(325,180),(322,212),(290,228),(215,252)]],fill=255)
z=np.asarray(z)>0
r,g,b=a[...,0],a[...,1],a[...,2]
m=z&(r<g+4)&(r<110)                       # la barre, pas les doigts ni la mousse
m=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.5));m=(np.asarray(m)/255.)[...,None]
n=np.stack([r*.75+1,g*1.1+6,b*.9+3],-1)
o=a*(1-m)+np.clip(n,0,255)*m
im=Image.fromarray(np.clip(o,0,255).astype('uint8'));im.save(R+'s18_v.jpg',quality=95)
im.crop((0,int(60*k),int(420*k),int(460*k))).save(R+'s18_zoom.jpg')
