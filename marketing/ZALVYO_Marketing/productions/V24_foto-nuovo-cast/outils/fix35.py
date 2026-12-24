import cv2,numpy as np,subprocess as sp,sys
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/clips/'
c=cv2.VideoCapture(V+'plan_35.mp4'); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
out=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-i',V+'plan_35.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','copy','fix35.mp4'],stdin=sp.PIPE)
X0,X1,Y0,Y1=440,600,600,800; T=[]
for n,f in enumerate(F):
    r=f[Y0:Y1,X0:X1].astype(np.float32); y=cv2.GaussianBlur(r@np.array([.114,.587,.299],np.float32),(0,0),1)
    H,W=y.shape; e=np.full(H,-1.)
    for j in range(H):
        if y[j,:4].mean()<40:
            k=np.where(y[j]>88)[0]; e[j]=k[0] if len(k) else W
    ok=e>=0; js=np.where(ok)[0]
    for t in range(1,len(js)):                    # le bord avance peu d'une ligne a l'autre : pas de saut vers les cheveux
        e[js[t]]=min(e[js[t]],e[js[t-1]]+4)
    e2=e.copy(); e2[js]=cv2.GaussianBlur(e[js].astype(np.float32)[:,None],(1,9),0)[:,0]
    xx=np.arange(W)[None]; a=np.clip((e2[:,None]-1.5-xx)/2.5,0,1)*ok[:,None]; a=a.astype(np.float32)[...,None]
    base=np.median(r[-60:,:60].reshape(-1,3),0); w=np.clip((y-base.mean()-3)/8,0,1)[...,None]*a
    noir=base+np.random.default_rng(n).normal(0,1.2,y.shape)[...,None].astype(np.float32)
    q=r*(1-w)+noir*w; g=f.copy(); g[Y0:Y1,X0:X1]=np.clip(q,0,255).astype(np.uint8); out.stdin.write(g.tobytes())
    if n in(2,20,40,60,80,94): T.append(np.vstack([cv2.resize(f[Y0-40:Y1+40,X0-40:X1+60],None,fx=1.15,fy=1.4),cv2.resize(g[Y0-40:Y1+40,X0-40:X1+60],None,fx=1.15,fy=1.4)]))
out.stdin.close(); out.wait(); cv2.imwrite('fx.jpg',np.hstack(T)); print(len(F))
