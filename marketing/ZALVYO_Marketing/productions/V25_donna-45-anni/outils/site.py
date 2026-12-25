# plans 58-60 : la page Zalvyo defile (comme l'original), tampon rouge « 2+2 GRATIS »
import subprocess,cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from lot7_video import TT,ric
BAS=float(sys.argv[1]); BLOC=float(sys.argv[2]); k=1080/390
pg=Image.open('site/page.png').convert('RGB'); pg=pg.resize((1080,round(pg.height*1080/pg.width)),Image.LANCZOS)
im=Image.new('RGB',(1080,5200),'white'); im.paste(pg.crop((0,0,1080,round((BAS+8)*k))),(0,0))
hh=round(66*k); head=im.crop((0,0,1080,hh)); P=np.array(im); Hd=np.array(head)
# vignette + tampon
vs=640; v=Image.new('RGB',(vs,vs),'white')
b=Image.open('/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/produit/visuel_pack_2plus2_alass.png').convert('RGB').crop((300,300,950,920)).resize((470,448)); v.paste(b,(85,110)); v=v.convert('RGBA')
s=Image.new('RGBA',(700,240),(0,0,0,0)); d=ImageDraw.Draw(s); f=ImageFont.truetype('../mus/Poppins-Bold.ttf',88)
d.rectangle((12,30,688,210),outline='#D8141C',width=11,fill=(255,255,255,225)); d.text((350,122),'2+2 GRATIS',font=f,fill='#D8141C',anchor='mm')
s=s.resize((560,192)).rotate(18,expand=True,resample=Image.BICUBIC); 
sh=Image.new('RGBA',(vs+80,vs+80),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((44,48,vs+44,vs+48),fill=(0,0,0,90)); sh=sh.filter(ImageFilter.GaussianBlur(14)); sh.paste(v,(40,40)); nu=sh.copy(); sh.alpha_composite(s,((vs+80-s.width)//2,(vs+80-s.height)//2))
t0=TT[40]-2; N=TT[43]-2-t0; pop=TT[41]-t0-4; st=ric-t0-2; off=TT[42]-t0-2; A45=len(sys.argv)>3; HT=1350 if A45 else 1920; CY=640 if A45 else 860; Y1=BLOC*k-(300 if A45 else 700)
ez=lambda u:u*u*(3-2*u)
def scroll(i):
    if i<18: return i*1.2
    if i<off: return 21.6+(Y1-21.6)*ez((i-18)/(off-18))
    return Y1+(i-off)*.5
X=subprocess.Popen(('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x%d -r 30 -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p %s'%(HT,'c_site.mp4' if A45 else 'm_site.mp4')).split(),stdin=subprocess.PIPE)
for i in range(N):
    y=scroll(i); y0=int(y); fr=y-y0; a=P[y0:y0+HT].astype(np.float32); a=(a*(1-fr)+P[y0+1:y0+HT+1]*fr).astype(np.uint8); a[:hh]=Hd
    if pop<=i<off:
        z=min(1,.75+.25*(i-pop+1)/4); c=sh if i>=st else nu; c=c.resize((round(c.width*z),)*2)
        q=Image.fromarray(a).convert('RGBA'); q.alpha_composite(c,((1080-c.width)//2,CY-c.height//2)); a=np.array(q.convert('RGB'))
    X.stdin.write(a.tobytes())
X.stdin.close(); assert X.wait()==0; print('images',N,'pop',pop,'tampon',st,'fin',off)
