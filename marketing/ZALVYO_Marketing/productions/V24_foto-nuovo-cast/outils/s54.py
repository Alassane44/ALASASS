import cv2,numpy as np
S='/tmp/claude-0/s/355797229318/scratchpad/'; a=cv2.imread(S+'an/plan_54_brut.jpg'); f=a.astype(np.float32)
m=np.zeros(a.shape[:2],np.float32); cv2.ellipse(m,(325,925),(58,34),0,0,360,1,-1); cv2.ellipse(m,(368,955),(18,40),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),6)
b,g,r=f[...,0],f[...,1],f[...,2]; L=f.mean(2); gris=(1-np.clip((np.abs(r-b)-28)/20,0,1))
k=m*cv2.GaussianBlur(gris,(0,0),2); Ln=30+(L-30)*.32; n=np.stack([Ln*.72,Ln*.92,Ln*1.2],-1)
o=np.clip(f*(1-k[...,None])+n*k[...,None],0,255).astype(np.uint8); cv2.imwrite('plan_54.jpg',o,[1,95])
c=(slice(820,1200),slice(200,700)); e=cv2.imread('plan_50.jpg'); 
cv2.imwrite(S+'z.jpg',np.hstack([cv2.resize(np.vstack([a[c],o[c]]),(790,1200)),cv2.resize(e,(678,1200))]))
