#!/bin/bash
# junta.sh entrada.mp4 final.mp4 saida.mp4
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[0:a]aresample=48000,aformat=channel_layouts=stereo[x];[1:a]aresample=48000,aformat=channel_layouts=stereo[y];[a][x][b][y]concat=n=2:v=1:a=1[v][o]" -map "[v]" -map "[o]" -c:v libx264 -crf 20 -preset veryfast -tune animation -c:a aac -b:a 192k -movflags +faststart "$3"
