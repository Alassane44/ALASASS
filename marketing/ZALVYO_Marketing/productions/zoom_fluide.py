# Zoom lent sans tremblement : chaque image est calculée au sous-pixel (zoompan de ffmpeg arrondit au pixel et fait vibrer l'image).
# usage : python3 zoom_fluide.py image sortie.mp4 duree_s zoom_debut zoom_fin [cx cy]
import sys,subprocess
from PIL import Image
def zoom(src,out,d,z0,z1,cx=.5,cy=.5,W=720,H=1280,fps=30):
    im=Image.open(src).convert('RGB');w,h=im.size;k=min(w/W,h/H);N=round(d*fps)   # cadre 9:16 maximal
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{2*W}x{2*H}','-r',str(fps),'-i','-','-vf',f'scale={W}:{H}:flags=area','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(N):
        t=i/max(1,N-1);s=k/(z0*(z1/z0)**t);x=(w-W*s)*cx;y=(h-H*s)*cy
        p.stdin.write(im.transform((2*W,2*H),Image.AFFINE,(s/2,0,x,0,s/2,y),Image.BICUBIC).tobytes())
    p.stdin.close();assert p.wait()==0
if __name__=='__main__':
    a=sys.argv;zoom(a[1],a[2],*map(float,a[3:]))
