# Montage V37. usage : python3 montage.py sortie.mp4
# S : scene, depart dans le clip, duree, decalage de la voix (ou 'D' = dialogue du clip), sous-titres ("/" = etiquette suivante, "|" = a la ligne), cadre
import sys,os,json,hashlib,subprocess as sp,tempfile,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ici=os.path.dirname(os.path.abspath(__file__));os.chdir(ici)
FPS=24;SR=48000;FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
S=[(1,0,5.6,.1,'Dopo ventidue anni|di matrimonio,/mia moglie mi ha lasciato|per un uomo/che ha la metà|dei miei anni.'),
(2,.5,3.0,'D','È finita, Marco.'),
(3,0,3.6,.2,"Ventidue anni./E se n'è andata|con tre parole."),
(4,.4,3.5,.25,'Quella sera|non sono riuscito/a guardarmi|allo specchio.'),
(5,0,4.9,'D','Papà, è un maschio!/Il battesimo è|tra dodici settimane.'),
(6,0,3.7,'D','Viene anche mamma.|Ti va bene?'),
(7,.1,3.3,'D','Non me lo perderei|per niente al mondo.'),
(8,.2,4.6,.35,'Dodici settimane,/e mi sarei ritrovato/nello stesso giardino|con lei.'),
(9,0,4.5,.25,'Così ho fatto|quello che fanno tutti./Palestra, alle cinque|del mattino.'),
(10,.3,2.2,.4,'Basta alcol.'),
(11,0,4,.1,'Una camicia nuova./Ma sopra la testa,|non era cambiato niente.'),
(12,.2,2.9,.25,'Da anni non uscivo più|senza cappellino.'),
(13,0,5.9,.2,'Stesso bar, ogni mattina,|da otto anni./E nessuno mi aveva|mai guardato davvero.'),
(14,.1,3.1,'D','Il divorzio non ti ha|fatto regali, Marco.'),
(15,.4,2.9,'D','Ehi, ho perso tre chili!'),
(16,0,3.5,'D','Non parlo della pancia.|Parlo di lassù.'),
(17,.3,3.5,.35,"E lì l'ho visto./Quello che evitavo|di guardare da anni."),
(18,0,2.4,.35,'Quella sera mi sono messo|a cercare.'),
(19,0,3.9,.25,'Avevo già provato di tutto./E restava tutto|in superficie.'),
(20,0,7,.15,'Gel, sebo, calcare:/giorno dopo giorno|si depositano sulla cute./E i capelli diventano|piatti, pesanti.'),
(21,0,5.6,.2,'Poi ho letto di un rituale|ispirato alla Corea:/prima si pulisce la cute,|poi tutto il resto.'),
(22,.9,2.5,.25,"Mi sono detto:|cos'ho da perdere?"),
(23,0,3.8,.2,'Una barretta verde,|con dodici erbe./Zalvyo.'),
(24,.5,2.0,.4,'Bagno i capelli.'),
(25,0,3.9,.5,'La passo sulla cute.'),
(26,0,3.9,.5,'Massaggio con le dita,|sessanta secondi.'),
(27,.4,2.8,.4,'E risciacquo. Fine.'),
(28,0,3.2,.25,'Due o tre volte|a settimana./Senza saltarne una.'),
(29,.3,3.6,.25,'Già dalla prima volta,/la cute era fresca.|Leggera.'),
(30,0,4.3,.25,'Col tempo, i capelli|stavano su meglio./Sembravano più pieni.'),
(31,.4,3.2,'D','Oh! Adesso sì|che ci siamo.'),
(32,.3,3.4,.45,'Una mattina, il cappellino|è rimasto appeso.'),
(33,0,4,.2,'E al bar, per la prima volta|in otto anni,/lei si è girata.'),
(34,0,0,'D','Buongiorno! È la prima volta|che viene qui?'),
(35,.5,3.4,'D','Più o meno.'),
(36,0,5.6,'D','Papà, mamma viene con lui./Se è troppo, nessuno|ti dirà niente.'),
(37,.5,2.5,'D','Tienimi un posto.'),
(38,0,3.7,.5,'Sono entrato|in quel giardino/come se fosse casa mia.'),
(39,0,3.95,'D','Papà! Ma guardati!'),
(40,0,3.6,'D','Marco... quasi non|ti riconoscevo.'),
(41,.2,3.7,'D','Magari un giorno|ci prendiamo un caffè?'),
(42,0,3.4,'D','No, grazie, Laura.'),
(43,0,6,.35,'Aveva lasciato un uomo|che si nascondeva/sotto un cappellino./Quel giorno, mi sono ripreso|il mio posto.'),
(44,0,4.9,.3,'Si chiama Zalvyo./Ne prendi due,|te ne arrivano quattro,/e tre omaggi.'),
(45,0,4.95,.2,'Spedizione gratuita./E trenta giorni per provarla:/se non ti convince,|ti rimborsano.',(568,1010,16,150,235,165,2.0,3.6)),
(46,0,4,.1,'Il pacchetto è qui sotto./E il cappellino?/È ancora appeso lì.')]
VERT={22,23,25,27,28,44,45}
SC=json.load(open('voix/scenes.json'));M=[]
for w,a,b in json.load(open('voix/mots.json')):
    if w.startswith("'") and M: M[-1]=[M[-1][0]+w,M[-1][1],b]
    else: M.append([w,a,b])
