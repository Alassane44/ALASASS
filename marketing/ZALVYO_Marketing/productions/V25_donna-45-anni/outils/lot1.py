from PIL import Image,ImageDraw,ImageEnhance
import math
W,H=1080,1920
def fond():
    im=Image.new('RGB',(W,H),'#F2F1EE'); d=ImageDraw.Draw(im)
    for cx,cy,r0 in [(60,60,90),(1050,380,120),(20,1080,130),(1000,1800,110),(330,1890,60)]:
        for k in range(5):
            r=r0+k*75
            p=[(cx+(r+22*math.sin(3*t/30+k)+14*math.sin(5*t/30+cx))*math.cos(t/30),cy+(r+22*math.sin(3*t/30+k)+14*math.sin(5*t/30+cx))*math.sin(t/30)) for t in range(189)]
            d.line(p,fill='#D8D3C8',width=4)
    return im
def carte(src,ang,n):
    im=fond().convert('RGBA'); c=Image.open(src).convert('RGB'); c=c.resize((760,1346),Image.LANCZOS)
    b=Image.new('RGBA',(760+36,1346+36),'#0E2347'); b.paste(c,(18,18)); b=b.rotate(ang,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(b,((W-b.width)//2,(H-b.height)//2)); im.convert('RGB').save(n,quality=94)
def cadre(src,box,n,l=1.):
    c=Image.open(src).convert('RGB').crop(box).resize((W,H),Image.LANCZOS); ImageEnhance.Brightness(c).enhance(l).save(n,quality=94)
def cx(x,y,w): return (x,y,x+w,y+w*16//9)
cadre('q_1.png',cx(200,400,1200),'plan_02b.jpg'); carte('q_2b.png',-4,'plan_03.jpg'); cadre('q_3.png',cx(120,480,1240),'plan_04.jpg',1.08)
cadre('q_4.png',cx(180,0,1300),'plan_05.jpg',1.15); cadre('q_5.png',cx(3,0,1528),'plan_06.jpg'); carte('q_6.png',-4,'plan_07.jpg'); cadre('q_7.png',cx(336,500,1200),'plan_08.jpg',1.25)
L=['02b','03','04','05','06','07','08']; s=Image.new('RGB',(7*360,1280))
for i,p in enumerate(L):
    s.paste(Image.open(f'g_{i+1}.png').convert('RGB').resize((360,640)),(i*360,0)); s.paste(Image.open(f'plan_{p}.jpg').resize((360,640)),(i*360,640))
s.save('lot1.jpg',quality=92)
