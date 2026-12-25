from lot7_video import SB,TT
from faster_whisper import WhisperModel
import soundfile as sf
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
s,_=m.transcribe(sf.read('v17.wav',dtype='float32')[0],language='it',word_timestamps=True)
W=[(w.word.strip(),w.start) for x in s for w in x.words]
print(' '.join(w for w,_ in W)); d=[]
for (t,k,_),f in zip(SB,TT): d.append(round(min((w[1]-f/30 for w in W if w[0].lower().strip(" '.,")==k.split()[0]),key=abs,default=9),2))
print('ecart sous-titre/voix',d)
