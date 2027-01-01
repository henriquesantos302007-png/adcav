# Lúcifer (vídeo longo): falta a voz dos blocos 1 e 2
Feito: roteiro, 29 cenas, capa e voz do bloco 0 (`b0.flac`, linhas 1 a 12). O plano grátis do Gemini dá 10 pedidos de voz por dia.
Para acabar, a partir de uma pasta de trabalho que contenha `luc/` com estes arquivos:
1. Converter `b0.flac` em `luc/b0.wav`; `python3 voz.py 1 luc` e `python3 voz.py 2 luc`.
2. `alinha.py w 0`, `w 1`, `w 2` e depois `alinha.py f` (sem PARTE). `mix.py` faz o som; `render.js 0..3` as imagens.
3. Precisa de faster_whisper, librosa, soundfile e scipy.
