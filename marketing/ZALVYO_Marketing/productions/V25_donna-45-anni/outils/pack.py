from PIL import Image,ImageDraw,ImageFont,ImageChops
F=lambda s:ImageFont.truetype('../mus/Poppins-Bold.ttf',s)
P=Image.open('/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/produit/visuel_pack_2plus2_alass.png').convert('RGB')
bar=P.crop((300,300,950,920)); ban=P.crop((36,975,1220,1202))
def card(n):
    m=Image.new('RGB',(1080,1920),'#F2F1EE'); d=ImageDraw.Draw(m)
    d.rounded_rectangle((60,190,1020,1400),40,fill='white')
    d.text((540,290),'Pack 2+2 gratis',font=F(88),fill='#0E2347',anchor='mm')
    b=bar.resize((400,382))
    def put(x,y): r=m.crop((x,y,x+400,y+382)); m.paste(ImageChops.multiply(r,b),(x,y))
    put(120,380); put(560,380)
    if n>1:
        put(120,790); put(560,790)
        d.rounded_rectangle((420,730,660,810),40,fill='#294869'); d.text((540,770),'+ 2 gratis',font=F(38),fill='white',anchor='mm')
    if n>2: g=ban.resize((900,173)); m.paste(g,(90,1200))
    m.save(f'pack{n}.png'); return m
s=Image.new('RGB',(1080,640))
for i in (1,2,3): s.paste(card(i).resize((360,640)),((i-1)*360,0))
s.save('packs.jpg')
