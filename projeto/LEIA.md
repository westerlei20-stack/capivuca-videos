# Código da Capivuca
- v5/ = modelo mais recente (Hora de Dormir): song.py (letra/melodia), art.py (personagens, quarto à noite, lua), film.py (cenas), mus.py (música), shorts.py, thumb.py
- umi/ = voz cantada (canta.py, final.py) e conferência da letra (asrl.py). canta.py procura o OpenUtau em /home/claude/umi/cli; ajuste OU/SG se instalar em outro lugar.
- vert.py = textos dos Shorts verticais
Instalação das ferramentas: skill youtube-automatizado, scripts/setup.sh.

## Faixa do joinha (pedido do dono, 23/12/2026)
Só os vídeos LONGOS novos levam no alto (Shorts não levam faixa nem a frase), o tempo todo, a faixa "Não esqueça de deixar seu joinha e seguir nosso canal!".
- `python3 projeto/faixa.py` (rode dentro de uma pasta vazia) gera h.png (horizontal) e v.png (vertical).
- Vídeo longo: `ffmpeg -i video.mp4 -i h.png -filter_complex "overlay=0:20" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a copy -movflags +faststart saida.mp4`
- A descrição do vídeo longo começa com "👍 Não esqueça de deixar seu joinha e seguir nosso canal!".
