import sys, subprocess, textwrap, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
VER=sys.argv[1]; D=sys.argv[2]
W,H=1080,1920; FPS=30
NAVY=(41,72,105); DEEP=(14,35,71); PALE=(238,243,250); SKY=(143,193,255); WHITE=(255,255,255)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
fc={}
def F(p,s):
    k=(p,s)
    if k not in fc: fc[k]=ImageFont.truetype(p,s)
    return fc[k]
L=lambda n: Image.open(f"{D}/img/{n}").convert("RGB")
bar=L("bar.webp"); stone=L("stone.png"); w1=L("woman1.png"); w2=L("woman2.png"); steps=[L(f"step{i}.png") for i in range(1,5)]
def cover(img,z=1.0,fx=0.5,fy=0.5):
    s=max(W/img.width,H/img.height)*z; iw,ih=int(img.width*s)+1,int(img.height*s)+1
    im=img.resize((iw,ih),Image.BILINEAR); x=int((iw-W)*fx); y=int((ih-H)*fy); return im.crop((x,y,x+W,y+H))
def grad():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        k=y/H; d.line([(0,y),(W,y)],fill=tuple(int(DEEP[i]*(1-k)+NAVY[i]*k) for i in range(3)))
    return im
G=grad()
def dark(im,a=0.45): return Image.blend(im,Image.new("RGB",im.size,(0,0,0)),a)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def ctext(d,y,txt,font,fill,width,gap=12,stroke=0):
    for line in textwrap.wrap(txt,width):
        w=d.textlength(line,font=font); d.text(((W-w)/2,y),line,font=font,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0)); y+=font.size+gap
    return y
def banner(d):
    d.rectangle([0,110,W,225],fill=PALE); t="2+2 GRATIS + 3 REGALI"; f=F(B,66); w=d.textlength(t,font=f); d.text(((W-w)/2,128),t,font=f,fill=NAVY)
def headline(d,txt,size=68):
    ctext(d,280,txt,F(B,size),WHITE,22,stroke=4)
def tile(im,img,cx,cy,size,radius=28):
    s=size/max(img.width,img.height); t=img.resize((max(1,int(img.width*s)),max(1,int(img.height*s))),Image.BILINEAR); m=Image.new("L",t.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,t.width,t.height],radius,fill=255)
    im.paste(t,(int(cx-t.width/2),int(cy-t.height/2)),m)
def pill(d,txt,cy,size=52,bg=PALE,fg=NAVY,a=1.0,x0=None):
    f=F(B,size); w=d.textlength(txt,font=f); x=(W-w)/2 if x0 is None else x0
    off=(1-ease(a))*W; x+=off
    d.rounded_rectangle([x-36,cy-size*0.85,x+w+36,cy+size*0.85],radius=int(size*0.85),fill=bg); d.text((x,cy-size*0.62),txt,font=f,fill=fg)
if VER=="IT":
    T=dict(name=2.5,anon=4.97,offer=6.9,bal=11.25,gui=13.43,trust=14.6,ing=16.52,g30=18.95,use=20.62,sec=23.16,real=25.4,cta=28.35,end=32.4,tot=35.9)
    SHIP="Spedizione gratuita e tracciata"
    subs=[(0,2.45,"Non comprare una barretta coreana senza nome."),(2.59,4.92,"Guarda: il nome è inciso sulla barretta."),(5.0,6.9,"Quelle anonime che vedi ovunque, no."),(6.92,9.43,"In questo momento c'è il programma da quattro mesi:"),(9.45,11.18,"due barrette, più due in regalo."),(11.25,13.39,"Con il Balsamo Coreano, per le lunghezze,"),(13.43,14.6,"e la Guida al Rituale."),(14.63,16.44,"Spedizione gratuita e tracciata."),(16.52,18.9,"Gli ingredienti li trovi sul sito, uno per uno."),(18.95,20.6,"E hai trenta giorni per cambiare idea."),(20.65,23.14,"Senza solfati, fa poca schiuma: è normale."),(23.16,25.39,"Sessanta secondi sulla cute, poi risciacqui."),(25.43,28.29,"Se stavi aspettando di provarla, quella vera è questa."),(28.41,30.86,"Direttamente da noi, con il nostro nome sopra."),(30.9,32.3,"Il link è qui sotto.")]
else:
    T=dict(name=2.48,anon=4.9,offer=6.9,bal=11.64,gui=13.99,trust=15.42,ing=18.52,g30=21.28,use=23.48,sec=26.0,real=28.45,cta=31.05,end=34.6,tot=38.1)
    SHIP="Spedizione gratuita anche in Svizzera"
    subs=[(0,2.45,"Non comprare una barretta coreana senza nome."),(2.52,4.81,"Guarda: il nome è inciso sulla barretta."),(4.92,6.9,"Quelle anonime che vedi ovunque, no."),(6.92,9.64,"In questo momento c'è il programma da quattro mesi:"),(9.7,11.6,"due barrette, più due in regalo."),(11.64,13.93,"Con il Balsamo Coreano, per le lunghezze,"),(13.99,15.4,"e la Guida al Rituale."),(15.44,18.4,"Spedizione gratuita e tracciata, anche in Svizzera."),(18.52,21.24,"Gli ingredienti li trovi sul sito, uno per uno."),(21.28,23.45,"E hai trenta giorni per cambiare idea."),(23.53,25.97,"Senza solfati, fa poca schiuma: è normale."),(26.0,28.42,"Sessanta secondi sulla cute, poi risciacqui."),(28.49,31.02,"Se stavi aspettando di provarla, quella vera è questa."),(31.09,33.33,"Direttamente da noi, con il nostro nome sopra."),(33.38,34.55,"Il link è qui sotto.")]
