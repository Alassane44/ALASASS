# V26 debut (0 a 16,2 s) : images recalees sur la voix, mot a mot. Presentatrice detouree en bas a gauche.
import cv2,numpy as np,subprocess as sp,sys
from PIL import Image,ImageDraw,ImageFont
from key import key
V25='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V25_donna-45-anni/clips/'
FPS=30; END=16.27; N=round(END*FPS); W,H=1080,1920
def fr(f): 
    c=cv2.VideoCapture(f); r=[]
    while 1:
        ok,a=c.read()
        if not ok: return r
        r.append(a)
import threading,collections
class Lazy(dict):
    def __init__(s,d={}): s.p=dict(d); s.c=collections.OrderedDict(); s.k=threading.Lock()
    def __setitem__(s,k,f): s.p[k]=f
    def __getitem__(s,k):
        with s.k:
            if k not in s.c:
                s.c[k]=fr(s.p[k])
                while len(s.c)>5: s.c.popitem(last=False)
            s.c.move_to_end(k); return s.c[k]
C=Lazy({k:f for k,f in dict(c1='c1.mp4',c2='c2.mp4',c3='c3.mp4',c4='c4.mp4',c5='c5.mp4',c6='c6.mp4',p36=V25+'plan_36.mp4',p35=V25+'plan_35.mp4').items()})
def an(o,L): return [o+a for a,_ in L],[b for _,b in L]
A1=an(-.15,[(.15,.32),(.5,.77),(.9,1.19),(1.5,1.80),(2.1,2.42),(2.85,3.22)])
A1b=an(5.24-3.02,[(2.9,3.28),(3.02,3.40),(3.5,3.91),(4.1,4.51),(4.4,4.8)])
A2=an(2.68-.2,[(.1,.24),(.5,.65),(.84,1.02),(1.36,1.62),(1.62,1.96),(1.94,2.36),(2.14,2.60),(2.68,3.17),(2.9,3.4)])
A3=an(11.49-.25,[(.15,.24),(.9,1.03),(1.1,1.23),(1.5,1.64),(1.87,2.0)])
A3b=an(11.49-.25,[(1.87,2.34),(2.06,2.50),(2.34,2.80),(2.82,3.36),(3.16,3.74),(3.62,4.20),(4.12,4.70),(4.94,5.54),(5.3,5.92)])
# debut, clip, calage, zoom
S=[(0,'pip','p36',([0,2.7],[.35,3.05]),A1),(2.70,'c2',A2,1),(5.23,'pip','p35',([5.23,6.4],[.7,2.3]),A1b),(6.40,'c4',([6.4,8.0],[.1,1.75]),1),(8.0,'c5',([8.0,9.9],[.5,2.7]),1),(9.9,'c6',([9.9,11.48],[.7,2.6]),1),(11.48,'c3',A3,1),(13.11,'c3',A3b,1.07)]
SUB=[(0,"A te, che hai già\nprovato di tutto"),(1.5,"per i tuoi capelli:"),(2.70,"il rituale coreano"),(3.80,"non parte dai capelli."),(5.23,"Parte dalla cute."),(6.40,"Eppure,\ndavanti allo scaffale,"),(8.40,"guardiamo sempre\nla stessa cosa:"),(10.55,"le lunghezze."),(11.48,"Adesso ti mostro perché,"),(13.11,"e cosa cambia con un gesto"),(14.87,"di sessanta secondi.")]
F='../mus/Poppins-Bold.ttf'
def lab(t,y,s,bg,fg,px=26,py=18):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); q=dict(font=ImageFont.truetype(F,s),anchor='mm',align='center',spacing=6); b=d.multiline_textbbox((W/2,y),t,**q)
    d.rounded_rectangle((b[0]-px,b[1]-py,b[2]+px,b[3]+py),18,fill=bg); d.multiline_text((W/2,y),t,fill=fg,**q); a=np.array(im)[...,[2,1,0,3]].astype(np.float32); return a[...,:3],a[...,3:]/255
SL=[(t,lab(x,1465 if t in(0,1.5,5.23) else 1390,44,'white','#0E2347')) for t,x in SUB]; RED=lab("A te, che hai già\nprovato di tutto.",520,58,'#E3171B','white',36,26)
g=lambda k,t:C[k][int(np.clip(round(t*24),0,len(C[k])-1))]
def up(a,z=1):
    if z!=1:
        h,w=a.shape[:2]; nh,nw=int(h/z),int(w/z); y=int((h-nh)*.25); x=(w-nw)//2; a=a[y:y+nh,x:x+nw]
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(a,1.25,cv2.GaussianBlur(a,(0,0),1.6),-.25,0)
def frame(i):
    t=i/FPS; s=[x for x in S if x[0]<=t+1e-6][-1]
    if s[1]=='pip':
        B=up(g(s[2],np.interp(t,*s[3]))).astype(np.float32); a=cv2.resize(g('c1',np.interp(t,*s[4])),(528,938),interpolation=cv2.INTER_AREA); c,al=key(a)
        h=720; c=c[:h,32:]; al=al[:h,32:,None]; R=B[1550-h:1550,:496]; B[1550-h:1550,:496]=c*al+R*(1-al)
    else: B=up(g(s[1],np.interp(t,*s[2])),s[3]).astype(np.float32)
    L=[x for x in SL if x[0]<=t+1e-6][-1][1]
    for r,m in ([RED] if t<2.68 else [])+[L]: B=B*(1-m)+r*m
    return B.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        T=[float(x) for x in sys.argv[1:]]; cv2.imwrite('c45_ess.jpg',np.vstack([np.hstack([cv2.resize(frame(round(x*30))[200:1550],(270,338),interpolation=cv2.INTER_AREA) for x in T[k:k+6]]) for k in range(0,len(T),6)])); sys.exit()
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1350','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','c45_deb_v.mp4'],stdin=sp.PIPE)
    from concurrent.futures import ThreadPoolExecutor as T
    with T(4) as e:
        for k in range(0,N,24):
            for a in e.map(frame,range(k,min(N,k+24))): p.stdin.write(a[200:1550].tobytes())
    p.stdin.close(); assert p.wait()==0
