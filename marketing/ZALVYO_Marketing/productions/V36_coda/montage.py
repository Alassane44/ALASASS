# Montage V36, cale sur la chanson. usage : python3 montage.py sortie.mp4 [fin_s]
# plan = (debut, clip ou image, debut dans le clip, cadre (largeur, centre x, centre y) ou None)
import sys,os,subprocess as sp,tempfile
from concurrent.futures import ThreadPoolExecutor as T
ici=os.path.dirname(os.path.abspath(__file__));os.chdir(ici);sys.path.insert(0,'..');from zoom_fluide import zoom
FPS=24;FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
P=[(0,1,0,None),(1.04,1,1.04,(405,264,520)),(1.87,1,1.87,None),
(2.5,2,0,(560,310,500)),(2.85,2,1.85,None),
(5,3,.2,None),(6.3,3,1.5,(540,290,560)),(7.3,3,2.5,None),
(8.5,'i4',(1,1.12,.5,.55),None),(9.8,'i4',(1.45,1.6,.5,.6),None),
(11,5,.2,None),(12.3,5,1.5,(430,430,520)),
(13.5,6,.2,None),(14.8,6,1.5,(500,350,480)),
(16.5,7,0,None),(18.5,7,2,(440,290,720)),(19.5,7,3,None),
(20.5,8,.3,None),(21.7,8,1.5,(460,340,470)),
(23,'i9',(1,1.15,.5,.45),None),
(25.4,10,.3,None),(26.6,10,1.5,(470,310,520)),
(27.8,11,.5,(460,440,500)),(28.5,11,1.9,None),
(30,12,0,None),(31.7,12,1.7,(500,270,560)),(32.5,12,2.9,None),
(33.2,13,.3,None),(34.7,13,1.8,(480,375,480)),(35.8,13,3.1,None),
(36.7,14,.8,None),(38.1,14,2.2,(500,350,480)),
(39.5,'i15',(1,1.14,.45,.7),None),(41.1,'i15',(1.5,1.68,.25,.85),None),
(42.6,16,0,None),(44.2,16,2.2,(420,340,600)),
(45.5,17,.3,None),(47.1,17,1.9,(470,330,460)),
(48.5,18,0,None),(49.7,18,2.4,(540,330,490)),
(51.3,19,.5,None),(52.7,19,2.1,(520,330,480)),
(54,20,.2,None),(55.9,20,2.6,(460,330,540)),
(57.2,21,0,None),(58.5,21,1.3,(540,370,600)),(59.7,21,2.5,None),
(60.8,22,0,None),(62.4,22,1.6,(520,360,690)),
(64,23,.8,None),(65,23,3.1,None),
(65.8,24,.3,None),(67.4,24,1.9,(520,460,780)),
(69.5,25,0,None),(71,25,1.5,(470,320,450)),(72.3,25,2.8,None),
(73.5,26,0,None)]
L=[(0,'La coda troppo stretta'),(3.2,'mi tirava anche i pensieri'),(5.5,"L'elastico ogni mattina"),(7.8,'si teneva i miei capelli'),
(10.7,'Da bambina,|a lezione di danza'),(13.2,'lo chignon tirato su'),(15.7,'«Stai ferma, che quasi|ho finito»'),(17.7,'e io non mi muovevo più'),
(20.5,'Poi un giorno,|nello specchio'),(23,'le tempie rade, proprio lì'),(25.4,'Li taglio corti|o li lascio lunghi?'),(27.8,'Ogni notte andava così'),
(30,'Dieci flaconi|sulla mensola'),(33.2,'e la coda|sempre più sottile'),(36.7,'Curavo solo|le lunghezze'),(39.6,'la cute|non la guardavo mai'),
(42.6,'Lascia andare,|lascia andare'),(45.3,'non tirarli più'),(48.5,'Prima la cute,|con le mani'),(51.4,'sessanta secondi'),(52.9,'e respiri anche tu'),(55.6,''),
(57.2,'Una barretta verde'),(59.8,"e un po' d'acqua"),(61.2,'il resto|non mi serve più'),(64,''),(65.8,"L'acqua, la schiuma,|le mie dita"),
(68.4,'via la lacca|e il sebo di ieri'),(72,''),(73.8,'Ho chiuso gli elastici|in un cassetto')]
out=sys.argv[1];FIN=float(sys.argv[2]) if len(sys.argv)>2 else 77.5
d=tempfile.mkdtemp();fr=[round(p[0]*FPS) for p in P]+[round(FIN*FPS)]
def plan(i):
    t,c,a,k=P[i];n=fr[i+1]-fr[i];o=f'{d}/{i:03}.mp4'
    if isinstance(c,str): zoom(f'images_cles/scena_{int(c[1:]):02}.jpg',o,n/FPS,*a,fps=FPS);return o
    assert a+n/FPS<=4.03,(P[i],n/FPS)
    f=''
    if k:
        w,x,y=k;h=round(w*16/9);w-=w%2;h-=h%2;f=f'crop={w}:{h}:{max(0,min(720-w,x-w//2))}:{max(0,min(1280-h,y-h//2))},scale=720:1280:flags=lanczos,unsharp=5:5:.5,'
    sp.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f'clips/C{c}.mp4','-an','-vf',f+f'fps={FPS},tpad=stop_mode=clone:stop_duration=1,setsar=1,format=yuv420p','-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','veryfast',o],check=True);return o
with T(4) as x: fs=list(x.map(plan,range(len(P))))
open(f'{d}/l','w').write(''.join(f"file '{f}'\n" for f in fs))
v=[]
for i,(t,s) in enumerate(L):
    e=L[i+1][0] if i+1<len(L) else FIN
    ls=[q for q in s.split('|') if q]
    for j,q in enumerate(ls):
        g=f'{d}/t{i}_{j}';open(g,'w').write(q)
        v.append(f"drawtext=fontfile={FONT}:textfile={g}:fontsize=38:fontcolor=black:box=1:boxcolor=white:boxborderw=16:x=(w-text_w)/2:y={1060+62*j}-max(0\\,ascent)*0:y_align=font:enable='gte(t,{t})*lt(t,{e})'")
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/l','-i','musique/V36_chanson_coupee.wav','-map','0:v','-map','1:a','-vf',','.join(v),'-t',str(FIN),'-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print(len(P),'plans',FIN,'s')
