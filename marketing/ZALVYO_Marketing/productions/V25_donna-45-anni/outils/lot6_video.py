import subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
exec(open('lot3_video.py').read().split('S=[(')[0])
I='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V25_donna-45-anni/images_cles/'
# texte, image de debut, image de fin, hauteur (provisoire : a recaler sur la voix)
S=[("Questo è il rituale\ncoreano Zalvyo.",0,117,1290),("Barretta sulle radici,",117,197,1560),("sessanta secondi\ndi massaggio, risciacquo.",197,240,1290),("Due o tre volte\na settimana.",240,274,1290),
("Provala per trenta giorni.",274,339,1500),("Se non ti convince,\nti rimborsiamo.",339,394,1740),("Con il pack due più due,",394,437,1530),("paghi due barrette\ne ne ricevi quattro.",437,512,1530),
("Più tre regali: il balsamo,",512,560,1680),("la guida e la\nspedizione gratuita.",560,615,1290),("I tuoi capelli possono",615,680,1290),("tornare dalla tua parte.",680,750,1690),("Clicca qui sotto\ne scopri l'offerta.",750,869,630)]
# plan, source, debut ou zoom0, fin ou zoom1, images
P=[(48,I+'plan_19.jpg',1.0,1.07,41),(49,I+'plan_05.jpg',1.09,1.0,76),(50,'plan_50.jpg',1.0,1.09,80),(51,51,1.2,1.75,15),(52,52,.3,1.05,20),(53,53,.5,1.25,20),(54,54,.2,1.0,22),
(55,55,.4,1.9,42),(56,56,1.5,2.4,23),(57,57,.2,2.2,55),(58,'pack1.png',1.0,1.02,15),(59,'pack2.png',1.02,1.04,28),(60,'pack3.png',1.04,1.06,21),(61,26,2.3,4.0,54),(62,62,.3,2.1,48),
(63,63,1.4,3.3,55),(64,64,1.4,2.7,37),(65,65,.75,1.68,28),(66,'plan_66.jpg',1.0,1.08,70),(67,'carte67.jpg',1.0,1.035,119)]
G=',colorbalance=rm=.05:bm=-.06:rh=.03:bh=-.04,format=yuv420p'
def go(q):
    n,c,a,b,k=q; o=f'w_{n}.mp4'; X=['-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o]
    if isinstance(c,int):
        f=f'd_{c}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f"trim={a}:{b},setpts=(PTS-STARTPTS)*{k/30/(b-a):.5f},scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p{G if c in (64,65) else ''},tpad=stop_mode=clone:stop=6,trim=end_frame={k}",'-an']+X,check=True); return
    m=cv2.resize(cv2.imread(c),(1080,1920),interpolation=cv2.INTER_AREA)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-']+X,stdin=subprocess.PIPE)
    for i in range(k):
        z=a+(b-a)*i/(k-1); M=np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]])
        p.stdin.write(cv2.warpAffine(m,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    for i,s in enumerate(S): sub(s[0],f'v{i}.png',s[3])
    with T(3) as e: list(e.map(go,P))
    open('w.txt','w').write(''.join(f'file w_{q[0]}.mp4\n' for q in P))
    c=['ffmpeg','-v','error','-y','-f','concat','-i','w.txt']; fc='[0:v]null[x0];'
    for i,(t,a,b,y) in enumerate(S): c+=['-i',f'v{i}.png']; fc+=f"[x{i}][{i+1}]overlay=enable='gte(t,{a/30-.01:.3f})*lt(t,{b/30-.01:.3f})'[x{i+1}];"
    subprocess.run(c+['-filter_complex',fc.rstrip(';'),'-map',f'[x{len(S)}]','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','suite5.mp4'],check=True)
    open('l5.txt','w').write("file debut82_src.mp4\nfile suite5.mp4\n")
