# V26 passages 15 a 26 (78,07 a 135,3 s). Reprend part2.py et debut.py.
import sys,cv2,numpy as np,subprocess as sp
# import leger : les clips des parties precedentes ne sont pas charges, ceux-ci le sont a la demande
_V=cv2.VideoCapture
class _N:
    def __init__(s,*a): s.n=0
    def read(s): s.n+=1; return s.n==1,np.zeros((1280,720,3),np.uint8)
cv2.VideoCapture=_N
import part2 as P, debut as D
cv2.VideoCapture=_V
import threading,collections
class Lazy(dict):
    def __init__(s): s.p={}; s.c=collections.OrderedDict(); s.k=threading.Lock()
    def __setitem__(s,k,f): s.p[k]=f
    def __getitem__(s,k):
        with s.k:
            if k not in s.c:
                s.c[k]=_fr(s.p[k])
                while len(s.c)>5: s.c.popitem(last=False)
            s.c.move_to_end(k); return s.c[k]
_fr=D.fr; D.C=Lazy()
from debut import lab,V25,W,H
fr=lambda f:f
from key import key
B0='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/'
I=B0+'V26_presentatrice-3d/images_cles/lot3_'
F0=2342; N=round(135.3*30); of=P.of; R=P.R
for k in (15,16,17,18,19,25): D.C[f'e{k}']=fr(f'e{k}.mp4')
for k in (9,10,12): D.C[f'g{k}']=fr(f'g{k}.mp4')
for k in '02b 23 26 27 28 34 35 40 47 51 52 53 54 62 63 64 65'.split(): D.C['q'+k]=fr(V25+f'plan_{k}.mp4')
P.IM.update(r11=cv2.imread(I+'11.jpg'))
pg=cv2.imread(B0+'V25_donna-45-anni/site/page_zalvyo_nettoyee.png'); pg=cv2.resize(pg,(1080,round(pg.shape[0]*1080/pg.shape[1])),interpolation=cv2.INTER_AREA); HD=round(78/450*1080)
# (temps guide, decalage du clip) ; of() retire deja les 0,15 s de silence du guide (0,10 pour 15 et 18)
B15=of(78.23,[(0,-.1),(.4,-.29),(2.0,-.28),(2.7,-.24),(3.2,-.18),(4.86,-.18)])
B16=of(83.13,[(0,0),(.35,-.31),(1.9,-.32),(2.4,-.28),(3.2,-.25),(3.9,-.1),(4.2,-.07),(4.8,-.07)])
B17=of(89.49,[(.3,-.29),(.9,-.27),(1.5,-.245),(2.4,-.22),(3.4,-.2)])
B18=of(92.83,[(.46,-.45),(1.6,-.47),(2.6,-.47),(3.3,-.52),(4.0,-.5)])
B19=of(96.68,[(0,0),(.14,-.12),(2.0,-.13),(3.2,-.12),(3.9,-.1),(4.02,.05),(5.8,.05)])
B25=of(127.21,[(0,0),(.25,-.23),(4.3,-.24)])
Z=(1.12,.6,1)
P.S=[(77.9,'g9',([78.07,82.98],[0,3.2]),('e15',B15),Z),(82.98,'split',([82.98,87.78],[0,2.6]),('e16',B16),R),
(87.78,'r11',([87.78,89.42],[1,1.09]),None,R),(89.42,'q27',([89.42,92.68],[.2,3.6]),('e17',B17),R),(92.68,'g12',([92.68,96.53],[0,3.5]),('e18',B18),R),(96.53,'e19',B19,None,R),
(102.27,'q26',([102.27,103.7],[.1,1.7]),None,R),(103.7,'q47',([103.7,106.2],[.3,3.0]),None,R),(106.2,'q34',([106.2,107.5],[.5,2.0]),None,R),
(107.5,'q51',([107.5,108.65],[.4,1.8]),None,R),(108.65,'q23',([108.65,110.3],[2.2,3.9]),None,R),(110.3,'q65',([110.3,111.75],[.6,2.3]),None,R),(111.75,'q63',([111.75,113.34],[.3,2.6]),None,R)]
def fast(t,L,d):
    for k,a in L: P.S.append((t,k,([t,t+d],[a,a+d*1.25]),None,R)); t=round(t+d,3)
    return t
