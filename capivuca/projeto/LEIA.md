# Código da Capivuca
- v12/ = As Formas (01/01/2027; mais recente). Ré maior, 108 BPM. Estrutura: intro → círculo → quadrado → refrão → triângulo → estrela → refrão → adivinha (pergunta "a bola de praia é..." + pausa para a criança responder + resposta) → refrão → fim. Palavras separadas por ';' em song.py viram grupos falados separados (evita "é um" virar só "um"). art7.py: praia (bg_praia), castelo (janela quadrada), barquinho (vela triangular), estrela_mar, toalha_praia, forma() desenha o contorno até uma fração (prog) e vertices() dá as pontas para contar; art.py ganhou ROUPA='praia' (regata listrada). film.py: obj_pos() = onde está cada objeto; linha 0 câmera vai ao objeto, linha 1 contorno no objeto, linha 2 forma grande traçada no centro (a mão do Nino segue em miniatura), linha 3 conta as pontas com números / roda / brilha. shorts.py muda SUN/CAST/BOAT por Short (OVR) para caber no vertical. mus.py: arpejo de tambor de aço nos versos, bongô, ondas do mar na intro e no fim. thumb.py = miniatura (../out/formas.jpg).
- Preparar as ferramentas: scripts/setup.sh da skill em /home/claude/canal, depois `ln -s /home/claude/canal/voz /home/claude/umi` e copiar projeto/umi/*.py para /home/claude/umi; em cada pasta vN, `ln -s /home/claude/canal/tts tts`.
- v11/ = Mexe o Corpinho! (Cabeça e Corpo, 31/12/2026). Fá maior, 116 BPM. Estrutura: intro → refrão → cabeça → mãos → refrão → barriga → pés → ponte devagar/rapidinho → refrão → fim. Cada refrão termina em "parou!" e a banda para 1 compasso (estátua: FREEZE em song.py; film.py congela tudo e põe moldura amarela; mus.py põe só um "plim"). Cada parte do corpo: "Mostra a ..." / "Tá aqui, tá aqui!" / ação / som x6 (função parte() em song.py). art6.py: parquinho (bg_parque), anel em volta da parte do corpo, poeira, tartaruga e coelho da ponte. film.py: nino_pose()/pipa_pose() por parte; XN/XP mudam no shorts.py para os verticais. thumb.py = miniatura; thumbc.py = miniatura da Coletânea 2.
- coletanea2.sh: monta a Coletânea 2 (corta 5 s de cada longo, "curtir e seguir" só no fim). Com 5 músicas (11 min) o arquivo passa de 95 MB a 1050k: usar -b:v 900k.
- umi/canta.py: FIX ganhou 'balança pra lá e pra cá'.
- Os finais oh.mp4 e ov2.mp4 não ficam no repositório: gerar de novo com outro/outro.py (art.py e song.py de v6) e outro/outro_short.py (art.py, kk.py, song.py de v10).
- v10/ = Vamos Guardar os Brinquedos (30/12/2026). Sol maior, 104 BPM. song.py: SCALE e HARM (lidos por umi/final.py para a segunda voz), função toy() monta cada verso de brinquedo, linha 4 acumula os brinquedos. art5.py: quarto de brinquedos (bg_brinquedos), bola, bloco, ursinho, cesto, garagem (+porta), caixa; art.py ganhou ROUPA ('pijama' padrão, 'verde' = macacão verde com camiseta amarela, ligado em art5). film.py: NOCAM=True desliga a câmera (usado nos Shorts); posições dos brinquedos em MESS/CESTO/GAR/CAIXA/PRAT. shorts.py: 6 Shorts (bola, carrinho, blocos, ursinho, refrao, contagem). Depois de renderizar: outro/junta.sh video.mp4 ov2.mp4 saida.mp4 (Shorts) ou oh.mp4 (longo).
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
