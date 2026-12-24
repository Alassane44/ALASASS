import re
s=open('montage4.py').read(); i=s.index('io=voix('); exec(s[:i])
nar='sofia-narration'
def piece(o,a,z,c=True):
    ff('-ss',a,'-t',z-a,'-i',V+f'voix/voix_{nar}_prise1.mp3','-af',(cut if c else 'anull'),'-ac',1,'-ar',44100,o); return pr(o)
N={}
for k,a,z,c in [('49a',27.62,29.68,1),('49b',29.80,30.52,1),('51',30.60,33.46,1),('52a',33.90,35.13,1),('52b',35.27,36.12,1),('53',36.21,38.58,1),('60a',39.28,40.02,1),('60b',40.02,43.22,1),('61',43.82,45.46,1),('62',45.92,47.27,1),('63',47.64,51.64,0),('65a',52.19,53.27,1),('65b',53.44,55.36,1),('66',55.54,57.46,1)]:
    N[k]=(f'm/n{k}.wav',piece(f'm/n{k}.wav',a,z,c))
print({k:round(v[1],2) for k,v in N.items()})
q=lambda x:round(x*24)/24; n=lambda k:N[k][1]
d49=n('49a')+n('49b')+.12+.35
P=[('49','49',.1,q(1.3)),('50','50',.2,q(d49-1.3)),('51','51',.25,q(n('51')+.28)),('52','52',.3,q(n('52a')+n('52b')+.12+.3)),('53','53',.3,q(n('53')+.45)),
('54','X',.55,q(2.3)),('55','55',.28,q(2.75)),('56','56',1.0,q(1.85)),('57','57',.55,q(2.0)),('58','58',.55,q(2.35)),('59','59',1.2,q(2.0)),
('60','60',.04,q(3.94)),('61','61',.6,q(1.0)),('62','62a_uso',1.1,q(1.6)),('62b','62b_uso',.1,q(1.5)),('63','63_uso',.3,q(1.9)),('64','64',.25,q(n('63')-1.9+.2)),('65','65_uso',.3,q(n('65a')+n('65b')+.12+.25)),('66','K',0,q(n('66')+1.1))]
def vid(p):
    k,c,a,d=p; o=f'm/y{k}.mp4'; fr=round(d*24); e=['-frames:v',fr,'-c:v','libx264','-preset','veryfast','-crf','17','-an',o]
    if c=='K': ff('-loop',1,'-framerate',24,'-i','m/carton_fond.png','-loop',1,'-framerate',24,'-i','m/carton_txt.png','-filter_complex',f"[0:v]scale=2160:3840,zoompan=z='1+0.0007*on':x='iw/2-iw/zoom/2':y='ih*.5-ih/zoom/2':d=1:s=1080x1920:fps=24[b];[b][1:v]overlay=0:0,setsar=1,format=yuv420p",*e); return
    ff('-ss',a,'-i','plan54b.mp4' if c=='X' else C+c+'.mp4','-vf',F,*e)
with ThreadPoolExecutor(3) as ex: list(ex.map(vid,P))
T={};E={};t=0
for k,c,a,d in P: T[k]=t;E[k]=a;t+=d; assert c=='K' or a+d<=4.01,(k,a+d)
at=lambda k,x:T[k]+x-E[k]
def nn(k,s): return (N[k][0],0,n(k),s,1)
A=[nn('49a',.08),nn('49b',.08+n('49a')+.12),nn('51',T['51']+.06),nn('52a',T['52']+.06),nn('52b',T['52']+.06+n('52a')+.12),nn('53',T['53']+.1),
(C+'54.mp4',.80,2.56,at('54',.80),1),
('up/a55.mp3',.48,1.24,at('55',.42),1),('up/a55.mp3',1.32,2.52,at('55',1.61),.95),('up/a56.mp3',1.02,1.29,at('56',1.21),.86),('up/a56.mp3',1.30,1.90,at('56',1.95),.92),
('up/a57.mp3',.90,2.42,at('57',.78),.94),('up/a58.mp3',.90,1.90,at('58',.78),.94),
nn('60a',T['60']+.06),nn('60b',T['60']+.06+n('60a')+.02),nn('61',T['61']+.05),nn('62',T['61']+2.15),nn('63',T['63']+.04),nn('65a',T['65']+.05),nn('65b',T['65']+.05+n('65a')+.12),nn('66',T['66']+.08)]
exec(s[s.index('def rms('):s.index("b=len(A)")])
b=len(A); D={p[0]:p for p in P}
amb=[(k,-g0-rms(C+D[k][1]+'.mp4',D[k][2],D[k][2]+D[k][3])) for k,g0 in(('49',37),('50',35),('59',37),('61',35),('62',33),('62b',33),('63',35),('65',37))]; print('amb',[(k,round(float(v),1)) for k,v in amb]); 
for j,(k,G) in enumerate(amb):
    _,c,a,d=D[k]; I+=['-ss',a,'-t',d,'-i',C+c+'.mp4']; g+=f'[{b+j}:a]aresample=44100,aformat=channel_layouts=mono,volume={G:.1f}dB,afade=t=in:d=0.08,afade=t=out:st={d-.1:.3f}:d=0.1,adelay={round(T[k]*1000)}:all=1[e{j}];'
g+=''.join(f'[a{i}]' for i in range(b))+f'amix=inputs={b}:normalize=0:duration=longest,loudnorm=I=-15.5:TP=-1.5:LRA=9,aresample=44100[vo];[vo]'+''.join(f'[e{j}]' for j in range(len(amb)))+f'amix=inputs={1+len(amb)}:normalize=0:duration=longest,alimiter=limit=0.85:level=disabled,apad[out]'
ff(*I,'-filter_complex',g,'-map','[out]','-t',t,'-ac',2,'-ar',44100,'m/son6.wav')
o=json.load(open('m/t4.json')); D0=o['D0']+o['t']
ff('-i','m/sonT4.wav','-i','m/son6.wav','-filter_complex',f'[0:a]atrim=0:{D0},apad=whole_dur={D0}[x];[1:a]apad=whole_dur={t}[y];[x][y]concat=n=2:v=0:a=1','m/sonT6.wav')
open('m/l6.txt','w').write(open('m/l4.txt').read()+''.join(f"file 'y{p[0]}.mp4'\n" for p in P))
ff('-f','concat','-i','m/l6.txt','-i','m/sonT6.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','m/v2_1-66.mp4')
json.dump({'T':T,'W':W,'t':t,'D0':D0},open('m/t6.json','w'))
print('bloc',round(t,2),'D0',D0,'total',pr('m/v2_1-66.mp4')); print([(k,round(D0+v,2)) for k,v in T.items()]); print('silences',[round(b[0]-a[1],2) for a,b in zip(W,W[1:])])