fast(113.34,[('q52',.6),('q53',.5),('q54',.4),('q34',2.4)],.5); P.S.append((115.34,'site',([115.34,117.8],[0,1]),None,R))
fast(117.8,[('q02b',2.2),('q27',.3),('q51',2.6),('q53',2.4),('q40',.2),('q28',2.6),('q52',2.7)],.635)
P.S+=[(122.245,'q64',([122.245,123.6],[1.4,3.1]),None,R),(123.6,'q63',([123.6,124.72],[2.3,3.8]),None,R),(124.72,'q62',([124.72,127.1],[.2,3.4]),None,R),(127.1,'e25',B25,None,R),(131.1,'q26',([131.1,135.35],[0,3.95]),None,R)]
SUB=[(77.9,"La passi direttamente\nsulla cute bagnata,"),(80.95,"non sui capelli."),(81.98,"Questo è il segreto."),(82.98,"Lo shampoo liquido\nspesso scivola via."),(85.75,"Questa barretta\nparte dalle radici."),
(87.78,"E poi c'è il massaggio."),(89.42,"60 secondi,\ncon i polpastrelli,"),(91.98,"piano."),(92.68,"I residui in superficie\nsi staccano,"),(94.9,"e se ne vanno\ncon il risciacquo."),
(96.53,"Quello che senti subito?"),(98.1,"Tanta schiuma,"),(99.2,"la cute pulita,"),(100.4,"una sensazione\ndi freschezza."),
(102.27,"Un solo gesto,"),(103.47,"una sola barretta."),(104.72,"2-3 volte a settimana,"),(106.2,"sotto la doccia."),
(107.5,"I capelli appaiono\npiù leggeri alla radice,"),(110.3,"più morbidi al tatto."),(111.44,"E torna la voglia\ndi scioglierli."),
(113.34,"Niente promesse\nmiracolose."),(115.34,"Niente abbonamento."),(116.7,"Un solo acquisto."),(117.8,"E 30 giorni\nper provarla:"),(119.95,"se non ti convince,"),(121.2,"ti rimborsiamo."),
(122.245,"Adesso, con il pack 2+2,"),(124.72,"paghi 2 barrette\ne ne ricevi 4."),(127.1,"Più 3 regali:"),(128.3,"il balsamo, la guida"),(129.7,"e la spedizione gratuita."),
(131.1,"Questa volta,\nparti dalle radici."),(133.05,"Clicca qui sotto\ne scopri il rituale.")]
Y=lambda t:1130 if P.pip(t) else (1560 if 115.3<=t<117.79 else 1390)
P.SL=[(t,lab(x,300,58,'#0E2347','white',34,20) if 115.3<=t<117.79 else lab(x,Y(t),44,'white','#0E2347')) for t,x in SUB]
TG=[(77.9,82.98,lab('2+2 GRATIS',300,50,'#0E2347','white',26,14)),(119.0,122.245,lab('30 GIORNI\nsoddisfatta o rimborsata',420,50,'#294869','white',34,24)),
(124.72,127.1,lab('2+2 GRATIS',400,104,'#0E2347','white',44,24)),(127.1,131.1,lab('+ 3 REGALI',1235,62,'#0E2347','white',32,18)),(131.1,140,lab("SCOPRI L'OFFERTA",420,66,'#E3171B','white',38,24))]
def ez(u): return u*u*(3-2*u)
def fond(s,t,v):
    k=s[1]; z,ax,ay=s[4]
    if k in P.IM: return P.zoom(P.IM[k],v,.5,.45)
    if k=='site':
        y=int(1780*ez(min(1,v/.62))); a=pg[y:y+H].copy(); a[:HD]=pg[:HD]; return a
    if k=='split':
        a=D.up(D.g('g10',v*1.25)); b=D.up(D.g('g9',v)); cx=int(np.interp(v,[0,.65,1.3,2,2.6],[790,650,410,600,780]))-270; cx=min(max(cx,0),540)
        o=np.hstack([a[:,150:690],b[:,cx:cx+540]]); o[:,537:543]=255; return o
    return P.zoom(D.up(D.g(k,v)),z,ax,ay)
def frame(i):
    t=i/30; s=[x for x in P.S if x[0]<=t+1e-6][-1]; B=fond(s,t,float(np.interp(t,*s[2]))).astype(np.float32)
    if s[3]:
        a=cv2.resize(D.g(s[3][0],np.interp(t,*s[3][1])),(660,1173),interpolation=cv2.INTER_AREA); c,al=key(a); h=900; al=al[:h,:,None]; r=B[H-h:,420:]; B[H-h:,420:]=c[:h]*al+r*(1-al)
    L=[x for x in P.SL if x[0]<=t+1e-6][-1][1]
    for r,m in [L]+[g for a,b,g in TG if a<=t+1e-6<b]: B=B*(1-m)+r*m
    return B.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1].endswith('.jpg'):
        T=[float(x) for x in sys.argv[2:]]; cv2.imwrite(sys.argv[1],np.vstack([np.hstack([cv2.resize(frame(round(x*30)),(270,480),interpolation=cv2.INTER_AREA) for x in T[k:k+8]]) for k in range(0,len(T)//8*8,8)])); sys.exit()

    from concurrent.futures import ThreadPoolExecutor as T
    if len(sys.argv)>2: F0,N=int(sys.argv[1]),int(sys.argv[2])
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[3] if len(sys.argv)>3 else 'p4_v.mp4'],stdin=sp.PIPE)
    with T(4) as e:
        for k in range(F0,N,24):
            for a in e.map(frame,range(k,min(N,k+24))): p.stdin.write(a.tobytes())
    p.stdin.close(); assert p.wait()==0; print('ok',N-F0)
