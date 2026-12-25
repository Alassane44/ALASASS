import json,subprocess
from PIL import Image
V='/root/.claude/uploads/c42046e9-617a-5002-9e07-0aad1589c53e/8db8be49-1135530376065359_video_0.mp4'
p=json.load(open('plans.json')); exec(open('lot3_video.py').read().split('# plan,')[1].split('c=[')[0].split('\n',1)[1])
t=0; J=[]; R=[]
for n,a,b,d in P:
    for k,f in enumerate((.08,.5,.88)):
        for s,(v,x) in enumerate(((V,p[n-1]+(p[n]-p[n-1])*f),('suite3.mp4',t+d*f))):
            o=f'cv_{n}_{k}_{s}.png'; J.append(['ffmpeg','-v','error','-y','-ss',f'{x:.3f}','-i',v,'-frames:v','1','-vf','scale=216:384',o]); R.append((n,k,s,o))
    t+=d
for i in range(0,len(J),6):
    q=[subprocess.Popen(j) for j in J[i:i+6]]; [z.wait() for z in q]
N=[x[0] for x in P]
im=Image.new('RGB',(7*(3*216+8),4*384+20),'white')
for n,k,s,o in R:
    i=N.index(n); im.paste(Image.open(o),(i%7*656+k*216,(i//7)*778+s*384))
im.save('cmpv.jpg',quality=88); im.crop((0,0,2296,768)).save('cv1.jpg'); im.crop((2296,0,4592,768)).save('cv2.jpg'); im.crop((0,778,2296,1556)).save('cv3.jpg'); im.crop((2296,778,3936,1556)).save('cv4.jpg')
