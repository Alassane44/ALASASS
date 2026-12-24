from PIL import Image,ImageDraw,ImageFont
import os,json
os.makedirs('png',exist_ok=True)
S=[(0.55,1.55,"Mamma, papà è qui."),(1.75,2.80,"L'ha portata."),(5.70,6.75,"Ciao, Laura."),(9.25,10.50,"6 MESI DOPO"),(12.70,13.55,"Laura?"),(13.55,15.05,"Ma… sei tu?"),
(15.70,18.15,"Sei mesi fa, quella sera\ndopo la partita,"),(18.35,20.95,"mia madre mi ha chiesto\ndi cancellare tutte le sue foto."),(21.02,23.15,"Puoi cancellare quelle\nin cui ci sono io?"),(23.35,25.05,"Sì, ma ci sei in tutte."),(25.25,26.70,"Allora cancella tutto."),
(28.75,31.55,"Mio padre se n'era andato\ndue settimane prima,"),(31.60,34.20,"con una ragazza che ha\nundici anni più di me."),(34.38,35.62,"Andandosene le ha detto"),(35.62,38.15,"che non sembrava più\nla donna che aveva sposato."),
(38.45,39.95,"Mamma, tutto bene?"),(40.10,40.88,"Sì, sì."),(40.88,43.25,"Faccio solo fatica a guardarmi,\nin questo periodo."),(43.40,45.45,"Erano due anni\nche provava di tutto."),(45.62,47.78,"Le fiale, gli shampoo\nda trenta euro,"),(47.85,50.45,"la parrucchiera che le diceva\ndi tagliare corto.")]
for i,(a,b,t) in enumerate(S):
    big=t.isupper(); f=ImageFont.truetype('Poppins-Bold.ttf',84 if big else 50); im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    L=t.split('\n'); lh=96 if big else 64; w=max(d.textlength(l,font=f) for l in L); h=lh*len(L); cy=960 if big else 1345; px,py=(46,24) if big else (28,14)
    assert w+2*px<980,(t,w)
    d.rounded_rectangle([540-w/2-px,cy-h/2-py,540+w/2+px,cy+h/2+py],14,fill=(255,255,255,255))
    for j,l in enumerate(L): d.text((540,cy-h/2+lh*(j+.5)),l,font=f,fill=(17,17,17,255),anchor='mm')
    im.save(f'png/{i}.png')
for (a,b,_),(c,_,_) in zip(S,S[1:]): assert b<=c+1e-6
json.dump(S,open('subs.json','w'),ensure_ascii=False)
