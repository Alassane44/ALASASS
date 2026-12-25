# V25 : montage complet cale sur la voix. Vides coupes, chaque groupe de plans demarre avec sa phrase.
import subprocess,json,re,sys,os,cv2,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; F='../mus/Poppins-Bold.ttf'; I='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V25_donna-45-anni/images_cles/'
WD=json.load(open('voce.json')); x,sr=sf.read('voce.wav')
o=subprocess.run('ffmpeg -v info -i voce.wav -af silencedetect=n=-38dB:d=0.25 -f null -',shell=True,capture_output=True,text=True).stderr
st=[float(v) for v in re.findall(r'silence_start: ([\d.]+)',o)]; en=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',o)]
K=[];p=0.0;out=[];pos=0.0     # morceaux gardes (debut source, fin source, debut sortie)
for a,b in zip(st,en):
    if b>=len(x)/sr-.05: K.append((p,a+.12,pos)); break
    g=.30 if b-a>.5 else .17
    K.append((p,a+g/2,pos)); pos+=a+g/2-p; p=b-g/2
def mp(t):
    for a,b,q in K:
        if t<=b: return q+max(0,t-a)
    return K[-1][2]+K[-1][1]-K[-1][0]
VF=mp(1e9)
f=int(.006*sr); pc=[]
for a,b,_ in K:
    y=x[int(a*sr):int(b*sr)].copy(); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); pc.append(y)
sf.write('voce_cut.wav',np.concatenate(pc),sr)
low=[w[0].lower().strip(" '.,") for w in WD]; cur=0
def find(s):   # instant (voix coupee) du debut d'une suite de mots, en avancant toujours
    global cur; s=s.lower().split()
    for i in range(cur,len(low)):
        if low[i:i+len(s)]==s: cur=i+1; t=WD[i][1]; break
    else: raise SystemExit('introuvable '+' '.join(s))
    e=[b for a,b in zip(st,en) if a-.25<=t<=b+.02]   # le mot commence en fait a la fin du silence
    return mp(e[0] if e else t)
