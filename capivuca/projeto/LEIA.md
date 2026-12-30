# Código da Capivuca
- v10/ = Vamos Guardar os Brinquedos (30/12/2026; mais recente). Sol maior, 104 BPM. song.py: SCALE e HARM (lidos por umi/final.py para a segunda voz), função toy() monta cada verso de brinquedo, linha 4 acumula os brinquedos. art5.py: quarto de brinquedos (bg_brinquedos), bola, bloco, ursinho, cesto, garagem (+porta), caixa; art.py ganhou ROUPA ('pijama' padrão, 'verde' = macacão verde com camiseta amarela, ligado em art5). film.py: NOCAM=True desliga a câmera (usado nos Shorts); posições dos brinquedos em MESS/CESTO/GAR/CAIXA/PRAT. shorts.py: 6 Shorts (bola, carrinho, blocos, ursinho, refrao, contagem). Depois de renderizar: outro/junta.sh video.mp4 ov2.mp4 saida.mp4 (Shorts) ou oh.mp4 (longo).
- umi/canta.py: FIX ganhou 'toc'. umi/final.py: usa SCALE/HARM do song.py quando existem.
- v9/ = Bom Dia (mais recente; quarto, banheiro e cozinha; art4.py: bg_cozinha, mesa, copo, pão, maçã, gotas, zzz; asrline.py confere linha por linha; shorts.py usa SOMK para palavras menores no vertical). Final: projeto/outro/junta.sh video.mp4 oh.mp4|ov.mp4 saida.mp4.
- v8/ = Na Fazendinha ( bichos e fazenda em art3.py: vaca, porco, galinha, ovelha, celeiro, cerca, palavra do som; asrall.py/asrsec.py conferem refrão e seções inteiras). v7/ = Os Números ( cenas novas em art2.py: sol, borboleta, joaninha, peixe, passarinho, galho, mao_conta, numero, bg_rio). v6/ = Hora do Banho.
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

## Final dos Shorts novos (aprovado pelo dono em 29/12/2026; feito em 30/12)
Todo Short NOVO termina com 5 s, sem texto na tela: Nino diz "Quer ver a música completa?" e a Pipa "Vem pro nosso canal!". Mesmas vozes do outro.py; no lugar do joinha, um botão redondo amarelo de "play" com notinhas (sem cara de marca de ninguém).
- projeto/outro/outro_short.py: copie art.py, kk.py e song.py (de v10) para a mesma pasta e ligue tts/; `python3 outro_short.py vozes` (gera outro_short.wav e outro_short.json), depois `python3 outro_short.py v ov2.mp4`. Quadros de teste: `python3 outro_short.py v t.jpg 0.2 1.2 3 4.7`.
- Conferido no reconhecedor em 30/12: "Quer ver a música completa?" / "Vem para o nosso canal!".
- Juntar: `bash outro/junta.sh short.mp4 ov2.mp4 saida.mp4`. O vídeo longo continua com o "curtir e seguir" (oh.mp4).
- Os Shorts prontos ou enviados até 29/12 (até o 31) ficam com o final antigo.
