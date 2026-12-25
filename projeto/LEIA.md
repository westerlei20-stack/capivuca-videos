# Código da Capivuca
- v8/ = Na Fazendinha (mais recente; bichos e fazenda em art3.py: vaca, porco, galinha, ovelha, celeiro, cerca, palavra do som; asrall.py/asrsec.py conferem refrão e seções inteiras). v7/ = Os Números ( cenas novas em art2.py: sol, borboleta, joaninha, peixe, passarinho, galho, mao_conta, numero, bg_rio). v6/ = Hora do Banho.
- v5/ = Hora de Dormir (Hora de Dormir): song.py (letra/melodia), art.py (personagens, quarto à noite, lua), film.py (cenas), mus.py (música), shorts.py, thumb.py
- umi/ = voz cantada (canta.py, final.py) e conferência da letra (asrl.py). canta.py procura o OpenUtau em /home/claude/umi/cli; ajuste OU/SG se instalar em outro lugar.
- vert.py = textos dos Shorts verticais
Instalação das ferramentas: skill youtube-automatizado, scripts/setup.sh.

## Faixa do joinha: CANCELADA pelo dono (23/12/2026). Não ponha frase escrita na tela. (faixa.py fica só de registro.)

## Final "curtir e seguir" (pedido do dono, 23/12/2026)
5 s no fim de todo vídeo novo (longo e Shorts), sem texto na tela: Nino diz "Não esqueça de curtir nosso vídeo" e a Pipa "e de seguir nosso canal!".
- projeto/outro/outro.py: copie art.py (de v6) e kk.py (de v5) para a mesma pasta, ligue tts/; `python3 outro.py vozes`, depois `python3 outro.py h oh.mp4` (horizontal) e `python3 outro.py v ov.mp4` (vertical).
- Juntar ao vídeo: ffmpeg concat (vídeo + oh/ov, áudio 48 kHz estéreo).
- Já aplicado em 13, 14, 15 e nos *-v2.mp4 (Cadê o amarelo, Arco-íris, Short Hora de dormir, Short Estrelas).