SB=[("Ecco cosa succede\na una donna di 45 anni","ecco",0),("quando smette di dare\nla colpa alla genetica","quando smette",0),("e comincia a lavare la cute","e comincia",1420),("con la barretta del\nrituale coreano Zalvyo.","con la barretta",1420),
("Dal primo lavaggio, la schiuma\nva dritta dove serve:","dal primo",0),("sulla cute,\nnon sulle lunghezze.","sulla cute",0),("Il massaggio aiuta a sciogliere\nil sebo e i residui","il massaggio",0),("che si accumulano\nalla base dei capelli.","che si accumulano",0),
("Il rosmarino e il tea tree,","il rosmarino",0),("che tante donne\ngià conoscono,","che tante",0),("lasciano una sensazione\ndi freschezza","lasciano",0),("proprio alle radici.","proprio alle",0),
("E con il ginseng,","e con il",0),("lavarsi i capelli diventa","lavarsi",0),("un piccolo momento\ntutto per lei.","un piccolo",0),("Lavaggio dopo lavaggio,\nl'acqua porta via","lavaggio dopo",0),("quello che si era\naccumulato.","quello che",0),
("E qui diventa interessante.","e qui",0),("Dopo il primo giorno\nla cute è leggera e fresca.","dopo il",0),("Una sensazione di pulito\nche non sentiva da tempo.","una sensazione",0),("Dopo un mese è diventata\nun'abitudine:","dopo un",1520),
("sessanta secondi sotto\nla doccia, e via.","60 secondi",0),("Dopo tre mesi porta di nuovo\ni capelli sciolti.","dopo tre",0),("La parrucchiera le chiede\ncosa sta usando.","la parrucchiera",0),("E suo marito le chiede\nse ha cambiato qualcosa.","e suo",0),
("Dopo sei mesi si vede.","dopo sei",0),("Da come si guarda\nallo specchio.","da come",0),("Da come si tocca\ni capelli.","da come",0),("E tra loro qualcosa\nsi è riacceso.","e tra",0),("Ridono di più,","ridono",0),("restano svegli a parlare,","restano",0),
("vicini come non lo erano\nda tanto.","vicini",0),("Lei si sente di nuovo\nse stessa.","lei si",0),("E i suoi capelli, finalmente,\nsono dalla sua parte.","e i suoi",1590),("Questo è il rituale\ncoreano Zalvyo.","questo è",0),("Barretta sulle radici,","barretta sulle",1560),
("sessanta secondi\ndi massaggio, risciacquo.","60 secondi",0),("Due o tre volte\na settimana.","due o",0),("Provala per trenta giorni.","provala",1500),("Se non ti convince,\nti rimborsiamo.","se non",1740),("Con il pack due più due,","con il",1690),
("paghi due barrette\ne ne ricevi quattro.","paghi",1530),("Più tre regali: il balsamo,","più tre",1530),("la guida e la\nspedizione gratuita.","la guida",1690),("I tuoi capelli possono","i tuoi",0),("tornare dalla tua parte.","tornare",1690),("Clicca qui sotto\ne scopri l'offerta.","clicca",630)]
TT=[round(find(s[1])*30) for s in SB]; TT[0]=0; END=round((VF+1.1)*30)
# plan, genre, source, debut, fin, duree d'origine en images, verrou (ne pas elargir l'extrait)
c='clip';k='carte';z='zoom'
G=[(0,[(1,c,'v01.mp4',0,4.57,137,0)]),(2,[('2a',c,'v02.mp4',0,3.6,108,0),('2b',c,'a_02b.mp4',1.8,3.367,47,0)]),
(4,[(3,k,'a_03.mp4',.4,3.3,55,0),(4,c,'k_04.mp4',0,1.833,55,1),(5,c,'k_05.mp4',0,1.067,32,1)]),(6,[(6,c,'a_06.mp4',.3,4,93,0),(7,k,'a_07.mp4',.6,3.2,60,0)]),
(8,[(8,c,'k_08.mp4',0,.8,24,1),(9,c,'b_09.mp4',.1,3.9,104,0),(10,c,'b_10.mp4',0,1.1,33,0),(11,c,'k_11.mp4',0,.5,15,1),(12,c,'k_12.mp4',0,.467,14,1),(13,c,'k_13.mp4',0,.933,28,1),(14,c,'k_14.mp4',0,1.067,32,1),(15,c,'k_15.mp4',0,.767,23,1)]),
(12,[(16,c,'b_16.mp4',.4,2.8,72,0),(17,c,'b_17.mp4',0,2.033,61,0),(18,c,'b_17.mp4',2.9,3.4,15,1),(19,c,'k_19.mp4',0,.867,26,1),(20,c,'k_20.mp4',0,.7,21,1)]),
(15,[(21,z,'plan_21.jpg',1,1.05,26,0),(22,c,'d_22.mp4',0,3.9,80,0)]),(17,[(23,c,'d_23.mp4',0,3.8,106,0)]),
(18,[(24,c,'d_24.mp4',0,2,45,0),(25,c,'d_25.mp4',0,.933,28,1),(26,c,'d_26.mp4',.3,2.9,55,0),(27,c,'d_27.mp4',1.3,2.7,31,0),(28,c,'d_28.mp4',1.3,3.2,47,0)]),
(20,[(30,c,'d_30.mp4',2,3.2,33,0),(31,c,'d_31.mp4',.1,2.6,49,0),(32,c,'d_32.mp4',1.45,3.9,66,0)]),(22,[(33,'photo','plan_33.jpg',1,1,41,0),(34,c,'d_34.mp4',1.2,2.5,33,0)]),
(23,[(35,c,'d_35.mp4',.1,3.0,76,0),(36,c,'d_36.mp4',.1,2.3,57,0),(37,c,'d_37.mp4',.3,2.6,59,0)]),(25,[(38,c,'d_38.mp4',.3,1.4,28,0),(39,c,'d_39.mp4',1.0,1.9,22,0),(40,c,'d_40.mp4',.5,1.5,25,0),(41,c,'d_41.mp4',0,2.4,78,0)]),
(28,[(42,c,'d_41.mp4',3.1,4.95,58,0)]),(29,[(43,c,'d_43.mp4',0,2.0,64,0),(44,c,'d_43.mp4',2.1,4.7,74,0),(45,c,'d_45.mp4',.3,3.0,74,0)]),(32,[(46,c,'d_46.mp4',.6,2.8,59,0)]),(33,[(47,c,'d_47.mp4',.4,3.4,76,0)]),
(34,[(48,z,I+'plan_19.jpg',1,1.05,41,0),(49,z,I+'plan_05.jpg',1.06,1,41,0)]),(35,[(50,z,'plan_50.jpg',1,1.07,60,0)]),
(36,[(51,c,'d_51.mp4',1.2,1.75,15,0),(52,c,'d_52.mp4',.3,1.05,20,0),(53,c,'d_53.mp4',.5,1.25,20,0),(54,c,'d_54.mp4',.2,1.0,22,0)]),(38,[(55,c,'d_55.mp4',.4,1.9,42,0),(56,c,'d_56.mp4',1.5,2.4,23,0)]),(39,[(57,c,'d_57.mp4',.2,2.2,55,0)]),
(40,[('62b',c,'d_62.mp4',0,1.5,45,0)]),(41,[(58,z,'pack1.png',1,1.02,15,0)]),('ricevi',[(59,z,'pack2.png',1.02,1.04,28,0)]),(42,[(60,z,'pack3.png',1.04,1.06,21,0)]),(43,[(61,c,'d_26.mp4',2.6,4.0,40,0),(62,c,'d_62.mp4',2.2,4.0,60,0)]),
(44,[(63,c,'d_63.mp4',1.4,2.7,30,0),(64,c,'d_64.mp4',1.4,2.2,24,0),(65,c,'d_65.mp4',.75,1.4,15,1),(66,z,'plan_66.jpg',1,1.05,21,0)]),(46,[(67,z,'carte67.jpg',1,1.035,119,0)])]
cur=0; ric=round(mp([w for w in WD if w[0].lower()=='ricevi'][0][1]-.18)*30)
B=[(ric if g=='ricevi' else TT[g])-(0 if g==0 else 2) for g,_ in G]+[END]; R=[]
for (g,P),a,b in zip(G,B,B[1:]):
    tot=sum(p[5] for p in P); e=0; cu=[round((b-a)*sum(p[5] for p in P[:i])/tot) for i in range(len(P)+1)]
    for i,p in enumerate(P): R.append((*p,cu[i+1]-cu[i],a+cu[i]))
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def sub(t,n,Y):
    Y=Y or 1290; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,46); q=dict(font=f,anchor='mm',align='center',spacing=8)
    b=d.multiline_textbbox((W/2,Y),t,**q); d.rounded_rectangle((b[0]-28,b[1]-20,b[2]+28,b[3]+20),20,fill='white'); d.multiline_text((W/2,Y),t,fill='#0E2347',**q); im.save(n)
