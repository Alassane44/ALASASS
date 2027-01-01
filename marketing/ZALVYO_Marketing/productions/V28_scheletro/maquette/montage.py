# Montage V28 : plans (debut, source, entree, zoom, cx, cy), sous-titres, 3 etiquettes, voix + musique + bruitages discrets
import os,re,json,subprocess as sp,sys,difflib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'..');from zoom_fluide import zoom
T=os.environ['TMPV'];os.makedirs(T,exist_ok=True);FIN=76.0;FPS=24
P=[(0,1,.6,1,.5,.5),(1.30,1,1.95,1.25,.35,.2),(2.69,2,.9,1,.5,.5),(3.62,2,2.3,1.22,.8,.2),(4.55,3,.3,1,.5,.5),
(6.41,'04',0,0,0,0),(8.05,5,.2,1,.5,.5),(9.97,6,.9,1,.5,.5),(11.21,7,.9,1,.5,.5),(12.41,'08',0,0,0,0),(14.17,9,.3,1,.5,.5),
(16.03,10,.2,1,.5,.5),(17.72,10,1.95,1,.5,.5),(18.75,10,2.98,1.2,.5,.15),(19.79,11,.05,1,.5,.5),(20.56,11,1.6,1,.5,.5),(21.85,11,2.9,1.2,.6,.15),
(22.89,12,.4,1,.5,.5),(24.20,13,.1,1,.5,.5),(25.90,13,1.85,1.2,.5,.8),(27.95,12,2.3,1.1,.5,.3),(28.97,14,0,1,.5,.5),(31.05,14,2.1,1.2,.5,.75),
(33.13,15,.6,1,.5,.5),(35.47,16,.2,1,.5,.5),(37.50,16,2.2,1.12,.5,0),(39.97,17,.5,1,.5,.5),(42.53,18,.1,1,.5,.5),(44.75,18,1.9,1.28,.5,.72),
(46.85,19,.3,1,.5,.5),(49.15,20,.6,1,.5,.5),(50.97,21,.5,1,.5,.5),(54.11,22,0,1,.5,.5),(55.42,22,2.25,1,.5,.5),
(56.55,21,2.95,1.25,.5,.7),(57.55,23,0,1,.5,.5),(59.75,24,1.1,1,.5,.5),(61.40,25,.3,1,.5,.5),(64.51,26,.05,1,.5,.5),(66.5,26,2.05,1.22,.4,.5),
(68.05,27,.1,1,.5,.5),(70.4,27,2.45,1.12,.35,.9),(72.83,28,.3,1,.5,.5),(74.0,28,1.65,1.1,.5,.4)]
F=[round(p[0]*FPS) for p in P]+[round(FIN*FPS)]
def plan(i):
    _,c,a,z,cx,cy=P[i];n=F[i+1]-F[i];o=f'{T}/p{i:02d}.mp4';cle=f'{P[i]} {n}';k=o+'.txt'
    if os.path.exists(k) and open(k).read()==cle:return   # plan inchange
    fait(i,c,a,z,cx,cy,n,o);open(k,'w').write(cle)
def fait(i,c,a,z,cx,cy,n,o):
    if isinstance(c,str): zoom(f'images_cles/scena_{c}.jpg',o,n/FPS,1.0,1.14,.5,.35,fps=FPS);return
    assert a+n/FPS<=(5 if c in(14,16,27) else 4)+.03,(i,c,a+n/FPS)
    w,h=int(720/z)//2*2,int(1280/z)//2*2
    sp.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-i',f'clips/C{c}.mp4','-vf',f'crop={w}:{h}:{int((720-w)*cx)}:{int((1280-h)*cy)},scale=720:1280:flags=lanczos,fps={FPS},setsar=1,tpad=stop_mode=clone:stop_duration=0.1','-frames:v',str(n),'-an','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',o],check=True)
