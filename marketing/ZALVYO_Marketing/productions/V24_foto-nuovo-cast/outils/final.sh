# final.sh : musique d'origine + sous-titres sur les plans 1-22
cd /tmp/claude-0/s/355797229318/scratchpad/mus
V=/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast; O=$V/final/debut_plans_1-22_v2.mp4
python3 - "$1" <<'P'
import json,sys,subprocess
S=json.load(open('subs.json')); ST=float(sys.argv[1]); V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/final/'
I=['-i',V+'debut_plans_1-22_v1.mp4','-ss',str(ST),'-t','35','-i','mus.wav']; g=''; p='0:v'
for i,(a,b,_) in enumerate(S):
    I+=['-i',f'png/{i}.png']; g+=f"[{p}][{i+2}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[s{i}];"; p=f's{i}'
D=50.583; at=15.62
g+=f"[1:a]aresample=44100,highpass=f=70,lowpass=f=5000,volume=1.5dB,afade=t=in:d=0.15,afade=t=out:st={D-at-.7:.2f}:d=0.7,adelay={int(at*1000)}:all=1,apad[m];[0:a][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85[a]"
subprocess.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',g,'-map',f'[{p}]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',V+'debut_plans_1-22_v2.mp4'],check=True)
P
ffprobe -v error -show_entries stream=codec_type,duration:format=size -of csv=p=0 $O
ffmpeg -v error -y -i $O -vf "select='eq(n,24)+eq(n,50)+eq(n,150)+eq(n,235)+eq(n,310)+eq(n,340)+eq(n,400)+eq(n,470)+eq(n,520)+eq(n,580)+eq(n,620)+eq(n,720)+eq(n,790)+eq(n,840)+eq(n,880)+eq(n,935)+eq(n,970)+eq(n,1010)+eq(n,1060)+eq(n,1120)+eq(n,1180)',scale=290:-2,tile=7x3" -frames:v 1 -q:v 3 pl.jpg
