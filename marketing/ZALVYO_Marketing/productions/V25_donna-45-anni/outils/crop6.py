import json,cv2
from PIL import Image,ImageDraw
V='/root/.claude/uploads/c42046e9-617a-5002-9e07-0aad1589c53e/8db8be49-1135530376065359_video_0.mp4'
C={50:(.1,.14,.86),51:(.12,.1,.88),52:(0,0,1),53:(0,0,1),54:(0,0,1),55:(0,0,1),56:(.1,.2,.8),57:(0,0,1),62:(.02,.06,.9),63:(0,0,1),64:(.08,.1,.9),65:(0,0,1),66:(0,0,1),67:(0,0,1)}
p=json.load(open('plans.json')); c=cv2.VideoCapture(V)
s=Image.new('RGB',(7*300,4*533+12),'white'); d=ImageDraw.Draw(s); z=Image.new('RGB',(5*420,2*747))
for i,(n,(x,y,w)) in enumerate(C.items()):
    m=Image.open(f'i_{n}.png').convert('RGB'); W,H=m.size; cw=w*W; ch=cw*16/9
    if ch>H: ch=H; cw=H*9/16
    X=min(x*W,W-cw); Y=min(y*H,H-ch)
    m=m.crop((round(X),round(Y),round(X+cw),round(Y+ch))).resize((1080,1920),Image.LANCZOS); m.save(f'plan_{n}.jpg',quality=94)
    c.set(cv2.CAP_PROP_POS_MSEC,(p[n-1]+.12)*1000); o=Image.fromarray(c.read()[1][:,:,::-1])
    a,b=i%7*300,i//7*1078
    s.paste(o.resize((300,533)),(a,b)); s.paste(m.resize((300,533)),(a,b+533)); d.text((a+6,b+4),str(n),fill='red',font_size=30)
s.save('lot6.jpg',quality=90)
# zooms : visages, mains, gravure
for k,(n,b) in enumerate({51:(250,300,900,1450),52:(200,350,1000,1770),53:(0,400,900,1400),54:(100,300,1080,1900),55:(100,100,1080,1840),57:(0,500,1080,1900),62:(150,300,1000,1500),64:(0,300,1080,1900),65:(200,100,1080,1660),67:(0,0,1080,1920)}.items()):
    q=Image.open(f'plan_{n}.jpg').crop(b); q.thumbnail((420,747)); z.paste(q,(k%5*420,k//5*747))
z.save('zoom6.jpg',quality=92)