with ThreadPoolExecutor(os.cpu_count()) as e:list(e.map(plan,range(len(P))))
# sous-titres : texte exact du script, temps pris sur la voix
S="""Ma che diavolo|stiamo facendo|ai nostri *capelli*?|La coda|sempre più *sottile*.|La riga|sempre più *larga*.|La spazzola|sempre *piena*.|E sempre|gli stessi *consigli*!|Mangia più *proteine*.|Prendi le *vitamine*.|Bevi il *collagene*|ogni mattina.|Compra un altro|integratore *costosissimo*.|E quando|non cambia *niente*,|ci dicono che non|ci *impegniamo* abbastanza.|*Basta!*|C'è una cosa|di cui non parla|quasi *nessuno*.|*La cute.*|Lì sopra,|giorno dopo giorno,|si accumulano *sebo*,|*lacca*,|*shampoo secco*.|E noi cosa facciamo?|Ci mettiamo *sopra*|un'altra cosa.|Un *siero*.|Un *olio*.|Un'altra *fiala*.|È come dare la cera|su un pavimento *sporco*!|Adesso|ascoltatemi bene.|Le *proteine*|vanno benissimo.|Ma *non lavano*|la cute.|Io sono partita da lì.|Con la barretta *Zalvyo*:|un *rituale* per la cute,|con *dodici erbe*,|ispirato alla|tradizione *coreana*.|Bagno i capelli.|La passo sulle *radici*.|Massaggio per|*sessanta secondi*.|*Risciacquo*.|Due o tre volte|a settimana, e basta.|Niente dieci *flaconi*.|Niente *miracoli*.|*Radici pulite.*|Capelli più *leggeri*.|E la coda?|Oggi la *sciolgo*.|Quindi sì, continuate|a mangiare|le vostre *proteine*.|Ma non dimenticate|*la cute*.|Adesso|ne comprate *due*|e ne ricevete *quattro*,|con *tre omaggi*.|Spedizione gratuita,|e trenta giorni|per provarla.|Se non vi convince,|vi rimborsiamo.|Toccate il *pulsante*|qui sotto.""".split('|')
L=lambda s:re.findall(r'[a-zà-ù]',s.lower().replace('12','dodici').replace('60','sessanta').replace('30','trenta'))
W=json.load(open('voix/mots_resserree.json'));H=[(c,a+(b-a)*k/len(L(w)),b) for w,a,b in W for k,c in enumerate(L(w))]
C=[(c,i) for i,s in enumerate(S) for c in L(s)]
assert ''.join(L(open('voix_texte.txt').read()))==''.join(c for c,_ in C),'sous-titres differents du script'
d={}
for a,b,l in difflib.SequenceMatcher(None,[c for c,_ in C],[h[0] for h in H],autojunk=False).get_matching_blocks():
    for k in range(l):d.setdefault(C[a+k][1],[H[b+k][1],0]);d[C[a+k][1]][1]=H[b+k][2]
assert len(d)==len(S)
ts=lambda t:f'0:{int(t//60):02d}:{t%60:05.2f}'
ass=open('maquette/test_scena1.ass').read().split('Dialogue')[0]
for i,s in enumerate(S):
    a=d[i][0];b=min(d[i+1][0] if i+1<len(S) else 75.2,d[i][1]+.45)
    if 68.0<=a<72.5:continue      # les etiquettes portent ce texte
    ass+=f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,"+re.sub(r'\*(.+?)\*',r'{\\c&H00E5FF&}\1{\\c&HFFFFFF&}',s)+'\n'
open('maquette/V28.ass','w').write(ass)
# etiquettes rondes jaunes : arrivee douce, puis immobiles
ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',54)
E=[(68.10,'Spedizione\ngratuita'),(69.28,'30 giorni\nper\nprovarla'),(71.06,'Non vi\nconvince?\nVi rimbor-\nsiamo')]
E[2]=(71.06,'Se non vi\nconvince,\nrimborso')
R=[]
for _,t in E:
    im=Image.new('RGBA',(444,444));D=ImageDraw.Draw(im);D.ellipse((4,4,440,440),fill='#FFD83D',outline='white',width=14)
    f=ft.font_variant(size=66 if t[0]=='S' and 'Sp' in t else 70)
    while max(D.textlength(x,font=f) for x in t.split('\n'))>350:f=f.font_variant(size=f.size-2)
    D.multiline_text((222,222),t,font=f,fill='#0E2347',anchor='mm',align='center',spacing=10);R.append(im)
