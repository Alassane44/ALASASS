# export 4:5 (1080x1350) : cadrage choisi plan par plan, sous-titres places en bas
from lot7_video import *
OFF={'1':150,'2a':110,'2b':110,'4':200,'25':150,'26':150,'27':60,'28':110,'30':200,'34':110,'35':90,'37':110,'38':130,'39':50,'40':150,'41':150,'42':150,'43':20,'44':10,'46':200,'47':90,'50':200,'51':110,'52':250,'53':330,'54':250,'55':20,'56':250,'57':200,'62':90,'63':90,'64':50,'65':50,'66':400}
def g45(q):
    n=str(q[0]); kk=q[7]; o=f'c_{n}.mp4'; X=['-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',o]; ff=['ffmpeg','-v','error','-y','-threads','2']
    if n=='site': return
    if q[1] in('carte','photo'):
        s,a,b,o_=q[2],q[3],q[4],q[5]; b=min(dur(s)-.04,a+(b-a)*kk/o_) if q[1]=='carte' else 0
        t=f"trim={a}:{b:.3f},setpts=(PTS-STARTPTS)*{kk/30/(b-a):.5f}," if q[1]=='carte' else ''
        rot="format=rgba,pad=636:1100:15:15:0x0E2347,pad=644:1108:4:4:black@0,rotate=(4-5*exp(-5*t))*PI/180:ow=rotw(4*PI/180):oh=roth(4*PI/180):c=black@0"
        subprocess.run(ff+(['-i',s] if t else ['-loop','1','-framerate','30','-t','6','-i',s])+['-loop','1','-framerate','30','-t','8','-i','fond.png','-filter_complex',f"[0:v]{t}scale=606:1070:flags=lanczos,fps=30,{rot}[c];[1:v]crop=1080:1350:0:285[f];[f][c]overlay=(W-w)/2:(H-h)/2-40,setsar=1,format=yuv420p,trim=end_frame={kk}"]+X,check=True); return
    if n=='67':
        m=Image.open('plan_67.jpg').convert('RGB').crop((0,400,1080,1750)); d=ImageDraw.Draw(m); N='#0E2347'; B='#294869'; f=lambda z:ImageFont.truetype(F,z)
        for y,t,z,c in((80,'ZALVYO',48,N),(190,'Pack 2+2 gratis',100,N),(305,'+ 3 regali',80,B)): d.text((540,y),t,font=f(z),fill=c,anchor='mm')
        d.rounded_rectangle((210,1010,870,1145),67,fill=B); d.text((540,1077),'Scopri l’offerta',font=f(58),fill='white',anchor='mm')
        d.rounded_rectangle((280,1195,800,1280),22,fill='white'); d.text((540,1237),'Garanzia 30 giorni',font=f(44),fill=N,anchor='mm'); m.save('carte45.png')
        subprocess.run(ff+['-loop','1','-framerate','30','-i','carte45.png','-vf',f"scale=2160:2700,zoompan=z='1+0.03*on/{kk}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1080x1350:fps=30,setsar=1",'-frames:v',str(kk)]+X,check=True); return
    subprocess.run(ff+['-i',f'm_{n}.mp4','-vf',f"crop=1080:1350:0:{OFF.get(n,285)}"]+X,check=True)
def s45(t,n,Y):
    im=Image.new('RGBA',(1080,1350)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,44); q=dict(font=f,anchor='mm',align='center',spacing=8)
    b=d.multiline_textbbox((540,Y),t,**q); d.rounded_rectangle((b[0]-26,b[1]-18,b[2]+26,b[3]+18),20,fill='white'); d.multiline_text((540,Y),t,fill='#0E2347',**q); im.save(n)
if __name__=='__main__':
    for i,s in enumerate(SB): s45(s[0],f'h{i}.png',{40:1060,41:1060,42:1275,46:890}.get(i,1262))
    if len(sys.argv)<2:
        with T(3) as e: list(e.map(g45,R))
    open('c.txt','w').write(''.join(f'file c_{r[0]}.mp4\n' for r in R))
    open('h.txt','w').write(''.join(f'file h{i}.png\nduration {((TT+[END])[i+1]-t)/30:.6f}\n' for i,t in enumerate(TT))+f'file h{len(TT)-1}.png\n')
    s2=R[1][8]; fc=f"[1]crop=1080:1350:0:150[a1];[2]crop=1080:1350:0:110[a2];[0:v]setpts=N/30/TB[v];[v][a1]overlay=enable='lt(n,42)'[a];[a][a2]overlay=enable='between(n,{s2},{s2+16})'[b];[3:v]fps=30,format=rgba[s];[b][s]overlay=eof_action=repeat,trim=end_frame={END},format=yuv420p[o]"
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','c.txt','-i','fl.png','-i','fl2.png','-f','concat','-i','h.txt','-i','mix8.wav','-filter_complex',fc,'-map','[o]','-map','4:a','-r','30','-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart','f45.mp4'],check=True)
