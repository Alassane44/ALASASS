import cv2,numpy as np,sys
p=sys.argv[1]; img=cv2.imread(p); h,w=img.shape[:2]; ox,oy=420,560
A=[(345,100),(385,68),(450,58),(560,56),(640,80),(720,110),(810,175),(880,260),(925,350),(955,450),(985,600),(985,760),(930,900),(870,900),(860,760),(835,715),(790,735),(715,790),(675,760),(665,640),(645,500),(590,390),(500,300),(400,275),(345,250)]
B=[(165,275),(250,262),(225,310),(175,400),(150,475),(105,490),(110,420)]
m=np.zeros((h,w),np.float32)
for P in(A,B): cv2.fillPoly(m,[np.array([(x+ox,y+oy) for x,y in P],np.int32)],1)
# detourage personne / fond (grabcut a demi-taille)
s=.5; sm=cv2.resize(img,None,fx=s,fy=s,interpolation=3); y0,y1,x0,x1=[int(v*s) for v in(500,1560,450,1500)]
roi=sm[y0:y1,x0:x1]; big=cv2.dilate(m,np.ones((41,41))); er=cv2.erode(m,np.ones((45,45)))
g=np.full(roi.shape[:2],cv2.GC_PR_FGD,np.uint8)
rb=cv2.resize(big,None,fx=s,fy=s)[y0:y1,x0:x1]; re=cv2.resize(er,None,fx=s,fy=s)[y0:y1,x0:x1]
f=roi.astype(np.float32); L0=f.mean(2); lisse=cv2.GaussianBlur(np.abs(L0-cv2.GaussianBlur(L0,(0,0),4)),(0,0),4)
mur=(f[...,1]>f[...,2]-6)&(f[...,1]>f[...,0]+2)&(L0>80)&(lisse<3)
g[mur]=cv2.GC_PR_BGD; g[(rb<.5)&mur]=cv2.GC_BGD; g[re>.5]=cv2.GC_FGD
cv2.grabCut(roi,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
fg=np.zeros(sm.shape[:2],np.float32); fg[y0:y1,x0:x1]=((g==1)|(g==3)); fg=cv2.GaussianBlur(cv2.resize(fg,(w,h)),(0,0),1.6)
m=cv2.GaussianBlur(m,(0,0),7)*fg
x=img.astype(np.float32); b,gg,r=x[...,0],x[...,1],x[...,2]; L=.114*b+.587*gg+.299*r
vert=np.clip((gg-r-12)/20,0,1); peau=np.clip((r-b-52)/22,0,1)*np.clip((L-85)/30,0,1)
prot=np.maximum(cv2.GaussianBlur(vert,(0,0),2),cv2.GaussianBlur(peau,(0,0),6))
k=m*(1-np.clip(prot,0,1)); Ln=np.where(L>26,26+(L-26)*.46,L)
n=np.stack([Ln*.68,Ln*.90,Ln*1.30],-1)
o=np.clip(x*(1-k[...,None])+n*k[...,None],0,255).astype(np.uint8)
cv2.imwrite(sys.argv[2],o,[1,95]); cv2.imwrite(sys.argv[3],o[480:1700,350:1536])