def brut(f,af='anull'): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def dbr(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
def parole(x):  # debut, fin, niveau de la parole
    n=SR//50;r=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));k=np.where(r>r.max()*.14)[0];return k[0]/50,(k[-1]+1)/50,20*np.log10(np.sqrt((r[r>r.max()*.2]**2).mean()))
d=tempfile.mkdtemp();CACHE=tempfile.gettempdir()+'/v37_plans';os.makedirs(CACHE,exist_ok=True)
def dur(f): return float(sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
t=0;PL=[]
for s in S:
    n,a,D,*_=s;L=dur(f'clips/{n:02}.mp4');D=min(D or L,L-a);D=round(D*FPS)/FPS
    if a+D>L: D-=1/FPS
    PL.append((n,a,D,t));t+=D
FIN=round(t,3)
def chaines(n): # corrections d'image, gratuites
    if n in VERT: return 'vert'
    if n==18: return 'bleu'
    if n==44: return 'vert'
def ardoise(W=720,H=1280):
    k=3;im=Image.new('L',(300*k,262*k),0);dr=ImageDraw.Draw(im);R=[]
    for y,s,h in((52,'2 + 2 GRATIS',50),(112,'+ 3 OMAGGI',44),(165,'Spedizione gratuita',29),(207,'30 giorni per provarla',29)):
        q=Image.new('L',im.size,0);ImageDraw.Draw(q).text((150*k,y*k),s,font=ImageFont.truetype('PatrickHand.ttf',h*k),fill=255,anchor='mm')
        g=np.random.default_rng(y).normal(0,1,(im.size[1]//3,im.size[0]//3));g=Image.fromarray(((g*26+215).clip(110,255)).astype(np.uint8)).resize(im.size,Image.BILINEAR) # grain de craie
        q=Image.fromarray((np.asarray(q,float)*np.asarray(g,float)/255).astype(np.uint8))
        src=[(0,0),(300*k,0),(300*k,262*k),(0,262*k)];dst=[(210,203),(510,147),(510,404),(212,428)];A=[];B=[]
        for (x,y2),(u,v) in zip(dst,src): A+=[[x,y2,1,0,0,0,-u*x,-u*y2],[0,0,0,x,y2,1,-v*x,-v*y2]];B+=[u,v]
        R.append(np.asarray(q.filter(ImageFilter.GaussianBlur(1.2)).transform((W,H),Image.PERSPECTIVE,np.linalg.solve(A,B),Image.BICUBIC),np.float32)[...,None]/255*.9)
    return R
def plan(p): # v2
    (n,a,D,t0),s=p;c=s[5] if len(s)>5 else None;N=round(D*FPS);f=f'clips/{n:02}.mp4'
    o=f'{CACHE}/'+hashlib.md5(repr((n,a,N,c,os.path.getmtime(f),'v2' if n in(18,44,45) else 0)).encode()).hexdigest()+'.mp4'
    if os.path.exists(o): return o
    vf=''
    if c: w,h,x0,x1,y0,y1,ta,tb=c;e=f'(st(0,clip((t-{ta})/{tb-ta},0,1));ld(0)*ld(0)*(3-2*ld(0)))';vf=f"scale=2160:-1,crop={w*3}:{h*3}:'{x0*3}+{(x1-x0)*3}*{e}':'{y0*3}+{(y1-y0)*3}*{e}',scale=720:1280:flags=lanczos,unsharp=5:5:.4,"
    base=['ffmpeg','-v','error','-ss',str(a),'-i',f,'-an','-vf',vf+f'scale=720:1280,fps={FPS},setsar=1','-frames:v',str(N)]
    enc=['-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',o]
    if n not in VERT|{18}: sp.run(base[:1]+['-y']+base[1:]+enc,check=True);return o
    r=np.frombuffer(sp.run(base+['-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,1280,720,3)
    q=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-']+enc,stdin=sp.PIPE);g=None;cible=np.array([30,62,39.]);AR=ardoise() if n==44 else 0
    dou=lambda m,e,b:np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(e)).filter(ImageFilter.GaussianBlur(b)),np.float32)[...,None]/255
    for i,im in enumerate(r):
        x=im.astype(np.float32)
        if n==18:
            m=(x[...,2]>x[...,0]*1.08)&(x.sum(2)>200);m[700:]=0;s2=dou(m,9,9);l=x@np.array([.3,.59,.11],np.float32);l=np.minimum(l,150+.25*np.maximum(l-150,0))
            x=x*(1-.85*s2)+.85*s2*l[...,None]*np.array([1.1,.97,.9],np.float32)
        else:
            m=(x[...,1]>x[...,0]*1.18)&(x[...,1]>x[...,2]*1.1)&(x[...,1]>15)
            if m.sum()>300: k=np.minimum(1,cible/np.maximum(x[m].mean(0),1));g=k if g is None else .85*g+.15*k;s2=dou(m,3,1.5);x=x*(1-s2+s2*g)
        if n==44:
            for j,A in enumerate(AR): op=min(1,max(0,(i/FPS-(1.55,3.0,3.5,3.75)[j])/.3));x=x*(1-A*op)+A*op*np.array([238,236,226.])
        q.stdin.write(x.clip(0,255).astype(np.uint8).tobytes())
    q.stdin.close();q.wait();return o
with T(4) as x: fs=list(x.map(plan,zip(PL,S)))
open(f'{d}/l','w').write(''.join(f"file '{f}'\n" for f in fs))
# son : voix du recit + dialogues au meme niveau + ambiance discrete + piano
V=brut('voix/V37_voix_gianluigi_prise1.mp3');VOIX=-19.;nv=parole(V)[2];V*=10**((VOIX-nv)/20)
NT=int((FIN+.01)*SR);voi=np.zeros(NT,np.float32);amb=np.zeros(NT,np.float32);SUB=[];im=0
ordre=sorted(SC.items(),key=lambda q:q[1][0]);_h=int(.01*SR);_r=np.sqrt(np.convolve(V**2,np.ones(_h)/_h,'same'))
def creux(a,b): # instant le plus silencieux entre a et b (milieu du plus long silence)
    i,j=max(0,int(a*SR)),min(len(V),int(b*SR));z=_r[i:j:_h];s=z<max(z.min()*1.6,10**(-52/20));best=(0,0);k=0
    while k<len(s):
        if s[k]:
            e=k
            while e<len(s) and s[e]: e+=1
            best=max(best,(e-k,(k+e)//2));k=e
        else: k+=1
    return (i+best[1]*_h)/SR
CO=[0]+[creux(ordre[i][1][1]-.12,ordre[i+1][1][0]+.22) for i in range(len(ordre)-1)]+[len(V)/SR]
CO={int(ordre[i][0]):(CO[i],CO[i+1]) for i in range(len(ordre))}
def pose(b,x,t,f=.03):
    x=x.copy();k=min(int(f*SR),len(x)//2);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);i=int(t*SR);x=x[:len(b)-i];b[i:i+len(x)]+=x
for (n,a,D,t0),s in zip(PL,S):
    son=brut(f'clips/{n:02}.mp4','highpass=f=70');e=s[4].split('/')
    if s[3]=='D':
        b,f,l=parole(son);assert b>=a-.02 and f<=a+D+.05,(n,b,f,a,D);x=son[int(a*SR):int((a+D)*SR)]
        pose(voi,x*10**((VOIX-l)/20),t0);nm=[len(q) for q in e];c=b-a
        for q,k in zip(e,nm): SUB.append((t0+max(0,c-.1),q,t0+c+(f-b)*k/sum(nm)+.35));c+=(f-b)*k/sum(nm)
        SUB[-1]=(*SUB[-1][:2],t0+min(D,f-a+.5))
    else:
        v0,v1=SC[str(n)];c0,c1=CO[n];c0=max(c0,v0-.45);c1=min(c1,v1+.45);pose(voi,V[int(c0*SR):int(c1*SR)],max(0,t0+s[3]-(v0-c0)),.008);assert s[3]+v1-v0<=D+.02,(n,D,s[3]+v1-v0)
        y=son[int(a*SR):int((a+D)*SR)];pose(amb,y*10**(min(0,-41-dbr(y))/20),t0,.08)
        for q in e:
            k=len(q.replace('|',' ').split());SUB.append((t0+s[3]+M[im][1]-v0-.05,q,t0+s[3]+M[im+k-1][2]-v0+.3));im+=k
        SUB[-1]=(*SUB[-1][:2],min(SUB[-1][2],t0+D))
assert im==len(M),(im,len(M))
SUB=[(a,q,min(b,SUB[i+1][0]) if i+1<len(SUB) else FIN) for i,(a,q,b) in enumerate(SUB)]
json.dump([PL,SUB,FIN],open('final/plan_montage.json','w'),ensure_ascii=False)
import musique_longue;mu=musique_longue.faire(FIN,SR);mu=mu[:NT]
mu*=10**((VOIX-17-dbr(mu))/20)
mix=voi+amb+mu;print('musique sous la voix : 17 dB ; FIN',FIN,'plans',len(PL))
GA=-14.7-dbr(mix);mix.astype(np.float32).tofile(f'{d}/m.f32')
TA,RA,K=30,20,4;ft=ImageFont.truetype(FONT,TA*K);inp=[];g='[0:v]null[v0]';n=0
for a,s,b in SUB:
    ls=s.split('|');li=40;w=int(max(ft.getlength(q) for q in ls)/K)+44;h=li*len(ls)+20;w+=w%2
    im_=Image.new('RGBA',(w*K,h*K),(0,0,0,0));dr=ImageDraw.Draw(im_);dr.rounded_rectangle((0,0,w*K-1,h*K-1),RA*K,fill='white')
    for j,q in enumerate(ls): dr.text((w*K/2,(10+li*(j+.5))*K),q,font=ft,fill='black',anchor='mm')
    f=f'{d}/e{n}.png';im_.resize((w,h),Image.LANCZOS).save(f);inp+=['-i',f];n+=1
    g+=f";[v{n-1}][{n+1}:v]overlay=(W-w)/2:1090-h/2:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[v{n}]"
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/l','-f','f32le','-ar',str(SR),'-ac','1','-i',f'{d}/m.f32',*inp,'-filter_complex',g,'-map',f'[v{n}]','-map','1:a','-af',f'volume={GA:.2f}dB,alimiter=limit=0.84:level=false','-ac','2','-t',str(FIN),'-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[1]],check=True)
