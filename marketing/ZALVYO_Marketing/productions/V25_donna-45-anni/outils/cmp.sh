#!/bin/bash
# cmp.sh clip debut_orig duree sortie : original en haut, copie en bas, 5 images
V=/root/.claude/uploads/c42046e9-617a-5002-9e07-0aad1589c53e/8db8be49-1135530376065359_video_0.mp4
r=$(python3 -c "print(5/$3)"); T=$(mktemp -d)
ffmpeg -v error -y -ss $2 -t $3 -i $V -vf "fps=$r,scale=400:712,tile=5x1" -frames:v 1 $T/a.png &
ffmpeg -v error -y -t $3 -i $1 -vf "fps=$r,scale=400:712,tile=5x1" -frames:v 1 $T/b.png & wait
ffmpeg -v error -y -i $T/a.png -i $T/b.png -filter_complex vstack -q:v 3 $4
