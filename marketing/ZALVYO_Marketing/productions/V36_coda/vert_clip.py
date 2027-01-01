# Ramene le vert de la barre a la vraie photo (26,58,35), image par image. usage : vert_clip.py entree.mp4 sortie.mp4
import sys,subprocess as sp,numpy as np
from PIL import Image,ImageFilter
a,b=sys.argv[1:3];W,H=720,1280;cible=np.array([30,62,39.])
r=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',a,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3)
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',b],stdin=sp.PIPE);g=None
for f in r:
    x=f.astype(np.float32);m=(x[...,1]>x[...,0]*1.18)&(x[...,1]>x[...,2]*1.1)&(x[...,1]>15)
    k=np.minimum(1,cible/np.maximum(x[m].mean(0),1));g=k if g is None else .8*g+.2*k
    s=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.5)),np.float32)[...,None]/255
    p.stdin.write((x*(1-s+s*g)).clip(0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print(len(r),'images')
