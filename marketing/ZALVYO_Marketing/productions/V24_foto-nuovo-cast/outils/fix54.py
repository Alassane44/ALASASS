import cv2,numpy as np,subprocess as sp
P='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/clips/plan_54.mp4'
c=cv2.VideoCapture(P); K=[0,12,24,40,56,70,95]; X=[152,143,133,123,118,102,80]; Y=[440,434,430,425,421,419,412]; R=[29,30,31,33,35,37,42]
w=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','plan54b.mp4'],stdin=sp.PIPE)
yy,xx=np.mgrid[0:1280,0:720].astype(np.float32); out=[]
for i in range(96):
    o,f=c.read(); x,y,r=(np.interp(i,K,v) for v in(X,Y,R)); cy=y+r*.55
    head=((xx-x)/r)**2+((yy-cy)/(r*1.12))**2            # tête
    face=((xx-(x-r*.18))/(r*.72))**2+((yy-(cy+r*.42))/(r*.95))**2   # visage à garder
    m=((head<1)&(face>1)&(yy<cy+r*.35)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2.6)[...,None]*.9
    L=45+f.astype(np.float32).mean(2,keepdims=True)*.28; br=np.concatenate([L*.36,L*.43,L*.55],2)
    g=np.clip(f*(1-m)+br*m,0,255).astype('uint8'); w.stdin.write(g.tobytes())
    if i in(0,12,24,40,56,68): out.append(cv2.resize(g[360:560,0:270],None,fx=1.6,fy=1.6))
w.stdin.close(); w.wait(); cv2.imwrite('t54b.jpg',np.hstack(out))
