import cv2,re,subprocess as sp,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
R='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'
O='/root/.claude/uploads/c42046e9-617a-5002-9e07-0aad1589c53e/55d7d5be-1914796476359709_video_0_1.mp4'
N=R+'final/ZALVYO_Drama_Laura52_FotoCancellate_PapaEQui_V02_IT_9x16.mp4'
org={int(a):(float(b),float(c)) for a,b,c in re.findall(r'^\| (\d+) \| ([\d.]+)-([\d.]+) \|',open(R+'01_tableau_comparaison.md').read(),re.M)}
names=re.findall(r"file '(.*?)\.mp4'",open('../an/m/l6.txt').read()); t=0; new={}
num={'vNOIR':5,'vREW':8,'w36b':36}
for n in names:
    d=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'../an/m/{n}.mp4'],capture_output=True,text=True).stdout)
    k=num.get(n) or int(re.search(r'\d+',n)[0]); new[k]=(new[k][0] if k in new else t,t+d); t+=d
json.dump({'org':org,'new':new},open('temps.json','w')); print(len(org),len(new),round(t,2))
def grab(f,ts):
    c=cv2.VideoCapture(f); fps=c.get(5); want={round(x*fps):i for i,x in enumerate(ts)}; out={}; i=0; m=max(want)
    w={}
    for i_,x in enumerate(ts): w.setdefault(round(x*fps),[]).append(i_)
    for i in range(m+1):
        ok=c.grab()
        if not ok: break
        if i in w:
            _,im=c.retrieve(); im=cv2.cvtColor(cv2.resize(im,(150,267),interpolation=cv2.INTER_AREA),4)
            for j in w[i]: out[j]=im
    return out
ks=sorted(org); fr=(.12,.5,.88)
P=lambda D:[D[k][0]+(D[k][1]-D[k][0])*x for k in ks for x in fr]
A=grab(O,P(org)); B=grab(N,P(new)); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
for s in range(6):
    pl=Image.new('RGB',(1860,6*300),(20,20,24)); d=ImageDraw.Draw(pl)
    for q,k in enumerate(ks[s*12-(s>0)*0:s*12+12] ):
        x0=(q%2)*935; y0=(q//2)*300; i=ks.index(k)
        d.text((x0+4,y0+4),f"PLAN {k}  ORIGINAL {org[k][1]-org[k][0]:.1f}s",font=F,fill='yellow'); d.text((x0+470,y0+4),f"V02 {new[k][1]-new[k][0]:.1f}s",font=F,fill='cyan')
        for z in range(3):
            for D,dx in((A,0),(B,466)):
                if 3*i+z in D: pl.paste(Image.fromarray(D[3*i+z]),(x0+dx+z*153,y0+26))
    pl.save(f'cmp{s+1}.jpg',quality=85)
