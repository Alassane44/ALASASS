from PIL import Image,ImageEnhance
P=['09','10','11','12','13','14','15','16','17','19','20']; T=['22','24.4','25.25','25.75','26.4','27.4','28.3','29.8','32','34.1','34.8']
# x,y,largeur sur base 360x640, luminosite
C={'09':(20,30,340,1),'10':(40,60,270,1.2),'11':(50,60,270,1),'12':(70,70,225,1.05),'13':(15,135,225,1),'14':(40,20,300,1),'15':(30,40,270,1.2),'16':(35,165,265,1),'17':(0,0,360,1),'19':(35,105,275,1),'20':(20,10,320,1.05)}
s=Image.new('RGB',(11*300,1066))
for i,p in enumerate(P):
    x,y,w,l=C[p]; k=1536/360; h=w*16/9; y=min(y,637.4-h)
    im=Image.open(f'r_{p}.png').convert('RGB').crop([round(v*k) for v in (x,y,x+w,y+h)]).resize((1080,1920),Image.LANCZOS)
    im=ImageEnhance.Brightness(im).enhance(l); im.save(f'plan_{p}.jpg',quality=94)
    s.paste(Image.open(f'n_{T[i]}.png').convert('RGB').resize((300,533)),(i*300,0)); s.paste(im.resize((300,533)),(i*300,533))
s.save('lot2.jpg',quality=92)
