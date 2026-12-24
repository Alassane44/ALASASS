import re,cv2,numpy as np,json,sys
c=[float(x) for x in re.findall(r'pts_time:([\d.]+)',open('cuts.txt').read())]
o=[0]
for x in c:
    if x-o[-1]>=.45: o.append(x)
o.append(113.13)
json.dump(o,open('plans.json','w')); print(len(o)-1)
v=cv2.VideoCapture(sys.argv[1]); H,W=300,169
cells=[]
for i,(a,b) in enumerate(zip(o,o[1:])):
    r=[]
    for f in(.12,.5,.88):
        v.set(cv2.CAP_PROP_POS_MSEC,1000*(a+(b-a)*f)); k,m=v.read(); r.append(cv2.resize(m,(W,H)))
    x=np.hstack(r); bar=np.zeros((24,x.shape[1],3),np.uint8); cv2.putText(bar,f'{i+1}  {a:.1f}-{b:.1f} ({b-a:.1f}s)',(4,18),0,.55,(0,255,255),1); cells.append(np.vstack([bar,x,np.zeros((6,x.shape[1],3),np.uint8)]))
n=20
for p in range(0,len(cells),n):
    g=cells[p:p+n]+[cells[0]*0]*(max(0,n-len(cells[p:p+n])))
    cv2.imwrite(f'pl{p//n+1}.jpg',np.vstack([np.hstack([np.pad(z,((0,0),(0,8),(0,0))) for z in g[k:k+4]]) for k in range(0,n,4)]),[1,85])
