import cv2,numpy as np
S='/tmp/claude-0/s/355797229318/scratchpad/'; a=cv2.imread(S+'an/plan_63_brut.jpg'); f=a.astype(np.float32); s=1536/900
m=np.zeros(a.shape[:2],np.float32)
for P in([(412,398),(440,388),(480,396),(520,392),(548,404),(530,430),(518,462),(500,470),(460,462),(425,462),(402,470),(408,430)],[(565,480),(590,500),(625,600),(660,650),(640,672),(612,690),(600,640),(590,560),(560,495)],[(325,520),(350,480),(372,470),(340,540),(318,600),(312,590)]):
    cv2.fillPoly(m,[(np.array(P)*s).astype(np.int32)],1)
m=cv2.GaussianBlur(m,(0,0),5); b,g,r=f[...,0],f[...,1],f[...,2]; L=.114*b+.587*g+.299*r
peau=cv2.GaussianBlur(np.clip((r-b-45)/20,0,1)*np.clip((L-70)/25,0,1),(0,0),3); k=m*(1-peau)
Ln=np.where(L>28,28+(L-28)*.5,L); n=np.stack([Ln*.7,Ln*.9,Ln*1.27],-1)
o=np.clip(f*(1-k[...,None])+n*k[...,None],0,255).astype(np.uint8); cv2.imwrite('plan_63.jpg',o,[1,95])
c=(slice(600,1300),slice(450,1250)); cv2.imwrite(S+'z.jpg',np.hstack([a[c],o[c]]))