a0,a1=F[[p[0] for p in P].index(68.05)],F[[p[0] for p in P].index(72.83)]
q=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','720x1280','-r',str(FPS),'-i','-','-c:v','qtrle',f'{T}/et.mov'],stdin=sp.PIPE)
for n in range(a0,a1):
    im=Image.new('RGBA',(720,1280))
    for k,(t,_) in enumerate(E):
        u=(n/FPS-t)/.25
        if u<=0:continue
        u=min(u,1);s=1+2.2*(u-1)**3+1.2*(u-1)**2;r=max(2,round(222*s));x=R[k].resize((r,r),Image.LANCZOS);im.alpha_composite(x,(round(126+234*k-r/2),round(370-r/2)))
    q.stdin.write(im.tobytes())
q.stdin.close();assert q.wait()==0
open(f'{T}/l.txt','w').write(''.join(f"file 'p{i:02d}.mp4'\n" for i in range(len(P))))
# son
def db(f,k):
    r=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr;return float(re.search(k+r'_volume: (\S+)',r)[1])
def lu(f):return float(re.findall(r'I:\s+(\S+) LUFS',sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
V='voix/V28_voix_resserree.wav';M='musique/V28_musique_complete.wav';assert float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',M],capture_output=True,text=True).stdout)>=FIN,'musique trop courte';gm=lu(V)-13-lu(M);print('musique dB',round(gm,1))
inp=['-i',V,'-i',M];fc=f'[0]aresample=48000,apad,atrim=0:{FIN},aformat=channel_layouts=stereo[v];[1]aresample=48000,volume={gm}dB,atrim=0:{FIN},afade=t=out:st={FIN-1.2}:d=1.2,aformat=channel_layouts=stereo[m];';lab='[v][m]';k=2
cl=[i for i,p in enumerate(P) if not isinstance(p[1],str)]
pk=dict(zip(cl,ThreadPoolExecutor(8).map(lambda i:db(f'clips/C{P[i][1]}.mp4','max'),cl)))
for i in cl:
    t,c,a=P[i][:3];l=(F[i+1]-F[i])/FPS;g=min(8,-21-pk[i])
    inp+=['-ss',f'{a:.3f}','-t',f'{l:.3f}','-i',f'clips/C{c}.mp4'];fc+=f'[{k}:a]aresample=48000,volume={g}dB,afade=t=in:d=0.04,afade=t=out:st={l-.06:.3f}:d=0.06,adelay={round(F[i]/FPS*1000)}:all=1,aformat=channel_layouts=stereo[s{k}];';lab+=f'[s{k}]';k+=1
sp.run(['ffmpeg','-v','error','-y',*inp[:4],'-filter_complex',fc.split('[2:a]')[0]+'[v]anullsink','-map','[m]',f'{T}/musique_seule.wav'],check=True)
sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+lab+f'amix=inputs={k}:normalize=0:duration=first[o]','-map','[o]','-ar','48000',f'{T}/mix.wav'],check=True)
g=-14.5-lu(f'{T}/mix.wav')
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{T}/l.txt','-itsoffset',f'{a0/FPS:.4f}','-i',f'{T}/et.mov','-i',f'{T}/mix.wav','-filter_complex',f'[0][1]overlay=eof_action=pass,ass=maquette/V28.ass[v];[2]volume={g}dB,aresample=192000,alimiter=limit=0.76:level=false,aresample=48000[a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(FIN),'-movflags','+faststart','final/V28_lo_scheletro_IT.mp4'],check=True)
print('plans',len(P),'moyenne',round(FIN/len(P),2),'LUFS',lu('final/V28_lo_scheletro_IT.mp4'),'pic',db('final/V28_lo_scheletro_IT.mp4','max'))
