import sys,os
from PIL import Image,ImageDraw
C={35:(.03,.1,.9),36:(0,0,1),37:(.12,.12,.88),38:(.07,.13,.86),39:(0,0,1),40:(.04,.03,.94),41:(.02,.1,.86),43:(.14,.13,.86),45:(0,.14,.86),46:(.08,.24,.76),47:(0,0,1)}
P=[n for n in C if os.path.exists(f'r_{n}.png')]
s=Image.new('RGB',(6*300,4*533)); d=ImageDraw.Draw(s)
for i,n in enumerate(P):
    m=Image.open(f'r_{n}.png').convert('RGB'); W,H=m.size; x,y,w=C[n]
    cw=w*W; ch=cw*16/9; 
    if ch>H: ch=H; cw=H*9/16
    X=min(x*W,W-cw); Y=min(y*H,H-ch)
    m=m.crop((round(X),round(Y),round(X+cw),round(Y+ch))).resize((1080,1920),Image.LANCZOS); m.save(f'plan_{n}.jpg',quality=94)
    a,b=i%6*300,i//6*1066
    s.paste(Image.open(f'o4_{n}_0.png').convert('RGB').resize((300,533)),(a,b)); s.paste(m.resize((300,533)),(a,b+533)); d.text((a+6,b+4),str(n),fill='red',font_size=30)
s.save('lot4.jpg',quality=90)
