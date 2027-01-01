import json,re,difflib
t=open('02_storyboard.md').read().split('## Storyboard')[1].split('## 3 hooks')[0]
R=[(int(l.split('|')[1].split()[0]),l.split('|')[3].strip()) for l in t.splitlines() if re.match(r'\| \d+ ',l)]
n=lambda s:re.findall(r'[a-zà-ù]+|\d+',s.lower())
W=json.load(open('voix/mots_resserree.json'));H=[(z,a,b) for w,a,b in W for z in n(w)]
T=[(z,i) for i,v in R if 'musique' not in v for z in n(v)]
sm=difflib.SequenceMatcher(None,[x[0] for x in T],[h[0] for h in H],autojunk=False);S={};E={}
for a,b,l in sm.get_matching_blocks():
    for k in range(l):
        i=T[a+k][1];S.setdefault(i,H[b+k][1]);E[i]=H[b+k][2]
k=sorted(S);d={}
for j,i in enumerate(k):
    st=0 if j==0 else S[i]-.05;en=S[k[j+1]]-.05 if j+1<len(k) else 76.0;d[i]=(round(st,2),round(en,2))
json.dump(d,open('maquette/scenes.json','w'))
if __name__=='__main__':
    for i in d:print(i,d[i],'%.2f s'%(d[i][1]-d[i][0]))
