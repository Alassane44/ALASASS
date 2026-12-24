import json,subprocess as sp,glob
from concurrent.futures import ThreadPoolExecutor
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'
seg={'54':('laura',8.50,9.38,.9),'55':('elisa',0,2.28,.5),'56':('marco',2.76,3.66,1.0),'57':('elisa',2.39,3.86,.9),'58':('marco',3.70,4.70,.9)}
C='silenceremove=stop_periods=-1:stop_duration=0.2:stop_threshold=-42dB'
for k,(v,a,z,at) in seg.items():
    sp.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(z-a),'-i',V+f'voix/voix_{v}_prise1.mp3','-af',f'{C},aresample=44100,aformat=channel_layouts=mono,afade=t=in:d=0.01,adelay={int(at*1000)}:all=1,apad','-t','4','-b:a','192k',f'up/a{k}.mp3'],check=True)
key='574c5190-af0e-4c31-afc6-5d32213c345d'; U=None
def dig(x):
    global U
    if isinstance(x,str):
        if '"uploads"' in x and key in x and 'X-Amz-Signature' in x:
            try: U=json.JSONDecoder().raw_decode(x[x.index('{"uploads"'):])[0]['uploads']
            except Exception: pass
    elif isinstance(x,dict): [dig(y) for y in x.values()]
    elif isinstance(x,list): [dig(y) for y in x]
for f in glob.glob('/root/.claude/projects/-home-user-ALASASS/*.jsonl'):
    for l in open(f,errors='ignore'):
        if key in l and not U: dig(json.loads(l))
if not U:
    for f in glob.glob('/root/.claude/projects/-home-user-ALASASS/*/tool-results/*'): dig(open(f,errors='ignore').read())
assert U and len(U)==9
F=[(f'up/a{k}.mp3','audio/mpeg') for k in seg]+[(V+f'images_cles/plan_{p}.jpg','image/jpeg') for p in(50,54,62,63)]
def put(p):
    (f,t),x=p; return f[-12:],x['media_id'],sp.run(['curl','-sS','-o','/dev/null','-w','%{http_code}','-X','PUT','-H','Content-Type: '+t,'-H','If-None-Match: *','--data-binary','@'+f,x['upload_url']],capture_output=True,text=True).stdout
with ThreadPoolExecutor(5) as e:
    for r in e.map(put,zip(F,U)): print(*r)
