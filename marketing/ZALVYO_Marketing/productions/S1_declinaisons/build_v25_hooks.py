# Semaine 1 · déclinaisons C11-C15 de V25 : nouvelle accroche à la place du bandeau pendant 2,9 s
import json,subprocess,os
from PIL import Image,ImageDraw,ImageFont
P="/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V25_offerta_2piu2"
import sys
NAME,HOOK=sys.argv[1],sys.argv[2].split("|")
S=f"/tmp/claude-0/s/557009747189/scratchpad/v25/fr_{NAME}"; os.makedirs(S,exist_ok=True)
W,H,FPS=1080,1920,30
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f_big=ImageFont.truetype(B,118); f_mid=ImageFont.truetype(B,62); f_sm=ImageFont.truetype(B,46); f_cap=ImageFont.truetype(B,58); f_lab=ImageFont.truetype(B,56); f_lab2=ImageFont.truetype(B,46); f_tiny=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",30)
NAVY=(41,72,105)
# scenes: (image, start, end, extra lines)
sc=[("plan1_v1.png",0,4.0,[]),("plan2_v1.png",4.0,8.0,[]),("plan3_v1.png",8.0,12.4,["Spedizione gratuita"]),("plan4_v1.png",12.4,17.0,["Spedizione gratuita","30 giorni soddisfatta o rimborsata"])]
T=17.0
words=[("Se aspettavi il momento giusto",0,1.3),("per provarla, è questo.",1.3,2.85),("Due barrette Zalvyo,",2.9,4.06),("più due in regalo,",4.07,5.14),("più tre omaggi,",5.2,6.17),("con la spedizione gratuita.",6.25,7.76),("Aggiungi il pacchetto al carrello",7.8,9.31),("e vai fino al pagamento:",9.4,10.84),("l'offerta si applica da sola.",10.9,12.46),("E se non ti convince,",12.5,13.65),("hai trenta giorni",13.7,14.5),("per farti rimborsare.",14.5,16.2)]
imgs={n:Image.open(f"{P}/images_cles/{n}").convert("RGB") for n,_,_,_ in sc}
def cover(im,z,dx):
    r=max(W/im.width,H/im.height)*z; im2=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    x=(im2.width-W)//2+int(dx); y=(im2.height-H)//2
    return im2.crop((x,y,x+W,y+H))
def center(d,y,t,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
def ctext(d,y,t,f,fg,bg,pad=24):
    w=d.textlength(t,font=f); b=f.getbbox(t); h=b[3]-b[1]
    x=(W-w)/2; d.rounded_rectangle((x-pad,y-pad//2,x+w+pad,y+h+pad),radius=18,fill=bg); d.text((x,y-b[1]+pad//4),t,font=f,fill=fg)
cache={}
N=int(T*FPS)
for i in range(N):
    t=i/FPS
    for n,a,b,extra in sc:
        if a<=t<b or (b==T and t>=a): break
    k=(t-a)/(b-a)
    fr=cover(imgs[n],1.0+0.08*k,(k-0.5)*30)
    d=ImageDraw.Draw(fr,"RGBA")
    if t<2.9:
        fh=ImageFont.truetype(B,74); y=230
        for line in HOOK:
            ctext(d,y,line,fh,(255,255,255),NAVY+(255,),pad=22); y+=110
        extra=[]; skip=True
    else: skip=False
    # offer banner
    if not skip: ctext(d,250,"2 + 2 GRATIS",f_lab,(255,255,255),NAVY+(255,),pad=18)
    if not skip: ctext(d,345,"+ 3 REGALI",f_lab2,(20,20,20),(255,255,255,255),pad=16)
    y=430
    for e in extra:
        ctext(d,y,e,ImageFont.truetype(B,40),(255,255,255),NAVY+(230,),pad=14); y+=80
    # captions
    for txt,s,e in words:
        if s<=t<e:
            w=d.textlength(txt,font=f_cap)
            if w>W-80:
                fs=ImageFont.truetype(B,48); 
            else: fs=f_cap
            ctext(d,1440,txt,fs,(255,255,255),(0,0,0,170))
    if t>=16.2:
        ctext(d,1440,"Clicca qui sotto 👇".replace("👇",""),f_cap,(255,255,255),NAVY+(240,))
    tw=d.textlength("Immagini a scopo illustrativo",font=f_tiny); d.text((W-tw-30,H-70),"Immagini a scopo illustrativo",font=f_tiny,fill=(255,255,255,200))
    fr.save(f"{S}/f{i:04d}.jpg",quality=90)
out=f"/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/S1_declinaisons/{NAME}.mp4"
subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{S}/f%04d.jpg","-i",f"{P}/voix/V25_IT_voix_aida.mp3","-i",f"{P}/musique/V25_musique_pop_legere.mp3","-filter_complex","[1:a]adelay=200|200,apad[v];[2:a]volume=0.22,afade=t=out:st=15.8:d=1.2[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]","-map","0:v","-map","[a]","-t",str(T),"-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
print(out); import shutil; shutil.rmtree(S)
