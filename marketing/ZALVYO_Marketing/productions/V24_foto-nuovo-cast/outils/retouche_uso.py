# brunit seulement les cheveux grisatres (peu satures, ni mousse blanche ni peau) dans une zone
import cv2,numpy as np
def fix(a,o,poly,k=.72):
    f=cv2.imread(a).astype(np.float32); h,w=f.shape[:2]; s=h/1400
    z=np.zeros((h,w),np.float32); cv2.fillPoly(z,[np.int32(np.array(poly)*s)],1); z=cv2.GaussianBlur(z,(0,0),7*s)
    L=f.mean(2); sat=(f.max(2)-f.min(2))/(f.max(2)+1)
    Lb=cv2.GaussianBlur(L,(0,0),1.2*s)
    keep=np.clip((165-Lb)/50,0,1)            # mousse blanche conservee
    grey=np.clip((.40-cv2.GaussianBlur(sat,(0,0),1.5*s))/.12,0,1)   # peau (saturee) conservee
    m=cv2.GaussianBlur(z*keep*grey,(0,0),1.0*s)[...,None]
    l=L[...,None]*k; br=np.concatenate([l*.80,l*.95,l*1.16],2)
    cv2.imwrite(o,np.clip(f*(1-m)+br*m,0,255),[cv2.IMWRITE_JPEG_QUALITY,95])
fix('62b.png','62b.jpg',[(330,440),(400,395),(420,365),(520,365),(625,470),(660,590),(560,665),(515,640),(482,550),(440,472),(380,440)],.6)
fix('62a.png','62a.jpg',[(165,425),(215,340),(320,300),(480,400),(395,520),(350,650),(285,640),(245,560),(215,500)])
A=[cv2.resize(cv2.imread(x)[500:1400,150:1400],None,fx=.52,fy=.52) for x in('62b.png','62b.jpg','62a.png','62a.jpg')]
cv2.imwrite('cmp.jpg',np.hstack(A))
