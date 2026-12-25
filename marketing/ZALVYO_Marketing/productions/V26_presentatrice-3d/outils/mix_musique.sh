# mix.sh video voix musique debut sortie
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
lufs(){ ffmpeg -hide_banner "$@" -af ebur128 -vn -f null - 2>&1 | grep -E '^ +I:' | tail -1 | grep -oE '\-[0-9.]+'; }
I=$(lufs -ss $4 -t $D -i "$3"); G=$(python3 -c "print(round(-30.8-($I),2))")
ffmpeg -v error -y -i "$1" -i "$2" -ss $4 -t $D -i "$3" -filter_complex "[2:a]aresample=44100,volume=${G}dB,afade=t=in:d=0.4,afade=t=out:st=$(python3 -c "print($D-1)"):d=1[m];[1:a]aresample=44100,aformat=channel_layouts=stereo[v];[v][m]amix=2:normalize=0:duration=first[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$5"
echo "$(basename $5) duree $D musique $I gain $G total $(lufs -i "$5") $(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 "$5") pic $(ffmpeg -hide_banner -i "$5" -vn -af volumedetect -f null - 2>&1 | grep -oE 'max_volume.*')"
