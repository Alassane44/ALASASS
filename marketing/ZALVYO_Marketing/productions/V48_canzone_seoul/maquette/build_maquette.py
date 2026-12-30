import subprocess, textwrap, os
from PIL import Image, ImageDraw, ImageFont
exec(open('shots48.py').read())
W,H=1080,1920; S='/tmp/claude-0/s/557009747189/scratchpad/m48'; os.makedirs(S,exist_ok=True)
fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',52); fr=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',40)
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ev=[]; files=[]
for i,(n,s,lyr,fr_,refs,p) in enumerate(SH):
    e=SH[i+1][1] if i+1<len(SH) else END; d=e-s; a=s-O; b=e-O
    prod='PRODUIT' in fr_ or n in(62,63)
    bg=(41,72,105) if not prod else (60,110,60)
    im=Image.new('RGB',(W,H),bg); dr=ImageDraw.Draw(im)
    dr.text((80,330),f"PLAN {n}  ·  {d:.1f} s",font=fb,fill='white')
    y=430
    for l in textwrap.wrap(fr_,34): dr.text((80,y),l,font=fr,fill=(230,236,245)); y+=54
    who={C:'Chiara',J:'Jin',MM:'Mamma',B:'Barre ZALVYO'}
    dr.text((80,y+30),'Fiches : '+(', '.join(who[r] for r in refs) or 'photo réelle'),font=fr,fill=(143,193,255))
    f=f'{S}/c{n:02d}.png'; im.save(f)
    v=f'{S}/s{n:02d}.mp4'
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-i',f,'-t',f'{d:.3f}','-r','30','-c:v','libx264','-pix_fmt','yuv420p',v],check=True)
    files.append(v)
    # sous-titres : morceaux de 2 à 5 mots, répartis selon le nombre de lettres
    words=lyr.split(); chunks=[]; cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=4 or len(' '.join(cur))>=18: chunks.append(' '.join(cur)); cur=[]
    if cur: chunks.append(' '.join(cur))
    tot=sum(len(c) for c in chunks) or 1; t=a; span=min(d,4.5) if n in(62,63) else d-0.05
    for c in chunks:
        dt=span*len(c)/tot; ev.append(f"Dialogue: 0,{ts(t)},{ts(t+dt)},L,,0,0,0,,{c}"); t+=dt
open(f'{S}/list.txt','w').write(''.join(f"file '{x}'\n" for x in files))
hdr=open('/tmp/claude-0/s/557009747189/scratchpad/maq2/fin/final.ass').read().split('[Events]')[0]
hdr+="[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
hdr+=f"Dialogue: 1,{ts(0)},{ts(186.0-O)},F,,0,0,0,,Storia di finzione\n"
open('V48_maquette.ass','w').write(hdr+'\n'.join(ev)+'\n')
