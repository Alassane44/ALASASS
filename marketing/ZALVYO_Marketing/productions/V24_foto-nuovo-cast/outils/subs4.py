import json
s=open('subs.py').read(); d=json.load(open('../an/m/t4.json')); D=d['D0']; W=[(D+a,D+b) for a,b in d['W']]; fin=D+d['t']
old=[x for x in json.load(open('subs.json')) if x[0]<D]
if "cinquant" in old[-1][2]: old=old[:-1]
j=lambda i,k,p=.1:(W[i][0],W[k][1]+p)
w=lambda i,f:W[i][0]+(W[i][1]-W[i][0])*f
N=[(*j(0,0,.05),"Ero come sua madre,"),(*j(1,1),"a cinquant'anni."),(*j(2,2),"Tutto quello che compra\nle resta sui capelli."),(*j(3,3),"Alla cute\nnon ci pensa nessuno."),(*j(4,4),"Io uso\nun solo prodotto."),
(*j(5,5),"Una barretta\nalle dodici erbe,"),(*j(6,6),"ispirata\nal rituale coreano."),(*j(7,7),"Si chiama Zalvyo."),(*j(8,8),"La passa direttamente\nsulla cute bagnata."),(*j(9,9),"Massaggia\nsessanta secondi"),(*j(10,10),"e risciacqua."),(*j(11,11),"Tutto qui."),
(*j(12,12),"Due, tre volte\na settimana."),(*j(13,13,.2),"E si trova bene?"),(*j(14,14,.15),"Ha letto la mia data\ndi nascita due volte.")]
N=[(round(a,2),round(min(b,fin,(N[i+1][0] if i+1<len(N) else fin)),2),t) for i,(a,b,t) in enumerate(N)]
i=s.index('S=['); k=s.index(')]\n',i)+3
s=s[:i]+'S='+repr([tuple(x) for x in old]+N)+'\n'+s[k:]
exec(s); print(len(S),S[-17:])
