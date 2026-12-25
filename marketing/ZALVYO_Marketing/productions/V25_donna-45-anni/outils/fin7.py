import subprocess
from lot7_video import *
for i in (40,41,42): sub(SB[i][0],f'g{i}.png',SB[i][2])
print([go(r) for r in R if r[0] in(0,)])
json.dump([(str(r[0]),r[8],r[7]) for r in R],open('m.json','w'))
open('m.txt','w').write(''.join(f'file m_{r[0]}.mp4\n' for r in R))
open('g.txt','w').write(''.join(f'file g{i}.png\nduration {((TT+[END])[i+1]-t)/30:.6f}\n' for i,t in enumerate(TT))+f'file g{len(TT)-1}.png\n')
s2=R[1][8]
fc=f"[0:v]setpts=N/30/TB[v];[v][1]overlay=enable='lt(n,42)'[a];[a][2]overlay=enable='between(n,{s2},{s2+16})'[b];[3:v]fps=30,format=rgba[s];[b][s]overlay=eof_action=repeat,trim=end_frame={END},format=yuv420p[o]"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','m.txt','-i','fl.png','-i','fl2.png','-f','concat','-i','g.txt','-filter_complex',fc,'-map','[o]','-r','30','-c:v','libx264','-crf','19','-preset','veryfast','muet7.mp4'],check=True)
