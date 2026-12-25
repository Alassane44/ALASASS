# V26 passages 10 a 14 (49,53 a 78,07 s). Reprend part2.py et debut.py.
import sys,cv2,numpy as np,subprocess as sp
import part2 as P, debut as D
from debut import lab,V25,W,H,fr
I='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V26_presentatrice-3d/images_cles/lot3_'
F0=1486; N=round(78.067*30); of=P.of; R=P.R
for k in (1,2,3,5,6,7,11,13): D.C[f'e{k}']=f'e{k}.mp4'
for k in ('02b','06','09','24','26','28','35','40'): D.C['q'+k]=V25+f'plan_{k}.mp4'
P.IM.update(r4=cv2.imread(I+'4.jpg'),r8=cv2.imread(I+'8.jpg'))
B11=of(55.75,[(.2,-.2),(.28,-.25),(2.0,-.24),(2.34,-.2),(2.5,-.06),(3.3,-.06)])
B13=of(68.96,[(.2,-.2),(1.3,-.2),(1.36,-.18),(1.52,.17),(3.3,.17),(3.62,.08),(4.12,-.08),(4.5,-.07)])
P.S=[(49.4,'e1',([49.53,50.5],[.1,1.2]),None,R),(50.5,'r4',([50.5,52.33],[1,1.12]),None,R),(52.33,'e3',([52.33,54.55],[.2,2.75]),None,R),(54.55,'e2',([54.55,55.76],[1.6,3.1]),None,R),
(55.76,'e11',B11,None,R),(58.8,'e5',([58.8,59.77],[.5,1.7]),None,R),
(59.77,'e6',([59.77,61.5],[0,1.45]),None,(1.08,.5,0)),(61.5,'q24',([61.5,62.38],[.5,1.4]),None,R),(62.38,'q28',([62.38,63.6],[.6,2.0]),None,R),(63.6,'q06',([63.6,65.0],[.9,3.0]),None,R),(65.0,'q35',([65.0,66.58],[0,1.7]),None,R),
(66.58,'q26',([66.58,69.02],[1.0,3.6]),None,R),(69.02,'e7',([69.02,71.0],[0,1.5]),('e13',B13),R),(71.0,'r8',([71.0,73.38],[1,1.13]),('e13',B13),R),
(73.38,'q09',([73.38,75.55],[.2,2.6]),None,R),(75.55,'q02b',([75.55,76.85],[.4,1.8]),None,R),(76.85,'q40',([76.85,78.1],[1.2,2.6]),None,R)]
SUB=[(49.4,"Intanto lei si guarda la riga,\nogni mattina."),(52.33,"Lega i capelli sempre\nnello stesso modo."),(54.55,"E non li scioglie più."),
(55.76,"Il rituale coreano\nribalta l'ordine:"),(57.97,"prima la cute,"),(58.8,"poi le lunghezze."),(59.77,"La schiuma avvolge\nil sebo e i residui."),(62.38,"Il massaggio li scioglie."),(63.6,"L'acqua li porta via."),(64.85,"E la radice torna leggera."),
(66.58,"Ma la schiuma, da sola,\nnon basta."),(69.02,"Conta dove la metti."),(70.2,"Se resta sulle lunghezze,"),(71.86,"alla base arriva poco."),(73.38,"Serve qualcosa che arrivi\ndritto alla cute."),(75.55,"È la barretta del Rituale\nCoreano Zalvyo.")]
Y=lambda t:1465 if P.pip(t) else 1390
P.SL=[(t,lab(x,Y(t),44,'white','#0E2347')) for t,x in SUB]
TAG=lab('2+2 GRATIS',300,50,'#0E2347','white',26,14)
def frame(i):
    a=P.frame(i)
    if i/30>=75.55:
        r,m=TAG; a=(a*(1-m)+r*m).clip(0,255).astype(np.uint8)
    return a
if __name__=='__main__':
    if len(sys.argv)>1:
        T=[float(x) for x in sys.argv[1:]]; cv2.imwrite('c45_ess3.jpg',np.vstack([np.hstack([cv2.resize(frame(round(x*30))[200:1550],(270,338),interpolation=cv2.INTER_AREA) for x in T[k:k+8]]) for k in range(0,len(T),8)])); sys.exit()
    from concurrent.futures import ThreadPoolExecutor as T
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1350','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','c45_p3_v.mp4'],stdin=sp.PIPE)
    with T(4) as e:
        for k in range(F0,N,24):
            for a in e.map(frame,range(k,min(N,k+24))): p.stdin.write(a[200:1550].tobytes())
    p.stdin.close(); assert p.wait()==0; print('ok',N-F0)
