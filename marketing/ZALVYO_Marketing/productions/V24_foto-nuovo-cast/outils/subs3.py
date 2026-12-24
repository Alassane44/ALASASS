import json,re
s=open('subs.py').read(); d=json.load(open('../an/m/t3.json')); D=50.583333; W=[(D+a,D+b) for a,b in d['W']]; T={k:D+v for k,v in d['T'].items()}; fin=D+d['t']
n0,n1=W[0]; mid=51.93
N=[(n0,mid,"E poi un giorno"),(mid,n1+.1,"questa cliente\nè entrata in negozio."),(W[1][0],W[1][1]+.1,"Buongiorno, si accomodi."),(W[2][0],W[2][1]+.1,"Mi servirebbe\nla sua data di nascita."),(W[3][0],W[3][1]+.1,"3 marzo 1960."),(W[4][0],W[4][1]+.05,"Scusi… lei ha\nsessantasei anni?"),
(W[5][0],W[5][1]+.05,"C'è un errore\nnella scheda?"),(W[6][0],W[6][1]+.15,"No."),(W[7][0],W[7][1]+.1,"Posso chiederle\nuna cosa?"),(W[8][0],W[8][1]+.1,"Mi dica."),(W[9][0],W[9][1]+.08,"Mia madre ha 52 anni\ne perde i capelli."),(W[10][0],W[10][1]+.1,"Non si riconosce più."),
(W[11][0],W[11][1]+.1,"Lei cosa usa?"),(W[12][0],W[12][1]+.2,"Ha provato di tutto:"),(W[13][0],W[14][1]+.1,"fiale, shampoo…"),(W[15][0],W[16][1]+.15,"Ero come sua madre,\na cinquant'anni.")]
N=[(round(a,2),round(min(b,fin),2),t) for a,b,t in N]
i=s.index('S=['); j=s.index(')]\n',i)+3
s=s[:j-2]+','+repr(N)[1:]+s[j-1:]
exec(s); print(len(S),S[-16:])
