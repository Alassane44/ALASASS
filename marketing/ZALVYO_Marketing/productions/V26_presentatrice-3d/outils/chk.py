import json,re,difflib,unicodedata,bisect
W=[];last=-1
for i in range(3):
    lo=0 if i==0 else 58*i+2; hi=58*(i+1)+2 if i<2 else 999
    W+=[w for w in json.load(open(f'wv{i}.json')) if lo<=(w[1]+w[2])/2<hi]
n=lambda s:re.sub(r'[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace("'",' ').replace('’',' ')) if unicodedata.category(c)!='Mn')).split()
A=n(open('/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V26_presentatrice-3d/voix/texte_voix_IT.txt').read()); B=n(' '.join(w[0] for w in W))
for o,a,b,c,d in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if o!='equal': print(o,A[a:b],'->',B[c:d])
M=json.load(open('map.json'))
def tr(t):
    for p,e,o in M:
        if t<p: return o
        if t<=e: return o+t-p
    return M[-1][2]+M[-1][1]-M[-1][0]
json.dump([(w,round(tr(a),2),round(tr(b),2)) for w,a,b in W],open('voce_cut.json','w'))
print(len(A),len(B))
