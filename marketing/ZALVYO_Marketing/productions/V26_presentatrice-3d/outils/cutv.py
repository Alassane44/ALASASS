import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'../v25'); from sil import gaps
x,sr=sf.read('voce44.wav'); g,T=gaps('voce44.wav',mn=.09); out=[];M=[];p=0.;t=0.
for a,b in g+[(T,T)]:
    d=b-a; keep=d if d<=.07 else (.11 if d>.3 else .07); k=0 if a<.02 else keep/2
    e=min(a+k,T); s=x[int(p*sr):int(e*sr)].copy(); n=int(.004*sr)
    if len(s)>2*n: s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n)
    out.append(s); M.append((p,e,t)); t+=len(s)/sr; p=b-keep/2 if b<T else T
y=np.concatenate(out); sf.write('voce_cut.wav',y,sr); json.dump(M,open('map.json','w')); print('brut',round(T,1),'coupé',round(len(y)/sr,1),'segments',len(M))
