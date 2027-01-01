from PIL import Image
import sys
a=Image.open('V28_scheletro/produit/photo_reelle.webp').convert('RGB');w,h=a.size;a=a.crop((int(w*.15),int(h*.25),int(w*.97),int(h*.77)))
L=[a]
for p in sys.argv[1:]:
    m=Image.open(p).convert('RGB');k=m.size[0]/600;L.append(m.crop((int(140*k),int(70*k),int(350*k),int(280*k))))
o=Image.new('RGB',(615*len(L)-15,620),'white')
for i,m in enumerate(L): o.paste(m.resize((600,int(600*m.size[1]/m.size[0])),3),(i*615,0))
o.save('V36_coda/comparaison_couleur.jpg',quality=93)
