# Edifício Segredo (Instagram @edificiosegredo)

Minisséries animadas: um prédio brasileiro em que cada apartamento esconde uma história. Regras só deste perfil; as do CLAUDE.md da raiz (Tonho) não valem aqui.

## Voz (fixa, trocada a pedido do dono em 30/12/2026)
- **Will - Deep, Smooth and Affectionate** (ElevenLabs), `voice_id` e modelo em `voz/voz.json`. Não clonar nem trocar de voz sem pedido do dono.
- Usar a conta ElevenLabs conectada. Ver os créditos antes (cada episódio gasta cerca de 600), `generations_count: 1`, roteiro inteiro em um áudio, uma linha em branco entre as falas, e marcações como `[calm]`, `[suspenseful]`, `[whispers]`. Nunca gerar de novo para repetir: cobra outra vez.
- Salvar em `audios/epN.mp3` e rodar `python voz/alinhar.py <modelo-whisper> epN`: compara com o roteiro e grava o tempo de cada fala e palavra.
- Reserva gratuita: Kokoro `pm_alex` (`voz/gerar.py`). Narrações antigas em `audios/alex/`.

## Fixos
- **Davi**: porteiro novo, 24 anos, cresceu num abrigo. **Dona Célia**: síndica, pulseira de pedra azul, mãe dele (só se revela no episódio 5).
- Três apartamentos por andar; o 304 fica atrás de um armário, no terceiro.
- Episódios de 30 a 45 s: primeira frase já é o mistério, final sempre na hora mais tensa, último episódio puxa a próxima série.
- Não copiar personagens, títulos nem capas de outros perfis. Marcar os vídeos como feitos com IA.

Séries e estados: `temas.md`.

## Vídeo (2D, mantido pelo dono em 30/12/2026)
- Quadrinho 2D desenhado em código, em `video/`: `desenhos.js` (personagens e objetos), `comum.js` (câmera, legendas, tela final), `epN.js` (cenas, uma por fala), `som.py` (trilha), `render.js` (saída 1080x1920).
- Azul e roxo; amarelo só onde está o segredo. A pulseira azul da Dona Célia aparece sempre que a mão dela aparece.
- `python video/som.py epN mix.wav`, depois `node video/render.js epN video <temp> mix.wav <caminho completo>/video/epN.mp4`. Para ver quadros: `node video/render.js epN amostra <pasta> 2 6.5 12`.
- Transcrever o vídeo pronto: efeitos já esconderam falas nos episódios 1 e 2.
