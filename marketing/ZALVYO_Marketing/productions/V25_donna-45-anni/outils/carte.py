from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('../mus/Poppins-Bold.ttf',s)
m=Image.open('plan_67.jpg').convert('RGB'); d=ImageDraw.Draw(m); N='#0E2347'; B='#294869'
def t(y,s,f,c): d.text((540,y),s,font=F(f),fill=c,anchor='mm')
t(190,'ZALVYO',52,N); t(330,'Pack 2+2 gratis',104,N); t(455,'+ 3 regali',88,B)
d.rounded_rectangle((190,1390,890,1540),75,fill=B); t(1465,'Scopri l’offerta',62,'white')
d.rounded_rectangle((270,1590,810,1680),22,fill='white'); t(1635,'Garanzia 30 giorni',46,N)
m.save('carte67.jpg',quality=94)
P=Image.open('/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/produit/visuel_pack_2plus2_alass.png').convert('RGB'); print(P.size)
s=Image.new('RGB',(1500,1000),'white'); s.paste(m.resize((562,1000)),(0,0)); P.thumbnail((900,1000)); s.paste(P,(590,0)); s.save('c.jpg')
