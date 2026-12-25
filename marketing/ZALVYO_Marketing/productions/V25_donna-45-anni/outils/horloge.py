import cv2,numpy as np,subprocess,math
im=cv2.imread('plan_25.jpg'); cx,cy=497,548; H,W=im.shape[:2]
Y,X=np.mgrid[0:H,0:W]; r=np.hypot(X-cx,Y-cy); a=np.degrees(np.arctan2(X-cx,cy-Y))%360
# repere de 2 h masque par l'aiguille : miroir du repere de 10 h
z=lambda L:np.array([[((x/1.9565+260)-540)/1.0161+540,((y/1.9565+310)-960)/1.0161+960] for x,y in L],np.float32)
G1=z([(474,73),(277,140),(76,483),(125,680),(266,815),(467,858)]); D1=z([(474,73),(677,115),(874,440),(818,642),(668,793),(467,858)])
w,_=cv2.estimateAffine2D(G1,D1,method=cv2.LMEDS); print('ecart px',np.abs(cv2.transform(G1[None],w)[0]-D1).max())
mir=cv2.warpAffine(im,w,(W,H),flags=cv2.INTER_CUBIC)
m=((a>46)&(a<72)&(r>95)&(r<197)).astype(np.float32); m=cv2.GaussianBlur(m,(15,15),0)[...,None]
im=(im*(1-m)+mir*m).astype(np.uint8)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
k=((g<135)&(r<132)).astype(np.uint8)*255; k=cv2.dilate(k,np.ones((13,13),np.uint8))
k[r>134]=0; k[(a>153)&(a<167)&(r>110)&(r<143)]=255
c=cv2.inpaint(im,k,9,cv2.INPAINT_TELEA); b=cv2.GaussianBlur(c,(0,0),8); f=cv2.GaussianBlur((k/255).astype(np.float32),(7,7),0)[...,None]
c=(c*(1-f)+b*f).astype(np.uint8); cv2.imwrite('horloge_nue.png',c)
S=4
def aig(L,q,deg,lon,la):
    t=math.radians(deg); u=(math.sin(t),-math.cos(t)); v=(math.cos(t),math.sin(t))
    p=[(-lon*.32,la*.55),(lon*.72,la*.45),(lon*.78,la*1.1),(lon*.86,la*.8),(lon,0)]
    p=p+[(x,-y) for x,y in p[::-1][1:]]
    P=np.array([[((q[0]+u[0]*x+v[0]*y)*S),((q[1]+u[1]*x+v[1]*y)*S)] for x,y in p],np.int32); cv2.fillPoly(L,[P],255,cv2.LINE_AA)
    e=(int((q[0]-u[0]*lon*.32)*S),int((q[1]-u[1]*lon*.32)*S)); cv2.circle(L,e,int(la*.9*S),255,-1,cv2.LINE_AA)
R=210; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','d_25.mp4'],stdin=subprocess.PIPE)
for n in range(32):
    acc=np.zeros((2*R,2*R),np.float32)
    for j in range(16):
        mn=58+(n+j/24)*15; hr=161+(n+j/24)*15/12
        L=np.zeros((2*R*S,2*R*S),np.uint8); aig(L,(R,R),hr,128,13); aig(L,(R,R),mn,178,9); cv2.circle(L,(R*S,R*S),19*S,255,-1,cv2.LINE_AA)
        acc+=cv2.resize(L,(2*R,2*R),interpolation=cv2.INTER_AREA)/255/16
    o=c.astype(np.float32); z=o[cy-R:cy+R,cx-R:cx+R]
    sh=cv2.GaussianBlur(np.roll(acc,(7,5),(0,1)),(0,0),4)[...,None]*.18; z*=1-sh
    z[:]=z*(1-acc[...,None])+np.array([56,49,46],np.float32)*acc[...,None]
    s=1+.05*n/28; M=cv2.getRotationMatrix2D((W/2,H/2),0,s); p.stdin.write(cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).clip(0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