CG=',colorbalance=rm=.05:bm=-.06:rh=.03:bh=-.04,format=yuv420p'
def go(q):
    n,ge,s,a,b,o_,lock,kk,_=q; o=f'm_{n}.mp4'; X=['-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',o]; ff=['ffmpeg','-v','error','-y','-threads','2']
    if ge in('clip','carte'):
        L=(b-a)*kk/o_
        if not lock or L<b-a: b=min(dur(s)-.04,a+L)
        tr=f"trim={a}:{b:.3f},setpts=(PTS-STARTPTS)*{kk/30/(b-a):.5f}"; tail=f",fps=30,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop=8,trim=end_frame={kk}"
        q3=kk/30/(b-a)
    rot="format=rgba,pad=796:1382:18:18:0x0E2347,pad=804:1390:4:4:black@0,rotate=(4-5*exp(-5*t))*PI/180:ow=rotw(4*PI/180):oh=roth(4*PI/180):c=black@0"
    if ge=='clip': subprocess.run(ff+['-i',s,'-vf',tr+',scale=1080:1920:flags=lanczos'+(CG if n in(64,65) else '')+tail,'-an']+X,check=True); return n,round(1/q3,2)
    if ge in('carte','photo'):
        src=['-i',s] if ge=='carte' else ['-loop','1','-framerate','30','-t','6','-i',s]
        fc=f"[0:v]{(tr+',') if ge=='carte' else ''}scale=760:1346:flags=lanczos,fps=30,{rot}[c];[1:v][c]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p,trim=end_frame={kk}"
        subprocess.run(ff+src+['-loop','1','-framerate','30','-t','8','-i','fond.png','-filter_complex',fc]+X,check=True); return n,1
    m=cv2.resize(cv2.imread(s),(1080,1920),interpolation=cv2.INTER_AREA)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-']+X,stdin=subprocess.PIPE)
    for i in range(kk):
        z_=a+(b-a)*i/max(1,kk-1); M=np.float32([[z_,0,540*(1-z_)],[0,z_,960*(1-z_)]]); p.stdin.write(cv2.warpAffine(m,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); assert p.wait()==0; return n,1
if __name__=='__main__':
    print('voix',round(VF,2),'video',END/30); print(' '.join(f'{r[0]}:{r[7]/30:.2f}({r[7]/r[5]:.2f})' for r in R))
    if len(sys.argv)>1: sys.exit()
    for i,s in enumerate(SB): sub(s[0],f'g{i}.png',s[2])
    with T(3) as e: print('vitesse',dict(e.map(go,R)))
    json.dump([(str(r[0]),r[8],r[7]) for r in R],open('m.json','w'))
