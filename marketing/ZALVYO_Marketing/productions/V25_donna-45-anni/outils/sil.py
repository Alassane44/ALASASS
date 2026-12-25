import soundfile as sf,numpy as np,sys
def gaps(f,mn=.06,db=-30):
    x,sr=sf.read(f); x=x.mean(1) if x.ndim>1 else x; h=int(.01*sr); n=len(x)//h
    e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12); e=np.convolve(e,np.ones(3)/3,'same'); ref=np.percentile(e,90); q=e<ref*10**(db/20)
    g=[];i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            if (j-i)*.01>=mn: g.append((i*.01,j*.01))
            i=j
        else: i+=1
    return g,n*.01
if __name__=='__main__':
    for f in sys.argv[1:]:
        g,T=gaps(f); d=np.array([b-a for a,b in g]); print(f,'duree',round(T,1),'pauses',len(d),'total',round(d.sum(),1),'mediane',round(np.median(d),2),'max',round(d.max(),2),'>0,15 s:',(d>.15).sum(),'>0,25 s:',(d>.25).sum(),np.round(np.sort(d)[::-1][:25],2))
