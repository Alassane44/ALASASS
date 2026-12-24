import torch,soundfile as sf
from demucs.pretrained import get_model
from demucs.apply import apply_model
torch.set_num_threads(4)
m=get_model('htdemucs').eval()
x,sr=sf.read('orig.wav',dtype='float32'); x=torch.tensor(x.T)
r=x.mean(0); mu,sd=r.mean(),r.std()
with torch.no_grad(): y=apply_model(m,((x-mu)/sd)[None],split=True,overlap=.25,shifts=1)[0]*sd+mu
v=m.sources.index('vocals')
sf.write('voc.wav',y[v].T.numpy(),sr); sf.write('mus.wav',(y.sum(0)-y[v]).T.numpy(),sr); print('ok')
