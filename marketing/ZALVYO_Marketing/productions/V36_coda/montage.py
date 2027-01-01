# Montage V36, cale sur la chanson. usage : python3 montage.py sortie.mp4 [fin_s]
# plan = (debut, clip ou image, debut dans le clip, cadre (largeur, centre x, centre y) ou None)
import sys,os,hashlib,subprocess as sp,tempfile
from concurrent.futures import ThreadPoolExecutor as T
ici=os.path.dirname(os.path.abspath(__file__));os.chdir(ici);sys.path.insert(0,'..');from zoom_fluide import zoom
FPS=24;FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
P=[(0,1,0,None),(1.04,1,1.04,(405,264,520)),(1.87,1,1.87,None),
(2.5,2,0,(560,310,500)),(2.85,2,1.85,None),
(5,3,.2,None),(6.3,3,1.5,(540,290,560)),(7.3,3,2.5,None),
(8.5,4,0,None),(9.8,4,1.3,(520,400,660)),
(11,5,.2,None),(12.3,5,1.5,(430,430,520)),
(13.5,6,.2,None),(14.8,6,1.5,(500,350,480)),
(16.5,7,0,None),(18.5,7,2,(440,290,720)),(19.5,7,3,None),
(20.5,8,.3,None),(21.7,8,1.5,(460,340,470)),
(23,9,.2,None),(24.3,9,1.5,(520,320,600)),
(25.4,10,.3,None),(26.6,10,1.5,(470,310,520)),
(27.8,11,.5,(460,440,500)),(28.5,11,1.9,None),
(30,12,0,None),(31.7,12,1.7,(500,270,560)),(32.5,12,2.9,None),
(33.2,13,.3,None),(34.7,13,1.8,(480,375,480)),(35.8,13,3.1,None),
(36.7,14,.8,None),(38.1,14,2.2,(500,350,480)),
(39.5,15,0,None),(41.1,15,1.6,(460,260,850)),
(42.6,16,0,None),(44.2,16,2.2,(420,340,600)),
(45.5,17,.3,None),(47.1,17,1.9,(470,330,460)),
(48.5,18,0,None),(50.2,43,.4,None),
(52.1,19,.5,None),
(54,20,.2,None),(55.9,20,2.6,(460,330,540)),
(57.2,22,.6,None),(58.5,21,.5,None),
(59.8,44,.2,None),(61.2,44,2,None),
(62.6,42,0,None),
(64,23,.8,None),(65,23,3.1,None),
(65.8,24,.3,None),(67.2,42,2.2,None),(68.4,24,2.3,None),
(69.5,25,0,None),(71,25,1.5,(470,320,450)),(72.3,25,2.8,None),
(73.5,26,0,None),
(77.5,27,0,None),(78.9,27,1.4,(480,370,520)),(80.3,27,2.8,None),
(81.5,28,0,None),(82.8,28,1.3,None),(84.2,28,2.7,(520,430,560)),
(85.5,29,0,None),(86.8,29,1.3,(520,420,620)),
(88.2,30,0,None),(89.6,30,1.4,(560,350,640)),
(91,31,0,None),(92.4,31,1.4,(500,370,560)),
(93.9,32,.2,None),(95.4,32,1.7,(440,350,420)),
(97,33,0,None),(98.6,33,1.6,(610,360,690)),
(100.2,34,0,None),(102.1,34,1.9,(480,480,560)),
(104.2,35,0,None),(105.6,35,1.4,(520,420,480)),(107,35,2.8,None),
(108.2,36,0,None),(109.7,36,1.5,(480,370,440)),(111,36,2.8,None),
(112.2,37,0,None),(113.7,37,1.5,(600,360,900)),(115,37,2.8,None),
(116.2,38,2.4,(624,360,611)),(117.7,38,0,None),
(121.7,39,0,None),(123.7,39,2,(500,370,480)),
(125.7,40,0,None)]
L=[(0,'La coda troppo stretta'),(3.2,'mi tirava anche i pensieri'),(5.5,"L'elastico ogni mattina"),(7.8,'si teneva i miei capelli'),
(10.7,'Da bambina,|a lezione di danza'),(13.2,'lo chignon tirato su'),(15.7,'«Stai ferma, che quasi|ho finito»'),(17.7,'e io non mi muovevo più'),
(20.5,'Poi un giorno,|nello specchio'),(23,'le tempie rade, proprio lì'),(25.4,'Li taglio corti|o li lascio lunghi?'),(27.8,'Ogni notte andava così'),
(30,'Dieci flaconi|sulla mensola'),(33.2,'e la coda|sempre più sottile'),(36.7,'Curavo solo|le lunghezze'),(39.6,'la cute|non la guardavo mai'),
(42.6,'Lascia andare,|lascia andare'),(45.3,'non tirarli più'),(48.5,'Prima la cute,|con le mani'),(51.4,'sessanta secondi'),(52.9,'e respiri anche tu'),(55.6,''),
(57.2,'Una barretta verde'),(59.8,"e un po' d'acqua"),(61.2,'il resto|non mi serve più'),(64,''),(65.8,"L'acqua, la schiuma,|le mie dita"),
(68.4,'via la lacca|e il sebo di ieri'),(72,''),(73.8,'Ho chiuso gli elastici|in un cassetto'),
(77.6,'e con loro|i miei pensieri'),(82.8,'La parrucchiera|si è fermata'),(85.5,'«Che leggeri!|Ma che hai fatto?»'),
(88.2,'Ho fatto un giro|sulla sedia'),(91,"e ho riso,|tutto d'un fiato"),(93.9,'Lascia andare,|lascia andare'),(97,'non tirarli più'),
(100.2,'Oggi li porto sciolti|nel vento'),(103.8,'e sorridi anche tu'),(108.5,'Ne prendi due',850),(112.8,'ne arrivano quattro',210),
(116.7,''),(123.7,'Lascia andare'),(125.7,"Scopri l'offerta qui sotto",950)]  # 3e valeur : hauteur, pour ne pas cacher les barres
out=sys.argv[1];FIN=float(sys.argv[2]) if len(sys.argv)>2 else 129.7
d=tempfile.mkdtemp();CACHE=tempfile.gettempdir()+'/v36_plans';os.makedirs(CACHE,exist_ok=True);fr=[round(p[0]*FPS) for p in P]+[round(FIN*FPS)]
def plan(i):
    t,c,a,k=P[i];n=fr[i+1]-fr[i]
    s=f'images_cles/scena_{int(c[1:]):02}.jpg' if isinstance(c,str) else f'clips/C{c}.mp4'
    o=CACHE+'/'+hashlib.md5(repr((c,a,k,n,os.path.getmtime(s))).encode()).hexdigest()+'.mp4'
    if os.path.exists(o): return o
    if isinstance(c,str): zoom(f'images_cles/scena_{int(c[1:]):02}.jpg',o,n/FPS,*a,fps=FPS);return o
    assert a+n/FPS<=4.03,(P[i],n/FPS)
    f=''
    if k:
        w,x,y=k;h=round(w*16/9);w-=w%2;h-=h%2;f=f'crop={w}:{h}:{max(0,min(720-w,x-w//2))}:{max(0,min(1280-h,y-h//2))},scale=720:1280:flags=lanczos,unsharp=5:5:.5,'
    sp.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f'clips/C{c}.mp4','-an','-vf',f+f'fps={FPS},tpad=stop_mode=clone:stop_duration=1,setsar=1,format=yuv420p','-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','veryfast',o],check=True);return o
