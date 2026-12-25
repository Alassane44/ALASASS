import numpy as np,cv2
def key(a):
    a=a.astype(np.float32); b,g,r=a[...,0],a[...,1],a[...,2]
    d=b-np.maximum(g,r); al=1-np.clip((d-25)/75,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((2,2))),(0,0),.8)
    a[...,0]=np.minimum(b,np.maximum(g,r)*1.03+2); return a,al
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('../mus/Poppins-Bold.ttf',50); out=[]
    P='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V25_donna-45-anni/images_cles/'
    for bg,src,t in ((P+'plan_36.jpg','i2.png','A te, che hai già\nprovato di tutto.'),(P+'plan_35.jpg','i2.png',None)):
        B=cv2.resize(cv2.imread(bg),(1080,1920)); a=cv2.resize(cv2.imread(src),(660,1169),interpolation=cv2.INTER_AREA); c,al=key(a)
        y0=1920-900; x0=-40; H=900; R=B[y0:,0:620].astype(np.float32); c=c[:H,40:660]; al=al[:H,40:660,None]
        B[y0:,0:620]=(c*al+R*(1-al)).clip(0,255).astype(np.uint8)
        im=Image.fromarray(B[...,::-1]); d=ImageDraw.Draw(im)
        if t: d.rounded_rectangle((190,300,890,480),24,fill='#E3171B'); d.multiline_text((540,390),t,font=f,fill='white',anchor='mm',align='center')
        out.append(im.resize((720,1280)))
    W=Image.new('RGB',(1470,1280),'white'); W.paste(out[0],(0,0)); W.paste(out[1],(750,0)); W.save('essai_montage.jpg',quality=92)
    Image.open('i5.png').convert('RGB').crop((750,1950,1536,2720)).save('z5.jpg')
