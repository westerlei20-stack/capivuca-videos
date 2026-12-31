#!/bin/bash
# Coletânea 2 (31/12/2026): Bom Dia, Mexe o Corpinho, Na Fazendinha, Guardar os Brinquedos, Hora do Banho; corta os 5 s finais de cada e põe o "curtir e seguir" só no fim.
cd /home/claude/capivuca-videos/capivuca
L="26-bom-dia.mp4 /home/claude/canal/out/39-mexe-o-corpinho.mp4 20-fazendinha.mp4 32-guardar-os-brinquedos.mp4 13-hora-do-banho.mp4"
in="";fc="";i=0
for f in $L; do d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); e=$(echo "$d-5"|bc); in="$in -t $e -i $f"; fc="$fc[$i:v]fps=30,scale=1920:1080,format=yuv420p,setsar=1[v$i];[$i:a]aresample=48000,aformat=channel_layouts=stereo[a$i];"; i=$((i+1)); done
in="$in -i /home/claude/canal/outro_h/oh.mp4"; fc="$fc[$i:v]fps=30,scale=1920:1080,format=yuv420p,setsar=1[v$i];[$i:a]aresample=48000,aformat=channel_layouts=stereo[a$i];"
cc="";for k in $(seq 0 $i); do cc="$cc[v$k][a$k]"; done
ffmpeg -v error -y $in -filter_complex "$fc${cc}concat=n=$((i+1)):v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -tune animation -b:v 900k -maxrate 1300k -bufsize 2600k -c:a aac -b:a 128k -movflags +faststart /home/claude/canal/out/46-coletanea-2.mp4
