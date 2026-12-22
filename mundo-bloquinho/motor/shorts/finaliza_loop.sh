#!/bin/bash
cd /home/claude/canal/shorts
while true; do
  falta=0
  while IFS='|' read fmt dir l1 l2 out; do
    [ -f ../entrega/$out ] && continue
    falta=1
    if [ -f $dir/r/fim.txt ]; then
      python3 som_s.py $dir > /dev/null 2>&1
      FORMATO=$fmt nice -n 5 python3 junta_s.py $dir "$l1" "$l2" ../entrega/$out >> finaliza.log 2>&1
      ffmpeg -y -loglevel error -i ../entrega/$out -ac 1 -ar 16000 /tmp/asr_$$.wav && python3 ../asr_s.py /tmp/asr_$$.wav $dir/tempo.json 2>&1 | grep "|" > ../entrega/${out%.mp4}.asr.txt
    fi
  done < lista.txt
  [ $falta = 0 ] && exit 0
  sleep 30
done
