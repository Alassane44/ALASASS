# Aperçu scène 1 v2 : voix ElevenLabs d'origine calée sur les lèvres (Muse coupé), coupes serrées, réverbe légère.
import subprocess, numpy as np, json
def load(f):
    r=subprocess.run(['ffmpeg','-v','0','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32)
def env(x,h=160):
    n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))
def lag(clip,voice):
    a=env(load(clip)); b=env(load(voice)); best=(-1,0)
    for s in range(0,len(a)-len(b)+1):
        c=np.corrcoef(a[s:s+len(b)],b)[0,1]
        if c>best[0]: best=(c,s)
    return best[1]*160/16000, best[0]
LG={l['id']:l for l in json.load(open('voix/lignes.json'))}
# (clip, réplique ou None, début, fin) ; plans muets : on garde le meilleur passage
P=[('S01',None,1.0,4.6),('S02',None,0.3,3.0),('S03','R1',None,None),('S04','C1',None,None),('S05',None,0.4,3.6),
   ('S06',None,0.8,4.6),('S07','C2',None,None),('S08','G1',None,None),('S09',None,0.6,4.4)]
parts=[]
for i,(c,l,a,b) in enumerate(P):
    v=f'clips/{c}.mp4'; out=f'/tmp/claude-0/s/557009747189/scratchpad/p{i}.mp4'
    if l:
        t,cc=lag(v,f'voix/{l}.mp3'); d=LG[l]['dur']; a=max(0,t-0.35); b=min(5.0,t+d+0.45)
        print(c,l,'calage %.2fs corr %.2f'%(t,cc),'garde %.2f-%.2f'%(a,b))
        flt=f"[1:a]adelay={int((t-a)*1000)}|{int((t-a)*1000)},aecho=0.85:0.8:28|47:0.12|0.07,highpass=f=90,volume=1.0[vo];[0:a]volume=0.0[bg];[bg][vo]amix=2:duration=first:normalize=0[a]"
        cmd=['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',v,'-i',f'voix/{l}.mp3','-filter_complex',flt,'-map','0:v','-map','[a]']
    else:
        cmd=['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',v,'-af','volume=1.0','-map','0:v','-map','0:a']
    cmd+=['-vf','scale=720:1280,setsar=1,fps=24','-c:v','libx264','-crf','20','-preset','fast','-c:a','aac','-ar','44100','-ac','2',out]
    subprocess.run(cmd,check=True); parts.append(out)
open('/tmp/claude-0/s/557009747189/scratchpad/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/claude-0/s/557009747189/scratchpad/list.txt','-af','loudnorm=I=-16:TP=-1.5','-c:v','copy','-c:a','aac','-b:a','160k','apercu/V35_apercu_scene1_v2_voix_origine.mp4'],check=True)
