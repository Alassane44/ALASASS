from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'
W,H=1080,1920
y=np.linspace(0,1,H)[:,None,None]; bg=np.array([255,255,255])*(1-y)+np.array([242,241,238])*y
bg=Image.fromarray(np.broadcast_to(bg,(H,W,3)).astype('uint8'))
b=Image.open(V+'produit/barre_reference.png').convert('RGB'); b=b.resize((900,round(640*900/700)),Image.LANCZOS)
# bords fondus vers le blanc puis multiplication
m=Image.new('L',b.size,0); ImageDraw.Draw(m).rectangle([26,26,b.width-26,b.height-26],fill=255); m=m.filter(ImageFilter.GaussianBlur(14))
b=Image.composite(b,Image.new('RGB',b.size,'white'),m)
lay=Image.new('RGB',(W,H),'white'); lay.paste(b,(90,650)); im=ImageChops.multiply(bg,lay)
im.save('m/carton_fond.png')
t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); f=lambda s:ImageFont.truetype('../mus/Poppins-Bold.ttf',s); N=(14,35,71,255)
d.text((540,405),'2+2 GRATIS',font=f(118),fill=N,anchor='mm'); d.text((540,508),'+ 3 REGALI',font=f(76),fill=(41,72,105,255),anchor='mm')
d.text((540,592),'30 giorni: soddisfatta o rimborsata',font=f(42),fill=N,anchor='mm')
t.save('m/carton_txt.png'); im.paste(t,(0,0),t); im.convert('RGB').resize((540,960)).save('carton.jpg')
def tag(L,o):
    t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); y=350
    for s,z in L:
        ft=f(z); w=d.textlength(s,font=ft); h=z*1.5; d.rounded_rectangle([540-w/2-24,y-h/2,540+w/2+24,y+h/2],12,fill=(255,255,255,255)); d.text((540,y),s,font=ft,fill=(41,72,105,255),anchor='mm'); y+=h+8
    t.save(o)
tag([('2+2 GRATIS + 3 REGALI',50)],'m/tag1.png'); tag([('PROVALO PER 30 GIORNI',50),('Soddisfatta o rimborsata',36)],'m/tag2.png')
