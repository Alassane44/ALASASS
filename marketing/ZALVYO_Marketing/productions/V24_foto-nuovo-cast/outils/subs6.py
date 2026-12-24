import json
s=open('subs.py').read(); d=json.load(open('../an/m/t6.json')); D=d['D0']; W=[(D+a,D+b) for a,b in d['W']]; fin=D+d['t']
old=json.load(open('subs51.json')); assert len(old)==51
j=lambda i,k,p=.1:(W[i][0],W[k][1]+p); o=W[17][0]
N=[(*j(0,0),"La prima sera\nla cute era fresca,"),(*j(1,1,.2),"leggera."),(*j(2,2,.15),"Dopo un mese era diventato\nil suo momento."),(*j(3,3),"Sessanta secondi,"),(*j(4,4,.2),"solo per lei."),(*j(5,5,.2),"E un giorno\nha tolto il cappello."),
(*j(6,6,.2),"Forza, Matteo!"),(*j(7,7),"Era lei?"),(*j(8,8,.15),"Non l'avevo riconosciuta."),(*j(9,10,.2),"Sì, era lei."),(*j(11,11,.15),"Con questa luce\nsono orribile."),(*j(12,12,.2),"Ma no, stai benissimo."),
(*j(13,13),"Sei mesi fa"),(*j(14,14,.05),"mia madre mi ha fatto\ncancellare tutte le foto\nin cui c'era lei."),(*j(15,15),"Questa è stata\nuna sua idea."),(*j(16,16),"Si chiama Zalvyo."),
(o,o+1.36,"Adesso prendi\ndue barrette…"),(o+1.36,o+3.02,"…e altre due\nsono in regalo,"),(o+3.02,W[17][1]+.1,"con tre regali."),(*j(18,18),"Hai trenta giorni:"),(*j(19,19,.15),"soddisfatta\no rimborsata."),(W[20][0],fin,"Il link è qui sotto.")]
N=[(round(a,2),round(min(b,(N[i+1][0] if i+1<len(N) else fin)),2),t) for i,(a,b,t) in enumerate(N)]
i=s.index('S=['); k=s.index(')]\n',i)+3
s=s[:i]+'S='+repr([tuple(x) for x in old]+N)+'\n'+s[k:]
s=s.replace('cy=960 if big else 1345','cy=960 if big else (1560 if i==len(S)-1 else 1345)')
exec(s); print(len(S),S[51:])
# contrôle : texte des sous-titres = texte validé
import re
n=lambda x:re.sub(r'[^a-zàèéìòù\']','',x.lower().replace("’","'"))
ref=''.join(l.split('|')[3] for l in open('/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/voix/textes_voix.md') if re.match(r'\| (49|5\d|6\d) \|',l))
print('identique au texte validé :',n(ref)==n(''.join(x[2] for x in S[51:])))
