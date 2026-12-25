from PIL import Image,ImageEnhance,ImageOps
import importlib.util
P=[21,22,23,24,25,26,27,28,30,31,32,33,34]; O=Image.open('orig3.png').convert('RGB')
C={21:(25,90,250,1.25),22:(0,0,360,1),23:(0,0,360,1),24:(0,0,360,1),25:(35,90,300,1.12),26:(20,165,265,1.2),27:(18,40,166,1.05),28:(20,60,300,1),30:(0,20,345,1),31:(20,90,290,1.05),32:(85,350,161,1.15),33:(0,0,360,1),34:(0,30,340,1)}
src=open('lot1.py').read().split('def carte')[0]
s=Image.new('RGB',(13*280,996))
for i,p in enumerate(P):
    x,y,w,l=C[p]; k=1536/360; h=w*16/9
    im=Image.open(f'r_{p}.png').convert('RGB')
    if p==32: im=ImageOps.mirror(im)
    im=im.crop([round(v*k) for v in (x,y,x+w,min(y+h,637.5))]).resize((1080,1920),Image.LANCZOS)
    im=ImageEnhance.Brightness(im).enhance(l); im.save(f'plan_{p}.jpg',quality=94)
    x,y=i%7*360,i//7*640
    s.paste(O.crop((x,y,x+360,y+640)).resize((280,498)),(i*280,0)); s.paste(im.resize((280,498)),(i*280,498))
s.save('lot3.jpg',quality=92)
z=Image.new('RGB',(2000,1000))
z.paste(Image.open('r_27.png').convert('RGB').crop((300,1100,1300,2100)),(0,0)); z.paste(Image.open('r_32.png').convert('RGB').crop((536,900,1536,1900)),(1000,0)); z.save('z27.jpg')
