import subprocess
from concurrent.futures import ThreadPoolExecutor as T
exec(open('lot3_video.py').read().split('S=[(')[0])
S=[("La parrucchiera le chiede\ncosa sta usando.",0,3.2),("E suo marito le chiede\nse ha cambiato qualcosa.",3.2,6.4),("Dopo sei mesi si vede.",6.4,9.8),
("Da come si guarda\nallo specchio.",9.8,11.1),("Da come si tocca\ni capelli.",11.1,12.3),("E tra loro qualcosa\nsi è riacceso.",12.3,14.233),("Ridono di più,",14.233,16.367),
("restano svegli a parlare,",16.367,18.833),("vicini come non lo erano\nda tanto.",18.833,21.3),("Lei si sente di nuovo\nse stessa.",21.3,23.267),("E i suoi capelli, finalmente,\nsono dalla sua parte.",23.267,25.9)]
# plan, clip, debut, fin, images a l'ecran
P=[(35,35,.1,3.0,76),(36,36,.1,2.3,57),(37,37,.3,2.6,59),(38,38,.3,1.8,38),(39,39,1.0,2.1,27),(40,40,.5,2.0,37),(41,41,0,2.3,75),(42,41,3.1,4.95,58),
(43,43,0,2.0,64),(44,43,2.1,4.7,74),(45,45,.3,3.0,74),(46,46,.6,2.8,59),(47,47,.4,3.4,76)]
G=',colorbalance=rm=.05:bm=-.06:rh=.03:bh=-.04,format=yuv420p'
if __name__=='__main__':
    for i,s in enumerate(S): sub(s[0],f'y{i}.png',1590 if i==10 else 1290)
    def go(q):
        n,c,a,b,k=q
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'd_{c}.mp4','-vf',f"trim={a}:{b},setpts=(PTS-STARTPTS)*{k/30/(b-a):.5f},scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p{G if c in (41,43,45,46) else ""},tpad=stop_mode=clone:stop=6,trim=end_frame={k}",'-an','-c:v','libx264','-crf','16','-preset','veryfast',f'z_{n}.mp4'],check=True)
    if not all(__import__("os").path.exists(f"z_{q[0]}.mp4") for q in P):
        with T(3) as e: list(e.map(go,P))
    open('z.txt','w').write(''.join(f'file z_{q[0]}.mp4\n' for q in P))
    c=['ffmpeg','-v','error','-y','-f','concat','-i','z.txt']; fc='[0:v]null[x0];'
    for i,(t,a,b) in enumerate(S): c+=['-i',f'y{i}.png']; fc+=f"[x{i}][{i+1}]overlay=enable='gte(t,{a})*lt(t,{b})'[x{i+1}];"
    subprocess.run(c+['-filter_complex',fc.rstrip(';'),'-map',f'[x{len(S)}]','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','suite4.mp4'],check=True)
    open('l4.txt','w').write("file hook_v1.mp4\nfile suite.mp4\nfile suite2.mp4\nfile suite3.mp4\nfile suite4.mp4\n")