with T(4) as x: fs=list(x.map(plan,range(len(P))))
open(f'{d}/l','w').write(''.join(f"file '{f}'\n" for f in fs))
# etiquettes : texte 30 px, une seule boite blanche, coins arrondis de 20 px (retour d'Alass)
from PIL import Image,ImageDraw,ImageFont
TAILLE,RAYON,K=30,20,4;ft=ImageFont.truetype(FONT,TAILLE*K);inp=[];g='[0:v]null[v0]';n=0
for i,(t0,s,*hy) in enumerate(L):
    if not s or t0>=FIN: continue
    e=min(FIN,L[i+1][0] if i+1<len(L) else FIN);ls=s.split('|');li=40
    w=int(max(ft.getlength(q) for q in ls)/K)+44;h=li*len(ls)+20;w+=w%2
    im=Image.new('RGBA',(w*K,h*K),(0,0,0,0));dr=ImageDraw.Draw(im);dr.rounded_rectangle((0,0,w*K-1,h*K-1),RAYON*K,fill='white')
    for j,q in enumerate(ls): dr.text((w*K/2,(10+li*(j+.5))*K),q,font=ft,fill='black',anchor='mm')
    f=f'{d}/e{i}.png';im.resize((w,h),Image.LANCZOS).save(f);inp+=['-i',f];n+=1
    g+=f";[v{n-1}][{n+1}:v]overlay=(W-w)/2:{hy[0] if hy else 1090}-h/2:enable='gte(t,{t0})*lt(t,{e})'[v{n}]"
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/l','-i','musique/V36_chanson_finale.wav',*inp,'-filter_complex',g,'-map',f'[v{n}]','-map','1:a','-af','alimiter=limit=0.84:level=false','-t',str(FIN),'-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print(len(P),'plans',FIN,'s')
