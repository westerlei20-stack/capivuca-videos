#!/bin/bash
# $1 input, $2 output, $3 line1, $4 line2
F=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
printf '%s' "$3" > t1_$$.txt; printf '%s' "$4" > t2_$$.txt
printf '%s' "AMANHÃ, 12H, NO CANAL!" > t3_$$.txt
ffmpeg -y -v error -ss ${SS:-0} -t 16 -i "$1" -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:4,eq=brightness=-0.08[bg];\
[0:v]scale=1080:-2[fg];\
[bg][fg]overlay=0:(H-h)/2,\
drawtext=fontfile=$F:textfile=t1_$$.txt:fontsize=82:fontcolor=white:borderw=8:bordercolor=0x3a1a00:x=(w-tw)/2:y=330,\
drawtext=fontfile=$F:textfile=t2_$$.txt:fontsize=82:fontcolor=0xFFD23F:borderw=8:bordercolor=0x3a1a00:x=(w-tw)/2:y=435,\
drawtext=fontfile=$F:textfile=t3_$$.txt:fontsize=64:fontcolor=0xFFD23F:borderw=6:bordercolor=0x000000:x=(w-tw)/2:y=1380[v]" \
-map "[v]" -map 0:a -af afade=t=out:st=15:d=1 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$2"
rm -f t1_$$.txt t2_$$.txt t3_$$.txt
