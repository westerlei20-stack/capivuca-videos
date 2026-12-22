#!/bin/bash
# lê fila.txt (linhas: FORMATO DIR); renderiza o que não tem r/fim.txt; para quando achar "FIM"
cd /home/claude/canal/shorts
while true; do
  feito=1
  while read fmt dir; do
    [ "$fmt" = "FIM" ] && exit 0
    [ -z "$dir" ] && continue
    if [ ! -f "$dir/r/fim.txt" ] && [ -f "$dir/cena.py" ]; then
      FORMATO=$fmt python3 roda.py $dir > $dir/log.txt 2>&1
      feito=0; break
    fi
  done < fila.txt
  [ $feito = 1 ] && sleep 20
done
