import json,subprocess as sp,glob
from concurrent.futures import ThreadPoolExecutor
B='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/voix/voix_%s_prise1.mp3'
# clip: durée, [(voix, a, z, départ dans le clip)]
seg={'39':(7,[('signora-han',6.5,10.72,.4)]),'41':(7,[('signora-han',12.86,18.7,.5)]),'42':(4,[('signora-han',18.88,21.2,.6)]),
'44':(6,[('signora-han',22.96,24.75,.5),('signora-han',27.0,29.1,3.4)]),'47':(4,[('sofia',28.2,29.75,.8)])}
C='silenceremove=stop_periods=-1:stop_duration=0.18:stop_threshold=-42dB'
for k,(d,P) in seg.items():
    I=[];g=''
    for i,(v,a,z,at) in enumerate(P):
        I+=['-ss',str(a),'-t',str(z-a),'-i',B%v]; g+=f'[{i}:a]{C},aresample=44100,aformat=channel_layouts=mono,afade=t=in:d=0.01,adelay={int(at*1000)}:all=1[x{i}];'
    g+=''.join(f'[x{i}]' for i in range(len(P)))+f'amix=inputs={len(P)}:normalize=0:duration=longest,apad[o]'
    sp.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',g,'-map','[o]','-t',str(d),'-ar','44100','-b:a','192k',f'up/a{k}.mp3'],check=True)
key='d06b7650-f87e-44ab-baad-9bd83cc9fa55'; U=None
for f in glob.glob('/root/.claude/projects/-home-user-ALASASS/*.jsonl')+glob.glob('/root/.claude/projects/-home-user-ALASASS/*/tool-results/*'):
    t=open(f,errors='ignore').read()
    if key not in t: continue
    for l in t.split('\n'):
        if key in l and 'X-Amz-Signature' in l:
            try: d=json.loads(l)
            except: continue
            for c in ((d.get('message') or {}).get('content') or []):
                x=c.get('content') if isinstance(c,dict) else None
                if isinstance(x,list): x=''.join(y.get('text','') for y in x)
                if isinstance(x,str) and '"uploads"' in x and key in x: U=json.JSONDecoder().raw_decode(x[x.index('{'):])[0]['uploads']
    if not U and '"uploads"' in t[:300]: U=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]['uploads']
    if U: break
assert U and len(U)==7
def put(p):
    k,x=p; return 'a'+k,x['media_id'],sp.run(['curl','-sS','-o','/dev/null','-w','%{http_code}','-X','PUT','-H','Content-Type: audio/mpeg','-H','If-None-Match: *','--data-binary',f'@up/a{k}.mp3',x['upload_url']],capture_output=True,text=True).stdout
ids=json.load(open('ids.json'))
with ThreadPoolExecutor(4) as e:
    for r in e.map(put,zip(seg,U)): print(*r); ids[r[0]]=r[1]
for n,x in zip(('i37.png','i43.png'),U[5:]):
    print(n,x['media_id'],sp.run(['curl','-sS','-o','/dev/null','-w','%{http_code}','-X','PUT','-H','Content-Type: image/png','-H','If-None-Match: *','--data-binary','@up/'+n,x['upload_url']],capture_output=True,text=True).stdout)
json.dump(ids,open('ids.json','w'))
