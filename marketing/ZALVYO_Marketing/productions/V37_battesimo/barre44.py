# Scene 44 : enleve la barre de gauche (5 -> 4 barres, comme l'offre 2+2). usage : barre44.py entree sortie
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open(sys.argv[1]).convert('RGB');a=np.asarray(im).astype(float);H,W=a.shape[:2];ox,oy=249,672
f=lambda p:[(ox+x/2,oy+y/2) for x,y in p]
z=Image.new('L',(W,H),0);d=ImageDraw.Draw(z)
d.polygon(f([(100,337),(93,318),(93,290),(150,172),(178,158),(208,164),(222,190),(262,262),(240,348)]),fill=255)
d.polygon(f([(213,360),(207,322),(262,198),(284,174),(300,170),(420,170),(420,360)]),fill=0)
M=np.asarray(z.filter(ImageFilter.GaussianBlur(1)))/255.
r=a.copy();F=a.copy();yb=oy+322/2
# mur : vrais carreaux pris une colonne a droite et deux rangs plus haut, remis a la lumiere du coin
S=np.roll(a,(103,-93),(0,1));z1=a[oy+62:oy+78,ox+45:ox+60];z2=S[oy+62:oy+78,ox+45:ox+60]
g=np.median(z1,(0,1))/np.median(z2,(0,1))
for y in range(oy+70,oy+182):
    for x in range(ox+40,ox+135):
        bord=yb+(x-ox-45)*.07
        F[y,x]=S[y,x]*g*(1-.28*np.exp(-max(bord-y,0)/5)) if y<bord else a[int(y+14),x]
# sous le bord : bois de l'etagere pris juste dessous
r=a*(1-M[...,None])+F*M[...,None]
Image.fromarray(r.clip(0,255).astype('uint8')).save(sys.argv[2],quality=95)
