# V26 passages 5 a 9 (16,27 a 49,5 s). Reprend les fonctions de debut.py.
import sys,cv2,numpy as np,subprocess as sp
import debut as D
from debut import lab,V25,W,H,fr,key
L2='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V26_presentatrice-3d/images_cles/lot2_'
F0=488; END=49.533; N=round(END*30)
for k,f in dict(d1='d1.mp4',d2='d2.mp4',d3='d3.mp4',d5='d5.mp4',d6='d6.mp4',d7='d7.mp4',d17='d17.mp4',d18='d18.mp4',d19='d19.mp4',p07=V25+'plan_07.mp4',p32=V25+'plan_32.mp4').items(): D.C[k]=f
IM={'p11':fr(V25+'plan_11.mp4')[0],'p12':fr(V25+'plan_12.mp4')[0],'p14':fr(V25+'plan_14.mp4')[0],'i4':cv2.imread(L2+'4.jpg'),'i8':cv2.imread(L2+'8.jpg')}
def of(g0,L): return [g0-.15+t for t,_ in L],[t+o for t,o in L]
B7=of(32.105,[(0,.14),(.5,.14),(.9,.15),(1.3,.19),(1.7,.21),(2.1,.22),(2.5,.23),(3.06,.24)])
B7b=of(32.105,[(3.0,.72),(3.2,.80),(3.92,.82),(4.16,.84),(4.66,.74),(5.18,.68),(6.02,.70),(6.3,.68)])
B8=of(41.915,[(0,0),(1.3,0),(1.7,.08),(2.1,.11),(2.5,.13),(2.9,.14),(3.3,.16),(3.7,.16)])
B9=of(45.395,[(0,.08),(.5,.08),(.9,.12),(1.3,.15),(1.7,.18),(2.1,.19),(2.5,.22),(2.9,.26),(3.3,.34),(4.4,.34)])
# debut, fond, (temps, temps source ou zoom), presentatrice, (zoom, ancrage x, ancrage y)
R=(1,.5,.25)
S=[(16.2,'p14',([16.27,18.5],[1,1.10]),None,R),(18.5,'d1',([18.5,20.6],[.1,1.8]),None,R),(20.6,'p32',([20.6,22.3],[1.4,3.5]),None,R),
(22.3,'p11',([22.3,25.2],[1,1.14]),None,R),(25.2,'p12',([25.2,27.25],[1,1.10]),None,R),(27.25,'d2',([27.25,29.88],[0,3.3]),None,R),(29.88,'d3',([29.88,32.1],[0,1.95]),None,R),
(32.105,'p07',([32.105,35.0],[.5,3.3]),('d17',B7),R),(35.0,'d1',([35.0,38.1],[1.85,3.95]),('d17',B7b),(1.25,0,.6)),(38.12,'i4',([38.12,39.6],[1,1.07]),None,R),
(39.6,'d5',([39.6,41.9],[1.5,3.8]),None,R),(41.915,'d6',([41.915,45.39],[.1,2.75]),('d18',B8),(1.15,0,1)),
(45.395,'d7',([45.395,46.9],[.4,2.4]),('d19',B9),R),(46.9,'c5',([46.9,47.93],[0,1.3]),('d19',B9),R),(47.93,'i8',([47.93,49.6],[1,1.09]),('d19',B9),R)]
SUB=[(16.2,"Radici pesanti,\ncapelli piatti:"),(18.5,"non è colpa tua."),(19.62,"E non è detto che ti serva\nun altro flacone."),(22.3,"Guarda alla radice."),(23.42,"Il sebo è normale:"),(25.2,"la cute lo produce\nogni giorno."),(27.25,"Ma insieme al calcare\ne ai residui di prodotto"),(29.88,"si ferma proprio lì,\nalla base."),
(32.105,"Lavaggio dopo lavaggio\nlo strato si accumula."),(35.0,"E alla radice i capelli\nappaiono più pesanti,"),(38.12,"più piatti, più spenti."),(39.6,"Puoi cambiare shampoo,\nmaschera, olio."),(41.915,"Se finisce tutto\nsulle lunghezze,"),(43.6,"la cute resta trascurata."),(45.395,"Così compri\nun altro flacone."),(46.9,"E poi un altro."),(47.93,"E il mobiletto si riempie.")]
pip=lambda t:[x for x in S if x[0]<=t+1e-6][-1][3]
SL=[(t,lab(x,1465 if pip(t) else 1390,44,'white','#0E2347')) for t,x in SUB]
# etiquettes qui suivent les monstres (x4 par rapport a la planche 270x480), temps du clip d2
ct=[0,.66,1.33,2,2.66,3.33,4]
TG=[('SEBO',27.4,[42,50,60,73,88,85,80],[210,213,215,205,192,190,192],-62),('CALCARE',27.95,[80,80,87,83,77,70,66],[225,228,232,240,250,262,268],62),('RESIDUI',28.8,[190,190,188,195,203,207,210],[222,225,228,235,240,250,252],-62)]
TL=[(lab(n,960,42,'#0E2347','white',18,9),*z) for n,*z in TG]
def zoom(a,z,ax,ay):
    if a.shape[:2]!=(H,W): a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4)
    if z==1: return a
    return cv2.warpAffine(a,np.float32([[z,0,W*ax*(1-z)],[0,z,H*ay*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def frame(i):
    t=i/30; s=[x for x in S if x[0]<=t+1e-6][-1]; v=float(np.interp(t,*s[2])); z,ax,ay=s[4]
    if s[1] in IM: B=zoom(IM[s[1]],v,.5,.45).astype(np.float32)
    else: B=zoom(D.up(D.g(s[1],v)),z,ax,ay).astype(np.float32)
    if s[3]:
        a=cv2.resize(D.g(s[3][0],np.interp(t,*s[3][1])),(528,938),interpolation=cv2.INTER_AREA); c,al=key(a); h=720; c=c[:h,32:]; al=al[:h,32:,None]; r=B[1550-h:1550,:496]; B[1550-h:1550,:496]=c*al+r*(1-al)
    if s[1]=='d2':
        for (r,m),t0,X,Y,dy in TL:
            if t>=t0:
                x=np.clip(np.interp(v,ct,X)*4,130,950); y=np.interp(v,ct,Y)*4+dy*2; Mx=np.float32([[1,0,x-540],[0,1,y-960]]); m2=cv2.warpAffine(m,Mx,(W,H))[...,None]; B=B*(1-m2)+cv2.warpAffine(r,Mx,(W,H))*m2
    r,m=[x for x in SL if x[0]<=t+1e-6][-1][1]; B=B*(1-m)+r*m
    return B.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        T=[float(x) for x in sys.argv[1:]]; cv2.imwrite('c45_ess2.jpg',np.vstack([np.hstack([cv2.resize(frame(round(x*30))[200:1550],(270,338),interpolation=cv2.INTER_AREA) for x in T[k:k+8]]) for k in range(0,len(T),8)])); sys.exit()
    from concurrent.futures import ThreadPoolExecutor as T
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1350','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','c45_p2_v.mp4'],stdin=sp.PIPE)
    with T(4) as e:
        for k in range(F0,N,24):
            for a in e.map(frame,range(k,min(N,k+24))): p.stdin.write(a[200:1550].tobytes())
    p.stdin.close(); assert p.wait()==0; print('ok',N-F0)