stone_gray=ImageEnhance.Brightness(ImageOps.grayscale(stone).convert("RGB").filter(ImageFilter.GaussianBlur(14))).enhance(0.6)
endcard=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(endcard)
tile(endcard,bar,W/2,650,620)
y=ctext(d,1030,"LA BARRETTA CON UN NOME.",F(B,76),WHITE,18); ctext(d,y+40,"ZALVYO",F(B,110),PALE,20); ctext(d,y+200,"zalvyo.com",F(R,60),SKY,30)
ctext(d,y+300,"2+2 gratis + 3 regali · "+("Spedizione gratuita anche in Svizzera" if VER=="CH" else "Spedizione gratuita")+" · 30 giorni per cambiare idea",F(R,38),PALE,40)
def frame(t):
    if t>=T["end"]: return endcard
    if t<T["name"]:
        p=t/T["name"]; im=G.copy(); tile(im,bar,W/2,1000,int(560+120*p)); d=ImageDraw.Draw(im); headline(d,"Barretta coreana senza nome?",76)
    elif t<T["anon"]:
        p=(t-T["name"])/(T["anon"]-T["name"]); im=dark(cover(stone,1.0+0.35*ease(p),0.5,0.55),0.15); d=ImageDraw.Draw(im); headline(d,"IL NOME È INCISO: ZALVYO")
    elif t<T["offer"]:
        p=(t-T["anon"])/(T["offer"]-T["anon"]); im=cover(stone_gray,1.2); d=ImageDraw.Draw(im); headline(d,"Quelle anonime? No.",80)
    elif t<T["trust"]:
        im=G.copy(); d=ImageDraw.Draw(im); headline(d,"PROGRAMMA 4 MESI")
        lt=t-T["offer"]; pos=[(300,620),(780,620),(300,1000),(780,1000)]
        for i,(cx,cy) in enumerate(pos):
            a=ease((lt-0.35*i - (1.6 if i>=2 else 0))/0.4)
            if a>0:
                tile(im,bar,cx,cy,int(360*a))
                if i>=2 and a>0.9:
                    f=F(B,40); tx="IN REGALO"; w=d.textlength(tx,font=f); d.rounded_rectangle([cx-w/2-20,cy+150,cx+w/2+20,cy+210],radius=30,fill=SKY); d.text((cx-w/2,cy+157),tx,font=f,fill=DEEP)
        if t>=T["bal"]: pill(d,"+ Balsamo Coreano",1300,54,a=(t-T["bal"])/0.4)
        if t>=T["gui"]: pill(d,"+ Guida al Rituale",1420,54,a=(t-T["gui"])/0.4)
    elif t<T["use"]:
        p=(t-T["trust"])/(T["use"]-T["trust"]); im=dark(cover(w2,1.05+0.1*p,0.5,0.3),0.5); d=ImageDraw.Draw(im)
        for i,(k,tx) in enumerate([("trust","✓ "+SHIP),("ing","✓ Ingredienti scritti, uno per uno"),("g30","✓ 30 giorni per cambiare idea")]):
            if t>=T[k]: pill(d,tx,700+i*170,44,a=(t-T[k])/0.4)
    elif t<T["real"]:
        mid=(T["use"]+T["sec"])/2; ends=[T["use"],(T["use"]+T["sec"])/2,T["sec"],(T["sec"]+T["real"])/2,T["real"]]
        i=0
        while i<3 and t>=ends[i+1]: i+=1
        p=(t-ends[i])/(ends[i+1]-ends[i]); im=G.copy(); tile(im,steps[i],W/2,960,int(900+60*p),radius=36); d=ImageDraw.Draw(im)
        headline(d,"SENZA SOLFATI" if t<T["sec"] else "60 SECONDI SULLA CUTE")
    elif t<T["cta"]:
        p=(t-T["real"])/(T["cta"]-T["real"]); im=dark(cover(stone,1.35-0.3*ease(p),0.5,0.55),0.15); d=ImageDraw.Draw(im); headline(d,"QUELLA VERA È QUESTA.",76)
    else:
        p=(t-T["cta"])/(T["end"]-T["cta"]); im=dark(cover(w1,1.0+0.12*p,0.5,0.3),0.2); d=ImageDraw.Draw(im)
        pill(d,"ORDINA QUI SOTTO ▼",1330,64,a=(t-T["cta"]-0.5)/0.4)
    im=im.copy(); banner(ImageDraw.Draw(im)); return im
def ts(s): return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
with open(f"{D}/{VER}.ass","w") as f:
    f.write("[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: S,DejaVu Sans,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,0,2,70,70,300,1\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    for a,b,x in subs: f.write(f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{x}\n")
out=f"{D}/ZALVYO_Il_pacco_vero_{VER}.mp4"
cmd=["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"{D}/vo_{VER}.mp3","-filter_complex",f"[0:v]ass={D}/{VER}.ass,format=yuv420p[v];[1:a]apad[a]","-map","[v]","-map","[a]","-t",str(T["tot"]),"-c:v","libx264","-crf","19","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart",out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for n in range(int(T["tot"]*FPS)):
    p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close(); p.wait(); print(out,p.returncode)
