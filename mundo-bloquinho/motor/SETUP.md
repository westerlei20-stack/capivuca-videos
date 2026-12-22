# Como montar o ambiente (sessão nova)
pip install --break-system-packages bpy onnxruntime espeakng_loader phonemizer sherpa-onnx soundfile scipy pillow numpy
mkdir -p tts && cd tts
curl -L -O https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2 && tar xjf kokoro-multi-lang-v1_0.tar.bz2
curl -L -O https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf sherpa-onnx-whisper-small.tar.bz2
# kk.py espera a pasta tts/ ao lado dele. asr_s.py: ajuste o caminho "d=" para a pasta tts.

# Shorts (vertical 1080x1920, 8 fps 3D, ~25 s)
cd shorts
# 1. sN/roteiro.json = [[quem, texto, pausa], ...]  quem: narr | tuca | lili | prefeito
python3 vozes.py sN            # vozes + tempo.json (confira com asr_s.py)
# 2. sN/cena.py com cena(t) e SFX (use s2/s3/s4 como modelo)
python3 roda.py sN teste 2 8 15   # quadros de teste em sN/r/t_*.png - OLHE antes
python3 roda.py sN             # render completo (~20-25 min)
python3 som_s.py sN            # música + efeitos
python3 junta_s.py sN "LINHA 1" "LINHA 2" ShortN.mp4
# Episódio longo (horizontal 1920x1080): ep1/ é o modelo (roteiro.py, cidade.py com as cenas, som.py, junta.py)
